# Engineering Mathematics I

Engineering Mathematics I is the first-semester calculus and linear algebra paper taken by almost every B.Tech student in India. It builds the tools used later in mechanics, circuits, signals, thermodynamics and machine learning: limits and series, functions of several variables, special integrals, double and triple integrals, and matrices. These notes follow the common core of the AICTE model curriculum in five units. Each unit has compact notes with fully worked examples, five exam questions with model answers (2, 5 and 10 marks), and a six-question quiz. All formulas are written in plain text so they read easily on a phone.

## Unit 1: Differential Calculus – Mean Value Theorems, Series and Indeterminate Forms

### Why this unit matters

Differential calculus tells us how a function changes. The mean value theorems connect the average rate of change over an interval with the instantaneous rate at some point inside it. Taylor's and Maclaurin's series let us replace complicated functions by polynomials, which is how calculators and computer programs evaluate sin x or eˣ. L'Hospital's rule then helps us evaluate limits that first look meaningless, such as 0/0.

### Rolle's theorem

**Rolle's theorem:** If f is continuous on [a, b], differentiable on (a, b) and f(a) = f(b), then there is at least one c in (a, b) with f'(c) = 0.

Geometrically, if a smooth curve starts and ends at the same height, somewhere in between the tangent is horizontal.

**Example:** Verify Rolle's theorem for f(x) = x² − 5x + 6 on [2, 3].

**Solution:** f is a polynomial, so it is continuous and differentiable everywhere. f(2) = 4 − 10 + 6 = 0 and f(3) = 9 − 15 + 6 = 0, so f(2) = f(3). Now f'(x) = 2x − 5 = 0 gives c = 2.5, which lies in (2, 3). Hence the theorem is verified.

### Lagrange's and Cauchy's mean value theorems

**Lagrange's mean value theorem (LMVT):** If f is continuous on [a, b] and differentiable on (a, b), then for some c in (a, b),
f'(c) = [f(b) − f(a)] / (b − a).

The tangent at c is parallel to the chord joining the end points. Rolle's theorem is the special case f(a) = f(b).

**Cauchy's mean value theorem:** If f and g are continuous on [a, b], differentiable on (a, b) and g'(x) ≠ 0 there, then for some c in (a, b),
[f(b) − f(a)] / [g(b) − g(a)] = f'(c) / g'(c).

Taking g(x) = x gives LMVT back.

**Example:** Find c of LMVT for f(x) = x³ on [1, 3].

**Solution:** [f(3) − f(1)] / (3 − 1) = (27 − 1)/2 = 13. f'(c) = 3c² = 13 gives c = √(13/3) ≈ 2.08, which lies in (1, 3).

### Taylor's and Maclaurin's series

If f has derivatives of all orders near x = a, **Taylor's series** about a is
f(x) = f(a) + (x − a) f'(a) + (x − a)²/2! f''(a) + (x − a)³/3! f'''(a) + …

Putting a = 0 gives **Maclaurin's series**:
f(x) = f(0) + x f'(0) + x²/2! f''(0) + x³/3! f'''(0) + …

| Function | Maclaurin series | Valid for |
|---|---|---|
| eˣ | 1 + x + x²/2! + x³/3! + … | all x |
| sin x | x − x³/3! + x⁵/5! − … | all x |
| cos x | 1 − x²/2! + x⁴/4! − … | all x |
| log(1 + x) | x − x²/2 + x³/3 − x⁴/4 + … | −1 < x ≤ 1 |
| (1 + x)ⁿ | 1 + nx + n(n − 1)x²/2! + … | |x| < 1 |

Known series can be multiplied or substituted to get new ones quickly.

**Example:** Expand eˣ sin x up to the term in x³.

**Solution:** eˣ sin x = (1 + x + x²/2 + x³/6 + …)(x − x³/6 + …). Collecting terms: x + x² + (1/2 − 1/6)x³ + … = x + x² + x³/3 + …

A Taylor example about a point other than zero: for f(x) = log x about x = 1, f(1) = 0, f'(1) = 1, f''(1) = −1, f'''(1) = 2, so log x = (x − 1) − (x − 1)²/2 + (x − 1)³/3 − …

### Indeterminate forms and L'Hospital's rule

Forms such as 0/0, ∞/∞, 0 × ∞, ∞ − ∞, 1^∞, 0⁰ and ∞⁰ are called **indeterminate forms** because their value cannot be read off directly.

**L'Hospital's rule:** If f(x)/g(x) takes the form 0/0 or ∞/∞ as x → a, then lim f(x)/g(x) = lim f'(x)/g'(x), provided the right side exists. The rule may be applied again if the new limit is still indeterminate.

How to handle the other forms:
- **0 × ∞:** rewrite f·g as f/(1/g) to get 0/0 or ∞/∞.
- **∞ − ∞:** combine into a single fraction.
- **1^∞, 0⁰, ∞⁰:** let y = f^g, take log y = g log f, find its limit L, then the answer is e^L.

**Example:** Evaluate lim (x → 0) (eˣ − 1 − x)/x².

**Solution:** Form 0/0. Differentiate: lim (eˣ − 1)/(2x), still 0/0. Differentiate again: lim eˣ/2 = 1/2.

**Example:** Evaluate lim (x → 0⁺) x log x.

**Solution:** Form 0 × (−∞). Write it as log x / (1/x), form −∞/∞. By the rule, lim (1/x)/(−1/x²) = lim (−x) = 0.

**Key points to remember**
- Rolle's theorem needs continuity on [a, b], differentiability on (a, b) and f(a) = f(b).
- LMVT: f'(c) = [f(b) − f(a)]/(b − a); the tangent at c is parallel to the chord.
- Maclaurin's series is Taylor's series about x = 0.
- Memorise the series of eˣ, sin x, cos x and log(1 + x); build others from them.
- L'Hospital's rule applies only to 0/0 or ∞/∞; convert other forms first.
- For 1^∞, 0⁰ and ∞⁰ forms, take logarithms.

### Exam questions

#### Q1 (2 marks): State Rolle's theorem and give its geometrical meaning.
If f is continuous on the closed interval [a, b], differentiable on the open interval (a, b) and f(a) = f(b), then there exists at least one point c in (a, b) such that f'(c) = 0. Geometrically, if a smooth curve has equal heights at its two end points, there is at least one point between them where the tangent is parallel to the x-axis.

#### Q2 (2 marks): Evaluate lim (x → 0) (1 − cos x)/x².
The limit is of the form 0/0, so apply L'Hospital's rule: lim (sin x)/(2x). This is again 0/0, so differentiate once more to get lim (cos x)/2 = 1/2. Hence the required limit is 1/2.

#### Q3 (5 marks): Verify Lagrange's mean value theorem for f(x) = x² + 2x on [0, 2].
**Statement:** If f is continuous on [a, b] and differentiable on (a, b), then there is a c in (a, b) with f'(c) = [f(b) − f(a)]/(b − a).

**Checking the conditions:**
- f(x) = x² + 2x is a polynomial, so it is continuous on [0, 2].
- f'(x) = 2x + 2 exists for every x, so f is differentiable on (0, 2).

**Finding c:**
- f(0) = 0 and f(2) = 4 + 4 = 8.
- Slope of the chord = (8 − 0)/(2 − 0) = 4.
- Set f'(c) = 2c + 2 = 4, so c = 1.

**Conclusion:** c = 1 lies inside (0, 2), so Lagrange's mean value theorem is verified. Geometrically, the tangent to y = x² + 2x at (1, 3) has slope 4, the same as the chord joining (0, 0) and (2, 8), so the two lines are parallel.

#### Q4 (5 marks): Using known series, expand e^(sin x) in powers of x up to the term in x⁴.
**Method:** Put u = sin x and use eᵘ = 1 + u + u²/2! + u³/3! + u⁴/4! + …

**Step 1 – series for u:** u = sin x = x − x³/6 + … (terms beyond x⁴ are not needed).

**Step 2 – powers of u up to x⁴:**
- u = x − x³/6
- u² = x² − 2·x·x³/6 + … = x² − x⁴/3
- u³ = x³ + (terms of degree 5 and above)
- u⁴ = x⁴ + …

**Step 3 – substitute:**
e^(sin x) = 1 + (x − x³/6) + (x² − x⁴/3)/2 + x³/6 + x⁴/24 + …

**Step 4 – collect terms:**
- Constant: 1
- x: x
- x²: x²/2
- x³: −x³/6 + x³/6 = 0
- x⁴: −x⁴/6 + x⁴/24 = −4x⁴/24 + x⁴/24 = −x⁴/8

**Result:** e^(sin x) = 1 + x + x²/2 − x⁴/8 + …

**Check:** At x = 0.01 the series gives 1.0100499988, which matches the actual value of e^(sin 0.01) to ten decimal places.

#### Q5 (10 marks): State L'Hospital's rule and evaluate (a) lim (x → 0) (x − sin x)/x³, (b) lim (x → 0) (cos x)^(1/x²), (c) lim (x → π/2) (sec x − tan x).
**Introduction:** Limits of the form 0/0 or ∞/∞ cannot be found by direct substitution. L'Hospital's rule states that if f(x)/g(x) takes the form 0/0 or ∞/∞ as x → a, and f and g are differentiable near a with g'(x) ≠ 0, then lim f(x)/g(x) = lim f'(x)/g'(x), provided the second limit exists. Other indeterminate forms are first rewritten as 0/0 or ∞/∞.

**(a) lim (x → 0) (x − sin x)/x³**
- At x = 0 numerator and denominator are both 0, form 0/0.
- First application: lim (1 − cos x)/(3x²), still 0/0.
- Second: lim (sin x)/(6x), still 0/0.
- Third: lim (cos x)/6 = 1/6.
- Answer: **1/6**.

**(b) lim (x → 0) (cos x)^(1/x²)**
- As x → 0, cos x → 1 and 1/x² → ∞, so the form is 1^∞.
- Let y = (cos x)^(1/x²). Then log y = (log cos x)/x², form 0/0.
- Apply the rule: lim (−sin x/cos x)/(2x) = lim (−tan x)/(2x), still 0/0.
- Again: lim (−sec² x)/2 = −1/2.
- So log y → −1/2 and y → e^(−1/2).
- Answer: **e^(−1/2) = 1/√e ≈ 0.6065**.

**(c) lim (x → π/2) (sec x − tan x)**
- Both terms tend to infinity, form ∞ − ∞.
- Combine: sec x − tan x = (1 − sin x)/cos x, which is 0/0 at x = π/2.
- Apply the rule: lim (−cos x)/(−sin x) = lim cos x / sin x = 0/1 = 0.
- Answer: **0**.

**Summary table**

| Part | Original form | Converted form | Value |
|---|---|---|---|
| (a) | 0/0 | 0/0 (three times) | 1/6 |
| (b) | 1^∞ | 0/0 after taking log | e^(−1/2) |
| (c) | ∞ − ∞ | 0/0 after combining | 0 |

**Conclusion:** L'Hospital's rule, used together with algebraic rewriting and logarithms, settles every standard indeterminate form. One must check the form before each application, because applying the rule to a limit that is not 0/0 or ∞/∞ gives wrong answers. The answers can be confirmed numerically: at x = 0.001, part (a) gives 0.16667 and part (b) gives 0.60653.

### Quiz

Q: For f(x) = x² − 4x on [0, 4], the point c given by Rolle's theorem is
A) 1
B) 3
C) 2
D) 4
ANS: C
EXP: f(0) = f(4) = 0 and f'(c) = 2c − 4 = 0 gives c = 2, which lies in (0, 4).

Q: The coefficient of x³ in the Maclaurin series of sin x is
A) −1/6
B) 1/6
C) 1/3
D) −1/3
ANS: A
EXP: sin x = x − x³/3! + …, and 3! = 6, so the coefficient is −1/6.

Q: Which of these is NOT an indeterminate form?
A) 0/0
B) 1^∞
C) ∞ − ∞
D) 0/∞
ANS: D
EXP: 0/∞ simply tends to 0, so it is determinate; the other three need further work.

Q: lim (x → 0) (eˣ − 1)/x equals
A) 0
B) 1
C) e
D) does not exist
ANS: B
EXP: It is 0/0; by L'Hospital's rule the limit is lim eˣ/1 = 1.

Q: Lagrange's mean value theorem reduces to Rolle's theorem when
A) f is a polynomial
B) f'(x) = 0 for all x
C) f(a) = f(b)
D) a = 0
ANS: C
EXP: If f(a) = f(b), the chord slope is zero, so f'(c) = 0, which is Rolle's theorem.

Q: The Taylor series of log x about x = 1 begins with
A) 1 + (x − 1)
B) x − x²/2
C) (x − 1) + (x − 1)²/2
D) (x − 1) − (x − 1)²/2
ANS: D
EXP: f(1) = 0, f'(1) = 1, f''(1) = −1, so log x = (x − 1) − (x − 1)²/2 + …

## Unit 2: Partial Differentiation and Its Applications

### Functions of several variables

Many engineering quantities depend on more than one variable: the temperature of a plate depends on position (x, y), and the volume of a gas depends on pressure and temperature. For z = f(x, y), the **partial derivative** ∂z/∂x is found by differentiating with respect to x while treating y as a constant; ∂z/∂y is defined similarly. Short notation: f_x, f_y, and for second order f_xx, f_xy, f_yy. For functions met in this course, f_xy = f_yx.

### Homogeneous functions and Euler's theorem

A function u(x, y) is **homogeneous of degree n** if u(tx, ty) = tⁿ u(x, y) for all t > 0. For example, x³ + y³ is of degree 3, and (x³ + y³)/(x + y) is of degree 2.

**Euler's theorem:** If u is a homogeneous function of degree n in x and y, then
x ∂u/∂x + y ∂u/∂y = n u.

Second-order form: x² u_xx + 2xy u_xy + y² u_yy = n(n − 1) u.

**Corollary:** If z = f(u) is homogeneous of degree n (while u itself is not), then x u_x + y u_y = n f(u)/f'(u).

**Example:** If u = sin⁻¹[(x² + y²)/(x + y)], show that x u_x + y u_y = tan u.

**Solution:** u itself is not homogeneous, but sin u = (x² + y²)/(x + y) is homogeneous of degree 2 − 1 = 1. With f(u) = sin u and n = 1, the corollary gives x u_x + y u_y = 1 × sin u / cos u = tan u.

### Total derivative and chain rule

If u = f(x, y) and x, y are functions of t, then the **total derivative** is
du/dt = (∂u/∂x)(dx/dt) + (∂u/∂y)(dy/dt).

If y is defined implicitly by f(x, y) = 0, then dy/dx = −f_x / f_y (with f_y ≠ 0).

**Example:** u = x²y with x = t², y = t³. Find du/dt.

**Solution:** u_x = 2xy and u_y = x². du/dt = 2xy(2t) + x²(3t²) = 2t²·t³·2t + t⁴·3t² = 4t⁶ + 3t⁶ = 7t⁶. Check directly: u = t⁴·t³ = t⁷, so du/dt = 7t⁶.

### Jacobians

For u = u(x, y), v = v(x, y), the **Jacobian** is the determinant

∂(u, v)/∂(x, y) = | u_x  u_y |
                  | v_x  v_y |  = u_x v_y − u_y v_x.

Jacobians measure how areas are stretched by a change of variables; they appear as the factor in changing variables inside double integrals.

| Property | Statement |
|---|---|
| Inverse | J × J' = 1, where J = ∂(u, v)/∂(x, y) and J' = ∂(x, y)/∂(u, v) |
| Chain rule | ∂(u, v)/∂(x, y) = ∂(u, v)/∂(r, s) × ∂(r, s)/∂(x, y) |
| Dependence | u and v are functionally related if and only if J = 0 |

**Example:** For x = r cos θ, y = r sin θ, x_r = cos θ, x_θ = −r sin θ, y_r = sin θ, y_θ = r cos θ. So ∂(x, y)/∂(r, θ) = r cos² θ + r sin² θ = r.

### Maxima and minima of functions of two variables

To find extreme values of f(x, y):
1. Solve f_x = 0 and f_y = 0 together to get the **stationary points**.
2. At each point compute r = f_xx, s = f_xy, t = f_yy.
3. Decide:
   - rt − s² > 0 and r < 0: **maximum**
   - rt − s² > 0 and r > 0: **minimum**
   - rt − s² < 0: **saddle point** (neither)
   - rt − s² = 0: test fails; further study needed.

**Example:** Find the extreme values of f(x, y) = x³ + y³ − 3xy.

**Solution:** f_x = 3x² − 3y = 0 gives y = x²; f_y = 3y² − 3x = 0 gives x = y². Substituting, x = x⁴, so x = 0 or x = 1. Stationary points are (0, 0) and (1, 1). Here r = 6x, s = −3, t = 6y.
- At (0, 0): rt − s² = 0 − 9 = −9 < 0, a saddle point.
- At (1, 1): rt − s² = 36 − 9 = 27 > 0 and r = 6 > 0, a minimum. Minimum value f(1, 1) = 1 + 1 − 3 = −1.

### Lagrange's method of undetermined multipliers

To find the extreme values of f(x, y, z) subject to a constraint g(x, y, z) = 0, form F = f + λg (λ is the **Lagrange multiplier**) and solve
F_x = 0, F_y = 0, F_z = 0, g = 0.
Equivalently ∇f = λ∇g at the extreme point. The method avoids solving the constraint for one variable.

**Example:** Find the point on the plane 2x + 3y − z = 5 nearest the origin.

**Solution:** Minimise f = x² + y² + z² with g = 2x + 3y − z − 5 = 0. The conditions 2x = 2λ, 2y = 3λ, 2z = −λ give x = λ, y = 3λ/2, z = −λ/2. Substituting in the plane: 2λ + 9λ/2 + λ/2 = 7λ = 5, so λ = 5/7. The point is (5/7, 15/14, −5/14) and the least distance is √(25/14) = 5/√14, which agrees with the point-to-plane distance formula |−5|/√(4 + 9 + 1).

**Key points to remember**
- Partial derivative: differentiate with respect to one variable, holding the others constant.
- Euler: x u_x + y u_y = n u for a homogeneous u of degree n.
- Total derivative: du/dt = u_x dx/dt + u_y dy/dt; implicit: dy/dx = −f_x/f_y.
- Jacobian of polar coordinates is r; JJ' = 1.
- Extreme values: use rt − s² and the sign of r.
- Lagrange multipliers handle optimisation with constraints.

### Exam questions

#### Q1 (2 marks): State Euler's theorem on homogeneous functions.
If u(x, y) is a homogeneous function of degree n in x and y, that is u(tx, ty) = tⁿ u(x, y), and u has continuous first partial derivatives, then x ∂u/∂x + y ∂u/∂y = n u. For example, u = x² + xy is of degree 2, and x(2x + y) + y(x) = 2x² + 2xy = 2u.

#### Q2 (2 marks): If x = u(1 − v) and y = uv, find ∂(x, y)/∂(u, v).
Here x_u = 1 − v, x_v = −u, y_u = v and y_v = u. So ∂(x, y)/∂(u, v) = x_u y_v − x_v y_u = (1 − v)u − (−u)(v) = u − uv + uv = u.

#### Q3 (5 marks): If u = tan⁻¹[(x³ + y³)/(x − y)], prove that x ∂u/∂x + y ∂u/∂y = sin 2u.
**Idea:** u is not homogeneous, but tan u is.

**Step 1:** tan u = (x³ + y³)/(x − y) = z (say). Replacing x by tx and y by ty, z becomes t³(x³ + y³)/[t(x − y)] = t² z. So z is homogeneous of degree n = 2.

**Step 2 – apply Euler's theorem to z:** x z_x + y z_y = 2z.

**Step 3 – express in terms of u:** z = tan u, so z_x = sec² u · u_x and z_y = sec² u · u_y. Substituting,
sec² u (x u_x + y u_y) = 2 tan u.

**Step 4 – simplify:**
x u_x + y u_y = 2 tan u / sec² u = 2 (sin u / cos u) cos² u = 2 sin u cos u = sin 2u.

**Hence proved.** (This is the corollary x u_x + y u_y = n f(u)/f'(u) with f(u) = tan u and n = 2.) A numerical check at x = 1.3, y = 0.7 gives both sides equal to 0.44747.

#### Q4 (5 marks): (a) If u = x² + y² with x = eᵗ and y = e^(−t), find du/dt. (b) If x³ + y³ = 3axy, find dy/dx.
**(a) Total derivative**
- u_x = 2x, u_y = 2y, dx/dt = eᵗ, dy/dt = −e^(−t).
- du/dt = u_x dx/dt + u_y dy/dt = 2x·eᵗ + 2y·(−e^(−t)) = 2e²ᵗ − 2e^(−2t).
- Check by direct substitution: u = e²ᵗ + e^(−2t), so du/dt = 2e²ᵗ − 2e^(−2t). The answers agree.

**(b) Implicit differentiation**
- Write f(x, y) = x³ + y³ − 3axy = 0.
- f_x = 3x² − 3ay and f_y = 3y² − 3ax.
- dy/dx = −f_x / f_y = −(3x² − 3ay)/(3y² − 3ax) = (ay − x²)/(y² − ax), provided y² ≠ ax.

**Note:** The formula dy/dx = −f_x/f_y is itself a consequence of the total derivative: differentiating f(x, y) = 0 with respect to x gives f_x + f_y (dy/dx) = 0.

#### Q5 (10 marks): An open-top rectangular water tank must hold 32 m³. Using Lagrange's method, find the dimensions that use the least sheet metal. If the sheet costs ₹500 per m², find the minimum cost.
**Introduction:** In design problems we often minimise material subject to a fixed capacity. Lagrange's method of multipliers handles such constrained problems without eliminating a variable.

**Formulation:** Let the length, breadth and height be x, y and z metres. The tank has a base and four sides but no top.
- Area to minimise: S = xy + 2xz + 2yz
- Constraint: g = xyz − 32 = 0

**Lagrange function:** F = xy + 2xz + 2yz − λ(xyz − 32). Setting partial derivatives to zero:
1. F_x = y + 2z − λyz = 0
2. F_y = x + 2z − λxz = 0
3. F_z = 2x + 2y − λxy = 0
4. xyz = 32

**Solving:**
- From (1): λ = (y + 2z)/(yz) = 1/z + 2/y.
- From (2): λ = (x + 2z)/(xz) = 1/z + 2/x.
- Equating: 2/y = 2/x, so x = y.
- From (3) with y = x: 4x = λx², so λ = 4/x.
- Put in (1): x + 2z = (4/x)(x)(z) = 4z, so x = 2z.
- Constraint: (2z)(2z)(z) = 4z³ = 32, so z³ = 8 and z = 2.
- Hence x = y = 4.

**Dimensions:** length 4 m, breadth 4 m, height 2 m.

**Least area:** S = 4 × 4 + 2 × 4 × 2 + 2 × 4 × 2 = 16 + 16 + 16 = 48 m².

**Minimum cost:** 48 × ₹500 = ₹24,000.

**Why it is a minimum:** S becomes very large when any dimension tends to zero (for example, a very shallow tank needs a huge base), so the only stationary point gives the least area.

| Quantity | Value |
|---|---|
| Base | 4 m × 4 m |
| Height | 2 m |
| Sheet area | 48 m² |
| Cost at ₹500/m² | ₹24,000 |

**Conclusion:** For an open tank of fixed volume, the least material is used when the base is square and the height is half the side of the base. Lagrange's method reached this result directly from the three symmetric conditions and the constraint.

### Quiz

Q: The function u = (x² + y²)/(x + y) is homogeneous of degree
A) 1
B) 2
C) 3
D) 0
ANS: A
EXP: The numerator has degree 2 and the denominator degree 1, so the quotient has degree 2 − 1 = 1.

Q: If u is homogeneous of degree 3, then x u_x + y u_y equals
A) u
B) 6u
C) 3u
D) u/3
ANS: C
EXP: By Euler's theorem, x u_x + y u_y = n u with n = 3.

Q: The Jacobian ∂(x, y)/∂(r, θ) for x = r cos θ, y = r sin θ is
A) 1
B) r²
C) 1/r
D) r
ANS: D
EXP: The determinant equals r cos² θ + r sin² θ = r.

Q: At a stationary point, rt − s² < 0 means the point is
A) a saddle point
B) a maximum
C) a minimum
D) undecided
ANS: A
EXP: A negative value of rt − s² means the function rises in one direction and falls in another, so it is a saddle point.

Q: For f(x, y) = x² + y² − 4x + 6y, the stationary point is
A) (−2, 3)
B) (2, −3)
C) (4, −6)
D) (0, 0)
ANS: B
EXP: f_x = 2x − 4 = 0 and f_y = 2y + 6 = 0 give (2, −3).

Q: If f(x, y) = 0 defines y as a function of x, then dy/dx equals
A) f_x / f_y
B) f_y / f_x
C) −f_x / f_y
D) −f_y / f_x
ANS: C
EXP: Differentiating f(x, y) = 0 gives f_x + f_y dy/dx = 0, so dy/dx = −f_x/f_y.

## Unit 3: Integral Calculus – Beta and Gamma Functions, Applications and Improper Integrals

### Improper integrals

A definite integral ∫ₐᵇ f(x) dx is **improper** if a limit of integration is infinite or if f becomes unbounded somewhere in [a, b]. It is defined as a limit:
- ∫ₐ^∞ f(x) dx = lim (R → ∞) ∫ₐᴿ f(x) dx
- If f is unbounded at x = a: ∫ₐᵇ f(x) dx = lim (ε → 0⁺) ∫ from a + ε to b of f(x) dx

If the limit is finite the integral **converges**; otherwise it **diverges**.

| Integral | Converges when | Value |
|---|---|---|
| ∫₁^∞ dx/xᵖ | p > 1 | 1/(p − 1) |
| ∫₀¹ dx/xᵖ | p < 1 | 1/(1 − p) |
| ∫₀^∞ e^(−ax) dx | a > 0 | 1/a |

For example, ∫₀¹ dx/√x = 2 converges, while ∫₀¹ dx/x diverges because log x → −∞ as x → 0⁺.

### The gamma function

**Definition:** Γ(n) = ∫₀^∞ e^(−x) x^(n − 1) dx, for n > 0.

Main properties:
- Γ(1) = 1
- **Recurrence:** Γ(n + 1) = n Γ(n) (proved by integration by parts)
- For a positive integer n, Γ(n + 1) = n!
- Γ(1/2) = √π
- A useful form: ∫₀^∞ e^(−kx) x^(n − 1) dx = Γ(n)/kⁿ, for k > 0.

**Example:** Γ(7/2) = (5/2)(3/2)(1/2) Γ(1/2) = (15/8)√π ≈ 3.323.

**Example:** ∫₀^∞ x⁴ e^(−x) dx = Γ(5) = 4! = 24.

### The beta function

**Definition:** β(m, n) = ∫₀¹ x^(m − 1) (1 − x)^(n − 1) dx, for m, n > 0.

Main properties:
- **Symmetry:** β(m, n) = β(n, m)
- **Relation with gamma:** β(m, n) = Γ(m) Γ(n) / Γ(m + n)
- **Trigonometric form:** ∫₀^(π/2) sinᵖ θ cos^q θ dθ = (1/2) β((p + 1)/2, (q + 1)/2), for p, q > −1.

**Example:** Evaluate ∫₀¹ x³(1 − x)⁴ dx.

**Solution:** This is β(4, 5) = Γ(4)Γ(5)/Γ(9) = 3! × 4!/8! = 6 × 24/40320 = 144/40320 = 1/280.

**Example:** Evaluate ∫₀^(π/2) sin⁴ θ cos² θ dθ.

**Solution:** With p = 4 and q = 2 the integral is (1/2) β(5/2, 3/2) = (1/2) Γ(5/2) Γ(3/2)/Γ(4). Now Γ(5/2) = (3/4)√π, Γ(3/2) = (1/2)√π and Γ(4) = 6. So the value is (1/2) × (3π/8)/6 = 3π/96 = π/32.

### Applications: area

The area between the curves y = f(x) (upper) and y = g(x) (lower) from x = a to x = b is
A = ∫ₐᵇ [f(x) − g(x)] dx.
First find the points of intersection to fix the limits.

**Example:** Area between y = x and y = x².

**Solution:** The curves meet where x² = x, that is at x = 0 and x = 1. Between them the line is above the parabola, so A = ∫₀¹ (x − x²) dx = 1/2 − 1/3 = 1/6 square units.

The area of the ellipse x²/a² + y²/b² = 1 works out to πab by the same method.

### Applications: volume of revolution

When the region under y = f(x), a ≤ x ≤ b, is rotated about the x-axis, the volume of the solid generated is
V = π ∫ₐᵇ y² dx (disc method).
For rotation about the y-axis, V = π ∫ x² dy between the y-limits.

**Example:** The region under y = √x from x = 0 to x = 4 is rotated about the x-axis. Find the volume.

**Solution:** V = π ∫₀⁴ x dx = π × 16/2 = 8π cubic units.

Rotating the semicircle y = √(r² − x²), −r ≤ x ≤ r, gives V = π ∫ (r² − x²) dx = (4/3)πr³, the volume of a sphere.

**Key points to remember**
- An improper integral is a limit; it converges only if the limit is finite.
- ∫₁^∞ dx/xᵖ converges only for p > 1.
- Γ(n + 1) = n Γ(n), Γ(n + 1) = n!, Γ(1/2) = √π.
- β(m, n) = Γ(m)Γ(n)/Γ(m + n), and β is symmetric.
- ∫₀^(π/2) sinᵖ θ cos^q θ dθ = (1/2) β((p + 1)/2, (q + 1)/2).
- Area = ∫ (upper − lower) dx; volume about x-axis = π ∫ y² dx.

### Exam questions

#### Q1 (2 marks): Evaluate Γ(7/2), given Γ(1/2) = √π.
Using Γ(n + 1) = n Γ(n) repeatedly, Γ(7/2) = (5/2) Γ(5/2) = (5/2)(3/2) Γ(3/2) = (5/2)(3/2)(1/2) Γ(1/2). Hence Γ(7/2) = (15/8)√π, which is about 3.323.

#### Q2 (2 marks): Test the convergence of ∫₁^∞ dx/x² and find its value if it converges.
By definition, ∫₁^∞ dx/x² = lim (R → ∞) [−1/x]₁ᴿ = lim (R → ∞) (1 − 1/R) = 1. The limit is finite, so the integral converges and its value is 1. This agrees with the rule that ∫₁^∞ dx/xᵖ converges for p > 1.

#### Q3 (5 marks): Prove that β(m, n) = β(n, m) and hence evaluate ∫₀¹ x²(1 − x)⁵ dx.
**Definition:** β(m, n) = ∫₀¹ x^(m − 1)(1 − x)^(n − 1) dx, where m, n > 0.

**Proof of symmetry:**
- Put x = 1 − t, so dx = −dt. When x = 0, t = 1; when x = 1, t = 0.
- β(m, n) = ∫₁⁰ (1 − t)^(m − 1) t^(n − 1) (−dt) = ∫₀¹ t^(n − 1)(1 − t)^(m − 1) dt.
- The last integral is β(n, m) by definition. Hence β(m, n) = β(n, m).

**Evaluation:**
- ∫₀¹ x²(1 − x)⁵ dx has m − 1 = 2 and n − 1 = 5, so it is β(3, 6).
- β(3, 6) = Γ(3) Γ(6)/Γ(9) = 2! × 5!/8!.
- = 2 × 120/40320 = 240/40320 = 1/168.

**Answer:** ∫₀¹ x²(1 − x)⁵ dx = 1/168. By symmetry this also equals ∫₀¹ x⁵(1 − x)² dx. Expanding the integrand and integrating term by term gives the same value, about 0.005952.

#### Q4 (5 marks): Find the area enclosed between the parabola y² = 4x and the line y = 2x.
**Step 1 – sketch and intersections:** The parabola y² = 4x opens to the right; in the first quadrant its upper branch is y = 2√x. Put y = 2x into y² = 4x: 4x² = 4x, so x = 0 or x = 1. The points of intersection are (0, 0) and (1, 2).

**Step 2 – which curve is above:** At x = 1/4, the parabola gives y = 2 × 1/2 = 1 and the line gives y = 1/2. So the parabola is above the line on (0, 1).

**Step 3 – set up the integral:**
A = ∫₀¹ (2√x − 2x) dx.

**Step 4 – integrate:**
- ∫₀¹ 2√x dx = 2 × (2/3) x^(3/2) from 0 to 1 = 4/3.
- ∫₀¹ 2x dx = [x²]₀¹ = 1.
- A = 4/3 − 1 = 1/3.

**Answer:** The enclosed area is 1/3 square unit.

**Diagram in words:** the region is a thin crescent in the first quadrant, bounded above by the curve y = 2√x and below by the straight line from the origin to (1, 2).

#### Q5 (10 marks): Using beta and gamma functions, evaluate (a) ∫₀^∞ e^(−x²) dx, (b) ∫₀^(π/2) sin⁵ θ cos³ θ dθ, (c) ∫₀^∞ x⁶ e^(−2x) dx.
**Introduction:** Beta and gamma functions turn many hard definite integrals into simple arithmetic. The key results are Γ(n) = ∫₀^∞ e^(−x) x^(n − 1) dx, Γ(n + 1) = nΓ(n), Γ(1/2) = √π, β(m, n) = Γ(m)Γ(n)/Γ(m + n) and ∫₀^(π/2) sinᵖ θ cos^q θ dθ = (1/2)β((p + 1)/2, (q + 1)/2).

**(a) ∫₀^∞ e^(−x²) dx**
- Substitute x² = t, so x = t^(1/2) and dx = (1/2) t^(−1/2) dt. The limits stay 0 to ∞.
- The integral becomes ∫₀^∞ e^(−t) (1/2) t^(−1/2) dt = (1/2) ∫₀^∞ e^(−t) t^(1/2 − 1) dt.
- This is (1/2) Γ(1/2) = √π/2.
- **Answer: √π/2 ≈ 0.8862.** This is the Gaussian integral used in probability and heat conduction.

**(b) ∫₀^(π/2) sin⁵ θ cos³ θ dθ**
- Here p = 5 and q = 3, so the integral is (1/2) β(3, 2).
- β(3, 2) = Γ(3)Γ(2)/Γ(5) = 2! × 1!/4! = 2/24 = 1/12.
- The integral = (1/2)(1/12) = 1/24.
- **Check by substitution:** put sin θ = s, cos θ dθ = ds: ∫₀¹ s⁵(1 − s²) ds = 1/6 − 1/8 = 1/24. ✓
- **Answer: 1/24.**

**(c) ∫₀^∞ x⁶ e^(−2x) dx**
- Substitute 2x = t, so x = t/2 and dx = dt/2.
- The integral becomes ∫₀^∞ (t/2)⁶ e^(−t) (dt/2) = (1/2⁷) ∫₀^∞ t⁶ e^(−t) dt.
- ∫₀^∞ t⁶ e^(−t) dt = Γ(7) = 6! = 720.
- The integral = 720/128 = 45/8.
- This also follows from the formula ∫₀^∞ e^(−kx) x^(n − 1) dx = Γ(n)/kⁿ with n = 7, k = 2.
- **Answer: 45/8 = 5.625.**

**Summary**

| Part | Reduced to | Value |
|---|---|---|
| (a) | (1/2) Γ(1/2) | √π/2 |
| (b) | (1/2) β(3, 2) | 1/24 |
| (c) | Γ(7)/2⁷ | 45/8 |

**Conclusion:** Each integral was matched to a standard form by a simple substitution. Part (a) has no elementary antiderivative, yet the gamma function gives its exact value, which shows why these special functions are worth learning. All three values were also confirmed by numerical integration.

### Quiz

Q: The value of Γ(5) is
A) 120
B) 5
C) 25
D) 24
ANS: D
EXP: Γ(n + 1) = n!, so Γ(5) = 4! = 24.

Q: Γ(1/2) equals
A) π
B) √π
C) π/2
D) 1/2
ANS: B
EXP: Γ(1/2) = √π, which follows from the Gaussian integral ∫₀^∞ e^(−x²) dx = √π/2.

Q: β(m, n) in terms of gamma functions is
A) Γ(m)Γ(n)/Γ(m + n)
B) Γ(m + n)/[Γ(m)Γ(n)]
C) Γ(m)Γ(n)Γ(m + n)
D) Γ(m) + Γ(n)
ANS: A
EXP: The standard relation is β(m, n) = Γ(m)Γ(n)/Γ(m + n).

Q: The improper integral ∫₁^∞ dx/xᵖ converges when
A) p < 1
B) p = 1
C) p > 1
D) for all p
ANS: C
EXP: Its value is 1/(p − 1) for p > 1; for p ≤ 1 the integral grows without bound.

Q: The area bounded by y = x and y = x² is
A) 1/2
B) 1/3
C) 1/4
D) 1/6
ANS: D
EXP: Area = ∫₀¹ (x − x²) dx = 1/2 − 1/3 = 1/6.

Q: The volume generated by rotating y = √x, 0 ≤ x ≤ 4, about the x-axis is
A) 8π
B) 16π
C) 4π
D) 2π
ANS: A
EXP: V = π ∫₀⁴ (√x)² dx = π ∫₀⁴ x dx = 8π.

## Unit 4: Multiple Integrals

### Double integrals

The **double integral** ∬_R f(x, y) dA adds up f over a region R in the plane. If f = 1 it gives the area of R; if f is a surface density it gives mass; if f is a height it gives a volume. It is evaluated as an **iterated integral**: integrate with respect to one variable keeping the other fixed, then integrate the result.

For a rectangle a ≤ x ≤ b, c ≤ y ≤ d:
∬_R f dA = ∫ from a to b [∫ from c to d of f(x, y) dy] dx.

**Example:** Evaluate ∫₀¹ ∫₀² (x + y) dy dx.

**Solution:** Inner integral: ∫₀² (x + y) dy = 2x + 2. Outer: ∫₀¹ (2x + 2) dx = 1 + 2 = 3.

### Regions bounded by curves

For a region given by a ≤ x ≤ b and g₁(x) ≤ y ≤ g₂(x), the inner limits are functions of x:
∬_R f dA = ∫ₐᵇ ∫ from g₁(x) to g₂(x) of f(x, y) dy dx.
Always integrate the variable with variable limits first.

**Example:** Evaluate ∬ xy dA over the region bounded by y = x and y = x².

**Solution:** The curves meet at x = 0 and x = 1, and for 0 < x < 1 we have x² < x. So
∫₀¹ ∫ from x² to x of xy dy dx = ∫₀¹ x (x² − x⁴)/2 dx = (1/2)(1/4 − 1/6) = (1/2)(1/12) = 1/24.

### Change of order of integration

Sometimes an integral is hard or impossible in the given order but easy in the other. To change the order:
1. Write down the region from the given limits.
2. Sketch it.
3. Describe the same region with the other variable outside.

**Example:** Evaluate ∫₀¹ ∫ from x to 1 of e^(y²) dy dx.

**Solution:** e^(y²) has no elementary antiderivative, so change the order. The region is x ≤ y ≤ 1, 0 ≤ x ≤ 1: the triangle with vertices (0, 0), (0, 1) and (1, 1). With y outside, y goes from 0 to 1 and x from 0 to y:
∫₀¹ ∫₀ʸ e^(y²) dx dy = ∫₀¹ y e^(y²) dy = (1/2)[e^(y²)]₀¹ = (e − 1)/2 ≈ 0.859.

### Double integrals in polar coordinates

When the region is a disc, a sector or a ring, polar coordinates x = r cos θ, y = r sin θ simplify the work. The Jacobian of this change is r, so
**dx dy = r dr dθ** and x² + y² = r².

**Example:** Evaluate ∬ (x² + y²) dA over the disc x² + y² ≤ a².

**Solution:** The disc is 0 ≤ r ≤ a, 0 ≤ θ ≤ 2π. The integral becomes ∫₀^(2π) ∫₀ᵃ r² · r dr dθ = 2π × a⁴/4 = πa⁴/2.

| Region | Polar limits |
|---|---|
| Full disc of radius a | 0 ≤ r ≤ a, 0 ≤ θ ≤ 2π |
| Quarter disc in first quadrant | 0 ≤ r ≤ a, 0 ≤ θ ≤ π/2 |
| Ring a ≤ radius ≤ b | a ≤ r ≤ b, 0 ≤ θ ≤ 2π |
| Whole first quadrant | 0 ≤ r < ∞, 0 ≤ θ ≤ π/2 |

### Triple integrals

The **triple integral** ∭_V f(x, y, z) dV extends the idea to a solid V. With f = 1 it gives the **volume** of V; with f as density it gives mass. It is evaluated as three iterated integrals, innermost first.

**Example:** Evaluate ∫₀¹ ∫₀² ∫₀³ xyz dz dy dx.

**Solution:** The limits are constants and the integrand is a product, so the integral splits: (∫₀¹ x dx)(∫₀² y dy)(∫₀³ z dz) = (1/2)(2)(9/2) = 9/2.

**Example:** Find the volume of the solid in the first octant below the plane x + y + z = 1.

**Solution:** V = ∫₀¹ ∫₀^(1 − x) ∫₀^(1 − x − y) dz dy dx = ∫₀¹ ∫₀^(1 − x) (1 − x − y) dy dx = ∫₀¹ (1 − x)²/2 dx = 1/6.

For solids with circular symmetry, cylindrical coordinates (dV = r dr dθ dz) and spherical coordinates (dV = r² sin φ dr dφ dθ, with φ measured from the z-axis) are used in the same way.

### Uses in engineering

| Quantity | Formula |
|---|---|
| Area of a plane region | ∬_R dx dy |
| Mass of a lamina of density ρ(x, y) | ∬_R ρ dx dy |
| Volume of a solid | ∭_V dx dy dz |
| Mass of a solid of density ρ | ∭_V ρ dV |

**Key points to remember**
- Integrate the variable with variable limits first; the outer limits must be constants.
- Sketch the region before changing the order of integration.
- In polar coordinates dx dy = r dr dθ; never forget the factor r.
- ∬ dA gives area; ∭ dV gives volume.
- Volume of the first-octant tetrahedron x + y + z ≤ 1 is 1/6.
- Constant limits with a product integrand let a multiple integral split into single integrals.

### Exam questions

#### Q1 (2 marks): Evaluate ∫₀¹ ∫₀¹ (x² + y²) dx dy.
The inner integral is ∫₀¹ (x² + y²) dx = 1/3 + y². Integrating with respect to y from 0 to 1 gives 1/3 + 1/3 = 2/3. Hence the value of the double integral is 2/3.

#### Q2 (2 marks): Write the element of area dx dy in polar coordinates and justify it.
With x = r cos θ and y = r sin θ, the Jacobian ∂(x, y)/∂(r, θ) = r cos² θ + r sin² θ = r. Hence dx dy = |J| dr dθ = r dr dθ. Geometrically, a small polar element has sides dr and r dθ, so its area is r dr dθ.

#### Q3 (5 marks): Change the order of integration and evaluate ∫₀¹ ∫ from y to 1 of sin(x²) dx dy.
**Why change the order:** sin(x²) has no elementary antiderivative in x, so the inner integral cannot be done as written.

**Step 1 – region:** The limits say y ≤ x ≤ 1 and 0 ≤ y ≤ 1. This is the triangle with vertices (0, 0), (1, 0) and (1, 1), lying below the line y = x.

**Step 2 – describe it with x outside:** For x from 0 to 1, y runs from 0 up to the line y = x.

**Step 3 – new integral:**
∫₀¹ ∫₀ˣ sin(x²) dy dx.

**Step 4 – evaluate:**
- Inner: ∫₀ˣ sin(x²) dy = x sin(x²), since sin(x²) does not depend on y.
- Outer: ∫₀¹ x sin(x²) dx. Put u = x², du = 2x dx: (1/2) ∫₀¹ sin u du = (1/2)[−cos u]₀¹ = (1 − cos 1)/2.

**Answer:** (1 − cos 1)/2 ≈ 0.2298 (with 1 in radians).

**Diagram in words:** a right triangle in the unit square with the right angle at (1, 0), bounded by the x-axis, the line x = 1 and the diagonal y = x.

#### Q4 (5 marks): Using polar coordinates, evaluate ∫₀^∞ ∫₀^∞ e^(−(x² + y²)) dx dy and hence show that ∫₀^∞ e^(−x²) dx = √π/2.
**Region:** The limits cover the whole first quadrant, which in polar form is 0 ≤ r < ∞, 0 ≤ θ ≤ π/2.

**Change of variables:** x² + y² = r² and dx dy = r dr dθ.

**Evaluation:**
- I = ∫₀^(π/2) ∫₀^∞ e^(−r²) r dr dθ.
- Inner: put t = r², dt = 2r dr: ∫₀^∞ e^(−r²) r dr = (1/2) ∫₀^∞ e^(−t) dt = 1/2.
- Outer: I = (π/2)(1/2) = π/4.

**Deduction:**
- Since e^(−(x² + y²)) = e^(−x²) e^(−y²) and the limits are constant, I = (∫₀^∞ e^(−x²) dx)(∫₀^∞ e^(−y²) dy) = J², where J = ∫₀^∞ e^(−x²) dx.
- So J² = π/4, and since J > 0, J = √π/2.

**Answer:** The double integral equals π/4, and ∫₀^∞ e^(−x²) dx = √π/2 ≈ 0.8862. This links Unit 4 with the result Γ(1/2) = √π used in Unit 3.

#### Q5 (10 marks): (a) Using a triple integral, find the volume of the tetrahedron bounded by the coordinate planes and the plane x/a + y/b + z/c = 1 (a, b, c > 0). (b) Evaluate ∭ xyz dV over the region x ≥ 0, y ≥ 0, z ≥ 0, x + y + z ≤ 1.
**Introduction:** A triple integral of 1 over a solid gives its volume, and a triple integral of a function gives a weighted total such as mass or moment. The tetrahedron in the first octant is the standard region: for fixed x and y, z runs from 0 to the slanting plane; for fixed x, y runs from 0 to the trace of the plane on z = 0; and x runs over its full range.

**(a) Volume of the tetrahedron**
- Limits: 0 ≤ z ≤ c(1 − x/a − y/b), 0 ≤ y ≤ b(1 − x/a), 0 ≤ x ≤ a.
- V = ∫₀ᵃ ∫₀^(b(1 − x/a)) c(1 − x/a − y/b) dy dx.
- Let k = 1 − x/a. Inner integral: c ∫₀^(bk) (k − y/b) dy = c [ky − y²/(2b)] from 0 to bk = c(bk² − bk²/2) = bck²/2.
- Outer: V = (bc/2) ∫₀ᵃ (1 − x/a)² dx. Put u = 1 − x/a, dx = −a du: (bc/2) × a ∫₀¹ u² du = (bc/2)(a/3) = abc/6.
- **Answer: V = abc/6.** With a = b = c = 1 this gives 1/6, as in the notes.

**(b) ∭ xyz dV over x + y + z ≤ 1**
- Limits: 0 ≤ z ≤ 1 − x − y, 0 ≤ y ≤ 1 − x, 0 ≤ x ≤ 1.
- Innermost: ∫₀^(1 − x − y) z dz = (1 − x − y)²/2.
- Middle: with k = 1 − x, ∫₀ᵏ xy (k − y)²/2 dy = (x/2) ∫₀ᵏ y(k − y)² dy.
  - ∫₀ᵏ y(k − y)² dy = ∫₀ᵏ (k²y − 2ky² + y³) dy = k⁴/2 − 2k⁴/3 + k⁴/4 = k⁴(6 − 8 + 3)/12 = k⁴/12.
  - So the middle integral is x(1 − x)⁴/24.
- Outer: (1/24) ∫₀¹ x(1 − x)⁴ dx = (1/24) β(2, 5) = (1/24) × 1! × 4!/6! = (1/24)(24/720) = 1/720.
- **Answer: 1/720.**

**Summary**

| Part | Integrand | Region | Value |
|---|---|---|---|
| (a) | 1 | x/a + y/b + z/c ≤ 1 | abc/6 |
| (b) | xyz | x + y + z ≤ 1 | 1/720 |

**Conclusion:** Choosing the limits carefully, from the innermost variable outwards, reduces a triple integral to routine single integrals. Part (b) also shows how the beta function from Unit 3 shortens the last step. The value 1/720 was confirmed by a Monte Carlo estimate with four million random points.

### Quiz

Q: The value of ∫₀¹ ∫₀² (x + y) dy dx is
A) 2
B) 4
C) 3
D) 3/2
ANS: C
EXP: The inner integral gives 2x + 2, and ∫₀¹ (2x + 2) dx = 1 + 2 = 3.

Q: In polar coordinates, dx dy is replaced by
A) dr dθ
B) r dr dθ
C) r² dr dθ
D) dr dθ / r
ANS: B
EXP: The Jacobian of x = r cos θ, y = r sin θ is r, so dx dy = r dr dθ.

Q: ∬_R dx dy over a region R gives
A) the area of R
B) the volume of R
C) the perimeter of R
D) the centroid of R
ANS: A
EXP: Integrating the constant 1 over a plane region adds up area elements, giving the area.

Q: The volume of the solid x ≥ 0, y ≥ 0, z ≥ 0, x + y + z ≤ 1 is
A) 1/2
B) 1/3
C) 1
D) 1/6
ANS: D
EXP: Integrating (1 − x − y) over the triangle and then (1 − x)²/2 from 0 to 1 gives 1/6.

Q: For the region 0 ≤ x ≤ 1, x ≤ y ≤ 1, the limits after changing the order are
A) 0 ≤ y ≤ 1, y ≤ x ≤ 1
B) 0 ≤ y ≤ 1, 0 ≤ x ≤ y
C) 0 ≤ x ≤ y, 0 ≤ y ≤ x
D) 0 ≤ y ≤ x, 0 ≤ x ≤ 1
ANS: B
EXP: The region is the triangle above y = x in the unit square; for each y, x runs from 0 to y.

Q: ∫₀^(2π) ∫₀ᵃ r dr dθ represents
A) the circumference of a circle of radius a
B) the area of a circle of radius a
C) the volume of a sphere of radius a
D) the area of a square of side a
ANS: B
EXP: It equals 2π × a²/2 = πa², the area of the disc.

## Unit 5: Matrices – Rank, Linear Systems, Eigenvalues and Diagonalisation

### Rank of a matrix

The **rank** of a matrix A, written ρ(A), is the order of the largest non-zero minor of A. Equivalently, it is the number of non-zero rows in an **echelon form** of A. Elementary row operations (swapping rows, multiplying a row by a non-zero number, adding a multiple of one row to another) do not change the rank.

A matrix is in **echelon form** when all zero rows are at the bottom, and the first non-zero entry of each row is to the right of the first non-zero entry of the row above.

**Example:** Find the rank of A = [[1, 2, 3], [2, 4, 6], [1, 1, 1]].

**Solution:** R2 → R2 − 2R1 gives [0, 0, 0]; R3 → R3 − R1 gives [0, −1, −2]. Swapping R2 and R3 gives the echelon form [[1, 2, 3], [0, −1, −2], [0, 0, 0]], which has two non-zero rows. So ρ(A) = 2 (indeed det A = 0).

### Consistency of linear systems

A system of m equations in n unknowns is written AX = B. Form the **augmented matrix** [A | B] and reduce it.

| Condition | Nature of solution |
|---|---|
| ρ(A) ≠ ρ([A | B]) | Inconsistent, no solution |
| ρ(A) = ρ([A | B]) = n | Consistent, unique solution |
| ρ(A) = ρ([A | B]) = r < n | Consistent, infinitely many solutions with n − r free parameters |

A **homogeneous system** AX = 0 always has the trivial solution X = 0. It has non-trivial solutions if and only if ρ(A) < n; for a square A this means det A = 0.

**Example:** Test and solve x + y + z = 6, x + 2y + 3z = 14, x + 4y + 7z = 30.

**Solution:** [A | B] = [[1, 1, 1 | 6], [1, 2, 3 | 14], [1, 4, 7 | 30]]. R2 − R1 and R3 − R1 give [0, 1, 2 | 8] and [0, 3, 6 | 24]; then R3 − 3R2 gives [0, 0, 0 | 0]. So ρ(A) = ρ([A | B]) = 2 < 3: infinitely many solutions with one free parameter. Put z = k: y = 8 − 2k and x = 6 − y − z = k − 2. For k = 0, (x, y, z) = (−2, 8, 0), which satisfies all three equations.

### Eigenvalues and eigenvectors

For a square matrix A, a non-zero vector X is an **eigenvector** with **eigenvalue** λ if AX = λX. The eigenvalues are roots of the **characteristic equation** det(A − λI) = 0. For each λ, the eigenvectors are the non-zero solutions of (A − λI)X = 0.

For a 2 × 2 matrix the characteristic equation is λ² − (trace A)λ + det A = 0. For a 3 × 3 matrix it is λ³ − S₁λ² + S₂λ − S₃ = 0, where S₁ = trace, S₂ = sum of the principal 2 × 2 minors and S₃ = det A.

**Example:** Find the eigenvalues and eigenvectors of A = [[4, 1], [2, 3]].

**Solution:** trace = 7 and det = 12 − 2 = 10, so λ² − 7λ + 10 = 0, giving λ = 5 and λ = 2.
- λ = 5: (A − 5I)X = 0 gives −x + y = 0, so X = (1, 1).
- λ = 2: (A − 2I)X = 0 gives 2x + y = 0, so X = (1, −2).

**Properties of eigenvalues**
- Sum of eigenvalues = trace of A; product = det A.
- The eigenvalues of a triangular or diagonal matrix are its diagonal entries.
- If λ is an eigenvalue of A, then λᵏ is an eigenvalue of Aᵏ, and 1/λ is an eigenvalue of A⁻¹ (A invertible).
- A and its transpose have the same eigenvalues.
- A real symmetric matrix has real eigenvalues, and eigenvectors for distinct eigenvalues are orthogonal.
- A is singular if and only if 0 is an eigenvalue.

### Cayley–Hamilton theorem

**Cayley–Hamilton theorem:** Every square matrix satisfies its own characteristic equation.

If det(A − λI) = 0 is λ² − 5λ − 2 = 0, then A² − 5A − 2I = O. Uses:
- **Inverse:** from A² − 5A − 2I = O, multiply by A⁻¹: A − 5I − 2A⁻¹ = O, so A⁻¹ = (A − 5I)/2.
- **Higher powers:** A³, A⁴, … can be written in terms of lower powers.

**Example:** For A = [[1, 2], [3, 4]], trace = 5 and det = −2, so A² − 5A − 2I = O and A⁻¹ = (A − 5I)/2 = [[−2, 1], [3/2, −1/2]]. Multiplying, A·A⁻¹ = I, as it should.

### Diagonalisation

A square matrix A of order n is **diagonalisable** if there is an invertible P with P⁻¹AP = D, a diagonal matrix. This is possible exactly when A has n linearly independent eigenvectors; then the columns of P are these eigenvectors and D has the matching eigenvalues on its diagonal. Distinct eigenvalues always guarantee this, and every real symmetric matrix is diagonalisable (by an orthogonal P).

For A = [[4, 1], [2, 3]] above, P = [[1, 1], [1, −2]] (columns (1, 1) and (1, −2)) and D = diag(5, 2). Then Aⁿ = P Dⁿ P⁻¹, which makes high powers easy to compute: Dⁿ = diag(5ⁿ, 2ⁿ).

**Key points to remember**
- Rank = number of non-zero rows in echelon form.
- Compare ρ(A) and ρ([A | B]) with n to decide the nature of solutions.
- Eigenvalues solve det(A − λI) = 0; sum = trace, product = determinant.
- Every square matrix satisfies its characteristic equation (Cayley–Hamilton).
- Use Cayley–Hamilton to find A⁻¹ and powers of A.
- P⁻¹AP = D when P has n independent eigenvectors as columns.

### Exam questions

#### Q1 (2 marks): Define the rank of a matrix. What is the rank of a non-singular 3 × 3 matrix?
The rank of a matrix A is the order of the largest square submatrix of A whose determinant (minor) is non-zero; equivalently, it is the number of non-zero rows in an echelon form of A. A non-singular 3 × 3 matrix has a non-zero determinant, which is itself a third-order minor, so its rank is 3.

#### Q2 (2 marks): The eigenvalues of a 3 × 3 matrix A are 1, 2 and 3. Find the eigenvalues of A⁻¹ and A², and the trace and determinant of A.
The eigenvalues of A⁻¹ are the reciprocals 1, 1/2 and 1/3, and the eigenvalues of A² are the squares 1, 4 and 9. The trace of A is the sum of the eigenvalues, 1 + 2 + 3 = 6, and det A is their product, 1 × 2 × 3 = 6.

#### Q3 (5 marks): Test for consistency and solve: x + y + z = 3, x + 2y + 3z = 4, x + 4y + 9z = 6.
**Augmented matrix:**
[A | B] = [[1, 1, 1 | 3], [1, 2, 3 | 4], [1, 4, 9 | 6]]

**Row reduction:**
- R2 → R2 − R1: [0, 1, 2 | 1]
- R3 → R3 − R1: [0, 3, 8 | 3]
- R3 → R3 − 3R2: [0, 0, 2 | 0]

Echelon form: [[1, 1, 1 | 3], [0, 1, 2 | 1], [0, 0, 2 | 0]].

**Rank test:** ρ(A) = 3 and ρ([A | B]) = 3, which equals the number of unknowns n = 3. Hence the system is consistent and has a unique solution. (Also det A = 2 ≠ 0.)

**Back substitution:**
- 2z = 0, so z = 0.
- y + 2z = 1, so y = 1.
- x + y + z = 3, so x = 2.

**Check:** 2 + 1 + 0 = 3 ✓; 2 + 2 + 0 = 4 ✓; 2 + 4 + 0 = 6 ✓.

**Answer:** x = 2, y = 1, z = 0.

#### Q4 (5 marks): Verify the Cayley–Hamilton theorem for A = [[2, −1], [1, 3]] and hence find A⁻¹.
**Characteristic equation:** trace A = 5 and det A = 6 − (−1) = 7. So det(A − λI) = λ² − 5λ + 7 = 0.

**Verification:** We must show A² − 5A + 7I = O.
- A² = [[2·2 + (−1)·1, 2·(−1) + (−1)·3], [1·2 + 3·1, 1·(−1) + 3·3]] = [[3, −5], [5, 8]].
- 5A = [[10, −5], [5, 15]] and 7I = [[7, 0], [0, 7]].
- A² − 5A + 7I = [[3 − 10 + 7, −5 + 5 + 0], [5 − 5 + 0, 8 − 15 + 7]] = [[0, 0], [0, 0]].

So A satisfies its characteristic equation; the theorem is verified.

**Inverse:** Multiply A² − 5A + 7I = O by A⁻¹: A − 5I + 7A⁻¹ = O, so
A⁻¹ = (5I − A)/7 = (1/7) [[3, 1], [−1, 2]].

**Check:** A × [[3, 1], [−1, 2]] = [[6 + 1, 2 − 2], [3 − 3, 1 + 6]] = [[7, 0], [0, 7]] = 7I, so A × A⁻¹ = I ✓.

#### Q5 (10 marks): Find the eigenvalues and eigenvectors of A = [[2, 1, 1], [1, 2, 1], [1, 1, 2]] and diagonalise A.
**Introduction:** To diagonalise A we find its eigenvalues and enough independent eigenvectors, place the eigenvectors as columns of P and verify P⁻¹AP = D. Since A is real and symmetric, its eigenvalues are real and it is always diagonalisable.

**Step 1 – characteristic equation:** λ³ − S₁λ² + S₂λ − S₃ = 0.
- S₁ = trace = 2 + 2 + 2 = 6.
- S₂ = sum of principal 2 × 2 minors = (4 − 1) + (4 − 1) + (4 − 1) = 9.
- S₃ = det A = 2(4 − 1) − 1(2 − 1) + 1(1 − 2) = 6 − 1 − 1 = 4.
- So λ³ − 6λ² + 9λ − 4 = 0.

**Step 2 – roots:** λ = 1 is a root since 1 − 6 + 9 − 4 = 0. Dividing, λ³ − 6λ² + 9λ − 4 = (λ − 1)(λ² − 5λ + 4) = (λ − 1)²(λ − 4). Eigenvalues: **4, 1, 1**. (Check: sum 6 = trace, product 4 = det.)

**Step 3 – eigenvector for λ = 4:** A − 4I = [[−2, 1, 1], [1, −2, 1], [1, 1, −2]].
- From −2x + y + z = 0 and x − 2y + z = 0, subtracting gives −3x + 3y = 0, so x = y; then z = x.
- X₁ = (1, 1, 1).

**Step 4 – eigenvectors for λ = 1:** A − I = [[1, 1, 1], [1, 1, 1], [1, 1, 1]].
- All rows give x + y + z = 0, a rank-1 system with two free variables.
- Two independent solutions: X₂ = (1, −1, 0) and X₃ = (1, 0, −1).

**Step 5 – modal matrix and diagonal form:**
P = [[1, 1, 1], [1, −1, 0], [1, 0, −1]] (columns X₁, X₂, X₃), det P = 3 ≠ 0, so P is invertible.
D = diag(4, 1, 1).

**Step 6 – verification:** AX₁ = (2 + 1 + 1, 1 + 2 + 1, 1 + 1 + 2) = (4, 4, 4) = 4X₁; AX₂ = (2 − 1, 1 − 2, 1 − 1) = (1, −1, 0) = X₂; AX₃ = (2 − 1, 1 − 1, 1 − 2) = (1, 0, −1) = X₃. Hence AP = PD, that is P⁻¹AP = D.

| Eigenvalue | Algebraic multiplicity | Eigenvectors |
|---|---|---|
| 4 | 1 | (1, 1, 1) |
| 1 | 2 | (1, −1, 0), (1, 0, −1) |

**Conclusion:** Although λ = 1 is repeated, it has two independent eigenvectors, so A has three independent eigenvectors and is diagonalisable with D = diag(4, 1, 1). If an orthogonal P is wanted, X₂ and X₃ can be made orthogonal (for example (1, −1, 0) and (1, 1, −2)) and all three vectors normalised.

### Quiz

Q: The rank of the matrix [[1, 2], [2, 4]] is
A) 0
B) 2
C) 3
D) 1
ANS: D
EXP: The second row is twice the first, so the determinant is 0 but the matrix is non-zero; its rank is 1.

Q: A system AX = B in n unknowns has infinitely many solutions when
A) ρ(A) = ρ([A | B]) < n
B) ρ(A) ≠ ρ([A | B])
C) ρ(A) = ρ([A | B]) = n
D) det A ≠ 0
ANS: A
EXP: Equal ranks mean the system is consistent, and rank less than n leaves free parameters.

Q: The eigenvalues of [[3, 0], [5, 7]] are
A) 3 and 5
B) 5 and 7
C) 3 and 7
D) 0 and 7
ANS: C
EXP: The matrix is lower triangular, so its eigenvalues are its diagonal entries 3 and 7.

Q: The sum of the eigenvalues of a square matrix equals its
A) determinant
B) rank
C) trace
D) order
ANS: C
EXP: The sum of the eigenvalues equals the trace, the sum of the diagonal entries.

Q: If the characteristic equation of A is λ² − 4λ + 3 = 0, then by Cayley–Hamilton A⁻¹ equals
A) (A − 4I)/3
B) (4I − A)/3
C) (A + 4I)/3
D) 3A − 4I
ANS: B
EXP: A² − 4A + 3I = O gives A − 4I + 3A⁻¹ = O, so A⁻¹ = (4I − A)/3.

Q: A square matrix is singular if and only if
A) 0 is one of its eigenvalues
B) all its eigenvalues are 1
C) it is symmetric
D) its trace is 0
ANS: A
EXP: det A equals the product of the eigenvalues, so det A = 0 exactly when some eigenvalue is 0.
