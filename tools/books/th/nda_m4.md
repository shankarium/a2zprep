# NDA Mathematics IV: Calculus

## Limits and Continuity

The limit of f(x) as x → a exists when the left-hand and right-hand limits are equal.

**Standard limits:**

| Limit | Value |
|---|---|
| sin x / x, as x → 0 | 1 |
| tan x / x, as x → 0 | 1 |
| (1 − cos x)/x², as x → 0 | 1/2 |
| (xⁿ − aⁿ)/(x − a), as x → a | naⁿ⁻¹ |
| (eˣ − 1)/x, as x → 0 | 1 |
| (aˣ − 1)/x, as x → 0 | ln a |
| ln(1 + x)/x, as x → 0 | 1 |
| (1 + x)^(1/x), as x → 0; (1 + 1/x)ˣ, as x → ∞ | e |
| (1 + a/x)ˣ, as x → ∞ | eᵃ |

- **0/0 forms:** factorise, rationalise, or use L'Hôpital's rule (differentiate numerator and denominator separately).
- **Limits at infinity of rational functions:** compare highest powers. Equal degree ⇒ ratio of leading coefficients; numerator lower ⇒ 0.
- f is **continuous** at a if lim f(x) as x → a = f(a). Polynomials, sin x, cos x and eˣ are continuous everywhere.
- **Differentiable ⇒ continuous**, but not the reverse: |x| is continuous at 0 but not differentiable there (a corner).

!!! note "How NDA asks this"
    Standard limits, 0/0 forms, limits at infinity, and finding a constant k that makes a piecewise function continuous at a point. For continuity, equate the left limit, right limit and the function value.


## Differentiation

| Function | Derivative | Function | Derivative |
|---|---|---|---|
| xⁿ | nxⁿ⁻¹ | eˣ | eˣ |
| aˣ | aˣ ln a | ln x | 1/x |
| sin x | cos x | cos x | −sin x |
| tan x | sec²x | cot x | −cosec²x |
| sec x | sec x tan x | cosec x | −cosec x cot x |
| sin⁻¹x | 1/√(1 − x²) | cos⁻¹x | −1/√(1 − x²) |
| tan⁻¹x | 1/(1 + x²) | cot⁻¹x | −1/(1 + x²) |

**Rules:** product (uv)′ = u′v + uv′; quotient (u/v)′ = (u′v − uv′)/v²; chain rule dy/dx = (dy/du)(du/dx).

- **Implicit differentiation:** differentiate both sides with respect to x, treating y as a function of x.
- **Parametric form:** dy/dx = (dy/dt)/(dx/dt).
- **Logarithmic differentiation** for functions like xˣ: if y = xˣ, ln y = x ln x, so dy/dx = xˣ(1 + ln x).
- Second derivative d²y/dx² is the derivative of dy/dx.

!!! note "How NDA asks this"
    Derivatives of composite, inverse-trigonometric, parametric and implicit functions, and of xˣ-type functions by logarithms. Simplify with a trigonometric substitution when the function contains √(1 − x²) or (1 − x²)/(1 + x²).


## Applications of Derivatives

- **Slope of tangent** at (x₁, y₁) = dy/dx there; tangent: y − y₁ = m(x − x₁); normal slope = −1/m.
- **Rate of change:** dA/dt = (dA/dr)(dr/dt). Example: for a circle, dA/dt = 2πr (dr/dt).
- **Increasing** where f′(x) > 0; **decreasing** where f′(x) < 0.
- **Maxima and minima:** at a critical point f′(c) = 0; if f″(c) < 0 it is a local maximum, if f″(c) > 0 a local minimum.
- Standard results: of all rectangles with a given perimeter, the square has the largest area; for a fixed sum of two numbers, their product is greatest when they are equal.

!!! note "How NDA asks this"
    Slope of a tangent or normal, rates of change, intervals where a function increases or decreases, and maximum or minimum values. In optimisation questions, write the quantity as a function of one variable before differentiating.


## Integration

| Integral | Result (+ C) |
|---|---|
| ∫ xⁿ dx (n ≠ −1) | xⁿ⁺¹/(n + 1) |
| ∫ 1/x dx | ln\|x\| |
| ∫ eˣ dx | eˣ |
| ∫ sin x dx | −cos x |
| ∫ cos x dx | sin x |
| ∫ sec²x dx | tan x |
| ∫ tan x dx | ln\|sec x\| |
| ∫ 1/(1 + x²) dx | tan⁻¹x |
| ∫ 1/√(1 − x²) dx | sin⁻¹x |
| ∫ 1/(x² − a²) dx | (1/2a) ln\|(x − a)/(x + a)\| |
| ∫ 1/(a² + x²) dx | (1/a) tan⁻¹(x/a) |
| ∫ eˣ[f(x) + f′(x)] dx | eˣ f(x) |

- **Substitution:** ∫ f(g(x)) g′(x) dx = ∫ f(t) dt with t = g(x).
- **By parts:** ∫ u v dx = u ∫ v dx − ∫ [u′ ∫ v dx] dx. Choose u by **ILATE**: Inverse trig, Logarithmic, Algebraic, Trigonometric, Exponential.
- **Partial fractions** for rational functions whose numerator degree is less than the denominator's.

!!! note "How NDA asks this"
    Standard integrals, substitution and by-parts. Many NDA questions reduce to recognising a derivative inside the integrand, for example ∫ f′(x)/f(x) dx = ln|f(x)|.


## Definite Integrals and Area

∫ₐᵇ f(x) dx = F(b) − F(a), where F′ = f.

**Properties that turn hard integrals into easy ones:**

1. ∫ₐᵇ f(x) dx = ∫ₐᵇ f(a + b − x) dx (the "king" property).
2. ∫₀ᵃ f(x) dx = ∫₀ᵃ f(a − x) dx. Example: ∫₀^(π/2) sinⁿx/(sinⁿx + cosⁿx) dx = π/4.
3. ∫₋ₐᵃ f(x) dx = 2∫₀ᵃ f(x) dx if f is even, and 0 if f is odd.
4. ∫₀^(π/2) sin²x dx = ∫₀^(π/2) cos²x dx = π/4.

**Area under a curve** between x = a and x = b: ∫ₐᵇ |y| dx. Area between two curves: ∫ (upper − lower) dx between their intersection points. Example: the area between y = x² and y = x is ∫₀¹ (x − x²) dx = 1/6. Area of the ellipse x²/a² + y²/b² = 1 is πab.

!!! note "How NDA asks this"
    Evaluating definite integrals with the properties (especially f(a + b − x) and odd–even), and areas between curves and lines. Draw a rough sketch to find the limits before integrating.


## Differential Equations

- **Order** = highest derivative present; **degree** = power of that highest derivative once the equation is free of radicals and fractions in the derivatives.
- The number of arbitrary constants in the general solution equals the order.
- **Variables separable:** write f(y) dy = g(x) dx and integrate both sides.
- **Homogeneous** (dy/dx = F(y/x)): put y = vx.
- **Linear first order** dy/dx + P(x) y = Q(x): integrating factor IF = e^(∫P dx); solution y × IF = ∫ Q × IF dx + C.
- Growth and decay: dy/dt = ky gives y = y₀e^(kt).

!!! note "How NDA asks this"
    Order and degree, forming an equation by eliminating constants, and solving variables-separable, homogeneous or linear first-order equations.
