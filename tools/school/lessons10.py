"""Class 10 chapter lessons (NCERT 2026-27 rationalised books). Original explanations written for A2Z Prep.
Each entry: (slug, chapter number, title, one-line summary, lesson HTML)."""

TRI = '''<figure><svg viewBox="0 0 310 170" role="img" aria-label="Right triangle ABC with the right angle at B"><path d="M30 150 L230 150 L230 30 Z" fill="none" stroke="currentColor" stroke-width="3"/><path d="M215 150v-15h15" fill="none" stroke="currentColor" stroke-width="2"/><text x="18" y="164" font-size="14">A</text><text x="236" y="164" font-size="14">B</text><text x="236" y="28" font-size="14">C</text><text x="120" y="166" font-size="13">adjacent</text><text x="238" y="95" font-size="13">opposite</text><text x="88" y="82" font-size="13" transform="rotate(-31 120 90)">hypotenuse</text><path d="M62 150 A32 32 0 0 0 57 134" fill="none" stroke="#e8590c" stroke-width="2"/><text x="66" y="142" font-size="13" fill="#e8590c">A</text></svg><figcaption>Sides are named from angle A.</figcaption></figure>'''
BPT = '''<figure><svg viewBox="0 0 260 180" role="img" aria-label="Triangle ABC with DE parallel to BC"><path d="M130 15 L20 165 L240 165 Z" fill="none" stroke="currentColor" stroke-width="3"/><path d="M75 90 L185 90" stroke="#e8590c" stroke-width="3"/><text x="124" y="12" font-size="14">A</text><text x="6" y="176" font-size="14">B</text><text x="242" y="176" font-size="14">C</text><text x="58" y="92" font-size="14">D</text><text x="190" y="92" font-size="14">E</text></svg><figcaption>DE ∥ BC, so AD/DB = AE/EC.</figcaption></figure>'''
TAN = '''<figure><svg viewBox="0 0 280 170" role="img" aria-label="Tangents PA and PB drawn from an external point P to a circle with centre O"><circle cx="90" cy="85" r="60" fill="none" stroke="currentColor" stroke-width="3"/><circle cx="90" cy="85" r="3"/><text x="78" y="98" font-size="13">O</text><path d="M262 85 L108 28 M262 85 L108 142" stroke="#e8590c" stroke-width="2.5"/><path d="M90 85 L108 28 M90 85 L108 142" stroke="currentColor" stroke-dasharray="4 3"/><text x="266" y="90" font-size="14">P</text><text x="104" y="20" font-size="14">A</text><text x="104" y="160" font-size="14">B</text></svg><figcaption>PA = PB, and each radius meets its tangent at 90°.</figcaption></figure>'''
RAY = '''<figure><svg viewBox="0 0 300 150" role="img" aria-label="Convex lens bringing parallel rays to a focus F"><path d="M150 15 Q172 75 150 135 Q128 75 150 15Z" fill="color-mix(in srgb,#1c7ed6 20%,transparent)" stroke="#1c7ed6" stroke-width="2"/><path d="M10 75h280" stroke="currentColor" stroke-dasharray="4 4"/><path d="M15 45h135L230 75M15 105h135L230 75M15 75h215" stroke="#e8590c" stroke-width="2" fill="none"/><circle cx="230" cy="75" r="4" fill="#e8590c"/><text x="225" y="98" font-size="14">F</text></svg><figcaption>A convex lens brings parallel rays to its focus F.</figcaption></figure>'''

def L(*parts):
    return '\n'.join(parts)
def key(t): return f'<div class="key"><b>In one line:</b> {t}</div>'
def fb(*xs): return '<div class="fbox">' + '<br>'.join(xs) + '</div>'
def ex(q, *steps): return f'<div class="ex"><p><b>Worked example.</b> {q}</p><ol>' + ''.join(f'<li>{s}</li>' for s in steps) + '</ol></div>'
def warn(*xs): return '<div class="warn"><b>Common mistakes</b><ul>' + ''.join(f'<li>{x}</li>' for x in xs) + '</ul></div>'
def ul(*xs): return '<ul>' + ''.join(f'<li>{x}</li>' for x in xs) + '</ul>'

MATHS = [
 ('real-numbers', 1, 'Real Numbers', 'Prime factorisation, HCF and LCM, and why √2 is irrational.', L(
  key('Every whole number above 1 breaks into primes in exactly one way, and that single fact gives us HCF, LCM and proofs of irrationality.'),
  '<h2>Key ideas</h2>', ul('<b>Fundamental Theorem of Arithmetic:</b> every composite number is a product of primes, unique apart from the order. 360 = 2³ × 3² × 5.',
   '<b>HCF</b> = product of the <i>smallest</i> powers of the common primes. <b>LCM</b> = product of the <i>greatest</i> powers of all primes present.',
   'For any two positive integers a and b: <b>HCF × LCM = a × b</b>. (This works for two numbers only.)',
   '√2, √3, √5 and √p for any prime p are <b>irrational</b>: they cannot be written as p/q. A rational number plus or times a non-zero irrational is irrational.'),
  fb('<b>HCF(a, b) × LCM(a, b) = a × b</b>'),
  ex('Find HCF and LCM of 96 and 404.', '96 = 2⁵ × 3; 404 = 2² × 101.', 'HCF = 2² = 4 (only 2 is common, smallest power 2).', 'LCM = 2⁵ × 3 × 101 = 9696. Check: 4 × 9696 = 38784 = 96 × 404.'),
  warn('Using HCF × LCM = product for three numbers: it does not hold.', 'Taking the greatest power for HCF. HCF uses the smallest power.'))),
 ('polynomials', 2, 'Polynomials', 'Zeroes of a polynomial and how they relate to its coefficients.', L(
  key('The zeroes of a polynomial are where its graph cuts the x-axis, and for a quadratic their sum and product can be read straight from the coefficients.'),
  '<h2>Key ideas</h2>', ul('A <b>zero</b> of p(x) is a value k with p(k) = 0.', 'A linear polynomial has at most 1 zero, a quadratic at most 2, a cubic at most 3.',
   'Graph of a quadratic is a parabola; the number of times it cuts the x-axis is the number of real zeroes.'),
  fb('For ax² + bx + c with zeroes α, β:', '<b>α + β = −b/a</b> and <b>αβ = c/a</b>', 'A quadratic with zeroes α, β: <b>k[x² − (α + β)x + αβ]</b>'),
  ex('Find the zeroes of x² − 2x − 8 and check the relations.', 'x² − 2x − 8 = (x − 4)(x + 2), so the zeroes are 4 and −2.', 'Sum = 2 = −(−2)/1 ✓. Product = −8 = −8/1 ✓.'),
  warn('Forgetting the minus sign: the sum is −b/a, not b/a.', 'Mixing up a and c when finding the product.'))),
 ('linear-equations', 3, 'Pair of Linear Equations in Two Variables', 'Solve two equations together by substitution or elimination, and spot when there is no solution.', L(
  key('Two straight lines can meet once, never, or lie on top of each other, so a pair of linear equations has one, none or infinitely many solutions.'),
  '<h2>Key ideas</h2>', ul('<b>Substitution:</b> make one variable the subject from one equation and put it in the other.', '<b>Elimination:</b> multiply the equations so one variable has the same coefficient, then add or subtract.'),
  '<h2>How many solutions?</h2><table><tr><th>Ratios</th><th>Lines</th><th>Solutions</th></tr><tr><td>a₁/a₂ ≠ b₁/b₂</td><td>intersect</td><td>exactly one</td></tr><tr><td>a₁/a₂ = b₁/b₂ ≠ c₁/c₂</td><td>parallel</td><td>none</td></tr><tr><td>a₁/a₂ = b₁/b₂ = c₁/c₂</td><td>coincident</td><td>infinitely many</td></tr></table>',
  ex('Solve 2x + 3y = 13 and 4x − y = 5.', 'Multiply the second by 3: 12x − 3y = 15.', 'Add to the first: 14x = 28, so x = 2.', 'Then 4(2) − y = 5 gives y = 3.'),
  warn('Subtracting when the signs mean you should add (or the reverse).', 'Stopping after finding one variable: always find both and check in both equations.'))),
 ('quadratic-equations', 4, 'Quadratic Equations', 'Solve ax² + bx + c = 0 and use the discriminant to predict the roots.', L(
  key('Every quadratic can be solved by the formula, and the discriminant b² − 4ac tells you in advance what kind of roots you will get.'),
  '<h2>Key ideas</h2>', ul('<b>Factorisation:</b> split the middle term into two parts whose product is ac.', '<b>Quadratic formula:</b> x = [−b ± √(b² − 4ac)] / 2a.'),
  fb('<b>D = b² − 4ac</b>', 'D &gt; 0 → two distinct real roots; D = 0 → two equal real roots; D &lt; 0 → no real roots'),
  ex('Solve 2x² − 7x + 3 = 0.', 'ac = 6; split −7x as −6x − x: 2x² − 6x − x + 3 = 0.', '2x(x − 3) − 1(x − 3) = (2x − 1)(x − 3) = 0.', 'x = 1/2 or x = 3.'),
  warn('Dividing both sides by x and losing the root x = 0.', 'Forgetting to bring every term to one side before factorising.'))),
 ('arithmetic-progressions', 5, 'Arithmetic Progressions', 'Lists that grow by the same amount each step: the nth term and the sum of n terms.', L(
  key('In an AP you add the same number d every time, so any term and the sum of any number of terms can be found with two formulas.'),
  fb('<b>aₙ = a + (n − 1)d</b>', '<b>Sₙ = n/2 [2a + (n − 1)d] = n/2 (a + l)</b>, where l is the last term'),
  '<h2>Key ideas</h2>', ul('Check an AP by seeing if a₂ − a₁ = a₃ − a₂ = …', 'd can be negative (the list goes down) or zero.', 'Sum of the first n natural numbers = n(n + 1)/2.'),
  ex('How many two-digit numbers are divisible by 3?', 'They are 12, 15, …, 99: a = 12, d = 3, aₙ = 99.', '99 = 12 + (n − 1)3, so n − 1 = 29 and n = 30.'),
  warn('Using n instead of (n − 1) in the nth-term formula.', 'Writing d as a₁ − a₂ instead of a₂ − a₁.'))),
 ('triangles', 6, 'Triangles', 'Similar triangles, the Basic Proportionality Theorem and its uses.', L(
  key('Similar triangles have the same shape: equal angles and sides in the same ratio, which lets us find lengths we cannot measure directly.'),
  BPT, '<h2>Key ideas</h2>', ul('<b>Basic Proportionality Theorem (Thales):</b> a line parallel to one side of a triangle divides the other two sides in the same ratio. Its converse is also true.',
   'Similarity tests: <b>AAA (or AA)</b>, <b>SSS</b> (sides in the same ratio), <b>SAS</b> (one equal angle, sides around it in the same ratio).',
   'All congruent figures are similar, but similar figures need not be congruent.'),
  ex('A 6 m pole casts a 4 m shadow. At the same time a tower casts a 28 m shadow. How tall is the tower?', 'Sun rays make equal angles, so the triangles are similar (AA).', 'Tower/28 = 6/4, so tower = 42 m.'),
  warn('Matching the wrong sides: write the similarity in order, like △ABC ~ △PQR, so A↔P, B↔Q, C↔R.', 'Using a segment of a side in place of the whole side.'))),
 ('coordinate-geometry', 7, 'Coordinate Geometry', 'Distances, midpoints and the section formula on the coordinate plane.', L(
  key('Coordinates turn geometry into arithmetic: lengths come from Pythagoras and dividing points come from weighted averages.'),
  fb('<b>Distance:</b> √[(x₂ − x₁)² + (y₂ − y₁)²]', '<b>Section formula</b> (ratio m : n): ((mx₂ + nx₁)/(m + n), (my₂ + ny₁)/(m + n))', '<b>Midpoint:</b> ((x₁ + x₂)/2, (y₁ + y₂)/2)'),
  '<h2>Key ideas</h2>', ul('Distance of (x, y) from the origin is √(x² + y²).', 'Three points are collinear if the two shorter distances add up to the longest.'),
  ex('Find the point dividing (−1, 7) and (4, −3) in the ratio 2 : 3.', 'x = (2×4 + 3×(−1)) / 5 = 5/5 = 1.', 'y = (2×(−3) + 3×7) / 5 = 15/5 = 3. The point is (1, 3).'),
  warn('Swapping m and n: m goes with the second point (x₂, y₂).', 'Forgetting to square negative differences properly: (−3)² = 9.'))),
 ('trigonometry', 8, 'Introduction to Trigonometry', 'Ratios of sides in a right triangle, standard angle values and identities.', L(
  key('In a right triangle, each angle fixes the ratios of the sides, and these ratios (sin, cos, tan…) are the same for every triangle with that angle.'),
  TRI, fb('<b>sin A</b> = opposite/hypotenuse, <b>cos A</b> = adjacent/hypotenuse, <b>tan A</b> = opposite/adjacent', 'cosec A = 1/sin A, sec A = 1/cos A, cot A = 1/tan A'),
  '<h2>Standard values</h2><table><tr><th></th><th>0°</th><th>30°</th><th>45°</th><th>60°</th><th>90°</th></tr><tr><th>sin</th><td>0</td><td>1/2</td><td>1/√2</td><td>√3/2</td><td>1</td></tr><tr><th>cos</th><td>1</td><td>√3/2</td><td>1/√2</td><td>1/2</td><td>0</td></tr><tr><th>tan</th><td>0</td><td>1/√3</td><td>1</td><td>√3</td><td>not defined</td></tr></table>',
  fb('<b>sin²A + cos²A = 1</b>', '<b>1 + tan²A = sec²A</b>', '<b>1 + cot²A = cosec²A</b>'),
  ex('If tan A = 4/3, find sin A.', 'Opposite = 4, adjacent = 3, hypotenuse = √(16 + 9) = 5.', 'sin A = 4/5.'),
  warn('sin²A means (sin A)², not sin(A²).', 'Naming opposite and adjacent from the wrong angle.'))),
 ('applications-of-trigonometry', 9, 'Some Applications of Trigonometry', 'Heights and distances using angles of elevation and depression.', L(
  key('Measure an angle and one distance, and tan does the rest: height = distance × tan(angle).'),
  '<h2>Key ideas</h2>', ul('<b>Angle of elevation:</b> looking up from the horizontal. <b>Angle of depression:</b> looking down from the horizontal.',
   'The angle of depression from A to B equals the angle of elevation from B to A (alternate angles).', 'Draw the figure first; mark the right angle, the known side and the unknown.'),
  fb('tan 30° = 1/√3 · tan 45° = 1 · tan 60° = √3 · use √3 ≈ 1.732'),
  ex('From 30 m away the top of a tower is seen at 60°. Find its height.', 'tan 60° = h/30.', 'h = 30√3 ≈ 51.96 m.'),
  warn('Using sin when the hypotenuse is not involved: with height and ground distance, use tan.', 'Adding the observer\'s height only when the question says the eye is above the ground.'))),
 ('circles', 10, 'Circles', 'Tangents to a circle and the facts that follow from them.', L(
  key('A tangent touches a circle at exactly one point and is always perpendicular to the radius there.'),
  TAN, '<h2>Key ideas</h2>', ul('There is exactly one tangent at any point on a circle.', 'From a point outside, exactly two tangents can be drawn, and they are <b>equal in length</b>.',
   'No tangent can be drawn from a point inside the circle.', 'The centre lies on the bisector of the angle between the two tangents.'),
  fb('Tangent length from P = √(OP² − r²)', '∠AOB + ∠APB = 180°'),
  ex('A point is 13 cm from the centre of a circle of radius 5 cm. Find the tangent length.', 'Radius ⟂ tangent, so tangent² = 13² − 5² = 144.', 'Tangent = 12 cm.'),
  warn('Forgetting the right angle between radius and tangent.', 'Assuming the angle at the centre equals the angle between tangents: they are supplementary.'))),
 ('areas-related-to-circles', 11, 'Areas Related to Circles', 'Arcs, sectors and segments of a circle.', L(
  key('A sector is a fraction of the whole circle, θ/360 of it, so its area and arc are that same fraction of πr² and 2πr.'),
  fb('Arc length = (θ/360) × 2πr', 'Area of sector = (θ/360) × πr²', 'Area of minor segment = area of sector − area of the triangle'),
  '<h2>Key ideas</h2>', ul('Major sector = πr² − minor sector.', 'A minute hand turns 6° every minute; an hour hand turns 30° every hour.', 'Use π = 22/7 when the radius is a multiple of 7, else 3.14, as the question says.'),
  ex('Find the area of a sector of radius 21 cm and angle 60°.', '(60/360) × (22/7) × 21 × 21.', '= (1/6) × 1386 = 231 cm².'),
  warn('Using diameter instead of radius.', 'Forgetting the θ/360 fraction.'))),
 ('surface-areas-and-volumes', 12, 'Surface Areas and Volumes', 'Combined solids built from cylinders, cones, spheres and hemispheres.', L(
  key('Break a combined solid into simple shapes: volumes always add, but for surface area count only the outside you can touch.'),
  '<table><tr><th>Solid</th><th>Curved surface area</th><th>Volume</th></tr><tr><td>Cylinder</td><td>2πrh</td><td>πr²h</td></tr><tr><td>Cone</td><td>πrl, l = √(r² + h²)</td><td>(1/3)πr²h</td></tr><tr><td>Sphere</td><td>4πr²</td><td>(4/3)πr³</td></tr><tr><td>Hemisphere</td><td>2πr² (total 3πr²)</td><td>(2/3)πr³</td></tr><tr><td>Cuboid</td><td>2h(l + b)</td><td>lbh</td></tr></table>',
  ex('A toy is a cone (r = 3.5 cm, h = 12 cm) on a hemisphere. Find its volume.', 'Cone: (1/3)(22/7)(3.5)²(12) = 154 cm³.', 'Hemisphere: (2/3)(22/7)(3.5)³ ≈ 89.83 cm³.', 'Total ≈ 243.83 cm³.'),
  warn('Adding the joined faces to the surface area of a combined solid.', 'Mixing slant height l with vertical height h in a cone.'))),
 ('statistics', 13, 'Statistics', 'Mean, median and mode of grouped data.', L(
  key('For grouped data we pretend every value in a class sits at its middle (the class mark), then use simple formulas.'),
  fb('<b>Mean</b> = Σfᵢxᵢ / Σfᵢ (xᵢ = class mark)', '<b>Mode</b> = l + [(f₁ − f₀)/(2f₁ − f₀ − f₂)] × h', '<b>Median</b> = l + [(n/2 − cf)/f] × h'),
  '<h2>Key ideas</h2>', ul('Class mark = (lower limit + upper limit)/2.', 'Modal class: the class with the highest frequency. Median class: the class where the cumulative frequency first passes n/2.',
   'Empirical relation: 3 Median = Mode + 2 Mean.'),
  ex('Class 10–20 has the highest frequency 12; the classes before and after have 8 and 6 (h = 10). Find the mode.', 'l = 10, f₁ = 12, f₀ = 8, f₂ = 6.', 'Mode = 10 + [4/(24 − 14)] × 10 = 10 + 4 = 14.'),
  warn('Using class limits instead of class marks for the mean.', 'Taking cf of the median class itself instead of the class before it.'))),
 ('probability', 14, 'Probability', 'The chance of an event as a number between 0 and 1.', L(
  key('Probability = favourable outcomes ÷ all equally likely outcomes, and it always lies between 0 (impossible) and 1 (certain).'),
  fb('<b>P(E) = favourable outcomes / total outcomes</b>', '<b>P(not E) = 1 − P(E)</b>'),
  '<h2>Key facts</h2>', ul('A die has 6 faces; two dice give 36 outcomes.', 'A deck has 52 cards: 4 suits of 13; 26 red, 26 black; 12 face cards (J, Q, K); 4 aces.', 'Two coins give 4 outcomes: HH, HT, TH, TT.'),
  ex('Two dice are thrown. Find P(sum = 8).', 'Favourable: (2,6), (3,5), (4,4), (5,3), (6,2) = 5.', 'P = 5/36.'),
  warn('Treating (2,6) and (6,2) as the same outcome with two dice.', 'Forgetting that an ace is not a face card.'))),
]

SCIENCE = [
 ('chemical-reactions', 1, 'Chemical Reactions and Equations', 'Types of reactions, balancing equations, and oxidation in daily life.', L(
  key('In a chemical reaction atoms rearrange into new substances, and a balanced equation shows that no atom is lost or created.'),
  '<h2>Types of reactions</h2>', ul('<b>Combination:</b> A + B → AB (CaO + H₂O → Ca(OH)₂).', '<b>Decomposition:</b> AB → A + B, by heat, light or electricity.',
   '<b>Displacement:</b> a more reactive element pushes out a less reactive one (Fe + CuSO₄ → FeSO₄ + Cu).', '<b>Double displacement:</b> ions swap partners, often forming a precipitate.',
   '<b>Redox:</b> oxidation (gain of O, loss of H) and reduction happen together.'),
  ex('Balance Fe + H₂O → Fe₃O₄ + H₂.', 'Balance Fe: 3Fe. Balance O: 4H₂O.', 'Balance H: 4H₂. 3Fe + 4H₂O → Fe₃O₄ + 4H₂.'),
  '<h2>In daily life</h2>', ul('<b>Corrosion:</b> rusting of iron, black coat on silver, green coat on copper.', '<b>Rancidity:</b> oxidised fats taste bad; prevented by airtight packing or nitrogen.'),
  warn('Changing the formula (subscripts) to balance: only change the numbers in front.', 'Calling every reaction with heat a decomposition.'))),
 ('acids-bases-salts', 2, 'Acids, Bases and Salts', 'Indicators, the pH scale and salts we use every day.', L(
  key('Acids give H⁺ ions in water, bases give OH⁻ ions, and when they meet they neutralise each other to form salt and water.'),
  '<h2>Key ideas</h2>', ul('Indicators: litmus (acid → red), phenolphthalein (base → pink), methyl orange; turmeric turns red with bases.', 'Acid + metal → salt + H₂; acid + carbonate → salt + water + CO₂; acid + base → salt + water.',
   '<b>pH scale</b> 0–14: below 7 acidic, 7 neutral, above 7 basic. Our body works around pH 7.0–7.8.'),
  '<h2>Salts to know</h2><table><tr><th>Common name</th><th>Formula</th><th>Use</th></tr><tr><td>Baking soda</td><td>NaHCO₃</td><td>baking, antacid</td></tr><tr><td>Washing soda</td><td>Na₂CO₃·10H₂O</td><td>removing hardness</td></tr><tr><td>Bleaching powder</td><td>CaOCl₂</td><td>disinfecting water</td></tr><tr><td>Plaster of Paris</td><td>CaSO₄·½H₂O</td><td>plasters for fractures</td></tr></table>',
  warn('Adding water to a concentrated acid: it can boil and splash. Always add the acid slowly to water, stirring.', 'Thinking all salts are neutral: Na₂CO₃ solution is basic.'))),
 ('metals-non-metals', 3, 'Metals and Non-metals', 'Properties, the reactivity series, ionic bonds and getting metals from ores.', L(
  key('Metals lose electrons easily, which explains their shine, conductivity and reactions, and how reactive a metal is decides how we extract it.'),
  '<h2>Key ideas</h2>', ul('Metals: lustrous, malleable, ductile, good conductors, sonorous. Exceptions: mercury is liquid; sodium is soft.',
   'Reactivity series (most to least): K, Na, Ca, Mg, Al, Zn, Fe, Pb, [H], Cu, Hg, Ag, Au.', 'Ionic compounds: high melting points, conduct when molten or dissolved.'),
  '<h2>Extraction</h2>', ul('High reactivity (K, Na, Al): electrolysis of molten compounds.', 'Middle (Zn, Fe, Pb): roast sulphide or calcinate carbonate ore to oxide, then reduce with carbon.', 'Low (Hg, Cu): heating the ore alone can give the metal.', 'Refining: electrolytic refining with impure metal as anode.'),
  warn('Thinking non-metals never conduct: graphite does.', 'Mixing roasting (excess air, sulphides) with calcination (limited air, carbonates).'))),
 ('carbon-compounds', 4, 'Carbon and its Compounds', 'Covalent bonding, homologous series, functional groups, soaps and detergents.', L(
  key('Carbon shares electrons and links to itself in chains and rings, which is why it forms millions of compounds.'),
  '<h2>Key ideas</h2>', ul('<b>Tetravalency</b> (4 bonds) and <b>catenation</b> (self-linking).', 'Saturated (single bonds, alkanes CₙH₂ₙ₊₂) vs unsaturated (double/triple bonds: alkenes CₙH₂ₙ, alkynes CₙH₂ₙ₋₂).',
   'Functional groups: alcohol –OH, aldehyde –CHO, ketone C=O, carboxylic acid –COOH, halo –Cl/–Br.', 'A homologous series differs by CH₂ each step.'),
  '<h2>Reactions</h2>', ul('Combustion: gives CO₂, water, heat and light.', 'Addition: hydrogenation of oils with Ni catalyst.', 'Substitution: Cl replaces H in alkanes in sunlight.', 'Esterification: acid + alcohol → sweet-smelling ester.'),
  warn('Confusing ethanol (–OH) with ethanoic acid (–COOH).', 'Thinking soap works well in hard water: detergents do; soaps form scum.'))),
 ('life-processes', 5, 'Life Processes', 'Nutrition, respiration, transport and excretion in plants and humans.', L(
  key('Living things must keep taking in food and oxygen, moving materials around and removing waste, every moment, to stay alive.'),
  '<h2>Key ideas</h2>', ul('<b>Nutrition:</b> plants photosynthesise; humans digest food from mouth to small intestine, absorbed by villi.',
   '<b>Respiration:</b> glucose → pyruvate in the cytoplasm; with oxygen → CO₂ + water + lots of ATP (mitochondria); without oxygen → ethanol (yeast) or lactic acid (muscles).',
   '<b>Transport:</b> the four-chambered heart keeps oxygenated and deoxygenated blood separate (double circulation). Plants: xylem (water), phloem (food).',
   '<b>Excretion:</b> nephrons filter blood in the kidneys; plants lose water by transpiration and store waste in old leaves and bark.'),
  fb('Photosynthesis: 6CO₂ + 12H₂O → C₆H₁₂O₆ + 6O₂ + 6H₂O (light, chlorophyll)'),
  warn('Saying plants only photosynthesise: they respire all the time too.', 'Mixing xylem (water up) with phloem (food both ways).'))),
 ('control-and-coordination', 6, 'Control and Coordination', 'How nerves and hormones control the body, and how plants respond.', L(
  key('Animals use fast electrical nerves and slower chemical hormones to respond; plants use only chemicals.'),
  '<h2>Key ideas</h2>', ul('Neuron: dendrite → cell body → axon → synapse.', '<b>Reflex arc:</b> receptor → sensory nerve → spinal cord → motor nerve → muscle.',
   'Brain: cerebrum (thinking), cerebellum (balance), medulla (heartbeat, breathing).', 'Plant hormones: auxin (growth towards light), gibberellin (stem growth), cytokinin (cell division), abscisic acid (inhibits growth).'),
  '<table><tr><th>Gland</th><th>Hormone</th><th>Job</th></tr><tr><td>Pancreas</td><td>Insulin</td><td>lowers blood sugar</td></tr><tr><td>Thyroid</td><td>Thyroxin</td><td>metabolism (needs iodine)</td></tr><tr><td>Adrenal</td><td>Adrenaline</td><td>emergency response</td></tr><tr><td>Pituitary</td><td>Growth hormone</td><td>growth</td></tr></table>',
  warn('Thinking the brain controls reflexes: the spinal cord does.', 'Mixing phototropism (light) with geotropism (gravity).'))),
 ('reproduction', 7, 'How do Organisms Reproduce?', 'Asexual and sexual reproduction in plants and humans, and reproductive health.', L(
  key('Reproduction copies DNA to make new individuals; asexual methods make near-copies, while sexual reproduction mixes DNA and creates variation.'),
  '<h2>Key ideas</h2>', ul('Asexual: fission (Amoeba), budding (Hydra, yeast), fragmentation (Spirogyra), regeneration (Planaria), spores (Rhizopus), vegetative propagation.',
   'Flower: stamen (anther makes pollen) and pistil (stigma, style, ovary). Pollination → fertilisation → ovary becomes fruit, ovules become seeds.',
   'Humans: fertilisation in the oviduct; the embryo grows in the uterus and gets food through the placenta.', 'Reproductive health: barrier methods prevent sexually transmitted infections; hormonal methods and copper-T prevent pregnancy.'),
  warn('Confusing pollination (pollen transfer) with fertilisation (fusion of gametes).', 'Thinking variation is always harmful: it helps species survive change.'))),
 ('heredity', 8, 'Heredity', 'How traits pass from parents to children: Mendel and sex determination.', L(
  key('Traits are carried by genes in pairs, one from each parent, and a dominant gene hides a recessive one.'),
  '<h2>Mendel\'s results</h2>', ul('Monohybrid cross TT × tt → F1 all Tt (tall) → F2 3 tall : 1 short (genotypes 1 TT : 2 Tt : 1 tt).',
   'Dihybrid cross → F2 9 : 3 : 3 : 1, showing traits are inherited independently.'),
  '<h2>Sex determination</h2>', ul('Mother gives X; father gives X or Y. XX → girl, XY → boy.', 'So the father\'s sperm decides the sex; the chance of either is 50%.'),
  warn('Saying the mother decides the sex of the baby.', 'Mixing genotype (TT, Tt) with phenotype (tall, short).'))),
 ('light', 9, 'Light: Reflection and Refraction', 'Mirrors, lenses, their formulae and refraction through glass.', L(
  key('Mirrors bounce light and lenses bend it; with the sign convention, one formula each tells you where the image forms.'),
  RAY, fb('<b>Mirror:</b> 1/v + 1/u = 1/f · m = −v/u · f = R/2', '<b>Lens:</b> 1/v − 1/u = 1/f · m = v/u · <b>P = 1/f</b> (f in metres, P in dioptre)', '<b>Refractive index</b> n = c/v'),
  '<h2>Sign convention</h2>', ul('Measure from the pole/optical centre. Distances in the direction of incident light are positive.', 'The object is placed on the left, so u is negative. Concave mirror and concave lens: f negative. Convex lens: f positive. Convex mirror: f positive.'),
  ex('An object is 10 cm from a convex lens of f = 15 cm. Find the image.', '1/v = 1/f + 1/u = 1/15 − 1/10 = −1/30.', 'v = −30 cm: virtual, erect, on the same side, magnified 3 times.'),
  warn('Forgetting the minus sign for u.', 'Using the mirror formula for a lens.'))),
 ('human-eye', 10, 'The Human Eye and the Colourful World', 'How the eye focuses, defects of vision, and why the sky is blue.', L(
  key('The eye is a living convex lens that changes shape to focus, and the atmosphere bends and scatters sunlight to give us rainbows, blue skies and red sunsets.'),
  '<h2>Key ideas</h2>', ul('Cornea and lens focus light on the retina; the iris controls the pupil; ciliary muscles allow accommodation.',
   'Near point about 25 cm; far point infinity.', 'Myopia → concave lens; hypermetropia → convex lens; presbyopia → bifocals; cataract → surgery.'),
  '<h2>Light in the atmosphere</h2>', ul('<b>Dispersion:</b> a prism splits white light (VIBGYOR); violet bends most.', '<b>Atmospheric refraction:</b> twinkling stars, early sunrise and late sunset (about 2 minutes).',
   '<b>Scattering:</b> blue sky; red sun at sunrise and sunset because blue is scattered away on the long path.'),
  warn('Saying planets twinkle: they are closer and look like discs, so they do not.', 'Swapping the lenses for myopia and hypermetropia.'))),
 ('electricity', 11, 'Electricity', "Current, potential difference, Ohm's law, resistance and electrical energy.", L(
  key('A battery pushes charge round a circuit; Ohm\'s law links the push (V), the flow (I) and the opposition (R).'),
  fb('<b>I = Q/t</b> · <b>V = W/Q</b> · <b>V = IR</b> · <b>R = ρL/A</b>', 'Series: R = R₁ + R₂ + … · Parallel: 1/R = 1/R₁ + 1/R₂ + …', '<b>P = VI = I²R = V²/R</b> · <b>H = I²Rt</b> · 1 kWh = 3.6 × 10⁶ J'),
  ex('Two 10 Ω resistors in parallel are connected to 5 V. Find the current from the battery.', 'Parallel: 1/R = 1/10 + 1/10, so R = 5 Ω.', 'I = V/R = 5/5 = 1 A.'),
  warn('Connecting an ammeter in parallel: it goes in series.', 'Thinking resistivity changes with length: resistance does, resistivity does not.'))),
 ('magnetic-effects', 12, 'Magnetic Effects of Electric Current', 'Fields around currents, forces on wires, motors and safe house wiring.', L(
  key('A current makes a magnetic field, and a magnetic field pushes on a current, which is how motors work.'),
  '<h2>Key ideas</h2>', ul('Field lines go N → S outside a magnet, never cross, and are closest where the field is strongest.', '<b>Right-hand thumb rule:</b> field direction around a straight wire.',
   'Solenoid: a uniform field inside, behaves like a bar magnet; with a soft-iron core it becomes an electromagnet.', "<b>Fleming's left-hand rule:</b> direction of force on a current in a field (motor)."),
  '<h2>Domestic circuits</h2>', ul('220 V AC, 50 Hz. Live (red/brown), neutral (black/blue), earth (green).', 'A fuse or MCB cuts the circuit on overload or short circuit. Earthing protects from shocks from metal bodies.'),
  warn('Mixing the left-hand rule (force, motors) with the right-hand thumb rule (field direction).', 'Thinking a fuse should have a high melting point.'))),
 ('our-environment', 13, 'Our Environment', 'Ecosystems, food chains, the 10% law, ozone and managing waste.', L(
  key('Energy flows one way through a food chain and shrinks at every step, while harmful chemicals can build up as they move up.'),
  '<h2>Key ideas</h2>', ul('Ecosystem = living (producers, consumers, decomposers) + non-living parts.', 'Only about <b>10%</b> of energy passes to the next trophic level.',
   '<b>Biological magnification:</b> non-biodegradable chemicals like DDT concentrate at higher levels; humans at the top get the most.',
   'Ozone (O₃) in the upper atmosphere blocks UV; CFCs damage it (the 1987 Montreal Protocol limited them).'),
  '<h2>Waste</h2>', ul('Biodegradable (peels, paper) vs non-biodegradable (plastic, glass, metals).', 'Reduce, reuse, recycle; separate wet and dry waste.'),
  warn('Thinking energy is recycled in an ecosystem: nutrients cycle, energy flows one way.', 'Mixing ozone in the upper atmosphere (protective) with ground-level ozone (a pollutant).'))),
]
