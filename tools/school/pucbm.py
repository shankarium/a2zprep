"""Karnataka II PUC Basic Mathematics (75): theory lessons. Original explanations by A2Z Prep."""
from schoollib import *
import math

L = {}

def L_(key, one, steps, ideas, box, example, mistakes):
    L[key] = (one, lesson(one, steps, ideas, box, example, mistakes))

L_('matrices-and-determinants', 'A matrix is a rectangular array; a square matrix has a determinant, and a non-singular matrix has an inverse.',
   [p('<b>Matrices.</b> An m × n matrix has m rows and n columns. Types: row, column, square, diagonal, scalar, identity (I), zero, upper/lower triangular, symmetric (A′ = A), skew-symmetric (A′ = −A).'),
    p('<b>Operations.</b> Add or subtract matrices of the same order element by element. Scalar multiple kA multiplies every element. Product AB exists when the number of columns of A equals the number of rows of B; entry (i, j) = row i of A · column j of B. In general AB ≠ BA. Transpose A′ swaps rows and columns; (AB)′ = B′A′.'),
    p('<b>Determinants.</b> |a b; c d| = ad − bc. For a 3 × 3 determinant, expand along a row: a₁(b₂c₃ − b₃c₂) − b₁(a₂c₃ − a₃c₂) + c₁(a₂b₃ − a₃b₂). Properties: interchanging two rows changes the sign; two identical rows give 0; a common factor of a row can be taken out; adding a multiple of one row to another leaves the value unchanged.'),
    p('<b>Minor, cofactor, adjoint, inverse.</b> Minor M<sub>ij</sub>: determinant left after deleting row i and column j. Cofactor A<sub>ij</sub> = (−1)<sup>i+j</sup>M<sub>ij</sub>. adj A = transpose of the cofactor matrix. If |A| ≠ 0 (non-singular), A⁻¹ = adj A ÷ |A|. For a 2 × 2 matrix [a b; c d]: A⁻¹ = (1/(ad − bc))[d −b; −c a].'),
    p('<b>Solving equations.</b> Matrix method: AX = B gives X = A⁻¹B. <b>Cramer\'s rule</b>: x = Δ<sub>x</sub>/Δ, y = Δ<sub>y</sub>/Δ (Δ ≠ 0), where Δ<sub>x</sub> replaces the x-column by the constants.')],
   ['AB defined when columns of A = rows of B.', '|A| = 0 means singular: no inverse.', 'A⁻¹ = adj A ÷ |A|.', 'Cramer: x = Δx/Δ.'],
   ['|a b; c d| = ad − bc', '[a b; c d]⁻¹ = (1/(ad − bc)) [d −b; −c a]'],
   ('Solve 2x + 3y = 8, x − y = −1 by Cramer\'s rule.', 'Δ = |2 3; 1 −1| = −2 − 3 = −5.', 'Δx = |8 3; −1 −1| = −8 + 3 = −5; Δy = |2 8; 1 −1| = −2 − 8 = −10.', 'x = −5/−5 = <b>1</b>; y = −10/−5 = <b>2</b>.'),
   ['Writing |A| for a non-square matrix.', 'Forgetting the sign pattern (+ − +) for cofactors.'])

L_('permutations-and-combinations', 'Permutations count arrangements (order matters); combinations count selections (order does not).',
   [p('<b>Fundamental principle.</b> If one task can be done in m ways and another in n ways, both together can be done in m × n ways.'),
    p('<b>Factorial.</b> n! = 1 × 2 × … × n; 0! = 1.'),
    p('<b>Permutations.</b> ⁿP<sub>r</sub> = n!/(n − r)!: arrangements of r things from n distinct things. All n things: n!. With repetition of some things (p alike, q alike…): n!/(p! q! …). <b>Circular arrangements</b> of n things: (n − 1)!.'),
    p('<b>Combinations.</b> ⁿC<sub>r</sub> = n!/[r!(n − r)!]. Properties: ⁿC<sub>r</sub> = ⁿC<sub>n−r</sub>; ⁿC<sub>r</sub> + ⁿC<sub>r−1</sub> = ⁿ⁺¹C<sub>r</sub>; ⁿP<sub>r</sub> = r! × ⁿC<sub>r</sub>. If ⁿC<sub>x</sub> = ⁿC<sub>y</sub>, then x = y or x + y = n.'),
    p('<b>Choosing the formula.</b> Arranging, forming numbers or words, seating: permutation. Selecting a team, committee or group: combination.')],
   ['Order matters → permutation.', 'Order does not matter → combination.', 'Circular: (n − 1)!.', 'ⁿCᵣ = ⁿCₙ₋ᵣ.'],
   ['ⁿPᵣ = n!/(n − r)!', 'ⁿCᵣ = n!/[r!(n − r)!]'],
   ('A committee of 3 is chosen from 5 men and 4 women so that it has exactly 2 women. How many ways?', 'Choose 2 women: ⁴C₂ = 6.', 'Choose 1 man: ⁵C₁ = 5.', 'Total = 6 × 5 = <b>30</b>.'),
   ['Using permutation for a committee.', 'Forgetting to divide by repeated letters.'])

L_('probability', 'Probability measures how likely an event is, from 0 (impossible) to 1 (certain).',
   [p('<b>Terms.</b> Random experiment, sample space S, event, equally likely, mutually exclusive (cannot happen together), exhaustive (cover all outcomes), independent (one does not affect the other).'),
    p('<b>Classical definition.</b> P(A) = number of favourable outcomes ÷ total number of equally likely outcomes. 0 ≤ P(A) ≤ 1; P(A′) = 1 − P(A).'),
    p('<b>Addition theorem.</b> P(A ∪ B) = P(A) + P(B) − P(A ∩ B). For mutually exclusive events P(A ∪ B) = P(A) + P(B).'),
    p('<b>Conditional probability.</b> P(A | B) = P(A ∩ B)/P(B). <b>Multiplication theorem:</b> P(A ∩ B) = P(A) P(B | A); for independent events P(A ∩ B) = P(A) P(B).'),
    p('<b>Useful counts.</b> A coin: 2 outcomes; a die: 6; two dice: 36; a pack of cards: 52 (4 suits of 13; 12 face cards; 4 aces).')],
   ['P(A′) = 1 − P(A).', 'Add for "or", subtract the overlap.', 'Multiply for "and" when independent.'],
   ['P(A ∪ B) = P(A) + P(B) − P(A ∩ B)'],
   ('Two dice are thrown. Find the probability that the sum is 8.', 'Total outcomes = 36.', 'Favourable: (2,6), (3,5), (4,4), (5,3), (6,2) = 5.', 'P = <b>5/36</b>.'),
   ['Adding probabilities of events that overlap without subtracting P(A ∩ B).', 'Counting 21 outcomes for two dice instead of 36.'])

L_('binomial-theorem', 'The binomial theorem expands (x + a)ⁿ term by term using ⁿCᵣ.',
   [p('<b>Expansion.</b> (x + a)ⁿ = ⁿC₀xⁿ + ⁿC₁xⁿ⁻¹a + ⁿC₂xⁿ⁻²a² + … + ⁿCₙaⁿ. There are n + 1 terms; powers of x fall from n to 0 while powers of a rise from 0 to n.'),
    p('<b>General term.</b> T<sub>r+1</sub> = ⁿC<sub>r</sub> x<sup>n−r</sup> a<sup>r</sup>.'),
    p('<b>Middle term.</b> If n is even, one middle term: T<sub>n/2 + 1</sub>. If n is odd, two middle terms: T<sub>(n+1)/2</sub> and T<sub>(n+3)/2</sub>.'),
    p('<b>Term independent of x.</b> Write the general term, collect the power of x, set it to 0 and solve for r.'),
    p('<b>Pascal\'s triangle</b> gives the coefficients: 1; 1 1; 1 2 1; 1 3 3 1; 1 4 6 4 1 …')],
   ['n + 1 terms in (x + a)ⁿ.', 'Tᵣ₊₁ = ⁿCᵣ xⁿ⁻ʳ aʳ.', 'Even n: one middle term.'],
   ['Tᵣ₊₁ = ⁿCᵣ xⁿ⁻ʳ aʳ'],
   ('Find the term independent of x in (x + 1/x)⁶.', 'Tᵣ₊₁ = ⁶Cᵣ x⁶⁻ʳ (1/x)ʳ = ⁶Cᵣ x⁶⁻²ʳ.', 'Set 6 − 2r = 0 → r = 3.', 'T₄ = ⁶C₃ = <b>20</b>.'),
   ['Calling Tᵣ the term with ⁿCᵣ (it is Tᵣ₊₁).', 'Losing the sign when a is negative.'])

L_('partial-fractions', 'A proper rational fraction can be split into simpler fractions over its linear factors.',
   [p('<b>Proper and improper fractions.</b> P(x)/Q(x) is proper if the degree of P is less than the degree of Q. For an improper fraction, divide first.'),
    p('<b>Non-repeated linear factors.</b> (px + q)/[(x − a)(x − b)] = A/(x − a) + B/(x − b). Find A by putting x = a (cover-up), and B by x = b.'),
    p('<b>Repeated linear factors.</b> f(x)/[(x − a)²(x − b)] = A/(x − a) + B/(x − a)² + C/(x − b). Find B and C by substitution, then A by comparing coefficients.'),
    p('<b>Check.</b> Recombine the fractions; you should get the original.')],
   ['Make sure the fraction is proper first.', 'Use x = root to find each constant quickly.', 'Repeated factor (x − a)² needs two fractions.'],
   None,
   ('Resolve (5x + 1)/[(x + 1)(x + 3)] into partial fractions.', 'Write A/(x + 1) + B/(x + 3); 5x + 1 = A(x + 3) + B(x + 1).', 'x = −1: −4 = 2A → A = −2. x = −3: −14 = −2B → B = 7.', '<b>−2/(x + 1) + 7/(x + 3)</b>.'),
   ['Using only one term for a repeated factor.', 'Not dividing an improper fraction first.'])

L_('mathematical-logic', 'Logic builds compound statements with connectives and tests them with truth tables.',
   [p('<b>Proposition</b>: a statement that is either true (T) or false (F). "Open the door" is not a proposition.'),
    T([['Negation', '~p', 'not p'], ['Conjunction', 'p ∧ q', 'true only if both true'], ['Disjunction', 'p ∨ q', 'false only if both false'], ['Conditional', 'p → q', 'false only when p true and q false'], ['Biconditional', 'p ↔ q', 'true when both have the same truth value']], ['Connective', 'Symbol', 'Rule']),
    p('<b>Tautology</b>: always true (p ∨ ~p). <b>Contradiction</b>: always false (p ∧ ~p).'),
    p('<b>For p → q</b>: converse q → p; inverse ~p → ~q; contrapositive ~q → ~p. A conditional is equivalent to its contrapositive.'),
    p('<b>Negations.</b> ~(p ∧ q) ≡ ~p ∨ ~q and ~(p ∨ q) ≡ ~p ∧ ~q (De Morgan). ~(p → q) ≡ p ∧ ~q. "All students passed" negates to "at least one student did not pass".')],
   ['p → q is false only for T → F.', 'Contrapositive is equivalent to the original.', 'De Morgan swaps ∧ and ∨ when negating.'],
   None,
   ('If p is true and q is false, find the truth values of p ∧ q, p ∨ q, p → q and p ↔ q.', 'p ∧ q = F (both must be true).', 'p ∨ q = T.', 'p → q = <b>F</b> (true → false).', 'p ↔ q = F.'),
   ['Saying F → T is false (it is true).', 'Negating "all" as "none" instead of "at least one … not".'])

L_('ratios-and-proportions', 'A ratio compares two quantities; a proportion states that two ratios are equal.',
   [p('<b>Kinds of ratio.</b> Compound ratio of a:b and c:d is ac:bd. Duplicate a²:b², triplicate a³:b³, sub-duplicate √a:√b, inverse b:a.'),
    p('<b>Proportion</b> a:b :: c:d means a/b = c/d, so ad = bc (product of extremes = product of means). Fourth proportional to a, b, c is bc/a. Third proportional to a and b is b²/a. Mean proportional between a and b is √(ab).'),
    p('<b>Continued proportion</b>: a:b = b:c, so b² = ac.'),
    p('<b>Properties</b> (if a/b = c/d): invertendo b/a = d/c; alternendo a/c = b/d; componendo (a + b)/b = (c + d)/d; dividendo (a − b)/b = (c − d)/d; componendo–dividendo (a + b)/(a − b) = (c + d)/(c − d).'),
    p('<b>Combining ratios.</b> If x:y = 3:5 and y:z = 10:7, make y equal: 6:10 and 10:7, so x:y:z = 6:10:7.')],
   ['Extremes × extremes = means × means.', 'Mean proportional = √(ab).', 'Third proportional = b²/a.'],
   ['Fourth proportional of a, b, c = bc/a'],
   ('Two numbers have sum 40 and difference 8. Find their ratio.', 'Numbers: (40 + 8)/2 = 24 and (40 − 8)/2 = 16.', 'Ratio = 24:16 = <b>3:2</b>.'),
   ['Writing third proportional as a²/b.', 'Combining ratios without equalising the common term.'])

L_('bill-discounting', 'A bill can be cashed before it is due; the bank deducts banker\'s discount for the unexpired time.',
   [p('<b>Terms.</b> Face value (amount of the bill), date of drawing, period (tenure), <b>days of grace</b> (3 days added to the nominal due date), legal due date, unexpired period (from date of discounting to legal due date).'),
    p('<b>Legal due date</b> = date of drawing + period + 3 days of grace. Count the unexpired period in days, excluding the date of discounting and including the due date.'),
    p('<b>Banker\'s discount</b> (BD) = simple interest on the face value for the unexpired period: BD = F × r × t. Discounted value (proceeds) = F − BD.'),
    p('<b>True discount</b> TD = F·rt/(1 + rt): interest on the present value. <b>Banker\'s gain</b> BG = BD − TD = interest on TD for the unexpired period. Present value = F − TD.')],
   ['Add 3 days of grace to the nominal due date.', 'BD is interest on face value; TD on present value.', 'BD > TD; BG = BD − TD.'],
   ['BD = F·r·t;  TD = F·rt ÷ (1 + rt);  BG = BD − TD'],
   ('A bill of ₹24,000 is discounted 73 days before its legal due date at 10% p.a. Find BD, proceeds and TD.', 't = 73/365 = 0.2 year.', 'BD = 24,000 × 0.10 × 0.2 = <b>₹480</b>; proceeds = <b>₹23,520</b>.', 'TD = 24,000 × 0.02 ÷ 1.02 = <b>₹470.59</b>; BG = ₹9.41.'),
   ['Forgetting the 3 days of grace.', 'Computing BD on the proceeds instead of the face value.'])

L_('stocks-and-shares', 'Shares pay dividend on face value; your return depends on the market price you paid.',
   [p('<b>Terms.</b> Face (nominal) value: printed value. Market value: price at which it trades. At premium (MV &gt; FV), at par (MV = FV), at discount (MV &lt; FV).'),
    p('<b>Dividend</b> is declared as a percentage of the <b>face value</b>. Annual income = number of shares × FV × dividend rate.'),
    p('<b>Investment</b> = number of shares × market value (plus brokerage when buying, minus brokerage when selling).'),
    p('<b>Yield (rate of return)</b> = annual income ÷ investment × 100. Buying at a premium lowers the yield below the dividend rate.')],
   ['Dividend is on face value.', 'Investment is at market value.', 'Yield = income ÷ investment × 100.'],
   ['Yield % = (FV × dividend %) ÷ MV'],
   ('A ₹100 share paying 8% dividend is bought at ₹125. Find the yield. How much must be invested to earn ₹2,000 a year?', 'Dividend per share = ₹8.', 'Yield = 8/125 × 100 = <b>6.4%</b>.', 'Shares needed = 2,000/8 = 250; investment = 250 × 125 = <b>₹31,250</b>.'),
   ['Calculating dividend on the market price.', 'Ignoring brokerage when it is given.'])

L_('learning-curve', 'With practice, the average time per unit falls by a fixed percentage every time output doubles.',
   [p('<b>Learning effect.</b> Workers become faster with repetition. A learning rate of 80% means that each time cumulative output doubles, the cumulative average time per unit becomes 80% of the previous average.'),
    p('<b>Model.</b> y = a x<sup>b</sup>, where y is the cumulative average time per unit, a the time for the first unit, x the cumulative output and b = log(learning rate) ÷ log 2 (negative). For 80%: b = log 0.8 ÷ log 2 ≈ −0.322.'),
    p('<b>Doubling table.</b> 1 unit: a; 2 units: 0.8a; 4 units: 0.64a; 8 units: 0.512a. Total time = cumulative average × units.'),
    p('<b>Uses.</b> Pricing, labour budgeting, delivery scheduling and tendering for repeat orders.')],
   ['Learning rate applies to cumulative average time when output doubles.', 'b = log(rate) ÷ log 2.', 'Total time = average × units.'],
   ['y = a xᵇ,  b = log r ÷ log 2'],
   ('The first unit takes 100 hours; learning rate 80%. Find the cumulative average and total time for 4 units.', 'Average for 2 units = 80 h; for 4 units = 64 h.', 'Total for 4 units = 64 × 4 = <b>256 hours</b>.', 'Time for units 3 and 4 = 256 − 160 = 96 hours.'),
   ['Applying the rate to each extra unit instead of the cumulative average.', 'Taking b as positive.'])

LPPF = fig(320, 220, plot([(lambda x: 6 - x, BL), (lambda x: 5 if x <= 6 else -99, OR)], -0.5, 7, -0.5, 7, [(0, 5, '(0,5)', PK), (1, 5, '(1,5)', PK), (4, 2, '(4,2)', PK), (4, 0, '(4,0)', PK)]),
           'Feasible region of an LPP', 'Constraints x + y ≤ 6 (blue), y ≤ 5 (orange) and x ≤ 4 with x, y ≥ 0. Corners: (0,0), (4,0), (4,2), (1,5), (0,5).')

L_('linear-programming-problems', 'LPP finds the best value of a linear objective subject to linear constraints; the answer is at a corner.',
   [p('<b>Formulation.</b> Define decision variables (x, y); write the objective function (maximise profit Z = …, or minimise cost); write constraints from limited resources; add non-negativity x, y ≥ 0.'),
    LPPF,
    p('<b>Graphical method.</b> Draw each constraint as a line (find intercepts), shade the side that satisfies it, find the feasible region common to all, list the corner points and evaluate Z at each. The maximum (or minimum) value at a corner is the optimal solution.'),
    p('<b>Special cases.</b> Unbounded region (no maximum), no feasible region (infeasible), and multiple optimal solutions (Z equal at two adjacent corners).')],
   ['Optimum lies at a corner point.', 'Test every corner of the feasible region.', 'Always include x, y ≥ 0.'],
   None,
   ('Maximise Z = 5x + 4y subject to x + y ≤ 6, x ≤ 4, y ≤ 5, x, y ≥ 0.', 'Corners: (0,0), (4,0), (4,2), (1,5), (0,5).', 'Z = 0, 20, 28, 25, 20.', '<b>Maximum Z = 28 at x = 4, y = 2.</b>'),
   ['Missing a corner where two constraint lines meet.', 'Shading the wrong side of a ≤ constraint.'])

L_('sales-tax-and-value-added-tax', 'Sales tax is charged on the sale value; VAT taxes only the value added at each stage.',
   [p('<b>Sales tax</b> = rate × sale price. The buyer pays sale price + tax. If a price includes tax at r%, the price before tax = inclusive price × 100/(100 + r).'),
    p('<b>Value added tax (VAT).</b> At each stage the dealer collects output tax on sales and claims credit for input tax paid on purchases: VAT payable = output tax − input tax = rate × value added. This avoids "tax on tax".'),
    p('<b>Note.</b> In India, GST has replaced VAT on most goods since July 2017, but the Basic Mathematics syllabus uses VAT problems to teach the idea of input-tax credit. Use the rate given in the question.')],
   ['Tax = rate × taxable value.', 'VAT payable = output tax − input tax.', 'Tax-inclusive price ÷ (1 + r) gives the base price.'],
   ['VAT payable = output tax − input tax'],
   ('A dealer buys goods for ₹20,000 and sells them for ₹25,000; VAT 5%. Find VAT payable.', 'Input tax = 5% of 20,000 = ₹1,000.', 'Output tax = 5% of 25,000 = ₹1,250.', 'VAT payable = 1,250 − 1,000 = <b>₹250</b> (= 5% of the value added ₹5,000).'),
   ['Charging tax on the full sale value at every stage without credit.', 'Dividing by r instead of (1 + r) for inclusive prices.'])

HD = fig(320, 190, '<path d="M40 170H280M240 170V40M40 170L240 40" stroke="currentColor" stroke-width="2" fill="none"/><path d="M80 170A40 40 0 0 0 74 148" stroke="#f08c00" fill="none" stroke-width="2"/><g font-size="12" font-weight="700"><text x="86" y="160" fill="#f08c00">θ</text><text x="250" y="110">h</text><text x="140" y="186">d</text><text x="120" y="96">line of sight</text></g>',
         'Angle of elevation of the top of a tower', 'tan θ = height ÷ distance, so h = d tan θ.')

L_('heights-and-distances', 'Heights and distances use tan of the angle of elevation or depression.',
   [p('<b>Angle of elevation</b>: angle between the horizontal and the line of sight when looking up. <b>Angle of depression</b>: when looking down; it equals the angle of elevation from the other point (alternate angles).'),
    HD,
    p('<b>Key values.</b> tan 30° = 1/√3, tan 45° = 1, tan 60° = √3; sin 30° = 1/2, cos 60° = 1/2, sin 60° = cos 30° = √3/2.'),
    p('<b>Method.</b> Draw a right-angled triangle, mark the known side and angle, and use tan θ = opposite ÷ adjacent. For two observations, write two equations and solve.')],
   ['Elevation = looking up; depression = looking down.', 'tan θ = height ÷ distance.', 'Angle of depression = angle of elevation from the other end.'],
   ['h = d tan θ'],
   ('From a point 30 m from a tower\'s foot, the angle of elevation of the top is 60°. Find the height.', 'tan 60° = h/30.', 'h = 30√3 ≈ <b>51.96 m</b>.'),
   ['Using sin when the horizontal distance is known.', 'Measuring the depression angle from the vertical.'])

L_('compound-multiple-submultiple-angles-and-transformation-formulae', 'Compound-angle formulas expand sin, cos and tan of A ± B; multiple and transformation formulas follow from them.',
   [T([['sin(A ± B)', 'sin A cos B ± cos A sin B'], ['cos(A ± B)', 'cos A cos B ∓ sin A sin B'], ['tan(A ± B)', '(tan A ± tan B) ÷ (1 ∓ tan A tan B)']], ['Compound angle', 'Formula']),
    T([['sin 2A', '2 sin A cos A = 2 tan A ÷ (1 + tan²A)'], ['cos 2A', 'cos²A − sin²A = 2cos²A − 1 = 1 − 2sin²A'], ['tan 2A', '2 tan A ÷ (1 − tan²A)'], ['sin 3A', '3 sin A − 4 sin³A'], ['cos 3A', '4 cos³A − 3 cos A']], ['Multiple angle', 'Formula']),
    p('<b>Sub-multiple angles</b>: replace A by A/2, e.g. sin A = 2 sin(A/2) cos(A/2), cos A = 1 − 2 sin²(A/2).'),
    T([['sin C + sin D', '2 sin((C + D)/2) cos((C − D)/2)'], ['sin C − sin D', '2 cos((C + D)/2) sin((C − D)/2)'], ['cos C + cos D', '2 cos((C + D)/2) cos((C − D)/2)'], ['cos C − cos D', '−2 sin((C + D)/2) sin((C − D)/2)'], ['2 sin A cos B', 'sin(A + B) + sin(A − B)'], ['2 cos A cos B', 'cos(A + B) + cos(A − B)']], ['Transformation', 'Formula'])],
   ['cos(A + B) has a minus sign.', 'cos 2A has three forms.', 'Sum-to-product uses half-sum and half-difference.'],
   None,
   ('Find sin 75°.', 'sin 75° = sin(45° + 30°) = sin45 cos30 + cos45 sin30.', '= (1/√2)(√3/2) + (1/√2)(1/2) = (√3 + 1)/(2√2).', '≈ <b>0.9659</b>.'),
   ['Writing cos(A + B) = cos A cos B + sin A sin B.', 'Mixing up the forms of cos 2A.'])

CIRC = fig(300, 220, plot([(lambda x: 2 + math.sqrt(max(0, 9 - (x - 1) ** 2)) if -2 <= x <= 4 else -99, BL), (lambda x: 2 - math.sqrt(max(0, 9 - (x - 1) ** 2)) if -2 <= x <= 4 else -99, BL)], -3, 5, -2, 6, [(1, 2, 'C(1,2)', PK)], W=300),
           'Circle with centre (1, 2) and radius 3', '(x − 1)² + (y − 2)² = 9: centre (1, 2), radius 3. Expanded: x² + y² − 2x − 4y − 4 = 0.')

L_('circles', 'A circle is the set of points at a fixed distance (radius) from a fixed point (centre).',
   [p('<b>Standard form.</b> Centre (h, k), radius r: (x − h)² + (y − k)² = r². Centre at origin: x² + y² = r².'),
    CIRC,
    p('<b>General form.</b> x² + y² + 2gx + 2fy + c = 0 has centre (−g, −f) and radius √(g² + f² − c). (Coefficients of x² and y² must be equal and there is no xy term.)'),
    p('<b>Diameter form.</b> If (x₁, y₁) and (x₂, y₂) are ends of a diameter: (x − x₁)(x − x₂) + (y − y₁)(y − y₂) = 0.'),
    p('<b>Tangent</b> at (x₁, y₁) to x² + y² + 2gx + 2fy + c = 0: xx₁ + yy₁ + g(x + x₁) + f(y + y₁) + c = 0.')],
   ['General form: centre (−g, −f).', 'r = √(g² + f² − c).', 'Halve the coefficients of x and y to get g and f.'],
   ['x² + y² + 2gx + 2fy + c = 0 → C(−g, −f), r = √(g² + f² − c)'],
   ('Find the centre and radius of x² + y² + 8x − 2y − 8 = 0.', '2g = 8 → g = 4; 2f = −2 → f = −1; c = −8.', 'Centre = (−4, 1).', 'r = √(16 + 1 + 8) = <b>5</b>.'),
   ['Taking the centre as (g, f) instead of (−g, −f).', 'Forgetting to halve the x and y coefficients.'])

PARA = fig(300, 220, plot([(lambda x: x * x / 4, BL), (lambda x: -1, GR)], -5, 5, -2, 7, [(0, 1, 'S(0,1)', PK), (0, 0, 'O', OR)], W=300),
           'Parabola x² = 4y with focus and directrix', 'x² = 4ay with a = 1: vertex (0, 0), focus (0, 1), directrix y = −1 (green), latus rectum 4.')

L_('parabola', 'A parabola is the set of points equidistant from a fixed point (focus) and a fixed line (directrix).',
   [PARA,
    T([['y² = 4ax', '(0, 0)', '(a, 0)', 'x = −a', 'x-axis', '4a'], ['y² = −4ax', '(0, 0)', '(−a, 0)', 'x = a', 'x-axis', '4a'], ['x² = 4ay', '(0, 0)', '(0, a)', 'y = −a', 'y-axis', '4a'], ['x² = −4ay', '(0, 0)', '(0, −a)', 'y = a', 'y-axis', '4a']], ['Equation', 'Vertex', 'Focus', 'Directrix', 'Axis', 'Latus rectum']),
    p('<b>Method.</b> Compare with the standard form to find 4a, then a; read off focus, directrix and length of the latus rectum. The focal distance of a point (x₁, y₁) on y² = 4ax is x₁ + a.')],
   ['Distance to focus = distance to directrix.', 'Latus rectum = 4a.', 'Opening direction depends on the sign and the squared variable.'],
   None,
   ('For y² = 12x, find the focus, directrix and latus rectum.', '4a = 12 → a = 3.', 'Focus (3, 0); directrix x = −3.', 'Latus rectum = <b>12</b>.'),
   ['Taking a = 12 instead of 3.', 'Placing the focus on the wrong axis for x² = 4ay.'])

L_('limits-and-continuity-of-a-function', 'A limit is the value a function approaches; a function is continuous when the limit equals the function value.',
   [p('<b>Limit.</b> lim<sub>x→a</sub> f(x) = l if f(x) gets as close to l as we like when x is close to a. Left-hand and right-hand limits must be equal.'),
    p('<b>Methods.</b> Direct substitution; factorisation (cancel the factor that gives 0/0); rationalisation; standard limits.'),
    T([['lim (xⁿ − aⁿ)/(x − a) as x→a', 'n aⁿ⁻¹'], ['lim sin x / x as x→0', '1 (x in radians)'], ['lim (1 + 1/n)ⁿ as n→∞', 'e'], ['lim (eˣ − 1)/x as x→0', '1'], ['lim (aˣ − 1)/x as x→0', 'logₑ a']], ['Standard limit', 'Value']),
    p('<b>Continuity at x = a.</b> f(a) is defined, lim<sub>x→a</sub> f(x) exists, and lim f(x) = f(a). Polynomials are continuous everywhere.')],
   ['0/0: factorise or rationalise.', 'LHL = RHL for the limit to exist.', 'Continuous: limit = value.'],
   ['lim (xⁿ − aⁿ)/(x − a) = n aⁿ⁻¹'],
   ('Evaluate lim (x→2) (x⁵ − 32)/(x − 2).', 'This is (xⁿ − aⁿ)/(x − a) with n = 5, a = 2.', '= 5 × 2⁴ = <b>80</b>.'),
   ['Substituting directly and writing 0/0 as the answer.', 'Using degrees in lim sin x/x.'])

L_('differential-calculus', 'The derivative measures the rate of change; standard rules let us differentiate almost anything.',
   [T([['xⁿ', 'n xⁿ⁻¹'], ['constant', '0'], ['eˣ', 'eˣ'], ['aˣ', 'aˣ log a'], ['log x', '1/x'], ['sin x', 'cos x'], ['cos x', '−sin x'], ['tan x', 'sec² x'], ['√x', '1/(2√x)']], ['Function', 'Derivative']),
    p('<b>Rules.</b> Sum: (u ± v)′ = u′ ± v′. Product: (uv)′ = uv′ + vu′. Quotient: (u/v)′ = (vu′ − uv′)/v². Chain: dy/dx = dy/du × du/dx.'),
    p('<b>Implicit functions</b>: differentiate both sides with respect to x, treating y as a function of x, then solve for dy/dx. <b>Parametric</b>: dy/dx = (dy/dt) ÷ (dx/dt). <b>Logarithmic differentiation</b> for products and powers like xˣ.'),
    p('<b>Second derivative</b> d²y/dx² is the derivative of dy/dx.')],
   ['Product: uv′ + vu′.', 'Quotient: (vu′ − uv′)/v².', 'Chain: differentiate outside, multiply by inside derivative.'],
   None,
   ('Differentiate y = (x² + 1)³.', 'Let u = x² + 1; y = u³.', 'dy/dx = 3u² × 2x.', '= <b>6x(x² + 1)²</b>.'),
   ['Forgetting the inner derivative in the chain rule.', 'Reversing the order in the quotient rule numerator.'])

L_('application-of-derivatives', 'Derivatives find increasing and decreasing behaviour, maxima and minima, and marginal values in business.',
   [p('<b>Increasing/decreasing.</b> If f′(x) &gt; 0 on an interval, f increases; if f′(x) &lt; 0, it decreases.'),
    p('<b>Maxima and minima.</b> Find stationary points by solving f′(x) = 0. If f″(x) &lt; 0 there, it is a maximum; if f″(x) &gt; 0, a minimum.'),
    p('<b>Business applications.</b> Marginal cost MC = dC/dx; marginal revenue MR = dR/dx; average cost AC = C/x. Profit P = R − C is maximum where dP/dx = 0 (MR = MC) and d²P/dx² &lt; 0. Average cost is minimum where d(AC)/dx = 0.'),
    p('<b>Rate of change.</b> dy/dx gives how fast y changes per unit change in x.')],
   ['f′ = 0 for stationary points.', 'f″ < 0 → maximum; f″ > 0 → minimum.', 'Profit max where MR = MC.'],
   ['MC = dC/dx;  MR = dR/dx'],
   ('Cost C = x² − 8x + 100 (₹). Find the output for minimum cost and the minimum cost.', 'dC/dx = 2x − 8 = 0 → x = 4.', 'd²C/dx² = 2 &gt; 0: minimum.', 'C(4) = 16 − 32 + 100 = <b>₹84</b>.'),
   ['Not checking the second derivative.', 'Confusing marginal cost with average cost.'])

L_('indefinite-integrals', 'Integration reverses differentiation; always add the constant C.',
   [T([['xⁿ (n ≠ −1)', 'xⁿ⁺¹/(n + 1) + C'], ['1/x', 'log|x| + C'], ['eˣ', 'eˣ + C'], ['aˣ', 'aˣ/log a + C'], ['sin x', '−cos x + C'], ['cos x', 'sin x + C'], ['sec² x', 'tan x + C']], ['Integrand', 'Integral']),
    p('<b>Rules.</b> ∫k f(x) dx = k ∫f(x) dx; ∫(f ± g) dx = ∫f dx ± ∫g dx.'),
    p('<b>Substitution.</b> If the integrand contains a function and its derivative, put t = that function. Example: ∫2x(x² + 1)⁵ dx: t = x² + 1, dt = 2x dx → t⁶/6 + C.'),
    p('<b>Integration by parts.</b> ∫u v dx = u∫v dx − ∫(u′ ∫v dx) dx; choose u by ILATE (inverse, log, algebraic, trigonometric, exponential).')],
   ['Add + C to every indefinite integral.', '∫xⁿ = xⁿ⁺¹/(n + 1).', 'ILATE helps choose u in by-parts.'],
   None,
   ('Evaluate ∫(4x³ + 2x − 5) dx.', '∫4x³ dx = x⁴; ∫2x dx = x²; ∫5 dx = 5x.', '<b>x⁴ + x² − 5x + C</b>.'),
   ['Forgetting + C.', 'Using xⁿ⁺¹/(n + 1) for n = −1.'])

L_('definite-integrals-and-its-application-to-areas', 'A definite integral gives a number: the area under a curve between two limits.',
   [p('<b>Definition.</b> ∫<sub>a</sub><sup>b</sup> f(x) dx = F(b) − F(a), where F′ = f. No constant is needed.'),
    p('<b>Properties.</b> ∫<sub>a</sub><sup>b</sup> f = −∫<sub>b</sub><sup>a</sup> f; ∫<sub>a</sub><sup>b</sup> f = ∫<sub>a</sub><sup>c</sup> f + ∫<sub>c</sub><sup>b</sup> f; ∫<sub>0</sub><sup>a</sup> f(x) dx = ∫<sub>0</sub><sup>a</sup> f(a − x) dx.'),
    p('<b>Area.</b> Area bounded by y = f(x), the x-axis and the lines x = a, x = b is ∫<sub>a</sub><sup>b</sup> y dx (take the absolute value if the curve is below the axis). Area with the y-axis: ∫ x dy.'),
    p('<b>Business use.</b> Total cost from marginal cost: C(x) = ∫MC dx + fixed cost; total revenue from MR.')],
   ['No + C in definite integrals.', 'Area = ∫ y dx between the limits.', 'Below the axis: take the absolute value.'],
   None,
   ('Find the area under y = 3x² from x = 0 to x = 2.', '∫₀² 3x² dx = [x³]₀².', '= 8 − 0 = <b>8 square units</b>.'),
   ['Adding + C to a definite integral.', 'Subtracting in the wrong order F(a) − F(b).'])
