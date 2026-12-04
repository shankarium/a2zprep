# NDA Mathematics V: Statistics and Probability

Probability and statistics together supply 10–20 of NDA's 120 mathematics questions, more than any other area, and most are formula-based. Learn the formulas thoroughly.

## Statistics: Measures of Central Tendency

| Measure | Ungrouped data | Grouped data |
|---|---|---|
| Mean | x̄ = Σx/n | x̄ = Σfx/Σf (or assumed mean A: x̄ = A + Σfd/Σf) |
| Median | middle value of the sorted data; for even n, the average of the two middle values | L + [(N/2 − C)/f] × h |
| Mode | most frequent value | L + [(f₁ − f₀)/(2f₁ − f₀ − f₂)] × h |

Here L is the lower limit of the median (or modal) class, C the cumulative frequency before it, f its frequency, h the class width, and f₀, f₂ the frequencies of the classes before and after the modal class.

- **Empirical relation:** Mode = 3 Median − 2 Mean.
- Adding a constant k to every value adds k to the mean, median and mode; multiplying every value by k multiplies them by k.
- Sum of deviations from the mean is 0: Σ(x − x̄) = 0.
- Combined mean of two groups: (n₁x̄₁ + n₂x̄₂)/(n₁ + n₂).
- Mean of the first n natural numbers is (n + 1)/2.

!!! note "How NDA asks this"
    Mean, median and mode of a frequency table, the effect of adding or multiplying every value by a constant, combined means, and the empirical relation between mean, median and mode.


## Measures of Dispersion, Correlation and Regression

- **Range** = largest − smallest value.
- **Mean deviation** = Σ|x − x̄|/n (about the mean); the mean deviation is least when taken about the median.
- **Variance** σ² = Σ(x − x̄)²/n = Σx²/n − x̄²; **standard deviation** σ = √variance.
- Adding a constant to every value leaves variance unchanged; multiplying by k multiplies variance by k² and SD by |k|.
- Variance of the first n natural numbers = (n² − 1)/12.
- **Coefficient of variation** = (σ/x̄) × 100; the series with the smaller CV is more consistent.

**Correlation coefficient** r measures linear association and lies between −1 and +1:

r = Cov(x, y)/(σₓσᵧ), where Cov(x, y) = Σ(x − x̄)(y − ȳ)/n.

**Regression lines:** y on x: y − ȳ = b_yx (x − x̄); x on y: x − x̄ = b_xy (y − ȳ).

- b_yx = r σᵧ/σₓ and b_xy = r σₓ/σᵧ, so **r² = b_yx × b_xy** and r has the same sign as the regression coefficients.
- Both regression lines pass through the point of means (x̄, ȳ).
- If r = ±1 the two lines coincide; if r = 0 they are perpendicular (parallel to the axes).

**Graphical representation:** a histogram (frequency as area, continuous classes), frequency polygon (joins the mid-points of histogram bars), ogive (cumulative frequency curve; the less-than and more-than ogives cross at the median), and pie chart (angle = (value/total) × 360°).

!!! note "How NDA asks this"
    Variance and SD of simple data, the effect of transformations on variance, the coefficient of variation, and finding r or one regression coefficient from the other two quantities.


## Probability

For equally likely outcomes, P(E) = favourable outcomes / total outcomes, and 0 ≤ P(E) ≤ 1.

- P(not E) = 1 − P(E).
- **Addition rule:** P(A ∪ B) = P(A) + P(B) − P(A ∩ B); for mutually exclusive events P(A ∩ B) = 0.
- **Conditional probability:** P(A | B) = P(A ∩ B)/P(B).
- **Independent events:** P(A ∩ B) = P(A)P(B). If A and B are independent, so are A and B′, and A′ and B′.
- **Total probability:** P(A) = Σ P(Eᵢ)P(A | Eᵢ) over a partition E₁, E₂, ….
- **Bayes' theorem:** P(Eᵢ | A) = P(Eᵢ)P(A | Eᵢ) / Σ P(Eⱼ)P(A | Eⱼ).
- **Odds** in favour of E = P(E) : P(not E).

**Standard sample spaces:** two coins: 4 outcomes; three coins: 8; one die: 6; two dice: 36; a pack of cards: 52 (4 suits of 13; 12 face cards; 4 aces; 26 red and 26 black).

!!! tip "Two dice: sums at a glance"
    Number of ways to get each sum: 2 → 1, 3 → 2, 4 → 3, 5 → 4, 6 → 5, 7 → 6, 8 → 5, 9 → 4, 10 → 3, 11 → 2, 12 → 1. A sum of 7 is the most likely (6/36 = 1/6).

!!! note "How NDA asks this"
    Coins, dice and cards, conditional probability, independent events, and Bayes' theorem problems with two or three bags or machines. List the sample space whenever it is small; it removes most errors.


## Random Variables and the Binomial Distribution

A random variable X takes numerical values with probabilities that add to 1. Its **mean (expectation)** is E(X) = Σ xP(x), and its variance is E(X²) − [E(X)]².

**Binomial distribution:** n independent trials, each with success probability p (q = 1 − p).

- P(X = r) = ⁿCᵣ pʳ qⁿ⁻ʳ, r = 0, 1, …, n.
- **Mean = np; variance = npq**; so variance is always less than the mean.
- P(at least one success) = 1 − qⁿ.

**Poisson distribution** (a limit of the binomial for large n and small p): P(X = r) = e^(−λ) λʳ/r!, with **mean = variance = λ**.

!!! note "Example"
    A fair coin is tossed 6 times. P(exactly 4 heads) = ⁶C₄(1/2)⁶ = 15/64. Mean number of heads = 6 × 1/2 = 3; variance = 6 × 1/2 × 1/2 = 1.5.

!!! note "How NDA asks this"
    Mean and variance of a binomial distribution, the probability of exactly or at least r successes, and finding n and p from a given mean and variance (q = variance/mean).
