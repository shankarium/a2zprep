# CUET PG Mathematics (SCQP19): Complete Notes

These notes cover the NTA syllabus for CUET PG paper SCQP19 (Mathematics, also used for Applied Mathematics): algebra (groups, rings, vector spaces, matrices), real analysis, complex analysis, integral calculus, differential equations, vector calculus and linear programming. The paper has 75 four-option MCQs in 90 minutes, with +4 for a correct answer and −1 for a wrong one, so you have about 72 seconds per question. Most questions test one standard result applied quickly: know the theorems exactly (including their hypotheses), and practise the short computations until they are automatic. Leave a question blank only when you cannot rule out at least two options.

## CUET PG Maths: Groups, Rings and Fields

### Groups and subgroups
A group is a set with an associative binary operation, an identity and inverses. It is abelian if the operation is commutative. A non-empty subset H of G is a subgroup if and only if ab⁻¹ ∈ H for all a, b ∈ H (for a finite H, closure alone is enough).

- Order of an element a: the least n ≥ 1 with aⁿ = e. In a finite group, o(a) divides |G|.
- In an abelian group, if o(a) = m, o(b) = n and gcd(m, n) = 1, then o(ab) = mn.
- Every group of prime order is cyclic; every group of order p² is abelian.
- Every group of order at most 5 is abelian; the smallest non-abelian group is S₃ (order 6).

### Cyclic groups
A cyclic group G = ⟨a⟩ is abelian. If |G| = n:
- the number of generators is φ(n) (Euler's totient);
- for each divisor d of n there is exactly one subgroup of order d, so the number of subgroups is τ(n), the number of divisors;
- the number of elements of order d is φ(d) for each d dividing n.
Every subgroup of a cyclic group is cyclic. An infinite cyclic group is isomorphic to (ℤ, +) and has exactly two generators.

Worked example: ℤ₂₀ has φ(20) = 8 generators and τ(20) = 6 subgroups; elements of order 4 number φ(4) = 2 (they are 5 and 15).

### Permutation groups
|Sₙ| = n!. Write a permutation as a product of disjoint cycles; its order is the LCM of the cycle lengths. A k-cycle is a product of k − 1 transpositions, so it is even exactly when k is odd. Aₙ, the even permutations, has order n!/2 and is normal in Sₙ. Sₙ is non-abelian for n ≥ 3.

Example: (1 2 3)(4 5 6 7 8) in S₈ has order lcm(3, 5) = 15 and sign (+1)(+1) = +1, so it is even.

### Lagrange, normal subgroups and quotients
Lagrange: for a subgroup H of finite G, |H| divides |G|, and the index [G : H] = |G|/|H|. The converse fails: A₄ (order 12) has no subgroup of order 6.

H is normal (H ◁ G) if gHg⁻¹ = H for all g. Every subgroup of an abelian group is normal, and every subgroup of index 2 is normal. The quotient G/H consists of cosets, with |G/H| = [G : H].

### Homomorphisms
A homomorphism f: G → G′ satisfies f(ab) = f(a)f(b). Its kernel is a normal subgroup, and f is one-one exactly when the kernel is {e}. First isomorphism theorem: G/ker f ≅ f(G). The order of f(a) divides the order of a.

Number of homomorphisms ℤₘ → ℤₙ equals gcd(m, n).

### Rings, ideals and fields
A ring has + (abelian group) and an associative · that distributes over +. An integral domain is a commutative ring with 1 and no zero divisors; a field is a commutative ring with 1 in which every non-zero element has an inverse.

| Fact | Detail |
|---|---|
| ℤₙ is a field | exactly when n is prime |
| Units of ℤₙ | the φ(n) classes coprime to n |
| Zero divisors of ℤₙ | non-zero classes not coprime to n |
| Every finite integral domain | is a field |
| Ideal I is prime | R/I is an integral domain (R commutative with 1) |
| Ideal I is maximal | R/I is a field |
| Ideals of ℤ | nℤ; prime ⇔ n = 0 or n prime; maximal ⇔ n prime |

The quotient field of an integral domain D is the smallest field containing it (ℚ for ℤ). The characteristic of an integral domain is 0 or a prime.

Traps: a ring need not have 1; 2ℤ is a ring without unity. ℤ is an integral domain but not a field. In ℤ₁₂, the element 4 is a zero divisor (4 × 3 = 0).

## CUET PG Maths: Vector Spaces and Matrices

### Vector spaces and bases
A set of vectors is linearly independent if the only combination giving 0 is the trivial one. A basis is an independent spanning set; all bases have the same size, the dimension.

| Space | Dimension |
|---|---|
| ℝⁿ | n |
| Polynomials of degree ≤ n | n + 1 |
| All m × n matrices | mn |
| n × n symmetric matrices | n(n + 1)/2 |
| n × n skew-symmetric matrices | n(n − 1)/2 |
| n × n upper triangular matrices | n(n + 1)/2 |

For subspaces U, W of a finite-dimensional space: dim(U + W) = dim U + dim W − dim(U ∩ W).

### Linear transformations
T: V → W is linear if T(au + bv) = aT(u) + bT(v). The null space (kernel) and range are subspaces. Rank-nullity theorem: dim V = rank T + nullity T. T is one-one exactly when nullity is 0; on a finite-dimensional space V → V, one-one ⇔ onto ⇔ invertible. Relative to chosen bases, T is represented by a matrix whose columns are the images of the basis vectors.

Example: T: ℝ⁴ → ℝ³ with rank 2 has nullity 4 − 2 = 2.

### Rank, determinants and linear systems
Rank = maximum number of independent rows = maximum number of independent columns = order of the largest non-zero minor. For an n × n matrix: A invertible ⇔ det A ≠ 0 ⇔ rank A = n.

Useful determinant rules: det(AB) = det A · det B; det(kA) = kⁿ det A; det(Aᵀ) = det A; det(A⁻¹) = 1/det A; det(adj A) = (det A)ⁿ⁻¹.

For AX = B with n unknowns (Rouché–Capelli):
- rank A ≠ rank [A | B]: no solution (inconsistent);
- rank A = rank [A | B] = n: unique solution;
- rank A = rank [A | B] = r < n: infinitely many solutions, with n − r free parameters.
A homogeneous system AX = 0 always has the zero solution; it has non-trivial solutions exactly when rank A < n (for square A, det A = 0).

### Eigenvalues and Cayley–Hamilton
λ is an eigenvalue of A if det(A − λI) = 0. Key facts:
- sum of eigenvalues = trace; product = determinant;
- triangular matrix: eigenvalues are the diagonal entries;
- eigenvalues of Aᵏ are λᵏ, of A⁻¹ are 1/λ, of A + cI are λ + c, of p(A) are p(λ);
- eigenvectors for distinct eigenvalues are linearly independent; n distinct eigenvalues ⇒ diagonalisable.
Cayley–Hamilton: every square matrix satisfies its own characteristic equation. For a 2 × 2 matrix, A² − (tr A)A + (det A)I = 0, which gives A⁻¹ = ((tr A)I − A)/det A.

Worked example: A = [[2, 1], [1, 2]] has trace 4 and determinant 3, so eigenvalues 1 and 3, and A² = 4A − 3I.

### Special matrices
| Type | Definition | Eigenvalues |
|---|---|---|
| Symmetric | Aᵀ = A | real |
| Skew-symmetric | Aᵀ = −A | 0 or purely imaginary |
| Hermitian | A* = A | real |
| Skew-Hermitian | A* = −A | 0 or purely imaginary |
| Orthogonal | AᵀA = I | modulus 1; det = ±1 |
| Unitary | A*A = I | modulus 1 |

A skew-symmetric matrix of odd order has determinant 0. The diagonal of a Hermitian matrix is real; the diagonal of a skew-Hermitian matrix is purely imaginary or zero.

## CUET PG Maths: Sequences, Series and Topology of R

### Sequences
A sequence converges to L if for every ε > 0 there is N with |aₙ − L| < ε for all n ≥ N. Every convergent sequence is bounded (the converse fails: (−1)ⁿ). Monotone convergence theorem: a bounded monotone sequence converges. Bolzano–Weierstrass: every bounded sequence has a convergent subsequence. A sequence is Cauchy if its terms eventually stay within ε of each other; in ℝ, Cauchy ⇔ convergent (completeness of ℝ).

Standard limits: (1 + 1/n)ⁿ → e; n^(1/n) → 1; a^(1/n) → 1 for a > 0; xⁿ → 0 for |x| < 1; (log n)/n → 0; n!/nⁿ → 0.

### Tests for series
| Test | Statement |
|---|---|
| nth term | if aₙ does not tend to 0, Σaₙ diverges |
| p-series | Σ1/nᵖ converges ⇔ p > 1 |
| Comparison / limit comparison | if aₙ/bₙ → L, 0 < L < ∞, both behave alike |
| Ratio (D'Alembert) | lim aₙ₊₁/aₙ = L: converges if L < 1, diverges if L > 1, no verdict if L = 1 |
| Root (Cauchy) | lim aₙ^(1/n) = L: same conclusions |
| Leibniz (alternating) | Σ(−1)ⁿ⁺¹uₙ converges if uₙ decreases to 0 |
| Cauchy condensation | for decreasing positive aₙ, Σaₙ and Σ2ᵏa₂ₖ behave alike |

Σ1/(n (log n)ᵖ) converges exactly when p > 1. A series is absolutely convergent if Σ|aₙ| converges; absolute convergence implies convergence. Σ(−1)ⁿ⁺¹/n converges conditionally (to log 2). Rearranging a conditionally convergent series can change its sum (Riemann); rearranging an absolutely convergent one cannot.

### Power series
For Σaₙxⁿ the radius of convergence is R = 1/limsup |aₙ|^(1/n), or R = lim |aₙ/aₙ₊₁| when this exists. The series converges absolutely for |x| < R and diverges for |x| > R; the end points must be checked separately. Inside the interval the series may be differentiated or integrated term by term, with the same radius.

Example: Σxⁿ/n has R = 1; at x = −1 it converges (alternating harmonic), at x = 1 it diverges, so the interval is [−1, 1).

### Topology of the real line
- Interior point of S: some open interval around it lies in S. Open set: every point is interior.
- Limit (accumulation) point of S: every neighbourhood contains a point of S other than itself. Closed set: contains all its limit points.
- Arbitrary unions and finite intersections of open sets are open; an infinite intersection of open sets need not be (∩(−1/n, 1/n) = {0}).
- Heine–Borel: a subset of ℝ is compact ⇔ closed and bounded.
- Connected subsets of ℝ are exactly the intervals.
- ℚ has no interior points, and every real number is a limit point of ℚ. The set {1/n : n ∈ ℕ} has only one limit point, 0, which is not in the set, so the set is neither open nor closed.
- Completeness (least upper bound property): every non-empty subset of ℝ bounded above has a supremum in ℝ. ℚ lacks this property.

## CUET PG Maths: Functions of One and Two Variables

### Limits, continuity and differentiability
Differentiable at a point ⇒ continuous there, not conversely (|x| at 0). A continuous function on [a, b] is bounded, attains its maximum and minimum, and takes every intermediate value. f(x) = x sin(1/x) (f(0) = 0) is continuous at 0 but not differentiable; x² sin(1/x) is differentiable at 0 with derivative 0, but the derivative is not continuous there.

### Mean value theorems
- Rolle: f continuous on [a, b], differentiable on (a, b), f(a) = f(b) ⇒ f′(c) = 0 for some c in (a, b).
- Lagrange (MVT): f′(c) = (f(b) − f(a))/(b − a).
- Cauchy MVT: (f(b) − f(a))/(g(b) − g(a)) = f′(c)/g′(c).
Example: for f(x) = x³ on [0, 3], f′(c) = 3c² = 27/3 = 9 gives c = √3.

### Taylor's theorem
f(x) = f(a) + f′(a)(x − a) + … + f⁽ⁿ⁾(a)(x − a)ⁿ/n! + Rₙ, with Lagrange remainder Rₙ = f⁽ⁿ⁺¹⁾(c)(x − a)ⁿ⁺¹/(n + 1)!. Maclaurin series to know: eˣ = Σxⁿ/n!; sin x = x − x³/3! + x⁵/5! − …; cos x = 1 − x²/2! + x⁴/4! − …; log(1 + x) = x − x²/2 + x³/3 − … (−1 < x ≤ 1); 1/(1 − x) = Σxⁿ (|x| < 1). The coefficient of xⁿ is f⁽ⁿ⁾(0)/n!, which lets you read off high derivatives at 0.

### Functions of two variables
A limit at a point must be the same along every path. Test with y = mx: if the result depends on m, the limit does not exist. Example: xy/(x² + y²) gives m/(1 + m²) along y = mx, so no limit at the origin. Existence of partial derivatives does not imply continuity; continuous first partials do imply differentiability. If the mixed partials are continuous, fₓᵧ = fᵧₓ.

### Maxima, minima and Lagrange multipliers
At a critical point (fₓ = fᵧ = 0) let r = fₓₓ, s = fₓᵧ, t = fᵧᵧ:
- rt − s² > 0 and r < 0: local maximum; rt − s² > 0 and r > 0: local minimum;
- rt − s² < 0: saddle point; rt − s² = 0: test fails.
To extremise f subject to g = 0, solve ∇f = λ∇g together with g = 0.

Example: maximum of xy subject to x + y = 10 occurs at x = y = 5, value 25.

### Homogeneous functions and Euler's theorem
f is homogeneous of degree n if f(tx, ty) = tⁿf(x, y). Euler: x fₓ + y fᵧ = n f, and x²fₓₓ + 2xy fₓᵧ + y²fᵧᵧ = n(n − 1) f. If u = F(f) with f homogeneous, use the theorem on f: for u = sin⁻¹(g) with g homogeneous of degree n, x uₓ + y uᵧ = n tan u.

## CUET PG Maths: Complex Analysis

### Analytic functions and Cauchy–Riemann equations
f = u + iv is analytic in a domain if it is differentiable at every point there. Necessary conditions (Cauchy–Riemann): uₓ = vᵧ and uᵧ = −vₓ. If u, v have continuous first partials satisfying C–R, f is analytic. Then f′(z) = uₓ + i vₓ. In polar form: u_r = (1/r)v_θ, v_r = −(1/r)u_θ.

Not analytic anywhere: z̄, |z|², Re z, Im z (|z|² is differentiable only at 0). Analytic everywhere (entire): polynomials, eᶻ, sin z, cos z.

### Harmonic functions
u is harmonic if uₓₓ + uᵧᵧ = 0. Real and imaginary parts of an analytic function are harmonic; v is a harmonic conjugate of u. Example: u = x² − y² gives v = 2xy (f = z²). Note that u² is generally not harmonic even when u is.

### Power series and analytic functions
A power series Σaₙ(z − z₀)ⁿ is analytic inside its disc of convergence and can be differentiated term by term. Conversely, an analytic function equals its Taylor series in any disc inside the domain; the radius is the distance to the nearest singularity. Example: 1/(1 + z²) about 0 has radius 1 because of the singularities at ±i.

### Cauchy's theorem and integral formula
Goursat / Cauchy: if f is analytic on and inside a simple closed curve C (in a simply connected domain), then ∮_C f dz = 0.

Cauchy integral formula: for a inside C, f(a) = (1/2πi)∮ f(z)/(z − a) dz, and f⁽ⁿ⁾(a) = (n!/2πi)∮ f(z)/(z − a)ⁿ⁺¹ dz.

The index (winding number) of a closed curve C about a not on C is n(C, a) = (1/2πi)∮ dz/(z − a); for a positively oriented circle it is 1 if a is inside and 0 if outside. ∮ dz/(z − a)ⁿ over a circle round a is 2πi for n = 1 and 0 for every other integer n.

Worked example: ∮_{|z|=2} e^z/(z − 1)³ dz = (2πi/2!)·e = πie.

### Morera, Liouville and the fundamental theorem of algebra
- Morera: if f is continuous on a domain and ∮ f dz = 0 over every closed triangle (or curve) in it, then f is analytic (converse of Cauchy).
- Cauchy's estimate: |f⁽ⁿ⁾(a)| ≤ n! M / Rⁿ, where M bounds |f| on |z − a| = R.
- Liouville: a bounded entire function is constant. So sin z is unbounded on ℂ even though it is bounded on ℝ.
- Fundamental theorem of algebra (proved by Liouville): every non-constant complex polynomial of degree n has exactly n roots in ℂ counted with multiplicity.

## CUET PG Maths: Integral Calculus

### Definite integrals and the fundamental theorem
If f is continuous on [a, b] and F(x) = ∫ₐˣ f(t) dt, then F′(x) = f(x). More generally d/dx ∫_{u(x)}^{v(x)} f(t) dt = f(v)v′ − f(u)u′. Evaluation: ∫ₐᵇ f = F(b) − F(a) for any antiderivative F.

Properties: ∫ₐᵇ f(x) dx = ∫ₐᵇ f(a + b − x) dx; ∫₋ₐᵃ f = 2∫₀ᵃ f if f is even and 0 if f is odd; ∫₀²ᵃ f = 2∫₀ᵃ f if f(2a − x) = f(x).

Wallis: ∫₀^{π/2} sinⁿx dx = [(n − 1)(n − 3)…]/[n(n − 2)…] × (π/2 if n is even, 1 if n is odd). Example: ∫₀^{π/2} sin⁴x dx = (3·1)/(4·2) × π/2 = 3π/16.

Gamma and Beta: Γ(n + 1) = n!, Γ(1/2) = √π, ∫₀^∞ e⁻ˣxⁿ dx = n!, B(m, n) = Γ(m)Γ(n)/Γ(m + n) = ∫₀¹ x^(m−1)(1 − x)^(n−1) dx.

### Double and triple integrals
Over a rectangle with continuous integrand, the order does not matter (Fubini). For a region bounded by curves, sketch it and write the limits carefully. To change the order of integration, describe the same region the other way.

Example: ∫₀¹ ∫ₓ¹ e^(y²) dy dx cannot be done in this order; the region is 0 ≤ x ≤ y ≤ 1, so it equals ∫₀¹ ∫₀ʸ e^(y²) dx dy = ∫₀¹ y e^(y²) dy = (e − 1)/2.

Change of variables: polar dx dy = r dr dθ; cylindrical dV = r dr dθ dz; spherical dV = ρ² sin φ dρ dφ dθ. The Jacobian ∂(x, y)/∂(u, v) gives dx dy = |J| du dv.

Example: ∬ over x² + y² ≤ 4 of (x² + y²) dA = ∫₀^{2π}∫₀² r³ dr dθ = 2π × 4 = 8π.

### Areas, volumes and surface areas
- Area under y = f(x): ∫ f dx; area of a region R: ∬_R dA.
- Volume of revolution about the x-axis: π∫ y² dx (disc); about the y-axis by shells: 2π∫ x f(x) dx.
- Surface area of revolution about the x-axis: 2π∫ y √(1 + (y′)²) dx.
- Volume under z = f(x, y) over R: ∬_R f dA.
Example: rotating y = √x, 0 ≤ x ≤ 4, about the x-axis gives π∫₀⁴ x dx = 8π.

Standard results: sphere of radius r has volume 4πr³/3 and surface 4πr²; the volume cut from the first octant by x/a + y/b + z/c = 1 is abc/6.

## CUET PG Maths: Differential Equations

### First-order equations
| Type | Form | Method |
|---|---|---|
| Separable | dy/dx = g(x)h(y) | ∫dy/h = ∫g dx |
| Homogeneous | dy/dx = F(y/x) | put y = vx |
| Linear | y′ + P(x)y = Q(x) | IF = e^(∫P dx); y·IF = ∫Q·IF dx |
| Bernoulli | y′ + Py = Qyⁿ | put v = y^(1−n), becomes linear |
| Exact | M dx + N dy = 0 with M_y = N_x | find φ with φₓ = M, φᵧ = N |

Integrating factors for non-exact equations: if (M_y − N_x)/N = f(x), the IF is e^(∫f dx); if (N_x − M_y)/M = g(y), the IF is e^(∫g dy).

Orthogonal trajectories: from the family F(x, y, c) = 0 get the differential equation by eliminating c, replace dy/dx by −dx/dy, and solve. Example: the family y = cx² gives dy/dx = 2y/x, so trajectories satisfy dy/dx = −x/(2y), i.e. x² + 2y² = k (ellipses).

### Linear equations with constant coefficients
For aₙy⁽ⁿ⁾ + … + a₀y = 0 solve the auxiliary equation:
- distinct real roots m: e^(mx) each;
- a root m repeated k times: e^(mx)(c₁ + c₂x + … + cₖx^(k−1));
- complex pair α ± iβ: e^(αx)(c₁cos βx + c₂sin βx).
The general solution is the complementary function plus a particular integral. For right side e^(ax): PI = e^(ax)/f(a) if f(a) ≠ 0; if a is a simple root, PI = x e^(ax)/f′(a). For sin bx or cos bx, replace D² by −b².

Example: y″ − 3y′ + 2y = e^(3x): roots 1, 2; PI = e^(3x)/(9 − 9 + 2) = e^(3x)/2.

### Variation of parameters
For y″ + P y′ + Q y = R with independent solutions y₁, y₂ of the homogeneous equation and Wronskian W = y₁y₂′ − y₂y₁′: yₚ = −y₁∫(y₂R/W) dx + y₂∫(y₁R/W) dx. Example: for y″ + y = sec x, W = 1 and yₚ = cos x log|cos x| + x sin x.

### Cauchy–Euler equations
x²y″ + a x y′ + b y = 0: try y = xᵐ, giving m(m − 1) + a m + b = 0. Equivalently put x = eᵗ, so xD = θ and x²D² = θ(θ − 1), turning it into a constant-coefficient equation in t. Repeated root m gives xᵐ(c₁ + c₂ log x).

Traps: the order is the highest derivative, the degree is the power of that derivative once the equation is free of radicals. An nth-order linear equation has n independent solutions, so its general solution has n arbitrary constants.

## CUET PG Maths: Vector Calculus

### Gradient, divergence, curl and Laplacian
With ∇ = i ∂/∂x + j ∂/∂y + k ∂/∂z:
- grad φ = ∇φ, normal to level surfaces; the directional derivative along a unit vector â is ∇φ · â, greatest in the direction of ∇φ with value |∇φ|.
- div F = ∇ · F; F is solenoidal if div F = 0.
- curl F = ∇ × F; F is irrotational (conservative) if curl F = 0, and then F = ∇φ for a scalar potential.
- Laplacian ∇²φ = φₓₓ + φᵧᵧ + φ_zz.
Identities: curl(grad φ) = 0; div(curl F) = 0; div(φF) = φ div F + F · ∇φ. For r = xi + yj + zk with r = |r|: div r = 3, curl r = 0, ∇rⁿ = n rⁿ⁻² r, ∇²(rⁿ) = n(n + 1)rⁿ⁻², so 1/r is harmonic away from the origin.

### Line and surface integrals
Line integral of a vector field: ∫_C F · dr = ∫ F(r(t)) · r′(t) dt. For a conservative field it depends only on the end points: ∫ ∇φ · dr = φ(B) − φ(A), and it is zero round any closed curve. Surface integral (flux): ∬_S F · n̂ dS.

### Green's, Stokes' and Gauss's theorems
- Green (plane): ∮_C (M dx + N dy) = ∬_R (N_x − M_y) dA, C anticlockwise. Area of R = ½∮(x dy − y dx).
- Stokes: ∮_C F · dr = ∬_S (curl F) · n̂ dS.
- Gauss (divergence): ∬_S F · n̂ dS = ∭_V div F dV over a closed surface S.

Example: flux of F = xi + yj + zk out of the sphere of radius 2 is ∭ 3 dV = 3 × (4π/3) × 8 = 32π.
Example: ∮(x dy − y dx) round the ellipse x²/9 + y²/4 = 1 equals 2 × area = 2 × 6π = 12π.

Trap: Green's theorem needs M, N with continuous partials on the whole region. For F = (−y dx + x dy)/(x² + y²) round a circle about the origin the integral is 2π, not 0, because the field is undefined at the origin.

## CUET PG Maths: Linear Programming

### Convex sets and functions
A set S is convex if the segment joining any two of its points lies in S. Intersections of convex sets are convex; unions need not be. A hyperplane {x : aᵀx = b} and half-spaces {aᵀx ≤ b} are convex; a polyhedral set is a finite intersection of half-spaces. An extreme point of a convex set is one that is not an interior point of any segment in the set (a vertex). The convex hull of a set is the smallest convex set containing it. A function f is convex if f(λx + (1 − λ)y) ≤ λf(x) + (1 − λ)f(y); a twice-differentiable f of one variable is convex ⇔ f″ ≥ 0. The set {x : f(x) ≤ c} is convex when f is convex. A circle (the curve) is not convex; a disc is.

### Formulation and the graphical method
An LPP optimises a linear objective subject to linear constraints and x ≥ 0. The feasible region is a convex polyhedral set. Fundamental theorem: if an optimum exists, it is attained at an extreme point (corner) of the feasible region. Graphical method: draw constraints, find corner points, evaluate the objective at each. Possible outcomes: unique optimum, alternative (infinitely many) optima when the objective is parallel to a binding edge, unbounded solution, or infeasible problem.

Example: maximise 3x + 2y subject to x + y ≤ 4, x + 3y ≤ 6, x, y ≥ 0. Corners (0, 0), (4, 0), (3, 1), (0, 2) give 0, 12, 11, 4; the maximum is 12 at (4, 0).

### Basic feasible solutions and the simplex method
With m equality constraints in n variables (m < n), a basic solution sets n − m variables to zero and solves for the remaining m (basic) variables; there are at most C(n, m) basic solutions. A basic solution with all variables ≥ 0 is a basic feasible solution (BFS); BFSs correspond exactly to the extreme points of the feasible region. A BFS is degenerate if some basic variable is zero.

Simplex steps (maximisation, standard form with slack variables):
1. Start from the slack basis.
2. Entering variable: the most negative entry in the objective row (zⱼ − cⱼ < 0).
3. Leaving variable: minimum ratio test, smallest non-negative bᵢ/aᵢⱼ over aᵢⱼ > 0.
4. Pivot and repeat until every zⱼ − cⱼ ≥ 0 (optimal).
If the entering column has no positive entry the problem is unbounded. A zero zⱼ − cⱼ for a non-basic variable at optimality signals alternative optima. Use surplus and artificial variables (Big-M or two-phase) for ≥ and = constraints; an artificial variable remaining positive at the end means the problem is infeasible.

Trap: slack variables are added to ≤ constraints, surplus variables are subtracted from ≥ constraints.
