"""Class 11 Physics (NCERT): theory lessons. Original explanations by A2Z Prep."""
from schoollib import *

RD = '#e03131'


def _ar(x1, y1, x2, y2, c='currentColor', w=2):
    a = math.atan2(y2 - y1, x2 - x1)
    return (f'<path d="M{x1} {y1}L{x2} {y2}" stroke="{c}" stroke-width="{w}"/>'
            f'<path d="M{x2} {y2}L{x2 - 8 * math.cos(a - .4):.1f} {y2 - 8 * math.sin(a - .4):.1f}L{x2 - 8 * math.cos(a + .4):.1f} {y2 - 8 * math.sin(a + .4):.1f}Z" fill="{c}"/>')


VT = fig(320, 220, plot([(lambda x: 2 + 1.5 * x, BL)], 0, 6, 0, 12) + '<g font-size="12" font-weight="700"><text x="60" y="40" fill="#3b6fe0">slope = acceleration a</text><text x="100" y="170">area under graph = displacement</text></g>',
         'Velocity–time graph for uniform acceleration', 'For uniform acceleration the v–t graph is a straight line. Its slope is the acceleration, and the area under it is the displacement.')
PROJ = fig(340, 200, plot([(lambda x: x * math.tan(math.radians(45)) - 9.8 * x * x / (2 * 20 ** 2 * 0.5), BL), (lambda x: x * math.tan(math.radians(30)) - 9.8 * x * x / (2 * 20 ** 2 * 0.75), OR), (lambda x: x * math.tan(math.radians(60)) - 9.8 * x * x / (2 * 20 ** 2 * 0.25), GR)], 0, 42, 0, 16, W=340, H=200, grid=6)
           + '<g font-size="11" font-weight="700"><text x="40" y="20" fill="#2b9348">60°</text><text x="120" y="20" fill="#3b6fe0">45° (max range)</text><text x="250" y="150" fill="#f08c00">30°</text></g>',
           'Projectile paths at 30, 45 and 60 degrees', 'Projectiles thrown at the same speed: 45° gives the greatest range; 30° and 60° give the same range because they add up to 90°.')
FBD = fig(320, 190, f'''<path d="M20 160L300 60" stroke="currentColor" stroke-width="2"/><path d="M20 160H300" stroke="currentColor" stroke-opacity=".3"/>
<g transform="rotate(-19.65 160 110)"><rect x="135" y="80" width="50" height="32" fill="{BL}" fill-opacity=".25" stroke="{BL}" stroke-width="2"/></g>
{_ar(160, 96, 160, 170, RD, 2.5)}{_ar(160, 96, 140, 40, GR, 2.5)}{_ar(160, 96, 110, 114, OR, 2.5)}
<g font-size="12" font-weight="700"><text x="166" y="170" fill="{RD}">mg</text><text x="120" y="36" fill="{GR}">N</text><text x="60" y="120" fill="{OR}">friction f</text><text x="230" y="170">θ</text></g>''',
          'Free-body diagram of a block on an incline', 'Draw every force on the block: weight mg straight down, normal reaction N at right angles to the surface, friction along the surface opposing the motion.')
WORK = fig(320, 220, plot([(lambda x: 4 * x if x < 3 else 12, BL)], 0, 6, 0, 14) + '<path d="M20 200L160 45.7L160 200Z" fill="#3b6fe0" fill-opacity=".15"/><g font-size="12" font-weight="700"><text x="60" y="160">W = area</text></g>',
           'Force–displacement graph', 'Work done by a variable force is the area under the force–displacement graph.')
TORQ = fig(320, 170, f'''<rect x="30" y="80" width="260" height="10" fill="{BL}" fill-opacity=".4"/><circle cx="50" cy="85" r="6" fill="currentColor"/>{_ar(250, 85, 250, 25, OR, 3)}
<path d="M50 105H250" stroke="{GR}" stroke-width="2"/><g font-size="12" font-weight="700"><text x="44" y="122">pivot</text><text x="140" y="122" fill="{GR}">r</text><text x="256" y="40" fill="{OR}">F</text><text x="120" y="160">τ = r × F = rF sin θ</text></g>''',
           'Torque on a door about its hinge', 'Torque is the turning effect of a force: force times its perpendicular distance from the axis. Pushing far from the hinge turns a door more easily.')
ORBIT = fig(320, 190, f'''<ellipse cx="160" cy="95" rx="130" ry="70" fill="none" stroke="currentColor" stroke-width="1.5"/><circle cx="210" cy="95" r="14" fill="{YE if False else '#fab005'}"/>
<path d="M210 95L290 95L270 140Z" fill="{BL}" fill-opacity=".2"/><path d="M210 95L60 60L40 95Z" fill="{OR}" fill-opacity=".2"/><circle cx="290" cy="95" r="5" fill="{BL}"/><circle cx="40" cy="95" r="5" fill="{BL}"/>
<g font-size="11" font-weight="700"><text x="240" y="130">fast near Sun</text><text x="40" y="50">slow far away</text></g>''', 'Kepler second law: equal areas in equal times', 'A planet sweeps equal areas in equal times, so it moves faster near the Sun and slower far from it. This follows from conservation of angular momentum.')
STRESS = fig(320, 220, plot([(lambda x: 3 * x if x < 2 else (6 + 0.8 * (x - 2) if x < 4 else 7.6 - 0.3 * (x - 4) ** 2), BL)], 0, 7, 0, 9) + '<g font-size="11" font-weight="700"><text x="66" y="110">proportional limit</text><text x="160" y="40">ultimate strength</text><text x="250" y="80">fracture</text><text x="30" y="20">stress</text><text x="260" y="196">strain</text></g>',
             'Stress–strain curve for a metal wire', 'Up to the proportional limit stress ∝ strain (Hooke’s law), and the slope is Young’s modulus. Beyond the elastic limit the wire does not return to its length.')
BERN = fig(340, 160, f'''<path d="M10 40H120L200 70H330M10 130H120L200 100H330" fill="none" stroke="currentColor" stroke-width="2"/>{_ar(30, 85, 90, 85, BL, 2)}{_ar(220, 85, 320, 85, BL, 3.5)}
<g font-size="12" font-weight="700"><text x="20" y="70">wide: slow, high P</text><text x="210" y="60">narrow: fast, low P</text><text x="40" y="155">P + ½ρv² + ρgh = constant</text></g>''', 'Fluid speeding up in a narrow pipe', 'Continuity (Av = constant) makes the fluid speed up where the pipe narrows, and Bernoulli’s principle says its pressure falls there.')
PV = fig(320, 220, plot([(lambda x: 24 / x if x >= 2 else 99, BL), (lambda x: 24 * 2 ** 0.4 / x ** 1.4 if x >= 2 else 99, OR)], 0, 10, 0, 14) + '<g font-size="11" font-weight="700"><text x="150" y="120" fill="#3b6fe0">isothermal: PV = const</text><text x="100" y="185" fill="#f08c00">adiabatic: PVᵞ = const (steeper)</text></g>',
         'Isothermal and adiabatic curves on a P–V diagram', 'Both start at the same point, but the adiabatic curve is steeper because no heat enters and the gas cools as it expands.')
SHM = fig(320, 180, plot([(lambda x: 4 * math.sin(x), BL), (lambda x: 4 * math.cos(x), OR)], 0, 12.6, -5, 5, W=320, H=180) + '<g font-size="11" font-weight="700"><text x="40" y="20" fill="#3b6fe0">x = A sin ωt</text><text x="160" y="20" fill="#f08c00">v (ahead by π/2)</text></g>',
          'Displacement and velocity in simple harmonic motion', 'In SHM the velocity is greatest at the centre (x = 0) and zero at the extremes; it is a quarter cycle ahead of the displacement.')
STAND = fig(320, 160, ''.join(f'<path d="{"M20 80 " + " ".join(f"L{20 + i * 2} {80 - k * 45 * math.sin(i * 2 * math.pi / 140):.1f}" for i in range(141))}" fill="none" stroke="{BL}" stroke-opacity="{abs(k):.2f}" stroke-width="2.5"/>' for k in (1, .5, -.5, -1))
           + '<g font-size="12" font-weight="700"><circle cx="20" cy="80" r="4"/><circle cx="160" cy="80" r="4"/><circle cx="300" cy="80" r="4"/><text x="14" y="104">N</text><text x="154" y="104">N</text><text x="294" y="104">N</text><text x="82" y="26" fill="#e03131">A</text><text x="222" y="26" fill="#e03131">A</text></g>',
           'Standing wave on a string with nodes and antinodes', 'A string fixed at both ends vibrates in standing waves: nodes (N) never move, antinodes (A) swing most. The second harmonic shown has λ = L.')

L11P = {}
L11P['units-and-measurement'] = ('Physics needs agreed units and careful measurement; dimensions check equations and significant figures show how precise a result is.', lesson(
    'Every physical quantity is a number times a unit; SI has seven base units, dimensions let you check equations, and significant figures show how precise a measurement is.',
    [p('<b>SI base units.</b> Length (metre), mass (kilogram), time (second), electric current (ampere), temperature (kelvin), amount of substance (mole), luminous intensity (candela). Other units are derived: newton = kg m s⁻², joule = kg m² s⁻². Supplementary units: radian (plane angle) and steradian (solid angle).'),
     p('<b>Large and small distances.</b> Parallax measures distances to planets and stars: distance = baseline/parallax angle. 1 light year ≈ 9.46 × 10¹⁵ m; 1 AU ≈ 1.5 × 10¹¹ m; 1 parsec ≈ 3.08 × 10¹⁶ m.'),
     p('<b>Significant figures.</b> All non-zero digits count; zeros between them count; leading zeros do not (0.0052 has 2); trailing zeros after a decimal point count (2.50 has 3). In multiplication and division keep as many significant figures as the least precise number; in addition and subtraction keep as many decimal places as the least precise. Rounding: 2.745 → 2.74 and 2.735 → 2.74 (round to even when the dropped digit is exactly 5).'),
     p('<b>Dimensions.</b> Express a quantity in terms of [M], [L], [T]: velocity [LT⁻¹], force [MLT⁻²], energy [ML²T⁻²], pressure [ML⁻¹T⁻²], G [M⁻¹L³T⁻²]. An equation is dimensionally correct only if every term has the same dimensions.'),
     p('<b>Uses and limits of dimensional analysis.</b> (1) Check equations. (2) Convert units between systems. (3) Derive how quantities depend on each other: the period of a pendulum T ∝ √(l/g). It cannot find numerical constants (like 2π), cannot handle sums of terms, and fails for trigonometric, exponential and logarithmic functions.')],
    ['Seven SI base units.', 'Significant figures: leading zeros do not count.', '× and ÷: fewest significant figures; + and −: fewest decimal places.', 'Every term of an equation must have the same dimensions.', 'Dimensional analysis cannot give dimensionless constants.'],
    box=['[F] = MLT⁻², [E] = ML²T⁻², [P] = ML⁻¹T⁻²', '[G] = M⁻¹L³T⁻², [h] = ML²T⁻¹', 'T = 2π√(l/g)'],
    example=('Check whether s = ut + ½at² is dimensionally correct.', '[s] = L.', '[ut] = LT⁻¹ · T = L; [at²] = LT⁻² · T² = L.', 'All terms are L, so the equation is dimensionally consistent (½ has no dimensions).'),
    mistakes=['Dimensional correctness does not prove an equation is right (constants may be wrong).', 'Trailing zeros in 4500 are ambiguous; write 4.5 × 10³ or 4.500 × 10³.', 'Angles in radians are dimensionless but still have a unit.']))

L11P['motion-in-a-straight-line'] = ('Motion along a line is described by position, velocity and acceleration; for constant acceleration three equations link them.', lesson(
    'Velocity is the rate of change of position and acceleration the rate of change of velocity; with constant acceleration v = u + at, s = ut + ½at² and v² = u² + 2as.',
    [p('<b>Distance and displacement.</b> Displacement is the change in position (with direction); distance is the path length (always positive). Average velocity = displacement/time; average speed = distance/time.'),
     p('<b>Instantaneous velocity and acceleration.</b> v = dx/dt (slope of the x–t graph); a = dv/dt (slope of the v–t graph). Acceleration can be negative (slowing down when opposite to velocity).'),
     VT,
     p('<b>Equations of motion (constant a).</b> v = u + at; s = ut + ½at²; v² = u² + 2as; distance in the nth second sₙ = u + a(2n − 1)/2. Free fall: a = g ≈ 9.8 m/s² downwards (take a sign convention and keep to it).'),
     p('<b>Graphs.</b> x–t: a straight line means constant velocity, a curve means acceleration. v–t: slope is a, area is displacement. A body thrown up has the same speed when it returns to the same height, and the time up equals the time down (no air resistance).'),
     p('<b>Relative velocity.</b> Velocity of A relative to B: v_AB = v_A − v_B. Two cars moving the same way at 60 and 40 km/h close in at 20 km/h; moving towards each other they close in at 100 km/h. Stopping distance ∝ u², so doubling speed makes it four times as long.')],
    ['Displacement can be zero even if distance is not.', 'v = dx/dt; a = dv/dt.', 'Slope of v–t = a; area under v–t = displacement.', 'v = u + at, s = ut + ½at², v² = u² + 2as.', 'v_AB = v_A − v_B.'],
    box=['v = u + at', 's = ut + ½at²', 'v² = u² + 2as', 'sₙ = u + a(2n − 1)/2'],
    example=('A ball is thrown up at 20 m/s (g = 10 m/s²). Find the maximum height and the time to return.', 'At the top v = 0: 0 = 20² − 2 × 10 × h ⇒ h = 20 m.', 'Time to top: 0 = 20 − 10t ⇒ t = 2 s.', 'Time to return = 2 × 2 = 4 s.'),
    mistakes=['Mixing signs: if up is positive, g is −9.8 m/s².', 'Using the equations when acceleration is not constant.', 'Confusing average speed with the average of speeds.']))

L11P['motion-in-a-plane'] = ('Motion in two dimensions uses vectors; projectiles and circular motion are the key examples.', lesson(
    'Split two-dimensional motion into independent x and y parts; a projectile has constant horizontal velocity and constant vertical acceleration g, and circular motion needs a centripetal acceleration v²/r.',
    [p('<b>Vectors.</b> Quantities with magnitude and direction add by the triangle or parallelogram law: |A + B| = √(A² + B² + 2AB cos θ). Resolve a vector into components: A_x = A cos θ, A_y = A sin θ. Unit vectors î, ĵ, k̂.'),
     p('<b>Motion in a plane.</b> r = xî + yĵ, v = dr/dt, a = dv/dt. With constant a, the equations of motion hold separately along x and y.'),
     PROJ,
     p('<b>Projectile motion.</b> Launched at speed u and angle θ: horizontal velocity u cos θ stays constant; vertical velocity changes by g. Path is a parabola: y = x tan θ − gx²/(2u² cos²θ). Time of flight T = 2u sin θ/g; maximum height H = u² sin²θ/2g; range R = u² sin 2θ/g, greatest at 45°. Angles θ and 90° − θ give the same range.'),
     p('<b>Uniform circular motion.</b> Speed is constant but direction keeps changing, so there is an acceleration towards the centre: a_c = v²/r = ω²r, where v = ωr and ω = 2π/T. A centripetal force mv²/r must act (tension, friction, gravity).'),
     p('<b>Relative velocity in 2D.</b> Rain falling vertically seems slanted to a moving cyclist: v_rain relative to cyclist = v_rain − v_cyclist. To cross a river in the shortest time, swim straight across; to reach the point directly opposite, aim upstream.')],
    ['|A + B| = √(A² + B² + 2AB cos θ).', 'Projectile: horizontal velocity constant, vertical acceleration g.', 'T = 2u sin θ/g, H = u² sin²θ/2g, R = u² sin 2θ/g.', 'Maximum range at 45°; θ and 90° − θ give equal ranges.', 'a_c = v²/r = ω²r towards the centre.'],
    box=['R = u² sin 2θ / g', 'H = u² sin²θ / 2g', 'T = 2u sin θ / g', 'a_c = v²/r = ω²r'],
    example=('A ball is kicked at 20 m/s at 30° (g = 10 m/s²). Find its range and time of flight.', 'T = 2 × 20 × sin 30°/10 = 2 s.', 'R = 20² × sin 60°/10 = 400 × 0.866/10.', 'R ≈ 34.6 m.'),
    mistakes=['At the top of a projectile’s path the velocity is not zero; only its vertical part is.', 'Uniform circular motion has acceleration even though speed is constant.', 'Using sin θ instead of sin 2θ in the range formula.']))

L11P['laws-of-motion'] = ('Newton’s three laws explain how forces change motion; friction and circular motion are applications.', lesson(
    'A body keeps its state of motion unless a net force acts (first law); F = ma = dp/dt (second law); every action has an equal and opposite reaction on the other body (third law).',
    [p('<b>First law (inertia).</b> Without a net external force, a body at rest stays at rest and a moving body keeps moving in a straight line at constant speed. Mass measures inertia. Passengers jerk forward when a bus brakes.'),
     p('<b>Second law.</b> F = dp/dt; for constant mass F = ma. 1 N = 1 kg m/s². Impulse = F Δt = change in momentum; catching a ball with moving hands increases Δt and lowers the force.'),
     p('<b>Third law.</b> Forces come in pairs acting on different bodies: a gun recoils when it fires; a rocket pushes gas back and is pushed forward. Conservation of momentum follows: with no external force total momentum stays constant.'),
     FBD,
     p('<b>Equilibrium and free-body diagrams.</b> Isolate one body, draw every force on it, and apply ΣF = ma along chosen axes. For a lift accelerating upward the apparent weight is m(g + a); downward m(g − a); in free fall zero.'),
     p('<b>Friction.</b> Static friction adjusts up to a maximum f_s = μ_sN; kinetic friction f_k = μ_kN, with μ_k < μ_s. Rolling friction is much smaller. On an incline a block just slides when tan θ = μ_s (angle of repose). Friction is reduced by lubricants and ball bearings.'),
     p('<b>Circular motion.</b> A car on a level curve needs friction for its centripetal force: v_max = √(μrg). On a banked road: v_max = √(rg(μ + tan θ)/(1 − μ tan θ)); with no friction the ideal speed is v = √(rg tan θ).')],
    ['Inertia: bodies resist change in motion.', 'F = ma = dp/dt; impulse = Δp.', 'Action and reaction act on different bodies.', 'Momentum is conserved without external force.', 'f_s ≤ μ_sN; f_k = μ_kN.', 'Banked road: v = √(rg tan θ) without friction.'],
    box=['F = ma = dp/dt', 'Impulse J = FΔt = Δp', 'f_max = μ_s N', 'Lift: N = m(g ± a)'],
    example=('A 60 kg person stands in a lift accelerating upward at 2 m/s² (g = 10 m/s²). What does a weighing scale read?', 'Forces: N upward, mg downward; net upward = ma.', 'N = m(g + a) = 60 × 12 = 720 N.', 'The scale reads 72 kg-wt, more than the true 60 kg.'),
    mistakes=['Action and reaction never cancel, because they act on different bodies.', 'Static friction is not always μ_sN; that is only its maximum.', 'Centripetal force is not a new force; it is the net inward force from tension, friction, gravity, etc.']))

L11P['work-energy-and-power'] = ('Work transfers energy; kinetic and potential energy change into each other, and the total is conserved; power is the rate of doing work.', lesson(
    'Work W = F·d changes kinetic energy (work–energy theorem); for conservative forces mechanical energy K + U stays constant, and power is work per unit time.',
    [p('<b>Work.</b> W = F·d = Fd cos θ (joule). Positive when force helps motion, negative when it opposes (friction), zero when perpendicular (centripetal force, a porter carrying a load horizontally does no work against gravity). For a variable force, W = ∫F dx, the area under the F–x graph.'),
     WORK,
     p('<b>Kinetic energy and the work–energy theorem.</b> K = ½mv² = p²/2m. Net work done on a body = change in its kinetic energy.'),
     p('<b>Potential energy.</b> Gravitational near Earth U = mgh. Spring U = ½kx² (Hooke’s law F = −kx). A force is conservative if work done depends only on start and end points (gravity, spring force); friction is non-conservative.'),
     p('<b>Conservation of mechanical energy.</b> With only conservative forces, K + U = constant. A pendulum swaps KE and PE; a ball dropped from height h reaches the ground with v = √(2gh).'),
     p('<b>Power.</b> P = W/t = F·v (watt). 1 horsepower = 746 W. 1 kWh = 3.6 × 10⁶ J, the commercial unit of electrical energy.'),
     p('<b>Collisions.</b> Momentum is always conserved. Elastic: kinetic energy also conserved (equal masses exchange velocities in a head-on collision). Inelastic: some KE becomes heat or sound; perfectly inelastic: bodies stick together. Coefficient of restitution e = (relative speed of separation)/(relative speed of approach), 1 for elastic, 0 for perfectly inelastic.')],
    ['W = Fd cos θ; area under F–x graph.', 'Work–energy theorem: W_net = ΔK.', 'U = mgh; spring U = ½kx².', 'K + U constant for conservative forces.', 'P = W/t = Fv; 1 kWh = 3.6 MJ.', 'Momentum conserved in all collisions; KE only in elastic ones.'],
    box=['K = ½mv² = p²/2m', 'W_net = ΔK', 'U_spring = ½kx²', 'P = F·v'],
    example=('A 2 kg ball is dropped from 5 m (g = 10 m/s²). Find its speed just before hitting the ground.', 'PE at top = mgh = 2 × 10 × 5 = 100 J.', 'All of it becomes KE: ½ × 2 × v² = 100.', 'v² = 100 ⇒ v = 10 m/s.'),
    mistakes=['A body moving at constant velocity can still have forces doing work (if friction balances them).', 'KE is not conserved in inelastic collisions, but momentum is.', 'Power is not the same as energy; 1 kWh is energy.']))

L11P['system-of-particles-and-rotational-motion'] = ('Extended bodies move as if their mass were at the centre of mass, and rotation is governed by torque, moment of inertia and angular momentum.', lesson(
    'The centre of mass moves like a single particle under the net external force, and rotation follows τ = Iα, with angular momentum conserved when there is no external torque.',
    [p('<b>Centre of mass.</b> x_cm = Σmᵢxᵢ/Σmᵢ. For two equal masses it is midway; for uniform symmetric bodies it is at the geometric centre. M a_cm = F_external, so internal forces (like an exploding shell) do not change the motion of the centre of mass.'),
     TORQ,
     p('<b>Torque and angular momentum.</b> τ = r × F (size rF sin θ); L = r × p. τ = dL/dt. When τ = 0, L is conserved: a skater spins faster when she pulls in her arms (smaller I, larger ω).'),
     p('<b>Equilibrium of a rigid body.</b> Net force = 0 (no translation) and net torque = 0 (no rotation). Principle of moments: clockwise moments = anticlockwise moments, as in a see-saw or a beam balance.'),
     p('<b>Moment of inertia.</b> I = Σmr², the rotational version of mass; depends on the axis. Ring about its axis: MR²; disc: ½MR²; solid sphere: ⅖MR²; rod about its centre: ML²/12. Radius of gyration k: I = Mk². Parallel axis theorem: I = I_cm + Md²; perpendicular axis theorem (flat bodies): I_z = I_x + I_y.'),
     p('<b>Rotational kinematics and dynamics.</b> ω = dθ/dt, α = dω/dt; with constant α: ω = ω₀ + αt, θ = ω₀t + ½αt², ω² = ω₀² + 2αθ. τ = Iα; KE of rotation = ½Iω²; power = τω.'),
     p('<b>Rolling.</b> Rolling without slipping: v = ωR. Total KE = ½mv² + ½Iω² = ½mv²(1 + k²/R²). Down an incline, a body with smaller k²/R² (a sphere) reaches the bottom before a ring.')],
    ['M a_cm = F_external.', 'τ = r × F; L = r × p; τ = dL/dt.', 'No external torque ⇒ L conserved.', 'I depends on mass distribution and axis.', 'Parallel and perpendicular axis theorems.', 'Rolling KE = ½mv²(1 + k²/R²).'],
    box=['τ = Iα,  L = Iω', 'KE_rot = ½Iω²', 'I = I_cm + Md²', 'Disc ½MR² · Sphere ⅖MR² · Ring MR²'],
    example=('A disc and a ring of the same mass and radius roll down the same incline from rest. Which reaches the bottom first?', 'Acceleration a = g sin θ/(1 + k²/R²).', 'Disc: k²/R² = ½ ⇒ a = ⅔g sin θ. Ring: k²/R² = 1 ⇒ a = ½g sin θ.', 'The disc has the greater acceleration and wins.'),
    mistakes=['The centre of mass need not lie inside the body (a ring).', 'Moment of inertia changes with the axis chosen.', 'Angular momentum is conserved only if the external torque is zero.']))

L11P['gravitation'] = ('Every mass attracts every other mass; this one law explains weight, orbits, escape speed and Kepler’s laws.', lesson(
    'Any two masses attract with F = Gm₁m₂/r²; this force gives g on Earth, keeps satellites in orbit, and explains Kepler’s laws of planetary motion.',
    [p('<b>Kepler’s laws.</b> (1) Orbits are ellipses with the Sun at one focus. (2) A line from the Sun to a planet sweeps equal areas in equal times (angular momentum is conserved). (3) T² ∝ a³, where a is the semi-major axis.'),
     ORBIT,
     p('<b>Universal law of gravitation.</b> F = Gm₁m₂/r², G = 6.67 × 10⁻¹¹ N m² kg⁻². Always attractive, acts along the line joining the masses, weakest of the four fundamental forces but long-ranged.'),
     p('<b>Acceleration due to gravity.</b> At the surface g = GM/R² ≈ 9.8 m/s². At height h (h ≪ R): g_h ≈ g(1 − 2h/R). At depth d: g_d = g(1 − d/R), zero at the centre. g is less at the equator than at the poles because Earth spins and bulges.'),
     p('<b>Gravitational potential energy.</b> U = −GMm/r (zero at infinity). Near the surface the change is mgh. Escape speed v_e = √(2GM/R) = √(2gR) ≈ 11.2 km/s for Earth; it does not depend on the mass of the object.'),
     p('<b>Satellites.</b> Orbital speed v₀ = √(GM/r) (≈ 7.9 km/s just above Earth’s surface). Period T = 2π√(r³/GM). Total energy of an orbiting satellite E = −GMm/2r (negative: bound). A geostationary satellite orbits above the equator with T = 24 h at about 36 000 km height. Astronauts feel weightless because they and their craft fall freely together.')],
    ['F = Gm₁m₂/r².', 'g = GM/R²; falls with height and depth.', 'Kepler: ellipses, equal areas, T² ∝ a³.', 'Escape speed √(2gR) ≈ 11.2 km/s.', 'Orbital speed √(GM/r); E = −GMm/2r.'],
    box=['g = GM/R²', 'v_e = √(2GM/R)', 'v₀ = √(GM/r)', 'T² = (4π²/GM) r³'],
    example=('How does the orbital period change if a satellite’s orbit radius is made 4 times larger?', 'T² ∝ r³.', 'T₂/T₁ = (4)^(3/2) = 8.', 'The period becomes 8 times longer.'),
    mistakes=['g is not the same as G; G is a universal constant.', 'Weightlessness in orbit is not because gravity is zero.', 'Escape speed is independent of the launch angle and of the body’s mass.']))

L11P['mechanical-properties-of-solids'] = ('Solids deform under forces; within the elastic limit stress is proportional to strain, measured by the elastic moduli.', lesson(
    'Stress (force per area) produces strain (fractional deformation); within the elastic limit stress/strain is a constant called the modulus of elasticity.',
    [p('<b>Stress and strain.</b> Stress = F/A (N/m² or Pa): tensile, compressive or shearing. Strain = change/original: longitudinal ΔL/L, volume ΔV/V, shear angle.'),
     STRESS,
     p('<b>Hooke’s law.</b> Within the elastic limit, stress ∝ strain. The stress–strain curve shows the proportional limit, elastic limit, yield point, ultimate tensile strength and fracture point. Ductile materials (copper) stretch a lot before breaking; brittle ones (glass) break soon after the elastic limit. Rubber (elastomers) stretches hugely and returns.'),
     p('<b>Elastic moduli.</b> Young’s modulus Y = (F/A)/(ΔL/L) for stretching (steel ≈ 2 × 10¹¹ Pa, more than rubber, so steel is more elastic in the physics sense). Bulk modulus B = −p/(ΔV/V); compressibility = 1/B (gases are most compressible). Shear modulus (rigidity) G = shear stress/shear strain. Poisson’s ratio = lateral strain/longitudinal strain.'),
     p('<b>Elastic potential energy.</b> Energy stored per unit volume in a stretched wire = ½ × stress × strain.'),
     p('<b>Applications.</b> Crane ropes are made thick enough to keep stress well below the elastic limit; beams are given an I-shaped cross-section to resist bending with less material; mountains cannot be taller than about 10 km because rock at the base would flow under the stress.')],
    ['Stress = F/A; strain is a ratio (no units).', 'Hooke’s law: stress ∝ strain within the elastic limit.', 'Y = (F/A)/(ΔL/L); B = −p/(ΔV/V); G for shear.', 'Steel is more elastic than rubber (larger Y).', 'Energy density = ½ stress × strain.'],
    box=['Y = FL / (AΔL)', 'B = −pV/ΔV', 'u = ½ × stress × strain'],
    example=('A steel wire 2 m long and 1 mm² in area stretches under a 200 N load. Y = 2 × 10¹¹ Pa. Find the extension.', 'ΔL = FL/(AY).', '= 200 × 2 / (10⁻⁶ × 2 × 10¹¹).', '= 2 × 10⁻³ m = 2 mm.'),
    mistakes=['“More elastic” in physics means a larger modulus, not easier to stretch.', 'Strain has no units.', 'Using diameter instead of area: A = πr².']))

L11P['mechanical-properties-of-fluids'] = ('Fluids exert pressure that grows with depth, transmit pressure equally, flow faster where pipes narrow, and show viscosity and surface tension.', lesson(
    'Pressure in a fluid rises with depth as P = P₀ + ρgh; for flowing fluids Av is constant and P + ½ρv² + ρgh is constant along a streamline.',
    [p('<b>Pressure.</b> P = F/A. In a liquid P = P₀ + ρgh, the same at all points at the same depth, whatever the container’s shape. Atmospheric pressure ≈ 1.013 × 10⁵ Pa (76 cm of mercury). Gauge pressure = P − P₀.'),
     p('<b>Pascal’s law.</b> Pressure applied to an enclosed fluid is passed on equally in all directions. Hydraulic lift and brakes: F₂ = F₁(A₂/A₁), a small force on a small piston lifts a large load on a big one.'),
     BERN,
     p('<b>Streamline flow and continuity.</b> In steady flow A₁v₁ = A₂v₂: water speeds up where a pipe narrows. Above a critical speed flow becomes turbulent (Reynolds number above about 2000).'),
     p('<b>Bernoulli’s principle.</b> P + ½ρv² + ρgh = constant along a streamline. Applications: speed of efflux from a hole at depth h is √(2gh) (Torricelli), aeroplane wing lift, atomisers, roofs blown off in storms, the Venturi meter.'),
     p('<b>Viscosity.</b> Internal friction between fluid layers: F = ηA dv/dx (unit Pa s). Stokes’ law F = 6πηrv for a small sphere. A falling drop reaches terminal velocity v_t = 2r²(ρ − σ)g/9η. Viscosity of liquids falls with temperature; of gases it rises.'),
     p('<b>Surface tension.</b> The surface of a liquid acts like a stretched film: S = F/L = surface energy per area. Drops are spherical (least area). Excess pressure inside a drop = 2S/r, inside a soap bubble = 4S/r (two surfaces). Capillary rise h = 2S cos θ/(ρgr); water rises (θ < 90°), mercury falls (θ > 90°). Detergents lower surface tension so water wets cloth better.')],
    ['P = P₀ + ρgh.', 'Pascal’s law: hydraulic lift F₂ = F₁A₂/A₁.', 'Continuity: Av = constant.', 'Bernoulli: P + ½ρv² + ρgh = constant.', 'Terminal velocity ∝ r².', 'Drop 2S/r, bubble 4S/r; capillary rise h = 2S cos θ/ρgr.'],
    box=['P = P₀ + ρgh', 'A₁v₁ = A₂v₂', 'P + ½ρv² + ρgh = const', 'v_t = 2r²(ρ − σ)g / 9η'],
    example=('Water flows at 2 m/s through a pipe of area 10 cm² that narrows to 5 cm². Find the speed in the narrow part.', 'A₁v₁ = A₂v₂.', '10 × 2 = 5 × v₂.', 'v₂ = 4 m/s.'),
    mistakes=['Pressure at a depth does not depend on the shape of the container.', 'Soap bubbles have two surfaces: 4S/r, not 2S/r.', 'Bernoulli applies along a streamline in non-viscous, steady flow.']))

L11P['thermal-properties-of-matter'] = ('Heat changes temperature and state, makes things expand, and travels by conduction, convection and radiation.', lesson(
    'Heat flows from hot to cold; it raises temperature (Q = mcΔT), changes state (Q = mL), makes bodies expand, and moves by conduction, convection and radiation.',
    [p('<b>Temperature scales.</b> T(K) = t(°C) + 273.15; t_F = (9/5)t_C + 32. Absolute zero is 0 K.'),
     p('<b>Thermal expansion.</b> Linear ΔL = αLΔT; area ΔA = 2αAΔT; volume ΔV = γVΔT, with γ = 3α. Water is unusual: it contracts from 0 °C to 4 °C and is densest at 4 °C, so lakes freeze from the top and fish survive below. Gaps are left in railway lines for expansion.'),
     p('<b>Specific heat and calorimetry.</b> Q = mcΔT; c of water is 4186 J/kg K (high, so it moderates climate). In a calorimeter, heat lost by hot bodies = heat gained by cold bodies. Molar specific heats of gases: C_p > C_v.'),
     p('<b>Change of state.</b> Temperature stays constant while a substance melts or boils: Q = mL. Water: latent heat of fusion 3.33 × 10⁵ J/kg, vaporisation 22.6 × 10⁵ J/kg (why steam burns are worse than boiling water). Boiling point rises with pressure (pressure cooker); melting point of ice falls with pressure (regelation).'),
     p('<b>Conduction.</b> Heat current H = KA(T₁ − T₂)/L. Metals have high thermal conductivity K; air, wool and wood are poor conductors (insulators).'),
     p('<b>Convection and radiation.</b> Convection: bulk movement of fluid (sea breezes, trade winds). Radiation needs no medium. A blackbody absorbs and emits best. Stefan–Boltzmann law: power radiated P = σAT⁴ (eσAT⁴ for a real body). Wien’s law: λ_max T = constant (2.9 × 10⁻³ m K): hotter bodies glow bluer. Newton’s law of cooling: rate of cooling ∝ (T − T_surroundings) for small differences.')],
    ['ΔL = αLΔT, γ = 3α.', 'Water is densest at 4 °C.', 'Q = mcΔT; Q = mL at constant temperature.', 'H = KAΔT/L.', 'P = σAT⁴; λ_max T = constant.', 'Newton’s law of cooling for small temperature differences.'],
    box=['Q = mcΔT,  Q = mL', 'H = KA(T₁ − T₂)/L', 'P = eσAT⁴', 'λ_max T = 2.9 × 10⁻³ m K'],
    example=('How much heat turns 1 kg of ice at 0 °C into water at 20 °C? (L_f = 3.36 × 10⁵ J/kg, c = 4200 J/kg K)', 'Melting: Q₁ = mL = 3.36 × 10⁵ J.', 'Heating: Q₂ = mcΔT = 1 × 4200 × 20 = 0.84 × 10⁵ J.', 'Total = 4.2 × 10⁵ J.'),
    mistakes=['Temperature does not rise during melting or boiling.', 'Radiated power goes as T⁴ in kelvin, not °C.', 'Heat and temperature are different: a bath of warm water holds more heat than a red-hot pin.']))

L11P['thermodynamics'] = ('Thermodynamics deals with heat, work and internal energy; its laws limit how efficiently heat can become work.', lesson(
    'Heat given to a system increases its internal energy and does work, ΔQ = ΔU + ΔW (first law), and no engine can turn all heat into work (second law).',
    [p('<b>Zeroth law.</b> If A and B are each in thermal equilibrium with C, they are in equilibrium with each other: this is the basis of temperature and thermometers.'),
     p('<b>Internal energy, heat and work.</b> Internal energy U depends only on the state. Heat Q and work W depend on the path. Work by a gas W = ∫P dV, the area under a P–V curve.'),
     p('<b>First law.</b> ΔQ = ΔU + ΔW (heat in = rise in internal energy + work done by the gas). For an ideal gas ΔU = nC_vΔT. C_p − C_v = R (Mayer’s relation).'),
     PV,
     T([['Isothermal', 'T constant', 'ΔU = 0, Q = W = nRT ln(V₂/V₁)'], ['Adiabatic', 'Q = 0', 'PVᵞ = constant, W = (P₁V₁ − P₂V₂)/(γ − 1)'], ['Isochoric', 'V constant', 'W = 0, Q = ΔU'], ['Isobaric', 'P constant', 'W = PΔV'], ['Cyclic', 'returns to start', 'ΔU = 0, Q = W']], ['Process', 'Condition', 'Result']),
     p('<b>Second law.</b> Kelvin–Planck: no engine can convert all the heat it takes into work. Clausius: heat cannot flow by itself from a colder to a hotter body. Heat engine efficiency η = W/Q₁ = 1 − Q₂/Q₁. Refrigerator coefficient of performance = Q₂/W.'),
     p('<b>Carnot engine.</b> A reversible cycle of two isothermal and two adiabatic steps between a hot reservoir T₁ and a cold one T₂. Its efficiency η = 1 − T₂/T₁ is the greatest possible for any engine between those temperatures. Real processes are irreversible (friction, heat loss).')],
    ['Zeroth law defines temperature.', 'ΔQ = ΔU + ΔW.', 'Isothermal ΔU = 0; adiabatic Q = 0, PVᵞ = constant.', 'C_p − C_v = R.', 'η = 1 − Q₂/Q₁; Carnot η = 1 − T₂/T₁.'],
    box=['ΔQ = ΔU + ΔW', 'PVᵞ = constant (adiabatic)', 'η_Carnot = 1 − T₂/T₁', 'C_p − C_v = R'],
    example=('A Carnot engine works between 500 K and 300 K and takes 1000 J of heat per cycle. Find its efficiency and the work done.', 'η = 1 − 300/500 = 0.4.', 'W = ηQ₁ = 0.4 × 1000 = 400 J.', 'Heat rejected Q₂ = 600 J.'),
    mistakes=['Temperatures in the Carnot formula must be in kelvin.', 'In an isothermal process heat is exchanged even though temperature is constant.', 'Work and heat are not state functions; internal energy is.']))

L11P['kinetic-theory'] = ('The kinetic theory pictures a gas as many tiny molecules in random motion; it explains pressure, temperature and specific heats.', lesson(
    'Gas pressure comes from molecules hitting the walls, P = ⅓ρv²_rms, and temperature measures their average kinetic energy, ½mv² = (3/2)k_BT.',
    [p('<b>Ideal gas.</b> PV = nRT = Nk_BT, where R = 8.314 J/mol K and k_B = R/N_A = 1.38 × 10⁻²³ J/K. Boyle’s law (T fixed: PV constant), Charles’ law (P fixed: V ∝ T), Dalton’s law of partial pressures. Real gases behave ideally at low pressure and high temperature.'),
     p('<b>Assumptions.</b> Molecules are point-like, move randomly, collide elastically, and do not attract each other except during collisions; their number is very large.'),
     p('<b>Pressure.</b> P = ⅓nm v̄² = ⅓ρv²_rms, where n is the number per unit volume.'),
     p('<b>Temperature.</b> Average KE of a molecule = (3/2)k_BT, so absolute temperature is a measure of molecular KE. v_rms = √(3RT/M) = √(3k_BT/m). At the same temperature lighter molecules move faster (hydrogen escapes Earth’s atmosphere more easily).'),
     p('<b>Equipartition of energy.</b> Each degree of freedom gets ½k_BT. Monatomic gas: 3 (translational) → U = (3/2)RT per mole, C_v = (3/2)R, γ = 5/3. Diatomic (rigid): 5 → C_v = (5/2)R, γ = 7/5. Solids (Dulong–Petit): C = 3R.'),
     p('<b>Mean free path.</b> Average distance between collisions λ = 1/(√2 nπd²); it is longer in thinner gases and for smaller molecules.')],
    ['PV = nRT = Nk_BT.', 'P = ⅓ρv²_rms.', 'Average KE = (3/2)k_BT.', 'v_rms = √(3RT/M).', 'Equipartition: ½k_BT per degree of freedom.', 'Monatomic γ = 5/3; diatomic γ = 7/5.'],
    box=['P = ⅓ρv²_rms', 'KE_avg = (3/2)k_BT', 'v_rms = √(3RT/M)', 'λ = 1/(√2 nπd²)'],
    example=('By what factor does v_rms change if the absolute temperature of a gas is made four times larger?', 'v_rms ∝ √T.', '√4 = 2.', 'v_rms doubles.'),
    mistakes=['Use kelvin, not °C, in all gas formulas.', 'v_rms depends on molar mass M in kg/mol.', 'Average KE depends only on temperature, not on the kind of gas.']))

L11P['oscillations'] = ('Periodic motion repeats itself; simple harmonic motion is the basic kind, seen in springs and pendulums.', lesson(
    'In simple harmonic motion the restoring force is proportional to displacement, F = −kx, giving x = A sin(ωt + φ) with a period that does not depend on the amplitude.',
    [p('<b>Periodic and oscillatory motion.</b> Period T (time for one cycle), frequency ν = 1/T (Hz), angular frequency ω = 2πν.'),
     SHM,
     p('<b>Simple harmonic motion.</b> F = −kx and a = −ω²x, with ω = √(k/m). Displacement x = A cos(ωt + φ). Velocity v = ω√(A² − x²): greatest at the centre (ωA) and zero at the ends. Acceleration greatest (ω²A) at the ends and zero at the centre.'),
     p('<b>Energy in SHM.</b> KE = ½k(A² − x²), PE = ½kx², total E = ½kA² constant. KE and PE swap twice in each cycle.'),
     p('<b>Spring–mass system.</b> T = 2π√(m/k). Springs in series: 1/k = 1/k₁ + 1/k₂; in parallel: k = k₁ + k₂.'),
     p('<b>Simple pendulum.</b> For small angles T = 2π√(l/g), independent of mass and (small) amplitude. A seconds pendulum (T = 2 s) is about 1 m long. On the Moon (g/6) the same pendulum swings √6 times slower.'),
     p('<b>Damped and forced oscillations</b> (overview). Friction reduces the amplitude over time (damping). When a periodic force drives an oscillator at its natural frequency the amplitude grows large: resonance (soldiers break step on bridges).')],
    ['F = −kx; a = −ω²x.', 'v is greatest at the centre; a at the ends.', 'E = ½kA² stays constant.', 'Spring T = 2π√(m/k); pendulum T = 2π√(l/g).', 'Resonance when driving frequency = natural frequency.'],
    box=['x = A cos(ωt + φ)', 'v = ω√(A² − x²)', 'T = 2π√(m/k)', 'T = 2π√(l/g)'],
    example=('A 0.5 kg mass on a spring of k = 50 N/m oscillates with amplitude 0.1 m. Find the period and the maximum speed.', 'ω = √(k/m) = √100 = 10 rad/s.', 'T = 2π/ω ≈ 0.63 s.', 'v_max = ωA = 10 × 0.1 = 1 m/s.'),
    mistakes=['A pendulum’s period does not depend on the mass of the bob.', 'T = 2π√(l/g) is only for small swings.', 'At the extreme position velocity is zero but acceleration is greatest.']))

L11P['waves'] = ('Waves carry energy without carrying matter; their speed, superposition, standing waves, beats and the Doppler effect follow simple rules.', lesson(
    'A wave is a disturbance that travels: v = νλ; waves add by superposition, forming standing waves on strings and in pipes and beats when frequencies are close.',
    [p('<b>Kinds of waves.</b> Transverse (particles move at right angles to the wave: string, light) and longitudinal (particles move along the wave: sound). A travelling wave y = A sin(kx − ωt), with k = 2π/λ and ω = 2πν, and v = ω/k = νλ.'),
     p('<b>Speed.</b> On a stretched string v = √(T/μ) (T tension, μ mass per length). Sound in a fluid v = √(B/ρ); in a solid rod v = √(Y/ρ). Newton assumed isothermal compression (v = √(P/ρ), too low); Laplace correctly used adiabatic: v = √(γP/ρ) ≈ 331 m/s in air at 0 °C. Speed rises with temperature, not with pressure.'),
     p('<b>Superposition and reflection.</b> Waves meeting add their displacements. A wave reflected from a rigid end is inverted (phase change of π); from a free end it is not.'),
     STAND,
     p('<b>Standing waves.</b> String fixed at both ends: λ = 2L/n, frequencies νₙ = nv/2L (all harmonics). Closed pipe (one end closed): νₙ = (2n − 1)v/4L, only odd harmonics. Open pipe: νₙ = nv/2L, all harmonics. Nodes are spaced λ/2 apart.'),
     p('<b>Beats.</b> Two sounds of nearly equal frequencies ν₁ and ν₂ give a rising and falling loudness; beat frequency = |ν₁ − ν₂|. Used to tune instruments.'),
     p('<b>Doppler effect</b> (for reference). When source and listener approach, the heard frequency rises; when they move apart, it falls: ν′ = ν(v + v_o)/(v − v_s) for approach.')],
    ['v = νλ; transverse and longitudinal waves.', 'String: v = √(T/μ). Sound: v = √(γP/ρ).', 'Closed pipe: odd harmonics only; open pipe and string: all.', 'Beat frequency = |ν₁ − ν₂|.', 'Rigid-end reflection inverts the wave.'],
    box=['v = νλ', 'v = √(T/μ)', 'Closed pipe νₙ = (2n − 1)v/4L', 'Open pipe νₙ = nv/2L'],
    example=('A string 0.5 m long is fixed at both ends; waves travel on it at 100 m/s. Find its fundamental frequency.', 'Fundamental: λ = 2L = 1 m.', 'ν = v/λ = 100/1.', '= 100 Hz.'),
    mistakes=['Changing pressure at constant temperature does not change the speed of sound.', 'A closed pipe has no even harmonics.', 'Waves carry energy, not the medium itself.']))
