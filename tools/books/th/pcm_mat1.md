# Mathematics I: Algebra

Algebra carries the largest share of JEE Main mathematics: matrices and determinants (33 questions across the 2025 shifts), sequences and series (26), binomial theorem (24), permutations and combinations (21) and functions (21) were all in the top ten. The Air Force and Navy Agniveer tests ask the same chapters at Class 11–12 board level.

## Sets, Relations and Functions: Types and Counting

- **Sets:** finite, infinite, empty (∅), subset (A ⊆ B), power set P(A) with 2ⁿ elements. **Operations:** union, intersection, difference A − B, complement A′. **De Morgan:** (A ∪ B)′ = A′ ∩ B′, (A ∩ B)′ = A′ ∪ B′.
- **Counting:** n(A ∪ B) = n(A) + n(B) − n(A ∩ B); for three sets add n(A∩B∩C) after subtracting pairwise intersections. Use Venn diagrams for "only", "exactly two", "at least one" questions.
- **Cartesian product** A × B has n(A)·n(B) ordered pairs. A **relation** from A to B is any subset of A × B; number of relations 2^(mn).
- **Types of relations on A:** reflexive (aRa for all a), symmetric (aRb ⇒ bRa), transitive (aRb, bRc ⇒ aRc), **equivalence** (all three; it partitions A into equivalence classes). Number of reflexive relations on n elements = 2^(n² − n); symmetric = 2^(n(n+1)/2).
- **Functions:** each element of the domain has exactly one image.
    - **One-one (injective):** f(a) = f(b) ⇒ a = b (strictly monotonic functions are one-one). **Onto (surjective):** range = codomain. **Bijective** = both; only bijections have inverses.
    - Counts from a set of m to a set of n elements: total nᵐ; one-one ⁿPₘ (n ≥ m); onto (m ≥ n) by inclusion–exclusion: Σ(−1)ʳ ⁿCᵣ (n − r)ᵐ.
    - **Composition** (fog)(x) = f(g(x)); generally fog ≠ gof. **Inverse:** swap x and y and solve; graph of f⁻¹ is the reflection of f in y = x.
- **Domain and range:** denominators ≠ 0; under an even root ≥ 0; inside log > 0; for sin⁻¹ and cos⁻¹ the argument lies in [−1, 1].
- **Special functions:** modulus |x|; **greatest integer** [x] (floor; [−1.2] = −2); fractional part {x} = x − [x] ∈ [0, 1); signum; exponential and logarithmic.
- **Even** f(−x) = f(x) (symmetric about the y-axis); **odd** f(−x) = −f(x) (symmetric about the origin). Every function = even part + odd part.
- **Periodic functions:** sin and cos period 2π; tan π; |sin x| π; {x} period 1. Period of sinⁿx and cosⁿx: π if n is even, 2π if odd.

!!! note "Asked in past papers"
    JEE Main asks counting relations with given properties, whether a relation is an equivalence relation, the number of one-one or onto functions, domain of composite functions with log and inverse trig, and functional equations such as f(x + y) = f(x)f(y).

## Complex Numbers: Polar Form, Roots of Unity and Loci

- z = x + iy, i² = −1; i⁴ⁿ = 1, i⁴ⁿ⁺¹ = i, i⁴ⁿ⁺² = −1, i⁴ⁿ⁺³ = −i.
- **Conjugate** z̄ = x − iy; z z̄ = |z|²; **modulus** |z| = √(x² + y²); **argument** θ = tan⁻¹(y/x) in the correct quadrant; principal value in (−π, π].
- **Polar form** z = r(cos θ + i sin θ) = re^(iθ). |z₁z₂| = |z₁||z₂|; arg(z₁z₂) = arg z₁ + arg z₂; arg(z₁/z₂) = arg z₁ − arg z₂.
- **De Moivre:** (cos θ + i sin θ)ⁿ = cos nθ + i sin nθ.
- **Cube roots of unity:** 1, ω, ω², with ω = (−1 + i√3)/2; 1 + ω + ω² = 0; ω³ = 1. **nth roots of unity** sum to zero and lie on the unit circle at equal angles.
- **Triangle inequality:** |z₁ + z₂| ≤ |z₁| + |z₂|; |z₁ − z₂| ≥ ||z₁| − |z₂||.
- **Geometry:** |z − z₁| = r is a circle; |z − z₁| = |z − z₂| is the perpendicular bisector; |z − z₁| + |z − z₂| = 2a (2a > |z₁ − z₂|) is an ellipse; arg[(z − z₁)/(z − z₂)] = constant is an arc. Multiplying by e^(iα) rotates by α.
- **Square root** of a + ib: ±(√[(|z| + a)/2] + i·sgn(b)√[(|z| − a)/2]).

!!! note "Asked in past papers"
    Locus questions (circle, line, ellipse from a modulus condition), maximum or minimum of |z| under a condition, powers of ω, and the area of a triangle formed by z, iz and z + iz appear in most JEE Main sessions.

## Quadratic Equations: Roots, Signs and Location

- ax² + bx + c = 0 has roots x = [−b ± √D]/2a with **discriminant** D = b² − 4ac. D > 0 real and distinct; D = 0 equal; D < 0 complex conjugates (for real coefficients). Rational roots when D is a perfect square (rational coefficients).
- **Sum and product:** α + β = −b/a, αβ = c/a. α² + β² = (α + β)² − 2αβ; α³ + β³ = (α + β)³ − 3αβ(α + β); |α − β| = √D/|a|.
- Equation from roots: x² − (sum)x + product = 0.
- **Common root:** of a₁x² + b₁x + c₁ = 0 and a₂x² + b₂x + c₂ = 0: (c₁a₂ − c₂a₁)² = (a₁b₂ − a₂b₁)(b₁c₂ − b₂c₁).
- **Sign of a quadratic:** if a > 0 and D < 0, the expression is positive for all x. Maximum or minimum value −D/4a at x = −b/2a.
- **Location of roots** (a > 0): both roots greater than k when D ≥ 0, f(k) > 0 and −b/2a > k; k lies between the roots when f(k) < 0.
- **Cubic** ax³ + bx² + cx + d = 0: Σα = −b/a, Σαβ = c/a, αβγ = −d/a.
- **Equations reducible to quadratics:** substitute t = xⁿ, t = x + 1/x, or t = aˣ. For modulus equations like x² − 5|x| + 6 = 0, solve in t = |x|.

!!! note "Asked in past papers"
    Questions combine roots with sequences (roots in AP or GP), ask for the values of a parameter for which both roots exceed a number, find the number of real solutions of equations with |x| or [x], and evaluate αⁿ + βⁿ using a recurrence.

## Matrices and Determinants

- **Types:** square, diagonal, scalar, identity I, zero, upper/lower triangular, **symmetric** (Aᵀ = A), **skew-symmetric** (Aᵀ = −A; diagonal elements zero), orthogonal (AAᵀ = I), idempotent (A² = A), involutory (A² = I), nilpotent (Aᵏ = O).
- **Multiplication:** AB defined if columns of A = rows of B; AB ≠ BA in general; AB = O does not mean A or B is O. (AB)ᵀ = BᵀAᵀ; every square matrix = symmetric + skew-symmetric part: ½(A + Aᵀ) + ½(A − Aᵀ).
- **Determinants:** |Aᵀ| = |A|; swapping two rows changes the sign; two equal rows give 0; multiplying a row by k multiplies |A| by k; adding a multiple of one row to another leaves it unchanged. **|kA| = kⁿ|A|** for an n × n matrix. |AB| = |A||B|.
- **Adjoint and inverse:** A⁻¹ = adj A/|A| (exists only if |A| ≠ 0, a non-singular matrix). A(adj A) = |A|I; **|adj A| = |A|ⁿ⁻¹**; adj(adj A) = |A|ⁿ⁻²A; (AB)⁻¹ = B⁻¹A⁻¹.
- **Area of a triangle** = ½|det[[x₁, y₁, 1], [x₂, y₂, 1], [x₃, y₃, 1]]|; zero means collinear points.
- **Systems of linear equations** AX = B:
    - |A| ≠ 0 → unique solution X = A⁻¹B (Cramer's rule: x = D₁/D, etc.).
    - |A| = 0 and (adj A)B ≠ O → no solution (inconsistent).
    - |A| = 0 and (adj A)B = O → infinitely many solutions (or none; check).
    - Homogeneous AX = O: non-trivial solutions only when |A| = 0.
- **Cayley–Hamilton:** every square matrix satisfies its characteristic equation (used to find Aⁿ or A⁻¹ quickly).
- **Trace** = sum of diagonal elements; tr(AB) = tr(BA).

!!! note "Asked in past papers"
    The second most-asked JEE Main maths chapter. Expect |adj(adj A)|, determinant of kA, conditions on parameters for a system to have no or infinitely many solutions, powers of a matrix (finding Aⁿ by pattern or Cayley–Hamilton), counting matrices with entries from {0, 1} that are symmetric or have a given determinant.

## Permutations and Combinations: Counting Methods

- **Fundamental principle:** if one task can be done in m ways and another in n ways, both in m × n ways (AND = multiply, OR = add).
- **Permutations** (order matters): ⁿPᵣ = n!/(n − r)!. Arrangements of n things with p alike of one kind, q of another: n!/(p! q!…). With repetition allowed: nʳ.
- **Circular arrangements:** (n − 1)!; if clockwise and anticlockwise are the same (necklace, garland): (n − 1)!/2.
- **Combinations** (selection): ⁿCᵣ = n!/[r!(n − r)!]; ⁿCᵣ = ⁿCₙ₋ᵣ; ⁿCᵣ + ⁿCᵣ₋₁ = ⁿ⁺¹Cᵣ. Selecting at least one from n distinct things: 2ⁿ − 1.
- **Standard results:**
    - Things always together: treat them as one unit, then multiply by their internal arrangements. Never together: total − together; or the **gap method** (arrange others, choose gaps).
    - Number of diagonals of an n-gon: ⁿC₂ − n. Triangles from n points (no three collinear): ⁿC₃.
    - **Distributing identical objects:** n identical things into r groups (empty allowed): ⁿ⁺ʳ⁻¹Cᵣ₋₁; each non-empty: ⁿ⁻¹Cᵣ₋₁.
    - **Divisors** of N = p^a q^b…: (a + 1)(b + 1)… divisors.
    - **Derangements** (none in its own place): Dₙ = n![1 − 1/1! + 1/2! − … + (−1)ⁿ/n!]; D₃ = 2, D₄ = 9, D₅ = 44.
    - **Rank of a word** in dictionary order: count words starting with each smaller letter.

!!! note "Asked in past papers"
    Typical JEE Main questions: number of words or numbers with conditions (divisible by 5, digits not repeated, greater than a value), rank of a word, distributing balls into boxes, selecting a committee with at least some members of a group, and derangements.

## Binomial Theorem: General Term, Coefficients and Remainders

- (x + a)ⁿ = Σ ⁿCᵣ xⁿ⁻ʳ aʳ (r = 0 to n): n + 1 terms. **General term** Tᵣ₊₁ = ⁿCᵣ xⁿ⁻ʳ aʳ.
- **Middle term:** n even → one middle term T(n/2 + 1); n odd → two, T((n+1)/2) and T((n+3)/2).
- **Term independent of x:** set the power of x in Tᵣ₊₁ to zero and solve for r.
- **Greatest coefficient:** ⁿC(n/2) for even n.
- **Sums of coefficients:** put x = 1: ΣⁿCᵣ = 2ⁿ; sum of even-indexed = sum of odd-indexed = 2ⁿ⁻¹. Σ r ⁿCᵣ = n2ⁿ⁻¹. Σ(ⁿCᵣ)² = ²ⁿCₙ.
- **Remainder problems:** write the base as a multiple plus or minus 1, e.g. 7¹⁰⁰ = (49)⁵⁰ = (48 + 1)⁵⁰.
- **Last digits and divisibility:** expand and keep the last terms (e.g. 9ⁿ − 8n − 1 is divisible by 64).
- **General binomial** (any index, |x| < 1): (1 + x)ⁿ = 1 + nx + n(n − 1)x²/2! + …; (1 − x)⁻¹ = 1 + x + x² + …; (1 − x)⁻² = 1 + 2x + 3x² + …
- **Number of terms** in (a + b + c)ⁿ = ⁿ⁺²C₂.

!!! note "Asked in past papers"
    A binomial question appears in almost every JEE Main shift: the term independent of x, the coefficient of a power in a product of expansions, sums like Σ r²ⁿCᵣ, and remainders such as 2²⁰²⁵ divided by 17.

## Sequences and Series: AP, GP, Means and Special Sums

- **Arithmetic progression:** aₙ = a + (n − 1)d; Sₙ = n/2[2a + (n − 1)d] = n/2(a + l). Arithmetic mean of a and b = (a + b)/2. If each term is multiplied or added by a constant, it stays an AP.
- **Geometric progression:** aₙ = arⁿ⁻¹; Sₙ = a(rⁿ − 1)/(r − 1); infinite sum S∞ = a/(1 − r) for |r| < 1. Geometric mean √(ab).
- **AM ≥ GM ≥ HM** for positive numbers (equal only when the numbers are equal); GM² = AM × HM for two numbers. Used for maximum and minimum problems: for fixed sum, the product is greatest when the numbers are equal.
- **Harmonic progression:** reciprocals form an AP.
- **Special sums:** Σn = n(n + 1)/2; Σn² = n(n + 1)(2n + 1)/6; Σn³ = [n(n + 1)/2]².
- **Arithmetico-geometric series** (like 1 + 2x + 3x² + …): multiply Sₙ by r and subtract.
- **Method of differences:** if differences of terms form an AP or GP, write Tₙ as a polynomial or exponential and sum.
- **Telescoping:** split 1/[n(n + 1)] = 1/n − 1/(n + 1); 1/[n(n + 1)(n + 2)] = ½[1/n(n + 1) − 1/(n + 1)(n + 2)].

!!! note "Asked in past papers"
    The third most-asked JEE Main maths chapter. Expect AP and GP conditions mixed with quadratics, sums using the method of differences or telescoping, AM–GM for the minimum of an expression, and sums of the type Σ k/(k⁴ + k² + 1).

## Logarithms and Mathematical Induction (Basics)

- **Logarithms:** logₐ(mn) = logₐm + logₐn; logₐ(m/n) = logₐm − logₐn; logₐ(mᵏ) = k logₐm; change of base logₐm = log m/log a; logₐb × log_b a = 1; a^(logₐx) = x. log is defined only for positive arguments and bases (base ≠ 1).
- For a > 1, log is increasing: logₐx > logₐy ⇔ x > y; for 0 < a < 1 the inequality reverses.
- **Mathematical induction** (in board syllabi; useful for proofs of divisibility and sum formulas): prove P(1), assume P(k), prove P(k + 1).

!!! note "Asked in past papers"
    Logarithm laws appear inside other questions (domains, equations like log₂(x − 1) + log₂(x + 1) = 3); Air Force and Navy papers ask direct log simplification.
