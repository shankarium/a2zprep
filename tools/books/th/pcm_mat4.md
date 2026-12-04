# Mathematics IV: Trigonometry, Statistics and Probability

Trigonometry is a tool used across JEE Main, and also a scoring chapter in the Air Force and Navy tests. Probability (21 questions across the 2025 JEE Main shifts) and statistics give one to three questions per paper and are quick to master.

## Trigonometric Ratios and Identities

- **Radian measure:** π rad = 180°; arc length l = rθ; sector area ½r²θ.
- **Values:**

| θ | 0° | 30° | 45° | 60° | 90° |
|---|---|---|---|---|---|
| sin | 0 | 1/2 | 1/√2 | √3/2 | 1 |
| cos | 1 | √3/2 | 1/√2 | 1/2 | 0 |
| tan | 0 | 1/√3 | 1 | √3 | undefined |

Also sin 15° = (√3 − 1)/2√2, sin 18° = (√5 − 1)/4, cos 36° = (√5 + 1)/4, tan 22.5° = √2 − 1.

- **Signs by quadrant:** "All Silver Tea Cups" (all positive in I, sin in II, tan in III, cos in IV). **Allied angles:** for 90° ± θ and 270° ± θ the function changes (sin ↔ cos, tan ↔ cot); for 180° ± θ and 360° ± θ it stays; the sign follows the quadrant.
- **Pythagorean identities:** sin² + cos² = 1; 1 + tan² = sec²; 1 + cot² = cosec².
- **Compound angles:** sin(A ± B) = sin A cos B ± cos A sin B; cos(A ± B) = cos A cos B ∓ sin A sin B; tan(A ± B) = (tan A ± tan B)/(1 ∓ tan A tan B).
- **Multiple angles:** sin 2A = 2 sin A cos A = 2 tan A/(1 + tan²A); cos 2A = cos²A − sin²A = 1 − 2sin²A = 2cos²A − 1; tan 2A = 2 tan A/(1 − tan²A); sin 3A = 3 sin A − 4 sin³A; cos 3A = 4cos³A − 3 cos A.
- **Sum to product:** sin C + sin D = 2 sin[(C + D)/2] cos[(C − D)/2]; cos C + cos D = 2 cos[(C + D)/2] cos[(C − D)/2]; cos C − cos D = −2 sin[(C + D)/2] sin[(C − D)/2]. **Product to sum:** 2 sin A cos B = sin(A + B) + sin(A − B), etc.
- **Range:** a sin θ + b cos θ lies between −√(a² + b²) and √(a² + b²).
- **Useful products:** sin θ sin(60° − θ) sin(60° + θ) = ¼ sin 3θ; cos θ cos(60° − θ) cos(60° + θ) = ¼ cos 3θ; cos A cos 2A cos 4A … cos 2ⁿ⁻¹A = sin 2ⁿA/(2ⁿ sin A).
- **Conditional identities:** if A + B + C = π, then tan A + tan B + tan C = tan A tan B tan C, and sin 2A + sin 2B + sin 2C = 4 sin A sin B sin C.

!!! note "Asked in past papers"
    Simplifying products of cosines, the maximum or minimum of an expression in sin and cos, values of special angles, and conditional identities appear in JEE Main; the Air Force and Navy ask standard values and identities directly.

## Trigonometric Equations and Inverse Trigonometric Functions

- **General solutions:** sin θ = sin α ⇒ θ = nπ + (−1)ⁿα; cos θ = cos α ⇒ θ = 2nπ ± α; tan θ = tan α ⇒ θ = nπ + α; sin²θ = sin²α ⇒ θ = nπ ± α.
- Equations of the form a cos θ + b sin θ = c: divide by √(a² + b²); solvable only if |c| ≤ √(a² + b²).
- Count solutions in an interval by listing general solutions or sketching graphs.
- **Inverse functions** (principal ranges): sin⁻¹x ∈ [−π/2, π/2]; cos⁻¹x ∈ [0, π]; tan⁻¹x ∈ (−π/2, π/2); cot⁻¹x ∈ (0, π); sec⁻¹x ∈ [0, π] − {π/2}; cosec⁻¹x ∈ [−π/2, π/2] − {0}.
- **Identities:** sin⁻¹x + cos⁻¹x = π/2; tan⁻¹x + cot⁻¹x = π/2; sin⁻¹(−x) = −sin⁻¹x; cos⁻¹(−x) = π − cos⁻¹x; tan⁻¹x + tan⁻¹y = tan⁻¹[(x + y)/(1 − xy)] when xy < 1 (add π when xy > 1, x > 0); 2tan⁻¹x = sin⁻¹[2x/(1 + x²)] = cos⁻¹[(1 − x²)/(1 + x²)] = tan⁻¹[2x/(1 − x²)] in the right ranges.
- **Traps:** sin⁻¹(sin x) = x only for x in [−π/2, π/2]; outside, shift into the range (e.g. sin⁻¹(sin 3) = π − 3).
- **Telescoping sums** like Σ tan⁻¹[1/(1 + r + r²)] = Σ[tan⁻¹(r + 1) − tan⁻¹r].

!!! note "Asked in past papers"
    Number of solutions in an interval, the value of sin⁻¹(sin 10) type expressions, sums of tan⁻¹ terms, and the domain of compositions are regular JEE Main questions.

## Properties of Triangles and Heights and Distances

- **Sine rule** a/sin A = b/sin B = c/sin C = 2R. **Cosine rule** a² = b² + c² − 2bc cos A. **Projection rule** a = b cos C + c cos B.
- **Area** Δ = ½bc sin A = √[s(s − a)(s − b)(s − c)] (Heron) = abc/4R = rs. Inradius r = Δ/s; circumradius R = abc/4Δ.
- **Half-angle formulas:** sin(A/2) = √[(s − b)(s − c)/bc]; cos(A/2) = √[s(s − a)/bc]; tan(A/2) = r/(s − a).
- **Heights and distances:** angle of elevation (looking up) and depression (looking down); draw the figure, mark right triangles, use tan. Standard results: a tower seen at angles α and β from two points d apart on the same side has height h = d tan α tan β/(tan α − tan β).

!!! note "Asked in past papers"
    The Air Force and Navy ask heights and distances directly; JEE Main asks the sine and cosine rules combined with the inradius or circumradius.

## Statistics

- **Mean** x̄ = Σx/n; for grouped data Σfx/Σf (or assumed-mean and step-deviation methods). **Median** (middle value; grouped: l + [(N/2 − cf)/f]h). **Mode** (grouped: l + [(f₁ − f₀)/(2f₁ − f₀ − f₂)]h). Empirical relation: mode ≈ 3 median − 2 mean.
- **Dispersion:** range; **mean deviation** Σ|x − A|/n (minimum about the median); **variance** σ² = Σ(x − x̄)²/n = Σx²/n − x̄²; **standard deviation** σ; **coefficient of variation** = σ/x̄ × 100 (lower means more consistent).
- **Effect of changes:** adding a constant k to every value shifts the mean by k but leaves variance and SD unchanged; multiplying by k multiplies the mean and SD by k and variance by k².
- Variance of the first n natural numbers = (n² − 1)/12.
- **Combined mean** (n₁x̄₁ + n₂x̄₂)/(n₁ + n₂); combined variance includes the squared differences of each mean from the combined mean.
- **Correcting wrong entries:** recompute Σx and Σx² by removing the wrong value and adding the right one.

!!! note "Asked in past papers"
    Nearly every JEE Main shift has a question on finding a missing observation from given mean and variance, correcting a wrongly copied value, or the variance of a transformed data set.

## Probability: Conditional, Bayes and Binomial

- **Classical** P(E) = favourable ÷ total equally likely outcomes; 0 ≤ P ≤ 1; P(E′) = 1 − P(E).
- **Addition rule** P(A ∪ B) = P(A) + P(B) − P(A ∩ B); for mutually exclusive events P(A ∩ B) = 0.
- **Conditional probability** P(A|B) = P(A ∩ B)/P(B). **Independent events:** P(A ∩ B) = P(A)P(B) (mutually exclusive events with non-zero probabilities are never independent).
- **Total probability** P(A) = Σ P(Eᵢ)P(A|Eᵢ). **Bayes' theorem** P(Eᵢ|A) = P(Eᵢ)P(A|Eᵢ)/Σ P(Eⱼ)P(A|Eⱼ) — used for "the ball drawn is red; what is the probability it came from bag 2?"
- **Random variable and distribution:** mean (expectation) E(X) = Σxp; variance E(X²) − [E(X)]².
- **Binomial distribution** (n independent trials, success probability p): P(X = r) = ⁿCᵣ pʳ qⁿ⁻ʳ; mean np; variance npq. "At least one" = 1 − qⁿ.
- **Standard set-ups:** two dice (36 outcomes; sum 7 is most likely, 6/36), coins (2ⁿ outcomes), a pack of 52 cards (4 suits of 13; 12 face cards), drawing with and without replacement, geometric probability (ratio of lengths or areas).

!!! note "Asked in past papers"
    Bayes' theorem problems, binomial distribution with mean and variance given, the probability that a quadratic with random coefficients has real roots, and drawing balls with conditions are the common JEE Main types; the Air Force asks dice, coins and cards.
