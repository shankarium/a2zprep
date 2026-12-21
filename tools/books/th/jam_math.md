# IIT JAM Mathematics: Core Concepts and Results

IIT JAM Mathematics (MA) tests the undergraduate syllabus: sequences and series, real analysis, differential and integral calculus, differential equations, vector calculus, group theory and linear algebra. The paper has multiple-choice, multiple-select and numerical-answer questions, so you need both exact statements of theorems and quick, accurate computation. This chapter gathers the definitions, theorems and standard results that questions are built on, with short worked examples.

## Sequences and Series of Real Numbers

### Sequences

- A sequence (aₙ) **converges** to L if for every ε > 0 there is N such that |aₙ − L| < ε for all n ≥ N.
- **Monotone convergence theorem:** a monotone sequence converges if and only if it is bounded.
- **Bolzano–Weierstrass theorem:** every bounded sequence of real numbers has a convergent subsequence.
- **Cauchy criterion:** a real sequence converges if and only if it is Cauchy (terms get arbitrarily close to each other).
- **Standard limits:**
  - (1 + 1/n)ⁿ → e
  - n^(1/n) → 1
  - xⁿ → 0 for |x| < 1
  - (log n)/n → 0
  - n!/nⁿ → 0
- **Sandwich (squeeze) theorem:** if aₙ ≤ bₙ ≤ cₙ and aₙ, cₙ → L, then bₙ → L.

### Series

- **Necessary condition:** if Σaₙ converges, then aₙ → 0. The converse is false: the harmonic series Σ1/n diverges although 1/n → 0.
- **p-series:** Σ 1/nᵖ converges if and only if **p > 1**.
- **Geometric series:** Σ rⁿ converges if and only if **|r| < 1**, with sum a/(1 − r).
- **Tests for positive series:**
  - **Comparison and limit comparison** with a known series.
  - **Ratio test:** if lim |aₙ₊₁/aₙ| = ℓ, the series converges for ℓ < 1 and diverges for ℓ > 1; the test fails at ℓ = 1.
  - **Root test:** the same conclusions with lim |aₙ|^(1/n).
  - **Integral test:** for positive decreasing f, Σf(n) and ∫f(x)dx converge together.
  - **Cauchy condensation:** Σaₙ and Σ2ᵏa₂ₖ converge together for decreasing positive aₙ.
- **Alternating series (Leibniz) test:** if bₙ decreases to 0, then Σ(−1)ⁿbₙ converges.
- **Absolute and conditional convergence:** Σ(−1)ⁿ/n converges conditionally (not absolutely).
- **Power series:** Σaₙxⁿ has a radius of convergence R with 1/R = lim sup |aₙ|^(1/n). Check the end points separately.

Worked example: for Σ n!/nⁿ, the ratio aₙ₊₁/aₙ = (n/(n + 1))ⁿ → 1/e < 1, so the series converges.

## Real Analysis: Functions of One Variable

- **Continuity:** f is continuous at a if lim f(x) as x → a equals f(a).
- **Intermediate value theorem:** a continuous function on [a, b] takes every value between f(a) and f(b).
- **Extreme value theorem:** a continuous function on a closed bounded interval is bounded and attains its maximum and minimum.
- **Uniform continuity:** every continuous function on a closed bounded interval is uniformly continuous. f(x) = 1/x on (0, 1) is continuous but not uniformly continuous; x² on ℝ is not uniformly continuous.
- **Differentiability implies continuity**, not the reverse: |x| is continuous at 0 but not differentiable there.
- **Rolle's theorem:** if f is continuous on [a, b], differentiable on (a, b) and f(a) = f(b), then f′(c) = 0 for some c in (a, b).
- **Lagrange mean value theorem:** f(b) − f(a) = f′(c)(b − a) for some c in (a, b).
- **Taylor's theorem** with remainder; Maclaurin series of eˣ, sin x, cos x, log(1 + x) and (1 + x)ⁿ must be known by heart.
- **L'Hôpital's rule** for 0/0 and ∞/∞ forms.
- **Maxima and minima:** at a critical point, f″ > 0 gives a local minimum and f″ < 0 a local maximum; if f″ = 0, look at higher derivatives or the sign change of f′.

Worked example: f(x) = x³ − 3x has f′(x) = 3x² − 3 = 0 at x = ±1; f″(1) = 6 > 0 (local minimum, value −2) and f″(−1) = −6 < 0 (local maximum, value 2).

## Functions of Two or Three Variables

- **Partial derivatives**, total differential and the chain rule.
- **Euler's theorem** for homogeneous functions: if f is homogeneous of degree n, then x fₓ + y f_y = n f.
- **Extrema:** at a critical point, with r = fₓₓ, s = fₓᵧ, t = f_yy:
  - rt − s² > 0 and r > 0: local minimum
  - rt − s² > 0 and r < 0: local maximum
  - rt − s² < 0: saddle point
  - rt − s² = 0: test fails
- **Lagrange multipliers** for constrained extrema: ∇f = λ∇g at the optimum.

## Integral Calculus

- **Fundamental theorem of calculus:** if F′ = f, then ∫ₐᵇ f = F(b) − F(a); and d/dx ∫ₐˣ f(t) dt = f(x).
- **Useful properties:** ∫₀ᵃ f(x)dx = ∫₀ᵃ f(a − x)dx; for odd f, ∫₋ₐᵃ f = 0.
- **Improper integrals:** ∫₁^∞ 1/xᵖ dx converges iff p > 1; ∫₀¹ 1/xᵖ dx converges iff p < 1.
- **Beta and gamma functions:** Γ(n + 1) = n! for whole numbers n; Γ(1/2) = √π; B(m, n) = Γ(m)Γ(n)/Γ(m + n).
- **Double and triple integrals:** change of order of integration; polar (dx dy = r dr dθ), cylindrical and spherical (r² sin φ dr dφ dθ) coordinates.
- **Areas and volumes:** area between curves; volume of revolution by discs, π∫y² dx.

Worked example: ∫₀^∞ e^(−x²) dx = √π/2, from Γ(1/2) = √π with the substitution x² = t.

## Differential Equations (JAM)

- **Order and degree:** the order is that of the highest derivative; the degree is the power of that derivative once the equation is free of radicals and fractions in derivatives.
- **First order:**
  - **Separable:** dy/dx = g(x)h(y).
  - **Linear:** dy/dx + P(x)y = Q(x); integrating factor e^(∫P dx).
  - **Exact:** M dx + N dy = 0 is exact when ∂M/∂y = ∂N/∂x.
  - **Bernoulli:** dy/dx + Py = Qyⁿ, reduced to linear by v = y^(1 − n).
- **Second-order linear with constant coefficients,** ay″ + by′ + cy = 0, auxiliary equation am² + bm + c = 0:
  - real distinct roots m₁, m₂: y = Ae^(m₁x) + Be^(m₂x)
  - equal roots m: y = (A + Bx)e^(mx)
  - complex roots α ± iβ: y = e^(αx)(A cos βx + B sin βx)
- **Particular integrals** by undetermined coefficients or variation of parameters.
- **Cauchy–Euler equation** x²y″ + axy′ + by = 0: put x = eᵗ.
- **Wronskian:** non-zero Wronskian on an interval shows linear independence of solutions.

Worked example: y″ + 4y = 0 gives m = ±2i, so y = A cos 2x + B sin 2x.

## Vector Calculus

- **Gradient** ∇φ points in the direction of fastest increase; its magnitude is the maximum rate of change.
- **Divergence** ∇·F and **curl** ∇×F. Identities: ∇×(∇φ) = 0 and ∇·(∇×F) = 0.
- **Conservative fields:** F = ∇φ if and only if ∇×F = 0 on a simply connected region; then line integrals depend only on end points.
- **Green's theorem:** ∮(P dx + Q dy) = ∬(∂Q/∂x − ∂P/∂y) dA.
- **Stokes' theorem:** ∮F·dr = ∬(∇×F)·dS.
- **Gauss (divergence) theorem:** ∯F·dS = ∭(∇·F) dV.

Worked example: for F = x i + y j + z k, ∇·F = 3, so the flux out of a sphere of radius a is 3 × (4/3)πa³ = 4πa³.

## Group Theory

- A **group** is a set with an associative operation, an identity and inverses.
- **Order of an element:** the least n with gⁿ = e.
- **Lagrange's theorem:** in a finite group, the order of every subgroup (and of every element) divides the order of the group.
- **Cyclic groups:** every group of prime order is cyclic; a cyclic group of order n has exactly one subgroup of each order dividing n, and φ(n) generators (Euler's totient).
- **Abelian groups:** every cyclic group is abelian; S₃ (order 6) is the smallest non-abelian group.
- **Symmetric group Sₙ** has n! elements; a permutation's order is the lcm of its cycle lengths; **Aₙ** (even permutations) has n!/2 elements.
- **Normal subgroups and quotient groups;** every subgroup of index 2 is normal.
- **Homomorphisms:** the kernel is a normal subgroup; **first isomorphism theorem:** G/ker f ≅ image of f.
- Zₘ × Zₙ is cyclic if and only if gcd(m, n) = 1.

Worked example: the order of the permutation (1 2 3)(4 5) in S₅ is lcm(3, 2) = 6.

## Linear Algebra

- **Vector spaces,** subspaces, linear independence, basis and dimension.
- **Rank–nullity theorem:** for a linear map T: V → W with V finite-dimensional, rank(T) + nullity(T) = dim V.
- **Systems of equations:** Ax = b is consistent if and only if rank(A) = rank([A | b]); the solution is unique when this common rank equals the number of unknowns.
- **Determinants:** det(AB) = det A · det B; A is invertible if and only if det A ≠ 0.
- **Eigenvalues:** roots of det(A − λI) = 0.
  - sum of eigenvalues = trace, product = determinant
  - eigenvalues of a triangular matrix are its diagonal entries
  - eigenvalues of Aᵏ are λᵏ; of A⁻¹ are 1/λ
- **Cayley–Hamilton theorem:** every square matrix satisfies its own characteristic equation.
- **Special matrices:**
  - real symmetric: real eigenvalues, orthogonally diagonalisable
  - orthogonal: AᵀA = I, determinant ±1
  - skew-symmetric: eigenvalues purely imaginary or zero
  - idempotent (A² = A): eigenvalues 0 or 1
  - nilpotent (Aᵏ = 0): all eigenvalues 0
- **Diagonalisability:** an n × n matrix is diagonalisable if and only if it has n linearly independent eigenvectors; distinct eigenvalues guarantee this.

Worked example: for [[4, 1], [2, 3]], trace 7 and determinant 10 give λ² − 7λ + 10 = 0, so λ = 5 and 2.

## JAM Mathematics: Exam Strategy

- Learn the **counterexamples** as carefully as the theorems: |x| (continuous, not differentiable), 1/x on (0, 1) (not uniformly continuous), Σ1/n (terms → 0 but divergent), S₃ (non-abelian).
- In multiple-select questions, check every option independently; there is no partial credit for a wrong selection.
- For numerical-answer questions, compute exactly first and round only at the end, as the question asks.
- Practise past papers on the official JAM website only for pattern; the questions on A2Z Prep are original.
