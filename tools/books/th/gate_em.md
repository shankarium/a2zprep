# GATE Engineering Mathematics: Complete Revision

Engineering Mathematics carries about 13 marks in most GATE papers (CE, ME, EE, EC, CH, IN and others), and CS treats Discrete Mathematics and its own Engineering Mathematics part as one of the highest-scoring blocks. The questions are rarely long; they test whether you know the standard result and can apply it in one or two lines. These notes cover the union of the Engineering Mathematics syllabi of the CS, EE, ME, CE and EC papers. Each section gives the core ideas, the formulas in table form, a worked example, the traps examiners like, and which branches should spend the most time on it.

## GATE Maths: Linear Algebra

Matters for: every branch. CS adds LU decomposition; EE and EC lean on eigenvalues for state-space and control; CE and ME see systems of equations and eigenvalues almost every year.

### Core results

| Idea | Result to remember |
|---|---|
| Rank | Number of non-zero rows in echelon form = number of linearly independent rows (or columns) |
| Ax = b (n unknowns) | Unique solution if rank A = rank [A|b] = n; infinitely many if rank A = rank [A|b] < n; none if rank A < rank [A|b] |
| Ax = 0 | Non-trivial solution exists iff det A = 0 (rank < n); number of free parameters = n − rank |
| Sum of eigenvalues | = trace(A) |
| Product of eigenvalues | = det(A) |
| Eigenvalues of Aᵏ, A⁻¹, A + cI, kA | λᵏ, 1/λ, λ + c, kλ (same eigenvectors) |
| Triangular or diagonal matrix | Eigenvalues are the diagonal entries |
| Real symmetric matrix | Real eigenvalues; eigenvectors of distinct eigenvalues are orthogonal |
| Skew-symmetric (real) | Eigenvalues zero or purely imaginary |
| Orthogonal matrix | AᵀA = I, det = ±1, |λ| = 1 |
| Idempotent (A² = A) | Eigenvalues 0 or 1; rank = trace |
| Nilpotent (Aᵏ = 0) | All eigenvalues 0; trace 0 |
| Cayley–Hamilton | Every square matrix satisfies its own characteristic equation |
| det(kA) for n × n | kⁿ det A |
| det(adj A) for n × n | (det A)ⁿ⁻¹ |
| Rank-one matrix x xᵀ | Eigenvalues xᵀx and n − 1 zeros |

### Eigenvectors and diagonalisation

An n × n matrix is diagonalisable when it has n linearly independent eigenvectors. Distinct eigenvalues guarantee this. With a repeated eigenvalue, count the eigenvectors: the number for eigenvalue λ is n − rank(A − λI) (the geometric multiplicity). A Jordan block such as [[2, 1], [0, 2]] has only one independent eigenvector, so it is not diagonalisable.

LU decomposition writes A = LU with L lower triangular (unit diagonal in Doolittle's method) and U upper triangular; it is Gaussian elimination stored as two factors, and solving Ax = b then needs one forward and one backward substitution.

### Worked example

For A = [[2, 1], [1, 2]] find A⁻¹ by Cayley–Hamilton. Characteristic equation: λ² − 4λ + 3 = 0, so A² − 4A + 3I = 0. Multiply by A⁻¹: A − 4I + 3A⁻¹ = 0, so A⁻¹ = (4I − A)/3 = (1/3)[[2, −1], [−1, 2]].

Traps: a zero determinant does not tell you whether a non-homogeneous system has no solution or infinitely many; you must compare rank A with rank [A|b]. Also, the eigenvalues of A + B are not in general the sums of the eigenvalues of A and B.

## GATE Maths: Calculus

Matters for: all branches. Limits, maxima-minima and definite integrals appear every year; CE, ME and EE also use double integrals, Taylor series and partial derivatives.

### Single-variable toolkit

| Topic | Key rule |
|---|---|
| Standard limits | sin x / x → 1, (eˣ − 1)/x → 1, (1 + x)^(1/x) → e as x → 0 |
| L'Hôpital | For 0/0 or ∞/∞, differentiate numerator and denominator separately |
| Continuity at a | Left limit = right limit = f(a) |
| Differentiability | Left and right derivatives equal; differentiable implies continuous, not the reverse |
| Rolle's theorem | f(a) = f(b), f continuous on [a, b], differentiable inside: some c has f′(c) = 0 |
| Mean value theorem | f′(c) = [f(b) − f(a)]/(b − a) for some c in (a, b) |
| Local extremum | f′ = 0 and f″ > 0 gives a minimum; f″ < 0 gives a maximum |
| Taylor series | f(a + h) = f(a) + h f′(a) + h² f″(a)/2! + … |
| Maclaurin series | eˣ = 1 + x + x²/2! + …; sin x = x − x³/3! + …; cos x = 1 − x²/2! + …; ln(1 + x) = x − x²/2 + … |

### Integration toolkit

| Result | Value |
|---|---|
| ∫₀^(π/2) sinⁿx dx = ∫₀^(π/2) cosⁿx dx | (n − 1)/n × (n − 3)/(n − 2) × … × (1/2 × π/2 if n even, or 1 if n odd) |
| ∫₀^∞ xⁿ e^(−ax) dx | n!/aⁿ⁺¹ (Gamma function: Γ(n + 1) = n!) |
| ∫₀^a f(x) dx | = ∫₀^a f(a − x) dx |
| ∫ from −a to a of an odd function | 0 |
| Area between curves | ∫ (upper − lower) dx between intersection points |
| Volume of revolution about x-axis | π ∫ y² dx |

### Several variables

For f(x, y) find critical points from f_x = f_y = 0. Let r = f_xx, s = f_xy, t = f_yy. If rt − s² > 0 and r > 0 the point is a minimum; rt − s² > 0 and r < 0 a maximum; rt − s² < 0 a saddle point; rt − s² = 0 needs further study. Euler's theorem: if f is homogeneous of degree n, then x f_x + y f_y = n f. In a double integral, changing the order of integration means redrawing the region and rewriting the limits; the integrand does not change.

### Worked example

Evaluate ∫₀¹ ∫ₓ¹ e^(y²) dy dx. The inner integral has no elementary form, so change order. The region is 0 ≤ x ≤ y ≤ 1, so the integral becomes ∫₀¹ ∫₀ʸ e^(y²) dx dy = ∫₀¹ y e^(y²) dy = (e − 1)/2.

Traps: |x| is continuous but not differentiable at 0. A function can have f′(c) = 0 without an extremum (x³ at 0). Check end points when asked for an absolute maximum on a closed interval.

## GATE Maths: Ordinary Differential Equations

Matters for: CE, ME, EE, EC (heavily); CS only lightly. Expect at least one question on linear constant-coefficient equations in every non-CS paper.

### First-order equations

| Type | Form | Method |
|---|---|---|
| Variable separable | dy/dx = g(x) h(y) | ∫ dy/h(y) = ∫ g(x) dx |
| Linear | dy/dx + P y = Q | Integrating factor e^(∫P dx); y × IF = ∫ Q × IF dx + C |
| Bernoulli | dy/dx + P y = Q yⁿ | Put v = y^(1 − n), it becomes linear |
| Exact | M dx + N dy = 0 with ∂M/∂y = ∂N/∂x | Find φ with φ_x = M, φ_y = N; solution φ = C |
| Homogeneous | dy/dx = F(y/x) | Put y = vx |

### Second-order linear equations with constant coefficients

Write the auxiliary equation am² + bm + c = 0 for ay″ + by′ + cy = 0.

| Roots | Complementary function |
|---|---|
| Real, distinct m₁, m₂ | C₁e^(m₁x) + C₂e^(m₂x) |
| Real, repeated m | (C₁ + C₂x) e^(mx) |
| Complex α ± iβ | e^(αx) (C₁ cos βx + C₂ sin βx) |

Particular integrals with the operator D = d/dx:

| Right side | Particular integral |
|---|---|
| e^(ax), f(a) ≠ 0 | e^(ax)/f(a) |
| e^(ax), f(a) = 0 (simple root) | x e^(ax)/f′(a) |
| sin ax or cos ax | Replace D² by −a² |
| Polynomial | Expand 1/f(D) as a power series in D |
| e^(ax) V(x) | e^(ax) × [1/f(D + a)] V |

Cauchy–Euler equation x²y″ + bxy′ + cy = 0: try y = xᵐ, giving m(m − 1) + bm + c = 0. Distinct roots give C₁x^(m₁) + C₂x^(m₂); a repeated root gives (C₁ + C₂ ln x) xᵐ.

Wronskian W = y₁y₂′ − y₂y₁′; two solutions are linearly independent when W ≠ 0. Variation of parameters handles right sides such as sec x or tan x where the D-operator shortcuts fail.

### Worked example

Solve y″ + 2y′ + 5y = 0 with y(0) = 1, y′(0) = 1. Roots m = −1 ± 2i, so y = e^(−x)(A cos 2x + B sin 2x). y(0) = A = 1; y′(0) = −A + 2B = 1 gives B = 1. So y = e^(−x)(cos 2x + sin 2x).

Traps: when the forcing term matches a root of the auxiliary equation (resonance), multiply by x. A Cauchy–Euler equation has variable coefficients, so do not use the constant-coefficient auxiliary equation on it directly.

## GATE Maths: Partial Differential Equations

Matters for: CE, ME, EE and EC (the one-dimensional heat, wave and Laplace equations); CS does not test it.

### Classification

For A u_xx + B u_xy + C u_yy + (lower-order terms) = 0, look at B² − 4AC.

| B² − 4AC | Type | Standard example |
|---|---|---|
| < 0 | Elliptic | Laplace: u_xx + u_yy = 0 |
| = 0 | Parabolic | Heat: u_t = α² u_xx |
| > 0 | Hyperbolic | Wave: u_tt = c² u_xx |

The type can change across the plane when A, B or C depend on x or y; for example u_xx + x u_yy = 0 is elliptic for x > 0 and hyperbolic for x < 0.

### Separation of variables

| Equation (0 < x < L, ends held at zero) | Building-block solution |
|---|---|
| Heat u_t = α² u_xx | e^(−α² (nπ/L)² t) sin(nπx/L) |
| Wave u_tt = c² u_xx | [A cos(nπct/L) + B sin(nπct/L)] sin(nπx/L) |
| Laplace in a rectangle | sin(nπx/a) sinh(nπy/a) type terms |

If the initial temperature is a single sine term, only that term survives, which makes many GATE questions one-liners. D'Alembert's solution of the wave equation on an infinite string is u = [f(x + ct) + f(x − ct)]/2 + (1/2c) ∫ g(s) ds from x − ct to x + ct.

### Worked example

u_t = u_xx on 0 < x < π, u(0, t) = u(π, t) = 0, u(x, 0) = 5 sin 3x. Here α = 1 and n = 3, so u = 5 e^(−9t) sin 3x. At x = π/6, t = 0: u = 5.

Traps: in the heat solution the decay rate uses α²n²π²/L², so a factor 4 in front of u_xx means α² = 4, not α = 4.

## GATE Maths: Vector Calculus

Matters for: EE and EC (electromagnetics depends on it), ME and CE (fluid mechanics); CS does not test it.

### Operators and identities

| Quantity | Meaning |
|---|---|
| ∇φ (gradient) | Vector normal to the surface φ = constant, pointing to fastest increase |
| Directional derivative along unit a | ∇φ · a; its maximum value is |∇φ| |
| ∇·F (divergence) | Net outflow per unit volume; F is solenoidal if ∇·F = 0 |
| ∇×F (curl) | Rotation; F is irrotational (conservative) if ∇×F = 0 |
| ∇×(∇φ) | Always 0 |
| ∇·(∇×F) | Always 0 |
| ∇·(∇φ) | ∇²φ, the Laplacian |
| ∇·r and ∇×r for r = xi + yj + zk | 3 and 0 |

### Integral theorems

| Theorem | Statement |
|---|---|
| Green (plane) | ∮ (M dx + N dy) = ∬ (∂N/∂x − ∂M/∂y) dA |
| Stokes | ∮ F · dr = ∬ (∇×F) · n dS |
| Gauss divergence | ∯ F · n dS = ∭ ∇·F dV |
| Area by Green | Area = (1/2) ∮ (x dy − y dx) |

For a conservative field F = ∇φ, the line integral from P to Q is φ(Q) − φ(P), and any closed-loop integral is zero.

### Worked example

Find the flux of F = (2x, 3y, z) out of the cube 0 ≤ x, y, z ≤ 2. By Gauss, ∇·F = 2 + 3 + 1 = 6, and the volume is 8, so the flux is 48.

Traps: a directional derivative needs a unit vector; divide the given direction by its length first. Green's theorem needs the curve traversed anticlockwise.

## GATE Maths: Complex Variables

Matters for: EE and EC (most), ME and CE (one question in some years); CS does not test it.

### Analytic functions

f(z) = u + iv is analytic in a region if it is differentiable there; the Cauchy–Riemann equations u_x = v_y and u_y = −v_x must hold (with continuous partial derivatives). Then u and v are both harmonic (∇²u = ∇²v = 0). Polynomials in z, eᶻ, sin z and cos z are analytic everywhere (entire); z̄, |z|², Re z and Im z are analytic nowhere.

### Integration results

| Result | Statement |
|---|---|
| Cauchy's theorem | ∮ f(z) dz = 0 if f is analytic on and inside C |
| Cauchy's integral formula | f(a) = (1/2πi) ∮ f(z)/(z − a) dz |
| Derivative form | f⁽ⁿ⁾(a) = (n!/2πi) ∮ f(z)/(z − a)ⁿ⁺¹ dz |
| Residue theorem | ∮ f(z) dz = 2πi × (sum of residues inside C) |
| Residue at simple pole a | lim (z − a) f(z) as z → a, or p(a)/q′(a) for f = p/q |
| Residue at pole of order m | [1/(m − 1)!] × d^(m−1)/dz^(m−1) of (z − a)ᵐ f(z), at z = a |

Laurent series: in an annulus around a singular point, f(z) = Σ aₙ (z − a)ⁿ over all integers n; the coefficient a₋₁ is the residue. A singular point is removable, a pole, or essential (infinitely many negative powers, as in e^(1/z) at 0).

### Worked example

Evaluate ∮ z²/(z − 2) dz around |z| = 3. The pole z = 2 is inside, residue = 2² = 4, so the integral is 2πi × 4 = 8πi. Around |z| = 1 the pole is outside and the integral is 0.

Traps: always check which poles lie inside the contour before adding residues. A finite-looking function like (sin z)/z has a removable singularity at 0, not a pole.

## GATE Maths: Probability and Statistics

Matters for: every branch, and especially CS, EC and CE. Expect two to four questions.

### Rules and theorems

| Rule | Statement |
|---|---|
| Addition | P(A ∪ B) = P(A) + P(B) − P(A ∩ B) |
| Conditional | P(A | B) = P(A ∩ B)/P(B) |
| Independence | P(A ∩ B) = P(A) P(B) |
| Total probability | P(B) = Σ P(B | Aᵢ) P(Aᵢ) |
| Bayes | P(Aᵢ | B) = P(B | Aᵢ) P(Aᵢ) / Σ P(B | Aⱼ) P(Aⱼ) |
| Expectation | E[aX + b] = aE[X] + b; Var(aX + b) = a² Var(X) |
| Variance | Var(X) = E[X²] − (E[X])² |

### Distributions

| Distribution | Mean | Variance | Notes |
|---|---|---|---|
| Binomial (n, p) | np | np(1 − p) | P(X = k) = ⁿCₖ pᵏ (1 − p)ⁿ⁻ᵏ |
| Poisson (λ) | λ | λ | P(X = k) = e^(−λ) λᵏ/k! |
| Geometric (trials to first success) | 1/p | (1 − p)/p² | Memoryless (discrete) |
| Uniform (a, b) | (a + b)/2 | (b − a)²/12 | pdf 1/(b − a) |
| Exponential (rate λ) | 1/λ | 1/λ² | P(X > t) = e^(−λt); memoryless |
| Normal (μ, σ²) | μ | σ² | About 68%, 95%, 99.7% within 1, 2, 3 σ |

For a continuous random variable the pdf must integrate to 1, P(a ≤ X ≤ b) = ∫ f dx, and P(X = a) = 0. For a joint pdf f(x, y), the probability of a region is the double integral of f over it.

### Correlation and regression

r = Cov(X, Y)/(σₓσᵧ) lies in [−1, 1]. The regression coefficients satisfy bᵧₓ = r σᵧ/σₓ, bₓᵧ = r σₓ/σᵧ and r² = bᵧₓ × bₓᵧ; both coefficients and r share the same sign, and the two regression lines meet at the point of means. Median and mode, and the sample mean and standard deviation, are also in the syllabus.

### Worked example

A component's life is exponential with mean 200 hours. Given it has run 100 hours, the probability it lasts at least 300 hours in total is P(X > 200) = e^(−200/200) = e^(−1) ≈ 0.368, because of the memoryless property.

Traps: "mutually exclusive" and "independent" are different; two events with non-zero probability cannot be both. For the normal distribution, standardise with z = (x − μ)/σ using σ, not σ².

## GATE Maths: Numerical Methods

Matters for: CE, ME, EE and CS (CS lists LU decomposition and numerical solutions of non-linear equations); EC only in some years.

### Roots of equations

| Method | Iteration | Convergence |
|---|---|---|
| Bisection | Halve the bracket [a, b] keeping the sign change | Linear; error after n steps ≤ (b − a)/2ⁿ |
| Regula falsi | x = (a f(b) − b f(a))/(f(b) − f(a)) | Linear |
| Secant | xₙ₊₁ = xₙ − f(xₙ)(xₙ − xₙ₋₁)/(f(xₙ) − f(xₙ₋₁)) | Order about 1.618 |
| Newton–Raphson | xₙ₊₁ = xₙ − f(xₙ)/f′(xₙ) | Quadratic (order 2) near a simple root |

### Integration and ODE methods

| Method | Formula | Error order / exactness |
|---|---|---|
| Trapezoidal | (h/2)[y₀ + 2(y₁ + … + yₙ₋₁) + yₙ] | Global error O(h²); exact for straight lines |
| Simpson 1/3 | (h/3)[y₀ + 4(odd) + 2(even interior) + yₙ] | n even; global O(h⁴); exact up to cubics |
| Simpson 3/8 | (3h/8)[y₀ + 3y₁ + 3y₂ + 2y₃ + …] | n a multiple of 3 |
| Euler | yₙ₊₁ = yₙ + h f(xₙ, yₙ) | First order |
| Modified Euler (Heun) | Average of slopes at both ends | Second order |
| Runge–Kutta 4 | Weighted average of four slopes | Fourth order |

Gauss elimination and Gauss–Seidel solve linear systems; Gauss–Seidel converges for diagonally dominant matrices.

### Worked example

Use the trapezoidal rule with h = 0.5 on ∫₀¹ x² dx. Values: 0, 0.25, 1. Estimate = 0.25 × [0 + 2(0.25) + 1] = 0.375 against the exact 1/3, an overestimate because x² is convex.

Traps: Simpson's 1/3 rule fails if the number of strips is odd. Newton–Raphson breaks down where f′(x) = 0.

## GATE Maths: Laplace and Fourier Transforms

Matters for: EE and EC (Laplace is the core of their Signals and Control papers and also listed under their maths), ME and CE (Laplace for ODEs, Fourier series in some syllabi).

### Laplace pairs and properties

| f(t) | F(s) |
|---|---|
| 1 | 1/s |
| tⁿ | n!/sⁿ⁺¹ |
| e^(at) | 1/(s − a) |
| sin ωt | ω/(s² + ω²) |
| cos ωt | s/(s² + ω²) |
| e^(at) f(t) | F(s − a) (first shift) |
| f(t − a) u(t − a) | e^(−as) F(s) (second shift) |
| t f(t) | −dF/ds |
| f′(t) | sF(s) − f(0) |
| f″(t) | s²F(s) − s f(0) − f′(0) |
| ∫₀ᵗ f(τ) dτ | F(s)/s |
| Convolution f * g | F(s) G(s) |
| δ(t) | 1 |

Initial value theorem: f(0⁺) = lim sF(s) as s → ∞. Final value theorem: f(∞) = lim sF(s) as s → 0, valid only if all poles of sF(s) lie in the left half plane.

### Fourier series and transform

A function of period 2L has f(x) = a₀/2 + Σ [aₙ cos(nπx/L) + bₙ sin(nπx/L)], with aₙ = (1/L) ∫ f cos(nπx/L) dx and bₙ = (1/L) ∫ f sin(nπx/L) dx over one period. Even functions have only cosine terms; odd functions only sine terms. At a jump the series converges to the average of the left and right limits. The Fourier transform of e^(−a|t|) is 2a/(a² + ω²).

### Worked example

Solve y′ + 2y = 0, y(0) = 3 by Laplace. sY − 3 + 2Y = 0 gives Y = 3/(s + 2), so y = 3e^(−2t).

Traps: completing the square is the usual route to an inverse transform with a quadratic denominator. Do not use the final value theorem when a pole sits on the imaginary axis (for example a pure sine response).

## GATE Maths: Discrete Mathematics and Graph Theory

Matters for: CS (about 10 to 12 marks with Engineering Mathematics); other branches do not test it.

### Logic, sets and counting

| Topic | Key facts |
|---|---|
| Propositional logic | p → q ≡ ¬p ∨ q; contrapositive ¬q → ¬p is equivalent; tautology is true in every row |
| Predicate logic | ¬∀x P(x) ≡ ∃x ¬P(x); ∀ distributes over ∧ but not over ∨ |
| Relations | Equivalence = reflexive, symmetric, transitive; partial order = reflexive, antisymmetric, transitive |
| Functions on finite sets (|A| = m, |B| = n) | nᵐ functions; n!/(n − m)! one-one functions if m ≤ n |
| Inclusion–exclusion | |A ∪ B ∪ C| = Σ|A| − Σ|A ∩ B| + |A ∩ B ∩ C| |
| Pigeonhole | n + 1 objects in n boxes put two in one box |
| Recurrences | Solve aₙ = c₁aₙ₋₁ + c₂aₙ₋₂ from the characteristic roots |
| Generating functions | 1/(1 − x) = Σ xⁿ |
| Groups | Order of an element or subgroup divides the group's order (Lagrange) |

### Graph theory

| Fact | Statement |
|---|---|
| Handshaking lemma | Σ degrees = 2 × edges, so the number of odd-degree vertices is even |
| Tree on n vertices | n − 1 edges, connected, no cycles |
| Complete graph Kₙ | n(n − 1)/2 edges; nⁿ⁻² labelled spanning trees (Cayley) |
| Euler circuit | Connected and every vertex of even degree |
| Planar graph | v − e + f = 2; simple planar graph has e ≤ 3v − 6 |
| Bipartite | No odd cycle; chromatic number 2 (if at least one edge) |
| Chromatic number of Kₙ | n |

### Worked example

How many edges does a forest with 20 vertices and 4 trees have? Each tree with nᵢ vertices has nᵢ − 1 edges, so the total is 20 − 4 = 16.

Traps: a connected graph with n − 1 edges is a tree, but n − 1 edges alone does not guarantee connectivity. K₅ and K₃,₃ are the two basic non-planar graphs.

## GATE Maths: Branch-wise Priority and Exam Strategy

| Topic | CS | EE | EC | ME | CE |
|---|---|---|---|---|---|
| Linear algebra | High | High | High | High | High |
| Calculus | High | Medium | Medium | High | High |
| Ordinary differential equations | Low | High | High | High | High |
| Partial differential equations | None | Medium | Medium | Medium | Medium |
| Vector calculus | None | High | High | Medium | Medium |
| Complex variables | None | High | High | Medium | Low |
| Probability and statistics | High | Medium | High | Medium | High |
| Numerical methods | Low | Medium | Low | Medium | High |
| Laplace and Fourier | None | High | High | Medium | Low |
| Discrete mathematics | Very high | None | None | None | None |

GATE mixes multiple-choice questions (negative marking of one-third for 1-mark and two-thirds for 2-mark questions), multiple-select questions and numerical-answer questions (no negative marking). For numerical answers, carry enough decimals and round only at the end. Most Engineering Mathematics questions reward a remembered property over a long computation: before expanding a determinant or integrating by parts, ask whether trace, symmetry, a standard integral or a theorem gives the answer in one line.
