# Physics I: Mechanics

Mechanics is the base of Class 11 physics and carries the largest share of physics questions in JEE Main, NEET and the Air Force and Navy Agniveer tests. Learn each idea with its formula and the standard question it produces. Vectors are written in bold where needed; g is taken as 9.8 m/s² (or 10 m/s² when a question says so).

## Units, Dimensions and Errors

- **SI base units (7):** metre (length), kilogram (mass), second (time), ampere (current), kelvin (temperature), mole (amount of substance), candela (luminous intensity). Since 2019 all are defined from fixed constants (for example, the kilogram from Planck's constant).
- **Supplementary/derived:** radian and steradian (plane and solid angle); newton (kg m s⁻²), joule (N m), watt (J/s), pascal (N/m²), coulomb (A s), volt (W/A), ohm (V/A), farad (C/V), tesla (N A⁻¹ m⁻¹), weber (T m²), henry (Wb/A).
- **Useful non-SI units:** 1 light year ≈ 9.46 × 10¹⁵ m; 1 parsec ≈ 3.08 × 10¹⁶ m ≈ 3.26 ly; 1 AU ≈ 1.5 × 10¹¹ m; 1 ångström = 10⁻¹⁰ m; 1 fermi = 10⁻¹⁵ m; 1 eV = 1.6 × 10⁻¹⁹ J; 1 atm ≈ 1.013 × 10⁵ Pa; 1 horsepower ≈ 746 W.

**Dimensions** (M = mass, L = length, T = time, A = current, K = temperature):

| Quantity | Dimension | Quantity | Dimension |
|---|---|---|---|
| Force | [MLT⁻²] | Pressure, stress, Young's modulus, energy density | [ML⁻¹T⁻²] |
| Work, energy, torque | [ML²T⁻²] | Power | [ML²T⁻³] |
| Momentum, impulse | [MLT⁻¹] | Angular momentum, Planck's constant | [ML²T⁻¹] |
| Gravitational constant G | [M⁻¹L³T⁻²] | Surface tension, spring constant | [MT⁻²] |
| Coefficient of viscosity | [ML⁻¹T⁻¹] | Charge | [AT] |
| Potential difference | [ML²T⁻³A⁻¹] | Resistance | [ML²T⁻³A⁻²] |
| Capacitance | [M⁻¹L⁻²T⁴A²] | Magnetic field B | [MT⁻²A⁻¹] |
| Inductance | [ML²T⁻²A⁻²] | Permittivity ε₀ | [M⁻¹L⁻³T⁴A²] |

- **Uses of dimensional analysis:** checking whether an equation is dimensionally consistent; converting units (n₂ = n₁[M₁/M₂]ᵃ[L₁/L₂]ᵇ[T₁/T₂]ᶜ); deriving a relation when a quantity depends on a product of powers (e.g. the period of a pendulum T ∝ √(l/g)).
- **Limits:** cannot find dimensionless constants (2π, ½), cannot handle sums of terms or functions like sin, log, eˣ (their arguments must be dimensionless), cannot separate quantities with the same dimensions (work and torque).
- **Handy combinations:** √(LC) and RC and L/R have dimensions of **time**; 1/√(μ₀ε₀) is a **speed** (c); E/B is a speed; h/e has dimensions of magnetic flux.

**Significant figures and errors**

- All non-zero digits count; zeros between them count; leading zeros do not; trailing zeros after a decimal point count (2.300 has 4).
- Sums and differences: keep the least number of **decimal places**; products and quotients: keep the least number of **significant figures**.
- **Absolute error** Δa; **relative error** Δa/a; **percentage error** × 100.
- Error propagation: for Z = A ± B, ΔZ = ΔA + ΔB (absolute errors add); for Z = AᵖBᵠ/Cʳ, ΔZ/Z = p ΔA/A + q ΔB/B + r ΔC/C (relative errors add, weighted by powers). Errors always add, never subtract.
- **Least count:** vernier calliper LC = 1 MSD − 1 VSD (typically 0.01 cm); screw gauge LC = pitch ÷ number of circular-scale divisions (typically 0.001 cm). **Zero error** is subtracted from the reading (positive zero error is subtracted; negative is added).

**Traps.** Planck's constant and angular momentum share dimensions; so do work, energy and torque; stress, pressure and modulus. Percentage error in r³ is three times that in r.

!!! note "Asked in past papers"
    JEE Main has asked a units or dimensions question in almost every shift: finding the dimensions of a combination of constants, checking which pair has the same dimensions, finding the percentage error in a quantity like g = 4π²l/T², and reading a vernier or screw gauge with zero error. Air Force and Navy papers ask SI units and simple dimension matching.

## Kinematics: Motion in a Straight Line

- **Distance** is path length (scalar); **displacement** is the shortest directed separation (vector). |displacement| ≤ distance.
- Average velocity = total displacement ÷ total time; average speed = total distance ÷ total time. Instantaneous velocity v = dx/dt; acceleration a = dv/dt = v dv/dx.
- **Equations for constant acceleration:** v = u + at; s = ut + ½at²; v² = u² + 2as; distance in the nth second sₙ = u + a(2n − 1)/2.
- **Free fall** (u = 0, a = g): v = gt, h = ½gt², v = √(2gh). Distances in successive equal seconds are in the ratio **1 : 3 : 5 : 7…** (Galileo's law of odd numbers).
- **Thrown up with speed u:** time to top u/g, maximum height u²/2g, total time of flight 2u/g, returns with the same speed. A body thrown down from a height and one thrown up with the same speed hit the ground with the same speed.
- **Graphs:** slope of x–t = velocity; slope of v–t = acceleration; **area under v–t = displacement**; area under a–t = change in velocity. A parabola on the x–t graph means constant non-zero acceleration.
- **Relative velocity:** v_AB = v_A − v_B. Two bodies moving towards each other close the gap at the sum of speeds; in the same direction, at the difference.
- **Variable acceleration:** integrate. If a depends on v, use a = dv/dt; if on x, use a = v dv/dx.

**Traps.** Average speed for equal distances at v₁ and v₂ is 2v₁v₂/(v₁ + v₂), not their average; for equal times it is (v₁ + v₂)/2. Speed can be constant while velocity changes (circular motion).

!!! note "Asked in past papers"
    Graph reading (which v–t graph matches a ball thrown up and caught; displacement from the area), the ratio of distances in successive seconds, and stopping-distance questions (stopping distance ∝ u²) are frequent in JEE Main and NEET.

## Motion in a Plane and Projectile Motion

- **Vectors:** resultant of A and B at angle θ: R = √(A² + B² + 2AB cos θ), direction tan α = B sin θ/(A + B cos θ). Maximum A + B (θ = 0), minimum |A − B| (θ = 180°).
- **Dot product** A·B = AB cos θ (work, power, flux); **cross product** |A × B| = AB sin θ, direction by the right-hand rule (torque, angular momentum, force on a charge). A·B = 0 means perpendicular; A × B = 0 means parallel.
- Components: unit vectors î, ĵ, k̂; î × ĵ = k̂, ĵ × k̂ = î, k̂ × î = ĵ.
- **Projectile from ground** (speed u at angle θ):
    - time of flight T = 2u sin θ/g; maximum height H = u² sin²θ/2g; horizontal range R = u² sin 2θ/g.
    - **Range is maximum at 45°** (R_max = u²/g, when H = R/4). Angles θ and (90° − θ) give the **same range**.
    - Path is a parabola: y = x tan θ − gx²/(2u² cos²θ). At the top, velocity = u cos θ (horizontal), acceleration = g (down).
    - R = 4H cot θ; H/T² = g/8 (independent of u and θ).
- **Horizontal projection from height h:** time √(2h/g), range u√(2h/g); all bodies dropped or thrown horizontally from the same height land at the same time.
- **Uniform circular motion:** angular speed ω = 2π/T = v/r; **centripetal acceleration a = v²/r = ω²r**, directed towards the centre; it changes direction, not speed. **Non-uniform circular motion** adds a tangential acceleration; net a = √(a_c² + a_t²).
- **River–boat problems:** to cross in the shortest time, head straight across (time d/v_boat); to reach directly opposite, head upstream at sin θ = v_river/v_boat (possible only if v_boat > v_river).
- **Rain–man problems:** the umbrella is held along the velocity of rain relative to the man.

!!! note "Asked in past papers"
    Ratios of range, height and time for two projectiles, the angle for which range equals height (tan θ = 4), projectile equations given as y = ax − bx², and relative-velocity problems (boat, rain) recur in JEE Main; NEET asks centripetal acceleration and the range at complementary angles.

## Laws of Motion and Friction

- **Newton's first law:** a body continues at rest or uniform motion unless a net external force acts (inertia). Frames where it holds are **inertial frames**.
- **Second law:** F = dp/dt = ma (for constant mass). **Impulse** J = FΔt = Δp (area under the F–t graph). Catching a ball with moving hands increases Δt and reduces force.
- **Third law:** forces come in equal and opposite pairs acting on **different bodies**, so they never cancel each other.
- **Conservation of momentum:** with no external force, total momentum is constant (gun recoil: m v = M V; rocket propulsion; explosions).
- **Free-body diagram method:** isolate each body, draw all forces (weight, normal, tension, friction, applied), choose axes, write ΣF = ma for each, solve.
- **Connected bodies:** two masses on a light string over a frictionless pulley (Atwood machine): a = (m₁ − m₂)g/(m₁ + m₂), T = 2m₁m₂g/(m₁ + m₂).
- **Apparent weight in a lift:** accelerating up, N = m(g + a); down, N = m(g − a); free fall, N = 0 (weightlessness).
- **Pseudo force** −ma acts in a non-inertial (accelerating) frame; use it only when you analyse from that frame.
- **Friction:** static friction adjusts up to f_s(max) = μ_s N; kinetic f_k = μ_k N with μ_k < μ_s. Friction is independent of contact area. **Rolling friction** is much smaller than sliding friction.
    - **Angle of friction:** tan λ = μ_s. **Angle of repose:** a block just slides when tan θ = μ_s.
    - On a rough incline: a = g(sin θ − μ cos θ) sliding down; force to push it up at constant speed F = mg(sin θ + μ cos θ).
- **Circular motion dynamics:** the net inward force supplies mv²/r.
    - Car on a flat road: v_max = √(μrg). **Banked road** (no friction): tan θ = v²/rg; with friction v_max = √[rg(μ + tan θ)/(1 − μ tan θ)].
    - **Vertical circle** (string): minimum speed at the lowest point √(5gr) and at the top √(gr) to complete the circle; tension difference between bottom and top = 6mg.
    - Cyclist leans by tan θ = v²/rg.

**Traps.** Normal force is not always mg (incline, lift, extra push). Static friction is not always μN; it equals only what is needed.

!!! note "Asked in past papers"
    Blocks in contact or connected by strings, lift problems, the minimum force to hold a block against a wall, banking angles and the vertical circle are favourites in JEE Main and NEET. Agniveer papers ask the three laws with everyday examples (recoil, seat belts, a horse pulling a cart).

## Work, Energy and Power; Collisions

- **Work** W = F·s = Fs cos θ; for variable force W = ∫F·ds (area under the F–x graph). Work is zero when force ⟂ displacement (centripetal force, normal force on a level road).
- **Kinetic energy** K = ½mv² = p²/2m. **Work–energy theorem:** net work = change in KE (true for all forces).
- **Potential energy:** gravitational mgh (near Earth); spring ½kx²; F = −dU/dx. Equilibrium where dU/dx = 0: stable if U is minimum, unstable if maximum, neutral if flat.
- **Conservative forces** (gravity, spring, electrostatic): work is path-independent and zero around a closed loop. Friction and air drag are **non-conservative**.
- **Conservation of mechanical energy** holds when only conservative forces do work: K + U = constant.
- **Power** P = dW/dt = F·v; average power = work ÷ time. 1 kWh = 3.6 × 10⁶ J.
- **Collisions:** momentum is always conserved (no external force); kinetic energy is conserved only in **elastic** collisions.
    - **Coefficient of restitution** e = (relative speed of separation) ÷ (relative speed of approach); e = 1 elastic, 0 < e < 1 inelastic, e = 0 perfectly inelastic (bodies stick).
    - 1D elastic: v₁ = [(m₁ − m₂)u₁ + 2m₂u₂]/(m₁ + m₂), v₂ = [(m₂ − m₁)u₂ + 2m₁u₁]/(m₁ + m₂). **Equal masses exchange velocities.** A light body hitting a very heavy one at rest rebounds with the same speed.
    - Perfectly inelastic: common velocity v = (m₁u₁ + m₂u₂)/(m₁ + m₂); KE lost = m₁m₂(u₁ − u₂)²/[2(m₁ + m₂)].
    - Ball dropped from h with restitution e rises to e²h after the first bounce.
- **Spring–block:** maximum compression when a block of speed v hits a spring: ½kx² = ½mv². Springs in series: 1/k = 1/k₁ + 1/k₂; in parallel: k = k₁ + k₂. Cutting a spring into n equal parts makes each part n times stiffer.

!!! note "Asked in past papers"
    Work from an F–x graph, power of a pump or engine, energy at the top and bottom of a loop, elastic collisions between equal masses, the fraction of KE lost in a sticking collision and the height after bounces all recur in JEE Main and NEET.

## Centre of Mass and Rotational Motion

- **Centre of mass:** x_cm = Σmᵢxᵢ/Σmᵢ. For a uniform rod at its midpoint; semicircular ring 2R/π from the centre; semicircular disc 4R/3π; solid hemisphere 3R/8; hollow hemisphere R/2; solid cone h/4 from the base. Internal forces do not move the centre of mass.
- **Rotational kinematics:** ω = dθ/dt, α = dω/dt; ω = ω₀ + αt, θ = ω₀t + ½αt², ω² = ω₀² + 2αθ; v = ωr, a_t = αr.
- **Torque** τ = r × F, |τ| = rF sin θ. **Equilibrium:** ΣF = 0 and Στ = 0 (ladder, see-saw, beam problems).
- **Moment of inertia** I = Σmr² (rotational inertia; depends on the axis).

| Body (mass M) | Axis | I |
|---|---|---|
| Thin ring, radius R | through centre ⟂ plane | MR² |
| Disc | through centre ⟂ plane | MR²/2 |
| Thin rod, length L | through centre ⟂ rod | ML²/12 |
| Thin rod | through one end ⟂ rod | ML²/3 |
| Solid sphere | diameter | 2MR²/5 |
| Hollow sphere | diameter | 2MR²/3 |
| Solid cylinder | own axis | MR²/2 |
| Ring | diameter | MR²/2 |
| Disc | diameter | MR²/4 |

- **Parallel axis theorem:** I = I_cm + Md². **Perpendicular axis theorem** (plane bodies only): I_z = I_x + I_y. **Radius of gyration** k: I = Mk².
- **Dynamics:** τ = Iα; angular momentum L = Iω = r × p; τ = dL/dt. **Conservation of angular momentum:** with no external torque, Iω is constant (a skater pulling in her arms spins faster; a diver tucks to rotate faster).
- **Rotational KE** ½Iω²; work by torque W = τθ; power P = τω.
- **Rolling without slipping:** v = ωR; total KE = ½mv²(1 + k²/R²).
    - Down an incline of height h: v = √[2gh/(1 + k²/R²)], a = g sin θ/(1 + k²/R²). Order of arrival: **solid sphere (k²/R² = 2/5) first**, then disc/solid cylinder (1/2), hollow sphere (2/3), ring (1) last. A sliding block (no rolling) beats them all.
    - Fraction of KE that is rotational: for a disc 1/3, ring 1/2, solid sphere 2/7.
- **Analogy:** mass ↔ moment of inertia, force ↔ torque, linear momentum ↔ angular momentum, F = ma ↔ τ = Iα.

!!! note "Asked in past papers"
    Rotational motion is among the most-asked JEE Main chapters (27 questions across the 2025 shifts) and leads NEET physics. Typical questions: I of composite bodies using parallel/perpendicular axes, rolling bodies racing down an incline, angular momentum conservation (a person walking on a rotating platform, a ring placed on a turntable), torque on a beam, and the centre of mass of a body with a hole cut out.

## Gravitation: Fields, Orbits and Escape Velocity

- **Newton's law of gravitation:** F = Gm₁m₂/r², G = 6.67 × 10⁻¹¹ N m² kg⁻². Gravity is always attractive, acts along the line joining centres, and is the weakest fundamental force.
- **Acceleration due to gravity:** g = GM/R² ≈ 9.8 m/s².
    - With height h (h ≪ R): g' ≈ g(1 − 2h/R); exact g' = g R²/(R + h)².
    - With depth d: g' = g(1 − d/R); **g = 0 at the centre**.
    - With latitude (rotation): g' = g − ω²R cos²λ; least at the equator, greatest at the poles. If Earth stopped rotating, g at the equator would rise slightly.
- **Gravitational field** E = GM/r² outside a sphere; inside a uniform solid sphere E = GMr/R³ (rises linearly to the surface); inside a hollow shell E = 0.
- **Gravitational potential** V = −GM/r; potential energy U = −GMm/r (zero at infinity).
- **Escape velocity** vₑ = √(2GM/R) = √(2gR) ≈ **11.2 km/s** for Earth; independent of the mass of the body and the direction of launch.
- **Orbital velocity** close to the surface v₀ = √(gR) ≈ 7.9 km/s; vₑ = √2 v₀. At radius r: v₀ = √(GM/r), independent of the satellite's mass.
- **Energy of a satellite:** KE = GMm/2r, PE = −GMm/r, total E = −GMm/2r (negative: bound). **Binding energy** = GMm/2r.
- **Kepler's laws:** (1) orbits are ellipses with the Sun at a focus; (2) the line from the Sun sweeps equal areas in equal times (angular momentum conservation; faster at perihelion); (3) **T² ∝ r³** (a³ for the semi-major axis).
- **Geostationary satellite:** period 24 h, above the equator, moving west to east, at about 36,000 km altitude (radius ≈ 42,000 km); used for communication. **Polar satellites** (≈ 500–800 km) pass over the poles; used for remote sensing.
- **Weightlessness** in an orbiting satellite: everything falls freely together.

!!! note "Asked in past papers"
    Variation of g with height and depth (the height at which g equals g at a given depth: h = d/2 for small values), escape and orbital velocity ratios, satellite energies and Kepler's third law are repeated in JEE Main and NEET; Agniveer papers ask escape velocity and geostationary orbit facts.
