"""Class 11 Mathematics (NCERT): theory lessons. Original explanations by A2Z Prep."""
from schoollib import *

RD = '#e03131'

VENN = fig(320, 180, f'''<rect x="10" y="10" width="300" height="160" fill="none" stroke="currentColor"/><circle cx="125" cy="90" r="60" fill="{BL}" fill-opacity=".2" stroke="{BL}" stroke-width="2"/><circle cx="195" cy="90" r="60" fill="{OR}" fill-opacity=".2" stroke="{OR}" stroke-width="2"/>
<g font-size="13" font-weight="700"><text x="90" y="40" fill="{BL}">A</text><text x="220" y="40" fill="{OR}">B</text><text x="148" y="95">A ∩ B</text><text x="20" y="160">U</text></g>''', 'Venn diagram of two overlapping sets', 'n(A ∪ B) = n(A) + n(B) − n(A ∩ B): the overlap is counted twice when you add, so subtract it once.')
FUNCS = fig(320, 220, plot([(lambda x: x * x, BL), (lambda x: abs(x), OR), (lambda x: 1 / x if x > .15 else 99, GR), (lambda x: 1 / x if x < -.15 else 99, GR)], -3, 3, -3, 5), 'Graphs of x squared, modulus of x and 1 over x', 'Three common real functions: x² (blue), |x| (orange) and 1/x (green, not defined at 0).')
UNIT = fig(240, 240, f'''<circle cx="120" cy="120" r="90" fill="none" stroke="currentColor" stroke-width="2"/><path d="M20 120H220M120 20V220" stroke="currentColor" stroke-opacity=".4"/>
<path d="M120 120L183.6 56.4" stroke="{BL}" stroke-width="3"/><path d="M183.6 56.4V120" stroke="{OR}" stroke-width="3"/><path d="M120 120H183.6" stroke="{GR}" stroke-width="3"/>
<g font-size="12" font-weight="700"><text x="190" y="90" fill="{OR}">sin θ</text><text x="135" y="138" fill="{GR}">cos θ</text><text x="140" y="108">θ</text><text x="128" y="42" font-size="11">(cos θ, sin θ)</text>
<text x="176" y="20" font-size="11">I: all +</text><text x="14" y="20" font-size="11">II: sin +</text><text x="14" y="234" font-size="11">III: tan +</text><text x="170" y="234" font-size="11">IV: cos +</text></g>''', 'Unit circle with sine and cosine', 'On a circle of radius 1, the point at angle θ is (cos θ, sin θ). The signs in each quadrant follow “All Students Take Coffee”.')
ARGAND = fig(240, 220, f'''<path d="M20 160H220M60 200V20" stroke="currentColor" stroke-opacity=".5"/><path d="M60 160L180 60" stroke="{BL}" stroke-width="3"/><circle cx="180" cy="60" r="5" fill="{BL}"/>
<path d="M180 60V160" stroke="{OR}" stroke-dasharray="4 3"/><path d="M60 60H180" stroke="{OR}" stroke-dasharray="4 3"/><path d="M90 160A30 30 0 0 0 83 141" stroke="{GR}" fill="none" stroke-width="2"/>
<g font-size="12" font-weight="700"><text x="112" y="50">z = 3 + 4i</text><text x="110" y="100" fill="{BL}">|z| = 5</text><text x="96" y="152" fill="{GR}">θ</text><text x="200" y="176">Re</text><text x="64" y="18">Im</text></g>''', 'Complex number on the Argand plane', 'z = x + iy is the point (x, y). Its modulus |z| = √(x² + y²) is the distance from O, and its argument θ is the angle with the real axis.')
INEQ = fig(320, 220, plot([(lambda x: 4 - x, BL), (lambda x: 2 * x - 2, OR)], -1, 5, -2, 5) + '<polygon points="66.7,148.6 66.7,45.7 160.0,97.1 113.3,148.6" fill="#2b9348" fill-opacity=".25"/>', 'Solution region of two linear inequalities', 'x + y ≤ 4 and 2x − y ≥ ... shaded where both hold. Test a point such as (0, 0) to choose the side of each line.')
INEQ = INEQ.replace('x + y ≤ 4 and 2x − y ≥ ... shaded where both hold.', 'Region where x + y ≤ 4, y ≥ 2x − 2, x ≥ 0 and y ≥ 0 all hold.')
PASCAL = fig(320, 170, ''.join(f'<text x="{160 + (k - n / 2) * 36:.0f}" y="{24 + n * 26}" text-anchor="middle" font-size="14" font-weight="700" fill="{[BL, OR, GR, PK, PU, BL][n]}">{math.comb(n, k)}</text>' for n in range(6) for k in range(n + 1)),
              'Pascal’s triangle', 'Each number is the sum of the two above it. Row n gives the binomial coefficients ⁿC₀, ⁿC₁, …, ⁿCₙ.')
LINE = fig(320, 220, plot([(lambda x: 0.5 * x + 1, BL)], -2, 6, -1, 5, [(0, 1, 'c = 1', PK), (2, 2, '', GR), (4, 3, '', GR)]) + '<path d="M180 128H230V102" stroke="#2b9348" stroke-width="2" fill="none"/><text x="236" y="120" font-size="12" font-weight="700" fill="#2b9348">rise 1 / run 2</text>',
            'A straight line with slope one half and intercept one', 'y = mx + c: slope m = rise/run = ½ and y-intercept c = 1.')
CONIC = fig(330, 200, f'''<ellipse cx="80" cy="100" rx="60" ry="35" fill="none" stroke="{BL}" stroke-width="3"/><circle cx="80" cy="100" r="35" fill="none" stroke="{GR}" stroke-width="2" stroke-dasharray="4 3"/>
<path d="M170 30Q200 170 230 30" fill="none" stroke="{OR}" stroke-width="3"/><path d="M245 30Q275 100 245 170M310 30Q280 100 310 170" fill="none" stroke="{PU}" stroke-width="3"/>
<g font-size="12" font-weight="700"><text x="40" y="160" fill="{BL}">ellipse</text><text x="56" y="180" fill="{GR}">circle</text><text x="170" y="190" fill="{OR}">parabola</text><text x="246" y="190" fill="{PU}">hyperbola</text></g>''', 'Circle, ellipse, parabola and hyperbola', 'Cutting a double cone with a plane at different angles gives a circle, an ellipse, a parabola or a hyperbola: the conic sections.')
D3 = fig(300, 220, f'''<path d="M110 150V20M110 150H280M110 150L30 210" stroke="currentColor" stroke-width="1.5"/><g font-size="12"><text x="114" y="20">z</text><text x="280" y="166">y</text><text x="20" y="206">x</text></g>
<circle cx="210" cy="70" r="5" fill="{PK}"/><path d="M210 70V170L150 170M210 170H130M150 170L110 150" stroke="{PK}" stroke-dasharray="4 3" fill="none"/><text x="218" y="66" font-size="12" font-weight="700" fill="{PK}">P(x, y, z)</text>''',
         'A point in three dimensions', 'A point in space needs three coordinates, measured along three perpendicular axes. Distance PQ = √((x₂ − x₁)² + (y₂ − y₁)² + (z₂ − z₁)²).')
LIM = fig(320, 220, plot([(lambda x: (x * x - 4) / (x - 2) if abs(x - 2) > .01 else 99, BL)], -1, 5, -1, 7) + '<circle cx="160" cy="87.5" r="6" fill="#fff" stroke="#e03131" stroke-width="2.5"/><text x="172" y="80" font-size="12" font-weight="700" fill="#e03131">hole at (2, 4)</text>',
          'Graph of (x² − 4)/(x − 2) with a hole at x = 2', 'f(x) = (x² − 4)/(x − 2) is not defined at x = 2, yet as x gets close to 2 the values get close to 4: lim f(x) = 4.')
STAT = fig(320, 180, f'''<path d="M20 150H300" stroke="currentColor"/>{''.join(f'<rect x="{30 + i * 40}" y="{150 - h}" width="34" height="{h}" fill="{BL}" fill-opacity=".5"/>' for i, h in enumerate((20, 50, 100, 120, 100, 50, 20)))}
<path d="M30 150C120 150 120 20 160 20S200 150 290 150" stroke="{OR}" stroke-width="2.5" fill="none"/><path d="M164 20V150" stroke="{PK}" stroke-dasharray="4 3"/><path d="M110 70H218" stroke="{GR}" stroke-width="2"/>
<g font-size="12" font-weight="700"><text x="168" y="16" fill="{PK}">mean</text><text x="220" y="66" fill="{GR}">± σ</text></g>''', 'Frequency distribution with mean and standard deviation', 'The mean is the centre of the data; the standard deviation σ measures how widely values spread around it.')

L11M = {}
L11M['sets'] = ('A set is a well-defined collection; sets combine by union, intersection and complement, shown neatly in Venn diagrams.', lesson(
    'Sets are well-defined collections; union, intersection, difference and complement combine them, and n(A ∪ B) = n(A) + n(B) − n(A ∩ B).',
    [p('<b>Writing sets.</b> Roster form {2, 4, 6} or set-builder form {x : x is an even natural number, x ≤ 6}. Empty set ∅, finite and infinite sets, equal sets (same elements). Standard sets: ℕ, ℤ, ℚ, ℝ.'),
     p('<b>Subsets.</b> A ⊆ B if every element of A is in B. A set with n elements has 2ⁿ subsets (including ∅ and itself) and 2ⁿ − 1 proper subsets. The power set P(A) is the set of all subsets. Intervals: (a, b) open, [a, b] closed.'),
     VENN,
     p('<b>Operations.</b> A ∪ B (in A or B or both); A ∩ B (in both); A − B (in A but not B); complement A′ = U − A. Disjoint sets have A ∩ B = ∅.'),
     p('<b>Laws.</b> Commutative, associative, distributive: A ∪ (B ∩ C) = (A ∪ B) ∩ (A ∪ C). De Morgan’s laws: (A ∪ B)′ = A′ ∩ B′ and (A ∩ B)′ = A′ ∪ B′.'),
     p('<b>Counting.</b> n(A ∪ B) = n(A) + n(B) − n(A ∩ B). For three sets add the single sets, subtract the pairs, add back the triple overlap.')],
    ['Roster and set-builder forms.', 'n elements → 2ⁿ subsets.', '∪, ∩, −, complement.', 'De Morgan: (A ∪ B)′ = A′ ∩ B′.', 'n(A ∪ B) = n(A) + n(B) − n(A ∩ B).'],
    box=['n(A ∪ B) = n(A) + n(B) − n(A ∩ B)', '(A ∪ B)′ = A′ ∩ B′', '(A ∩ B)′ = A′ ∪ B′'],
    example=('In a class of 50, 30 like cricket, 25 like football and 10 like both. How many like neither?', 'n(C ∪ F) = 30 + 25 − 10 = 45.', 'Neither = 50 − 45.', '= 5 students.'),
    mistakes=['{∅} is not empty: it has one element.', 'Every set is a subset of itself, but not a proper subset.', 'Forgetting to subtract the overlap when adding.']))

L11M['relations-and-functions'] = ('Cartesian products build ordered pairs; a relation is any set of pairs, and a function gives exactly one output for each input.', lesson(
    'A × B is the set of all ordered pairs (a, b); a relation is a subset of it, and a function is a relation where every input has exactly one output.',
    [p('<b>Cartesian product.</b> A × B = {(a, b) : a ∈ A, b ∈ B}; n(A × B) = n(A) × n(B). Order matters: (1, 2) ≠ (2, 1), and A × B ≠ B × A unless A = B.'),
     p('<b>Relations.</b> A relation from A to B is any subset of A × B. Domain = set of first elements, range = set of second elements, codomain = B. Number of relations from A to B = 2^(mn).'),
     p('<b>Functions.</b> A relation f from A to B is a function if every element of A has exactly one image. Real functions: identity f(x) = x, constant, polynomial, rational, modulus |x|, signum, greatest integer [x].'),
     FUNCS,
     p('<b>Domain and range.</b> Exclude values that make a denominator zero or put a negative number under an even root. f(x) = 1/(x − 2): domain ℝ − {2}. f(x) = √(x − 1): domain x ≥ 1, range [0, ∞).'),
     p('<b>Algebra of functions.</b> (f ± g)(x) = f(x) ± g(x), (fg)(x) = f(x)g(x), (f/g)(x) = f(x)/g(x) where g(x) ≠ 0.')],
    ['n(A × B) = n(A) n(B).', 'Relations: 2^(mn) from an m-set to an n-set.', 'Function: each input, exactly one output.', 'Domain excludes zero denominators and negative under even roots.', 'Vertical line test: a graph is a function if no vertical line cuts it twice.'],
    box=['A × B = {(a, b)}', 'Number of relations = 2^(mn)', '[x] = greatest integer ≤ x'],
    example=('Find the domain and range of f(x) = √(9 − x²).', 'Need 9 − x² ≥ 0, so −3 ≤ x ≤ 3.', 'Largest value at x = 0 is 3; smallest at x = ±3 is 0.', 'Domain [−3, 3], range [0, 3].'),
    mistakes=['(a, b) and (b, a) are different ordered pairs.', 'A relation where one input has two outputs is not a function.', '[−2.5] = −3, not −2.']))

L11M['trigonometric-functions'] = ('Angles can be measured in radians, trig ratios extend to all angles through the unit circle, and many identities connect them.', lesson(
    'Using a unit circle, sin θ and cos θ are defined for every angle; their signs, periods and sum formulas let you find and simplify any trigonometric value.',
    [p('<b>Radians.</b> π radians = 180°. 1 rad ≈ 57.3°. Arc length l = rθ (θ in radians).'),
     UNIT,
     p('<b>Signs and periods.</b> All positive in quadrant I, sin (and cosec) in II, tan (and cot) in III, cos (and sec) in IV. sin and cos have period 2π; tan has period π. sin(−x) = −sin x, cos(−x) = cos x.'),
     p('<b>Allied angles.</b> sin(π − x) = sin x, cos(π − x) = −cos x, sin(π/2 − x) = cos x, sin(π + x) = −sin x. Write any angle as nπ/2 ± x: for odd n, sin ↔ cos; then fix the sign by the quadrant.'),
     p('<b>Sum and difference.</b> sin(A ± B) = sin A cos B ± cos A sin B; cos(A ± B) = cos A cos B ∓ sin A sin B; tan(A ± B) = (tan A ± tan B)/(1 ∓ tan A tan B).'),
     p('<b>Double and triple angles.</b> sin 2x = 2 sin x cos x; cos 2x = cos²x − sin²x = 1 − 2 sin²x = 2cos²x − 1; tan 2x = 2 tan x/(1 − tan²x); sin 3x = 3 sin x − 4 sin³x; cos 3x = 4 cos³x − 3 cos x.'),
     p('<b>Sum to product.</b> sin C + sin D = 2 sin((C + D)/2) cos((C − D)/2); cos C + cos D = 2 cos((C + D)/2) cos((C − D)/2); cos C − cos D = −2 sin((C + D)/2) sin((C − D)/2).')],
    ['π rad = 180°; l = rθ.', 'ASTC: All, Sin, Tan, Cos are positive in quadrants I–IV.', 'sin, cos: period 2π; tan: period π.', 'Sum formulas give double and triple angle formulas.', 'Sum-to-product turns sums into products.'],
    box=['sin(A + B) = sin A cos B + cos A sin B', 'cos 2x = 1 − 2 sin²x', 'sin 3x = 3 sin x − 4 sin³x', 'l = rθ'],
    example=('Find sin 75°.', 'sin 75° = sin(45° + 30°).', '= sin 45° cos 30° + cos 45° sin 30° = (1/√2)(√3/2) + (1/√2)(1/2).', '= (√3 + 1)/(2√2).'),
    mistakes=['Using degrees in l = rθ.', 'cos(A + B) has a minus sign: cos A cos B − sin A sin B.', 'Getting the quadrant sign wrong for allied angles.']))

L11M['complex-numbers-and-quadratic-equations'] = ('Complex numbers a + ib let every quadratic have roots; they add, multiply and divide like algebra with i² = −1.', lesson(
    'With i = √(−1), every complex number is a + ib; it can be plotted as a point, has a modulus and a conjugate, and lets quadratics with negative discriminant be solved.',
    [p('<b>Powers of i.</b> i² = −1, i³ = −i, i⁴ = 1, and the pattern repeats every 4. So i^(4k + r) = iʳ.'),
     p('<b>Algebra.</b> (a + ib) ± (c + id) = (a ± c) + i(b ± d). (a + ib)(c + id) = (ac − bd) + i(ad + bc). Conjugate z̄ = a − ib; z z̄ = a² + b² = |z|². Divide by multiplying top and bottom by the conjugate of the denominator. Multiplicative inverse z⁻¹ = z̄/|z|².'),
     ARGAND,
     p('<b>Modulus and argument.</b> |z| = √(a² + b²). Properties: |z₁z₂| = |z₁||z₂|, |z₁/z₂| = |z₁|/|z₂|. Polar form z = r(cos θ + i sin θ) with r = |z| and θ the argument (principal value in (−π, π]).'),
     p('<b>Quadratic equations.</b> ax² + bx + c = 0 has roots x = (−b ± √D)/2a with D = b² − 4ac. If D < 0 the roots are complex conjugates: x = (−b ± i√(−D))/2a. Sum of roots −b/a, product c/a.')],
    ['i² = −1; powers of i repeat every 4.', 'z z̄ = |z|².', 'Divide using the conjugate.', 'Polar form r(cos θ + i sin θ).', 'D < 0 gives complex conjugate roots.'],
    box=['(a + ib)(c + id) = (ac − bd) + i(ad + bc)', '|z| = √(a² + b²)', 'x = (−b ± √(b² − 4ac)) / 2a'],
    example=('Solve x² + x + 1 = 0.', 'D = 1 − 4 = −3.', 'x = (−1 ± √(−3))/2.', 'x = (−1 ± i√3)/2.'),
    mistakes=['√(−4) × √(−9) is not √36 = 6; it is (2i)(3i) = −6.', 'The argument is measured from the positive real axis with the right quadrant.', 'Conjugate changes only the sign of the imaginary part.']))

L11M['linear-inequalities'] = ('Linear inequalities are solved like equations, except the sign flips when multiplying or dividing by a negative number; in two variables their solutions are half-planes.', lesson(
    'Solve linear inequalities like equations but reverse the inequality when you multiply or divide by a negative; graph two-variable inequalities as shaded half-planes.',
    [p('<b>Rules.</b> You may add or subtract the same number on both sides. You may multiply or divide by a positive number. Multiplying or dividing by a negative number reverses the sign: −2x > 6 ⇒ x < −3.'),
     p('<b>One variable.</b> Show the solution on a number line: open circle for < or >, filled circle for ≤ or ≥. Pay attention to the set allowed (natural numbers, integers or reals).'),
     INEQ,
     p('<b>Two variables.</b> Draw the line ax + by = c (solid for ≤ or ≥, dashed for < or >). Test a point not on the line, usually (0, 0): if it satisfies the inequality, shade that side. For a system, the solution is where all shadings overlap.'),
     p('<b>Word problems.</b> Turn conditions into inequalities: “at least” means ≥, “at most” means ≤. Example: marks of 70 and 75 in two tests; to average at least 60 over three tests, x ≥ 35.')],
    ['Flip the sign when multiplying or dividing by a negative.', 'Open circle for strict, filled for “or equal”.', 'Two variables: shade a half-plane; test (0, 0).', 'A system’s solution is the overlap.'],
    box=['−x < 3 ⇔ x > −3', '“at least” ≥ · “at most” ≤'],
    example=('Solve 3(x − 1) ≤ 2(x − 3) for real x.', '3x − 3 ≤ 2x − 6.', 'x ≤ −3.', 'Solution: (−∞, −3].'),
    mistakes=['Forgetting to flip the sign after dividing by a negative.', 'Using a solid line for a strict inequality.', 'Giving real solutions when the question asks for natural numbers.']))

L11M['permutations-and-combinations'] = ('Counting with the fundamental principle: permutations count arrangements (order matters) and combinations count selections (order does not).', lesson(
    'If one job can be done in m ways and another in n ways, both can be done in mn ways; ⁿPᵣ counts ordered arrangements and ⁿCᵣ counts unordered selections.',
    [p('<b>Fundamental principle of counting.</b> If event 1 can happen in m ways and then event 2 in n ways, together they happen in m × n ways. (Use addition when the events are alternatives.)'),
     p('<b>Factorial.</b> n! = n(n − 1)…1, with 0! = 1.'),
     p('<b>Permutations.</b> Arrangements of r objects from n different objects: ⁿPᵣ = n!/(n − r)!. With repetition allowed: nʳ. If some objects are alike: n!/(p! q! …). Example: arrangements of the letters of ALLAHABAD = 9!/(4! 2!).'),
     p('<b>Combinations.</b> Selections of r from n: ⁿCᵣ = n!/(r!(n − r)!). ⁿCᵣ = ⁿCₙ₋ᵣ; ⁿCᵣ + ⁿCᵣ₋₁ = ⁿ⁺¹Cᵣ; ⁿPᵣ = r! ⁿCᵣ.'),
     p('<b>Choosing which.</b> Ask: does the order matter? Forming numbers, words and seating = permutations. Choosing teams, committees and handshakes = combinations. Often select first (combinations), then arrange (permutations).')],
    ['Multiply for “and”, add for “or”.', 'ⁿPᵣ = n!/(n − r)!.', 'ⁿCᵣ = n!/(r!(n − r)!).', 'Alike objects: divide by p! q!….', 'ⁿCᵣ = ⁿCₙ₋ᵣ.'],
    box=['ⁿPᵣ = n! / (n − r)!', 'ⁿCᵣ = n! / (r!(n − r)!)', 'ⁿPᵣ = r! · ⁿCᵣ', 'ⁿCᵣ + ⁿCᵣ₋₁ = ⁿ⁺¹Cᵣ'],
    example=('In how many ways can a committee of 2 men and 3 women be chosen from 5 men and 6 women?', 'Men: ⁵C₂ = 10.', 'Women: ⁶C₃ = 20.', 'Total = 10 × 20 = 200.'),
    mistakes=['Using permutations when order does not matter.', '0! = 1, not 0.', 'Forgetting to divide by repeats for alike objects.']))

L11M['binomial-theorem'] = ('The binomial theorem expands (a + b)ⁿ quickly using the coefficients ⁿCᵣ from Pascal’s triangle.', lesson(
    '(a + b)ⁿ = Σ ⁿCᵣ aⁿ⁻ʳ bʳ: there are n + 1 terms, the powers of a fall as the powers of b rise, and the coefficients come from Pascal’s triangle.',
    [PASCAL,
     p('<b>The theorem.</b> (a + b)ⁿ = ⁿC₀aⁿ + ⁿC₁aⁿ⁻¹b + ⁿC₂aⁿ⁻²b² + … + ⁿCₙbⁿ. The sum of powers in each term is n. There are n + 1 terms.'),
     p('<b>Special cases.</b> (1 + x)ⁿ = 1 + ⁿC₁x + ⁿC₂x² + … + xⁿ. Putting x = 1: sum of coefficients = 2ⁿ. (a − b)ⁿ: signs alternate.'),
     p('<b>General term.</b> Tᵣ₊₁ = ⁿCᵣ aⁿ⁻ʳ bʳ. Use it to find a particular term or the term independent of x (set the power of x to 0).'),
     p('<b>Middle term.</b> If n is even, one middle term: T_(n/2 + 1). If n is odd, two middle terms: T_((n + 1)/2) and T_((n + 3)/2).'),
     p('<b>Uses.</b> Quick numerical powers: (99)⁵ = (100 − 1)⁵; divisibility proofs such as 6ⁿ − 5n leaves remainder 1 when divided by 25.')],
    ['n + 1 terms; powers add to n.', 'Coefficients ⁿCᵣ; sum of coefficients 2ⁿ.', 'General term Tᵣ₊₁ = ⁿCᵣ aⁿ⁻ʳ bʳ.', 'Middle term(s) depend on whether n is even or odd.'],
    box=['(a + b)ⁿ = Σ ⁿCᵣ aⁿ⁻ʳ bʳ', 'Tᵣ₊₁ = ⁿCᵣ aⁿ⁻ʳ bʳ', 'Σ ⁿCᵣ = 2ⁿ'],
    example=('Find the term independent of x in (x + 1/x)⁶.', 'Tᵣ₊₁ = ⁶Cᵣ x⁶⁻ʳ (1/x)ʳ = ⁶Cᵣ x⁶⁻²ʳ.', 'Set 6 − 2r = 0 ⇒ r = 3.', 'Term = ⁶C₃ = 20.'),
    mistakes=['The general term is Tᵣ₊₁, not Tᵣ.', 'Forgetting the alternating signs in (a − b)ⁿ.', 'Counting n terms instead of n + 1.']))

L11M['sequences-and-series'] = ('Sequences follow a rule; arithmetic progressions add a fixed difference and geometric progressions multiply by a fixed ratio.', lesson(
    'An AP has aₙ = a + (n − 1)d and Sₙ = n/2[2a + (n − 1)d]; a GP has aₙ = arⁿ⁻¹ and Sₙ = a(rⁿ − 1)/(r − 1); for |r| < 1 a GP sums to a/(1 − r).',
    [p('<b>Arithmetic progression (AP)</b> (from Class 10, used here). aₙ = a + (n − 1)d; Sₙ = n/2[2a + (n − 1)d] = n/2(a + l). The arithmetic mean of a and b is (a + b)/2.'),
     p('<b>Geometric progression (GP).</b> Each term is r times the one before: a, ar, ar², … . nth term aₙ = arⁿ⁻¹. Sum Sₙ = a(rⁿ − 1)/(r − 1) for r ≠ 1. Infinite sum (|r| < 1): S∞ = a/(1 − r).'),
     p('<b>Geometric mean.</b> GM of a and b is √(ab). To insert n GMs between a and b, r = (b/a)^(1/(n + 1)).'),
     p('<b>AM–GM inequality.</b> For positive a and b, AM ≥ GM, with equality only when a = b. If A and G are the AM and GM, the numbers are A ± √(A² − G²).'),
     p('<b>Special sums.</b> 1 + 2 + … + n = n(n + 1)/2; 1² + 2² + … + n² = n(n + 1)(2n + 1)/6; 1³ + … + n³ = [n(n + 1)/2]².')],
    ['AP: constant difference; GP: constant ratio.', 'GP: aₙ = arⁿ⁻¹, Sₙ = a(rⁿ − 1)/(r − 1).', 'S∞ = a/(1 − r) when |r| < 1.', 'AM ≥ GM.', 'Σn, Σn², Σn³ formulas.'],
    box=['aₙ = arⁿ⁻¹', 'Sₙ = a(rⁿ − 1)/(r − 1)', 'S∞ = a/(1 − r)', 'Σn² = n(n + 1)(2n + 1)/6'],
    example=('Find the sum of 3 + 6 + 12 + … to 8 terms.', 'a = 3, r = 2, n = 8.', 'S₈ = 3(2⁸ − 1)/(2 − 1) = 3 × 255.', '= 765.'),
    mistakes=['S∞ exists only if |r| < 1.', 'Using n instead of n − 1 in the power for the nth term.', 'GM uses the product, not the sum.']))

L11M['straight-lines'] = ('A straight line has a slope and can be written in several forms; slopes tell when lines are parallel or perpendicular, and a formula gives a point’s distance from a line.', lesson(
    'Slope m = (y₂ − y₁)/(x₂ − x₁) = tan θ; lines are parallel if slopes are equal and perpendicular if their product is −1; y = mx + c is the most used form.',
    [p('<b>Slope.</b> m = tan θ = (y₂ − y₁)/(x₂ − x₁). Horizontal lines have m = 0; vertical lines have undefined slope. Parallel: m₁ = m₂. Perpendicular: m₁m₂ = −1. Angle between lines: tan θ = |(m₂ − m₁)/(1 + m₁m₂)|. Three points are collinear if slopes AB and BC are equal.'),
     LINE,
     p('<b>Forms of the equation.</b> Point–slope: y − y₁ = m(x − x₁). Two-point: y − y₁ = [(y₂ − y₁)/(x₂ − x₁)](x − x₁). Slope–intercept: y = mx + c. Intercept form: x/a + y/b = 1. Normal form: x cos ω + y sin ω = p. General: Ax + By + C = 0 with slope −A/B.'),
     p('<b>Distance.</b> From a point (x₁, y₁) to Ax + By + C = 0: d = |Ax₁ + By₁ + C|/√(A² + B²). Between parallel lines Ax + By + C₁ = 0 and Ax + By + C₂ = 0: d = |C₁ − C₂|/√(A² + B²).')],
    ['m = tan θ = Δy/Δx.', 'Parallel: equal slopes; perpendicular: product −1.', 'y = mx + c; x/a + y/b = 1.', 'd = |Ax₁ + By₁ + C|/√(A² + B²).'],
    box=['y − y₁ = m(x − x₁)', 'tan θ = |(m₂ − m₁)/(1 + m₁m₂)|', 'd = |Ax₁ + By₁ + C| / √(A² + B²)'],
    example=('Find the distance of (3, −5) from 3x − 4y − 26 = 0.', 'd = |3 × 3 − 4 × (−5) − 26|/√(9 + 16).', '= |9 + 20 − 26|/5 = 3/5.', 'd = 0.6 units.'),
    mistakes=['Slope of Ax + By + C = 0 is −A/B, not A/B.', 'Perpendicular slopes multiply to −1, they are not just negatives.', 'Forgetting the absolute value in the distance formula.']))

L11M['conic-sections'] = ('Circles, parabolas, ellipses and hyperbolas come from slicing a cone; each has a standard equation with a focus and other key features.', lesson(
    'Each conic has a standard equation: circle (x − h)² + (y − k)² = r², parabola y² = 4ax, ellipse x²/a² + y²/b² = 1, hyperbola x²/a² − y²/b² = 1.',
    [CONIC,
     p('<b>Circle.</b> Centre (h, k), radius r: (x − h)² + (y − k)² = r². General form x² + y² + 2gx + 2fy + c = 0 has centre (−g, −f) and radius √(g² + f² − c).'),
     p('<b>Parabola.</b> Set of points equidistant from a focus and a line (directrix). y² = 4ax: focus (a, 0), directrix x = −a, axis the x-axis, latus rectum 4a. Also y² = −4ax, x² = 4ay, x² = −4ay.'),
     p('<b>Ellipse.</b> Sum of distances from two foci is constant (2a). x²/a² + y²/b² = 1 (a > b): c² = a² − b², foci (±c, 0), eccentricity e = c/a < 1, latus rectum 2b²/a.'),
     p('<b>Hyperbola.</b> Difference of distances from two foci is constant (2a). x²/a² − y²/b² = 1: c² = a² + b², foci (±c, 0), e = c/a > 1, latus rectum 2b²/a.'),
     p('<b>Eccentricity summary.</b> Circle e = 0; ellipse 0 < e < 1; parabola e = 1; hyperbola e > 1.')],
    ['Circle: centre and radius.', 'Parabola y² = 4ax: focus (a, 0), directrix x = −a.', 'Ellipse: c² = a² − b²; e < 1.', 'Hyperbola: c² = a² + b²; e > 1.', 'Latus rectum: parabola 4a; ellipse and hyperbola 2b²/a.'],
    box=['(x − h)² + (y − k)² = r²', 'y² = 4ax', 'x²/a² + y²/b² = 1, c² = a² − b²', 'x²/a² − y²/b² = 1, c² = a² + b²'],
    example=('Find the foci and eccentricity of x²/25 + y²/9 = 1.', 'a² = 25, b² = 9, so c² = 16 and c = 4.', 'Foci (±4, 0).', 'e = c/a = 4/5.'),
    mistakes=['For an ellipse c² = a² − b², for a hyperbola c² = a² + b².', 'In y² = 4ax the focus is at (a, 0), not (4a, 0).', 'A circle is an ellipse with e = 0.']))

L11M['introduction-to-three-dimensional-geometry'] = ('Points in space have three coordinates; the distance formula extends naturally from two dimensions.', lesson(
    'Three mutually perpendicular axes divide space into eight octants; a point is (x, y, z), and the distance between two points is √(Δx² + Δy² + Δz²).',
    [D3,
     p('<b>Coordinate axes and planes.</b> The x-, y- and z-axes meet at the origin O. The xy-, yz- and zx-planes divide space into 8 octants. A point on the x-axis is (x, 0, 0); a point in the xy-plane is (x, y, 0).'),
     p('<b>Signs in octants.</b> Octant I: (+, +, +); the signs of x, y and z tell you which of the eight octants a point is in.'),
     p('<b>Distance formula.</b> PQ = √((x₂ − x₁)² + (y₂ − y₁)² + (z₂ − z₁)²). Distance from the origin: √(x² + y² + z²). Use it to show points are collinear (PQ + QR = PR) or that a triangle is right-angled or isosceles.')],
    ['Three axes, three planes, eight octants.', 'Point on an axis: two coordinates are 0.', 'PQ = √(Δx² + Δy² + Δz²).', 'Collinear if the distances add up.'],
    box=['PQ = √((x₂ − x₁)² + (y₂ − y₁)² + (z₂ − z₁)²)', 'Point in yz-plane: (0, y, z)'],
    example=('Find the distance between P(1, −3, 4) and Q(−4, 1, 2).', 'Δx = −5, Δy = 4, Δz = −2.', 'PQ² = 25 + 16 + 4 = 45.', 'PQ = √45 = 3√5.'),
    mistakes=['A point in the xy-plane has z = 0, not x = 0.', 'Squaring negative differences: (−5)² = 25.', 'There are 8 octants, not 4.']))

L11M['limits-and-derivatives'] = ('A limit is the value a function approaches; the derivative is the limit of the average rate of change, giving the slope of a curve.', lesson(
    'lim_(x→a) f(x) is the value f(x) approaches as x gets close to a; the derivative f′(x) = lim_(h→0) [f(x + h) − f(x)]/h is the instantaneous rate of change.',
    [LIM,
     p('<b>Limits.</b> The limit exists if the left-hand and right-hand limits agree. It need not equal f(a), which may not even exist. Rules: limits of sums, products and quotients are the sums, products and quotients of limits (if they exist).'),
     p('<b>Standard limits.</b> lim_(x→a) (xⁿ − aⁿ)/(x − a) = naⁿ⁻¹; lim_(x→0) sin x/x = 1; lim_(x→0) (1 − cos x)/x = 0. For 0/0 forms, factorise and cancel, or rationalise.'),
     p('<b>Derivative from first principles.</b> f′(x) = lim_(h→0) [f(x + h) − f(x)]/h. Geometrically, the slope of the tangent at x.'),
     p('<b>Rules.</b> d/dx (xⁿ) = nxⁿ⁻¹; d/dx (sin x) = cos x; d/dx (cos x) = −sin x; d/dx(c) = 0. Sum rule; product rule (uv)′ = u′v + uv′; quotient rule (u/v)′ = (u′v − uv′)/v².')],
    ['Limit exists when left and right limits agree.', 'lim (xⁿ − aⁿ)/(x − a) = naⁿ⁻¹.', 'lim sin x/x = 1 (x in radians).', 'f′(x) = lim [f(x + h) − f(x)]/h.', 'Product and quotient rules.'],
    box=['lim_(x→0) sin x / x = 1', 'lim (xⁿ − aⁿ)/(x − a) = naⁿ⁻¹', '(uv)′ = u′v + uv′', '(u/v)′ = (u′v − uv′)/v²'],
    example=('Find lim_(x→2) (x² − 4)/(x − 2).', 'Direct substitution gives 0/0.', 'Factorise: (x − 2)(x + 2)/(x − 2) = x + 2 for x ≠ 2.', 'Limit = 2 + 2 = 4.'),
    mistakes=['A limit is not always f(a).', 'sin x/x → 1 only when x is in radians.', 'Quotient rule has u′v − uv′ in that order.']))

L11M['statistics'] = ('Measures of dispersion show how spread out data are: mean deviation, variance and standard deviation.', lesson(
    'Two data sets can share a mean but differ in spread; variance σ² = Σ(x − x̄)²/n and its square root, the standard deviation, measure that spread.',
    [STAT,
     p('<b>Range.</b> Largest minus smallest value: quick but uses only two values.'),
     p('<b>Mean deviation.</b> Average distance from the mean (or median): MD = Σ|xᵢ − x̄|/n, or Σfᵢ|xᵢ − x̄|/N for frequency data.'),
     p('<b>Variance and standard deviation.</b> σ² = Σ(xᵢ − x̄)²/n = Σxᵢ²/n − x̄². For frequency data σ² = Σfᵢ(xᵢ − x̄)²/N. σ = √σ². Step-deviation method: with yᵢ = (xᵢ − A)/h, σₓ = h σ_y.'),
     p('<b>Comparing spread.</b> Coefficient of variation CV = (σ/x̄) × 100. The series with the larger CV is more variable (less consistent).'),
     p('<b>Effect of changes.</b> Adding a constant to every value changes the mean but not the standard deviation; multiplying every value by k multiplies σ by |k|.')],
    ['Range uses only extremes.', 'MD = Σ|x − x̄|/n.', 'σ² = Σx²/n − x̄².', 'CV = σ/x̄ × 100 compares consistency.', 'Adding a constant does not change σ.'],
    box=['σ² = Σ(x − x̄)²/n', 'σ² = Σx²/n − x̄²', 'CV = (σ / x̄) × 100'],
    example=('Find the variance of 2, 4, 6, 8, 10.', 'Mean = 30/5 = 6.', 'Squared deviations: 16, 4, 0, 4, 16; sum = 40.', 'σ² = 40/5 = 8, σ = 2√2 ≈ 2.83.'),
    mistakes=['Variance uses squares; mean deviation uses absolute values.', 'Lower CV means more consistent.', 'Multiplying data by k multiplies variance by k².']))

L11M['probability'] = ('Probability uses sample spaces and events; the axioms and addition rule give the chance of combined events.', lesson(
    'List all equally likely outcomes (the sample space); the probability of an event is favourable outcomes divided by total outcomes, and P(A ∪ B) = P(A) + P(B) − P(A ∩ B).',
    [p('<b>Random experiments.</b> The sample space S lists all possible outcomes. Tossing two coins: S = {HH, HT, TH, TT}. Throwing two dice: 36 outcomes.'),
     p('<b>Events.</b> Any subset of S. Simple event (one outcome), sure event (S), impossible event (∅). Complement A′ (“not A”). Mutually exclusive events cannot happen together (A ∩ B = ∅). Exhaustive events together cover S.'),
     p('<b>Axioms.</b> 0 ≤ P(A) ≤ 1; P(S) = 1; for mutually exclusive A and B, P(A ∪ B) = P(A) + P(B). For equally likely outcomes P(A) = n(A)/n(S).'),
     VENN,
     p('<b>Rules.</b> P(A′) = 1 − P(A). Addition rule: P(A ∪ B) = P(A) + P(B) − P(A ∩ B). P(A and not B) = P(A) − P(A ∩ B).'),
     p('<b>Counting helps.</b> Use combinations for card or committee problems: P(two aces from a pack) = ⁴C₂/⁵²C₂ = 1/221.')],
    ['Sample space lists all outcomes.', 'P(A) = n(A)/n(S) for equally likely outcomes.', 'P(A′) = 1 − P(A).', 'P(A ∪ B) = P(A) + P(B) − P(A ∩ B).', 'Mutually exclusive: P(A ∩ B) = 0.'],
    box=['0 ≤ P(A) ≤ 1', 'P(A ∪ B) = P(A) + P(B) − P(A ∩ B)', 'P(A′) = 1 − P(A)'],
    example=('A card is drawn from a pack of 52. Find P(king or heart).', 'P(king) = 4/52, P(heart) = 13/52, P(king of hearts) = 1/52.', 'P = 4/52 + 13/52 − 1/52.', '= 16/52 = 4/13.'),
    mistakes=['Adding probabilities of overlapping events without subtracting the overlap.', 'Probability can never be negative or above 1.', 'Mutually exclusive is not the same as complementary.']))
