# Calculus

Calculus is the core mathematics paper of the first semester of B.Sc Mathematics under the UGC/NEP model syllabus. It builds the language of limits and derivatives, uses derivatives to study the shape of curves, uses integrals to measure lengths, areas and volumes, and ends with functions of two variables and simple differential equations. These notes follow five units. Each unit has short notes with worked examples, five exam questions with model answers (2, 5 and 10 marks) and a six-question quiz. Every worked answer has been checked step by step.

## Unit 1: Limits, continuity and differentiability

### Limit of a function

We say **lim (x→a) f(x) = L** if f(x) can be made as close to L as we like by taking x close enough to a (but not equal to a). The value f(a) itself does not matter; f need not even be defined at a.

The **left-hand limit** lim (x→a⁻) f(x) uses values of x less than a, and the **right-hand limit** lim (x→a⁺) f(x) uses values greater than a. The limit exists only when both one-sided limits exist and are equal.

### The ε-δ idea

The phrase "as close as we like" is made exact as follows: **lim (x→a) f(x) = L** means that for every ε > 0 there is a δ > 0 such that 0 < |x − a| < δ implies |f(x) − L| < ε. Think of ε as the tolerance demanded on the output and δ as the closeness we must guarantee on the input.

**Example:** Prove that lim (x→3) (2x + 1) = 7.

**Solution:** Let ε > 0. We need |(2x + 1) − 7| < ε, that is 2|x − 3| < ε, that is |x − 3| < ε/2. So choose δ = ε/2. Then 0 < |x − 3| < δ gives |(2x + 1) − 7| = 2|x − 3| < 2(ε/2) = ε. Hence the limit is 7.

### Standard limits

| Limit | Value |
|---|---|
| lim (x→0) (sin x)/x | 1 |
| lim (x→a) (xⁿ − aⁿ)/(x − a) | n aⁿ⁻¹ |
| lim (x→0) (eˣ − 1)/x | 1 |
| lim (x→0) (aˣ − 1)/x | log a |
| lim (x→0) (1 + x)^(1/x) | e |

**L'Hospital's rule:** if f(x)/g(x) takes the form 0/0 or ∞/∞ at x = a, then lim f(x)/g(x) = lim f′(x)/g′(x), provided the right side exists.

**Example:** Evaluate lim (x→0) (1 − cos x)/x².

**Solution:** The form is 0/0. Differentiating, we get lim (sin x)/(2x) = 1/2 × lim (sin x)/x = 1/2.

### Continuity

A function f is **continuous at x = a** if (i) f(a) is defined, (ii) lim (x→a) f(x) exists, and (iii) lim (x→a) f(x) = f(a). Polynomials, sin x, cos x and eˣ are continuous everywhere; a rational function is continuous wherever its denominator is not zero.

**Example:** For f(x) = (sin x)/x when x ≠ 0 and f(0) = k, find k so that f is continuous at 0.

**Solution:** lim (x→0) (sin x)/x = 1, so continuity needs f(0) = 1. Hence k = 1.

Types of discontinuity: **removable** (the limit exists but differs from f(a) or f(a) is undefined), **jump** (left and right limits exist but differ) and **infinite** (the function grows without bound, as 1/x at 0).

### Differentiability

f is **differentiable at a** if the limit f′(a) = lim (h→0) [f(a + h) − f(a)]/h exists. Equivalently, the left-hand derivative (LHD, h → 0⁻) and the right-hand derivative (RHD, h → 0⁺) both exist and are equal.

- Differentiability at a point implies continuity there.
- The converse is false: f(x) = |x| is continuous at 0, but its LHD is −1 and its RHD is +1, so it is not differentiable at 0. Its graph has a sharp corner there.

### Mean value theorems

- **Rolle's theorem:** if f is continuous on [a, b], differentiable on (a, b) and f(a) = f(b), then f′(c) = 0 for at least one c in (a, b).
- **Lagrange's mean value theorem:** if f is continuous on [a, b] and differentiable on (a, b), then f′(c) = [f(b) − f(a)]/(b − a) for at least one c in (a, b). Geometrically, some tangent is parallel to the chord joining the end points.

**Example:** Find c in Lagrange's theorem for f(x) = x² on [1, 3].

**Solution:** [f(3) − f(1)]/(3 − 1) = (9 − 1)/2 = 4. Now f′(c) = 2c = 4 gives c = 2, which lies in (1, 3).

**Key points to remember**

- A limit exists only if the left and right limits are equal.
- In ε-δ proofs, work backwards from |f(x) − L| < ε to find δ in terms of ε.
- Continuity needs three things: f(a) defined, limit exists, limit equals f(a).
- Differentiable ⇒ continuous, but continuous does not imply differentiable (|x| at 0).
- L'Hospital's rule applies only to the forms 0/0 and ∞/∞.
- Rolle's theorem is the special case f(a) = f(b) of Lagrange's theorem.

### Exam questions

#### Q1 (2 marks): Define continuity of a function at a point.
A function f is continuous at x = a if f(a) is defined, lim (x→a) f(x) exists, and lim (x→a) f(x) = f(a). In words, the graph has no break at x = a: the value the function approaches equals the value it takes. For example, f(x) = x² is continuous at every point.

#### Q2 (2 marks): Evaluate lim (x→0) (e³ˣ − 1)/x.
Write (e³ˣ − 1)/x = 3 × (e³ˣ − 1)/(3x). As x → 0, 3x → 0, and lim (t→0) (eᵗ − 1)/t = 1. Hence the limit is 3 × 1 = 3.

#### Q3 (5 marks): Using the ε-δ definition, prove that lim (x→2) (3x − 1) = 5.
**Definition used:** lim (x→a) f(x) = L if for every ε > 0 there exists δ > 0 such that 0 < |x − a| < δ ⇒ |f(x) − L| < ε.

**Finding δ (rough work):** Here f(x) = 3x − 1, a = 2 and L = 5.
|f(x) − L| = |3x − 1 − 5| = |3x − 6| = 3|x − 2|.
We want 3|x − 2| < ε, which holds when |x − 2| < ε/3. This suggests δ = ε/3.

**Proof:** Let ε > 0 be given and take δ = ε/3 > 0. If 0 < |x − 2| < δ, then
|(3x − 1) − 5| = 3|x − 2| < 3 × (ε/3) = ε.
Since ε was arbitrary, the condition holds for every ε > 0.

**Conclusion:** lim (x→2) (3x − 1) = 5. Note that δ depends on ε: a smaller tolerance ε forces a smaller δ. For a linear function ax + b with a ≠ 0, the choice δ = ε/|a| always works.

#### Q4 (5 marks): Show that f(x) = |x − 1| is continuous but not differentiable at x = 1.
**The function:** f(x) = x − 1 for x ≥ 1 and f(x) = 1 − x for x < 1, with f(1) = 0.

**Continuity at x = 1:**
- Left limit: lim (x→1⁻) (1 − x) = 0.
- Right limit: lim (x→1⁺) (x − 1) = 0.
- f(1) = 0.
All three are equal, so f is continuous at x = 1.

**Differentiability at x = 1:**
- RHD = lim (h→0⁺) [f(1 + h) − f(1)]/h = lim h/h = 1.
- LHD = lim (h→0⁻) [f(1 + h) − f(1)]/h = lim (−h)/h = −1 (for h < 0, f(1 + h) = |h| = −h).
Since LHD = −1 and RHD = 1 are unequal, f′(1) does not exist.

**Conclusion:** f is continuous but not differentiable at x = 1. Geometrically, the graph is a V with its corner at (1, 0); no unique tangent exists at the corner. This shows that continuity does not imply differentiability.

#### Q5 (10 marks): (a) Find a and b so that f(x) = x² for x ≤ 1 and f(x) = ax + b for x > 1 is differentiable at x = 1. (b) Verify Rolle's theorem for g(x) = x² − 5x + 6 on [2, 3].
**Introduction:** A function is differentiable at a point only if it is continuous there and its left and right derivatives agree. Part (a) uses both conditions; part (b) checks the three hypotheses of Rolle's theorem and then finds c.

**(a) Condition 1: continuity at x = 1**
- f(1) = 1² = 1, and the left limit is also 1.
- Right limit: lim (x→1⁺) (ax + b) = a + b.
- Continuity requires a + b = 1. … (i)

**Condition 2: equal one-sided derivatives at x = 1**
- LHD = lim (h→0⁻) [(1 + h)² − 1]/h = lim (2h + h²)/h = lim (2 + h) = 2.
- RHD = lim (h→0⁺) [a(1 + h) + b − 1]/h. Using a + b = 1 from (i), the numerator is a + ah + b − 1 = ah, so RHD = a.
- Differentiability requires a = 2. … (ii)

From (i) and (ii): a = 2 and b = 1 − 2 = −1.

**Check:** For x > 1, f(x) = 2x − 1, which gives 1 at x = 1 and has slope 2, matching the slope 2x = 2 of x² at x = 1. So the two pieces join smoothly. Note that continuity alone would allow any a, b with a + b = 1; it is differentiability that fixes a = 2.

**(b) Rolle's theorem for g(x) = x² − 5x + 6 on [2, 3]**

Hypotheses:
1. g is a polynomial, so it is continuous on [2, 3].
2. g′(x) = 2x − 5 exists for all x, so g is differentiable on (2, 3).
3. g(2) = 4 − 10 + 6 = 0 and g(3) = 9 − 15 + 6 = 0, so g(2) = g(3).

All hypotheses hold, so there must be some c in (2, 3) with g′(c) = 0.

Finding c: g′(c) = 2c − 5 = 0 gives c = 5/2 = 2.5, which lies in (2, 3).

| Item | Value |
|---|---|
| g(2), g(3) | 0, 0 |
| g′(x) | 2x − 5 |
| c | 2.5 |

**Geometric meaning:** g(x) = (x − 2)(x − 3) is a parabola that cuts the x-axis at 2 and 3; its lowest point is at x = 2.5, where the tangent is horizontal.

**Conclusion:** (a) a = 2, b = −1; (b) Rolle's theorem is verified with c = 2.5.

### Quiz

Q: lim (x→0) (sin 5x)/x equals
A) 0
B) 1
C) 5
D) 1/5
ANS: C
EXP: (sin 5x)/x = 5 × (sin 5x)/(5x), and (sin 5x)/(5x) → 1, so the limit is 5.

Q: The function f(x) = |x| at x = 0 is
A) continuous and differentiable
B) continuous but not differentiable
C) differentiable but not continuous
D) neither continuous nor differentiable
ANS: B
EXP: Both one-sided limits equal 0 = f(0), but the left derivative is −1 and the right derivative is +1.

Q: lim (x→∞) (1 + 1/x)ˣ equals
A) e
B) 1
C) 0
D) ∞
ANS: A
EXP: This is a standard limit; it defines the number e ≈ 2.718.

Q: If f is differentiable at x = a, then f is
A) not defined at a
B) discontinuous at a
C) zero at a
D) continuous at a
ANS: D
EXP: Differentiability at a point always implies continuity at that point.

Q: In Lagrange's mean value theorem for f(x) = x² on [0, 2], the value of c is
A) 1
B) 1/2
C) 2
D) √2
ANS: A
EXP: The chord slope is (4 − 0)/2 = 2, and f′(c) = 2c = 2 gives c = 1.

Q: lim (x→1) (x³ − 1)/(x − 1) equals
A) 1
B) 3
C) 0
D) does not exist
ANS: B
EXP: Using lim (xⁿ − aⁿ)/(x − a) = n aⁿ⁻¹ with n = 3, a = 1 gives 3.

## Unit 2: Successive differentiation, Leibniz's theorem and Taylor's series

### Successive derivatives

If y = f(x), its derivative dy/dx is written y₁, the second derivative d²y/dx² is y₂, and the **nth derivative** dⁿy/dxⁿ is yₙ. Finding a general formula for yₙ is called **successive differentiation**. The idea is to differentiate two or three times, spot the pattern, and write it for n.

### Standard nth derivatives

| Function y | nth derivative yₙ |
|---|---|
| e^(ax) | aⁿ e^(ax) |
| (ax + b)ᵐ | m(m − 1)…(m − n + 1) aⁿ (ax + b)^(m − n) |
| 1/(ax + b) | (−1)ⁿ n! aⁿ / (ax + b)^(n + 1) |
| log(ax + b) | (−1)^(n − 1) (n − 1)! aⁿ / (ax + b)ⁿ |
| sin(ax + b) | aⁿ sin(ax + b + nπ/2) |
| cos(ax + b) | aⁿ cos(ax + b + nπ/2) |
| e^(ax) sin(bx + c) | rⁿ e^(ax) sin(bx + c + nθ), where r = √(a² + b²), θ = tan⁻¹(b/a) |

For a rational function, first split it into **partial fractions** and then apply the 1/(ax + b) formula to each part.

**Example:** Find yₙ for y = 1/(x² − 3x + 2).

**Solution:** x² − 3x + 2 = (x − 1)(x − 2), and 1/[(x − 1)(x − 2)] = 1/(x − 2) − 1/(x − 1). Using the table with a = 1:
yₙ = (−1)ⁿ n! [1/(x − 2)^(n + 1) − 1/(x − 1)^(n + 1)].

### Leibniz's theorem

**Leibniz's theorem** gives the nth derivative of a product. If u and v have derivatives up to order n, then

(uv)ₙ = ⁿC₀ uₙ v + ⁿC₁ uₙ₋₁ v₁ + ⁿC₂ uₙ₋₂ v₂ + … + ⁿCₙ u vₙ.

It looks like the binomial expansion, with powers replaced by orders of derivatives. It has n + 1 terms. Choose v to be the factor whose derivatives vanish quickly (a polynomial), so most terms drop out.

**Example:** Find yₙ for y = x² eˣ.

**Solution:** Take u = eˣ and v = x². Then uₖ = eˣ for every k, v₁ = 2x, v₂ = 2 and v₃ = 0. So
yₙ = eˣ·x² + n·eˣ·2x + [n(n − 1)/2]·eˣ·2 = eˣ [x² + 2nx + n(n − 1)].
Check with n = 1: eˣ(x² + 2x), which is the product rule result.

### Leibniz's theorem with a differential equation

A common exam pattern: given y, (1) form a relation between y, y₁ and y₂ by differentiating, (2) apply Leibniz's theorem n times to that relation to get a recurrence between yₙ₊₂, yₙ₊₁ and yₙ, and (3) put x = 0 to find yₙ(0). These values are exactly what Maclaurin's series needs, so this unit links the two topics.

### Taylor's and Maclaurin's series

**Taylor's theorem** (series form): if f has derivatives of all orders near a, then

f(x) = f(a) + (x − a) f′(a) + (x − a)²/2! f″(a) + (x − a)³/3! f‴(a) + …

Writing x = a + h gives f(a + h) = f(a) + h f′(a) + h²/2! f″(a) + … . Taking a = 0 gives **Maclaurin's series**:

f(x) = f(0) + x f′(0) + x²/2! f″(0) + x³/3! f‴(0) + …

A finite form stops after n terms and adds a remainder; Lagrange's form of the remainder is Rₙ = (x − a)ⁿ/n! f⁽ⁿ⁾(c) for some c between a and x.

| Function | Maclaurin series | Valid for |
|---|---|---|
| eˣ | 1 + x + x²/2! + x³/3! + … | all x |
| sin x | x − x³/3! + x⁵/5! − … | all x |
| cos x | 1 − x²/2! + x⁴/4! − … | all x |
| log(1 + x) | x − x²/2 + x³/3 − … | −1 < x ≤ 1 |
| (1 + x)ᵐ | 1 + mx + m(m − 1)x²/2! + … | |x| < 1 |
| tan x | x + x³/3 + 2x⁵/15 + … | |x| < π/2 |

**Example:** Expand f(x) = x³ − 2x² + 3x + 5 in powers of (x − 2).

**Solution:** f(2) = 8 − 8 + 6 + 5 = 11. f′(x) = 3x² − 4x + 3, so f′(2) = 7. f″(x) = 6x − 4, so f″(2) = 8. f‴(x) = 6, and higher derivatives are 0. Hence
f(x) = 11 + 7(x − 2) + (8/2!)(x − 2)² + (6/3!)(x − 2)³ = 11 + 7(x − 2) + 4(x − 2)² + (x − 2)³.
Check at x = 3: the left side is 27 − 18 + 9 + 5 = 23 and the right side is 11 + 7 + 4 + 1 = 23.

**Key points to remember**

- Learn the table of standard nth derivatives; most problems reduce to it.
- Split rational functions into partial fractions before finding yₙ.
- Leibniz's theorem has n + 1 terms; take the polynomial factor as v.
- To find yₙ(0), form a differential equation, differentiate it n times by Leibniz, then put x = 0.
- Maclaurin's series is Taylor's series about a = 0.
- Always state the range of x where a series is valid.

### Exam questions

#### Q1 (2 marks): Find the nth derivative of e^(3x + 2).
Differentiating once gives 3e^(3x + 2), twice gives 3²e^(3x + 2), and each further differentiation brings down another factor 3. Hence yₙ = 3ⁿ e^(3x + 2).

#### Q2 (2 marks): State Leibniz's theorem for the nth derivative of a product.
If u and v are functions of x having derivatives up to order n, then (uv)ₙ = ⁿC₀ uₙ v + ⁿC₁ uₙ₋₁ v₁ + ⁿC₂ uₙ₋₂ v₂ + … + ⁿCᵣ uₙ₋ᵣ vᵣ + … + ⁿCₙ u vₙ, where suffixes denote orders of derivatives. The expansion has n + 1 terms.

#### Q3 (5 marks): Find the nth derivative of y = x / [(x − 1)(x + 2)].
**Step 1: Partial fractions.** Write x/[(x − 1)(x + 2)] = A/(x − 1) + B/(x + 2), so x = A(x + 2) + B(x − 1).
- Put x = 1: 1 = 3A, so A = 1/3.
- Put x = −2: −2 = −3B, so B = 2/3.
Hence y = (1/3)·1/(x − 1) + (2/3)·1/(x + 2).

**Step 2: Standard result.** For 1/(ax + b), the nth derivative is (−1)ⁿ n! aⁿ/(ax + b)^(n + 1). Here a = 1 in both terms.

**Step 3: Apply.**
yₙ = (1/3)(−1)ⁿ n!/(x − 1)^(n + 1) + (2/3)(−1)ⁿ n!/(x + 2)^(n + 1)
= [(−1)ⁿ n!/3] [1/(x − 1)^(n + 1) + 2/(x + 2)^(n + 1)].

**Check with n = 1:** the formula gives −(1/3)[1/(x − 1)² + 2/(x + 2)²]. At x = 0 this is −(1/3)(1 + 1/2) = −1/2. Directly, y = x/(x² + x − 2), so y′ = [(x² + x − 2) − x(2x + 1)]/(x² + x − 2)² = (−x² − 2)/(x² + x − 2)², which at x = 0 is −2/4 = −1/2. The answers agree.

#### Q4 (5 marks): Using Maclaurin's series, expand eˣ cos x up to the term in x⁴.
**Method:** Multiply the known series of eˣ and cos x and collect powers of x.

eˣ = 1 + x + x²/2 + x³/6 + x⁴/24 + …
cos x = 1 − x²/2 + x⁴/24 − …

**Collecting terms:**
- Constant: 1 × 1 = 1.
- x: x × 1 = x.
- x²: (x²/2)(1) + (1)(−x²/2) = 0.
- x³: (x³/6)(1) + (x)(−x²/2) = x³/6 − x³/2 = −x³/3.
- x⁴: (x⁴/24)(1) + (x²/2)(−x²/2) + (1)(x⁴/24) = x⁴/24 − x⁴/4 + x⁴/24 = (1 − 6 + 1)x⁴/24 = −x⁴/6.

**Result:** eˣ cos x = 1 + x − x³/3 − x⁴/6 + …

**Check by derivatives:** if f = eˣ cos x, then f′ = eˣ(cos x − sin x), f″ = −2eˣ sin x, f‴ = −2eˣ(sin x + cos x) and f⁗ = −4eˣ cos x. At x = 0 these are 1, 1, 0, −2, −4, giving 1 + x + 0 − 2x³/6 − 4x⁴/24, the same series.

#### Q5 (10 marks): If y = e^(a sin⁻¹x), prove that (1 − x²)yₙ₊₂ − (2n + 1)x yₙ₊₁ − (n² + a²)yₙ = 0. Hence find yₙ(0) and the Maclaurin series of y up to x⁴.
**Introduction:** We first find a second-order relation satisfied by y, then differentiate it n times with Leibniz's theorem, and finally put x = 0.

**Step 1: First derivative.**
y₁ = e^(a sin⁻¹x) × a/√(1 − x²) = ay/√(1 − x²).
So √(1 − x²) y₁ = ay. Squaring: (1 − x²) y₁² = a² y².

**Step 2: Second-order relation.** Differentiate with respect to x:
(1 − x²)·2y₁y₂ − 2x y₁² = 2a² y y₁.
Divide by 2y₁ (y₁ ≠ 0):
(1 − x²) y₂ − x y₁ − a² y = 0. … (1)

**Step 3: Differentiate (1) n times by Leibniz's theorem.**
- For (1 − x²)y₂: take u = y₂ and v = 1 − x², with v₁ = −2x, v₂ = −2, v₃ = 0. The nth derivative is (1 − x²)yₙ₊₂ + n(−2x)yₙ₊₁ + [n(n − 1)/2] × (−2)yₙ = (1 − x²)yₙ₊₂ − 2nx yₙ₊₁ − n(n − 1)yₙ.
- For x y₁: u = y₁, v = x. The nth derivative is x yₙ₊₁ + n yₙ.
- For a² y: a² yₙ.

Substituting into (1):
(1 − x²)yₙ₊₂ − 2nx yₙ₊₁ − n(n − 1)yₙ − x yₙ₊₁ − n yₙ − a² yₙ = 0
(1 − x²)yₙ₊₂ − (2n + 1)x yₙ₊₁ − (n² − n + n + a²)yₙ = 0
(1 − x²)yₙ₊₂ − (2n + 1)x yₙ₊₁ − (n² + a²)yₙ = 0. Hence proved.

**Step 4: Values at x = 0.**
- y(0) = e⁰ = 1.
- y₁(0) = a·1/1 = a.
- From (1) at x = 0: y₂(0) = a² y(0) = a².
- From the recurrence at x = 0: yₙ₊₂(0) = (n² + a²) yₙ(0).

| n | Recurrence | Value |
|---|---|---|
| 1 | y₃(0) = (1 + a²) y₁(0) | a(1 + a²) |
| 2 | y₄(0) = (4 + a²) y₂(0) | a²(a² + 4) |
| 3 | y₅(0) = (9 + a²) y₃(0) | a(1 + a²)(9 + a²) |

In general, for even n: yₙ(0) = a²(a² + 2²)(a² + 4²)…(a² + (n − 2)²); for odd n: yₙ(0) = a(a² + 1²)(a² + 3²)…(a² + (n − 2)²).

**Step 5: Maclaurin series.**
y = y(0) + x y₁(0) + x²/2! y₂(0) + x³/3! y₃(0) + x⁴/4! y₄(0) + …
e^(a sin⁻¹x) = 1 + ax + a²x²/2! + a(1 + a²)x³/3! + a²(a² + 4)x⁴/4! + …

**Conclusion:** The recurrence is proved, yₙ(0) follows from yₙ₊₂(0) = (n² + a²)yₙ(0), and the series above gives y near x = 0. As a check, with a = 1 and x = 0.02 the series gives 1.0202 to four decimal places, matching e^(sin⁻¹0.02).

### Quiz

Q: The nth derivative of sin 2x is
A) 2ⁿ cos(2x + nπ/2)
B) 2ⁿ sin 2x
C) 2ⁿ sin(2x + nπ/2)
D) n! sin(2x + nπ)
ANS: C
EXP: Each differentiation multiplies by 2 and adds π/2 to the angle, so yₙ = 2ⁿ sin(2x + nπ/2).

Q: The coefficient of x³ in the Maclaurin series of sin x is
A) −1/6
B) 1/6
C) 1/3
D) 0
ANS: A
EXP: sin x = x − x³/3! + …, and 3! = 6, so the coefficient is −1/6.

Q: The expansion of (uv)ₙ by Leibniz's theorem has how many terms?
A) n − 1
B) n
C) 2n
D) n + 1
ANS: D
EXP: The terms correspond to ⁿC₀, ⁿC₁, …, ⁿCₙ, which are n + 1 in number.

Q: The nth derivative of log x is
A) (−1)ⁿ n!/xⁿ⁺¹
B) (−1)ⁿ⁻¹ (n − 1)!/xⁿ
C) (n − 1)!/xⁿ
D) 1/xⁿ
ANS: B
EXP: Using log(ax + b) with a = 1, b = 0 gives (−1)ⁿ⁻¹ (n − 1)!/xⁿ; for n = 1 this is 1/x.

Q: The coefficient of x² in the Maclaurin series of e^(2x) is
A) 2
B) 4
C) 1
D) 1/2
ANS: A
EXP: e^(2x) = 1 + 2x + (2x)²/2! + …, and (4x²)/2 = 2x².

Q: Taylor's series of f(x) about x = a becomes Maclaurin's series when
A) a = 1
B) a = ∞
C) a = 0
D) f(a) = 0
ANS: C
EXP: Maclaurin's series is the special case of Taylor's series expanded about the origin.

## Unit 3: Curve tracing, asymptotes and curvature

### Asymptotes

An **asymptote** is a straight line that the curve approaches as a point on the curve moves to infinity: the distance between the curve and the line tends to zero.

**For y = f(x):**
- **Vertical asymptote** x = a if f(x) → ±∞ as x → a.
- **Horizontal asymptote** y = b if f(x) → b as x → ±∞.
- **Oblique asymptote** y = mx + c, where m = lim (x→∞) y/x and c = lim (x→∞) (y − mx).

**Example:** Find the asymptotes of y = (x² + 1)/(x − 1).

**Solution:** Dividing, y = x + 1 + 2/(x − 1). As x → 1, y → ±∞, so x = 1 is a vertical asymptote. As x → ±∞, 2/(x − 1) → 0, so y = x + 1 is an oblique asymptote. There is no horizontal asymptote.

**For an algebraic curve f(x, y) = 0:**
- **Parallel to the x-axis:** equate to zero the coefficient of the highest power of x.
- **Parallel to the y-axis:** equate to zero the coefficient of the highest power of y.
- **Oblique:** put y = mx + c. Let φₙ(m) be the value of the highest-degree terms with x = 1, y = m, and φₙ₋₁(m) that of the next-highest. Solve φₙ(m) = 0 for m, then c = −φₙ₋₁(m)/φₙ′(m).

**Example:** Find the asymptote of the folium x³ + y³ = 3axy.

**Solution:** φ₃(m) = 1 + m³ and φ₂(m) = −3am. φ₃(m) = 0 gives the real root m = −1. c = −φ₂(m)/φ₃′(m) = 3am/(3m²) = a/m = −a. So the asymptote is y = −x − a, that is x + y + a = 0. The highest powers x³ and y³ have constant coefficients, so there are no asymptotes parallel to the axes.

### Curve tracing (Cartesian curves)

To sketch f(x, y) = 0 without plotting many points, check these in order:

1. **Symmetry:** only even powers of y ⇒ symmetric about the x-axis; only even powers of x ⇒ about the y-axis; unchanged when (x, y) → (−x, −y) ⇒ about the origin (opposite quadrants); unchanged when x and y are interchanged ⇒ about the line y = x.
2. **Origin:** if there is no constant term, the curve passes through (0, 0). The **tangents at the origin** come from equating the lowest-degree terms to zero.
3. **Intercepts:** put y = 0 and x = 0.
4. **Region:** find where y is real (for example, where y² ≥ 0) and where the curve cannot exist.
5. **Asymptotes** as above.
6. **Special points:** at the origin, two real distinct tangents give a **node**, two coincident tangents with the curve on one side give a **cusp**, and imaginary tangents give an isolated point (**conjugate point**).

**Example:** Trace the cissoid y²(a − x) = x³, a > 0.

**Solution:**
- Only y² appears, so the curve is symmetric about the x-axis.
- No constant term, so it passes through the origin. Lowest-degree terms: ay² = 0, so y = 0 twice. Both branches touch the x-axis at O, which is a cusp.
- y² = x³/(a − x) ≥ 0 needs 0 ≤ x < a; no part lies left of the y-axis or at x ≥ a.
- The coefficient of y² is (a − x), so x = a is a vertical asymptote: y → ±∞ as x → a⁻.
- Shape: two symmetric branches leave the origin along the x-axis and rise towards the line x = a.

### Curvature

**Curvature** κ measures how fast a curve bends: it is the rate of turning of the tangent with respect to arc length, κ = dψ/ds. The **radius of curvature** is ρ = 1/κ. A straight line has κ = 0; a circle of radius r has κ = 1/r everywhere.

| Curve form | Radius of curvature ρ |
|---|---|
| y = f(x) | (1 + y₁²)^(3/2) / |y₂| |
| x = x(t), y = y(t) | (x′² + y′²)^(3/2) / |x′y″ − y′x″| |

The **centre of curvature** for y = f(x) is X = x − y₁(1 + y₁²)/y₂, Y = y + (1 + y₁²)/y₂.

**Example:** Find ρ and the centre of curvature of y = x² at (1, 1).

**Solution:** y₁ = 2x = 2 and y₂ = 2. ρ = (1 + 4)^(3/2)/2 = 5√5/2 ≈ 5.59. Centre: X = 1 − 2(5)/2 = −4 and Y = 1 + 5/2 = 7/2. Check: the distance from (1, 1) to (−4, 7/2) is √(25 + 6.25) = √31.25 ≈ 5.59, equal to ρ.

**Example:** For the ellipse x = a cos t, y = b sin t, find ρ at t = 0.

**Solution:** x′ = −a sin t, y′ = b cos t, x″ = −a cos t, y″ = −b sin t. At t = 0: x′ = 0, y′ = b, x″ = −a, y″ = 0. So ρ = (b²)^(3/2)/|0 − b(−a)| = b³/(ab) = b²/a.

**Key points to remember**

- Asymptotes parallel to the x-axis come from the coefficient of the highest power of x, and those parallel to the y-axis from the highest power of y.
- For oblique asymptotes: φₙ(m) = 0 and c = −φₙ₋₁(m)/φₙ′(m).
- Tangents at the origin come from the lowest-degree terms.
- A cusp has coincident tangents; a node has two distinct real tangents.
- ρ = (1 + y₁²)^(3/2)/|y₂|; curvature is 1/ρ.

### Exam questions

#### Q1 (2 marks): Define curvature and radius of curvature.
Curvature at a point of a curve is the rate at which the tangent turns with respect to arc length, κ = dψ/ds, where ψ is the angle the tangent makes with the x-axis. The radius of curvature is its reciprocal, ρ = 1/κ; for y = f(x), ρ = (1 + y₁²)^(3/2)/|y₂|.

#### Q2 (2 marks): Find the asymptotes parallel to the axes of x²y² = a²(x² + y²).
Write the curve as x²(y² − a²) − a²y² = 0. The coefficient of the highest power of x (x²) is y² − a², so y = ±a are asymptotes parallel to the x-axis. Similarly, y²(x² − a²) − a²x² = 0 shows x = ±a are asymptotes parallel to the y-axis.

#### Q3 (5 marks): Find the radius of curvature of the rectangular hyperbola xy = c² at the point (c, c).
**Formula:** For y = f(x), ρ = (1 + y₁²)^(3/2)/|y₂|.

**Derivatives:** y = c²/x.
- y₁ = −c²/x². At x = c: y₁ = −c²/c² = −1.
- y₂ = 2c²/x³. At x = c: y₂ = 2c²/c³ = 2/c.

**Substitution:**
ρ = (1 + (−1)²)^(3/2)/(2/c) = 2^(3/2) × c/2 = 2√2 c/2 = √2 c.

**Interpretation:** At (c, c), the vertex of the branch in the first quadrant, the hyperbola bends like a circle of radius √2 c. Since the slope there is −1, the normal is along the line y = x, and the centre of curvature lies on y = x at distance √2 c from (c, c), at (2c, 2c).

**Check of the centre:** X = c − (−1)(2)/(2/c) = c + c = 2c and Y = c + 2/(2/c) = 2c. The distance from (c, c) to (2c, 2c) is √(c² + c²) = √2 c, matching ρ.

**Answer:** ρ = √2 c.

#### Q4 (5 marks): Find all the asymptotes of the curve x³ − x²y + y² = 0.
**Asymptotes parallel to the axes:**
- Highest power of y is y², with coefficient 1 (a non-zero constant), so there is no asymptote parallel to the y-axis.
- Highest power of x is x³, with coefficient 1, so there is no asymptote parallel to the x-axis.

**Oblique asymptotes:** Put x = 1, y = m in each group of terms.
- Third-degree terms: x³ − x²y gives φ₃(m) = 1 − m.
- Second-degree terms: y² gives φ₂(m) = m².

φ₃(m) = 0 gives m = 1.
φ₃′(m) = −1, so c = −φ₂(m)/φ₃′(m) = −(1)/(−1) = 1.

**Asymptote:** y = x + 1.

**Check:** Put y = x + c + (smaller terms) into the equation: x³ − x²(x + c + …) + (x + c)² = −cx² + x² + (lower powers). For the x² terms to cancel as x → ∞ we need c = 1, which confirms the result.

**Answer:** The only asymptote is y = x + 1. The curve also passes through the origin, where the lowest-degree term y² = 0 gives a cusp along the x-axis.

#### Q5 (10 marks): Trace the curve y²(a + x) = x²(a − x), a > 0, stating all the steps.
**Introduction:** This curve is called the strophoid. We trace it by the standard steps: symmetry, origin, intercepts, region, asymptotes and shape.

**Rewritten form:** y² = x²(a − x)/(a + x). Expanded: ay² + xy² = ax² − x³.

**1. Symmetry.** Only even powers of y occur, so the curve is symmetric about the x-axis. Replacing x by −x changes the equation, so it is not symmetric about the y-axis.

**2. Origin and tangents there.** There is no constant term, so the curve passes through (0, 0). The lowest-degree (second-degree) terms are ay² − ax². Equating to zero: y² = x², so y = x and y = −x. Two real, distinct tangents mean the origin is a **node**: the curve crosses itself there.

**3. Intercepts.**
- y = 0 gives x²(a − x) = 0, so x = 0 or x = a. The curve meets the x-axis at O and at A(a, 0).
- x = 0 gives y² = 0, so the curve meets the y-axis only at O.
- Tangent at A: near x = a, y² ≈ a²(a − x)/(2a), which is like a parabola opening to the left, so the tangent at A is vertical (x = a).

**4. Region of existence.** y² ≥ 0 needs (a − x)/(a + x) ≥ 0, which holds for −a < x ≤ a. So no part of the curve lies to the right of x = a or to the left of x = −a.

| Interval | Sign of y² | Curve exists? |
|---|---|---|
| x > a | negative | no |
| 0 ≤ x ≤ a | ≥ 0 | yes (loop) |
| −a < x < 0 | > 0 | yes (branches) |
| x ≤ −a | negative or undefined | no |

**5. Asymptotes.** The coefficient of the highest power of y (y²) is a + x, so x = −a is an asymptote parallel to the y-axis. Indeed y² → ∞ as x → −a⁺. The highest power of x is x³ with constant coefficient −1, so no asymptote is parallel to the x-axis. For oblique asymptotes, φ₃(m) = m² + 1 has no real root, so there are none.

**6. Shape.**
- Between x = 0 and x = a the curve forms a **loop**: it starts at O along y = x (above) and y = −x (below), widens, and closes at A(a, 0) with a vertical tangent.
- For −a < x < 0, y² is positive and grows without bound as x → −a. So two branches leave O along the tangents y = −x (upper) and y = x (lower) and run off to infinity, approaching the line x = −a from the right, one upwards and one downwards.

**Description of the sketch:** A loop to the right of the origin closing at (a, 0), and two infinite branches to the left of the origin hugging the vertical line x = −a, the whole figure symmetric about the x-axis with a node at O.

**Conclusion:** The strophoid has a node at the origin with tangents y = ±x, a loop on 0 ≤ x ≤ a, and the vertical asymptote x = −a.

### Quiz

Q: The curvature of a straight line is
A) 1
B) infinite
C) undefined
D) 0
ANS: D
EXP: A straight line does not bend; y₂ = 0 gives κ = 0 (its radius of curvature is infinite).

Q: The radius of curvature at any point of a circle of radius 5 cm is
A) 5 cm
B) 1/5 cm
C) 10 cm
D) 25 cm
ANS: A
EXP: A circle bends uniformly and its radius of curvature equals its radius.

Q: If the equation of a curve contains only even powers of y, the curve is symmetric about
A) the y-axis
B) the x-axis
C) the line y = x
D) the origin only
ANS: B
EXP: Replacing y by −y leaves the equation unchanged, so the curve is its own mirror image in the x-axis.

Q: The vertical asymptote of y = 1/(x − 3) is
A) y = 3
B) x = 0
C) x = 3
D) y = 0
ANS: C
EXP: y → ±∞ as x → 3; y = 0 is the horizontal asymptote.

Q: The tangents at the origin to the curve y² = x²(1 + x) are
A) y = ±x
B) y = 0 only
C) x = 0 only
D) y = ±2x
ANS: A
EXP: The lowest-degree terms give y² = x², so y = x and y = −x (a node).

Q: The oblique asymptote of y = (x² + 1)/x is
A) y = x + 1
B) y = 1
C) x = 0
D) y = x
ANS: D
EXP: y = x + 1/x, and 1/x → 0 as x → ∞, so y = x; x = 0 is a vertical asymptote, not oblique.

## Unit 4: Reduction formulae and applications of integration

### Reduction formulae

A **reduction formula** expresses an integral Iₙ, which depends on a whole number n, in terms of a similar integral with a smaller index (Iₙ₋₁ or Iₙ₋₂). Applying it repeatedly brings the integral down to I₀ or I₁, which are easy. Reduction formulae are usually obtained by integration by parts.

| Integral Iₙ | Reduction formula |
|---|---|
| ∫ xⁿ eˣ dx | xⁿ eˣ − n Iₙ₋₁ |
| ∫ sinⁿx dx | −sinⁿ⁻¹x cos x / n + [(n − 1)/n] Iₙ₋₂ |
| ∫ cosⁿx dx | cosⁿ⁻¹x sin x / n + [(n − 1)/n] Iₙ₋₂ |
| ∫ tanⁿx dx | tanⁿ⁻¹x / (n − 1) − Iₙ₋₂ |

### Wallis-type results

Putting limits 0 to π/2 in the sine and cosine formulae, the first term vanishes, so Iₙ = [(n − 1)/n] Iₙ₋₂. With I₀ = π/2 and I₁ = 1:

∫₀^(π/2) sinⁿx dx = ∫₀^(π/2) cosⁿx dx = [(n − 1)(n − 3)…]/[n(n − 2)…] × k,

where k = π/2 if n is even and k = 1 if n is odd (the product stops at 1 or 2).

For a product, ∫₀^(π/2) sinᵐx cosⁿx dx = [(m − 1)(m − 3)… × (n − 1)(n − 3)…] / [(m + n)(m + n − 2)…] × k, with k = π/2 only when m and n are both even, and k = 1 otherwise.

**Example:** Evaluate ∫₀^(π/2) sin⁶x dx and ∫₀^(π/2) sin⁴x cos²x dx.

**Solution:** ∫ sin⁶x = (5/6)(3/4)(1/2)(π/2) = 15π/96 = 5π/32. For the product, m = 4, n = 2 (both even): [(3·1)(1)]/(6·4·2) × π/2 = (3/48)(π/2) = π/32.

### Arc length

The length of the curve y = f(x) from x = a to x = b is

s = ∫ₐᵇ √(1 + (dy/dx)²) dx.

For x = x(t), y = y(t), s = ∫ √((dx/dt)² + (dy/dt)²) dt, and for a polar curve r = f(θ), s = ∫ √(r² + (dr/dθ)²) dθ.

**Example:** Find the length of y = (2/3)x^(3/2) from x = 0 to x = 3.

**Solution:** dy/dx = x^(1/2), so 1 + (dy/dx)² = 1 + x. s = ∫₀³ √(1 + x) dx = (2/3)[(1 + x)^(3/2)]₀³ = (2/3)(8 − 1) = 14/3 units.

### Area

The area between y = f(x) and y = g(x), with f(x) ≥ g(x) on [a, b], is A = ∫ₐᵇ [f(x) − g(x)] dx. First find where the curves meet; those x-values are the limits.

**Example:** Find the area between y = x and y = x².

**Solution:** They meet where x² = x, that is x = 0 and x = 1. On [0, 1], x ≥ x². A = ∫₀¹ (x − x²) dx = 1/2 − 1/3 = 1/6 square units.

### Volume and surface of revolution

When the arc y = f(x), a ≤ x ≤ b, turns once about the x-axis:

| Quantity | Formula |
|---|---|
| Volume (disc method) | V = π ∫ₐᵇ y² dx |
| Curved surface area | S = 2π ∫ₐᵇ y ds = 2π ∫ₐᵇ y √(1 + (dy/dx)²) dx |

About the y-axis, interchange the roles of x and y: V = π ∫ x² dy.

**Example:** Find the volume generated when y = √x, 0 ≤ x ≤ 4, turns about the x-axis.

**Solution:** V = π ∫₀⁴ x dx = π[x²/2]₀⁴ = 8π cubic units.

**Example:** Find the curved surface area when y = x, 0 ≤ x ≤ 1, turns about the x-axis.

**Solution:** dy/dx = 1, so ds = √2 dx. S = 2π ∫₀¹ x√2 dx = 2√2 π (1/2) = √2 π. This is a cone of radius 1 and slant height √2, and πrl = √2 π agrees.

**Key points to remember**

- Reduction formulae come from integration by parts; I₀ and I₁ end the chain.
- For 0 to π/2, multiply by π/2 only when the power (or both powers) is even.
- Arc length: ∫ √(1 + y₁²) dx; parametric: ∫ √(x′² + y′²) dt.
- Area between curves: integrate (upper − lower) between the meeting points.
- Volume about the x-axis: π ∫ y² dx; surface: 2π ∫ y ds.

### Exam questions

#### Q1 (2 marks): Evaluate ∫₀^(π/2) sin⁵x dx.
Using ∫₀^(π/2) sinⁿx dx = [(n − 1)(n − 3)…]/[n(n − 2)…] with k = 1 for odd n: ∫₀^(π/2) sin⁵x dx = (4/5)(2/3)(1) = 8/15.

#### Q2 (2 marks): Write the formulae for the volume and the curved surface area of the solid formed when y = f(x), a ≤ x ≤ b, revolves about the x-axis.
Volume V = π ∫ₐᵇ y² dx, obtained by adding thin discs of radius y and thickness dx. Curved surface area S = 2π ∫ₐᵇ y √(1 + (dy/dx)²) dx, obtained by adding thin bands of radius y and width ds.

#### Q3 (5 marks): Obtain a reduction formula for Iₙ = ∫ xⁿ eˣ dx and hence evaluate ∫ x³ eˣ dx.
**Derivation:** Integrate by parts with u = xⁿ (to be differentiated) and dv = eˣ dx (to be integrated), so du = n xⁿ⁻¹ dx and v = eˣ.
Iₙ = xⁿ eˣ − ∫ eˣ · n xⁿ⁻¹ dx = xⁿ eˣ − n Iₙ₋₁.

**Reduction formula:** Iₙ = xⁿ eˣ − n Iₙ₋₁, with I₀ = ∫ eˣ dx = eˣ.

**Evaluation for n = 3:**
- I₃ = x³eˣ − 3I₂
- I₂ = x²eˣ − 2I₁
- I₁ = xeˣ − I₀ = xeˣ − eˣ

Back-substituting:
I₂ = x²eˣ − 2xeˣ + 2eˣ
I₃ = x³eˣ − 3(x²eˣ − 2xeˣ + 2eˣ) = x³eˣ − 3x²eˣ + 6xeˣ − 6eˣ.

**Answer:** ∫ x³ eˣ dx = eˣ(x³ − 3x² + 6x − 6) + C.

**Check:** Differentiating eˣ(x³ − 3x² + 6x − 6) gives eˣ(x³ − 3x² + 6x − 6) + eˣ(3x² − 6x + 6) = eˣ x³, the integrand.

#### Q4 (5 marks): Find the volume of the solid generated by revolving the ellipse x²/a² + y²/b² = 1 about the x-axis.
**Set-up:** Revolving the upper half of the ellipse about the major axis (the x-axis) produces a solid called a prolate spheroid. From the equation, y² = b²(1 − x²/a²), and x runs from −a to a.

**Formula:** V = π ∫ y² dx.

**Calculation:** By symmetry about the y-axis, V = 2π ∫₀ᵃ b²(1 − x²/a²) dx.
∫₀ᵃ (1 − x²/a²) dx = [x − x³/(3a²)]₀ᵃ = a − a/3 = 2a/3.
So V = 2π b² (2a/3) = (4/3)π a b².

**Answer:** V = (4/3)π a b² cubic units.

**Check:** When a = b = r, the ellipse is a circle and the solid is a sphere; the formula gives (4/3)πr³, the volume of a sphere. Revolving instead about the y-axis would give (4/3)π a² b.

#### Q5 (10 marks): Derive the reduction formula for ∫ sinⁿx dx. Deduce the value of ∫₀^(π/2) sinⁿx dx and evaluate ∫₀^(π/2) sin⁸x dx and ∫₀^(π/2) sin⁷x dx.
**Introduction:** Let Iₙ = ∫ sinⁿx dx, n ≥ 2. We split sinⁿx = sinⁿ⁻¹x · sin x and integrate by parts.

**Step 1: Integration by parts.** Take u = sinⁿ⁻¹x and dv = sin x dx, so du = (n − 1) sinⁿ⁻²x cos x dx and v = −cos x.
Iₙ = −sinⁿ⁻¹x cos x + (n − 1) ∫ sinⁿ⁻²x cos²x dx.

**Step 2: Use cos²x = 1 − sin²x.**
Iₙ = −sinⁿ⁻¹x cos x + (n − 1) ∫ sinⁿ⁻²x dx − (n − 1) ∫ sinⁿx dx
Iₙ = −sinⁿ⁻¹x cos x + (n − 1) Iₙ₋₂ − (n − 1) Iₙ.

**Step 3: Collect Iₙ.**
Iₙ + (n − 1)Iₙ = n Iₙ = −sinⁿ⁻¹x cos x + (n − 1) Iₙ₋₂.
**Reduction formula:** Iₙ = −sinⁿ⁻¹x cos x / n + [(n − 1)/n] Iₙ₋₂.

**Step 4: Definite integral from 0 to π/2.** Let Jₙ = ∫₀^(π/2) sinⁿx dx. The term sinⁿ⁻¹x cos x is 0 at x = π/2 (cos x = 0) and at x = 0 (sin x = 0, n ≥ 2). So
Jₙ = [(n − 1)/n] Jₙ₋₂, with J₀ = π/2 and J₁ = ∫₀^(π/2) sin x dx = 1.

Applying repeatedly:
- n even: Jₙ = [(n − 1)/n][(n − 3)/(n − 2)]…(1/2)(π/2).
- n odd: Jₙ = [(n − 1)/n][(n − 3)/(n − 2)]…(2/3)(1).

**Step 5: Evaluations.**

| Integral | Working | Value |
|---|---|---|
| ∫₀^(π/2) sin⁸x dx | (7/8)(5/6)(3/4)(1/2)(π/2) = (105/384)(π/2) | 35π/256 |
| ∫₀^(π/2) sin⁷x dx | (6/7)(4/5)(2/3)(1) = 48/105 | 16/35 |

Simplifying: 105/384 = 35/128, so J₈ = 35π/256 ≈ 0.4295. And 48/105 = 16/35 ≈ 0.4571.

**Remark:** Because sin x and cos x take the same values on [0, π/2] in reverse order, ∫₀^(π/2) cosⁿx dx has the same value; for example ∫₀^(π/2) cos⁸x dx = 35π/256.

**Conclusion:** The reduction formula Iₙ = −sinⁿ⁻¹x cos x/n + [(n − 1)/n]Iₙ₋₂ leads to the Wallis-type product, giving 35π/256 for the eighth power and 16/35 for the seventh.

### Quiz

Q: The value of ∫₀^(π/2) cos⁴x dx is
A) 3π/8
B) 3/8
C) 3π/16
D) π/4
ANS: C
EXP: (3/4)(1/2)(π/2) = 3π/16; the power is even, so the factor π/2 is included.

Q: The area enclosed between y = x and y = x² is
A) 1/2
B) 1/3
C) 1
D) 1/6
ANS: D
EXP: ∫₀¹ (x − x²) dx = 1/2 − 1/3 = 1/6.

Q: The volume generated by revolving y = √x, 0 ≤ x ≤ 4, about the x-axis is
A) 16π
B) 8π
C) 4π
D) 32π/3
ANS: B
EXP: V = π ∫₀⁴ x dx = π × 16/2 = 8π.

Q: If Iₙ = ∫ tanⁿx dx, then Iₙ equals
A) tanⁿ⁻¹x/(n − 1) − Iₙ₋₂
B) tanⁿ⁻¹x/(n − 1) + Iₙ₋₂
C) n tanⁿ⁻¹x − Iₙ₋₁
D) tanⁿ⁺¹x/(n + 1)
ANS: A
EXP: Writing tanⁿx = tanⁿ⁻²x(sec²x − 1) gives Iₙ = tanⁿ⁻¹x/(n − 1) − Iₙ₋₂.

Q: The arc length of y = f(x) from x = a to x = b is
A) ∫ₐᵇ (1 + y₁) dx
B) ∫ₐᵇ y₁² dx
C) π ∫ₐᵇ y² dx
D) ∫ₐᵇ √(1 + y₁²) dx
ANS: D
EXP: An element of arc is ds = √(dx² + dy²) = √(1 + y₁²) dx.

Q: The total length of the astroid x^(2/3) + y^(2/3) = a^(2/3) is
A) 4a
B) 6a
C) 2πa
D) 8a
ANS: B
EXP: With x = a cos³t, y = a sin³t, the quarter length is ∫₀^(π/2) 3a sin t cos t dt = 3a/2, so the whole length is 6a.

## Unit 5: Partial derivatives and first-order differential equations

### Partial derivatives

If u = f(x, y), the **partial derivative** ∂u/∂x is the derivative of u with respect to x when y is held constant; ∂u/∂y is defined similarly. Short forms: uₓ, u_y. Second-order derivatives are uₓₓ = ∂²u/∂x², u_yy, and the mixed derivatives uₓy and u_yx. When these mixed derivatives are continuous, they are equal (Schwarz's or Clairaut's theorem).

**Example:** For u = x³ + 3x²y + y³, find uₓ, u_y and verify uₓy = u_yx.

**Solution:** uₓ = 3x² + 6xy and u_y = 3x² + 3y². Then ∂/∂y (uₓ) = 6x and ∂/∂x (u_y) = 6x. Hence uₓy = u_yx = 6x.

### Homogeneous functions and Euler's theorem

u(x, y) is **homogeneous of degree n** if u(tx, ty) = tⁿ u(x, y) for all t > 0. For example, x³ + 3x²y + y³ has degree 3, and (x² + y²)/(x + y) has degree 1.

**Euler's theorem:** if u is homogeneous of degree n with continuous partial derivatives, then x uₓ + y u_y = n u.

Check with u = x³ + 3x²y + y³: x(3x² + 6xy) + y(3x² + 3y²) = 3x³ + 9x²y + 3y³ = 3u.

### Total derivative (chain rule)

If u = f(x, y) where x and y are functions of t, then du/dt = uₓ (dx/dt) + u_y (dy/dt).

**Example:** u = x²y with x = t², y = t³. Find du/dt.

**Solution:** du/dt = 2xy(2t) + x²(3t²) = 2t⁵(2t) + t⁴(3t²) = 4t⁶ + 3t⁶ = 7t⁶. Directly, u = t⁷, so du/dt = 7t⁶.

### Differential equations: basic terms

A **differential equation** is an equation involving derivatives of an unknown function. Its **order** is the order of the highest derivative; its **degree** is the power of that highest derivative after the equation is free of radicals and fractions in the derivatives. The **general solution** of a first-order equation contains one arbitrary constant; a **particular solution** fixes it using an initial condition.

### Variable separable

If dy/dx = f(x) g(y), separate and integrate: ∫ dy/g(y) = ∫ f(x) dx + C.

**Example:** Solve dy/dx = xy², y(0) = 1.

**Solution:** ∫ y⁻² dy = ∫ x dx gives −1/y = x²/2 + C. At x = 0, y = 1: −1 = C. So 1/y = 1 − x²/2, that is y = 2/(2 − x²).

### Linear equations

A **linear equation** has the form dy/dx + P(x) y = Q(x). Multiply by the **integrating factor** IF = e^(∫P dx); the left side becomes d/dx (y·IF), so

y · IF = ∫ Q · IF dx + C.

**Example:** Solve dy/dx + y/x = x².

**Solution:** P = 1/x, so IF = e^(log x) = x. Then xy = ∫ x³ dx = x⁴/4 + C, giving y = x³/4 + C/x.

An equation dy/dx + Py = Qyⁿ (**Bernoulli's equation**) becomes linear when we put z = y^(1 − n).

### Exact equations

M(x, y) dx + N(x, y) dy = 0 is **exact** if it is the total differential of some function, which happens exactly when ∂M/∂y = ∂N/∂x. The solution is

∫ M dx (treating y as constant) + ∫ (terms of N not containing x) dy = C.

**Example:** Solve (2xy + 3) dx + (x² + 4y) dy = 0.

**Solution:** ∂M/∂y = 2x = ∂N/∂x, so the equation is exact. ∫ M dx = x²y + 3x. The term of N without x is 4y, and ∫ 4y dy = 2y². Solution: x²y + 3x + 2y² = C.

| Type | Test | Method |
|---|---|---|
| Variable separable | dy/dx = f(x)g(y) | separate, integrate both sides |
| Linear | dy/dx + Py = Q | IF = e^(∫P dx) |
| Exact | M_y = Nₓ | ∫M dx + ∫(N terms free of x) dy = C |

**Key points to remember**

- Partial derivative: differentiate in one variable, hold the other constant.
- Mixed partials are equal when they are continuous.
- Euler's theorem: x uₓ + y u_y = n u for a homogeneous function of degree n.
- IF for a linear equation is e^(∫P dx); write the equation in standard form first.
- Always test exactness (M_y = Nₓ) before using the exact-equation method.

### Exam questions

#### Q1 (2 marks): If u = eˣ sin y, show that ∂²u/∂x² + ∂²u/∂y² = 0.
uₓ = eˣ sin y and uₓₓ = eˣ sin y. u_y = eˣ cos y and u_yy = −eˣ sin y. Adding, uₓₓ + u_yy = eˣ sin y − eˣ sin y = 0, so u satisfies Laplace's equation.

#### Q2 (2 marks): Define the order and degree of a differential equation and find them for (d²y/dx²)³ + (dy/dx)⁴ + y = 0.
The order is the order of the highest derivative present, and the degree is the power of that highest derivative when the equation is polynomial in its derivatives. Here the highest derivative is d²y/dx², raised to the power 3, so the order is 2 and the degree is 3.

#### Q3 (5 marks): Verify Euler's theorem for u = (x² + y²)/(x + y).
**Degree:** u(tx, ty) = t²(x² + y²)/[t(x + y)] = t u(x, y), so u is homogeneous of degree n = 1. Euler's theorem predicts x uₓ + y u_y = u.

**Partial derivatives (quotient rule):**
uₓ = [2x(x + y) − (x² + y²)]/(x + y)² = (x² + 2xy − y²)/(x + y)².
u_y = [2y(x + y) − (x² + y²)]/(x + y)² = (y² + 2xy − x²)/(x + y)².

**Left side:**
x uₓ + y u_y = [x³ + 2x²y − xy² + y³ + 2xy² − x²y]/(x + y)²
= [x³ + x²y + xy² + y³]/(x + y)².

**Simplify:** x³ + x²y + xy² + y³ = x²(x + y) + y²(x + y) = (x + y)(x² + y²).
So x uₓ + y u_y = (x + y)(x² + y²)/(x + y)² = (x² + y²)/(x + y) = u.

**Conclusion:** x uₓ + y u_y = 1·u, which verifies Euler's theorem with n = 1. As a numerical check at (1, 1): u = 1, uₓ = u_y = 2/4 = 1/2, so x uₓ + y u_y = 1 = u.

#### Q4 (5 marks): Solve dy/dx + y tan x = sec x.
**Identify the type:** This is linear, dy/dx + Py = Q, with P = tan x and Q = sec x.

**Integrating factor:** ∫ tan x dx = log sec x, so IF = e^(log sec x) = sec x.

**Solution formula:** y · IF = ∫ Q · IF dx + C
y sec x = ∫ sec x · sec x dx = ∫ sec²x dx = tan x + C.

**Simplify:** Multiply by cos x: y = tan x cos x + C cos x = sin x + C cos x.

**Check:** y′ = cos x − C sin x. Then y′ + y tan x = cos x − C sin x + (sin x + C cos x)(sin x/cos x) = cos x − C sin x + sin²x/cos x + C sin x = (cos²x + sin²x)/cos x = sec x. The equation is satisfied.

**Answer:** y = sin x + C cos x.

#### Q5 (10 marks): (a) Test for exactness and solve (eʸ + 1) cos x dx + eʸ sin x dy = 0. (b) A cup of tea at 90°C is kept in a room at 30°C and cools to 70°C in 5 minutes. Assuming Newton's law of cooling, find when it reaches 50°C.
**Introduction:** Part (a) uses the exactness test M_y = Nₓ; part (b) is a variable separable equation arising from Newton's law of cooling.

**(a) Exact equation**
M = (eʸ + 1) cos x and N = eʸ sin x.
- ∂M/∂y = eʸ cos x.
- ∂N/∂x = eʸ cos x.
Since ∂M/∂y = ∂N/∂x, the equation is exact.

Solution: ∫ M dx (y constant) = (eʸ + 1) ∫ cos x dx = (eʸ + 1) sin x. Every term of N contains x, so the second integral contributes nothing.

General solution: (eʸ + 1) sin x = C.

Check: d/dx of (eʸ + 1) sin x along a solution gives (eʸ + 1) cos x + eʸ sin x (dy/dx) = 0, which is the given equation.

**(b) Newton's law of cooling**
The rate of cooling is proportional to the excess of temperature over the surroundings:
dT/dt = −k(T − 30), k > 0.

Separate variables: dT/(T − 30) = −k dt. Integrating, log(T − 30) = −kt + c, so T − 30 = A e^(−kt).

At t = 0, T = 90: A = 60. So T = 30 + 60e^(−kt).

At t = 5, T = 70: 40 = 60e^(−5k), so e^(−5k) = 2/3 and k = (1/5) log(3/2).

For T = 50: 20 = 60e^(−kt), so e^(−kt) = 1/3 and kt = log 3.

t = log 3 / k = 5 log 3 / log(3/2) = 5 × 1.0986/0.4055 ≈ 13.55 minutes.

| Time (min) | Temperature (°C) |
|---|---|
| 0 | 90 |
| 5 | 70 |
| about 13.55 | 50 |

Note that the tea takes 5 minutes to fall the first 20 degrees but about 8.5 more minutes to fall the next 20, because cooling slows as the excess temperature shrinks.

**Conclusion:** (a) The solution is (eʸ + 1) sin x = C. (b) The tea reaches 50°C about 13.55 minutes (roughly 13 minutes 33 seconds) after it was placed in the room.

### Quiz

Q: If u = x²y, then ∂²u/∂x∂y equals
A) 2y
B) x²
C) 2x
D) 0
ANS: C
EXP: uₓ = 2xy, and differentiating with respect to y gives 2x.

Q: If u = x⁴ + y⁴ + x²y², then x ∂u/∂x + y ∂u/∂y equals
A) 2u
B) 4u
C) u
D) 0
ANS: B
EXP: Every term has degree 4, so by Euler's theorem the expression equals 4u.

Q: The integrating factor of dy/dx + (2/x)y = x is
A) x²
B) 2x
C) e²ˣ
D) 1/x²
ANS: A
EXP: IF = e^(∫2/x dx) = e^(2 log x) = x².

Q: The equation M dx + N dy = 0 is exact if
A) ∂M/∂x = ∂N/∂y
B) M = N
C) ∂M/∂x = −∂N/∂y
D) ∂M/∂y = ∂N/∂x
ANS: D
EXP: Exactness requires the cross partial derivatives to be equal, ∂M/∂y = ∂N/∂x.

Q: The general solution of dy/dx = y is
A) y = x + C
B) y = Ceˣ
C) y = Cx
D) y = e^(Cx)
ANS: B
EXP: Separating, dy/y = dx gives log y = x + c, so y = Ceˣ.

Q: The order of the equation d³y/dx³ + (dy/dx)² + y = 0 is
A) 1
B) 2
C) 6
D) 3
ANS: D
EXP: The highest derivative present is the third derivative, so the order is 3 (its degree is 1).
