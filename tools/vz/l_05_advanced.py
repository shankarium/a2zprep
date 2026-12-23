from kit import *
PME, PEM, PMH, POP = 'physics-mechanics/', 'physics-electricity-magnetism/', 'physics-matter-heat-waves/', 'physics-optics-modern-electronics/'
C1, C2, O1, O2, CI = 'chemistry-physical-1/', 'chemistry-physical-2/', 'chemistry-organic-1/', 'chemistry-organic-2/', 'chemistry-inorganic/'
MA, MC, MG, MT = 'maths-algebra/', 'maths-calculus/', 'maths-coordinate-geometry-vectors-3d/', 'maths-trigonometry-statistics-probability/'
JM, JP, GM, CU = 'iit-jam-mathematics/', 'iit-jam-physics/', 'gate-engineering-mathematics/gate-maths-', 'cuet-pg-mathematics-scqp19/cuet-pg-maths-'
BC, BH, BR_, BW, BD = 'biology-structure-cell/', 'biology-plant-human-physiology/', 'biology-reproduction-genetics-evolution/', 'biology-human-welfare-biotech-ecology/', 'biology-diversity/'
sin, cos, pi, exp = math.sin, math.cos, math.pi, math.exp

# ------------------------------------------------ PHYSICS
lesson(PME + 'kinematics-motion-in-a-straight-line', 'Motion in a Straight Line',
 G(0, 6, 0, 30, 't (s)', 'x (m)').c(lambda t: 4 * t, 0, BL, x1=6).lab(4.6, 12, 'steady speed', 0, BL).c(lambda t: .8 * t * t, 1, OR).lab(4.1, 23, 'speeding up', 1, OR).ln(4, 12.8, 5.4, 21.8, 2, RD, 3, None).lab(5.2, 27.4, 'slope = velocity', 2, RD).go('Position graph: read the slope', ['A straight line means steady speed.', 'A curve going up means the body is speeding up.', 'The steepness, or slope, at any point is the velocity.']),
 G(0, 5, 0, 24, 't (s)', 'v (m/s)').c(lambda t: 4 + 4 * t, 0, BL, x1=4).area(lambda t: 4 + 4 * t, 0, 4, 1, GR).lab(2.2, 5, 'area = distance', 1, GR).lab(1.6, 17, 'slope = acceleration', 2, RD).go('Velocity graph: read the area', ['Now draw velocity against time.', 'The area under the line is the distance. Here 4 and 20 average to 12, times 4 seconds: 48 metres.', 'And its slope is the acceleration.']),
 formula('Three equations', 'v = u + at', [('s', 'ut + ½at²', 's is u t plus half a t squared.'), ('v²', 'u² + 2as', 'v squared is u squared plus 2 a s.'), ('sₙ', 'u + a(2n − 1)/2', 'And this is the distance in the nth second.')], 'For steady acceleration, v is u plus a t.', note='Use only when a is constant'),
 quiz('Area under a velocity–time graph gives:', ['acceleration', 'displacement', 'force', 'speed'], 1, 'Velocity times time is displacement.'),
 remember('x–t slope = velocity', 'v–t slope = acceleration', 'v–t area = displacement', 'a–t area = change in velocity'))

lesson(PME + 'motion-in-a-plane-and-projectile-motion', 'Projectile Motion',
 G(0, 10.6, 0, 3.4, 'range', 'height').c(lambda x: x * (1 - x / 10) * 1.2, 0, BL, x1=10).pt(5, 3, 1, 'top: vertical speed = 0', RD, 0, -8, 'middle').ln(1, 1.08, 2.6, 1.08, 2, GR, 3, None, True).ln(5, 3, 6.6, 3, 2, GR, 3, None, True).ln(8.4, 1.6, 10, 1.6, 2, GR, 3, None, True).lab(3, .5, 'sideways speed never changes', 2, GR, 12.5, mw=170).go('Two motions at once', ['Throw a ball. It goes along a parabola.', 'At the top, its up and down speed is zero for a moment.', 'But the sideways speed stays the same all the way, because nothing pushes it sideways.']),
 G(0, 11, 0, 5.4, 'range', 'height').c(lambda x: x * (1 - x / 10) * math.tan(pi / 4), 0, BL, x1=10).lab(5, 1.7, '45°: farthest', 0, BL).c(lambda x: x * (1 - x / 8.66) * math.tan(pi / 6), 1, GR, x1=8.66).lab(1.7, .35, '30°', 1, GR).c(lambda x: x * (1 - x / 8.66) * math.tan(pi / 3), 1, OR, x1=8.66).lab(4.3, 4.2, '60°', 1, OR).go('Which angle goes farthest?', ['At 45 degrees the ball goes farthest.', 'At 30 and 60 degrees it lands at the same place. Any two angles that add to 90 have the same range.']),
 formula('Formulas', 'R = u² sin 2θ / g', [('H', 'u² sin²θ / 2g', 'The greatest height.'), ('T', '2u sin θ / g', 'The time of flight.')], 'The range is u squared sin 2 theta by g.'),
 quiz('Two balls are thrown at 25° and 65° with equal speed. Their ranges are:', ['equal', '25° is more', '65° is more', 'cannot say'], 0, '25 and 65 add to 90, so the ranges are equal.'),
 remember('Horizontal: steady', 'Vertical: free fall', 'Max range at 45°', 'θ and 90° − θ: same range'))

lesson(PME + 'units-dimensions-and-errors', 'Units and Dimensions',
 formula('Every quantity is built from M, L, T', 'Force = mass × acceleration', [('mass', 'M', 'Mass gives M.'), ('accel.', 'L T⁻²', 'Acceleration is length over time squared: L T minus 2.'), ('Force', 'M L T⁻²', 'So force is M L T minus 2.')], 'Break force into basic pieces.'),
 board('Check a formula in 10 seconds', ('Is v² = u² + 2as possible?', 'Is v squared equals u squared plus 2 a s possible?'), [('v² → L²T⁻²', 'v squared is L squared T minus 2.'), ('as → LT⁻² × L = L²T⁻²', 'a times s is also L squared T minus 2.'), ('Both match ✓', 'All terms match, so it can be right.')]),
 raw('Accurate or precise?', ['Precise means the shots are close together.', 'Accurate means they are near the centre.', 'The best is both.'],
  [(0, ''.join(C(66, 80, r, 'none', RD, 2.5) for r in (46, 30, 14)) + ''.join(C(x, y, 5, BL) for x, y in ((92, 52), (97, 60), (88, 60), (95, 48))) + tx(66, 146, 'precise only', 14, BL)), (1, ''.join(C(180, 80, r, 'none', RD, 2.5) for r in (46, 30, 14)) + ''.join(C(x, y, 5, OR) for x, y in ((170, 62), (198, 84), (176, 98), (164, 84))) + tx(180, 146, 'accurate only', 14, OR)), (2, ''.join(C(294, 80, r, 'none', RD, 2.5) for r in (46, 30, 14)) + ''.join(C(x, y, 5, GR) for x, y in ((290, 78), (298, 82), (296, 74), (290, 86))) + tx(294, 146, 'both', 14, GR))], 166),
 quiz('Dimensions of energy are:', ['MLT⁻²', 'ML²T⁻²', 'ML²T⁻³', 'MLT⁻¹'], 1, 'Force times distance: M L squared T minus 2.'),
 remember('Force MLT⁻², Energy ML²T⁻²', 'Power ML²T⁻³', 'Product: add percentage errors', 'Power n: error × n'))

lesson(PME + 'centre-of-mass-and-rotational-motion', 'Rotational Motion',
 versus('Straight line and spin: twins', ('➡️', 'Straight'), ('🔄', 'Spin'), [('mass m', 'moment of inertia I', 'Mass becomes moment of inertia.'), ('force F = ma', 'torque τ = Iα', 'Force becomes torque.'), ('momentum p = mv', 'L = Iω', 'Momentum becomes angular momentum.'), ('½mv²', '½Iω²', 'Half m v squared becomes half I omega squared.')]),
 raw('Why a skater spins faster', ['With arms open, mass is far from the axis. I is large.', 'She pulls her arms in. I becomes small.', 'I times omega must stay the same, so she spins faster.'],
  [(0, C(90, 40, 14, OR) + R(80, 56, 20, 60, BL, 6) + L(80, 66, 30, 66, OR, 7) + L(100, 66, 150, 66, OR, 7) + tx(90, 140, 'I large, slow', 15, BL)), (1, C(260, 40, 14, OR) + R(250, 56, 20, 60, PK, 6) + L(250, 62, 254, 90, OR, 7) + L(270, 62, 266, 90, OR, 7) + tx(260, 140, 'I small', 15, PK)), (2, P('M226 44A40 14 0 1 0 294 44', GR, 4) + tx(260, 164, 'fast!', 17, GR) + tx(180, 194, 'I₁ω₁ = I₂ω₂', 20, INK))], 212),
 bars('Moment of inertia: same M and R', [('Ring', 100, 'MR²', 'A ring has all its mass at the edge: M R squared.'), ('Disc', 50, '½MR²', 'A disc: half.'), ('Solid sphere', 40, '⅖MR²', 'A solid sphere: two fifths.')], note='Rolling down a slope, the sphere wins'),
 quiz('Which reaches the bottom of a slope first when rolling?', ['Ring', 'Disc', 'Solid sphere', 'All together'], 2, 'The smaller the moment of inertia, the faster it rolls.'),
 remember('τ = r × F = Iα', 'No torque → L stays the same', 'Parallel axis: I = Icm + Md²'))

lesson(PMH + 'oscillations-simple-harmonic-motion', 'Simple Harmonic Motion',
 raw('A swing between two ends', ['A block on a spring. Pull it and leave it.', 'At the ends it stops for a moment. The pull back is the most there.', 'In the middle it is the fastest, and there is no pull.'],
  [(0, R(10, 40, 12, 70, BR, 0) + L(10, 112, 350, 112, INK, 3) + f'<g><animateTransform attributeName="transform" type="translate" values="-70 0;70 0;-70 0" keyTimes="0;.5;1" calcMode="spline" keySplines=".37 0 .63 1;.37 0 .63 1" dur="2.4s" repeatCount="indefinite"/>' + R(158, 70, 44, 40, BL, 6) + '</g>' + L(180, 60, 180, 118, MU, 2, '5 4')), (1, tx(88, 136, 'end: speed 0', 13, RD) + tx(272, 136, 'end: speed 0', 13, RD) + tx(180, 34, 'force points to the middle', 13, MU)), (2, tx(180, 158, 'middle: fastest', 15, GR))], 176),
 G(0, 2, -1.4, 1.4, 't', 'x').c(lambda t: cos(2 * pi * t), 0, BL).c(lambda t: -sin(2 * pi * t), 1, OR, 2.5).lab(.32, 1.18, 'position', 0, BL).lab(.75, 1.22, 'velocity', 1, OR).go('Position is a cosine', ['The position goes up and down like a cosine curve.', 'The velocity is a quarter cycle ahead. When one is at the end, the other is zero.']),
 formula('Time period', 'T = 2π √(m/k)', [('Pendulum', 'T = 2π √(l/g)', 'For a pendulum, 2 pi root l by g. The mass does not matter.'), ('Energy', '½kA²: total, constant', 'The total energy is half k A squared.'), ('v max', 'ωA in the middle', 'The top speed is omega A.')], 'For a spring, T is 2 pi root m by k.'),
 quiz('If a pendulum’s length becomes 4 times, T becomes:', ['4 times', '2 times', 'half', 'the same'], 1, 'T goes with the root of length, so 2 times.'),
 remember('a = −ω²x', 'Ends: a max, v zero', 'Middle: v max, a zero', 'Pendulum: mass does not matter'), also=[JP + 'oscillations-waves-and-optics'])

lesson(PMH + 'fluids-pressure-buoyancy-and-flow', 'Fluids',
 raw('Pressure grows with depth', ['Make three holes in a can of water.', 'The lowest jet goes with the most force, because the pressure is the most there.', 'Pressure is h rho g. It depends on depth, not on the shape of the can.'],
  [(0, R(30, 12, 80, 80, mix(BL, .5), 4, INK, 3) + R(20, 92, 90, 90, mix(BR, .6), 0) + L(10, 182, 350, 182, INK, 3)),
   (1, ''.join(P('M110 ' + n(12 + d) + ''.join(f'L{n(110 + x)} {n(12 + d + x * x / (4 * d))}' for x in range(6, int(2 * math.sqrt(d * (170 - d))) + 1, 6)), c, 4) for d, c in ((20, TE), (45, BL), (70, PU)))), (2, tx(276, 40, 'P = hρg', 24, INK) + tx(276, 72, 'deeper = more', 14, MU))], 196),
 raw('Why a ship floats', ['A body in water pushes some water aside.', 'The water pushes back up, with a force equal to the weight of that water.', 'If the push equals the weight, it floats.'],
  [(0, R(0, 100, 360, 90, mix(BL, .5), 0) + em(180, 82, '🚢', 70)), (1, arr(130, 176, 130, 116, GR, 6) + tx(78, 150, 'push up', 14, GR)), (2, arr(230, 60, 230, 150, RD, 6) + tx(278, 80, 'weight', 14, RD) + tx(180, 210, 'push up = weight → floats', 16, INK))], 226),
 raw('Fast flow, low pressure', ['Water moves faster in the narrow part. A 1 v 1 equals A 2 v 2.', 'Where it is faster, the pressure is lower. This is Bernoulli.', 'An aeroplane wing uses it: fast air above, slow air below.'],
  [(0, f'<path d="M10 30H120L160 60H200L240 30H350V120H240L200 90H160L120 120H10Z" fill="{mix(BL, .5)}" stroke="{BL}" stroke-width="3"/>' + ''.join(move('M14 75H346', 3, 5, BL, i * .5) for i in range(6))), (1, tx(180, 44, 'fast: low P', 13, RD) + tx(60, 140, 'slow: high P', 13, GR) + tx(300, 140, 'slow: high P', 13, GR)), (2, tx(180, 172, 'P + ½ρv² + ρgh = constant', 17, INK))], 190),
 quiz('Two boats moving side by side get pulled together because the water between them has:', ['low speed', 'low pressure', 'high pressure', 'no pressure'], 1, 'Water between them is faster, so the pressure falls.'),
 remember('P = hρg', 'Pascal: pressure spreads equally', 'Archimedes: push = weight of fluid', 'A₁v₁ = A₂v₂'))

lesson(PMH + 'thermodynamics', 'Thermodynamics',
 raw('First law: money in the bank', ['Heat you give is like money put in the bank.', 'Some is used for work done by the gas.', 'The rest stays as internal energy. Q equals delta U plus W.'],
  [(0, arr(20, 90, 110, 90, RD, 8) + tx(60, 66, 'heat Q', 16, RD) + R(116, 40, 130, 100, mix(YE, .5), 14, OR, 4)), (1, arr(250, 70, 340, 70, GR, 7) + tx(300, 46, 'work W', 15, GR)), (2, tx(181, 90, 'stays: ΔU', 17, INK) + tx(180, 170, 'Q = ΔU + W', 24, INK))], 194),
 G(.6, 5, 0, 5, 'V', 'P').c(lambda v: 4 / v, 0, BL, x0=1, x1=4).lab(3.6, 1.9, 'isothermal', 0, BL).c(lambda v: 4 / v ** 1.67, 1, RD, x0=1, x1=4).lab(1.75, .7, 'adiabatic: steeper', 1, RD, 12).area(lambda v: 4 / v, 1, 4, 2, GR).lab(2.4, 3.6, 'area = work', 2, GR).go('Work is the area', ['Let a gas expand at a fixed temperature. The curve is isothermal.', 'If no heat enters, it cools, and the curve falls faster. This is adiabatic.', 'The area under the curve is the work done.']),
 raw('A heat engine', ['Heat comes from a hot source.', 'Some becomes work.', 'The rest must go to a cold sink. No engine can be 100% efficient.'],
  [(0, R(110, 8, 140, 34, RD, 8) + tx(180, 25, 'hot source T₁', 14, WH) + arr(180, 44, 180, 72, RD, 6) + C(180, 100, 28, YE, OR, 4) + tx(180, 100, 'engine', 12.5, INK)), (1, arr(210, 100, 286, 100, GR, 6) + tx(316, 100, 'work', 15, GR)), (2, arr(180, 130, 180, 156, BL, 6) + R(110, 158, 140, 34, BL, 8) + tx(180, 175, 'cold sink T₂', 14, WH) + tx(180, 214, 'η = 1 − T₂/T₁ (kelvin)', 17, INK))], 230),
 quiz('An engine works between 600 K and 300 K. Its greatest efficiency is:', ['25%', '50%', '75%', '100%'], 1, '1 minus 300 by 600 is 50%.'),
 remember('Q = ΔU + W', 'Isothermal: T fixed, ΔU = 0', 'Adiabatic: Q = 0', 'Use kelvin'), also=[JP + 'kinetic-theory-and-thermodynamics', 'gate-mechanical-engineering/gate-me-thermodynamics'])

lesson(PEM + 'electric-charge-and-coulomb-s-law', 'Charge and Field',
 raw('Like push, unlike pull', ['Two plus charges push each other away.', 'A plus and a minus pull each other.', 'If the distance doubles, the force becomes one fourth.'],
  [(0, C(130, 40, 18, RD) + tx(130, 40, '+', 22, WH) + C(230, 40, 18, RD) + tx(230, 40, '+', 22, WH) + arr(108, 40, 60, 40, INK, 4) + arr(252, 40, 300, 40, INK, 4)), (1, C(90, 104, 18, RD) + tx(90, 104, '+', 22, WH) + C(270, 104, 18, BL) + tx(270, 104, '−', 22, WH) + arr(112, 104, 164, 104, INK, 4) + arr(248, 104, 196, 104, INK, 4)), (2, tx(180, 156, 'F = k q₁q₂ / r²', 22, INK) + tx(180, 184, 'r × 2 → F ÷ 4', 16, OR))], 202),
 raw('Field lines', ['Lines come out of a plus charge.', 'They go into a minus charge.', 'Crowded lines mean a strong field. Lines never cross.'],
  [(0, ''.join(arr(100 + 18 * cos(a * pi / 4), 100 + 18 * sin(a * pi / 4), 100 + 62 * cos(a * pi / 4), 100 + 62 * sin(a * pi / 4), RD, 3) for a in range(8)) + C(100, 100, 18, RD) + tx(100, 100, '+', 22, WH)), (1, ''.join(arr(260 + 66 * cos(a * pi / 4), 100 + 66 * sin(a * pi / 4), 260 + 20 * cos(a * pi / 4), 100 + 20 * sin(a * pi / 4), BL, 3) for a in range(8)) + C(260, 100, 18, BL) + tx(260, 100, '−', 22, WH)), (2, tx(180, 190, 'E = kq/r²', 20, INK))], 208),
 quiz('Two charges are moved to 3 times the distance. The force becomes:', ['1/3', '1/6', '1/9', '9 times'], 2, 'Inverse square: one ninth.'),
 remember('F = kq₁q₂/r², k = 9 × 10⁹', 'Lines: + to −', 'Inside a conductor E = 0', 'Gauss: flux = q/ε₀'), also=[JP + 'electricity-and-magnetism'])

lesson(PEM + 'electric-potential-and-capacitance', 'Potential and Capacitors',
 raw('Potential is electric height', ['Water flows from a high tank to a low one.', 'Plus charge moves from high potential to low potential in the same way.', 'The difference in height is the voltage.'],
  [(0, R(30, 30, 90, 50, mix(BL, .4), 4, INK, 2.5) + R(230, 120, 90, 50, mix(BL, .4), 4, INK, 2.5) + P('M120 74C190 78 180 140 230 146', BL, 6) + move('M120 74C190 78 180 140 230 146', 1.5, 6, RD)), (1, tx(75, 55, 'high V', 16, WH) + tx(275, 145, 'low V', 16, WH)), (2, L(40, 90, 40, 168, OR, 3, '5 4') + tx(82, 134, 'voltage', 14, OR))], 190),
 raw('A capacitor stores charge', ['Two metal plates with a gap.', 'Bigger plates store more. A smaller gap stores more.', 'A slab of insulator between them increases it K times.'],
  [(0, R(120, 30, 12, 120, RD, 3) + R(228, 30, 12, 120, BL, 3) + ''.join(tx(108, 46 + i * 22, '+', 18, RD) + tx(254, 46 + i * 22, '−', 18, BL) for i in range(5))), (1, tx(180, 172, 'C = ε₀A / d', 20, INK) + arr(136, 90, 224, 90, MU, 2.5)), (2, R(140, 34, 80, 112, mix(GR, .5), 4) + tx(180, 90, 'K', 26, WH) + tx(180, 198, 'with slab: K times', 14, GR))], 214),
 versus('Capacitors: opposite of resistors', ('➖', 'Series'), ('🟰', 'Parallel'), [('1/C = 1/C₁ + 1/C₂', 'C = C₁ + C₂', 'In series one over C adds. In parallel C adds.'), ('same charge', 'same voltage', 'Series: same charge. Parallel: same voltage.')]),
 quiz('Two 4 μF capacitors in series give:', ['8 μF', '4 μF', '2 μF', '1 μF'], 2, 'Half of one: 2 microfarad.'),
 remember('V = kq/r', 'C = Q/V = ε₀A/d', 'Energy = ½CV²', 'Series: 1/C adds'))

lesson(PEM + 'electromagnetic-induction', 'Electromagnetic Induction',
 raw('Move a magnet, get a current', ['A magnet rests in a coil. No current.', 'Push it in. The needle moves. A changing field makes current.', 'Pull it out. The needle goes the other way.'],
  [(0, ''.join(f'<ellipse cx="{200 + i * 16}" cy="90" rx="12" ry="44" fill="none" stroke="{OR}" stroke-width="4"/>' for i in range(6)) + C(240, 176, 22, WH, INK, 3) + L(240, 176, 240, 160, RD, 3)), (1, f'<g><animateTransform attributeName="transform" type="translate" values="0 0;90 0;0 0" dur="2.6s" repeatCount="indefinite"/>' + R(30, 76, 46, 28, BL, 3) + R(76, 76, 46, 28, RD, 3) + tx(53, 90, 'S', 15, WH) + tx(99, 90, 'N', 15, WH) + '</g>' + tx(100, 150, 'changing flux → current', 14, GR)), (2, tx(100, 176, 'faster → more', 14, INK))], 206),
 formula('Faraday and Lenz', 'e = − N dΦ/dt', [('Φ', 'flux = B A cos θ', 'Flux is field times area.'), ('−', 'Lenz: it opposes the change', 'The minus sign is Lenz: the current fights the change.'), ('rod', 'e = B l v', 'For a moving rod, e is B l v.')], 'The voltage is the rate of change of flux.'),
 quiz('A magnet’s north pole comes near a loop. The near face of the loop becomes:', ['north', 'south', 'neutral', 'depends on speed'], 0, 'It becomes north, to push the magnet away. That is Lenz’s law.'),
 remember('Change in flux makes voltage', 'Lenz: opposes the change', 'Self induction: L, energy ½LI²'))

lesson(PEM + 'alternating-current-and-transformers', 'AC and Transformers',
 G(0, 2, -1.5, 1.5, 't', 'V').c(lambda t: sin(2 * pi * t), 0, BL).ln(0, .707, 2, .707, 1, RD, 2.5).lab(1.62, 1.1, 'rms = 0.707 peak', 1, RD).go('AC goes up and down', ['In India the voltage changes direction 100 times a second. That is 50 hertz.', 'The 230 volts at home is the r m s value. The peak is about 325 volts.']),
 raw('Transformer: turns decide', ['Two coils on one iron core. There is no wire joining them.', 'More turns on the second coil: voltage goes up. Step-up.', 'But current goes down. Power stays the same.'],
  [(0, R(90, 30, 180, 130, 'none', 6, '#7a859c', 18) + ''.join(L(74, 56 + i * 22, 108, 60 + i * 22, OR, 5) for i in range(4)) + tx(40, 94, 'N₁ = 4', 14, OR)), (1, ''.join(L(252, 46 + i * 12, 288, 49 + i * 12, BL, 5) for i in range(9)) + tx(322, 94, 'N₂ = 9', 14, BL)), (2, tx(180, 92, 'V₂/V₁ = N₂/N₁', 15, INK) + tx(180, 116, 'V₁I₁ = V₂I₂', 15, GR))], 186),
 flow('Why power travels at high voltage', [('🏭', 'Power station: step up', 'to lakhs of volts', 'At the power station the voltage is raised.'), ('🗼', 'Long lines: small current', 'less heat lost (I²R)', 'So the current is small, and less heat is lost in the wires.'), ('🏠', 'Near home: step down', 'to 230 V', 'Near your home it is brought down to 230 volts.')]),
 quiz('A transformer works on:', ['only DC', 'only AC', 'both', 'neither'], 1, 'It needs a changing field, so only AC.'),
 remember('Vrms = V₀/√2', 'V₂/V₁ = N₂/N₁', 'Step up V → step down I', 'Resonance: XL = XC'), also=['electrical-basics-power-company-exams/power-company-basics-transformers'])

lesson(PEM + 'electromagnetic-waves', 'Electromagnetic Waves',
 raw('One family, different sizes', ['All these are light. Only the wavelength changes.', 'Radio waves are the longest, then microwaves and infrared.', 'In the middle is the small part we can see.', 'Then ultraviolet, X rays and gamma rays, the shortest and strongest.'],
  [(0, P('M10 60' + ''.join(f'L{x} {n(60 - 26 * sin((x / 340) ** 2.4 * 60))}' for x in range(12, 350, 1)), PU, 2.5)), (1, ''.join(R(10 + i * 49, 104, 47, 44, c, 5) + tx(33 + i * 49, 126, t, 12, WH, True, 'middle', 44) for i, (t, c) in enumerate((('Radio', BR), ('Micro', OR), ('Infrared', RD)))) + em(33, 170, '📻', 24) + em(82, 170, '🍲', 24) + em(131, 170, '📺', 24)), (2, R(157, 104, 47, 44, GR, 5) + tx(180, 126, 'Visible', 12, WH, True, 'middle', 44) + em(180, 170, '👁️', 24)), (3, ''.join(R(206 + i * 49, 104, 47, 44, c, 5) + tx(229 + i * 49, 126, t, 12, WH, True, 'middle', 44) for i, (t, c) in enumerate((('UV', PU), ('X-ray', BL), ('Gamma', INK)))) + em(229, 170, '😎', 24) + em(278, 170, '🦴', 24) + em(327, 170, '☢️', 24))], 196),
 quiz('Which has the highest frequency?', ['Radio', 'Infrared', 'X-rays', 'Gamma rays'], 3, 'Gamma rays have the shortest wavelength and the highest frequency.'),
 remember('All travel at 3 × 10⁸ m/s in vacuum', 'Short wavelength = high energy', 'TV remote: infrared', 'E and B are at right angles'))

lesson(POP + 'wave-optics', 'Wave Optics',
 raw('Two waves meet', ['If two crests meet, they add. It is bright.', 'If a crest meets a trough, they cancel. It is dark.'],
  [(0, P('M20 50' + ''.join(f'L{20 + i} {n(50 - 14 * sin(i / 12))}' for i in range(1, 140)), BL, 3) + P('M20 100' + ''.join(f'L{20 + i} {n(100 - 14 * sin(i / 12))}' for i in range(1, 140)), OR, 3) + tx(180, 75, '=', 22) + P('M200 75' + ''.join(f'L{200 + i} {n(75 - 28 * sin(i / 12))}' for i in range(1, 140)), GR, 4) + tx(270, 124, 'bright', 15, GR)), (1, P('M20 170' + ''.join(f'L{20 + i} {n(170 - 14 * sin(i / 12))}' for i in range(1, 140)), BL, 3) + P('M20 220' + ''.join(f'L{20 + i} {n(220 + 14 * sin(i / 12))}' for i in range(1, 140)), OR, 3) + tx(180, 195, '=', 22) + L(200, 195, 340, 195, INK, 4) + tx(270, 220, 'dark', 15, INK))], 244),
 raw('Young’s two slits', ['Light passes through two thin slits.', 'On the screen we see bright and dark bands of equal width.', 'The width is lambda D by d. Closer slits give wider bands.'],
  [(0, em(26, 100, '🔦', 30) + R(90, 20, 8, 60, INK, 0) + R(90, 90, 8, 20, INK, 0) + R(90, 120, 8, 60, INK, 0)), (1, ''.join(P(f'M98 {y}A{r} {r} 0 0 1 98 {y + .1}', OR, 1, draw=False) + f'<path d="{arc(98, y, r, -60, 60)}" fill="none" stroke="{OR}" stroke-width="1.5" opacity=".6"/>' for y in (85, 115) for r in (24, 48, 72, 96)) + ''.join(R(300, 16 + i * 19, 26, 10, YE, 0) for i in range(9)) + R(326, 10, 6, 180, INK, 0)), (2, tx(200, 214, 'β = λD/d', 22, INK))], 230),
 quiz('In Young’s experiment, if the slits are brought closer, the bands become:', ['wider', 'narrower', 'the same', 'disappear'], 0, 'Beta is lambda D by d. Smaller d, wider bands.'),
 remember('Bright: path difference nλ', 'Dark: (n + ½)λ', 'β = λD/d', 'Polarisation proves light is transverse'))

lesson(POP + 'dual-nature-of-radiation-and-matter', 'Photoelectric Effect',
 raw('Light knocks out electrons', ['Red light, even very bright, does nothing.', 'Violet light, even weak, throws out electrons at once.', 'So light comes in packets. The energy of a packet is h times frequency.'],
  [(0, R(200, 40, 14, 130, '#8a93a8', 3) + ''.join(arr(60, 60 + i * 14, 190, 60 + i * 14, RD, 3) for i in range(4)) + tx(110, 40, 'red: nothing', 14, RD)), (1, arr(60, 140, 190, 140, PU, 4) + tx(110, 162, 'violet: works', 14, PU) + ''.join(C(226, 138, 6, BL) + arr(236, 138 + a * .1, 300, 138 + a, BL, 3) for a in (-30, 0)) + tx(320, 124, 'e⁻', 17, BL)), (2, tx(180, 200, 'E = hν', 24, INK))], 222),
 G(0, 10, 0, 6, 'frequency', 'K max').c(lambda x: .8 * (x - 3.5), 0, BL, x0=3.5).pt(3.5, 0, 1, 'threshold ν₀', RD, 0, -12, 'middle').lab(7, 1.6, 'slope = h', 2, GR).go('Einstein’s straight line', ['Plot the energy of electrons against frequency. It is a straight line.', 'Below the threshold frequency nothing comes out.', 'The slope is Planck’s constant, the same for every metal.']),
 quiz('If the brightness is doubled at the same frequency, the maximum energy of electrons:', ['doubles', 'halves', 'stays the same', 'is zero'], 2, 'Brightness gives more electrons, not more energy to each.'),
 remember('hν = φ + Kmax', 'Brightness → number of electrons', 'Frequency → their energy', 'de Broglie: λ = h/mv'), also=[JP + 'modern-physics'])

lesson(POP + 'atoms-and-nuclei', 'Atoms and Nuclei',
 raw('An electron jumps', ['In Bohr’s atom, electrons live only on fixed steps.', 'When one falls to a lower step, it gives out light.', 'The energy of step n is minus 13.6 by n squared electron volts.'],
  [(0, ''.join(L(40, y, 230, y, INK, 3) + tx(26, y, f'{i}', 15, MU) for i, y in ((1, 170), (2, 84), (3, 50), (4, 34)))), (1, arr(110, 50, 110, 80, GR, 4) + arr(170, 84, 170, 164, PU, 4) + C(110, 50, 7, BL) + P('M176 124q8 -10 16 0t16 0t16 0t16 0', PU, 3) + tx(270, 124, 'light', 15, PU)), (2, tx(292, 40, 'Eₙ = −13.6/n² eV', 15, INK))], 194),
 G(0, 5, 0, 105, 'half-lives', '% left').c(lambda t: 100 * .5 ** t, 0, BL).pt(1, 50, 1, '50%', RD).pt(2, 25, 2, '25%', RD).pt(3, 12.5, 2, '12.5%', RD).go('Half, half, half again', ['A radioactive sample falls like this.', 'After one half-life, half is left.', 'After two, a quarter. After three, one eighth.']),
 versus('Fission and fusion', ('💥', 'Fission'), ('☀️', 'Fusion'), [('a heavy nucleus splits', 'light nuclei join', 'Fission: a heavy nucleus splits. Fusion: light ones join.'), ('atom bomb, reactor', 'sun, hydrogen bomb', 'A reactor uses fission. The sun uses fusion.')]),
 quiz('After 4 half-lives, how much is left?', ['1/4', '1/8', '1/16', '1/32'], 2, 'Half of half of half of half: one sixteenth.'),
 remember('E = mc²', 'Alpha: −2 in Z, −4 in A', 'Beta minus: +1 in Z', 'Lyman: UV, Balmer: visible'))

lesson(POP + 'semiconductor-electronics', 'Semiconductors and Diode',
 raw('Three kinds of gap', ['In a metal, the bands touch. Electrons move freely.', 'In an insulator the gap is huge.', 'In a semiconductor the gap is small, about 1 electron volt. A little heat is enough.'],
  [(0, R(20, 40, 90, 44, mix(BL, .5), 4) + R(20, 72, 90, 60, mix(OR, .5), 4) + tx(65, 156, 'Metal', 15)), (1, R(135, 20, 90, 34, mix(BL, .5), 4) + R(135, 104, 90, 34, mix(OR, .5), 4) + arr(180, 100, 180, 60, RD, 3) + tx(180, 156, 'Insulator', 15)), (2, R(250, 34, 90, 40, mix(BL, .5), 4) + R(250, 92, 90, 40, mix(OR, .5), 4) + arr(295, 90, 295, 78, GR, 3, 6) + tx(295, 156, 'Semiconductor', 14))], 176),
 raw('A diode is a one-way gate', ['Join a p side and an n side.', 'Plus to p: the gate opens and current flows. Forward bias.', 'Plus to n: the gate shuts. Reverse bias.'],
  [(0, R(110, 20, 70, 50, mix(RD, .5), 4) + tx(145, 45, 'p', 22, WH) + R(180, 20, 70, 50, mix(BL, .4), 4) + tx(215, 45, 'n', 22, WH)), (1, tx(62, 106, '+ to p', 15, GR) + arr(110, 106, 250, 106, GR, 6) + tx(300, 106, 'flows ✓', 15, GR)), (2, tx(62, 146, '+ to n', 15, RD) + L(110, 146, 250, 146, RD, 6, '10 8') + tx(300, 146, 'blocked ✗', 15, RD))], 170),
 cards('Logic gates', [('🟰', 'AND', '1 only if both are 1', 'AND gives 1 only if both are 1.'), ('➕', 'OR', '1 if any is 1', 'OR gives 1 if any one is 1.'), ('🔄', 'NOT', 'turns it over', 'NOT turns 0 to 1.'), ('🧰', 'NAND, NOR', 'can make every gate', 'NAND and NOR can make every other gate.')]),
 quiz('Which gate gives 0 only when both inputs are 1?', ['AND', 'OR', 'NAND', 'NOR'], 2, 'NAND is AND turned over.'),
 remember('n-type: phosphorus (5), p-type: boron (3)', 'Forward: p to plus', 'Rectifier: AC → DC', 'Zener: voltage regulator'), also=[JP + 'solid-state-physics-devices-and-electronics', 'gate-electrical-engineering/gate-ee-analog-and-digital-electronics'])

lesson(PMH + 'kinetic-theory-of-gases', 'Kinetic Theory of Gases',
 raw('Pressure is a rain of hits', ['Gas molecules fly around and hit the walls.', 'Each hit gives a tiny push. All together it is pressure.', 'Heat the gas. They move faster and hit harder. The pressure rises.'],
  [(0, R(30, 20, 150, 140, WH, 6, INK, 4) + ''.join(f'<circle r="6" fill="{c}"><animateMotion dur="{d}s" repeatCount="indefinite" path="{p}"/></circle>' for c, d, p in ((BL, 2.4, 'M40 30L170 90L60 150L40 30'), (OR, 3, 'M170 30L40 100L150 150L170 30'), (GR, 2.7, 'M100 28L40 140L172 60L100 28'), (PU, 3.2, 'M170 150L90 28L38 80L170 150')))), (1, arr(186, 90, 230, 90, RD, 5) + tx(284, 90, 'pressure', 16, RD)), (2, em(105, 184, '🔥', 34) + tx(284, 130, 'PV = nRT', 20, INK))], 206),
 formula('Speed of molecules', 'v rms = √(3RT/M)', [('T', 'hotter → faster', 'Hotter gas, faster molecules.'), ('M', 'lighter → faster', 'Lighter molecules are faster. Hydrogen is the fastest.'), ('KE', '3/2 kT each', 'Each molecule has 3 by 2 k T of energy.')], 'The r m s speed is root of 3 R T by M.'),
 quiz('To double the rms speed, the kelvin temperature must become:', ['2 times', '3 times', '4 times', '√2 times'], 2, 'Speed goes with the root of T.'),
 remember('Boyle: PV fixed (T fixed)', 'Charles: V/T fixed (P fixed)', 'KE depends only on T'), also=[C1 + 'states-of-matter-gases-and-liquids'])

# ------------------------------------------------ CHEMISTRY
lesson(C1 + 'some-basic-concepts-mole-concept-and-stoichiometry', 'The Mole',
 raw('A mole is a packet', ['A dozen is 12. A mole is 6.022 times 10 to the 23.', 'One mole of water weighs 18 grams, just its molar mass.', 'One mole of any gas fills 22.4 litres at S T P.'],
  [(0, C(180, 90, 46, INK) + tx(180, 82, '1 mole', 17, WH) + tx(180, 104, '6.022 × 10²³', 12, WH)), (1, arr(130, 90, 88, 90, BL, 4) + tx(46, 78, '18 g', 18, BL) + tx(46, 102, 'of water', 13, MU)), (2, arr(230, 90, 268, 90, OR, 4) + tx(312, 78, '22.4 L', 18, OR) + tx(312, 102, 'of any gas', 13, MU))], 160),
 formula('Three ways to moles', 'moles = mass ÷ molar mass', [('gas', 'volume ÷ 22.4 L (STP)', 'For a gas at S T P, divide litres by 22.4.'), ('count', 'particles ÷ 6.022 × 10²³', 'From a count, divide by Avogadro’s number.'), ('solution', 'molarity × litres', 'For a solution, molarity times litres.')], 'Moles are mass over molar mass.'),
 board('The limiting reagent', ('2H₂ + O₂ → 2H₂O. Take 4 mol H₂ and 1 mol O₂.', '2 H 2 plus O 2 gives 2 H 2 O. We take 4 moles of hydrogen and 1 of oxygen.'), [('1 O₂ needs 2 H₂', '1 mole of oxygen needs 2 of hydrogen.'), ('H₂ left over = 2 mol', 'So 2 moles of hydrogen are left.'), ('O₂ is the limit → 2 mol H₂O', 'Oxygen runs out first. It decides: 2 moles of water.')]),
 quiz('Moles in 36 g of water:', ['1', '2', '3', '18'], 1, '36 over 18 is 2 moles.'),
 remember('Mass → mole → mole → mass', 'Smallest (moles ÷ coefficient) is the limit', 'Molarity changes with temperature, molality does not'))

lesson(C1 + 'chemical-bonding-and-molecular-structure', 'Chemical Bonding',
 versus('Give or share?', ('🎁', 'Ionic'), ('🤝', 'Covalent'), [('one gives, one takes', 'both share', 'In an ionic bond one gives an electron and one takes it. In a covalent bond they share.'), ('Na⁺ Cl⁻: metal + non-metal', 'H₂O, CH₄: non-metals', 'Sodium chloride is ionic. Water is covalent.'), ('conducts when melted', 'mostly does not', 'Ionic salts conduct when melted or in water.')]),
 raw('VSEPR: pairs keep away', ['Two pairs: a straight line, 180 degrees.', 'Three pairs: a triangle, 120.', 'Four pairs: a tetrahedron, 109 and a half.', 'A lone pair pushes more. So ammonia is 107, and water 104 and a half.'],
  [(0, L(26, 60, 94, 60, INK, 4) + C(60, 60, 14, RD) + C(26, 60, 10, BL) + C(94, 60, 10, BL) + tx(60, 100, '180° CO₂', 13.5)), (1, ''.join(L(180, 60, 180 + 36 * cos(a), 60 + 36 * sin(a), INK, 4) + C(180 + 36 * cos(a), 60 + 36 * sin(a), 10, GR) for a in (-pi / 2, pi / 6, 5 * pi / 6)) + C(180, 60, 14, RD) + tx(180, 110, '120° BF₃', 13.5)), (2, ''.join(L(300, 56, 300 + x, 56 + y, INK, 4) + C(300 + x, 56 + y, 10, OR) for x, y in ((0, -36), (-34, 18), (34, 18), (8, 34))) + C(300, 56, 14, RD) + tx(300, 116, '109.5° CH₄', 13.5)), (3, tx(100, 152, 'NH₃ 107°', 17, PU) + tx(260, 152, 'H₂O 104.5°', 17, PU) + tx(180, 178, 'lone pairs push more', 13, MU))], 196),
 formula('Find the hybridisation', 'count = σ bonds + lone pairs', [('2', 'sp: straight line', '2 is s p.'), ('3', 'sp²: triangle', '3 is s p 2.'), ('4', 'sp³: tetrahedron', '4 is s p 3.'), ('5, 6', 'sp³d, sp³d²', '5 and 6 are s p 3 d, and s p 3 d 2.')], 'Count sigma bonds and lone pairs on the central atom.'),
 quiz('Shape of NH₃ is:', ['trigonal planar', 'pyramidal', 'tetrahedral', 'linear'], 1, 'Three bonds and one lone pair give a pyramid.'),
 remember('σ + lone pairs → hybridisation', 'Lone pair shrinks the angle', 'Bond order up → bond shorter, stronger', 'O₂ is paramagnetic (MO theory)'))

lesson(C2 + 'chemical-equilibrium', 'Chemical Equilibrium',
 G(0, 10, 0, 10, 'time', 'rate').c(lambda t: 4 + 5 * exp(-t * .7), 0, BL).c(lambda t: 4 - 4 * exp(-t * .7), 1, OR).lab(2.4, 8, 'forward', 0, BL).lab(2.2, 1.6, 'backward', 1, OR).lab(7.4, 5.4, 'equal: equilibrium', 2, GR).go('A busy balance', ['The forward reaction is fast at first, then slows.', 'The backward reaction starts at zero and grows.', 'When the two rates are equal, nothing seems to change. But both still go on.']),
 raw('Le Chatelier: it fights back', ['Nitrogen plus hydrogen makes ammonia, and gives heat.', 'Raise the pressure: it moves to the side with fewer gas molecules. More ammonia.', 'Raise the temperature: it moves backward, to use up heat.', 'A catalyst only makes it reach sooner.'],
  [(0, R(20, 14, 320, 44, INK, 12) + tx(180, 36, 'N₂ + 3H₂ ⇌ 2NH₃ + heat', 18, WH)), (1, tx(116, 88, 'pressure ↑', 16, BL) + arr(196, 88, 300, 88, GR, 5)), (2, tx(116, 124, 'temperature ↑', 16, RD) + arr(300, 124, 196, 124, RD, 5)), (3, tx(116, 160, 'catalyst', 16, MU) + tx(250, 160, 'no shift', 16, MU))], 180),
 quiz('Adding a catalyst to a reaction at equilibrium:', ['shifts it forward', 'shifts it backward', 'does not shift it', 'raises K'], 2, 'It speeds both sides equally.'),
 remember('K = products / reactants', 'K changes only with temperature', 'Q < K: goes forward', 'Kp = Kc (RT)^Δn'))

lesson(C2 + 'chemical-kinetics', 'Chemical Kinetics',
 G(0, 10, 0, 10, 'reaction progress', 'energy', h=240).c(lambda x: 3 + 5 * exp(-((x - 4) / 1.5) ** 2) - 1.6 / (1 + exp(-2 * (x - 6))), 0, BL).c(lambda x: 3 + 2.8 * exp(-((x - 4) / 1.5) ** 2) - 1.6 / (1 + exp(-2 * (x - 6))), 2, GR, 3, dash='7 5').lab(1, 2, 'reactants', 0, BL).lab(8.6, .7, 'products', 0, BL).ln(4, 3, 4, 7.9, 1, RD, 3, '4 4').lab(5.3, 9, 'activation energy', 1, RD).lab(7.6, 5.2, 'with catalyst', 2, GR).go('Climb the hill first', ['Reactants must climb a hill to become products.', 'The height of the hill is the activation energy.', 'A catalyst gives a lower path. So more molecules can cross.']),
 G(0, 6, 0, 10.5, 'time', 'amount left').c(lambda t: max(0, 9 - 1.6 * t), 0, BL).lab(4.6, 3.6, 'zero order', 0, BL).c(lambda t: 9 * .5 ** t, 1, OR).lab(1.15, 2.4, 'first order', 1, OR).go('Order of a reaction', ['Zero order: a straight line. The rate never changes.', 'First order: a curve. The half-life is always the same.']),
 formula('First order', 'k = (2.303/t) log(a / a − x)', [('t½', '0.693 / k', 'The half-life is 0.693 by k.'), ('Arrhenius', 'k = A e^(−Ea/RT)', 'And k grows quickly with temperature.')], 'This is the first order equation.'),
 quiz('For a first-order reaction, half-life:', ['depends on the amount', 'is constant', 'doubles each time', 'is zero'], 1, 'It is 0.693 by k, so it is constant.'),
 remember('Catalyst lowers Ea, not ΔH', 't½ (first order) = 0.693/k', '10°C rise → rate about doubles'))

lesson(C1 + 'chemical-thermodynamics', 'Chemical Thermodynamics',
 raw('Will it happen by itself?', ['Two things decide: heat and disorder.', 'Giving out heat helps. Delta H is minus.', 'More disorder helps. Delta S is plus.', 'Join them: delta G is delta H minus T delta S. If delta G is minus, it happens.'],
  [(0, em(80, 40, '🔥', 40) + em(280, 40, '🎲', 40)), (1, tx(80, 88, 'ΔH −', 20, RD)), (2, tx(280, 88, 'ΔS +', 20, BL)), (3, R(60, 116, 240, 44, INK, 12) + tx(180, 138, 'ΔG = ΔH − TΔS', 21, WH) + tx(180, 184, 'ΔG < 0 → spontaneous', 17, GR))], 202),
 versus('Exothermic and endothermic', ('🔥', 'Exo'), ('🧊', 'Endo'), [('gives heat, ΔH −', 'takes heat, ΔH +', 'Exothermic gives heat. Endothermic takes it.'), ('burning, neutralisation', 'melting, photosynthesis', 'Burning is exo. Melting is endo.')], ca=RD, cb=BL),
 raw('Hess’s law: any road, same height', ['Going from C to C O 2 in one step gives 393 kilojoules.', 'Going through C O gives 110, and then 283.', '110 and 283 also make 393. The path does not matter.'],
  [(0, R(20, 20, 70, 40, INK, 8) + tx(55, 40, 'C', 18, WH) + R(270, 150, 76, 40, INK, 8) + tx(308, 170, 'CO₂', 18, WH) + arr(70, 64, 264, 176, BL, 4) + tx(120, 142, '−393', 16, BL)), (1, R(230, 20, 70, 40, OR, 8) + tx(265, 40, 'CO', 18, WH) + arr(94, 40, 226, 40, OR, 4) + tx(160, 22, '−110', 16, OR) + arr(274, 64, 304, 146, OR, 4) + tx(324, 104, '−283', 16, OR)), (2, tx(130, 190, '110 + 283 = 393 ✓', 16, GR))], 206),
 quiz('If ΔH is negative and ΔS is positive, the reaction is:', ['never spontaneous', 'always spontaneous', 'only at high T', 'only at low T'], 1, 'Both help, so delta G is always negative.'),
 remember('ΔG = ΔH − TΔS', 'ΔG° = −RT ln K = −nFE°', 'Hess: path does not matter'))

lesson(C2 + 'solutions-and-colligative-properties', 'Colligative Properties',
 raw('Count particles, not kinds', ['Pure water boils at 100 and freezes at 0.', 'Add salt. Its particles block the surface. It boils higher.', 'And freezes lower. That is why salt melts ice on roads.'],
  [(0, R(150, 20, 60, 160, WH, 30, INK, 3) + R(156, 90, 48, 84, RD, 20) + tx(260, 50, '100°C', 15, MU) + tx(260, 150, '0°C', 15, MU) + L(214, 50, 234, 50, MU, 2) + L(214, 150, 238, 150, MU, 2)), (1, arr(110, 50, 110, 24, RD, 5) + tx(62, 38, 'boils higher', 14, RD)), (2, arr(110, 150, 110, 178, BL, 5) + tx(58, 164, 'freezes lower', 14, BL))], 196),
 formula('Four properties', 'ΔTb = i Kb m', [('ΔTf', 'i Kf m', 'Freezing point falls by i K f m.'), ('π', 'i C R T', 'Osmotic pressure is i C R T.'), ('i', 'NaCl 2, CaCl₂ 3, glucose 1', 'i counts the particles: sodium chloride 2, glucose 1.')], 'Boiling point rises by i K b m.'),
 quiz('Which 0.1 m solution freezes at the lowest temperature?', ['Glucose', 'NaCl', 'CaCl₂', 'Urea'], 2, 'Calcium chloride gives 3 particles, the most.'),
 remember('Colligative = number of particles', 'Raoult: p = x p°', 'Reverse osmosis cleans sea water'))

lesson(O1 + 'general-organic-chemistry-nomenclature-isomerism-and-electronic-effects', 'Organic Chemistry Basics',
 raw('Naming in three steps', ['Find the longest carbon chain. Here 4: butane.', 'Number from the end nearer to the branch.', 'Name the branch: a methyl on carbon 2. So it is 2-methylbutane.'],
  [(0, ''.join(C(60 + i * 72, 90, 18, INK) + tx(60 + i * 72, 90, 'C', 17, WH) + (L(78 + i * 72, 90, 114 + i * 72, 90, INK, 4) if i < 3 else '') for i in range(4))), (1, ''.join(tx(60 + i * 72, 126, str(i + 1), 16, OR) for i in range(4))), (2, L(132, 72, 132, 52, RD, 4) + C(132, 36, 16, RD) + tx(132, 36, 'CH₃', 11, WH) + tx(180, 160, '2-methylbutane', 20, GR))], 180),
 bars('Which carbocation is stable?', [('Tertiary', 95, '3° most stable', 'Tertiary is the most stable. Three neighbours give electrons.'), ('Secondary', 65, '2°', 'Then secondary.'), ('Primary', 35, '1°', 'Then primary.'), ('Methyl', 18, 'least', 'Methyl is the least.')], note='Allyl and benzyl are extra stable: resonance'),
 cards('Isomers', [('🔗', 'Chain', 'different skeleton', 'Chain isomers have a different skeleton.'), ('📍', 'Position', 'group at another carbon', 'Position isomers: the group is on another carbon.'), ('🔀', 'Functional', 'alcohol and ether', 'Functional isomers: alcohol and ether.'), ('🪞', 'Optical', 'mirror images, chiral C', 'Optical isomers are mirror images. One carbon has 4 different groups.')]),
 quiz('Most stable carbocation:', ['CH₃⁺', 'CH₃CH₂⁺', '(CH₃)₂CH⁺', '(CH₃)₃C⁺'], 3, 'The tertiary one.'),
 remember('Longest chain → lowest number → name', '+I: alkyl, −I: halogen, NO₂', 'Stability: 3° > 2° > 1°', 'Chiral carbon: 4 different groups'))

lesson(O1 + 'haloalkanes-and-haloarenes', 'SN1 and SN2',
 raw('SN2: one push from behind', ['The new group comes from the back.', 'It enters as the old one leaves, in one step.', 'The molecule turns inside out, like an umbrella in the wind.'],
  [(0, C(60, 90, 16, BL) + tx(60, 90, 'OH', 13, WH) + arr(80, 90, 134, 90, BL, 4) + C(170, 90, 18, INK) + tx(170, 90, 'C', 17, WH) + L(188, 90, 228, 90, INK, 4) + C(246, 90, 17, OR) + tx(246, 90, 'Br', 14, WH)), (1, arr(266, 90, 316, 90, OR, 4) + tx(300, 70, 'leaves', 13, OR)), (2, ''.join(L(163, 90 + a * .4, 150, 90 + a, MU, 4) for a in (-46, 46)) + tx(180, 160, 'inversion ☂️', 17, GR))], 180),
 versus('Which path?', ('2️⃣', 'SN2'), ('1️⃣', 'SN1'), [('one step', 'two steps, carbocation', 'S N 2 is one step. S N 1 has a carbocation in between.'), ('1° best', '3° best', 'Primary likes S N 2. Tertiary likes S N 1.'), ('inversion', 'racemic mixture', 'S N 2 gives inversion. S N 1 gives a racemic mixture.'), ('rate = k[RX][Nu]', 'rate = k[RX]', 'S N 2 depends on both. S N 1 only on the halide.')]),
 quiz('Which reacts fastest by SN2?', ['CH₃Br', '(CH₃)₃CBr', '(CH₃)₂CHBr', 'C₆H₅Br'], 0, 'Methyl has the least crowd around the carbon.'),
 remember('SN2: 1° > 2° > 3°', 'SN1: 3° > 2° > 1°', 'Leaving group: I > Br > Cl > F'))

lesson(CI + 'coordination-compounds', 'Coordination Compounds',
 raw('Metal with guests', ['A metal ion sits in the centre.', 'Six ammonia guests each give a pair of electrons. These are ligands.', 'So the coordination number is 6, and the shape is an octahedron.'],
  [(0, C(140, 100, 24, PU) + tx(140, 100, 'Co³⁺', 13, WH)), (1, ''.join(L(140 + 24 * x / 60, 100 + 24 * y / 60, 140 + x, 100 + y, INK, 3) + C(140 + x, 100 + y, 17, BL) + tx(140 + x, 100 + y, 'NH₃', 10.5, WH) for x, y in ((0, -76), (0, 76), (-84, -14), (84, 14), (-56, 40), (56, -40)))), (2, tx(296, 80, '[Co(NH₃)₆]³⁺', 15, INK) + tx(296, 110, 'CN = 6', 18, GR))], 206),
 raw('Why they have colour', ['The guests split the d orbitals into two levels.', 'An electron takes light and jumps up.', 'The colour we see is what is left. Strong guests make a big gap.'],
  [(0, L(40, 100, 110, 100, INK, 4) + tx(75, 122, 'd orbitals', 13) + L(200, 50, 300, 50, OR, 5) + tx(320, 50, 'e', 15, OR) + L(200, 140, 300, 140, BL, 5) + tx(320, 140, 't₂', 15, BL) + L(114, 98, 196, 52, MU, 2, '4 4') + L(114, 102, 196, 138, MU, 2, '4 4')), (1, arr(250, 136, 250, 56, RD, 4) + C(250, 140, 7, INK) + tx(222, 96, 'Δ', 20, RD)), (2, tx(180, 178, 'CO, CN⁻ strong … Cl⁻, I⁻ weak', 14, INK))], 196),
 quiz('Coordination number of Fe in [Fe(C₂O₄)₃]³⁻ is:', ['3', '4', '6', '2'], 2, 'Oxalate gives two pairs, so 3 times 2 is 6.'),
 remember('Strong ligand → low spin', 'CN 4: tetrahedral or square planar', 'Chlorophyll: Mg, blood: Fe, B₁₂: Co'))

# ------------------------------------------------ MATHS
lesson(MA + 'quadratic-equations-roots-signs-and-location', 'Quadratic Equations',
 G(-4, 6, -6, 8).c(lambda x: x * x - 2 * x - 3, 0, BL).pt(-1, 0, 1, '−1', RD, -10, -12, 'end').pt(3, 0, 1, '3', RD, 10, -12).pt(1, -4, 2, 'vertex −b/2a', GR, 8, 12).go('The curve and its roots', ['x squared minus 2x minus 3 makes a cup.', 'Where it cuts the x axis are the roots: minus 1 and 3.', 'The bottom is at x equals minus b by 2a. Here, 1.']),
 G(-3, 9, -3, 7).c(lambda x: (x + .2) ** 2 - 2, 0, GR, x1=2.4).lab(-.2, 5.4, 'D > 0', 0, GR).c(lambda x: 1.2 * (x - 3.6) ** 2, 1, OR, x0=1.2, x1=6).lab(3.6, 5.4, 'D = 0', 1, OR).c(lambda x: 1.2 * (x - 7) ** 2 + 1.5, 2, RD, x0=5).lab(7, 6.4, 'D < 0', 2, RD).go('D tells you everything', ['If D is plus, the curve cuts the axis at two points: two real roots.', 'If D is zero, it just touches: equal roots.', 'If D is minus, it never touches: no real root.']),
 formula('Formulas', 'x = (−b ± √D) / 2a', [('D', 'b² − 4ac', 'D is b squared minus 4 a c.'), ('sum', '−b/a', 'The sum of roots is minus b by a.'), ('product', 'c/a', 'The product is c by a.')], 'This gives the roots.'),
 quiz('For x² − 5x + 6 = 0, sum and product of roots are:', ['5, 6', '−5, 6', '6, 5', '5, −6'], 0, 'Sum is 5, product is 6. The roots are 2 and 3.'),
 remember('D > 0 two, D = 0 equal, D < 0 none', 'Sum −b/a, product c/a', 'a > 0: cup, a < 0: cap'), also=['bank-quant-data-interpretation/quadratic-equations-and-quantity-comparison', 'cat-quant-dilr-varc-topic-notes/cat-algebra-equations-inequalities-functions-and-logarithms'])

lesson(MA + 'sequences-and-series-ap-gp-means-and-special-sums', 'AP and GP',
 raw('Stairs and jumps', ['In an A P you add the same step: 3, 5, 7, 9.', 'In a G P you multiply by the same number: 2, 4, 8, 16.'],
  [(0, ''.join(R(20 + i * 36, 150 - v * 10, 32, v * 10, BL, 4) + tx(36 + i * 36, 164, str(v), 15) for i, v in enumerate((3, 5, 7, 9))) + tx(92, 30, 'AP: + 2', 17, BL)), (1, ''.join(R(196 + i * 38, 150 - v * 7.5, 34, v * 7.5, OR, 4) + tx(213 + i * 38, 164, str(v), 15) for i, v in enumerate((2, 4, 8, 16))) + tx(240, 30, 'GP: × 2', 17, OR))], 184),
 raw('Why the sum of an AP is easy', ['Add 1 to 10. Pair the first and the last: 1 and 10 make 11.', '2 and 9 also make 11. There are 5 such pairs.', '5 times 11 is 55. Sum is n by 2 times first plus last.'],
  [(0, ''.join(C(28 + i * 34, 90, 14, BL) + tx(28 + i * 34, 90, str(i + 1), 14, WH) for i in range(10)) + P('M28 74Q180 -20 334 74', RD, 3)), (1, ''.join(P(f'M{28 + i * 34} 74Q180 {-20 + i * 20} {334 - i * 34} 74', RD, 2.5) for i in range(1, 5)) + tx(180, 124, 'each pair = 11', 15, RD)), (2, tx(180, 156, '5 × 11 = 55', 20, GR))], 176),
 formula('Formulas', 'AP: aₙ = a + (n − 1)d', [('Sₙ AP', 'n/2 [2a + (n − 1)d]', 'The sum of an A P.'), ('GP', 'aₙ = a rⁿ⁻¹', 'The nth term of a G P.'), ('S∞', 'a / (1 − r), |r| < 1', 'The endless sum of a G P, when r is less than 1.')], 'The nth term of an A P.'),
 quiz('1 + ½ + ¼ + ⅛ + … = ?', ['1.5', '2', '3', 'infinite'], 1, '1 over 1 minus half is 2.'),
 remember('AP: add d, GP: multiply r', 'AM ≥ GM ≥ HM', '1 + 2 + … + n = n(n + 1)/2'), also=['going-deeper/progressions'])

lesson(MA + 'permutations-and-combinations-counting-methods', 'Permutations and Combinations',
 raw('Multiply the choices', ['You have 3 shirts and 2 trousers.', 'Each shirt goes with 2 trousers.', '3 times 2 gives 6 dresses.'],
  [(0, ''.join(em(50, 36 + i * 56, '👕', 30) for i in range(3)) + em(180, 60, '👖', 30) + em(180, 124, '👖', 30)), (1, ''.join(L(72, 36 + i * 56, 160, y, c, 2.5) for i, c in enumerate((BL, OR, GR)) for y in (60, 124))), (2, tx(290, 92, '3 × 2 = 6', 21, GR))], 180),
 versus('Does order matter?', ('🏅', 'Permutation'), ('🧺', 'Combination'), [('order matters', 'order does not matter', 'Permutation: order matters. Combination: it does not.'), ('medals, seats, numbers', 'team, committee, handshake', 'Medals are permutation. A team is combination.'), ('nPr = n!/(n − r)!', 'nCr = nPr / r!', 'Divide by r factorial to remove the order.')]),
 board('Letters of a word', ('How many words from LEVEL?', 'How many arrangements can be made from the word LEVEL?'), [('5 letters: 5! = 120', '5 letters give 120.'), ('L twice, E twice', 'But L comes twice and E comes twice.'), ('120 ÷ (2 × 2) = 30', 'Divide by 2 and by 2. The answer is 30.')]),
 quiz('10 people shake hands once with each other. Handshakes?', ['90', '100', '45', '20'], 2, '10 C 2 is 45.'),
 remember('AND → multiply, OR → add', 'Order? P. No order? C.', 'Round table: (n − 1)!', 'Repeats: divide'), also=['cat-quant-dilr-varc-topic-notes/cat-modern-maths-permutations-combinations-probability-progressions-and-sets', 'gate-general-aptitude/gate-ga-counting-and-probability-basics', 'ca-foundation-quantitative-aptitude/permutations-combinations-sequences-and-basic-calculus'])

lesson(MA + 'matrices-and-determinants', 'Matrices and Determinants',
 raw('Row meets column', ['To multiply, take a row of the first and a column of the second.', '1 times 5 plus 2 times 7 is 19.', 'Rule: columns of the first must equal rows of the second.'],
  [(0, ''.join(tx(50 + (i % 2) * 40, 60 + (i // 2) * 44, v, 22) for i, v in enumerate('1234')) + P('M30 38H24V126H30M110 38H116V126H110', INK, 3) + ''.join(tx(160 + (i % 2) * 40, 60 + (i // 2) * 44, v, 22) for i, v in enumerate('5678')) + P('M140 38H134V126H140M220 38H226V126H220', INK, 3)), (1, R(34, 42, 74, 36, 'none', 8, RD, 3) + R(142, 42, 36, 82, 'none', 8, BL, 3) + tx(290, 62, '1×5 + 2×7', 16, INK) + tx(290, 90, '= 19', 22, GR)), (2, tx(180, 162, '(2 × 3)(3 × 4) → 2 × 4', 17, OR))], 182),
 raw('Determinant is an area', ['Take two arrows: 3, 1 and 1, 2.', 'They make a slanted box.', 'Its area is 3 times 2 minus 1 times 1, which is 5. That is the determinant.', 'If it is zero, the box is flat and there is no inverse.'],
  [(0, arr(60, 170, 180, 130, RD, 5) + arr(60, 170, 100, 90, BL, 5)), (1, poly([(60, 170), (180, 130), (220, 50), (100, 90)], mix(GR, .6), GR, 2) + arr(60, 170, 180, 130, RD, 5) + arr(60, 170, 100, 90, BL, 5)), (2, tx(294, 80, '3×2 − 1×1', 17, INK) + tx(294, 110, '= 5', 24, GR)), (3, tx(280, 156, 'det = 0 → no inverse', 13, RD))], 196),
 raw('Eigenvector: it does not turn', ['A matrix turns most arrows.', 'But some arrows only get longer or shorter. These are eigenvectors.', 'How much they stretch is the eigenvalue.'],
  [(0, arr(60, 150, 100, 70, MU, 4) + arr(60, 150, 150, 90, MU, 4) + tx(130, 60, 'turned', 14, MU)), (1, arr(200, 150, 250, 100, GR, 5) + arr(200, 150, 310, 40, GR, 3)), (2, tx(180, 184, 'A v = λ v', 22, INK))], 202),
 quiz('Sum of the eigenvalues of a matrix is its:', ['determinant', 'trace', 'rank', 'inverse'], 1, 'The sum is the trace. The product is the determinant.'),
 remember('AB ≠ BA', '(AB)⁻¹ = B⁻¹A⁻¹', 'Sum λ = trace, product λ = det', 'det(kA) = kⁿ det A'), also=[GM + 'linear-algebra', JM + 'linear-algebra', CU + 'vector-spaces-and-matrices'])

lesson(MA + 'complex-numbers-polar-form-roots-of-unity-and-loci', 'Complex Numbers',
 raw('A number on a map', ['3 plus 4 i is a point: 3 steps right and 4 up.', 'Its distance from zero is 5. That is the modulus.', 'Its angle is the argument.'],
  [(0, arr(40, 180, 300, 180, INK, 3) + arr(60, 200, 60, 16, INK, 3) + tx(310, 194, 'real', 12, MU) + tx(90, 18, 'imaginary', 12, MU) + C(168, 36, 7, RD) + L(168, 180, 168, 40, MU, 2, '5 5') + L(60, 36, 164, 36, MU, 2, '5 5') + tx(206, 36, '3 + 4i', 17, RD)), (1, L(60, 180, 166, 40, BL, 4) + tx(98, 96, '5', 20, BL)), (2, P(arc(60, 180, 40, 0, 53), GR, 4) + tx(116, 160, 'θ', 18, GR))], 212),
 raw('Multiply by i = turn 90°', ['Take the point 1.', 'Multiply by i. It turns a quarter circle.', 'Again: it is minus 1. So i squared is minus 1.', 'Four turns bring it back. i to the 4 is 1.'],
  [(0, C(180, 104, 72, 'none', LINE, 3) + arr(180, 104, 246, 104, BL, 5) + tx(272, 104, '1', 18, BL)), (1, arr(180, 104, 180, 38, OR, 5) + tx(180, 18, 'i', 20, OR)), (2, arr(180, 104, 114, 104, RD, 5) + tx(84, 104, '−1', 18, RD)), (3, arr(180, 104, 180, 170, GR, 5) + tx(180, 192, '−i', 18, GR))], 208),
 quiz('i⁵⁰ = ?', ['1', '−1', 'i', '−i'], 1, '50 leaves remainder 2 when divided by 4, so i squared, minus 1.'),
 remember('|a + ib| = √(a² + b²)', 'Multiply: moduli multiply, angles add', 'i⁴ = 1', '1 + ω + ω² = 0'), also=[GM + 'complex-variables', CU + 'complex-analysis'])

lesson(MA + 'sets-relations-and-functions-types-and-counting', 'Sets and Functions',
 raw('A function is a rule with no confusion', ['Each input has exactly one arrow going out.', 'Two inputs may reach the same output. That is fine.', 'But one input cannot have two outputs.'],
  [(0, C(80, 90, 60, mix(BL, .8), BL, 3) + C(250, 90, 60, mix(OR, .8), OR, 3) + ''.join(tx(70, 56 + i * 34, v, 17) for i, v in enumerate('123')) + ''.join(tx(260, 56 + i * 34, v, 17) for i, v in enumerate('abc')) + arr(84, 56, 246, 56, GR, 3)), (1, arr(84, 90, 246, 90, GR, 3) + arr(84, 124, 246, 94, GR, 3) + tx(166, 172, 'function ✓', 16, GR)), (2, tx(166, 196, 'two arrows from 1 ✗', 15, RD))], 214),
 versus('One-one and onto', ('1️⃣', 'One-one'), ('🎯', 'Onto'), [('different in → different out', 'every output is used', 'One-one: different inputs give different outputs. Onto: every output is hit.'), ('x³ ✓, x² ✗', 'range = codomain', 'x cubed is one-one on real numbers. x squared is not.')]),
 formula('Counting', 'functions from m to n = nᵐ', [('subsets', '2ⁿ', 'A set of n has 2 to the n subsets.'), ('relations', '2^(mn)', 'Relations from A to B: 2 to the m n.')], 'Functions from m elements to n elements: n to the power m.'),
 quiz('How many functions from {1, 2, 3} to {a, b}?', ['6', '8', '9', '5'], 1, '2 to the power 3 is 8.'),
 remember('One input, one output', 'Inverse needs one-one and onto', 'Subsets: 2ⁿ'))

lesson(MC + 'limits', 'Limits and Continuity',
 G(-1, 4, -1, 6).c(lambda x: x + 2, 0, BL).raw(1, C(0, 0, 0)).pt(2, 4, 1, 'hole at 2', RD, 8, 14).ln(1, 3, 1.8, 3.8, 2, OR, 4, None, True).ln(3, 5, 2.2, 4.2, 2, GR, 4, None, True).lab(1.2, 5.2, 'limit = 4', 2, INK, 16).go('Walk to the point, do not step on it', ['x squared minus 4 over x minus 2. It is the line x plus 2.', 'But at x equals 2 there is a hole. It gives 0 by 0.', 'Come from the left, come from the right. Both go to 4. So the limit is 4.']),
 G(-7, 7, -.5, 1.4).c(lambda x: sin(x) / x if x else 1, 0, BL, x0=-7, x1=7).pt(0, 1, 1, 'sin x / x → 1', RD, 10, -6).go('A famous limit', ['Draw sine x over x.', 'At zero it goes to 1. This is used in half of all limit sums.']),
 versus('Break or no break', ('〰️', 'Continuous'), ('📐', 'Differentiable'), [('no gap: pen is not lifted', 'no corner: smooth', 'Continuous means no gap. Differentiable means no corner.'), ('|x| is continuous', '|x| has a corner at 0', 'Mod x has no gap, but it has a corner at zero.')]),
 quiz('lim (x→0) sin 3x / x = ?', ['0', '1', '3', '1/3'], 2, 'Sin 3x over 3x goes to 1, so the answer is 3.'),
 remember('Left limit = right limit', '0/0 → factor, or L’Hôpital', 'sin x/x → 1, (1 + 1/x)ˣ → e', 'Differentiable → continuous'), also=[MC + 'continuity-and-differentiability', JM + 'real-analysis-functions-of-one-variable'])

lesson(MC + 'differentiation-rules-and-methods', 'Differentiation',
 G(-.5, 4, -1, 9).c(lambda x: x * x, 0, BL, x0=0, x1=3).pt(2, 4, 1, 'x = 2', RD, 10, 12).ln(.8, -.8, 3.2, 8.8, 2, GR, 3.5, None).lab(1.1, 6.6, 'slope = 2x = 4', 2, GR, 15).go('A derivative is a slope', ['This is x squared.', 'Stand at x equals 2.', 'The touching line there has a slope of 4. The derivative of x squared is 2x, and at 2 it is 4.']),
 formula('Rules', 'd/dx xⁿ = n xⁿ⁻¹', [('uv', 'u′v + uv′', 'Product rule.'), ('u/v', '(u′v − uv′) / v²', 'Quotient rule.'), ('f(g)', 'f′(g) · g′: outside, then inside', 'Chain rule: outside first, then inside.')], 'Bring down the power and reduce it by one.'),
 board('Chain rule', ('y = sin(x²)', 'Differentiate sine of x squared.'), [('outside: cos(x²)', 'Outside: cos of x squared.'), ('inside: 2x', 'Inside: 2x.'), ('dy/dx = 2x cos(x²)', 'Multiply them.')]),
 quiz('Derivative of e^(3x):', ['e^(3x)', '3e^(3x)', 'e^(3x)/3', '3x e^(3x)'], 1, 'The inside gives a 3.'),
 remember('Derivative = slope = rate', 'sin → cos, cos → −sin', 'eˣ stays eˣ, ln x → 1/x'), also=[GM + 'calculus'])

lesson(MC + 'applications-of-derivatives-tangents-monotonicity-and-extrema', 'Maxima and Minima',
 G(-1.4, 4.4, -5, 5).c(lambda x: x ** 3 / 1.6 - 2.8 * x * x + 2.2 * x + 2, 0, BL).pt(.47, 2.48, 1, 'top: slope 0', RD, 0, -12, 'middle').pt(2.52, -.24 + (2.52 ** 3 / 1.6 - 2.8 * 2.52 ** 2 + 2.2 * 2.52 + 2) + .24, 1, 'bottom: slope 0', GR, 0, 18, 'middle').lab(-.7, 3.4, 'rises', 2, RD).lab(1.9, 1.6, 'falls', 2, OR).lab(4, 1.6, 'rises', 2, RD).go('Hills and valleys', ['Follow this curve like a road.', 'At the top of a hill and the bottom of a valley, the road is flat. The slope is zero.', 'Slope plus: going up. Slope minus: going down.']),
 board('The largest garden', ('40 m of fence for a rectangle. Largest area?', 'You have 40 metres of fence for a rectangular garden. What is the largest area?'), [('sides x and 20 − x', 'The sides are x and 20 minus x.'), ('A = 20x − x²', 'The area is 20x minus x squared.'), ('A′ = 20 − 2x = 0 → x = 10', 'Put the slope to zero. x is 10.'), ('Square: 100 m²', 'It is a square of 100 square metres.')]),
 quiz('f′(x) = 0 and f″(x) < 0 at a point. It is a:', ['minimum', 'maximum', 'corner', 'root'], 1, 'Second derivative minus means a hill top.'),
 remember('f′ = 0 → possible turning point', 'f″ < 0 max, f″ > 0 min', 'f′ > 0 rising, f′ < 0 falling', 'Check the end points too'), also=[JM + 'functions-of-two-or-three-variables', CU + 'functions-of-one-and-two-variables'])

lesson(MC + 'definite-integration-and-area', 'Integration',
 G(0, 4.4, 0, 9).c(lambda x: .5 * x * x + 1, 0, BL, x1=3.9).raw(1, ''.join(R(34 + 312 * (.5 * i + .5) / 4.4, 204 - 192 * (.5 * (.5 * i + .5) ** 2 + 1) / 9, 312 * .5 / 4.4 - 1.5, 192 * (.5 * (.5 * i + .5) ** 2 + 1) / 9, mix(OR, .4), 0, OR, 1) for i in range(6))).area(lambda x: .5 * x * x + 1, .5, 3.5, 2, GR).lab(1.6, 6.6, 'thin strips → exact area', 2, GR).go('Area by thin strips', ['We want the area under this curve.', 'Fill it with thin strips and add them.', 'Make the strips thinner and thinner. The sum becomes the exact area. This is the integral.']),
 formula('Integration undoes differentiation', '∫ xⁿ dx = xⁿ⁺¹ / (n + 1) + C', [('∫1/x', 'ln |x| + C', 'One by x gives log x.'), ('∫eˣ', 'eˣ + C', 'e to the x stays.'), ('∫uv', 'u∫v − ∫(u′∫v)', 'For a product, use by parts. Order: I L A T E.')], 'Raise the power by one and divide.'),
 board('Area under a curve', ('Area under y = x² from 0 to 3', 'Find the area under x squared from 0 to 3.'), [('∫ x² dx = x³/3', 'The integral is x cubed by 3.'), ('27/3 − 0 = 9', 'Put 3, then 0, and subtract. The area is 9.')]),
 quiz('∫ from −2 to 2 of x³ dx = ?', ['8', '4', '0', '16'], 2, 'x cubed is odd, so the two sides cancel.'),
 remember('Integral = area', 'Do not forget + C', 'Odd function, −a to a: zero', '∫₀ᵃ f(x) = ∫₀ᵃ f(a − x)'), also=[MC + 'indefinite-integration', JM + 'integral-calculus', CU + 'integral-calculus'])

lesson(MC + 'differential-equations-forming-and-solving', 'Differential Equations',
 G(0, 5, 0, 10, 't', 'y').c(lambda t: .6 * exp(.6 * t), 0, GR).c(lambda t: 9 * exp(-.7 * t), 1, RD).lab(3.4, 8, 'growth: y′ = ky', 0, GR, 13).lab(1.6, 5.6, 'decay: y′ = −ky', 1, RD, 13).go('When change depends on size', ['The more people, the faster it grows. y dash is k y. The answer is an exponential.', 'With a minus sign it falls, like a hot cup cooling.']),
 flow('Choose the method', [('✂️', 'Can you separate x and y?', 'variable separable', 'If you can separate x and y, do it and integrate both sides.'), ('⚖️', 'Same degree everywhere?', 'homogeneous: put y = vx', 'If all terms have the same degree, put y equal to v x.'), ('📏', 'y′ + P y = Q?', 'linear: multiply by e^∫P dx', 'If it is linear, multiply by the integrating factor.')]),
 formula('Second order: look at the roots', 'ay″ + by′ + cy = 0', [('real m₁, m₂', 'y = C₁e^(m₁x) + C₂e^(m₂x)', 'Two real roots.'), ('equal m', 'y = (C₁ + C₂x)e^(mx)', 'Equal roots.'), ('α ± iβ', 'y = e^(αx)(C₁cos βx + C₂sin βx)', 'Complex roots give waves.')], 'Put y equal to e to the m x and solve the quadratic.'),
 quiz('Order and degree of (y″)³ + y′ = 0:', ['2, 3', '3, 2', '2, 1', '1, 3'], 0, 'The highest derivative is second order, and its power is 3.'),
 remember('Order: highest derivative', 'Degree: its power', 'Linear: IF = e^∫P dx', 'Complex roots → sine and cosine'), also=[GM + 'ordinary-differential-equations', JM + 'differential-equations-jam', CU + 'differential-equations'])

lesson(MG + 'points-and-straight-lines', 'Straight Lines',
 G(-1, 6, -1, 6).c(lambda x: .5 * x + 1, 0, BL).pt(0, 1, 1, 'c = 1', RD, 8, 14).ln(2, 2, 4, 2, 2, OR, 3, None).ln(4, 2, 4, 3, 2, GR, 3, None).lab(3, 1.5, 'run 2', 2, OR).lab(4.7, 2.5, 'rise 1', 2, GR).go('y = mx + c', ['A line has a slope and a start.', 'It cuts the y axis at c. Here 1.', 'For every 2 steps right it goes 1 up. So the slope m is half.']),
 versus('Parallel and perpendicular', ('⏸️', 'Parallel'), ('➕', 'Perpendicular'), [('m₁ = m₂', 'm₁ × m₂ = −1', 'Parallel lines have equal slopes. Perpendicular slopes multiply to minus 1.'), ('2 and 2', '2 and −½', 'For example 2 and 2, or 2 and minus half.')]),
 formula('Formulas', 'd = √((x₂ − x₁)² + (y₂ − y₁)²)', [('line', 'y − y₁ = m(x − x₁)', 'A line through a point.'), ('far?', '|ax₁ + by₁ + c| / √(a² + b²)', 'The distance of a point from a line.')], 'Distance is just Pythagoras.'),
 quiz('Slope of a line perpendicular to y = 3x + 2:', ['3', '−3', '1/3', '−1/3'], 3, 'Turn it over and change the sign.'),
 remember('m = rise ÷ run', 'Parallel: equal slopes', 'Perpendicular: product −1'), also=['going-deeper/coordinate-geometry-basics', 'ssc-cgl-advanced-maths-tier-2/polygons-quadrilaterals-and-coordinate-geometry-for-ssc'])

lesson(MG + 'conic-sections-parabola-ellipse-and-hyperbola', 'Conic Sections',
 raw('Cut a cone', ['Cut a cone straight across: a circle.', 'Tilt the cut a little: an ellipse.', 'Cut along the side: a parabola.', 'Cut steeply: a hyperbola.'],
  [(0, poly([(180, 16), (90, 180), (270, 180)], '#eef3ff', INK, 3) + f'<ellipse cx="180" cy="70" rx="30" ry="8" fill="{BL}" opacity=".7"/>' + tx(266, 70, 'circle', 15, BL)), (1, f'<ellipse cx="180" cy="112" rx="54" ry="13" fill="{OR}" opacity=".7" transform="rotate(-14 180 112)"/>' + tx(288, 104, 'ellipse', 15, OR)), (2, P('M128 178Q150 90 196 146L214 180', GR, 4) + tx(66, 150, 'parabola', 15, GR)), (3, L(236, 122, 236, 180, PU, 5) + tx(310, 150, 'hyperbola', 15, PU))], 200),
 formula('One number decides: e', 'e = distance to focus ÷ to directrix', [('e = 0', 'circle', 'e zero is a circle.'), ('e < 1', 'ellipse', 'Less than 1: ellipse.'), ('e = 1', 'parabola', 'Exactly 1: parabola.'), ('e > 1', 'hyperbola', 'More than 1: hyperbola.')], 'The eccentricity e tells which curve it is.'),
 raw('Parabola y² = 4ax', ['It opens to the right.', 'The focus is at a, 0. Rays that come straight go to the focus. A dish antenna uses this.', 'The chord through the focus is the latus rectum, 4a long.'],
  [(0, arr(60, 105, 340, 105, INK, 2) + P('M' + 'L'.join(f'{n(80 + t * t / 120)} {n(105 + t)}' for t in range(-96, 97, 4)), BL, 4)), (1, C(110, 105, 6, RD) + tx(122, 120, 'focus (a, 0)', 13, RD, a='start') + ''.join(L(340, 105 + d, 80 + d * d / 120, 105 + d, OR, 2) + L(80 + d * d / 120, 105 + d, 110, 105, OR, 2) for d in (-84, 84))), (2, L(110, 45, 110, 165, GR, 4) + tx(92, 70, '4a', 17, GR, a='end'))], 212),
 quiz('The curve with e = 0.6 is a:', ['circle', 'ellipse', 'parabola', 'hyperbola'], 1, 'Between 0 and 1: ellipse.'),
 remember('e: 0, <1, 1, >1', 'Ellipse: sum of distances = 2a', 'Hyperbola: difference = 2a', 'Latus rectum: 4a, or 2b²/a'))

lesson(MG + 'vector-algebra-products-and-applications', 'Vectors',
 raw('Add by tip to tail', ['Walk along a.', 'From its tip, walk along b.', 'The straight way from start to end is a plus b.'],
  [(0, arr(40, 150, 170, 120, BL, 5) + tx(104, 156, 'a', 20, BL)), (1, arr(170, 120, 250, 30, OR, 5) + tx(226, 88, 'b', 20, OR)), (2, arr(40, 150, 246, 30, GR, 5) + tx(120, 72, 'a + b', 20, GR))], 176),
 versus('Two ways to multiply', ('•', 'Dot'), ('✖️', 'Cross'), [('gives a number', 'gives a vector', 'Dot gives a number. Cross gives a vector.'), ('ab cos θ', 'ab sin θ', 'Dot uses cos, cross uses sin.'), ('zero if perpendicular', 'zero if parallel', 'Dot is zero at right angles. Cross is zero when parallel.'), ('work = F · s', 'area, torque', 'Dot gives work. Cross gives area and torque.')]),
 board('Quick use', ('a = (1, 2, 2), b = (2, −1, 0). Angle?', 'Find the angle between 1, 2, 2 and 2, minus 1, 0.'), [('a·b = 2 − 2 + 0 = 0', 'The dot product is 2 minus 2 plus 0, zero.'), ('So the angle is 90°', 'Zero means they are at right angles.')]),
 quiz('Area of a triangle with sides a and b (vectors):', ['a · b', '½ |a × b|', '|a × b|', '|a + b|'], 1, 'The cross product is the parallelogram; half of it is the triangle.'),
 remember('Dot = 0 ⇒ perpendicular', 'Cross = 0 ⇒ parallel', '[a b c] = volume; 0 ⇒ coplanar'), also=[MG + 'three-dimensional-geometry-lines-and-planes'])

lesson(MT + 'probability-conditional-bayes-and-binomial', 'Conditional Probability and Bayes',
 raw('Bayes with 1,000 people', ['1% of people have a disease. In 1,000 people, 10 are ill.', 'The test catches 90% of the ill: 9 people.', 'But it is also wrong for 10% of the healthy: 99 people.', 'So of 108 positive people only 9 are ill. That is about 8%, not 90%!'],
  [(0, C(180, 26, 20, INK) + tx(180, 26, '1000', 12, WH) + L(166, 40, 100, 72, BL, 3) + L(194, 40, 260, 72, GR, 3) + R(62, 72, 76, 34, RD, 8) + tx(100, 89, '10 ill', 14, WH) + R(216, 72, 90, 34, GR, 8) + tx(261, 89, '990 healthy', 13, WH)), (1, arr(100, 108, 100, 134, RD, 3) + tx(100, 150, '9 positive', 15, RD)), (2, arr(261, 108, 261, 134, OR, 3) + tx(261, 150, '99 positive', 15, OR)), (3, R(60, 172, 240, 38, INK, 12) + tx(180, 191, '9 ÷ (9 + 99) ≈ 8%', 18, WH))], 222),
 formula('Formulas', 'P(A | B) = P(A and B) / P(B)', [('Bayes', 'path wanted ÷ all paths', 'Bayes: the path you want over all the paths.'), ('Binomial', 'ⁿCₓ pˣ qⁿ⁻ˣ', 'Binomial: x successes in n tries.'), ('mean', 'np, variance npq', 'Its mean is n p, and variance n p q.')], 'The chance of A when B has already happened.'),
 quiz('A fair coin is tossed 3 times. P(exactly 2 heads)?', ['1/8', '3/8', '1/2', '1/4'], 1, '3 C 2 times one eighth is 3 by 8.'),
 remember('Draw the tree with real numbers', 'Independent: P(A and B) = P(A)P(B)', 'Binomial mean np'), also=[GM + 'probability-and-statistics', 'ca-foundation-quantitative-aptitude/statistics-probability-distributions-correlation-and-index-numbers'])

lesson(JM + 'vector-calculus', 'Gradient, Divergence and Curl',
 cards('Three questions about a field', [('⛰️', 'Gradient', 'which way is steepest up?', 'Gradient: standing on a hill, which way is steepest up?'), ('💨', 'Divergence', 'is it spreading out?', 'Divergence: is the flow spreading out from here, like a tap?'), ('🌀', 'Curl', 'is it turning?', 'Curl: will a small paddle wheel turn here?')], cols=3),
 raw('See divergence and curl', ['Here arrows go outward. Divergence is plus.', 'Here arrows go around. Curl is not zero.'],
  [(0, ''.join(arr(90 + 14 * cos(a), 90 + 14 * sin(a), 90 + 62 * cos(a), 90 + 62 * sin(a), BL, 3.5) for a in [i * pi / 4 for i in range(8)]) + C(90, 90, 7, RD) + tx(90, 178, 'div > 0', 17, BL)), (1, ''.join(arr(270 + 48 * cos(a) + 16 * sin(a), 90 + 48 * sin(a) - 16 * cos(a), 270 + 48 * cos(a) - 18 * sin(a), 90 + 48 * sin(a) + 18 * cos(a), OR, 3.5) for a in [i * pi / 4 for i in range(8)]) + C(270, 90, 7, RD) + tx(270, 178, 'curl ≠ 0', 17, OR))], 196),
 formula('Big theorems', 'Gauss: ∮ F·dS = ∫ div F dV', [('Stokes', '∮ F·dr = ∫ curl F · dS', 'Stokes: going around the edge equals the total turning inside.'), ('always', 'curl(grad f) = 0', 'Curl of a gradient is always zero.'), ('always', 'div(curl F) = 0', 'And divergence of a curl is always zero.')], 'Gauss: what flows out of the surface equals the total source inside.'),
 quiz('If curl F = 0 everywhere, F is:', ['solenoidal', 'conservative', 'constant', 'zero'], 1, 'Then F is the gradient of some function.'),
 remember('grad: scalar → vector', 'div: vector → scalar', 'curl: vector → vector'), also=[GM + 'vector-calculus', CU + 'vector-calculus'])

lesson(JM + 'group-theory', 'Group Theory',
 raw('Turn a square', ['Take a square and turn it by 90 degrees. It looks the same.', 'There are 4 turns: 0, 90, 180 and 270. Do two turns and you still get one of the four.', 'Every turn can be undone. This is a group.'],
  [(0, R(40, 40, 90, 90, mix(BL, .6), 4, BL, 3) + tx(52, 54, 'A', 15) + tx(118, 54, 'B', 15) + tx(118, 118, 'C', 15) + tx(52, 118, 'D', 15) + P(arc(180, 85, 24, 140, -140), RD, 4) + tx(180, 124, '90°', 14, RD)), (1, ''.join(C(290 + 46 * cos(a), 85 + 46 * sin(a), 17, c) + tx(290 + 46 * cos(a), 85 + 46 * sin(a), t, 12, WH) for a, t, c in ((-pi / 2, '0', GR), (0, '90', BL), (pi / 2, '180', OR), (pi, '270', PU)))), (2, tx(180, 172, 'cyclic group of order 4', 16, INK))], 192),
 flow('Four rules of a group', [('🔒', 'Closed', 'a·b stays inside', 'Closed: the result stays inside.'), ('🔗', 'Associative', '(ab)c = a(bc)', 'Associative.'), ('0️⃣', 'Identity', 'do nothing', 'There is an identity, which does nothing.'), ('↩️', 'Inverse', 'undo', 'And every element has an inverse.')], arrows=False),
 quiz('Order of a subgroup of a group of order 15 can be:', ['4', '5', '6', '10'], 1, 'Lagrange: it must divide 15.'),
 remember('Lagrange: order of H divides order of G', 'Prime order → cyclic', 'Kernel is a normal subgroup'), also=[CU + 'groups-rings-and-fields'])

lesson(CU + 'linear-programming', 'Linear Programming',
 G(0, 9, 0, 9).c(lambda x: 8 - x, 0, BL, x1=8).c(lambda x: 6 - x / 2, 1, OR).raw(2, f'<polygon points="34,204 {n(34 + 312 * 8 / 9)},204 {n(34 + 312 * 4 / 9)},{n(204 - 192 * 4 / 9)} 34,{n(204 - 192 * 6 / 9)}" fill="{GR}" opacity=".35"/>', 'fade').pt(4, 4, 3, '(4, 4)', RD).pt(8, 0, 3, '(8, 0)', RD, 0, -12, 'middle').pt(0, 6, 3, '(0, 6)', RD).go('The answer is at a corner', ['First limit: x plus y at most 8.', 'Second limit: x plus 2y at most 12.', 'The green part obeys both. It is the feasible region.', 'The best value always comes at a corner. So check only the corners.']),
 board('Check the corners', ('Maximise Z = 3x + 4y', 'Make Z equal to 3x plus 4y as large as possible.'), [('(8, 0) → 24', 'At 8, 0 it is 24.'), ('(0, 6) → 24', 'At 0, 6 it is 24.'), ('(4, 4) → 28 ✓ best', 'At 4, 4 it is 28. That is the best.')]),
 quiz('In an LPP the best value is found at:', ['the centre', 'a corner', 'the origin', 'any point'], 1, 'At a corner of the feasible region.'),
 remember('Draw, shade, find corners', 'Put corners into Z', 'Dual of the dual is the primal'), also=['gate-mechanical-engineering/gate-me-operations-research'])

# ------------------------------------------------ BIOLOGY
lesson(BC + 'cell-cycle-and-cell-division', 'Cell Division',
 cycle('The life of a cell', [('🌱', 'G₁: grows', 'In G 1 the cell grows.'), ('📑', 'S: copies DNA', 'In S it copies its DNA.'), ('🧰', 'G₂: gets ready', 'In G 2 it gets ready.'), ('✂️', 'M: divides', 'In M it divides into two.')], 'cell cycle'),
 flow('Mitosis: P M A T', [('🧶', 'Prophase', 'threads get thick', 'Prophase: the threads get thick.'), ('📏', 'Metaphase', 'line up in the middle', 'Metaphase: they line up in the middle.'), ('↔️', 'Anaphase', 'pulled apart', 'Anaphase: they are pulled apart.'), ('👯', 'Telophase', 'two new nuclei', 'Telophase: two nuclei form.')]),
 versus('Mitosis and meiosis', ('👥', 'Mitosis'), ('🎲', 'Meiosis'), [('1 → 2 cells', '1 → 4 cells', 'Mitosis makes 2 cells. Meiosis makes 4.'), ('same number (2n)', 'half (n)', 'In mitosis the number stays the same. In meiosis it is half.'), ('growth, repair', 'eggs and sperm', 'Mitosis is for growth, meiosis for eggs and sperm.'), ('all same', 'crossing over → new mix', 'Meiosis makes new combinations.')]),
 quiz('Chromosomes line up at the centre in:', ['Prophase', 'Metaphase', 'Anaphase', 'Telophase'], 1, 'M for metaphase, M for middle.'),
 remember('DNA doubles in S phase', 'PMAT', 'Crossing over: pachytene', 'Meiosis: half the number'))

def pea(x, y, c, t): return C(x, y, 17, c, INK, 2) + tx(x, y + 30, t, 13)
lesson(BR_ + 'principles-of-inheritance-and-variation', 'Mendel’s Peas',
 raw('Cross two pure plants', ['Cross a pure tall pea with a pure dwarf one.', 'All the children are tall. Tall hides dwarf. It is dominant.'],
  [(0, R(80, 30, 26, 90, GR, 6) + tx(93, 136, 'TT', 18, GR) + tx(180, 90, '×', 26) + R(254, 82, 26, 38, OR, 6) + tx(267, 136, 'tt', 18, OR)), (1, ''.join(R(76 + i * 58, 160, 22, 60, GR, 6) for i in range(4)) + tx(174, 236, 'all Tt: tall', 16, GR))], 252),
 raw('Now cross the children', ['Each parent gives T or small t.', 'Fill the square: T T, T t, T t, t t.', '3 tall to 1 dwarf. This is Mendel’s famous ratio.'],
  [(0, tx(120, 24, 'T', 20, GR) + tx(200, 24, 't', 20, OR) + tx(56, 74, 'T', 20, GR) + tx(56, 144, 't', 20, OR) + ''.join(R(80 + (i % 2) * 80, 40 + (i // 2) * 70, 78, 68, WH, 6, INK, 2.5) for i in range(4))), (1, ''.join(R(82 + (i % 2) * 80, 42 + (i // 2) * 70, 74, 64, mix(c, .5), 5) + tx(119 + (i % 2) * 80, 74 + (i // 2) * 70, t, 22) for i, (t, c) in enumerate((('TT', GR), ('Tt', GR), ('Tt', GR), ('tt', OR))))), (2, tx(300, 90, '3 : 1', 28, INK) + tx(300, 120, 'tall : dwarf', 13, MU))], 196),
 cards('Special cases', [('🌸', 'Incomplete', 'red × white → pink, 1:2:1', 'Incomplete dominance: red and white give pink.'), ('🩸', 'Codominance', 'AB blood group', 'Codominance: both show, like blood group A B.'), ('🔢', 'Dihybrid', '9 : 3 : 3 : 1', 'Two characters together: 9, 3, 3, 1.'), ('👁️', 'Sex-linked', 'colour blindness, haemophilia', 'Colour blindness is on the X chromosome.')]),
 quiz('Tt × tt gives tall and dwarf in the ratio:', ['3 : 1', '1 : 1', '1 : 2 : 1', 'all tall'], 1, 'This is the test cross: 1 to 1.'),
 remember('F₂ monohybrid: 3 : 1', 'F₂ dihybrid: 9 : 3 : 3 : 1', 'Test cross: 1 : 1', 'Down’s: extra chromosome 21'))

lesson(BR_ + 'molecular-basis-of-inheritance', 'DNA to Protein',
 raw('The twisted ladder', ['DNA is a twisted ladder. Its sides are sugar and phosphate.', 'The steps are bases. A always pairs with T.', 'And G always pairs with C.'],
  [(0, P('M20 60' + ''.join(f'L{20 + i * 4} {n(90 - 34 * cos(i / 9))}' for i in range(1, 80)), BL, 5) + P('M20 120' + ''.join(f'L{20 + i * 4} {n(90 + 34 * cos(i / 9))}' for i in range(1, 80)), OR, 5)), (1, ''.join(L(20 + i * 4, 90 - 30 * cos(i / 9), 20 + i * 4, 90 + 30 * cos(i / 9), c, 4) for i, c in ((2, GR), (8, RD), (20, GR), (34, RD), (50, GR), (62, RD), (76, GR))) + tx(110, 158, 'A = T (2 bonds)', 15, GR)), (2, tx(260, 158, 'G ≡ C (3 bonds)', 15, RD))], 178),
 flow('The central dogma', [('📘', 'DNA', 'the master book, stays in the nucleus', 'DNA is the master book. It stays in the nucleus.'), ('📝', 'mRNA', 'transcription: a copy; U in place of T', 'A copy, m R N A, is made. This is transcription.'), ('🏭', 'Protein', 'translation: at the ribosome', 'The ribosome reads it, three letters at a time, and makes protein.')]),
 board('Read the code', ('DNA strand: TAC GGA. What is the mRNA?', 'The DNA template is T A C, G G A. What is the m R N A?'), [('T → A, A → U, C → G', 'T gives A, A gives U, C gives G.'), ('mRNA: AUG CCU', 'So it is A U G, C C U.'), ('AUG = start = methionine', 'A U G is the start code, for methionine.')]),
 quiz('If DNA has 30% A, how much G does it have?', ['30%', '20%', '40%', '70%'], 1, 'A and T make 60, so G and C make 40, which is 20 each.'),
 remember('A–T, G–C; in RNA A–U', '3 letters = 1 codon, 64 codons', 'Start AUG; stop UAA, UAG, UGA', 'Watson and Crick, 1953'))

lesson(BH + 'breathing-and-exchange-of-gases', 'Breathing',
 raw('Air’s way in', ['Air enters by the nose and goes down the windpipe.', 'It splits into two bronchi, then thousands of small tubes.', 'At the ends are tiny balloons, the alveoli. Here oxygen enters the blood and carbon dioxide leaves.'],
  [(0, R(90, 10, 16, 64, mix(BL, .4), 6)), (1, P('M98 74L60 104M98 74L136 104', BL, 9) + f'<path d="M56 92Q10 130 30 196Q70 200 84 170L84 100Z" fill="{PK}" opacity=".35"/><path d="M140 92Q186 130 166 196Q126 200 112 170L112 100Z" fill="{PK}" opacity=".35"/>'), (2, C(270, 90, 44, mix(PK, .7), PK, 4) + tx(270, 90, 'alveolus', 13) + P('M210 150Q270 170 330 150', RD, 9) + arr(256, 118, 256, 150, BL, 4) + tx(232, 138, 'O₂', 14, BL) + arr(288, 150, 288, 118, INK, 4) + tx(314, 134, 'CO₂', 14, INK))], 210),
 versus('Breathe in, breathe out', ('⬆️', 'In'), ('⬇️', 'Out'), [('diaphragm goes DOWN', 'diaphragm goes UP', 'Breathing in, the diaphragm goes down. Breathing out, it comes up.'), ('ribs move out', 'ribs move in', 'The ribs move out, then in.'), ('chest bigger, pressure low', 'chest smaller, pressure high', 'A bigger chest has lower pressure, so air comes in.')]),
 quiz('Exchange of gases happens in the:', ['trachea', 'bronchi', 'alveoli', 'larynx'], 2, 'In the alveoli.'),
 remember('Tidal volume: 500 mL', 'Haemoglobin carries oxygen', 'Smoking damages alveoli: emphysema'))

lesson(BH + 'excretory-products-and-their-elimination', 'The Kidney',
 flow('How a nephron cleans blood', [('🩸', 'Filter', 'glomerulus: water and small things pass', 'First, blood is filtered in the glomerulus.'), ('♻️', 'Take back', 'glucose, salts, 99% of water', 'Then useful things go back to the blood: glucose, salts and most of the water.'), ('🧪', 'Add waste', 'extra acids, drugs', 'Extra waste is added.'), ('🚽', 'Urine', 'about 1.5 litres a day', 'What is left is urine, about one and a half litres a day.')]),
 raw('Filtered 180, thrown 1.5', ['The kidneys filter 180 litres every day.', 'But they throw out only 1.5 litres. 99% is taken back.'], [(0, R(40, 20, 100, 150, BL, 10) + tx(90, 95, '180 L', 22, WH) + tx(90, 188, 'filtered', 14, BL)), (1, R(230, 166, 100, 4, OR, 2) + tx(280, 146, '1.5 L', 22, OR) + tx(280, 188, 'urine', 14, OR) + arr(150, 95, 216, 95, GR, 4) + tx(262, 95, '99% back', 15, GR))], 206),
 quiz('The unit of the kidney is the:', ['neuron', 'nephron', 'alveolus', 'glomerulus'], 1, 'Each kidney has about 10 lakh nephrons.'),
 remember('Humans pass out urea', 'Birds: uric acid, Fish: ammonia', 'ADH saves water', 'Failure → dialysis'))

lesson(BD + 'biological-classification-five-kingdoms-viruses-and-lichens', 'Five Kingdoms',
 cards('Whittaker’s five kingdoms, 1969', [('🦠', 'Monera', 'bacteria: no nucleus', 'Monera: bacteria. They have no true nucleus.'), ('🔬', 'Protista', 'one cell with a nucleus', 'Protista: one cell, with a nucleus, like Amoeba.'), ('🍄', 'Fungi', 'mushroom, yeast; chitin wall', 'Fungi: mushroom and yeast.'), ('🌳', 'Plantae', 'make their own food', 'Plants make their own food.'), ('🐘', 'Animalia', 'eat others, no cell wall', 'Animals eat others and have no cell wall.')], cols=3),
 pyramid('From big group to one species', [('Species', '', 'And species, the smallest. Man is Homo sapiens.'), ('Genus', 'Homo', 'Genus.'), ('Family', '', 'Family.'), ('Order', '', 'Order.'), ('Class, Phylum', '', 'Then phylum and class.'), ('Kingdom', 'the largest', 'Kingdom is the largest.')], 'Seven steps from the largest to the smallest.'),
 quiz('Bacteria belong to:', ['Protista', 'Fungi', 'Monera', 'Plantae'], 2, 'Monera, because they have no true nucleus.'),
 remember('Monera, Protista, Fungi, Plantae, Animalia', 'Virus: living only inside a host', 'Lichen = alga + fungus', 'Two names: Linnaeus'), also=[BD + 'the-living-world-and-taxonomy'])
