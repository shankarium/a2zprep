# NDA Mathematics I: Algebra

This chapter and the four after it cover NDA Paper I (Class 11–12 mathematics). NDA asks 120 questions in 150 minutes, so speed matters: learn each formula with its standard shortcut and its common trap. Probability and statistics, trigonometry, and vectors with 3-D geometry carry the most questions, followed by functions, quadratic equations, series and complex numbers.

## Sets, Relations and Functions

**Sets.** A set is a well-defined collection. Write it in roster form {1, 2, 3} or set-builder form {x : x is a natural number less than 4}. The empty set ∅ has no elements; a set with n elements has **2ⁿ subsets** and **2ⁿ − 1 proper subsets**.

| Operation | Meaning | Key law |
|---|---|---|
| A ∪ B | elements in A or B | n(A ∪ B) = n(A) + n(B) − n(A ∩ B) |
| A ∩ B | elements in both | A ∩ (B ∪ C) = (A ∩ B) ∪ (A ∩ C) |
| A − B | in A but not in B | A − B = A ∩ B′ |
| A′ (complement) | in U but not in A | De Morgan: (A ∪ B)′ = A′ ∩ B′; (A ∩ B)′ = A′ ∪ B′ |
| A Δ B (symmetric difference) | in exactly one of A, B | A Δ B = (A − B) ∪ (B − A) |

For three sets: n(A ∪ B ∪ C) = n(A) + n(B) + n(C) − n(A∩B) − n(B∩C) − n(C∩A) + n(A∩B∩C).

**Cartesian product and relations.** A × B = {(a, b) : a ∈ A, b ∈ B}; if n(A) = m and n(B) = n, then n(A × B) = mn and the number of **relations from A to B is 2^(mn)**. A relation R on A is:

- **reflexive** if (a, a) ∈ R for every a;
- **symmetric** if (a, b) ∈ R ⇒ (b, a) ∈ R;
- **transitive** if (a, b), (b, c) ∈ R ⇒ (a, c) ∈ R;
- an **equivalence relation** if it is all three (for example, "is congruent to", or "a − b is divisible by 5" on integers).

**Functions.** A function f : A → B gives each element of A exactly one image in B. It is **one-one (injective)** if different inputs give different outputs, **onto (surjective)** if every element of B is an image, and **bijective** if both; only bijections have inverses. For n(A) = m and n(B) = n, the number of functions from A to B is **nᵐ**; if m = n, the number of bijections is **n!**.

- Domain of √(x − 2) is x ≥ 2; of 1/(x − 3) is x ≠ 3; of log(x) is x > 0.
- Composition: (f ∘ g)(x) = f(g(x)); in general f ∘ g ≠ g ∘ f.
- Even function: f(−x) = f(x) (x², cos x); odd function: f(−x) = −f(x) (x³, sin x).
- Greatest integer function [x]: the largest integer ≤ x, so [2.7] = 2 and [−2.3] = −3.

!!! tip "Trap"
    The number of relations on a set A with n elements is 2^(n²), not 2ⁿ. For n = 3 that is 2⁹ = 512.

!!! note "How NDA asks this"
    Counting questions (number of subsets, relations or functions), Venn-diagram word problems with three sets, checking whether a given relation is reflexive, symmetric or transitive, finding the domain or range of a function, and composing two functions. For a relation question, test each property on the smallest counter-example; one failure is enough to rule it out.


## Complex Numbers

A complex number is z = a + ib with i² = −1. The powers of i repeat in a cycle of four: i, −1, −i, 1. So i⁴ᵏ = 1, and iⁿ depends only on the remainder of n ÷ 4 (i¹⁰³ = i³ = −i).

- **Conjugate:** z̄ = a − ib; z z̄ = a² + b² = |z|².
- **Modulus:** |z| = √(a² + b²); |z₁z₂| = |z₁||z₂|; |z₁ + z₂| ≤ |z₁| + |z₂| (triangle inequality).
- **Argument:** θ with tan θ = b/a, chosen by quadrant; the principal value lies in (−π, π].
- **Polar form:** z = r(cos θ + i sin θ) = re^(iθ). Multiplying multiplies moduli and adds arguments.
- **De Moivre's theorem:** (cos θ + i sin θ)ⁿ = cos nθ + i sin nθ.
- **Division:** multiply numerator and denominator by the conjugate of the denominator.
- **Square root of a + ib:** solve (x + iy)² = a + ib, i.e. x² − y² = a and 2xy = b.

**Cube roots of unity.** The roots of z³ = 1 are 1, ω, ω², where ω = (−1 + i√3)/2. Key facts: **1 + ω + ω² = 0** and **ω³ = 1**, so ω⁴ = ω and ω² = ω̄.

**Locus questions.** |z − z₁| = r is a circle with centre z₁ and radius r; |z − z₁| = |z − z₂| is the perpendicular bisector of the segment joining z₁ and z₂.

!!! note "How NDA asks this"
    Powers of i, modulus and argument of a quotient, finding the square root of a + ib, using 1 + ω + ω² = 0 to simplify long expressions, and identifying the locus of z from a condition on |z − a|. For arguments, always mark the quadrant before taking tan⁻¹(b/a).


## Quadratic Equations

For ax² + bx + c = 0 (a ≠ 0), the roots are x = [−b ± √(b² − 4ac)] / 2a. The **discriminant** D = b² − 4ac decides their nature:

| D | Roots |
|---|---|
| D > 0 | real and unequal (rational if D is a perfect square and a, b, c are rational) |
| D = 0 | real and equal, x = −b/2a |
| D < 0 | complex conjugates (no real roots) |

- Sum of roots α + β = −b/a; product αβ = c/a.
- An equation with roots α, β: x² − (α + β)x + αβ = 0.
- Useful identities: α² + β² = (α + β)² − 2αβ; (α − β)² = (α + β)² − 4αβ; α³ + β³ = (α + β)³ − 3αβ(α + β).
- If α, β are roots, the equation with roots 1/α, 1/β is cx² + bx + a = 0 (coefficients reversed).
- **Common root:** two equations a₁x² + b₁x + c₁ = 0 and a₂x² + b₂x + c₂ = 0 share a root when (c₁a₂ − c₂a₁)² = (a₁b₂ − a₂b₁)(b₁c₂ − b₂c₁).
- **Sign of ax² + bx + c:** if D < 0, it has the sign of a for all real x.

!!! note "Equations in |x|"
    For |x|² − 5|x| + 6 = 0, solve for |x| first (|x| = 2 or 3), then x = ±2, ±3: four real roots. Always check that |x| comes out non-negative.

!!! note "How NDA asks this"
    Nature of roots from the discriminant, forming an equation whose roots are given functions of α and β, finding a parameter for which the roots are equal or real, and equations in |x|. Express every symmetric function of the roots through α + β and αβ before substituting.


## Sequences and Series

| Type | n-th term | Sum of n terms | Means |
|---|---|---|---|
| Arithmetic progression (AP) | a + (n − 1)d | (n/2)[2a + (n − 1)d] = (n/2)(first + last) | AM of a, b = (a + b)/2 |
| Geometric progression (GP) | arⁿ⁻¹ | a(rⁿ − 1)/(r − 1), r ≠ 1; to infinity a/(1 − r) if \|r\| < 1 | GM of a, b = √(ab) |
| Harmonic progression (HP) | reciprocals form an AP | no simple formula | HM of a, b = 2ab/(a + b) |

- For positive numbers, **AM ≥ GM ≥ HM**, and for two numbers GM² = AM × HM.
- Three numbers in AP: take a − d, a, a + d; in GP: a/r, a, ar.
- Σn = n(n + 1)/2; Σn² = n(n + 1)(2n + 1)/6; Σn³ = [n(n + 1)/2]².
- If each term of an AP is multiplied or increased by a constant, it stays an AP; in a GP, multiplying keeps it a GP.

!!! note "How NDA asks this"
    The n-th term or sum of an AP or GP, inserting arithmetic or geometric means between two numbers, sums of special series such as 1² + 2² + … + n², and AM–GM–HM comparisons. Choose the symmetric form (a − d, a, a + d) whenever three terms of an AP are involved.


## Permutations and Combinations

- **Fundamental principle:** if one task can be done in m ways and another in n ways, both together can be done in m × n ways.
- **Permutations** (order matters): ⁿPᵣ = n!/(n − r)!.
- **Combinations** (order does not matter): ⁿCᵣ = n!/[r!(n − r)!]; ⁿCᵣ = ⁿCₙ₋ᵣ; ⁿCᵣ + ⁿCᵣ₋₁ = ⁿ⁺¹Cᵣ.
- Arrangements of n objects with p alike of one kind and q of another: n!/(p! q!).
- **Circular arrangements** of n distinct objects: (n − 1)!; if clockwise and anticlockwise are the same (a necklace), (n − 1)!/2.
- Number of diagonals of an n-sided polygon: ⁿC₂ − n = n(n − 3)/2.
- Number of ways to choose at least one from n distinct items: 2ⁿ − 1.

!!! note "How NDA asks this"
    Word arrangements with repeated letters, arrangements with conditions (vowels together, never together), selections of committees with restrictions, circular arrangements, and counting diagonals or triangles from points. Decide first whether order matters; then handle restrictions by grouping ("together") or by subtracting from the total ("never together").


## Binomial Theorem

(a + b)ⁿ = Σ ⁿCᵣ aⁿ⁻ʳ bʳ, r = 0 to n. There are **n + 1 terms**.

- General term: **Tᵣ₊₁ = ⁿCᵣ aⁿ⁻ʳ bʳ**.
- Middle term: if n is even, the (n/2 + 1)-th term; if n is odd, the two terms (n + 1)/2 and (n + 3)/2.
- Sum of all binomial coefficients = 2ⁿ (put a = b = 1); sum of coefficients in odd places = sum in even places = 2ⁿ⁻¹.
- **Term independent of x** in (xᵖ + 1/x^q)ⁿ: write the power of x in Tᵣ₊₁ and set it to 0.
- Number of terms in (a + b + c)ⁿ is (n + 1)(n + 2)/2.

!!! tip "Worked example"
    Term independent of x in (x² + 1/x)⁶: Tᵣ₊₁ = ⁶Cᵣ x^(2(6 − r)) x^(−r) = ⁶Cᵣ x^(12 − 3r). Set 12 − 3r = 0, so r = 4 and the term is ⁶C₄ = 15.

!!! note "How NDA asks this"
    The general or middle term, the coefficient of a given power of x, the term independent of x, and sums of binomial coefficients. Write the power of x in Tᵣ₊₁ as a function of r and solve for r.


## Logarithms

If aˣ = N (a > 0, a ≠ 1, N > 0), then logₐN = x.

| Law | Formula |
|---|---|
| Product | logₐ(mn) = logₐm + logₐn |
| Quotient | logₐ(m/n) = logₐm − logₐn |
| Power | logₐ(mⁿ) = n logₐm |
| Change of base | logₐN = log N / log a; logₐb × log_b a = 1 |
| Special values | logₐ1 = 0; logₐa = 1; a^(logₐN) = N |

- Common logarithms use base 10; natural logarithms (ln) use base e ≈ 2.718.
- The **characteristic** of log₁₀N for N > 1 is one less than the number of digits before the decimal point (log 3456 has characteristic 3).
- Standard values: log 2 ≈ 0.3010, log 3 ≈ 0.4771, log 5 = 1 − log 2 ≈ 0.6990.

!!! note "How NDA asks this"
    Simplifying expressions with the laws, solving equations like log₂x + log₄x = 6 by converting to one base, and questions on the number of digits in a large power using log 2 and log 3.


## Number Systems: Binary and Decimal

NDA's algebra syllabus includes converting between the decimal (base 10) and binary (base 2) systems.

- **Decimal to binary:** divide repeatedly by 2 and read the remainders from bottom to top. 25 → 25, 12 r1, 6 r0, 3 r0, 1 r1, 0 r1 → **11001₂**.
- **Binary to decimal:** multiply each digit by its place value 2⁰, 2¹, 2², … from the right. 10110₂ = 16 + 4 + 2 = **22**.
- **Fractions to binary:** multiply the fractional part by 2 repeatedly and read the integer parts from top to bottom: 0.625 → 1.25 (1), 0.5 (0), 1.0 (1) → 0.101₂.
- Binary addition: 0 + 0 = 0, 0 + 1 = 1, 1 + 1 = 10 (write 0, carry 1), 1 + 1 + 1 = 11.

!!! note "How NDA asks this"
    Converting a number either way, adding two binary numbers, and occasionally converting a binary fraction. Write the place values 1, 2, 4, 8, 16, 32 … above the digits before adding.
