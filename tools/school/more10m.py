"""Extra 'understand it step by step' sections with diagrams for Class 10 Maths. Inserted after each lesson's one-line summary."""

OR = '#e8590c'; BL = '#1c7ed6'; GR = '#2f9e44'; PK = '#d6336c'; PU = '#7048e8'

def fig(w, h, inner, label, cap):
    return f'<figure><svg viewBox="0 0 {w} {h}" role="img" aria-label="{label}" font-family="inherit" font-size="13" fill="currentColor">{inner}</svg><figcaption>{cap}</figcaption></figure>'

def sec(title, *parts):
    return f'<h3>{title}</h3>' + ''.join(parts)

def p(t): return f'<p>{t}</p>'

def axes(x0, y0, w, h):
    return f'<path d="M{x0} {y0 + h / 2}h{w}M{x0 + w / 2} {y0}v{h}" stroke="currentColor" stroke-opacity=".35" stroke-width="1.2"/>'

def para(x0, y0, w, h, lift, col, lab):
    """small parabola panel: lift<0 cuts axis twice, 0 touches, >0 misses"""
    cx, ay = x0 + w / 2, y0 + h / 2
    vy = ay - lift  # vertex y (lift>0 means above axis -> vertex above for upward parabola? use vertex below axis for cuts)
    vy = ay + 18 if lift < 0 else (ay if lift == 0 else ay - 10)
    return (axes(x0, y0, w, h) + f'<path d="M{cx - 36} {vy - 38}Q{cx} {vy + 38} {cx + 36} {vy - 38}" fill="none" stroke="{col}" stroke-width="3"/>'
            f'<text x="{cx}" y="{y0 + h + 18}" text-anchor="middle" font-weight="700">{lab}</text>')

def lines(x0, y0, w, h, kind, lab):
    ax = axes(x0, y0, w, h)
    if kind == 'cross': l = f'<path d="M{x0 + 10} {y0 + h - 10}L{x0 + w - 10} {y0 + 10}" stroke="{BL}" stroke-width="3"/><path d="M{x0 + 10} {y0 + 20}L{x0 + w - 10} {y0 + h - 20}" stroke="{OR}" stroke-width="3"/><circle cx="{x0 + w / 2 + 3}" cy="{y0 + h / 2 + 1}" r="5" fill="{PK}"/>'
    elif kind == 'par': l = f'<path d="M{x0 + 10} {y0 + h - 30}L{x0 + w - 30} {y0 + 10}" stroke="{BL}" stroke-width="3"/><path d="M{x0 + 30} {y0 + h - 10}L{x0 + w - 10} {y0 + 30}" stroke="{OR}" stroke-width="3"/>'
    else: l = f'<path d="M{x0 + 10} {y0 + h - 10}L{x0 + w - 10} {y0 + 10}" stroke="{BL}" stroke-width="6"/><path d="M{x0 + 10} {y0 + h - 10}L{x0 + w - 10} {y0 + 10}" stroke="{OR}" stroke-width="2.5" stroke-dasharray="7 6"/>'
    return ax + l + f'<text x="{x0 + w / 2}" y="{y0 + h + 18}" text-anchor="middle" font-weight="700">{lab}</text>'

M = {}

M['real-numbers'] = sec('Understand it step by step',
 p('Think of primes as the <b>building blocks</b> of numbers, like LEGO bricks. Every number above 1 can be built from prime bricks in only one way. To find the bricks, keep splitting the number into two factors until every piece is prime: this picture is called a <b>factor tree</b>.'),
 fig(320, 200, f'''<g text-anchor="middle" font-weight="700"><text x="160" y="22">360</text><path d="M150 28L95 58M170 28L225 58" stroke="currentColor"/><text x="90" y="74">36</text><text x="230" y="74">10</text>
<path d="M84 80L55 110M96 80L125 110M224 80L200 110M236 80L262 110" stroke="currentColor"/><text x="52" y="126">6</text><text x="128" y="126">6</text><circle cx="198" cy="122" r="13" fill="none" stroke="{GR}" stroke-width="2.5"/><text x="198" y="127">2</text><circle cx="264" cy="122" r="13" fill="none" stroke="{GR}" stroke-width="2.5"/><text x="264" y="127">5</text>
<path d="M46 132L30 160M58 132L74 160M122 132L106 160M134 132L150 160" stroke="currentColor"/>{''.join(f'<circle cx="{x}" cy="172" r="13" fill="none" stroke="{GR}" stroke-width="2.5"/><text x="{x}" y="177">{v}</text>' for x, v in [(28, 2), (76, 3), (104, 2), (152, 3)])}</g>''',
     'Factor tree of 360', 'Factor tree: 360 = 2 × 2 × 2 × 3 × 3 × 5 = 2³ × 3² × 5. The circled numbers are primes.'),
 p('Now compare two numbers. Put their prime bricks in two overlapping circles. The bricks they <b>share</b> sit in the middle: multiply them to get the <b>HCF</b>. Multiply <b>everything</b> in the picture once to get the <b>LCM</b>.'),
 fig(320, 170, f'''<circle cx="120" cy="85" r="68" fill="{BL}" fill-opacity=".12" stroke="{BL}" stroke-width="2"/><circle cx="200" cy="85" r="68" fill="{OR}" fill-opacity=".12" stroke="{OR}" stroke-width="2"/>
<g text-anchor="middle" font-weight="700" font-size="16"><text x="85" y="90">2</text><text x="160" y="80">2</text><text x="160" y="104">3</text><text x="235" y="90">3</text></g><text x="88" y="24" font-weight="700" fill="{BL}">12</text><text x="222" y="24" font-weight="700" fill="{OR}">18</text>''',
     'Venn diagram of the prime factors of 12 and 18', '12 = 2 × 2 × 3 and 18 = 2 × 3 × 3. Shared: 2 × 3 → HCF = 6. All bricks: 2 × 2 × 3 × 3 → LCM = 36. Check: 6 × 36 = 216 = 12 × 18.'),
 p('<b>Why is √2 irrational?</b> Suppose √2 = a/b in lowest terms. Squaring gives a² = 2b², so a is even; write a = 2c. Then 4c² = 2b², so b² = 2c² and b is even too. But a and b were in lowest terms and cannot both be even. The assumption was wrong, so √2 cannot be a fraction. This style of proof is called <b>proof by contradiction</b>.'))

M['polynomials'] = sec('Understand it step by step',
 p('A <b>zero</b> of a polynomial is an x-value that makes it equal 0. On a graph, it is simply where the curve <b>crosses or touches the x-axis</b>. A quadratic draws a U-shaped curve (a parabola), and it can meet the x-axis in 2, 1 or 0 places:'),
 fig(360, 150, para(10, 10, 100, 100, -1, BL, '2 zeroes') + para(130, 10, 100, 100, 0, GR, '1 zero') + para(250, 10, 100, 100, 1, OR, 'no zero'), 'Three parabolas: cutting the x-axis twice, touching once, not meeting it', 'The number of times the graph meets the x-axis is the number of real zeroes.'),
 p('<b>Why sum = −b/a and product = c/a?</b> If the zeroes are α and β, the polynomial must be a(x − α)(x − β). Multiply out: a[x² − (α + β)x + αβ]. Compare with ax² + bx + c: the x term gives −a(α + β) = b, so α + β = −b/a; the constant gives aαβ = c, so αβ = c/a.'),
 '<table><tr><th>Polynomial</th><th>Degree</th><th>Shape of graph</th><th>Max zeroes</th></tr><tr><td>2x + 3</td><td>1 (linear)</td><td>straight line</td><td>1</td></tr><tr><td>x² − 5x + 6</td><td>2 (quadratic)</td><td>parabola</td><td>2</td></tr><tr><td>x³ − x</td><td>3 (cubic)</td><td>S-shaped curve</td><td>3</td></tr></table>')

M['linear-equations'] = sec('Understand it step by step',
 p('Each linear equation in x and y is a <b>straight line</b> on a graph. Solving two equations together means finding the point that lies on <b>both</b> lines. Two lines on a page can only do three things:'),
 fig(360, 150, lines(10, 10, 100, 100, 'cross', 'cross: 1 solution') + lines(130, 10, 100, 100, 'par', 'parallel: none') + lines(250, 10, 100, 100, 'same', 'same line: infinite'), 'Three pairs of lines: intersecting, parallel, coincident', 'Intersecting lines → consistent, one solution. Parallel → inconsistent. Coincident → dependent, infinitely many.'),
 p('<b>Real-life picture.</b> "2 pens and 3 pencils cost ₹13; 4 pens and 1 pencil cost ₹5 more than that…" Each sentence becomes one line. The prices that make <i>both</i> sentences true are where the lines meet.'),
 p('<b>Which method should I use?</b> Use <b>substitution</b> when one equation already has x or y alone (like y = 2x − 1). Use <b>elimination</b> when the coefficients are easy to match, for example by multiplying one equation by 2 or 3.'))

M['quadratic-equations'] = sec('Understand it step by step',
 p('<b>Splitting the middle term</b> is a search for two numbers. For x² + 7x + 12 we need two numbers that <b>multiply to 12</b> and <b>add to 7</b>: 3 and 4. So x² + 7x + 12 = (x + 3)(x + 4), and the roots are −3 and −4.'),
 '<table><tr><th>Pairs that multiply to 12</th><th>Their sum</th></tr><tr><td>1 × 12</td><td>13</td></tr><tr><td>2 × 6</td><td>8</td></tr><tr style="background:color-mix(in srgb,#2f9e44 15%,transparent)"><td><b>3 × 4</b></td><td><b>7 ✓</b></td></tr></table>',
 p('<b>The discriminant is a fortune-teller.</b> Before solving, compute D = b² − 4ac. It sits under the square root in the formula x = (−b ± √D)/2a, so:'),
 fig(360, 150, para(10, 10, 100, 100, -1, BL, 'D > 0') + para(130, 10, 100, 100, 0, GR, 'D = 0') + para(250, 10, 100, 100, 1, OR, 'D < 0'), 'Parabolas for positive, zero and negative discriminant', 'D > 0: √D is a real number, two different roots. D = 0: ± adds nothing, one repeated root. D < 0: no real square root, no real roots.'),
 p('<b>Word problems</b>: let the unknown be x, write one equation from the sentence, bring everything to one side, then solve. Reject answers that make no sense, like a negative length or age.'))

M['arithmetic-progressions'] = sec('Understand it step by step',
 p('An AP is like climbing stairs where every step is the same height <b>d</b>. Start at height a; after one step you are at a + d; after two, a + 2d. To reach the nth stair you climb only (n − 1) steps, which is why aₙ = a + (n − 1)d.'),
 fig(340, 170, ''.join(f'<rect x="{20 + i * 60}" y="{140 - i * 28}" width="60" height="{20 + i * 28}" fill="{BL}" fill-opacity="{.15 + i * .12}" stroke="{BL}"/><text x="{50 + i * 60}" y="{132 - i * 28}" text-anchor="middle" font-weight="700">{["a", "a+d", "a+2d", "a+3d", "a+4d"][i]}</text>' for i in range(5)) + f'<path d="M80 112v-28" stroke="{OR}" stroke-width="3"/><text x="64" y="102" fill="{OR}" font-weight="700">d</text>',
     'Staircase showing terms of an AP rising by d each step', 'Each step adds d. The 5th term needs only 4 steps: a + 4d.'),
 p('<b>Gauss\'s trick for the sum.</b> To add 1 + 2 + … + 100, write the list forwards and backwards and add in pairs: 1 + 100, 2 + 99, 3 + 98… Every pair makes 101, and there are 100 pairs, but that counts the list twice. So the sum is 100 × 101 ÷ 2 = 5050. This is exactly Sₙ = n/2 (first + last).'),
 fig(340, 90, f'''<g font-weight="700" text-anchor="middle">{''.join(f'<text x="{40 + i * 60}" y="24">{v}</text>' for i, v in enumerate(['1', '2', '3', '…', '100']))}{''.join(f'<text x="{40 + i * 60}" y="54">{v}</text>' for i, v in enumerate(['100', '99', '98', '…', '1']))}{''.join(f'<text x="{40 + i * 60}" y="84" fill="{GR}">{v}</text>' for i, v in enumerate(['101', '101', '101', '…', '101']))}</g><path d="M10 64h320" stroke="currentColor"/>''',
     'Adding a list forwards and backwards gives equal pairs', 'Every column adds to the same number: first + last.'))

M['triangles'] = sec('Understand it step by step',
 p('<b>Similar</b> means "same shape, different size", like a photo and its enlargement. All the angles stay the same, and every side is multiplied by the same <b>scale factor</b>.'),
 fig(340, 150, f'''<path d="M20 130L110 130L45 70Z" fill="{BL}" fill-opacity=".15" stroke="{BL}" stroke-width="2.5"/><path d="M150 130L330 130L200 10Z" fill="{OR}" fill-opacity=".12" stroke="{OR}" stroke-width="2.5"/>
<text x="65" y="146" text-anchor="middle">4 cm</text><text x="240" y="146" text-anchor="middle">8 cm</text><text x="18" y="100">2.5</text><text x="160" y="70">5 cm</text><text x="85" y="94">3</text><text x="272" y="66">6 cm</text><text x="60" y="22" font-weight="700" fill="{GR}">scale factor × 2</text>''',
     'A small triangle and a similar triangle twice as big', 'Each side of the big triangle is twice the matching side of the small one. The angles are equal.'),
 p('<b>Thales\' idea (Basic Proportionality Theorem).</b> Cut a triangle with a line parallel to its base. The small triangle on top is similar to the whole triangle, so the cut divides both slanting sides in the <b>same ratio</b>: AD/DB = AE/EC.'),
 p('<b>Measuring something tall without climbing it.</b> At the same moment, the sun\'s rays hit you and a tree at the same angle, so your body-and-shadow triangle is similar to the tree-and-shadow triangle.'),
 fig(340, 160, f'''<path d="M10 140h320" stroke="currentColor"/><path d="M60 140v-40" stroke="{BL}" stroke-width="5"/><path d="M60 100L110 140" stroke="{OR}" stroke-dasharray="5 4" stroke-width="2"/><path d="M60 140h50" stroke="currentColor" stroke-width="4" stroke-opacity=".4"/>
<path d="M190 140v-120" stroke="{GR}" stroke-width="8"/><circle cx="190" cy="28" r="22" fill="{GR}" fill-opacity=".35"/><path d="M190 20L330 140" stroke="{OR}" stroke-dasharray="5 4" stroke-width="2"/><path d="M190 140h140" stroke="currentColor" stroke-width="4" stroke-opacity=".4"/>
<text x="30" y="124">1.5 m</text><text x="85" y="156" text-anchor="middle">1 m</text><text x="150" y="80">?</text><text x="260" y="156" text-anchor="middle">8 m</text>''',
     'A person and a tree with their shadows forming similar triangles', 'height/shadow is equal for both: ?/8 = 1.5/1, so the tree is 12 m tall.'))

M['coordinate-geometry'] = sec('Understand it step by step',
 p('The <b>distance formula is just Pythagoras</b>. Join the two points, then draw a horizontal and a vertical line to make a right triangle. Its legs are the differences in x and in y.'),
 fig(320, 220, f'''<g stroke="currentColor" stroke-opacity=".15">{''.join(f'<path d="M{20 + i * 28} 10v196M20 {10 + i * 28}h280"/>' for i in range(11))}</g><path d="M20 206h280M20 10v196" stroke="currentColor" stroke-opacity=".5"/>
<circle cx="76" cy="178" r="5" fill="{BL}"/><circle cx="188" cy="38" r="5" fill="{OR}"/><path d="M76 178L188 178L188 38Z" fill="none" stroke="{GR}" stroke-width="2" stroke-dasharray="5 4"/><path d="M76 178L188 38" stroke="{PK}" stroke-width="3"/>
<text x="40" y="196" fill="{BL}" font-weight="700">A(2, 1)</text><text x="196" y="36" fill="{OR}" font-weight="700">B(6, 6)</text><text x="120" y="196">x₂ − x₁ = 4</text><text x="194" y="116">y₂ − y₁ = 5</text><text x="70" y="104" fill="{PK}" font-weight="700">AB</text>''',
     'Two points on a grid joined by a line, with a right triangle drawn under it', 'AB = √(4² + 5²) = √41. The formula always works this way.'),
 p('<b>Section formula as a weighted average.</b> A point dividing AB in ratio m : n is "m parts from A and n parts from B". Its coordinates lean towards B as m grows. When m = n = 1 it is exactly halfway: the midpoint formula.'),
 fig(340, 70, f'''<path d="M20 35h300" stroke="currentColor" stroke-width="3"/><circle cx="20" cy="35" r="6" fill="{BL}"/><circle cx="320" cy="35" r="6" fill="{OR}"/><circle cx="140" cy="35" r="7" fill="{PK}"/>
<text x="14" y="62" font-weight="700">A</text><text x="314" y="62" font-weight="700">B</text><text x="134" y="62" font-weight="700" fill="{PK}">P</text><text x="80" y="25" text-anchor="middle">m = 2 parts</text><text x="230" y="25" text-anchor="middle">n = 3 parts</text>''',
     'A segment AB divided at P in the ratio 2 to 3', 'P divides AB in the ratio 2 : 3 (2 parts from A, 3 parts from B).'))

M['trigonometry'] = sec('Understand it step by step',
 p('Imagine a ladder leaning on a wall. If you know the angle it makes with the ground, the <b>shape</b> of the triangle is fixed, whatever the ladder\'s length. So the ratios of its sides depend only on the angle. Those ratios have names: sine, cosine and tangent.'),
 '<div class="fbox"><b>Memory trick: SOH CAH TOA</b><br><b>S</b>in = <b>O</b>pposite / <b>H</b>ypotenuse · <b>C</b>os = <b>A</b>djacent / <b>H</b>ypotenuse · <b>T</b>an = <b>O</b>pposite / <b>A</b>djacent</div>',
 p('<b>Build the sine table in 10 seconds.</b> Write 0, 1, 2, 3, 4 under 0°, 30°, 45°, 60°, 90°. Divide each by 4 and take the square root: √(0/4) = 0, √(1/4) = 1/2, √(2/4) = 1/√2, √(3/4) = √3/2, √(4/4) = 1. Those are the sine values. Cosine is the same list backwards.'),
 '<table><tr><th>Angle</th><th>0°</th><th>30°</th><th>45°</th><th>60°</th><th>90°</th></tr><tr><td>Write</td><td>0</td><td>1</td><td>2</td><td>3</td><td>4</td></tr><tr><td>√(n/4) = sin</td><td>0</td><td>1/2</td><td>1/√2</td><td>√3/2</td><td>1</td></tr><tr><td>cos (reverse)</td><td>1</td><td>√3/2</td><td>1/√2</td><td>1/2</td><td>0</td></tr></table>',
 p('<b>Where does sin²A + cos²A = 1 come from?</b> In a right triangle with hypotenuse 1, the opposite side is sin A and the adjacent is cos A. Pythagoras says opposite² + adjacent² = hypotenuse², which is sin²A + cos²A = 1. Divide this identity by cos²A or sin²A to get the other two.'),
 fig(300, 170, f'''<path d="M30 150L230 150L230 40Z" fill="{BL}" fill-opacity=".1" stroke="currentColor" stroke-width="2.5"/><path d="M216 150v-14h14" fill="none" stroke="currentColor"/><text x="110" y="88" fill="{PK}" font-weight="700" transform="rotate(-29 120 90)">1</text><text x="236" y="100" fill="{OR}" font-weight="700">sin A</text><text x="110" y="168" fill="{GR}" font-weight="700">cos A</text><text x="64" y="144">A</text>''',
     'Right triangle with hypotenuse 1, sides sin A and cos A', 'With hypotenuse 1: (sin A)² + (cos A)² = 1².'))

M['applications-of-trigonometry'] = sec('Understand it step by step',
 p('Every heights-and-distances question is a right triangle in disguise. The ground is one side, the height is the other, and your line of sight is the hypotenuse.'),
 fig(340, 190, f'''<path d="M10 170h320" stroke="currentColor"/><rect x="250" y="30" width="34" height="140" fill="{BL}" fill-opacity=".25" stroke="{BL}"/><circle cx="60" cy="160" r="8" fill="{OR}"/><path d="M60 168v-0" />
<path d="M60 160L267 30" stroke="{PK}" stroke-width="2.5"/><path d="M60 160H250" stroke="currentColor" stroke-dasharray="5 4"/><path d="M100 160A40 40 0 0 0 94 139" fill="none" stroke="{PK}" stroke-width="2"/><text x="104" y="152" fill="{PK}" font-weight="700">θ</text>
<text x="150" y="186">distance d</text><text x="292" y="104">height h</text><text x="120" y="80" fill="{PK}">line of sight</text>''',
     'Observer looking up at the top of a tower at angle theta', 'Angle of elevation θ: tan θ = h / d, so h = d × tan θ.'),
 p('<b>Elevation or depression?</b> Looking <b>up</b> from the horizontal is elevation. Looking <b>down</b> from the horizontal is depression. Because the two horizontal lines are parallel, the angle of depression from the top equals the angle of elevation from the bottom (alternate angles).'),
 fig(340, 170, f'''<path d="M60 30H320M60 160H320" stroke="currentColor" stroke-dasharray="5 4"/><path d="M60 30v130" stroke="{BL}" stroke-width="6"/><path d="M60 30L300 160" stroke="{PK}" stroke-width="2.5"/><circle cx="300" cy="160" r="7" fill="{OR}"/>
<path d="M110 30A50 50 0 0 1 104 54" fill="none" stroke="{GR}" stroke-width="2"/><text x="116" y="50" fill="{GR}" font-weight="700">depression</text><path d="M250 160A50 50 0 0 1 256 135" fill="none" stroke="{GR}" stroke-width="2"/><text x="170" y="150" fill="{GR}" font-weight="700">elevation</text><text x="12" y="34">top</text><text x="280" y="184">boat</text>''',
     'Angles of depression from a lighthouse and elevation from a boat are equal', 'The two green angles are equal.'),
 p('<b>Steps that always work:</b> (1) draw the picture and mark the right angle; (2) label the known side and the unknown; (3) pick tan if the hypotenuse is not involved, sin or cos if it is; (4) use tan 30° = 1/√3, tan 45° = 1, tan 60° = √3.'))

M['circles'] = sec('Understand it step by step',
 p('A line and a circle can meet in three ways. A line that <b>misses</b> the circle, a <b>secant</b> that cuts it at two points, and a <b>tangent</b> that just touches it at one point, like a bicycle wheel touching the road.'),
 fig(340, 160, f'''<circle cx="170" cy="80" r="55" fill="none" stroke="currentColor" stroke-width="2.5"/><circle cx="170" cy="80" r="3"/><path d="M20 14H320" stroke="{BL}" stroke-width="2.5"/><path d="M20 60L320 110" stroke="{OR}" stroke-width="2.5"/><path d="M20 135H320" stroke="{GR}" stroke-width="2.5"/><circle cx="170" cy="135" r="5" fill="{GR}"/>
<text x="24" y="10" fill="{BL}" font-weight="700">misses</text><text x="24" y="54" fill="{OR}" font-weight="700">secant: 2 points</text><text x="24" y="154" fill="{GR}" font-weight="700">tangent: 1 point</text><path d="M170 80V135" stroke="currentColor" stroke-dasharray="4 3"/><path d="M170 121h14v14" fill="none" stroke="currentColor"/>''',
     'A circle with a line that misses it, a secant and a tangent', 'The radius to the point of contact is at 90° to the tangent.'),
 p('<b>Why are the two tangents from a point equal?</b> Join the centre O to the external point P and to the two touching points A and B. Triangles OAP and OBP both have a right angle, share the side OP, and have OA = OB (radii). So they are congruent (RHS), and PA = PB.'),
 p('<b>Everyday use:</b> a belt over two pulleys, or a road that just touches a circular park, follows tangent lines.'))

M['areas-related-to-circles'] = sec('Understand it step by step',
 p('Think of a round pizza. A <b>sector</b> is one slice: the region between two radii. The crust on that slice is the <b>arc</b>. If the slice angle is θ, the slice is θ/360 of the whole pizza, so its area and its crust are θ/360 of the whole area and the whole circumference.'),
 fig(340, 180, f'''<circle cx="100" cy="90" r="75" fill="{OR}" fill-opacity=".08" stroke="currentColor" stroke-width="2"/><path d="M100 90L175 90A75 75 0 0 0 137.5 25Z" fill="{OR}" fill-opacity=".45" stroke="{OR}" stroke-width="2"/><path d="M175 90A75 75 0 0 0 137.5 25" fill="none" stroke="{PK}" stroke-width="5"/>
<text x="125" y="80" font-weight="700">θ</text><text x="182" y="56" fill="{PK}" font-weight="700">arc</text>
<circle cx="270" cy="90" r="60" fill="none" stroke="currentColor" stroke-width="2"/><path d="M228 48A60 60 0 0 1 312 48Z" fill="{BL}" fill-opacity=".45" stroke="{BL}" stroke-width="2"/><path d="M270 90L228 48M270 90L312 48" stroke="currentColor" stroke-dasharray="4 3"/><text x="244" y="40" font-weight="700" fill="{BL}">segment</text>''',
     'A sector with its arc, and a segment of a circle', 'Left: a sector (slice) and its arc. Right: a segment, the part between a chord and the arc = sector minus triangle.'),
 '<table><tr><th>What you want</th><th>Whole circle</th><th>Part for angle θ</th></tr><tr><td>Length around</td><td>2πr</td><td>(θ/360) × 2πr</td></tr><tr><td>Area</td><td>πr²</td><td>(θ/360) × πr²</td></tr></table>',
 p('<b>Clock hands</b> are sectors that grow with time. The minute hand sweeps 360° in 60 minutes, which is 6° per minute. In 20 minutes it sweeps 120°, one third of the circle.'))

M['surface-areas-and-volumes'] = sec('Understand it step by step',
 p('<b>Curved surface area of a cylinder:</b> peel the label off a tin can and flatten it. You get a rectangle whose width is the can\'s height h and whose length is the distance around the can, 2πr. So the curved area is 2πr × h.'),
 fig(340, 160, f'''<ellipse cx="70" cy="30" rx="45" ry="12" fill="{BL}" fill-opacity=".2" stroke="{BL}" stroke-width="2"/><path d="M25 30v100M115 30v100" stroke="{BL}" stroke-width="2"/><path d="M25 130A45 12 0 0 0 115 130" fill="none" stroke="{BL}" stroke-width="2"/><text x="122" y="84">h</text>
<path d="M140 80h30" stroke="currentColor" stroke-width="2"/><path d="M164 74l8 6-8 6" fill="none" stroke="currentColor" stroke-width="2"/>
<rect x="185" y="30" width="140" height="100" fill="{BL}" fill-opacity=".2" stroke="{BL}" stroke-width="2"/><text x="255" y="148" text-anchor="middle">2πr</text><text x="332" y="84">h</text>''',
     'A cylinder unrolled into a rectangle', 'Unrolled label: area = length × width = 2πr × h.'),
 p('<b>Combined solids.</b> Split the solid into shapes you know. For <b>volume</b>, add the pieces. For <b>surface area</b>, add only the outside surfaces: the flat circle where a cone sits on a hemisphere is hidden inside, so it is not counted.'),
 fig(300, 190, f'''<path d="M90 100L150 10L210 100" fill="{OR}" fill-opacity=".25" stroke="{OR}" stroke-width="2.5"/><path d="M90 100A60 60 0 0 0 210 100" fill="{GR}" fill-opacity=".25" stroke="{GR}" stroke-width="2.5"/><path d="M90 100H210" stroke="currentColor" stroke-dasharray="5 4"/><path d="M150 10V100" stroke="currentColor" stroke-dasharray="3 3"/>
<text x="156" y="60">h</text><text x="160" y="96">r</text><text x="216" y="56" fill="{OR}" font-weight="700">cone</text><text x="216" y="150" fill="{GR}" font-weight="700">hemisphere</text><text x="40" y="104" font-size="11">hidden face</text>''',
     'A cone sitting on a hemisphere', 'Volume = (1/3)πr²h + (2/3)πr³. Surface area = πrl + 2πr² (the joining circle is not counted).'),
 p('<b>Check your units.</b> Lengths are in cm, areas in cm² and volumes in cm³. If the answer to a volume question is in cm², something has gone wrong.'))

M['statistics'] = sec('Understand it step by step',
 p('When data is grouped into classes (like marks 10–20, 20–30), we lose the exact values. So we use a fair guess: treat every value in a class as if it were the <b>middle of the class</b>, the class mark. Then mean = Σfx / Σf, just like an ordinary average with each class mark counted f times.'),
 fig(340, 190, ''.join(f'<rect x="{30 + i * 58}" y="{160 - v * 10}" width="56" height="{v * 10}" fill="{OR if i == 2 else BL}" fill-opacity="{.75 if i == 2 else .3}" stroke="{OR if i == 2 else BL}"/><text x="{58 + i * 58}" y="{154 - v * 10}" text-anchor="middle" font-weight="700">{v}</text><text x="{30 + i * 58}" y="178" font-size="11">{i * 10}</text>' for i, v in enumerate([5, 8, 13, 9, 4])) + '<text x="320" y="178" font-size="11">50</text><path d="M28 160h292" stroke="currentColor"/>',
     'Histogram with the tallest bar for the class 20 to 30', 'The tallest bar (20–30) is the modal class. Mode = 20 + [(13 − 8)/(26 − 8 − 9)] × 10 ≈ 25.6.'),
 p('<b>Mode formula in words:</b> start at the lower edge of the tallest bar, then move right by a fraction of the class width. The fraction depends on how much taller the modal bar is than its left neighbour compared with its right neighbour.'),
 p('<b>Median:</b> line everyone up in order and pick the middle person. With grouped data, add up frequencies (cumulative frequency) until you pass n/2. That class holds the middle person, and the formula estimates exactly where inside it.'))

M['probability'] = sec('Understand it step by step',
 p('Probability is a number from 0 to 1 that says <b>how likely</b> something is. 0 means it cannot happen, 1 means it is certain, and 1/2 means an even chance, like a coin landing heads.'),
 fig(380, 80, f'''<defs><linearGradient id="pg" x1="0" x2="1"><stop offset="0" stop-color="{PK}"/><stop offset=".5" stop-color="#fab005"/><stop offset="1" stop-color="{GR}"/></linearGradient></defs><rect x="40" y="20" width="300" height="16" rx="8" fill="url(#pg)"/>
<g text-anchor="middle" font-size="12">{''.join(f'<path d="M{40 + x * 300} 36v8" stroke="currentColor"/><text x="{40 + x * 300}" y="58">{t}</text><text x="{40 + x * 300}" y="74" font-weight="700">{v}</text>' for x, t, v in [(0, 'impossible', '0'), (.25, 'unlikely', '1/4'), (.5, 'even chance', '1/2'), (.75, 'likely', '3/4'), (1, 'certain', '1')])}</g>''',
     'Probability scale from 0 impossible to 1 certain', 'Every probability sits somewhere on this line.'),
 p('<b>Two dice:</b> draw a 6 × 6 grid. Every cell is one equally likely outcome, so there are 36. To find P(sum = 7), count the cells where the two numbers add to 7: there are 6, so P = 6/36 = 1/6.'),
 fig(250, 250, '<g text-anchor="middle" font-size="12">' + ''.join(f'<text x="{52 + c * 32}" y="22" font-weight="700">{c + 1}</text>' for c in range(6)) + ''.join(f'<text x="20" y="{50 + r * 32}" font-weight="700">{r + 1}</text>' for r in range(6)) +
     ''.join(f'<rect x="{36 + c * 32}" y="{30 + r * 32}" width="32" height="32" fill="{GR if r + c + 2 == 7 else "none"}" fill-opacity=".35" stroke="currentColor" stroke-opacity=".3"/><text x="{52 + c * 32}" y="{50 + r * 32}">{r + c + 2}</text>' for r in range(6) for c in range(6)) + '</g>',
     '6 by 6 grid of sums of two dice with sum 7 highlighted', 'The sums of two dice. The 6 green cells make 7, the most likely sum.'),
 p('<b>The complement trick:</b> sometimes it is easier to count what you do <i>not</i> want. P(at least one head in 2 tosses) = 1 − P(no heads) = 1 − 1/4 = 3/4.'))
