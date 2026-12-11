# RRB JE Mechanical Engineering: Core Concepts

These notes are for candidates preparing for the Technical Abilities paper (Mechanical branch) of RRB Junior Engineer CBT 2, at diploma and JE level. They gather the core definitions, formulas and standard values from eight areas that the exam draws on again and again: engineering mechanics, strength of materials, thermodynamics, IC engines and refrigeration, fluid mechanics and machinery, theory of machines, machine design and materials, and manufacturing with metrology. Each section closes with the traps that cost marks most often.

## RRB JE Mechanical: Engineering Mechanics Essentials

Engineering mechanics studies forces on bodies at rest (statics) and in motion (dynamics). Almost every other mechanical subject builds on it.

### Forces and equilibrium

- **Parallelogram law**: two forces P and Q at angle θ give a resultant R = √(P² + Q² + 2PQ cos θ).
- **Lami's theorem**: when three concurrent forces keep a body in equilibrium, each force is proportional to the sine of the angle between the other two: P/sin α = Q/sin β = R/sin γ.
- **Conditions of equilibrium** for coplanar forces: ΣFx = 0, ΣFy = 0 and ΣM = 0.
- **Couple**: two equal, opposite, parallel forces. A couple produces pure rotation, and its moment is the same about every point.
- **Varignon's theorem**: the moment of the resultant about a point equals the sum of the moments of the components about that point.

Worked example: forces of 30 N and 40 N act at a point at 90° to each other. R = √(30² + 40²) = 50 N, inclined at tan⁻¹(30/40) ≈ 36.87° to the 40 N force.

### Friction

- Limiting friction F = μN, where μ is the coefficient of friction and N is the normal reaction.
- **Angle of friction** φ satisfies tan φ = μ. The **angle of repose** (the steepest incline on which a body rests without sliding) equals the angle of friction.
- Static friction is greater than kinetic friction, and rolling friction is much smaller than sliding friction.
- Friction does not depend on the apparent area of contact (within ordinary limits).

### Centroid and moment of inertia

| Shape | Centroid position | Area MI about centroidal axis |
|---|---|---|
| Rectangle b × d | d/2 from base | bd³/12 (about base: bd³/3) |
| Triangle base b, height h | h/3 from base | bh³/36 (about base: bh³/12) |
| Circle of diameter d | centre | πd⁴/64 (polar: πd⁴/32) |
| Semicircle of radius r | 4r/(3π) from diameter | about 0.11r⁴ |

- **Parallel axis theorem**: I = I_G + Ah², where h is the distance between the axes.
- **Perpendicular axis theorem** (plane areas): Iz = Ix + Iy.
- Radius of gyration k = √(I/A).
- Mass moments of inertia: thin rod about its centre ML²/12 (about one end ML²/3); disc ½MR²; ring MR²; solid sphere (2/5)MR².

### Dynamics

- Equations of motion: v = u + at, s = ut + ½at², v² = u² + 2as.
- **Projectile** launched at speed u and angle θ: time of flight 2u sin θ/g, maximum height u² sin²θ/(2g), range u² sin 2θ/g. Range is maximum at θ = 45°, and complementary angles (such as 30° and 60°) give the same range.
- **D'Alembert's principle** turns a dynamics problem into a statics one by adding an inertia force −ma.
- **Coefficient of restitution** e = (velocity of separation)/(velocity of approach). e = 1 for a perfectly elastic impact, e = 0 for a perfectly plastic one.
- Work-energy principle: net work done equals the change in kinetic energy.

Worked example: a ball is projected at 20 m/s at 45° (g = 9.81 m/s²). Range = 20² × sin 90°/9.81 ≈ 40.77 m. Maximum height = 20² × (0.5)/(2 × 9.81) ≈ 10.19 m.

### Simple lifting machines

- Mechanical advantage MA = W/P (load/effort). Velocity ratio VR = distance moved by effort / distance moved by load.
- Efficiency η = MA/VR. An ideal machine has MA = VR.
- **Law of a machine**: P = mW + C, a straight-line relation between effort and load.
- A machine is **self-locking** (irreversible) when its efficiency is less than 50%. The load then does not run back when the effort is removed. A screw jack is the usual example.
- Maximum efficiency of a screw jack = (1 − sin φ)/(1 + sin φ).

### Trusses

- A perfect plane truss satisfies m = 2j − 3, where m is the number of members and j the number of joints.
- Trusses are solved by the method of joints or the method of sections. A member that carries no load is a zero-force member.

### Common traps

- Lami's theorem uses the angle opposite each force, which is the angle between the other two forces.
- The MI of a triangle about its base (bh³/12) is three times its MI about the centroidal axis (bh³/36).
- Self-locking is defined by efficiency below 50%, not by a low mechanical advantage.

## RRB JE Mechanical: Strength of Materials Formulas

Strength of materials (mechanics of solids) relates the loads on a member to the stresses, strains and deflections inside it.

### Stress, strain and elastic constants

- Normal stress σ = P/A. Linear strain ε = δL/L. **Hooke's law**: σ = Eε within the elastic limit.
- Elongation of a bar: δL = PL/(AE).
- Shear stress τ = G × shear strain, where G is the modulus of rigidity.
- **Poisson's ratio** ν = lateral strain/longitudinal strain. It is about 0.25 to 0.33 for most metals and cannot exceed 0.5.
- Relations between the constants: E = 2G(1 + ν) = 3K(1 − 2ν), and E = 9KG/(3K + G).
- **Thermal stress** in a fully restrained bar: σ = EαΔT.
- Strain energy stored: U = σ²V/(2E). A load applied suddenly produces twice the stress of the same load applied gradually.

Worked example: a steel rod of 20 mm diameter and 2 m length carries 31.416 kN (E = 200 GPa). Area = π/4 × 20² ≈ 314.16 mm², so stress = 31,416/314.16 ≈ 100 N/mm². Strain = 100/200,000 = 0.0005, and elongation = 0.0005 × 2000 = 1 mm.

### Principal stresses

- For a plane element with σx, σy and shear τ: σ1,2 = (σx + σy)/2 ± √[((σx − σy)/2)² + τ²].
- Maximum shear stress = (σ1 − σ2)/2. It acts on planes at 45° to the principal planes.
- In **Mohr's circle**, the centre lies at (σx + σy)/2 and the radius equals the maximum shear stress.

### Shear force and bending moment

| Beam and load | Maximum bending moment | Maximum deflection |
|---|---|---|
| Cantilever, point load W at free end | WL (at fixed end) | WL³/(3EI) |
| Cantilever, UDL w over whole span | wL²/2 (at fixed end) | wL⁴/(8EI) |
| Simply supported, central point load W | WL/4 (at centre) | WL³/(48EI) |
| Simply supported, UDL w over whole span | wL²/8 (at centre) | 5wL⁴/(384EI) |

- Bending moment is maximum where the shear force is zero or changes sign.
- A **point of contraflexure** is where the bending moment changes sign. It occurs in overhanging and fixed beams.

### Bending and shear stresses in beams

- **Bending equation**: M/I = σ/y = E/R.
- Section modulus Z = I/y_max. For a rectangle Z = bd²/6, and for a solid circle Z = πd³/32.
- Maximum shear stress: 1.5 times the average for a rectangular section and 4/3 times the average for a solid circular section.

Worked example: a simply supported beam of 4 m span carries a UDL of 5 kN/m. M_max = 5 × 4²/8 = 10 kN·m. For a 100 mm × 200 mm rectangular section, Z = 100 × 200²/6 ≈ 666,667 mm³, so σ = 10 × 10⁶/666,667 = 15 N/mm².

### Torsion of shafts

- **Torsion equation**: T/J = τ/r = Gθ/L.
- Polar moment: J = πd⁴/32 for a solid shaft and π(D⁴ − d⁴)/32 for a hollow shaft.
- For a solid shaft, τ_max = 16T/(πd³).
- Power transmitted: P = 2πNT/60 (N in rpm, T in N·m, P in W).
- A hollow shaft is stronger and stiffer than a solid shaft of the same weight.

### Columns

- **Euler's buckling load**: P = π²EI/Le², valid for long columns.
- Effective length Le: both ends hinged, L; one end fixed and the other free, 2L; both ends fixed, L/2; one end fixed and the other hinged, L/√2.
- Slenderness ratio = Le/k. The **Rankine-Gordon formula** covers short and intermediate columns.

### Thin cylinders and springs

- Thin cylinder: hoop stress pd/(2t), longitudinal stress pd/(4t). Hoop stress is twice the longitudinal stress, so a cylinder bursts along its length.
- Thin sphere: stress pd/(4t) in every direction.
- Close-coiled helical spring: deflection δ = 8WD³n/(Gd⁴), spring index C = D/d. The Wahl factor corrects for curvature and direct shear.

Worked example: a thin cylinder of 1000 mm diameter and 10 mm wall carries 2 N/mm² internal pressure. Hoop stress = 2 × 1000/(2 × 10) = 100 N/mm², and longitudinal stress = 50 N/mm².

### Common traps

- The cantilever with a UDL has its maximum moment at the fixed end, not at mid-span.
- Euler's formula fails for short columns, which crush before they buckle.
- Poisson's ratio of 0.5 means the material is incompressible (K becomes infinite).

## RRB JE Mechanical: Thermodynamics Laws and Gas Power Cycles

Thermodynamics deals with energy, heat and work and how they change from one form to another.

### Basic terms

- **System types**: closed (mass fixed, energy crosses), open (mass and energy cross), isolated (neither crosses).
- **Properties**: intensive properties (pressure, temperature) do not depend on mass. Extensive properties (volume, energy) do. Heat and work are path functions, not properties.
- Ideal gas: pV = mRT. For air R = 287 J/kg·K, cp ≈ 1.005 kJ/kg·K, cv ≈ 0.718 kJ/kg·K and γ = cp/cv ≈ 1.4. Also cp − cv = R.

### Laws of thermodynamics

- **Zeroth law**: two bodies each in thermal equilibrium with a third are in equilibrium with each other. It is the basis of temperature measurement.
- **First law**: energy is conserved. For a closed system, Q = ΔU + W. For a cycle, ∮δQ = ∮δW. A perpetual motion machine of the first kind is impossible.
- **Second law**: the Kelvin-Planck statement says no engine working in a cycle can turn all the heat it receives into work. The Clausius statement says heat cannot flow by itself from a colder to a hotter body. A perpetual motion machine of the second kind is impossible.
- **Entropy**: dS = δQ_rev/T. The entropy of an isolated system never decreases.
- **Third law**: the entropy of a perfect crystal at absolute zero is zero.

### Work in common processes

| Process | Law | Work done |
|---|---|---|
| Constant volume (isochoric) | V = constant | 0 |
| Constant pressure (isobaric) | p = constant | p(V2 − V1) |
| Isothermal | pV = constant | p1V1 ln(V2/V1) |
| Adiabatic (reversible) | pV^γ = constant | (p1V1 − p2V2)/(γ − 1) |
| Polytropic | pV^n = constant | (p1V1 − p2V2)/(n − 1) |

- In a reversible adiabatic (isentropic) process, entropy stays constant.
- In a throttling process, enthalpy stays constant.

### Carnot cycle

- Two reversible isothermal and two reversible adiabatic processes.
- Efficiency η = 1 − T_L/T_H, with temperatures in kelvin. No engine working between the same two temperatures can be more efficient.

Worked example: between 527°C (800 K) and 27°C (300 K), η = 1 − 300/800 = 0.625, or 62.5%.

### Otto, Diesel and Dual cycles

- **Otto cycle** (petrol/SI engines): heat is added at constant volume. η = 1 − 1/r^(γ−1), where r is the compression ratio. Efficiency depends only on r and γ.
- **Diesel cycle** (CI engines): heat is added at constant pressure. η = 1 − [1/r^(γ−1)] × [(ρ^γ − 1)/(γ(ρ − 1))], where ρ is the cut-off ratio. Efficiency falls as the cut-off ratio rises.
- **Dual (limited pressure) cycle**: heat is added partly at constant volume and partly at constant pressure.
- For the **same compression ratio and heat input**: η Otto > η Dual > η Diesel.
- For the **same maximum pressure and temperature**: η Diesel > η Dual > η Otto.

Worked examples: an Otto cycle with r = 8 and γ = 1.4 has η = 1 − 1/8^0.4 ≈ 56.5%. A Diesel cycle with r = 16 and ρ = 2 has η ≈ 61.4%.

### Rankine cycle (steam power plants)

- Processes: pump compresses water, boiler adds heat at constant pressure, turbine expands steam, condenser rejects heat at constant pressure.
- η = (turbine work − pump work)/heat supplied. Pump work is small because liquid has a tiny specific volume.
- Efficiency rises with higher boiler pressure, superheating, lower condenser pressure, **reheating** (which also reduces moisture at turbine exit) and **regenerative feed heating**.
- Critical point of water: about 221 bar and 374°C, where the latent heat becomes zero.

### Brayton (Joule) cycle (gas turbines)

- Two isentropic and two constant-pressure processes.
- η = 1 − 1/rp^((γ−1)/γ), where rp is the pressure ratio.
- Work output is maximum at an optimum pressure ratio rp = (T_max/T_min)^(γ/(2(γ−1))).
- Regeneration, intercooling and reheating improve performance. Open-cycle gas turbines are used in aircraft and peaking power plants.

### Common traps

- Always convert temperatures to kelvin before using the Carnot formula.
- The order of Otto, Diesel and Dual efficiency reverses depending on whether the comparison is at equal compression ratio or equal maximum pressure.
- Enthalpy, not entropy, is constant in throttling.

## RRB JE Mechanical: IC Engines, Refrigeration and Air Conditioning

### IC engine basics

- **Four-stroke engine**: suction, compression, power and exhaust. One power stroke every two crankshaft revolutions.
- **Two-stroke engine**: one power stroke every revolution. Ports replace valves, and fresh charge pushes out exhaust gas (**scavenging**). Simpler and lighter, but fuel consumption and emissions are higher.
- **SI (petrol) engines** use a spark plug and work on the Otto cycle. Compression ratio is roughly 6 to 12.
- **CI (diesel) engines** inject fuel into hot compressed air, which ignites it. They work on the Diesel cycle with compression ratios of roughly 14 to 22.
- Swept volume Vs = (π/4)D²L. Compression ratio r = (Vs + Vc)/Vc, where Vc is the clearance volume.

Worked example: a cylinder of 100 mm bore and 120 mm stroke has swept volume = π/4 × 10² × 12 ≈ 942.5 cm³ (cc).

### Engine performance

- Brake power BP = 2πNT/60. Indicated power IP = pm × L × A × n × k/60, where pm is the indicated mean effective pressure, L the stroke, A the piston area, k the number of cylinders, and n the power strokes per minute per cylinder: n = N/2 for a four-stroke engine and n = N for a two-stroke engine (N in rpm).
- Frictional power = IP − BP. Mechanical efficiency = BP/IP.
- Brake thermal efficiency = BP/(fuel mass rate × calorific value).
- **Specific fuel consumption** (bsfc) = fuel used per unit brake power per hour. Lower is better.
- **Morse test** finds the IP of a multi-cylinder engine by cutting out one cylinder at a time.

### Combustion and knocking

- **SI engine knock (detonation)**: the last part of the charge ignites by itself before the flame front reaches it. It is reduced by lower compression ratio, retarded spark, lower intake temperature and higher **octane number** fuel. The octane scale uses iso-octane (100) and n-heptane (0).
- **CI engine knock**: a long ignition delay lets too much fuel collect before burning. It is reduced by higher compression ratio, higher intake temperature and higher **cetane number** fuel. The cetane scale uses n-cetane (100) and alpha-methylnaphthalene (0).
- The factors that cut knock in an SI engine tend to raise it in a CI engine, and the reverse.
- Common firing order for a four-cylinder in-line engine: 1-3-4-2.
- **Supercharging** forces more air into the cylinder to raise power. A **turbocharger** is a supercharger driven by an exhaust gas turbine.

### Refrigeration fundamentals

- **1 tonne of refrigeration (TR)** = heat removal of 210 kJ/min, about 3.5 kW.
- **Coefficient of performance**: COP = refrigerating effect/work input. It can be greater than 1.
- Carnot refrigerator: COP = T_L/(T_H − T_L). Carnot heat pump: COP = T_H/(T_H − T_L) = COP_refrigerator + 1.

Worked example: a Carnot refrigerator works between −23°C (250 K) and 27°C (300 K). COP = 250/50 = 5. As a heat pump between the same limits, COP = 300/50 = 6.

### Vapour compression and vapour absorption systems

- **Vapour compression cycle**: compressor (low-pressure vapour to high-pressure vapour), condenser (rejects heat), expansion valve (throttling, enthalpy constant), evaporator (absorbs heat from the space to be cooled).
- Subcooling the liquid and moderate superheating of the vapour raise the refrigerating effect.
- **Vapour absorption system** replaces the compressor with an absorber, pump and generator, and runs mainly on heat. Pairs: ammonia (refrigerant) with water (absorbent), and water (refrigerant) with lithium bromide (absorbent), the latter used in air conditioning.
- **Refrigerant numbering**: inorganic refrigerants are 700 plus molecular weight, so ammonia is R-717, water R-718 and carbon dioxide R-744. R-12 is a CFC that damages the ozone layer. R-134a is an HFC with zero ozone depletion potential. Ammonia is efficient but toxic, so it suits industrial plants and cold storage.

### Psychrometry and air conditioning

- **Dry bulb temperature** (DBT) is the ordinary air temperature. **Wet bulb temperature** (WBT) is read by a thermometer with a wet wick. **Dew point** (DPT) is the temperature at which moisture starts to condense.
- For unsaturated air, DBT > WBT > DPT. At saturation (100% relative humidity) all three are equal.
- **Relative humidity** = actual vapour pressure/saturation vapour pressure at the same temperature.
- **Specific humidity** ω = 0.622 pv/(p − pv) kg of vapour per kg of dry air.
- **Sensible heat factor** SHF = sensible heat/(sensible + latent heat).
- Summer air conditioning needs **cooling and dehumidification**. Winter air conditioning needs **heating and humidification**.
- The **bypass factor** of a coil is the fraction of air that passes through without touching the coil surface. A lower bypass factor means a more effective coil.
- Human comfort is commonly taken as roughly 22 to 25°C DBT with 40 to 60% relative humidity.

### Common traps

- COP is a ratio, so values above 1 are normal and not a mistake.
- The expansion valve keeps enthalpy constant, not entropy.
- Octane rating belongs to petrol (SI) engines and cetane rating to diesel (CI) engines.

## RRB JE Mechanical: Fluid Mechanics, Pumps and Hydraulic Turbines

### Fluid properties

- Density of water is 1000 kg/m³. Specific gravity = density of fluid/density of water.
- **Newton's law of viscosity**: τ = μ du/dy. Fluids that obey it (water, air) are Newtonian.
- Dynamic viscosity μ is in Pa·s (1 poise = 0.1 Pa·s). Kinematic viscosity ν = μ/ρ is in m²/s (1 stoke = 10⁻⁴ m²/s).
- Viscosity of liquids falls as temperature rises. Viscosity of gases rises as temperature rises.
- **Surface tension** causes capillary rise h = 4σ cos θ/(ρgd). Mercury shows capillary fall because its contact angle with glass is more than 90°.

### Fluid statics

- Hydrostatic pressure p = ρgh. Standard atmospheric pressure is 101.325 kPa, equal to 760 mm of mercury or about 10.3 m of water.
- Absolute pressure = gauge pressure + atmospheric pressure.
- **Pascal's law**: pressure at a point in a fluid at rest acts equally in all directions. The hydraulic press works on it.
- The total pressure on an immersed plane surface acts at the **centre of pressure**, which lies below the centroid: h_cp = h̄ + I_G/(Ah̄).
- **Buoyancy**: the upward force equals the weight of fluid displaced (Archimedes). A floating body is stable when its **metacentric height** GM is positive (metacentre above the centre of gravity).

Worked example: pressure at 10 m depth in water = 1000 × 9.81 × 10 = 98,100 Pa, about 98.1 kPa gauge.

### Fluid kinematics and dynamics

- **Continuity equation**: Q = A1V1 = A2V2 for incompressible flow.
- **Bernoulli's equation**: p/(ρg) + V²/(2g) + z = constant along a streamline, for steady, ideal, incompressible flow. The three terms are pressure head, velocity head and datum head.
- Flow-measuring devices: **venturimeter** (Cd about 0.95 to 0.99), **orifice meter** (lower Cd, about 0.6 to 0.65, but cheap), **pitot tube** (point velocity V = √(2gh)).
- Notches: rectangular Q = (2/3)Cd L √(2g) H^(3/2). Triangular (V) notch Q = (8/15)Cd tan(θ/2) √(2g) H^(5/2).

Worked example: water flows at 2 m/s in a 0.2 m diameter pipe. Q = π/4 × 0.2² × 2 ≈ 0.0628 m³/s.

### Flow through pipes

- **Reynolds number** Re = ρVD/μ. In pipes, flow is laminar below about 2000 and turbulent above about 4000.
- **Darcy-Weisbach equation**: head loss hf = fLV²/(2gD). For laminar flow f = 64/Re.
- In laminar pipe flow (Hagen-Poiseuille), the velocity profile is parabolic and maximum velocity is twice the mean velocity.
- Minor losses: sudden expansion (V1 − V2)²/(2g), exit V²/(2g), entry about 0.5V²/(2g).
- Power transmitted through a pipe is maximum when the friction loss is one-third of the supply head, giving a maximum efficiency of 66.7%.
- **Water hammer** is the pressure surge when a valve in a pipeline closes suddenly.

### Hydraulic turbines

| Turbine | Type | Head | Flow direction | Specific speed |
|---|---|---|---|---|
| Pelton wheel | Impulse | High | Tangential | Low |
| Francis | Reaction | Medium | Radial inward, now mixed | Medium |
| Kaplan | Reaction (axial, adjustable blades) | Low | Axial | High |

- Turbine specific speed: Ns = N√P/H^(5/4). Commonly quoted ranges (P in kW) are about 10 to 35 for a single-jet Pelton, 60 to 300 for Francis and 300 to 1000 for Kaplan; textbooks differ slightly on the limits.
- In a Pelton wheel, jet velocity V = Cv√(2gH), and hydraulic efficiency is maximum when bucket speed is half the jet speed.
- A **draft tube** is used with reaction turbines. It recovers kinetic energy and lets the turbine sit above tailwater.
- Pressure is constant over the runner of an impulse turbine but falls across the runner of a reaction turbine.

Worked example: a Pelton wheel works under 400 m head with Cv = 0.98. Jet velocity = 0.98 × √(2 × 9.81 × 400) ≈ 86.8 m/s.

### Pumps

- **Centrifugal pumps** are roto-dynamic. They must be **primed** (casing filled with liquid) before starting. Manometric efficiency = gHm/(Vw2 × u2).
- Pumps in **series** (multistage) give higher head. Pumps in **parallel** give higher discharge.
- **Affinity laws** for a given pump: Q ∝ N, H ∝ N², P ∝ N³.
- Pump specific speed: Ns = N√Q/H^(3/4).
- **Cavitation** happens when local pressure falls below vapour pressure. Vapour bubbles collapse and pit the surfaces. It is avoided by keeping enough **NPSH** (net positive suction head).
- **Reciprocating pumps** are positive-displacement pumps for low discharge and high head. **Slip** = (theoretical − actual discharge)/theoretical discharge. It can be negative when the delivery valve opens early. **Air vessels** smooth the flow and save work against friction.

### Common traps

- Turbine specific speed uses H^(5/4), pump specific speed uses H^(3/4).
- A centrifugal pump that is not primed will not deliver, because air gives too little pressure rise.
- Kaplan is a reaction turbine, not an impulse turbine.

## RRB JE Mechanical: Theory of Machines — Gears, Belts, Governors, Flywheels and Cams

### Mechanisms

- A **kinematic pair** joins two links. Lower pairs have surface contact (sliding, turning). Higher pairs have point or line contact (cam and follower, gear teeth).
- **Grubler's criterion** for plane mechanisms: F = 3(n − 1) − 2j − h, where n is links, j is lower pairs and h is higher pairs. F = 1 means a constrained mechanism, F = 0 a structure.
- **Grashof's law** for a four-bar chain: if s + l ≤ p + q (shortest plus longest no more than the sum of the other two), at least one link can rotate fully.
- Inversions of the single slider crank chain include the reciprocating engine, the Whitworth quick-return mechanism, the rotary engine and the oscillating cylinder engine. Inversions of the double slider crank chain include the elliptical trammel, Scotch yoke and Oldham's coupling.

### Gears

- **Law of gearing**: the common normal at the point of contact must always pass through the pitch point, so that velocity ratio stays constant.
- Module m = D/T (mm). Circular pitch p = πm. Diametral pitch Pd = T/D. Standard addendum = 1 module.
- Types: spur (parallel shafts), helical (parallel shafts, smoother, axial thrust), herringbone (double helical, no net axial thrust), bevel (intersecting shafts), worm and worm wheel (non-intersecting perpendicular shafts, large reduction, can be self-locking).
- **Involute teeth** keep correct action even when centre distance changes slightly and are the usual choice. To avoid interference with a rack, a 20° full-depth involute pinion needs roughly 18 or more teeth.
- **Gear trains**: simple, compound, reverted (input and output shafts in line) and epicyclic (very high reductions in small space). For a simple train, speed ratio N1/N2 = T2/T1, and idler gears change only direction.

Worked example: a 20-tooth driver at 900 rpm meshes with a 60-tooth gear. Driven speed = 900 × 20/60 = 300 rpm.

### Belt and chain drives

- Velocity ratio N2/N1 = D1/D2 (ignoring slip and belt thickness).
- **Tension ratio** for a flat belt: T1/T2 = e^(μθ), where θ is the angle of lap in radians on the smaller pulley. For a V-belt: T1/T2 = e^(μθ cosec β), with β the half groove angle.
- Power transmitted P = (T1 − T2)v.
- **Centrifugal tension** Tc = mv². Power is maximum when Tc = T_max/3.
- Belt length for an open drive depends on (r1 − r2)², and for a crossed drive on (r1 + r2)². A crossed belt reverses direction.
- **Slip** and **creep** reduce the actual velocity ratio. Chain and gear drives have no slip.

Worked example: with μ = 0.3 and a lap of 180° (π rad), T1/T2 = e^(0.3π) ≈ 2.57.

### Flywheel

- A flywheel stores energy when supply exceeds demand and releases it when demand exceeds supply. It controls speed fluctuations **within one cycle**.
- Coefficient of fluctuation of speed Cs = (ω_max − ω_min)/ω_mean.
- Maximum fluctuation of energy ΔE = Iω²Cs = mk²ω²Cs.
- Turning moment diagrams are used to find ΔE.

### Governors

- A governor keeps the **mean speed** steady as the load changes over many cycles. This is the key difference from a flywheel.
- **Watt governor**: height h = g/ω², which works out to about 895/N² metres (N in rpm). Useful only at low speeds.
- **Porter governor** adds a heavy central load on the sleeve. **Proell governor** has the balls fixed on extensions of the lower links. **Hartnell governor** is spring-loaded and suits high speeds.
- **Sensitiveness** = (N2 − N1)/N_mean. A governor is **isochronous** when its equilibrium speed is the same at all radii. An isochronous governor is infinitely sensitive and liable to **hunting** (continuous fluctuation).
- A governor is **stable** when the radius of rotation increases with speed.

Worked example: for a Watt governor at 60 rpm, ω = 2π rad/s, so h = 9.81/(2π)² ≈ 0.248 m.

### Cams and followers

- Followers: knife-edge, roller, flat-faced (mushroom) and spherical. Motion may be translating or oscillating.
- Follower motion programmes:
  - **Uniform velocity**: infinite acceleration at the start and end of the stroke, so not used alone.
  - **Simple harmonic motion**: smooth, but acceleration changes suddenly at the ends.
  - **Uniform acceleration and retardation** (parabolic): constant acceleration magnitude.
  - **Cycloidal**: no sudden change in acceleration, so it is the best choice for high speeds.
- **Pressure angle** is the angle between the direction of follower motion and the normal to the cam profile. A large pressure angle increases side thrust.

### Vibration and balancing (basics)

- Natural frequency of a spring-mass system: ωn = √(k/m), or fn = (1/2π)√(g/δ) using static deflection δ.
- **Resonance** occurs when the forcing frequency equals the natural frequency.
- Rotating masses are balanced by adding masses so that both the net force and the net couple are zero. Reciprocating masses can only be partly balanced.

### Common traps

- Flywheel: cyclic fluctuation within a cycle. Governor: mean speed with changing load.
- The angle of lap in the belt formula must be in radians.
- A worm drive can be self-locking, which suits hoists but means it cannot be driven backwards.

## RRB JE Mechanical: Machine Design, Engineering Materials and Heat Treatment

### Design basics

- **Factor of safety** = failure stress/working (allowable) stress. Yield stress is used as the failure stress for ductile materials, ultimate stress for brittle materials.
- **Stress concentration** occurs at holes, notches and sudden changes of section. It matters most for brittle materials and under fatigue loading.

### Theories of failure

| Theory | Also called | Best suited to |
|---|---|---|
| Maximum principal stress | Rankine | Brittle materials |
| Maximum shear stress | Tresca or Guest | Ductile materials (conservative) |
| Maximum distortion energy | von Mises or Hencky | Ductile materials (closest to tests) |
| Maximum principal strain | Saint-Venant | Rarely used |
| Maximum strain energy | Haigh | Ductile materials |

### Fatigue

- **Endurance limit** is the stress below which a material can withstand an indefinite number of cycles. For steels it is often taken as about half the ultimate tensile strength for a polished rotating-beam specimen.
- Lines for fluctuating stress: **Soderberg** (uses yield strength, most conservative), **Goodman** (uses ultimate strength, straight line) and **Gerber** (parabola).

### Machine elements

- Torque from power: T = 60P/(2πN).
- **Keys**: sunk (rectangular or square), saddle, feather (allows axial movement), Woodruff (semicircular, self-aligning). Keys are checked for shear and crushing.
- **Couplings**: rigid (muff, flange) for aligned shafts; flexible (bushed pin) for slight misalignment; **Oldham's coupling** for parallel shafts with a small offset; **universal (Hooke's) joint** for intersecting shafts.
- **Riveted joints**: efficiency = least of the tearing, shearing and crushing strengths/strength of the unpunched plate.
- **Fillet weld**: throat thickness = 0.707 × leg size.
- **Rolling bearings**: rated life L = (C/P)^k million revolutions, with k = 3 for ball bearings and 10/3 for roller bearings.

Worked examples: a shaft transmits 10 kW at 1000 rpm, so T = 60 × 10,000/(2π × 1000) ≈ 95.5 N·m. For a solid shaft of 40 mm diameter, τ = 16T/(πd³) ≈ 7.6 N/mm². A ball bearing with C = 20 kN under P = 5 kN has life (20/5)³ = 64 million revolutions.

### Mechanical properties and testing

- Tensile test points in order: proportional limit, elastic limit, upper and lower yield points, ultimate stress, fracture. Mild steel shows a clear yield point.
- **Ductility** (drawing into wire) and **malleability** (beating into sheets) are measured by percentage elongation and reduction of area.
- **Hardness tests**: Brinell (hardened steel ball), Vickers (diamond pyramid, 136° included angle), Rockwell (direct reading, cone or ball indenter).
- **Impact tests**: Izod (specimen held as a cantilever) and Charpy (specimen simply supported). Both measure toughness.
- **Creep** is slow permanent deformation under constant load at high temperature.

### Crystal structures

| Structure | Atoms per unit cell | Coordination number | Packing factor | Examples |
|---|---|---|---|---|
| BCC | 2 | 8 | 0.68 | Alpha iron, chromium, tungsten |
| FCC | 4 | 12 | 0.74 | Gamma iron, aluminium, copper, nickel |
| HCP | 6 | 12 | 0.74 | Zinc, magnesium, titanium |

### Iron-carbon diagram basics

- **Phases**: ferrite (alpha iron, BCC, very little carbon, soft), austenite (gamma iron, FCC, non-magnetic), cementite (Fe₃C, 6.67% carbon, hard and brittle).
- **Eutectoid reaction** at about 727°C (older books give 723°C): austenite with about 0.8% carbon changes to **pearlite**, a layered mixture of ferrite and cementite. Modern diagrams place the eutectoid composition at about 0.76 to 0.77% carbon.
- **Eutectic reaction** at about 1147°C: liquid with 4.3% carbon changes to **ledeburite** (austenite plus cementite).
- **Peritectic reaction** at about 1495°C, near 0.17% carbon.
- Maximum solubility of carbon in austenite is about 2.1% (at 1147°C). In ferrite it is only about 0.02% (at 727°C).
- **Steels** contain up to about 2.1% carbon. Hypo-eutectoid steels have less carbon than the eutectoid, hyper-eutectoid steels more. **Cast irons** contain about 2.1 to 6.67% carbon.
- Types of cast iron: grey (graphite flakes, good damping, good machinability), white (cementite, very hard, brittle), malleable (made by heat-treating white iron), ductile or spheroidal graphite (nodular graphite, made with magnesium or cerium).

### Heat treatment

- **Annealing**: heat above the critical range and cool slowly in the furnace. It softens the steel, improves machinability and relieves stress.
- **Normalising**: heat above the critical range and cool in still air. It refines grain and gives slightly higher strength than annealing.
- **Hardening**: heat to the austenite range and quench in water or oil. It forms **martensite**, a hard, brittle body-centred tetragonal phase.
- **Tempering**: reheat hardened steel below the lower critical temperature. It reduces brittleness and restores some toughness.
- **Austempering** gives bainite. **Martempering** reduces distortion and cracking.
- **Case hardening** gives a hard surface on a tough core: carburising (adds carbon), nitriding (adds nitrogen, no quench needed), cyaniding and carbonitriding (carbon and nitrogen), and flame or induction hardening (surface heating of medium-carbon steel, no change in composition).

### Alloys and alloying elements

- Chromium improves corrosion resistance and hardenability. Stainless steel has at least about 10.5% chromium, and the common 18-8 grade has 18% chromium and 8% nickel.
- Nickel improves toughness. Molybdenum improves high-temperature strength. Tungsten gives hot hardness. Vanadium refines grain.
- **High-speed steel** 18-4-1 contains 18% tungsten, 4% chromium and 1% vanadium.
- Non-ferrous alloys: brass (copper and zinc), bronze (copper and tin), gun metal (copper, tin and zinc), duralumin (aluminium with copper, magnesium and manganese).

### Common traps

- Annealing uses furnace cooling, normalising uses air cooling. Do not swap them.
- Martensite is body-centred tetragonal, not body-centred cubic.
- Nitriding needs no quenching, unlike carburising.

## RRB JE Mechanical: Manufacturing Processes and Metrology

### Casting

- **Pattern allowances**: shrinkage (pattern made larger), draft (taper for easy withdrawal), machining (extra metal), distortion, and shake or rapping allowance, which is negative because rapping enlarges the mould cavity.
- **Moulding sand properties**: permeability (lets gases escape), refractoriness, green strength, cohesiveness, adhesiveness and collapsibility (lets the casting shrink freely).
- **Gating system**: pouring basin, sprue, runner and ingates. A **riser** feeds metal to make up for shrinkage, so it must solidify after the casting. **Cores** form internal cavities; **chaplets** support them.
- **Chvorinov's rule**: solidification time t = C(V/A)², where V/A is the casting modulus.
- Special methods: **die casting** (metal dies, mainly zinc and aluminium alloys), **centrifugal casting** (pipes without cores), **investment casting** (lost wax, high accuracy), **shell moulding**.
- **Defects**: blow holes and porosity (trapped gas), misrun and cold shut (metal too cold or slow), hot tears (restrained contraction), shrinkage cavities (poor feeding), sand inclusions.

### Welding

- **Arc welding**: in DC welding about two-thirds of the heat is released at the positive terminal. **DCEN** (straight polarity, electrode negative) puts more heat in the work and gives deeper penetration. **DCEP** (reverse polarity, electrode positive) melts the electrode faster and suits thin sheets.
- Electrode flux coating shields the weld, stabilises the arc and forms slag.
- **Gas welding** (oxy-acetylene): the flame reaches roughly 3100 to 3300°C. A **neutral flame** (about equal oxygen and acetylene) suits most steels. A **carburising (reducing) flame** has excess acetylene. An **oxidising flame** has excess oxygen and is used for brass and bronze.
- **TIG** uses a non-consumable tungsten electrode with an inert gas shield. **MIG** uses a consumable wire electrode. **Submerged arc welding** buries the arc under granular flux and suits long, thick, flat welds.
- **Resistance welding** (spot, seam, projection, butt, flash): heat H = I²Rt. Used widely for sheet metal.
- **Thermit welding** uses the reaction of aluminium powder with iron oxide to produce molten iron. It is the classic method for joining rails on site.
- **Soldering** uses filler melting below about 450°C; **brazing** uses filler above about 450°C. Neither melts the base metal.
- Weld defects: porosity, slag inclusion, undercut, lack of fusion and cracks.

### Machining

- **Cutting speed** V = πDN/1000 m/min (D in mm, N in rpm). Machining time in turning t = L/(fN), with feed f in mm/rev.
- **Tool materials** in rising order of hot hardness: carbon tool steel, high-speed steel, cast alloys (stellite), cemented carbide, ceramics, cubic boron nitride, diamond. Diamond is not used on ferrous metals because it reacts with iron at cutting temperatures.
- **Tool signature** (ASA system): back rake, side rake, end relief, side relief, end and side cutting edge angles, nose radius.
- **Chip types**: continuous (ductile metals, high speed), discontinuous (brittle metals such as cast iron), and continuous with **built-up edge** (ductile metals at low speed; spoils finish).
- **Merchant's analysis**: chip thickness ratio r = t/tc (less than 1). Shear angle from tan φ = r cos α/(1 − r sin α). Merchant's relation: 2φ + β − α = 90°.
- **Taylor's tool life equation**: VTⁿ = C. The exponent n rises from high-speed steel to carbide to ceramic tools.
- **Tool wear**: flank wear (on the clearance face, usual life criterion) and crater wear (on the rake face).
- Milling: **up milling** cuts against the feed; **down (climb) milling** cuts with the feed, gives a better finish and needs a backlash eliminator.
- **Grinding wheel marking**: abrasive, grain size, grade, structure, bond. Aluminium oxide suits steels; silicon carbide suits cast iron and non-ferrous metals.

Worked examples: a 50 mm bar turned at 400 rpm has V = π × 50 × 400/1000 ≈ 62.8 m/min. Turning 200 mm at 0.2 mm/rev and 400 rpm takes 200/(0.2 × 400) = 2.5 min. With n = 0.25 and C = 300, raising the cutting speed from 100 to 120 m/min cuts tool life from 81 min to (300/120)⁴ ≈ 39 min.

### Metrology

- **Vernier calliper**: least count = 1 main scale division − 1 vernier scale division. Common callipers read to 0.02 mm.
- **Micrometer**: least count = pitch/number of thimble divisions. A 0.5 mm pitch with 50 divisions gives 0.01 mm.
- **Slip gauges** are hardened blocks that are wrung together to build up lengths.
- **Sine bar**: sin θ = h/L, where h is the slip gauge height and L the distance between roller centres. It is most accurate for angles below about 45°.
- Other instruments: comparators (mechanical, optical, pneumatic), autocollimators (small angles) and coordinate measuring machines.
- **Limits and fits**: tolerance = upper limit − lower limit. **Allowance** = minimum clearance between mating parts. Fits are clearance, transition or interference.
- The **hole basis system** (lower deviation of the hole is zero, symbol H) is preferred because holes are harder to vary than shafts. ISO tolerance grades run from IT01 to IT18.
- **Taylor's principle**: the GO gauge checks all features together; the NO-GO gauge checks one feature at a time.

Worked example: a 200 mm sine bar set with 50 mm of slip gauges gives θ = sin⁻¹(50/200) ≈ 14.48°.

### Common traps

- Shake allowance is negative. All other pattern allowances make the pattern larger.
- Straight polarity means the electrode is negative.
- Tolerance is the permitted variation in one part. Allowance concerns two mating parts.
