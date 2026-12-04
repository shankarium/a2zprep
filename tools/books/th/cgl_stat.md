# SSC CGL Paper II: Statistics (Junior Statistical Officer)

Paper II of CGL Tier 2 is taken only by candidates who opt for Junior Statistical Officer (and some statistical investigator) posts. It has 100 questions for 200 marks in two hours, at graduation level with statistics as a subject. This chapter covers the official syllabus topic by topic, with the formulas and standard results the questions test.

## Collection, Classification and Presentation of Data

- **Primary data** (collected first-hand: direct interview, questionnaires, schedules filled by enumerators) and **secondary data** (published: Census, NSS, RBI reports). **Census** (complete enumeration) vs **sample survey**.
- **Scales of measurement:** nominal (categories), ordinal (ranked), interval (no true zero: temperature in °C), ratio (true zero: height, income).
- **Classification:** qualitative (by attribute), quantitative (by class intervals), chronological, geographical. Class intervals: exclusive (0–10, 10–20; upper limit excluded) and inclusive (0–9, 10–19). **Class mark** = (lower + upper)/2; class width; **Sturges' rule** for the number of classes k = 1 + 3.322 log₁₀N.
- **Frequency distribution:** frequency, relative frequency, cumulative frequency ("less than" and "more than").
- **Presentation:** tables (title, stub, caption, body, footnotes, source), bar diagrams (simple, multiple, sub-divided, percentage), pie charts, **histogram** (area proportional to frequency; for unequal widths use frequency density), **frequency polygon**, **ogives**, stem-and-leaf plots, **box plot** (five-number summary: minimum, Q₁, median, Q₃, maximum).

!!! note "Asked in past papers"
    Questions ask the type of scale, choosing the right diagram, class marks and limits, reading an ogive for the median, and frequency density for unequal classes.

## Measures of Central Tendency

- **Arithmetic mean:** x̄ = Σfx/Σf; properties: Σ(x − x̄) = 0 and Σ(x − A)² is minimum at A = x̄; affected by extreme values. Shortcut (step-deviation) method: x̄ = A + (Σfu/Σf) × h.
- **Weighted mean** Σwx/Σw; **combined mean** (n₁x̄₁ + n₂x̄₂)/(n₁ + n₂).
- **Median:** middle value; for grouped data **l + [(N/2 − cf)/f] × h**. Σ|x − A| is minimum at the median. Located graphically from ogives.
- **Mode:** most frequent value; grouped **l + [(f₁ − f₀)/(2f₁ − f₀ − f₂)] × h**; may not exist or may not be unique.
- **Geometric mean** (nth root of the product; used for growth rates and index numbers) and **harmonic mean** (n/Σ(1/x); used for average speeds). **AM ≥ GM ≥ HM** for positive data; for two numbers GM² = AM × HM.
- **Partition values:** quartiles, deciles, percentiles.
- **Empirical relation** for moderately skewed data: mode ≈ 3 median − 2 mean.

!!! note "Asked in past papers"
    Expect computing mean, median and mode for grouped data, combined mean, the AM–GM–HM relation, the property that minimises absolute deviations (median), and choosing the right average for rates.

## Measures of Dispersion

- **Absolute measures:** range (max − min), quartile deviation (Q₃ − Q₁)/2, mean deviation (Σ|x − A|/n, minimum about the median), **standard deviation** σ = √[Σ(x − x̄)²/n].
- **Relative measures:** coefficient of range (max − min)/(max + min), coefficient of quartile deviation (Q₃ − Q₁)/(Q₃ + Q₁), **coefficient of variation** CV = σ/x̄ × 100 (compare consistency: lower CV = more consistent).
- **Properties of variance:** independent of change of origin; affected by change of scale (Var(aX + b) = a²Var(X)). For two groups, combined variance σ² = [n₁(σ₁² + d₁²) + n₂(σ₂² + d₂²)]/(n₁ + n₂), dᵢ = x̄ᵢ − combined mean.
- Variance of the first n natural numbers (n² − 1)/12. For a normal distribution, QD ≈ (2/3)σ and MD ≈ (4/5)σ.
- **Lorenz curve and Gini coefficient** measure inequality of distribution.

!!! note "Asked in past papers"
    Effects of change of origin and scale, combined standard deviation, coefficient of variation comparisons, and the normal-distribution relations between QD, MD and SD are standard.

## Moments, Skewness and Kurtosis

- **Raw moments** about A: μ′ᵣ = Σ(x − A)ʳ/n; **central moments** μᵣ = Σ(x − x̄)ʳ/n. μ₁ = 0, μ₂ = variance. Relations: μ₂ = μ′₂ − μ′₁²; μ₃ = μ′₃ − 3μ′₂μ′₁ + 2μ′₁³.
- **Skewness** (lack of symmetry): positive (long right tail; mean > median > mode), negative (long left tail; mean < median < mode), zero (symmetric).
    - Karl Pearson's coefficient Sk = (mean − mode)/σ ≈ 3(mean − median)/σ.
    - Bowley's coefficient (Q₃ + Q₁ − 2 median)/(Q₃ − Q₁), between −1 and 1.
    - Moment coefficient β₁ = μ₃²/μ₂³; γ₁ = √β₁ (with the sign of μ₃).
- **Kurtosis** (peakedness): β₂ = μ₄/μ₂²; **mesokurtic** β₂ = 3 (normal), **leptokurtic** β₂ > 3 (peaked), **platykurtic** β₂ < 3 (flat). γ₂ = β₂ − 3.

!!! note "Asked in past papers"
    Questions give moments and ask for β₁, β₂ or the type of kurtosis, the order of mean, median and mode in skewed data, and Bowley's coefficient from quartiles.

## Correlation and Regression

- **Scatter diagram;** **Karl Pearson's coefficient** r = cov(X, Y)/(σₓσᵧ), between −1 and +1; independent of change of origin and scale (sign changes if one scale is negative). r = 0 means no **linear** relation (not necessarily independence).
- **Spearman's rank correlation** ρ = 1 − 6Σd²/[n(n² − 1)] (adjust for tied ranks).
- **Regression lines:** Y on X: Y − ȳ = b_yx(X − x̄), b_yx = r σᵧ/σₓ; X on Y: X − x̄ = b_xy(Y − ȳ), b_xy = r σₓ/σᵧ.
    - **r² = b_yx × b_xy**; both coefficients have the same sign as r; both cannot exceed 1 in absolute value together.
    - The lines intersect at (x̄, ȳ); they coincide when r = ±1 and are perpendicular when r = 0.
    - **Coefficient of determination** r² = explained variation ÷ total variation.
- **Partial and multiple correlation** (for three variables): r₁₂.₃ = (r₁₂ − r₁₃r₂₃)/√[(1 − r₁₃²)(1 − r₂₃²)]; R₁.₂₃² = (r₁₂² + r₁₃² − 2r₁₂r₁₃r₂₃)/(1 − r₂₃²).

!!! note "Asked in past papers"
    Finding r from regression coefficients, identifying which line is Y on X, the mean point from two regression equations, rank correlation with given ranks, and properties of r are asked in most JSO papers.

## Probability Theory

- **Approaches:** classical, relative frequency (empirical), axiomatic (Kolmogorov).
- **Rules:** addition P(A ∪ B) = P(A) + P(B) − P(A ∩ B); multiplication P(A ∩ B) = P(A)P(B|A); independence; mutually exclusive and exhaustive events.
- **Conditional probability and Bayes' theorem:** P(Aᵢ|B) = P(Aᵢ)P(B|Aᵢ)/ΣP(Aⱼ)P(B|Aⱼ).
- **Counting:** permutations and combinations for equally likely outcomes.
- **Mathematical expectation:** E(X) = Σxp(x); E(aX + b) = aE(X) + b; Var(aX + b) = a²Var(X); for independent X, Y: E(XY) = E(X)E(Y) and Var(X + Y) = Var(X) + Var(Y).

!!! note "Asked in past papers"
    Bayes' theorem problems (defective items from machines), expectation and variance of linear combinations, and probability with dice, cards and balls are frequent.

## Random Variables and Probability Distributions

| Distribution | P(X = x) or density | Mean | Variance |
|---|---|---|---|
| **Bernoulli** | pˣq¹⁻ˣ | p | pq |
| **Binomial** (n, p) | ⁿCₓ pˣ qⁿ⁻ˣ | np | npq (mean > variance) |
| **Poisson** (λ) | e^(−λ) λˣ/x! | λ | λ (mean = variance) |
| **Geometric** | qˣ⁻¹p (trials till first success) | 1/p | q/p² |
| **Uniform** (a, b) | 1/(b − a) | (a + b)/2 | (b − a)²/12 |
| **Exponential** (λ) | λe^(−λx) | 1/λ | 1/λ² (memoryless) |
| **Normal** (μ, σ²) | bell-shaped, symmetric | μ | σ² |

- **Normal distribution:** mean = median = mode; about 68.27% of values within μ ± σ, 95.45% within μ ± 2σ, 99.73% within μ ± 3σ; standard normal Z = (X − μ)/σ. Binomial approaches normal for large n; Poisson approximates binomial when n is large and p small (λ = np).
- **Probability mass function** (discrete) and **density function** (continuous); **cumulative distribution function**.
- **Chebyshev's inequality:** P(|X − μ| ≥ kσ) ≤ 1/k².

!!! note "Asked in past papers"
    Mean and variance of binomial and Poisson distributions (including "mean 4 and variance 3, find n and p"), normal-curve areas, and identifying the distribution from its properties are the most-asked items.

## Sampling Theory and Statistical Inference

- **Sampling methods:** probability (simple random with or without replacement, **stratified**, **systematic**, cluster, multistage) and non-probability (convenience, judgement, quota, snowball). **Sampling error** (from using a sample) vs **non-sampling error** (measurement, non-response).
- **Sampling distributions:** standard error of the mean σ/√n (with replacement); finite population correction √[(N − n)/(N − 1)]. **Central limit theorem:** sample means are approximately normal for large n.
- **Estimation:** point and interval; properties of good estimators — **unbiasedness**, **consistency**, **efficiency**, **sufficiency**. Sample variance with divisor (n − 1) is unbiased. Methods: maximum likelihood, moments.
- **Hypothesis testing:** null H₀ and alternative H₁; **Type I error** (reject a true H₀; probability α = level of significance) and **Type II error** (accept a false H₀; probability β); **power** = 1 − β. Critical values for Z: 1.96 (5%, two-tailed), 2.58 (1%), 1.645 (5%, one-tailed).
- **Tests:** Z-test (large samples), **t-test** (small samples; unknown σ; n − 1 degrees of freedom), **χ² test** (goodness of fit, independence in contingency tables; (r − 1)(c − 1) degrees of freedom), **F-test** (ratio of variances).

!!! note "Asked in past papers"
    Expect Type I/II error definitions, standard error formulas, properties of estimators, degrees of freedom for t and χ² tests, and which test suits a situation.

## Analysis of Variance and Time Series

- **ANOVA** (R. A. Fisher): tests whether several means are equal by comparing between-group and within-group variance with the **F ratio**.
    - **One-way:** total SS = between SS + within SS; degrees of freedom (k − 1) and (N − k).
    - **Two-way** (without interaction): rows, columns and error.
    - Assumptions: normality, independence, equal variances (homoscedasticity).
- **Time series components:** **secular trend** (long-term), **seasonal** (within a year), **cyclical** (business cycles, more than a year), **irregular** (random). Models: additive (Y = T + S + C + I) and multiplicative (Y = T × S × C × I).
- **Measuring trend:** freehand, semi-averages, **moving averages** (odd and even periods; centring), **least squares** (fit y = a + bx).
- **Seasonal indices:** simple averages, ratio to trend, **ratio to moving average**, link relatives.

!!! note "Asked in past papers"
    ANOVA degrees of freedom and the F ratio, identifying time-series components from examples (festive sales are seasonal), and moving-average calculations are typical.

## Index Numbers

- **Price index** compares prices with a base period (= 100). Types: price, quantity, value indices.
- **Unweighted:** simple aggregative (Σp₁/Σp₀ × 100), simple average of price relatives.
- **Weighted aggregative:**
    - **Laspeyres** (base-year quantities): Σp₁q₀/Σp₀q₀ × 100 (tends to overstate).
    - **Paasche** (current-year quantities): Σp₁q₁/Σp₀q₁ × 100 (tends to understate).
    - **Fisher's ideal index** = √(Laspeyres × Paasche); satisfies the **time reversal** and **factor reversal** tests.
    - Marshall–Edgeworth, Dorbish–Bowley, Kelly's indices.
- **Tests:** unit test, time reversal (P₀₁ × P₁₀ = 1), factor reversal (P₀₁ × Q₀₁ = V₀₁), circular test.
- **Chain base** index (link relatives) and **base shifting** (divide by the new base's index × 100); **splicing** joins two series.
- **Uses:** **Consumer Price Index** (cost of living; deflating wages: real wage = money wage ÷ CPI × 100), Wholesale Price Index, index of industrial production. In India, CPI is compiled by the NSO (base 2012, being revised) and WPI by the Office of the Economic Adviser (base 2011–12).

!!! note "Asked in past papers"
    Computing Laspeyres, Paasche and Fisher indices, which index satisfies which test, real-wage deflation and base shifting are asked in almost every JSO paper.
