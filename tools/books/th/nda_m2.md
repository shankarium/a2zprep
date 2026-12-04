# NDA Mathematics II: Matrices and Trigonometry

## Matrices

A matrix of order m × n has m rows and n columns. Types to know: row, column, square, diagonal, scalar, identity (I), zero, upper and lower triangular, symmetric (Aᵀ = A) and skew-symmetric (Aᵀ = −A, so every diagonal entry is 0).

- **Addition** needs the same order. **Multiplication** AB needs columns of A = rows of B; an m × n times an n × p matrix gives m × p.
- Matrix multiplication is associative and distributive but **not commutative**: in general AB ≠ BA. Also AB = O does not mean A = O or B = O.
- **Transpose:** (Aᵀ)ᵀ = A; (A + B)ᵀ = Aᵀ + Bᵀ; **(AB)ᵀ = BᵀAᵀ** (order reverses).
- Every square matrix is the sum of a symmetric and a skew-symmetric matrix: A = ½(A + Aᵀ) + ½(A − Aᵀ).
- Number of possible matrices of order m × n whose entries are 0 or 1: 2^(mn).
- **Idempotent:** A² = A. **Involutory:** A² = I. **Nilpotent:** Aᵏ = O for some k. **Orthogonal:** AAᵀ = I.

!!! note "How NDA asks this"
    Order of a product, conditions for AB to be defined, identifying symmetric or skew-symmetric matrices, powers of a matrix (A², A³) and properties such as (AB)ᵀ = BᵀAᵀ. For a power question, compute A² and look for a pattern before going further.


## Determinants

For a 2 × 2 matrix, |a b; c d| = ad − bc. For 3 × 3, expand along any row or column using cofactors Cᵢⱼ = (−1)^(i + j) Mᵢⱼ, where Mᵢⱼ is the minor.

**Properties (each saves time):**

1. |Aᵀ| = |A|.
2. Interchanging two rows (or columns) changes the sign.
3. Two identical or proportional rows ⇒ determinant = 0.
4. Multiplying one row by k multiplies the determinant by k; so for an n × n matrix, **|kA| = kⁿ|A|**.
5. Adding a multiple of one row to another does not change the value.
6. Determinant of a triangular or diagonal matrix = product of the diagonal entries.
7. |AB| = |A||B|.

**Adjoint and inverse.** adj A is the transpose of the cofactor matrix. A⁻¹ = adj A / |A|, which exists only when |A| ≠ 0 (A is **non-singular**).

- A(adj A) = (adj A)A = |A| I.
- For an n × n matrix: **|adj A| = |A|ⁿ⁻¹**; adj(adj A) = |A|ⁿ⁻² A; |A⁻¹| = 1/|A|.
- (AB)⁻¹ = B⁻¹A⁻¹.
- 2 × 2 shortcut: [[a, b], [c, d]]⁻¹ = (1/(ad − bc)) [[d, −b], [−c, a]].

**Solving linear equations (AX = B).**

| Condition | Solution |
|---|---|
| \|A\| ≠ 0 | unique solution X = A⁻¹B (Cramer's rule: x = Δ₁/Δ, y = Δ₂/Δ, z = Δ₃/Δ) |
| \|A\| = 0 and (adj A)B ≠ O | no solution (inconsistent) |
| \|A\| = 0 and (adj A)B = O | infinitely many solutions (or none; check) |

- **Area of a triangle** with vertices (x₁, y₁), (x₂, y₂), (x₃, y₃) = ½ |x₁(y₂ − y₃) + x₂(y₃ − y₁) + x₃(y₁ − y₂)|. Three points are **collinear** if this is 0.

!!! note "How NDA asks this"
    Evaluating a 3 × 3 determinant using properties instead of full expansion, values of |kA|, |adj A| and |A⁻¹|, the inverse of a 2 × 2 matrix, consistency of a system of equations, and the area of a triangle or collinearity of points. Look for a row operation that creates zeros before expanding.


## Trigonometric Ratios, Identities and Equations

Angles are measured in degrees or radians: **π radians = 180°**, so 1 radian ≈ 57.3°. Arc length = rθ (θ in radians).

**Signs by quadrant:** "All Silver Tea Cups": all positive in I, sin (and cosec) in II, tan (and cot) in III, cos (and sec) in IV.

**Allied angles:** for 90° ± θ and 270° ± θ the function changes (sin ↔ cos, tan ↔ cot, sec ↔ cosec); for 180° ± θ and 360° ± θ it does not. Then fix the sign by the quadrant. Example: sin(180° + θ) = −sin θ; cos(90° + θ) = −sin θ.

| Identity group | Formulas |
|---|---|
| Pythagorean | sin²θ + cos²θ = 1; 1 + tan²θ = sec²θ; 1 + cot²θ = cosec²θ |
| Sum and difference | sin(A ± B) = sinA cosB ± cosA sinB; cos(A ± B) = cosA cosB ∓ sinA sinB; tan(A ± B) = (tanA ± tanB)/(1 ∓ tanA tanB) |
| Double angle | sin2A = 2sinA cosA = 2tanA/(1 + tan²A); cos2A = cos²A − sin²A = 2cos²A − 1 = 1 − 2sin²A; tan2A = 2tanA/(1 − tan²A) |
| Triple angle | sin3A = 3sinA − 4sin³A; cos3A = 4cos³A − 3cosA; tan3A = (3tanA − tan³A)/(1 − 3tan²A) |
| Sum to product | sinC + sinD = 2sin((C + D)/2)cos((C − D)/2); cosC + cosD = 2cos((C + D)/2)cos((C − D)/2); cosC − cosD = −2sin((C + D)/2)sin((C − D)/2) |
| Product to sum | 2sinA cosB = sin(A + B) + sin(A − B); 2cosA cosB = cos(A + B) + cos(A − B); 2sinA sinB = cos(A − B) − cos(A + B) |

**Values worth memorising:** sin 15° = (√6 − √2)/4, cos 15° = (√6 + √2)/4, tan 15° = 2 − √3, tan 75° = 2 + √3; sin 18° = (√5 − 1)/4, cos 36° = (√5 + 1)/4.

**Maximum and minimum:** a sinθ + b cosθ lies between −√(a² + b²) and +√(a² + b²).

**General solutions of equations:**

- sin θ = sin α ⇒ θ = nπ + (−1)ⁿα
- cos θ = cos α ⇒ θ = 2nπ ± α
- tan θ = tan α ⇒ θ = nπ + α
- sin θ = 0 ⇒ θ = nπ; cos θ = 0 ⇒ θ = (2n + 1)π/2 (n is any integer)

**Periods:** sin x and cos x have period 2π; tan x has period π; |sin x| has period π.

!!! note "How NDA asks this"
    Simplifying expressions with allied angles, values such as sin 15° or cos 75°, maximum and minimum values of a sinθ + b cosθ, and general solutions of simple equations. Reduce every angle to an acute angle first, then use the identity tables.


## Inverse Trigonometric Functions

| Function | Domain | Principal value range |
|---|---|---|
| sin⁻¹x | [−1, 1] | [−π/2, π/2] |
| cos⁻¹x | [−1, 1] | [0, π] |
| tan⁻¹x | all real x | (−π/2, π/2) |
| cot⁻¹x | all real x | (0, π) |
| sec⁻¹x | \|x\| ≥ 1 | [0, π] except π/2 |
| cosec⁻¹x | \|x\| ≥ 1 | [−π/2, π/2] except 0 |

- sin⁻¹x + cos⁻¹x = π/2; tan⁻¹x + cot⁻¹x = π/2; sec⁻¹x + cosec⁻¹x = π/2.
- sin⁻¹(−x) = −sin⁻¹x; tan⁻¹(−x) = −tan⁻¹x; but **cos⁻¹(−x) = π − cos⁻¹x**.
- tan⁻¹x + tan⁻¹y = tan⁻¹[(x + y)/(1 − xy)] when xy < 1.
- 2tan⁻¹x = sin⁻¹(2x/(1 + x²)) = cos⁻¹((1 − x²)/(1 + x²)) = tan⁻¹(2x/(1 − x²)), within the usual ranges.

!!! tip "Trap"
    sin⁻¹(sin θ) = θ only when θ is in [−π/2, π/2]. For example, sin⁻¹(sin 2π/3) = π/3, not 2π/3.

!!! note "How NDA asks this"
    Principal values, simplifying sums like tan⁻¹(1/2) + tan⁻¹(1/3) (= π/4), and expressions of the form sin⁻¹(sin x) outside the principal range. Check every answer against the range table.


## Properties of Triangles

In triangle ABC with sides a, b, c opposite angles A, B, C, semi-perimeter s = (a + b + c)/2 and circumradius R:

- **Sine rule:** a/sin A = b/sin B = c/sin C = 2R.
- **Cosine rule:** a² = b² + c² − 2bc cos A, i.e. cos A = (b² + c² − a²)/2bc.
- **Projection rule:** a = b cos C + c cos B.
- **Area** Δ = ½ bc sin A = √[s(s − a)(s − b)(s − c)] (Heron's formula) = abc/4R.
- **Inradius** r = Δ/s.
- In any triangle, A + B + C = π, so tan A + tan B + tan C = tan A tan B tan C.

!!! note "How NDA asks this"
    Finding an angle from three sides by the cosine rule, ratios of sides from ratios of angles by the sine rule, and areas by Heron's formula.
