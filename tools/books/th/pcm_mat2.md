# Mathematics II: Calculus

Calculus is about a third of JEE Main mathematics: differential equations (24 questions across the 2025 shifts) and definite integration (20) were both in the top ten, and limits, continuity and application of derivatives appear every session. Air Force and Navy papers ask standard derivatives, integrals and maxima–minima.

## Limits

- lim(x→a) f(x) exists when the left-hand and right-hand limits are equal and finite.
- **Standard limits** (x → 0): sin x/x = 1; tan x/x = 1; (1 − cos x)/x² = ½; (eˣ − 1)/x = 1; (aˣ − 1)/x = ln a; ln(1 + x)/x = 1; (1 + x)^(1/x) = e; [(1 + x)ⁿ − 1]/x = n. As x → a, (xⁿ − aⁿ)/(x − a) = naⁿ⁻¹.
- **Forms and methods:**
    - 0/0 or ∞/∞: factorise, rationalise, use standard limits, or **L'Hôpital's rule** (differentiate numerator and denominator).
    - **1^∞ form:** lim f(x)^g(x) = e^(lim g(x)[f(x) − 1]).
    - x → ∞ for rational functions: compare highest powers (equal degree → ratio of leading coefficients; numerator smaller → 0).
    - **Expansion method:** sin x = x − x³/6 + …; cos x = 1 − x²/2 + x⁴/24 − …; eˣ = 1 + x + x²/2 + …; ln(1 + x) = x − x²/2 + x³/3 − …; tan x = x + x³/3 + …
- **Sandwich theorem:** if g ≤ f ≤ h and g, h tend to the same limit, so does f (used for limits with [x] or sin(1/x)).
- Limits with [x] need left and right limits separately: lim(x→2⁻)[x] = 1, lim(x→2⁺)[x] = 2.

!!! note "Asked in past papers"
    JEE Main asks limits needing expansions to the x³ term, 1^∞ forms, limits involving [x] or {x}, and finding constants so that a limit exists and equals a given value.

## Continuity and Differentiability

- f is **continuous at a** if lim(x→a) f(x) = f(a). Polynomials, sin, cos, eˣ are continuous everywhere; rational functions except where the denominator is zero; [x] is discontinuous at integers.
- **Differentiable at a** if the left and right derivatives are equal. **Differentiability implies continuity**, but not conversely: |x| is continuous but not differentiable at 0 (a corner); x^(1/3) has a vertical tangent at 0.
- Types of discontinuity: removable (limit exists but ≠ f(a)), jump, infinite, oscillatory.
- **Intermediate value theorem:** a continuous function on [a, b] takes every value between f(a) and f(b) (used to show a root exists).
- **Rolle's theorem:** f continuous on [a, b], differentiable on (a, b), f(a) = f(b) ⇒ f′(c) = 0 for some c in (a, b). **Mean value theorem:** f′(c) = [f(b) − f(a)]/(b − a).
- Number of points of non-differentiability of functions like |x² − 3x + 2| or max/min of two functions: look for corners and points where the function inside |·| changes sign with a non-zero slope.

!!! note "Asked in past papers"
    Finding constants that make a piecewise function continuous and differentiable, counting points of non-differentiability of combinations with |x| and [x], and applying Rolle's or the mean value theorem are frequent.

## Differentiation: Rules and Methods

- **Standard derivatives:** d(xⁿ) = nxⁿ⁻¹; d(eˣ) = eˣ; d(aˣ) = aˣ ln a; d(ln x) = 1/x; d(sin x) = cos x; d(cos x) = −sin x; d(tan x) = sec²x; d(cot x) = −cosec²x; d(sec x) = sec x tan x; d(cosec x) = −cosec x cot x.
- **Inverse trigonometric:** d(sin⁻¹x) = 1/√(1 − x²); d(cos⁻¹x) = −1/√(1 − x²); d(tan⁻¹x) = 1/(1 + x²); d(sec⁻¹x) = 1/[|x|√(x² − 1)].
- **Rules:** product (uv)′ = u′v + uv′; quotient (u/v)′ = (u′v − uv′)/v²; **chain rule** dy/dx = dy/du × du/dx.
- **Special methods:**
    - **Logarithmic differentiation** for y = f(x)^g(x) or long products: take ln of both sides.
    - **Implicit differentiation:** differentiate both sides treating y as a function of x.
    - **Parametric:** dy/dx = (dy/dt)/(dx/dt).
    - **Substitution** for inverse trig: e.g. y = tan⁻¹[2x/(1 − x²)] → put x = tan θ → y = 2 tan⁻¹x.
- **Second derivative** d²y/dx²; for parametric forms d²y/dx² = d/dt(dy/dx) ÷ dx/dt.
- **Derivative of a determinant:** differentiate one row at a time and add.

!!! note "Asked in past papers"
    Logarithmic and parametric differentiation, simplifying inverse trig expressions by substitution, and second derivatives of implicit functions are common across JEE Main and the Air Force test.

## Applications of Derivatives: Tangents, Monotonicity and Extrema

- **Rate of change:** dV/dt = dV/dr × dr/dt (balloons, ladders sliding, shadows).
- **Tangent and normal** at (x₁, y₁): slope of tangent m = dy/dx; tangent y − y₁ = m(x − x₁); normal slope −1/m. Length of subtangent, angle between curves (angle between their tangents).
- **Increasing and decreasing:** f′(x) > 0 increasing, < 0 decreasing. Strictly monotonic functions are one-one.
- **Maxima and minima:**
    - Critical points where f′(x) = 0 or does not exist.
    - **First derivative test:** f′ changes + to − → local maximum; − to + → local minimum.
    - **Second derivative test:** f′(c) = 0 and f″(c) < 0 → maximum; > 0 → minimum.
    - **Absolute extrema** on [a, b]: compare values at critical points and endpoints.
- **Standard optimisation results:** a rectangle of given perimeter has maximum area as a square; the largest cylinder in a sphere; a box from a sheet with squares cut from corners; a window (rectangle + semicircle) with maximum light. Express the quantity in one variable, differentiate, set to zero, check.
- **Approximation:** f(x + Δx) ≈ f(x) + f′(x)Δx (e.g. √25.3 ≈ 5 + 0.3/10 = 5.03).

!!! note "Asked in past papers"
    Intervals where a function increases, local maxima of polynomial or trig functions, number of real roots by studying the graph, tangent at a given point and its intercepts, and geometrical optimisation are regular JEE Main questions.

## Indefinite Integration

- **Standard integrals:** ∫xⁿ dx = xⁿ⁺¹/(n + 1) (n ≠ −1); ∫1/x dx = ln|x|; ∫eˣ = eˣ; ∫aˣ = aˣ/ln a; ∫sin x = −cos x; ∫cos x = sin x; ∫sec²x = tan x; ∫tan x = ln|sec x|; ∫sec x = ln|sec x + tan x|; ∫cosec x = ln|cosec x − cot x|.
- **Special forms:** ∫dx/(x² + a²) = (1/a)tan⁻¹(x/a); ∫dx/(x² − a²) = (1/2a)ln|(x − a)/(x + a)|; ∫dx/√(a² − x²) = sin⁻¹(x/a); ∫dx/√(x² ± a²) = ln|x + √(x² ± a²)|; ∫√(a² − x²) dx = (x/2)√(a² − x²) + (a²/2)sin⁻¹(x/a).
- **Methods:**
    - **Substitution:** spot a function and its derivative (∫f′(x)/f(x) dx = ln|f(x)|).
    - **By parts:** ∫u v dx = u∫v − ∫(u′∫v); choose u by **ILATE** (inverse trig, log, algebraic, trig, exponential).
    - **∫eˣ[f(x) + f′(x)] dx = eˣ f(x)** (a JEE favourite).
    - **Partial fractions** for rational functions (make the numerator's degree smaller first).
    - Trigonometric: use identities to reduce powers; for ∫dx/(a + b cos x) put t = tan(x/2).
    - Quadratic in the denominator: complete the square.

!!! note "Asked in past papers"
    The eˣ[f + f′] form, integrals requiring a clever substitution like t = x + 1/x, partial fractions, and integrals of the form ∫(sin x + cos x)/(…) appear regularly.

## Definite Integration and Area

- **Fundamental theorem:** ∫ₐᵇ f(x) dx = F(b) − F(a).
- **Properties:**
    - ∫ₐᵇ f(x) dx = ∫ₐᵇ f(a + b − x) dx (King's property; used to add the integral to itself).
    - ∫₋ₐᵃ f(x) dx = 2∫₀ᵃ f(x) dx if f is even; 0 if odd.
    - ∫₀^(2a) f(x) dx = 2∫₀ᵃ f(x) dx if f(2a − x) = f(x).
    - Periodic f with period T: ∫₀^(nT) f = n∫₀ᵀ f.
    - Split at points where |·| or [x] changes value.
- **Leibniz rule:** d/dx ∫ from g(x) to h(x) of f(t) dt = f(h(x))h′(x) − f(g(x))g′(x).
- **Limit of a sum:** lim (1/n) Σ f(r/n) = ∫₀¹ f(x) dx.
- **Area under curves:** area between y = f(x) and the x-axis from a to b = ∫|f(x)| dx; between two curves ∫(upper − lower) dx between their intersection points. Standard areas: ellipse πab; circle πr²; parabola y² = 4ax and its latus rectum 8a²/3.
- **Walli's and reduction formulas** (∫₀^(π/2) sinⁿx dx) help with powers of sin and cos.

!!! note "Asked in past papers"
    Definite integration is a top-ten JEE Main chapter. Expect King's property integrals (∫₀^(π/2) of f(sin x)/[f(sin x) + f(cos x)] = π/4), integrals with |x| and [x], Leibniz rule, limits of sums, and area enclosed between a parabola and a line or two curves.

## Differential Equations: Forming and Solving

- **Order** = highest derivative; **degree** = power of the highest derivative once the equation is polynomial in derivatives (undefined if a derivative is inside sin, e^, etc.).
- Forming a DE from a family with n arbitrary constants: differentiate n times and eliminate the constants; the order is n.
- **Methods of solving:**
    - **Variables separable:** g(y)dy = f(x)dx; integrate both sides.
    - **Homogeneous** (dy/dx = F(y/x)): put y = vx.
    - **Linear first order** dy/dx + P(x)y = Q(x): **integrating factor** IF = e^(∫P dx); solution y × IF = ∫Q × IF dx + C. Also in x: dx/dy + Px = Q.
    - Exact forms: x dy + y dx = d(xy); (x dy − y dx)/x² = d(y/x).
- **Applications:** growth and decay (dN/dt = kN → N = N₀e^(kt)), Newton's cooling, curves whose tangent or normal satisfies a condition.

!!! note "Asked in past papers"
    Differential equations had 24 questions across the 2025 JEE Main shifts; most are linear equations with an integrating factor and a given initial condition, asking for y at another point. Order and degree questions and curve problems also recur.
