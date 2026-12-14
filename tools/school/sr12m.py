"""Class 12 Mathematics (NCERT): theory lessons. Original explanations by A2Z Prep."""
from schoollib import *

RD = '#e03131'

INVF = fig(320, 220, plot([(lambda x: 2 ** x, BL), (lambda x: math.log2(x) if x > 0.01 else -99, OR), (lambda x: x, '#adb5bd')], -3, 5, -3, 5), 'Graph of 2 to the power x and its inverse log base 2 of x, mirror images in y equals x',
           'f(x) = 2ˣ (blue) and its inverse f⁻¹(x) = log₂x (orange) are mirror images in the line y = x (grey).')

ITRIG = fig(320, 220, plot([(lambda x: math.asin(x) if -1 <= x <= 1 else -99, BL), (lambda x: math.acos(x) if -1 <= x <= 1 else -99, OR)], -2, 2, -2, 4), 'Graphs of inverse sine and inverse cosine on minus 1 to 1',
            'sin⁻¹x (blue) runs from −π/2 to π/2; cos⁻¹x (orange) runs from π down to 0. Both exist only for −1 ≤ x ≤ 1.')

MATRIX = fig(340, 170, f'''<g font-size="15"><text x="20" y="90">[</text><text x="34" y="74">2</text><text x="64" y="74">1</text><text x="34" y="106">0</text><text x="64" y="106">3</text><text x="82" y="90">]</text>
<text x="100" y="90">×</text><text x="120" y="90">[</text><text x="134" y="74" fill="{BL}">1</text><text x="164" y="74" fill="{OR}">4</text><text x="134" y="106" fill="{BL}">5</text><text x="164" y="106" fill="{OR}">2</text><text x="182" y="90">]</text>
<text x="200" y="90">=</text><text x="220" y="90">[</text><text x="232" y="74" fill="{BL}">7</text><text x="272" y="74" fill="{OR}">10</text><text x="232" y="106" fill="{BL}">15</text><text x="272" y="106" fill="{OR}">6</text><text x="296" y="90">]</text></g>
<rect x="28" y="58" width="56" height="22" fill="{PK}" fill-opacity=".15"/><rect x="128" y="56" width="22" height="58" fill="{BL}" fill-opacity=".12"/>
<text x="20" y="150" font-size="12">Row 1 of A · column 1 of B = 2×1 + 1×5 = 7</text>''', 'Multiplying two 2 by 2 matrices', 'Each entry of AB is a row of A times a column of B, added up. Row 1 · column 1 = 2×1 + 1×5 = 7.')

DET = fig(320, 160, f'''<path d="M60 130L190 130L250 40L120 40Z" fill="{BL}" fill-opacity=".15" stroke="{BL}" stroke-width="2"/>
<path d="M60 130L190 130" stroke="{OR}" stroke-width="3"/><path d="M60 130L120 40" stroke="{GR}" stroke-width="3"/>
<g font-size="12" font-weight="700"><text x="110" y="148" fill="{OR}">(a, c)</text><text x="60" y="76" fill="{GR}">(b, d)</text><text x="150" y="96">area = |ad − bc|</text></g>''',
          'Parallelogram whose area is a determinant', 'The two columns of a 2×2 matrix are two arrows. The parallelogram they make has area |det A| = |ad − bc|.')

TANG = fig(320, 220, plot([(lambda x: 0.25 * x * x, BL), (lambda x: 1 * (x - 2) + 1, OR)], -3, 5, -2, 6, [(2, 1, 'P(2, 1)', PK)]), 'Tangent line to a parabola at a point',
           'The derivative at P is the slope of the tangent there. For y = x²/4, dy/dx = x/2 = 1 at x = 2, so the tangent (orange) has slope 1.')

MAXMIN = fig(320, 220, plot([(lambda x: x ** 3 / 3 - x * x - 3 * x + 4, BL)], -3, 5, -6, 8, [(-1, 4 + 5 / 3, 'max', GR), (3, -5, 'min', PK)]), 'Cubic with a local maximum and local minimum',
             'f(x) = x³/3 − x² − 3x + 4: f′(x) = (x + 1)(x − 3) = 0 at x = −1 (local maximum) and x = 3 (local minimum).')

AREA = fig(320, 220, plot([(lambda x: 4 - x * x if -2 <= x <= 2 else -99, BL)], -3, 3, -1, 5) + ''.join(
    f'<path d="M{20 + (x + 3) / 6 * 280:.1f} {220 - 20 - (1) / 6 * 180:.1f}V{220 - 20 - (4 - x * x + 1) / 6 * 180:.1f}" stroke="#3b6fe0" stroke-opacity=".35" stroke-width="5"/>' for x in [i / 4 - 2 + 0.125 for i in range(16)]),
             'Area under y equals 4 minus x squared', 'Area between y = 4 − x² and the x-axis = ∫₋₂² (4 − x²) dx = 32/3. Think of it as many thin strips added up.')

DIFFEQ = fig(320, 220, plot([(lambda x, k=k: k * math.exp(0.5 * x), c) for k, c in ((0.5, BL), (1, OR), (2, GR), (-1, PU))], -3, 3, -4, 6), 'Family of solutions of dy/dx equals y over 2',
             'dy/dx = y/2 has the general solution y = Ce^(x/2). Each value of C gives one curve; an initial condition picks one of them.')

VEC = fig(320, 190, f'''<path d="M40 160L200 160" stroke="{BL}" stroke-width="3"/><path d="M192 154l8 6-8 6" fill="{BL}"/><path d="M200 160L260 60" stroke="{OR}" stroke-width="3"/><path d="M252 64l8-4-1 9" fill="{OR}"/>
<path d="M40 160L260 60" stroke="{GR}" stroke-width="3"/><path d="M250 62l10-2-5 9" fill="{GR}"/><g font-size="13" font-weight="700"><text x="110" y="180" fill="{BL}">a</text><text x="240" y="120" fill="{OR}">b</text><text x="130" y="100" fill="{GR}">a + b</text></g>
<text x="20" y="20" font-size="12">Triangle law: b starts at the head of a.</text>''', 'Triangle law of vector addition', 'Vectors add head to tail. a · b = |a||b| cos θ; a × b is perpendicular to both, with size |a||b| sin θ.')

LINE3D = fig(320, 200, f'''<path d="M60 160L60 30M60 160L280 160M60 160L10 195" stroke="currentColor" stroke-opacity=".5"/><g font-size="12"><text x="64" y="30">z</text><text x="280" y="176">y</text><text x="6" y="190">x</text></g>
<circle cx="110" cy="151" r="5" fill="{PK}"/><text x="96" y="172" font-size="12" font-weight="700" fill="{PK}">A</text><path d="M60 180L300 40" stroke="{BL}" stroke-width="2.5"/><path d="M110 150L190 103" stroke="{OR}" stroke-width="4"/><path d="M182 104l9-2-5 8" fill="{OR}"/>
<g font-size="12" font-weight="700"><text x="196" y="96" fill="{OR}">b (direction)</text><text x="160" y="60" fill="{BL}">r = a + λb</text></g>''', 'A line in space through a point along a direction', 'A line in 3D is fixed by one point a on it and a direction b. Every point is r = a + λb for some number λ.')

LPP = fig(320, 220, plot([(lambda x: 4 - x, BL), (lambda x: 6 - 3 * x, OR)], -0.5, 6, -0.5, 7, [(0, 4, 'A(0,4)', PK), (1, 3, 'B(1,3)', PK), (2, 0, 'C(2,0)', PK)]) +
            '<polygon points="41.5,188.0 41.5,92.0 84.6,116.0 127.7,188.0" fill="#2b9348" fill-opacity=".25"/>', 'Feasible region of a linear programme', 'Constraints x + y ≤ 4 (blue) and 3x + y ≤ 6 (orange) with x, y ≥ 0 give a region with corners O, A(0, 4), B(1, 3) and C(2, 0). The best value is always at a corner.')

TREE = fig(330, 200, f'''<g stroke="currentColor" stroke-width="2"><path d="M30 100L130 50M30 100L130 150M150 50L250 25M150 50L250 75M150 150L250 125M150 150L250 175"/></g>
<g font-size="12" font-weight="700"><text x="134" y="54">Bag I ½</text><text x="134" y="155">Bag II ½</text><text x="256" y="29" fill="{RD}">red 3/5</text><text x="256" y="79">black 2/5</text><text x="256" y="129" fill="{RD}">red 1/4</text><text x="256" y="179">black 3/4</text></g>''',
           'Probability tree for choosing a bag then a ball', 'Total probability: P(red) = ½ × 3/5 + ½ × 1/4 = 17/40. Bayes then asks: given red, which bag was it?')

L12M = {}

L12M['relations-and-functions'] = ('Relations can be reflexive, symmetric and transitive; functions can be one-one, onto, composed and inverted.', lesson(
    'A relation links elements of sets; an equivalence relation is reflexive, symmetric and transitive, and a function that is both one-one and onto has an inverse.',
    [p('<b>Types of relations on a set A.</b> <i>Reflexive</i>: (a, a) ∈ R for every a. <i>Symmetric</i>: (a, b) ∈ R ⇒ (b, a) ∈ R. <i>Transitive</i>: (a, b), (b, c) ∈ R ⇒ (a, c) ∈ R. A relation with all three is an <b>equivalence relation</b>; it splits A into separate equivalence classes. Example: “a − b is divisible by 3” on ℤ gives three classes: remainders 0, 1 and 2.'),
     p('<b>Types of functions.</b> f: A → B is <i>one-one</i> (injective) if f(x₁) = f(x₂) ⇒ x₁ = x₂: no two inputs share an output. It is <i>onto</i> (surjective) if every element of B is an output. Both together: <i>bijective</i>. f(x) = x² on ℝ is neither (f(2) = f(−2), and −1 is never reached), but on [0, ∞) → [0, ∞) it is bijective.'),
     p('<b>Composition.</b> (g ∘ f)(x) = g(f(x)): do f first, then g. Usually g ∘ f ≠ f ∘ g.'),
     INVF,
     p('<b>Inverse.</b> If f is bijective, f⁻¹ undoes it: f⁻¹(f(x)) = x. To find it, write y = f(x) and solve for x. Its graph is the mirror image of f’s graph in the line y = x.')],
    ['Equivalence = reflexive + symmetric + transitive.', 'One-one: different inputs, different outputs.', 'Onto: range = codomain.', 'Only bijections have inverses.', 'g ∘ f means f first.'],
    box=['Reflexive: aRa · Symmetric: aRb ⇒ bRa · Transitive: aRb, bRc ⇒ aRc', '(g∘f)(x) = g(f(x))', 'f⁻¹(f(x)) = x'],
    example=('Show f: ℝ → ℝ, f(x) = 3x + 2 is a bijection and find its inverse.', 'One-one: 3x₁ + 2 = 3x₂ + 2 ⇒ x₁ = x₂.', 'Onto: for any y, x = (y − 2)/3 is real and f(x) = y.', 'So f⁻¹(y) = (y − 2)/3.'),
    mistakes=['Checking onto needs the codomain; the same rule can be onto for one codomain and not another.', 'g ∘ f applies f first, not g.', 'A relation can be symmetric and transitive without being reflexive.']))

L12M['inverse-trigonometric-functions'] = ('Inverse trig functions give the angle for a given ratio, but only on a restricted principal-value range.', lesson(
    'sin⁻¹x gives the angle whose sine is x, chosen from a fixed principal range so that the answer is unique.',
    [p('<b>Why restrict?</b> sin x is not one-one on ℝ: many angles have the same sine. Restricting it to [−π/2, π/2] makes it a bijection onto [−1, 1], so it has an inverse.'),
     T([['sin⁻¹x', '[−1, 1]', '[−π/2, π/2]'], ['cos⁻¹x', '[−1, 1]', '[0, π]'], ['tan⁻¹x', 'ℝ', '(−π/2, π/2)'], ['cot⁻¹x', 'ℝ', '(0, π)'], ['sec⁻¹x', '|x| ≥ 1', '[0, π] − {π/2}'], ['cosec⁻¹x', '|x| ≥ 1', '[−π/2, π/2] − {0}']], ['Function', 'Domain', 'Principal range']),
     ITRIG,
     p('<b>Useful properties.</b> sin⁻¹(−x) = −sin⁻¹x, tan⁻¹(−x) = −tan⁻¹x, but cos⁻¹(−x) = π − cos⁻¹x. sin⁻¹x + cos⁻¹x = π/2 and tan⁻¹x + cot⁻¹x = π/2. sin(sin⁻¹x) = x always, but sin⁻¹(sin x) = x only when x is in [−π/2, π/2].'),
     p('<b>Finding principal values.</b> Ask “which angle in the principal range has this ratio?” sin⁻¹(−½) = −π/6 (not 7π/6). cos⁻¹(−½) = 2π/3 (in [0, π]).')],
    ['Principal ranges make the functions one-one.', 'sin⁻¹: [−π/2, π/2]; cos⁻¹: [0, π]; tan⁻¹: (−π/2, π/2).', 'cos⁻¹(−x) = π − cos⁻¹x.', 'sin⁻¹x + cos⁻¹x = π/2.'],
    box=['sin⁻¹x + cos⁻¹x = π/2', 'tan⁻¹x + cot⁻¹x = π/2', 'cos⁻¹(−x) = π − cos⁻¹x'],
    example=('Find sin⁻¹(sin 2π/3).', '2π/3 is not in [−π/2, π/2], so the answer is not 2π/3.', 'sin 2π/3 = sin π/3 = √3/2.', 'sin⁻¹(√3/2) = π/3.'),
    mistakes=['sin⁻¹x is not 1/sin x.', 'sin⁻¹(sin x) = x only inside the principal range.', 'cos⁻¹ of a negative number is between π/2 and π, not negative.']))

L12M['matrices'] = ('A matrix is a rectangular array of numbers; you can add, scale and multiply matrices, and use them to solve systems.', lesson(
    'Matrices store numbers in rows and columns; multiply row-by-column, and remember AB is usually not equal to BA.',
    [p('<b>Order and types.</b> An m × n matrix has m rows and n columns. Special types: row, column, square, diagonal, scalar, identity I (1s on the diagonal), zero matrix.'),
     p('<b>Operations.</b> Add or subtract matrices of the same order entry by entry. Multiply by a number k: multiply every entry. These follow the usual rules (A + B = B + A, k(A + B) = kA + kB).'),
     MATRIX,
     p('<b>Multiplication.</b> AB exists when the columns of A equal the rows of B; an m × n times n × p gives m × p. (AB)ᵢⱼ = row i of A · column j of B. Matrix multiplication is associative and distributive but <b>not commutative</b>: AB ≠ BA in general, and AB = O does not mean A = O or B = O.'),
     p('<b>Transpose.</b> Aᵀ swaps rows and columns. (Aᵀ)ᵀ = A, (A + B)ᵀ = Aᵀ + Bᵀ, (AB)ᵀ = BᵀAᵀ (order reverses).'),
     p('<b>Symmetric and skew-symmetric.</b> A is symmetric if Aᵀ = A, skew-symmetric if Aᵀ = −A (diagonal entries then are 0). Every square matrix is the sum of a symmetric and a skew-symmetric matrix: A = ½(A + Aᵀ) + ½(A − Aᵀ).'),
     p('<b>Invertible matrices.</b> A square matrix A is invertible if there is B with AB = BA = I; then B = A⁻¹, and it is unique. (AB)⁻¹ = B⁻¹A⁻¹.')],
    ['Order m × n: m rows, n columns.', 'AB needs columns of A = rows of B.', 'AB ≠ BA in general.', '(AB)ᵀ = BᵀAᵀ; (AB)⁻¹ = B⁻¹A⁻¹.', 'A = symmetric part + skew-symmetric part.'],
    box=['(AB)ᵢⱼ = Σₖ aᵢₖ bₖⱼ', '(AB)ᵀ = BᵀAᵀ', 'A = ½(A + Aᵀ) + ½(A − Aᵀ)'],
    example=('If A = [[1, 2], [3, 4]], find A² − 5A.', 'A² = [[1·1 + 2·3, 1·2 + 2·4], [3·1 + 4·3, 3·2 + 4·4]] = [[7, 10], [15, 22]].', '5A = [[5, 10], [15, 20]].', 'A² − 5A = [[2, 0], [0, 2]] = 2I.'),
    mistakes=['Multiplying entry by entry is not matrix multiplication.', '(AB)ᵀ is BᵀAᵀ, not AᵀBᵀ.', 'You cannot cancel matrices: AB = AC does not give B = C unless A is invertible.']))

L12M['determinants'] = ('A determinant is a number from a square matrix; it tells whether the matrix is invertible and solves linear equations.', lesson(
    'det A measures how a matrix scales area or volume; A has an inverse exactly when det A ≠ 0, and then A⁻¹ = adj A / |A|.',
    [p('<b>Values.</b> 2 × 2: |a b; c d| = ad − bc. 3 × 3: expand along any row or column using cofactors: |A| = a₁₁C₁₁ + a₁₂C₁₂ + a₁₃C₁₃, where the cofactor Cᵢⱼ = (−1)^(i+j) × minor Mᵢⱼ.'),
     DET,
     p('<b>Area of a triangle.</b> With vertices (x₁, y₁), (x₂, y₂), (x₃, y₃): area = ½ |x₁ y₁ 1; x₂ y₂ 1; x₃ y₃ 1| (take the absolute value). Area zero means the points are collinear.'),
     p('<b>Adjoint and inverse.</b> adj A is the transpose of the matrix of cofactors. A(adj A) = (adj A)A = |A| I. If |A| ≠ 0 (A non-singular), A⁻¹ = adj A / |A|. For 2 × 2: swap a and d, change signs of b and c, divide by ad − bc.'),
     p('<b>Properties to remember.</b> |Aᵀ| = |A|; |AB| = |A||B|; |kA| = kⁿ|A| for an n × n matrix; |adj A| = |A|ⁿ⁻¹.'),
     p('<b>Solving equations.</b> Write AX = B. If |A| ≠ 0 there is a unique solution X = A⁻¹B. If |A| = 0, find (adj A)B: if it is not zero there is no solution (inconsistent); if it is zero there may be no solution or infinitely many.')],
    ['|a b; c d| = ad − bc.', 'Cofactor Cᵢⱼ = (−1)^(i+j) Mᵢⱼ.', 'A⁻¹ = adj A / |A| when |A| ≠ 0.', 'Triangle area with a determinant; 0 means collinear.', 'AX = B ⇒ X = A⁻¹B.'],
    box=['A⁻¹ = (1/|A|) adj A', '|AB| = |A||B|,  |kA| = kⁿ|A|', 'Area = ½ |det[[x₁,y₁,1],[x₂,y₂,1],[x₃,y₃,1]]|'],
    example=('Solve 2x + 3y = 8, x − y = −1 using matrices.', 'A = [[2, 3], [1, −1]], |A| = −2 − 3 = −5.', 'A⁻¹ = (1/−5)[[−1, −3], [−1, 2]].', 'X = A⁻¹B = (1/−5)[−1·8 − 3·(−1), −1·8 + 2·(−1)] = (1/−5)[−5, −10] = [1, 2]. So x = 1, y = 2.'),
    mistakes=['Forgetting the sign pattern (+ − +) for cofactors.', '|kA| = kⁿ|A|, not k|A|.', 'adj A is the transpose of the cofactor matrix; skipping the transpose is a common error.']))

L12M['continuity-and-differentiability'] = ('A function is continuous if its graph has no breaks; differentiable if it is also smooth. The chain rule and other tools find derivatives of composite, implicit, inverse, log and parametric functions.', lesson(
    'f is continuous at a when the limit equals f(a); differentiable functions are continuous, and rules like the chain rule let you differentiate almost anything.',
    [p('<b>Continuity.</b> f is continuous at x = a if lim_(x→a⁻) f(x) = lim_(x→a⁺) f(x) = f(a). Polynomials, sin, cos, eˣ and log x (for x > 0) are continuous where defined. Sums, products and quotients (where the denominator ≠ 0) of continuous functions are continuous.'),
     p('<b>Differentiability.</b> f′(a) = lim_(h→0) [f(a + h) − f(a)]/h, if the left and right limits agree. Every differentiable function is continuous, but not the other way round: |x| is continuous at 0 but has a corner there, so it is not differentiable.'),
     TANG,
     p('<b>Chain rule.</b> If y = f(g(x)), dy/dx = f′(g(x)) · g′(x). Example: d/dx sin(x²) = cos(x²) · 2x.'),
     p('<b>Standard derivatives.</b> d(sin⁻¹x)/dx = 1/√(1 − x²); d(cos⁻¹x)/dx = −1/√(1 − x²); d(tan⁻¹x)/dx = 1/(1 + x²); d(eˣ)/dx = eˣ; d(log x)/dx = 1/x.'),
     p('<b>Techniques.</b> <i>Implicit</i>: differentiate both sides, treating y as a function of x (x² + y² = 25 ⇒ dy/dx = −x/y). <i>Logarithmic</i>: for y = xˣ or long products, take logs first: log y = x log x ⇒ dy/dx = xˣ(1 + log x). <i>Parametric</i>: x = f(t), y = g(t) ⇒ dy/dx = (dy/dt)/(dx/dt). <i>Second derivative</i>: d²y/dx² is the derivative of dy/dx.')],
    ['Continuous at a: left limit = right limit = f(a).', 'Differentiable ⇒ continuous, not the reverse.', 'Chain rule: differentiate outside, multiply by derivative of inside.', 'Use logs for xˣ and messy products.', 'Parametric: dy/dx = (dy/dt)/(dx/dt).'],
    box=['f′(a) = lim (f(a+h) − f(a))/h', 'd/dx f(g(x)) = f′(g(x)) g′(x)', 'd/dx tan⁻¹x = 1/(1 + x²)'],
    example=('Find dy/dx if y = (sin x)^x.', 'log y = x log sin x.', '(1/y) dy/dx = log sin x + x · cos x / sin x.', 'dy/dx = (sin x)^x [log sin x + x cot x].'),
    mistakes=['Continuity alone does not give differentiability (check for corners).', 'Forgetting to multiply by the inner derivative in the chain rule.', 'd/dx (xˣ) is not x · xˣ⁻¹; use logarithms.']))

L12M['applications-of-derivatives'] = ('Derivatives measure rates of change and slopes, show where a function rises or falls, and find maximum and minimum values.', lesson(
    'dy/dx is a rate of change: its sign shows whether f increases or decreases, and where it is zero you can find maximum and minimum values.',
    [p('<b>Rate of change.</b> dA/dt is how fast A changes with time. If r grows at 2 cm/s, a circle’s area grows at dA/dt = 2πr · dr/dt.'),
     p('<b>Increasing and decreasing.</b> On an interval, f′(x) > 0 ⇒ f increasing; f′(x) < 0 ⇒ f decreasing. Find where f′(x) = 0, split the number line there, and test the sign in each part.'),
     MAXMIN,
     p('<b>Local maxima and minima.</b> At a turning point f′(c) = 0 (a critical point). <i>First derivative test</i>: if f′ changes from + to −, local maximum; from − to +, local minimum; no change, neither (point of inflexion). <i>Second derivative test</i>: f″(c) < 0 ⇒ maximum, f″(c) > 0 ⇒ minimum, f″(c) = 0 ⇒ test fails.'),
     p('<b>Absolute maximum and minimum on [a, b].</b> Find critical points inside, then compare f at those points and at the ends a and b. The largest is the absolute maximum.'),
     p('<b>Word problems.</b> Write the quantity to optimise as a function of one variable, using the given condition to remove the other. Then differentiate, set to zero and check. Example: a rectangle of perimeter 40 has the largest area when it is a 10 × 10 square.')],
    ['f′ > 0: increasing; f′ < 0: decreasing.', 'Critical points: f′(c) = 0 or f′ undefined.', 'Second derivative: f″ < 0 max, f″ > 0 min.', 'Absolute extremes: compare critical points and end points.'],
    box=['dA/dt = (dA/dr)(dr/dt)', 'f′(c) = 0, f″(c) < 0 ⇒ local max', 'f′(c) = 0, f″(c) > 0 ⇒ local min'],
    example=('Find the local maximum and minimum values of f(x) = x³ − 6x² + 9x + 1.', 'f′(x) = 3x² − 12x + 9 = 3(x − 1)(x − 3) = 0 ⇒ x = 1, 3.', 'f″(x) = 6x − 12: f″(1) = −6 < 0 (max), f″(3) = 6 > 0 (min).', 'Local max f(1) = 5; local min f(3) = 1.'),
    mistakes=['A local maximum need not be the largest value overall.', 'Always check end points for absolute extremes on a closed interval.', 'In rate problems, keep the time derivative of every changing quantity.']))

L12M['integrals'] = ('Integration is the reverse of differentiation; indefinite integrals give families of functions and definite integrals give numbers such as areas.', lesson(
    'An integral undoes a derivative: ∫f(x)dx = F(x) + C when F′(x) = f(x), and ∫ₐᵇ f(x)dx = F(b) − F(a).',
    [p('<b>Standard integrals.</b> ∫xⁿ dx = xⁿ⁺¹/(n + 1) + C (n ≠ −1); ∫(1/x) dx = log|x| + C; ∫eˣ dx = eˣ + C; ∫sin x dx = −cos x + C; ∫cos x dx = sin x + C; ∫sec²x dx = tan x + C; ∫1/(1 + x²) dx = tan⁻¹x + C; ∫1/√(1 − x²) dx = sin⁻¹x + C.'),
     p('<b>Substitution.</b> If the integrand contains a function and its derivative, set t = that function. ∫2x cos(x²) dx: put t = x², dt = 2x dx, giving ∫cos t dt = sin(x²) + C.'),
     p('<b>Partial fractions.</b> Split a rational function: 1/((x − 1)(x + 2)) = (1/3)[1/(x − 1) − 1/(x + 2)], then integrate each part to logs.'),
     p('<b>By parts.</b> ∫u v dx = u∫v dx − ∫(u′ ∫v dx) dx. Choose u by ILATE (Inverse trig, Log, Algebraic, Trig, Exponential). ∫x eˣ dx = x eˣ − eˣ + C. Also useful: ∫eˣ[f(x) + f′(x)] dx = eˣ f(x) + C.'),
     p('<b>Special forms.</b> ∫dx/(x² + a²) = (1/a) tan⁻¹(x/a); ∫dx/(x² − a²) = (1/2a) log|(x − a)/(x + a)|; ∫dx/√(a² − x²) = sin⁻¹(x/a); ∫√(a² − x²) dx = (x/2)√(a² − x²) + (a²/2) sin⁻¹(x/a).'),
     AREA,
     p('<b>Definite integrals.</b> ∫ₐᵇ f(x) dx = F(b) − F(a) (fundamental theorem). Properties: ∫ₐᵇ f = −∫ᵦₐ f; ∫₀ᵃ f(x) dx = ∫₀ᵃ f(a − x) dx; ∫₋ₐᵃ f = 2∫₀ᵃ f if f is even and 0 if f is odd.')],
    ['∫xⁿ dx = xⁿ⁺¹/(n + 1) + C, n ≠ −1.', 'Substitute when a function and its derivative appear.', 'By parts: ILATE picks u.', 'Definite integral = F(b) − F(a).', '∫₀ᵃ f(x)dx = ∫₀ᵃ f(a − x)dx; odd functions over [−a, a] give 0.'],
    box=['∫u v dx = u∫v − ∫(u′∫v)', '∫ₐᵇ f(x)dx = F(b) − F(a)', '∫₋ₐᵃ f = 0 if f is odd'],
    example=('Evaluate ∫₀^(π/2) sin x / (sin x + cos x) dx.', 'Call it I. Using ∫₀ᵃ f(x)dx = ∫₀ᵃ f(a − x)dx: I = ∫₀^(π/2) cos x / (cos x + sin x) dx.', 'Add the two forms: 2I = ∫₀^(π/2) 1 dx = π/2.', 'I = π/4.'),
    mistakes=['Forgetting + C in indefinite integrals.', 'Changing the variable but not the limits in a definite integral.', '∫(1/x)dx = log|x|, not x⁰/0.']))

L12M['application-of-integrals'] = ('Definite integrals find the area enclosed by curves and lines.', lesson(
    'The area between a curve and the x-axis from a to b is ∫ₐᵇ |y| dx; between two curves it is ∫ (upper − lower) dx.',
    [p('<b>Area under a curve.</b> For y = f(x) ≥ 0 on [a, b], area = ∫ₐᵇ f(x) dx. If the curve dips below the axis, that part of the integral is negative, so take the absolute value of each piece separately.'),
     AREA,
     p('<b>Area with the y-axis.</b> Between x = g(y), the y-axis and y = c to y = d: area = ∫꜀ᵈ x dy.'),
     p('<b>Standard areas.</b> Circle x² + y² = a²: πa² (four times ∫₀ᵃ √(a² − x²) dx). Ellipse x²/a² + y²/b² = 1: πab.'),
     p('<b>Method.</b> (1) Sketch the curves. (2) Find where they meet (solve the equations together) to get the limits. (3) Decide which curve is on top. (4) Integrate top minus bottom. Symmetry often lets you find one half and double it.')],
    ['Area = ∫ₐᵇ y dx for y ≥ 0.', 'Split at points where the curve crosses the axis.', 'Between curves: ∫ (upper − lower) dx.', 'Circle πa², ellipse πab.'],
    box=['A = ∫ₐᵇ |f(x)| dx', 'A = ∫ₐᵇ [f(x) − g(x)] dx'],
    example=('Find the area enclosed by the parabola y = x² and the line y = x.', 'Meeting points: x² = x ⇒ x = 0, 1.', 'Between 0 and 1 the line is above the parabola.', 'Area = ∫₀¹ (x − x²) dx = [x²/2 − x³/3]₀¹ = 1/2 − 1/3 = 1/6 square units.'),
    mistakes=['Adding signed integrals when part of the region is below the axis.', 'Getting the upper and lower curves the wrong way round.', 'Forgetting to double when using symmetry.']))

L12M['differential-equations'] = ('A differential equation links a function with its derivatives; solving it means finding the function.', lesson(
    'A differential equation contains dy/dx; separate the variables, use homogeneous substitution, or use an integrating factor to solve it.',
    [p('<b>Order and degree.</b> Order = the highest derivative that appears. Degree = the power of that highest derivative once the equation is a polynomial in derivatives (not defined otherwise, e.g. if sin(dy/dx) appears).'),
     p('<b>Solutions.</b> The general solution has as many arbitrary constants as the order. A particular solution fixes them using given conditions.'),
     DIFFEQ,
     p('<b>Variables separable.</b> If dy/dx = f(x) g(y), rearrange to dy/g(y) = f(x) dx and integrate both sides. dy/dx = y/2 ⇒ ∫dy/y = ∫dx/2 ⇒ log|y| = x/2 + c ⇒ y = Ce^(x/2).'),
     p('<b>Homogeneous equations.</b> If dy/dx = F(y/x) (each term has the same total degree), put y = vx, so dy/dx = v + x dv/dx. The equation becomes separable in v and x.'),
     p('<b>Linear equations.</b> dy/dx + P(x) y = Q(x). Integrating factor IF = e^(∫P dx). Then y × IF = ∫Q × IF dx + C. Example: dy/dx + y/x = x² (x > 0): IF = x, so xy = ∫x³ dx = x⁴/4 + C.')],
    ['Order: highest derivative. Degree: its power (if polynomial).', 'Number of constants = order.', 'Separable: dy/g(y) = f(x)dx.', 'Homogeneous: y = vx.', 'Linear: IF = e^(∫P dx); y·IF = ∫Q·IF dx + C.'],
    box=['dy/dx + Py = Q ⇒ y e^(∫P) = ∫Q e^(∫P) dx + C', 'Homogeneous: y = vx, dy/dx = v + x dv/dx'],
    example=('Solve dy/dx = (1 + y²)/(1 + x²).', 'Separate: dy/(1 + y²) = dx/(1 + x²).', 'Integrate: tan⁻¹y = tan⁻¹x + C.', 'This is the general solution.'),
    mistakes=['Forgetting the constant of integration.', 'Writing the IF as e^P instead of e^(∫P dx).', 'Getting the degree when the equation is not a polynomial in derivatives.']))

L12M['vector-algebra'] = ('Vectors have size and direction; you can add them, find components, and multiply them in two ways: dot and cross.', lesson(
    'A vector has magnitude and direction; the dot product gives a number |a||b| cos θ and the cross product gives a vector of size |a||b| sin θ perpendicular to both.',
    [p('<b>Basics.</b> a = a₁î + a₂ĵ + a₃k̂, |a| = √(a₁² + a₂² + a₃²). Unit vector â = a/|a|. Direction cosines l, m, n = a₁/|a|, a₂/|a|, a₃/|a|, with l² + m² + n² = 1. Position vector of P(x, y, z) is xî + yĵ + zk̂; AB = OB − OA.'),
     VEC,
     p('<b>Addition and section formula.</b> Triangle and parallelogram laws. The point dividing AB in the ratio m : n internally has position vector (mb + na)/(m + n).'),
     p('<b>Dot (scalar) product.</b> a · b = |a||b| cos θ = a₁b₁ + a₂b₂ + a₃b₃. a · b = 0 ⇔ perpendicular. Projection of a on b = a · b / |b|. Angle: cos θ = a · b / (|a||b|).'),
     p('<b>Cross (vector) product.</b> a × b = |a||b| sin θ n̂, perpendicular to both a and b (right-hand rule). In components it is the determinant |î ĵ k̂; a₁ a₂ a₃; b₁ b₂ b₃|. a × b = −(b × a); a × b = 0 ⇔ parallel. |a × b| = area of the parallelogram on a and b; half of it is the triangle’s area.')],
    ['|a| = √(a₁² + a₂² + a₃²); â = a/|a|.', 'a · b = |a||b| cos θ = Σaᵢbᵢ; zero means perpendicular.', 'a × b ⟂ both; |a × b| = parallelogram area.', 'b × a = −a × b.'],
    box=['a · b = a₁b₁ + a₂b₂ + a₃b₃', 'a × b = det[[î, ĵ, k̂],[a₁,a₂,a₃],[b₁,b₂,b₃]]', 'Projection of a on b = a·b / |b|'],
    example=('Find the area of the triangle with sides a = î + 2ĵ + 3k̂ and b = 3î − 2ĵ + k̂.', 'a × b = î(2·1 − 3·(−2)) − ĵ(1·1 − 3·3) + k̂(1·(−2) − 2·3) = 8î + 8ĵ − 8k̂.', '|a × b| = √(64 + 64 + 64) = 8√3.', 'Area = ½ × 8√3 = 4√3 square units.'),
    mistakes=['Dot product gives a number; cross product gives a vector.', 'Missing the minus sign on the ĵ term of the cross product.', 'Cross product is not commutative.']))

L12M['three-dimensional-geometry'] = ('Lines in space are described by a point and a direction; you can find angles between lines and the shortest distance between them.', lesson(
    'A line in 3D is r = a + λb (a point and a direction); direction ratios give angles between lines, and a formula gives the shortest distance between skew lines.',
    [p('<b>Direction cosines and ratios.</b> A line making angles α, β, γ with the axes has direction cosines l = cos α, m = cos β, n = cos γ, with l² + m² + n² = 1. Any numbers a, b, c proportional to them are direction ratios. For the line through P(x₁, y₁, z₁) and Q(x₂, y₂, z₂), direction ratios are x₂ − x₁, y₂ − y₁, z₂ − z₁.'),
     LINE3D,
     p('<b>Equation of a line.</b> Vector form: r = a + λb. Cartesian form: (x − x₁)/a = (y − y₁)/b = (z − z₁)/c. Through two points: r = a + λ(b − a).'),
     p('<b>Angle between lines.</b> cos θ = |a₁a₂ + b₁b₂ + c₁c₂| / (√(a₁² + b₁² + c₁²) √(a₂² + b₂² + c₂²)). Perpendicular when a₁a₂ + b₁b₂ + c₁c₂ = 0; parallel when the direction ratios are proportional.'),
     p('<b>Shortest distance.</b> Two lines in space can be intersecting, parallel or skew (neither). For r = a₁ + λb₁ and r = a₂ + μb₂: d = |(b₁ × b₂) · (a₂ − a₁)| / |b₁ × b₂|. If d = 0 the lines meet. For parallel lines r = a₁ + λb and r = a₂ + μb: d = |b × (a₂ − a₁)| / |b|.')],
    ['l² + m² + n² = 1.', 'Line: r = a + λb, or (x − x₁)/a = (y − y₁)/b = (z − z₁)/c.', 'Angle from direction ratios.', 'Skew lines: d = |(b₁ × b₂)·(a₂ − a₁)| / |b₁ × b₂|.'],
    box=['cos θ = |b₁·b₂| / (|b₁||b₂|)', 'd = |(b₁ × b₂)·(a₂ − a₁)| / |b₁ × b₂|'],
    example=('Find the angle between the lines (x − 2)/2 = (y − 1)/5 = (z + 3)/−3 and (x + 2)/−1 = (y − 4)/8 = (z − 5)/4.', 'Direction ratios: (2, 5, −3) and (−1, 8, 4).', 'Dot: −2 + 40 − 12 = 26. Lengths: √38 and √81 = 9.', 'cos θ = 26/(9√38), so θ = cos⁻¹(26/(9√38)).'),
    mistakes=['Direction ratios are not unique; direction cosines are (up to sign).', 'Using points instead of directions when finding the angle.', 'Forgetting the absolute value in the distance formula.']))

L12M['linear-programming'] = ('Linear programming finds the best (largest or smallest) value of a linear expression under linear constraints, by checking the corners of the feasible region.', lesson(
    'Draw the constraints, shade the region where all hold, and evaluate the objective Z at each corner: the best corner gives the answer.',
    [p('<b>The parts.</b> Decision variables (x, y ≥ 0); an objective function Z = ax + by to maximise or minimise; constraints (linear inequalities).'),
     LPP,
     p('<b>Corner point method.</b> (1) Draw each constraint as a line and shade the side that satisfies it. (2) The common region is the feasible region. (3) Find its corner points (by solving the boundary lines in pairs). (4) Evaluate Z at each corner. (5) In a bounded region, the largest and smallest of these are the maximum and minimum.'),
     p('<b>Unbounded regions.</b> If the region goes on forever, a corner value M is the maximum only if the half-plane ax + by > M has no point in common with the region (similarly for minimum with ax + by < m). Otherwise there is no maximum (or minimum).'),
     p('<b>Example of the picture.</b> Maximise Z = 3x + 2y with x + y ≤ 4, 3x + y ≤ 6, x, y ≥ 0. Corners: O(0, 0) Z = 0; A(0, 4) Z = 8; B(1, 3) Z = 9; C(2, 0) Z = 6. Maximum Z = 9 at (1, 3).')],
    ['Objective function is linear; constraints are linear inequalities.', 'Feasible region: where all constraints hold.', 'The optimum is at a corner point.', 'Unbounded region: check with the extra half-plane test.'],
    box=['Evaluate Z at every corner point', 'Bounded region: max and min both exist'],
    example=('Minimise Z = 200x + 500y with x + 2y ≥ 10, 3x + 4y ≤ 24, x, y ≥ 0.', 'Corners of the feasible region: (0, 5), (4, 3), (0, 6).', 'Z = 2500, 2300, 3000.', 'Minimum Z = 2300 at x = 4, y = 3.'),
    mistakes=['Shading the wrong side of a line: test with (0, 0).', 'Forgetting x, y ≥ 0.', 'Declaring a maximum in an unbounded region without the check.']))

L12M['probability'] = ('Conditional probability, the multiplication rule, total probability and Bayes’ theorem handle events that depend on each other; random variables and distributions describe outcomes with numbers.', lesson(
    'P(A|B) = P(A ∩ B)/P(B) is the probability of A once B is known; Bayes’ theorem turns it round to find the cause from the effect.',
    [p('<b>Conditional probability.</b> P(A|B) = P(A ∩ B)/P(B), with P(B) > 0. It is the chance of A within the smaller world where B happened.'),
     p('<b>Multiplication rule and independence.</b> P(A ∩ B) = P(A) P(B|A). A and B are independent if P(A ∩ B) = P(A) P(B), i.e. knowing one does not change the other. Independent is not the same as mutually exclusive.'),
     TREE,
     p('<b>Total probability.</b> If E₁, E₂, … Eₙ split the sample space, P(A) = Σ P(Eᵢ) P(A|Eᵢ).'),
     p('<b>Bayes’ theorem.</b> P(Eᵢ|A) = P(Eᵢ) P(A|Eᵢ) / Σⱼ P(Eⱼ) P(A|Eⱼ). Use it when you know the result and want the probability of a cause. In the tree, P(Bag I | red) = (½ × 3/5)/(17/40) = 12/17.'),
     p('<b>Random variables.</b> A random variable X assigns a number to each outcome. Its probability distribution lists the values xᵢ and pᵢ, with Σpᵢ = 1. Mean E(X) = Σxᵢpᵢ; variance Var(X) = E(X²) − [E(X)]².'),
     p('<b>Binomial distribution</b> (for reference). n independent trials with success probability p: P(X = r) = ⁿCᵣ pʳ qⁿ⁻ʳ, mean np, variance npq.')],
    ['P(A|B) = P(A ∩ B)/P(B).', 'Independent: P(A ∩ B) = P(A)P(B).', 'Total probability adds over all cases.', 'Bayes finds the cause from the effect.', 'E(X) = Σxp; Var(X) = E(X²) − [E(X)]².'],
    box=['P(A ∩ B) = P(A) P(B|A)', 'P(A) = Σ P(Eᵢ) P(A|Eᵢ)', 'P(Eᵢ|A) = P(Eᵢ)P(A|Eᵢ) / Σ P(Eⱼ)P(A|Eⱼ)'],
    example=('Two dice are thrown. Find the probability that the sum is 8, given that the first die shows an even number.', 'B = first die even: 18 outcomes.', 'A ∩ B: (2, 6), (4, 4), (6, 2): 3 outcomes.', 'P(A|B) = 3/18 = 1/6.'),
    mistakes=['Mixing up P(A|B) and P(B|A).', 'Treating mutually exclusive events as independent.', 'Forgetting that probabilities in a distribution must add to 1.']))
