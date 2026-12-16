# GATE ME: Mechanical Engineering Revision Notes

These notes follow the official GATE 2027 Mechanical Engineering (ME) syllabus area by area. The subject part of the paper carries 85 marks in 55 questions (General Aptitude adds 15 more): about 13 marks come from Engineering Mathematics and the rest from applied mechanics and design, fluid and thermal sciences, and materials, manufacturing and industrial engineering. One-mark MCQs lose 1/3 mark when wrong, two-mark MCQs lose 2/3, and numerical-answer (NAT) questions carry no negative marking. Each section gives the core ideas, the formulas that are tested most, a short worked example and the usual traps.

## GATE ME: Engineering Mathematics

**Linear algebra.** For a square matrix A with eigenvalues λᵢ: trace = Σλᵢ, determinant = Πλᵢ. A polynomial p(A) has eigenvalues p(λᵢ); A⁻¹ has 1/λᵢ. A triangular matrix shows its eigenvalues on the diagonal. A system Ax = b is consistent when rank(A) = rank([A|b]); the solution is unique when that rank equals the number of unknowns.

**Calculus and vector calculus.** Find maxima by f′ = 0 and f″ < 0; for two variables use rt − s² > 0 with r < 0. Gauss divergence theorem: the outward flux of F through a closed surface equals ∭ div F dV. Stokes: ∮ F·dr = ∬ (curl F)·n dS.

**Differential equations.** For ay″ + by′ + cy = 0 solve the auxiliary equation am² + bm + c = 0. Real distinct roots give C₁e^(m₁x) + C₂e^(m₂x); a repeated root m gives (C₁ + C₂x)e^(mx); complex roots α ± iβ give e^(αx)(C₁ cos βx + C₂ sin βx). Laplace pairs to know: L{e^(at)} = 1/(s − a), L{t e^(at)} = 1/(s − a)², L{e^(at) cos bt} = (s − a)/((s − a)² + b²).

**Complex variables.** f = u + iv is analytic when uₓ = v_y and u_y = −vₓ (Cauchy–Riemann). Given u, integrate v_y = uₓ and fix the leftover function of x with the second equation.

**Probability.** Poisson with mean λ: P(X = k) = e^(−λ) λᵏ/k!, mean = variance = λ. Binomial: mean np, variance np(1 − p). For a continuous pdf, first find the constant from ∫f dx = 1.

**Numerical methods.** Trapezoidal rule: (h/2)[y₀ + 2(y₁ + … ) + yₙ]. Simpson's 1/3 rule needs an even number of intervals: (h/3)[y₀ + 4(odd) + 2(even) + yₙ] and is exact for cubics. Newton–Raphson: xₙ₊₁ = xₙ − f(xₙ)/f′(xₙ).

*Worked example.* A = [[5, 4], [1, 2]] has trace 7 and determinant 6, so λ = 1 and 6. Then A⁻¹ has eigenvalues 1 and 1/6, and A² + A has 1 + 1 = 2 and 36 + 6 = 42.

*Traps.* Do not apply Simpson's 1/3 rule to an odd number of intervals; remember the repeated-root form (C₁ + C₂x).

## GATE ME: Engineering Mechanics

**Equilibrium.** ΣFx = ΣFy = ΣM = 0 for a planar body. A two-force member carries force along the line joining its pins. In a truss, use the method of joints for all forces or the method of sections for a few members; a joint with two non-collinear members and no load means both are zero-force members.

**Friction.** Limiting friction F = μN. A block on a plane is about to slide when the plane angle equals the angle of friction: tan θ = μ. Belt friction: T₁/T₂ = e^(μθ).

**Virtual work.** For a system in equilibrium with ideal constraints, the total virtual work of applied forces is zero for any compatible virtual displacement.

**Dynamics.** Impulse–momentum: ∫F dt = Δ(mv). Coefficient of restitution e = separation speed/approach speed. For rolling without slipping from rest through height h: mgh = ½mv²(1 + k²/r²), so v² = 2gh/(1 + k²/r²). The factor k²/r² is 1/2 for a solid disc or cylinder, 2/5 for a solid sphere and 1 for a thin ring.

*Worked example.* A solid sphere rolls from rest down through 2 m: v = √(10gh/7) = √(10 × 9.81 × 2/7) ≈ 5.29 m/s.

*Traps.* Static friction is "up to μN", not always μN. Do not forget rotational kinetic energy in rolling problems.

## GATE ME: Mechanics of Materials

**Stress transformation.** For plane stress, σ₁,₂ = (σx + σy)/2 ± √(((σx − σy)/2)² + τxy²). The maximum in-plane shear stress is the Mohr's circle radius √(((σx − σy)/2)² + τxy²).

**Elastic constants.** E = 2G(1 + ν) = 3K(1 − 2ν). Thermal stress in a fully restrained bar: σ = EαΔT.

**Thin cylinders.** Hoop stress pd/(2t), longitudinal stress pd/(4t). Thin sphere: pd/(4t).

**Beams.** Simply supported span L: central point load P gives Mmax = PL/4; UDL w gives wL²/8. Bending: σ = M/Z, with Z = bh²/6 for a rectangle and πd³/32 for a solid circle.

**Torsion.** T/J = τ/r = Gθ/L. For a solid shaft τmax = 16T/(πd³). Power P = 2πNT/60 (N in rpm).

**Columns.** Euler load Pcr = π²EI/Le². Effective length: both ends pinned Le = L; fixed–free Le = 2L; fixed–fixed L/2; fixed–pinned about 0.7L.

**Strain gauges.** A rosette gives three normal strains from which the strain state is found; a gauge reads normal strain along its own axis only.

*Worked example.* A 3 m cantilever with 4 kN/m UDL has Mmax = wL²/2 = 18 kN·m at the fixed end. For a 100 × 200 mm section Z = 6.67 × 10⁵ mm³, so σ = 27 MPa.

*Traps.* Use d (not r) correctly in 16T/(πd³); a cantilever column (fixed–free) has the lowest buckling load of the standard cases.

## GATE ME: Theory of Machines

**Linkages.** Grashof's condition for a four-bar chain: s + l ≤ p + q. When it holds, fixing a link next to the shortest gives crank–rocker, fixing the shortest gives double crank, fixing the link opposite the shortest gives double rocker. If s + l > p + q, every inversion is a triple rocker.

**Gear trains.** Simple train speed ratio = product of driven teeth / product of driver teeth. For an epicyclic train use the tabular method: lock the arm, give the sun +1 turn, then add the arm's rotation. With the ring fixed and the sun as input, arm speed = Ns·Zs/(Zs + Zr).

**Flywheel.** Energy fluctuation ΔE = Iω²Cs, where Cs = (ωmax − ωmin)/ω is the coefficient of fluctuation of speed and ω is the mean speed in rad/s.

**Governors and gyroscope.** A governor is stable when its radius rises with speed; isochronous when equilibrium speed is the same at all radii. Gyroscopic couple C = Iωωp.

**Balancing and cams.** Rotating masses balance when Σmr = 0 (static) and Σmrl = 0 (dynamic). Cams: uniform velocity gives infinite acceleration at the ends; cycloidal motion gives zero acceleration at the ends.

*Worked example.* Sun 30 teeth, ring 90 teeth fixed, sun at 1200 rpm: arm = 1200 × 30/120 = 300 rpm in the same sense.

*Traps.* Use rad/s, not rpm, in Iω²Cs; identify which link is fixed before naming a Grashof inversion.

## GATE ME: Vibrations and Control

**Single degree of freedom.** ωn = √(k/m), ζ = c/(2√(km)), damped frequency ωd = ωn√(1 − ζ²). Logarithmic decrement δ = 2πζ/√(1 − ζ²).

**Forced vibration and isolation.** With r = ω/ωn, transmissibility TR = √(1 + (2ζr)²)/√((1 − r²)² + (2ζr)²). Undamped: TR = 1/|1 − r²|. Isolation (TR < 1) needs r > √2; resonance occurs near r = 1. Critical (whirling) speed of a shaft equals its transverse natural frequency.

**Two degrees of freedom.** Two natural frequencies from det(K − ω²M) = 0; each has its own mode shape.

**Control basics.** A transfer function is the Laplace transform of output over input with zero initial conditions. For a first-order system K/(τs + 1) the step response settles at K and reaches 63.2% of it in time τ. PID controller: proportional action speeds response, integral action removes steady-state error to a step, derivative action adds damping and reduces overshoot.

*Worked example.* A 4 kg mass on a 10 kN/m spring has ωn = 50 rad/s. Excited at 100 rad/s with negligible damping, r = 2 and TR = 1/(4 − 1) = 1/3.

*Traps.* Damping raises transmissibility once r > √2; adding damping does not help isolation there.

## GATE ME: Machine Design

**Static failure theories.** Ductile parts: maximum shear stress (Tresca) gives shear yield Sys = 0.5Sy; distortion energy (von Mises) gives Sys = 0.577Sy and σe = √(σ₁² − σ₁σ₂ + σ₂²). Brittle parts: maximum normal stress theory.

**Fatigue.** Mean σm = (σmax + σmin)/2, amplitude σa = (σmax − σmin)/2. Goodman line: σa/Se + σm/Sut = 1/n. Soderberg uses Sy in place of Sut and is more conservative. The endurance limit is reduced by surface, size, reliability and notch factors.

**Rolling bearings.** L₁₀ = (C/P)ᵖ million revolutions, p = 3 for ball and 10/3 for roller bearings. Life in hours = L₁₀ × 10⁶/(60N).

**Other elements.** Shafts under combined loads: equivalent torque √(M² + T²). Bolted and welded joints: check direct plus secondary (moment) shear. Brakes and clutches: uniform wear gives friction radius (r₁ + r₂)/2. Helical spring deflection δ = 8PD³n/(Gd⁴).

*Worked example.* A ball bearing with C = 20 kN under P = 4 kN at 500 rpm: L₁₀ = 5³ = 125 million rev, about 4167 h.

*Traps.* Do not mix Sy and Sut between Goodman and Soderberg; the exponent for roller bearings is 10/3, not 3.

## GATE ME: Fluid Mechanics

**Statics.** p = ρgh; force on a plane surface F = ρg·h̄·A acting at depth h̄ + IG/(A h̄). A floating body is stable when its metacentre lies above its centre of gravity (GM > 0).

**Kinematics.** Incompressible flow: div V = 0. Irrotational flow: curl V = 0 and a velocity potential φ exists with V = ∇φ. For V = 2x i − 2y j both hold and φ = x² − y².

**Control volume.** Momentum: ΣF = ṁ(Vout − Vin). A jet of area A and speed V striking a flat plate normally that moves away at u: F = ρA(V − u)². Bernoulli applies along a streamline in steady, inviscid, incompressible flow.

**Pipe flow.** Re = ρVD/μ; laminar below about 2000. Laminar friction factor f = 64/Re. Hagen–Poiseuille: Δp = 128μLQ/(πD⁴). Darcy–Weisbach head loss hf = fLV²/(2gD). Minor losses K V²/(2g).

**Boundary layer and dimensional analysis.** Laminar flat plate δ/x ≈ 5/√Reₓ. Buckingham π theorem: n variables and m fundamental dimensions give n − m groups.

**Compressible flow.** Stagnation temperature T₀/T = 1 + ((γ − 1)/2)M². A converging nozzle can reach at most M = 1 at its exit; supersonic flow needs a converging–diverging nozzle. Critical pressure ratio for air ≈ 0.528.

*Worked example.* Air (γ = 1.4) with stagnation temperature 360 K has static temperature 300 K at a section: 1 + 0.2M² = 1.2, so M = 1 and that section is the throat of a choked nozzle.

*Traps.* f = 64/Re is the Darcy factor; the Fanning factor is a quarter of it. Check Re before using a laminar formula.

## GATE ME: Heat Transfer

**Conduction.** Plane wall resistance L/(kA); resistances in series add. Cylinder: ln(r₂/r₁)/(2πkL). Critical insulation radius k/h for a cylinder. Fin effectiveness rises when k is high and h low.

**Transient conduction.** Lumped analysis is valid when Bi = hLc/k < 0.1, giving (T − T∞)/(Ti − T∞) = e^(−hAt/(ρcV)).

**Convection.** Nu = hL/k; Pr = ν/α; Gr governs free convection. Laminar flat plate: Nu = 0.664 Re^0.5 Pr^(1/3). Turbulent pipe (Dittus–Boelter): Nu = 0.023 Re^0.8 Pr^n.

**Heat exchangers.** Q = UA·LMTD, LMTD = (ΔT₁ − ΔT₂)/ln(ΔT₁/ΔT₂). For the same end temperatures counterflow gives the larger LMTD and so the smaller area. NTU = UA/Cmin; effectiveness ε = Q/Qmax.

**Radiation.** Stefan–Boltzmann E = εσT⁴, σ = 5.67 × 10⁻⁸ W/m²K⁴. Wien's law λmax·T = 2898 μm·K. Two large parallel grey plates: q = σ(T₁⁴ − T₂⁴)/(1/ε₁ + 1/ε₂ − 1). View factor reciprocity A₁F₁₂ = A₂F₂₁.

*Worked example.* Hot fluid 120 → 80 °C, cold 20 → 50 °C in counterflow: ΔT₁ = 70, ΔT₂ = 60, LMTD = 10/ln(7/6) ≈ 64.9 K.

*Traps.* LMTD is not the arithmetic mean; in radiation use kelvin, never °C.

## GATE ME: Thermodynamics

**First law.** Closed system Q − W = ΔU; for an ideal gas ΔU = mcvΔT. Rigid tank: W = 0, so Q = mcvΔT. Steady flow: q − w = Δh + ΔKE + ΔPE.

**Second law.** Kelvin–Planck and Clausius statements; Carnot efficiency 1 − TL/TH. Clausius inequality ∮δQ/T ≤ 0: equal to zero for a reversible cycle, negative for an irreversible one, and a positive value means the cycle is impossible.

**Entropy.** For an incompressible substance ΔS = mc ln(T₂/T₁). Entropy generated in an isolated system is ≥ 0.

**Availability.** Exergy of heat Q at temperature T: Q(1 − T₀/T). Exergy destroyed (Gouy–Stodola) = T₀·Sgen. When Q flows from TH to TL: Sgen = Q(1/TL − 1/TH).

**Pure substances and relations.** Quality x = mass of vapour/total mass; h = hf + x·hfg. Maxwell relations and the Clapeyron equation dp/dT = hfg/(T·vfg) link measurable properties.

*Worked example.* 1 kg water at 90 °C mixed with 1 kg at 10 °C (c = 4.18 kJ/kgK): Tf = 50 °C, ΔS = 4.18[ln(323.15/363.15) + ln(323.15/283.15)] ≈ +0.065 kJ/K, positive as the second law demands.

*Traps.* Always use kelvin in ln(T₂/T₁); heat at a higher temperature carries more exergy.

## GATE ME: Applications (Power, Refrigeration, IC Engines, Turbomachinery)

**Rankine cycle.** η = (wturbine − wpump)/qin with qin = h₁ − h₄ (boiler inlet after pump). Reheat raises dryness at turbine exit; regeneration raises mean temperature of heat addition.

**Gas cycles.** Brayton η = 1 − 1/rp^((γ−1)/γ). Otto η = 1 − 1/r^(γ−1). Diesel η = 1 − (1/r^(γ−1))·(ρ^γ − 1)/(γ(ρ − 1)), ρ = cut-off ratio. For the same compression ratio Otto > dual > Diesel.

**Combustion.** Equivalence ratio φ = (A/F)stoich/(A/F)actual: φ > 1 is rich, φ < 1 lean.

**Refrigeration.** Vapour compression: refrigerating effect h₁ − h₄, work h₂ − h₁, COP = (h₁ − h₄)/(h₂ − h₁). Expansion is throttling, so h₃ = h₄. Heat pump COP = refrigerator COP + 1.

**Psychrometry.** Sensible heating or cooling keeps the specific humidity constant; cooling and dehumidification lowers it; adiabatic saturation keeps wet-bulb temperature nearly constant.

**Turbomachinery.** Pelton (impulse, high head, low specific speed); Francis (mixed, medium head); Kaplan (axial, low head, high specific speed). Pelton best efficiency near bucket speed u ≈ V/2. Pumps in series add head; in parallel add discharge.

*Worked example.* Otto cycle, r = 10, γ = 1.4: η = 1 − 10^(−0.4) ≈ 60.2%.

*Traps.* Do not drop pump work in Rankine calculations when it is given; throttling is isenthalpic, not isentropic.

## GATE ME: Engineering Materials

**Crystal structures.** Atomic packing factor: SC 0.52, BCC 0.68, FCC and HCP 0.74. FCC metals (Al, Cu, Ni) are ductile with 12 slip systems.

**Iron–carbon diagram.** Eutectoid at 0.76% C and 727 °C: austenite → ferrite + cementite (pearlite). Eutectic at 4.3% C and 1147 °C: liquid → austenite + cementite (ledeburite). Peritectic near 0.17% C and 1493 °C.

**Heat treatment.** Annealing softens; normalising refines grain; hardening (quench from austenite) forms martensite; tempering trades some hardness for toughness. Case hardening (carburising, nitriding) gives a hard surface on a tough core.

**Other materials.** Thermoplastics soften on heating and can be remoulded; thermosets do not. Composites combine fibre strength with matrix toughness. Ceramics are strong in compression, brittle in tension.

**Stress–strain curve.** Proportional limit, yield point, ultimate strength (start of necking), fracture. Toughness is the area under the curve; resilience is the area up to the elastic limit.

*Traps.* Eutectoid is solid → two solids; eutectic is liquid → two solids.

## GATE ME: Casting, Forming and Joining

**Casting.** Chvorinov's rule: solidification time t = B(V/A)². Doubling every linear dimension doubles V/A, so time becomes four times. A riser must solidify after the casting (larger V/A). Pattern allowances: shrinkage, draft, machining, distortion. Defects: blowholes (gas), cold shut (two streams fail to fuse), hot tears (restrained contraction), misrun (metal freezes before filling).

**Forming.** Hot working is above recrystallisation temperature. Rolling: maximum draft in one pass Δhmax = μ²R. Extrusion and drawing force rise with ln(A₀/Af). Sheet metal: blanking or punching force F = π·d·t·τ for a round part; clearance is applied on the punch for blanking and on the die for punching.

**Powder metallurgy.** Blending, compaction, sintering; useful for porous bearings and hard alloys.

**Joining.** Arc heat input per unit length = ηVI/v. Resistance welding heat H = I²Rt. Brazing uses a filler melting above 450 °C, soldering below, and neither melts the base metal. NDT: dye penetrant (surface cracks), magnetic particle (ferromagnetic, near-surface), ultrasonic and radiography (internal flaws).

*Worked example.* 20 V, 150 A, 6 mm/s, arc efficiency 0.9: heat input = 0.9 × 20 × 150/6 = 450 J/mm.

*Traps.* Δhmax = μ²R uses the roll radius, not diameter.

## GATE ME: Machining and Machine Tools

**Orthogonal cutting.** Chip thickness ratio r = t/tc. Shear angle: tan φ = r cos α/(1 − r sin α). Merchant's relation: 2φ + β − α = 90°. Specific cutting energy = Fc/(MRR).

**Tool life.** Taylor's equation VTⁿ = C. Typical n: HSS about 0.1–0.15, carbide 0.2–0.4, ceramic 0.5–0.7. Optimum tool life for minimum cost: T = (1/n − 1)(Tc + Ct/M), where Tc is tool change time, Ct the tool cost per edge and M the machine-and-labour cost per minute. For maximum production rate drop the Ct/M term.

**Machining time.** Turning time = L/(fN). MRR in turning ≈ πDfd.

**Abrasive and non-traditional processes.** Grinding uses many negative-rake cutting edges; EDM erodes conducting work by sparks; ECM removes metal by anodic dissolution with no tool wear; USM and AJM suit brittle materials; LBM and EBM give fine holes.

**Work holding.** Jigs locate and guide the tool; fixtures only locate and clamp. The 3-2-1 principle restrains six degrees of freedom with six locators.

*Worked example.* n = 0.2, Tc = 3 min, Ct = Rs 40, M = Rs 4/min: T = 4 × (3 + 10) = 52 min.

*Traps.* Do not confuse chip thickness ratio (< 1) with its inverse, the chip reduction coefficient.

## GATE ME: Additive Manufacturing

Additive manufacturing (AM) builds a part layer by layer from a sliced CAD model. Main process families (ISO/ASTM 52900): vat photopolymerisation (stereolithography cures liquid resin with UV light), material extrusion (fused deposition modelling extrudes a thermoplastic filament), powder bed fusion (selective laser sintering for polymers; selective laser melting or electron beam melting fully melts metal powder), binder jetting (prints a binder into a powder bed, then sinters), material jetting, directed energy deposition (melts wire or blown powder at a nozzle, used for repair) and sheet lamination.

**Advantages.** Complex internal channels and lattices, part consolidation, no tooling, low waste, quick prototypes and customised parts such as implants.

**Limitations.** Slow for volume production, limited build size, stair-stepping roughness, anisotropy, residual stress and porosity, frequent post-processing (support removal, heat treatment, machining).

*Traps.* Binder jetting uses a powder bed but no laser; FDM is an extrusion process, not powder based.

## GATE ME: Metrology and Inspection

**Limits and fits.** Maximum clearance = largest hole − smallest shaft; minimum clearance = smallest hole − largest shaft. If minimum clearance is positive the fit is a clearance fit; if maximum clearance is negative it is an interference fit; otherwise transition. Hole-basis system keeps the hole's lower deviation zero (H hole).

**Measurement.** Slip gauges build lengths by wringing; sine bar angle sin θ = h/L; comparators magnify small deviations; interferometry counts fringes of half-wavelength spacing. Surface finish: Ra is the arithmetic mean deviation. Coordinate measuring machines probe points in 3D for size, form and position.

**Tolerance analysis.** In a linear stack the worst-case tolerance of the result is the sum of the individual tolerances; the statistical (root-sum-square) estimate is √Σtᵢ².

*Traps.* Gauge tolerance and wear allowance in limit-gauge design come from the work tolerance, not the nominal size.

## GATE ME: Computer Aided Manufacturing and Automation

**CAD/CAM.** CAD builds geometry; CAM turns it into tool paths and part programs; integration tools (neutral formats such as STEP and IGES) carry data between them.

**CNC programming.** Common ISO codes: G00 rapid traverse, G01 linear interpolation at feed, G02 clockwise circular interpolation, G03 counter-clockwise circular interpolation, G90 absolute and G91 incremental dimensions; M03 spindle clockwise, M05 spindle stop, M30 end of program. Closed-loop systems use feedback from encoders; open-loop systems use stepper motors.

**Actuators.** Pneumatic actuators are fast, clean and cheap but compressible; hydraulic actuators give large forces and stiffness; electro-pneumatic circuits use solenoid valves driven by electrical signals.

**PLC.** A programmable logic controller scans inputs, runs a ladder-logic program and updates outputs in a cycle; timers and counters handle sequencing.

*Traps.* G02 and G03 are judged looking down the axis normal to the plane of motion.

## GATE ME: Production Planning and Control

**Forecasting.** Simple exponential smoothing: Fₜ₊₁ = Fₜ + α(Aₜ − Fₜ). A larger α reacts faster to recent demand. Moving averages lag a trend.

**Inventory.** Economic order quantity Q* = √(2DS/H), where D is annual demand, S cost per order and H holding cost per unit per year. At Q* annual ordering cost equals annual holding cost. Reorder point = demand during lead time + safety stock.

**Planning and scheduling.** Aggregate planning balances capacity and demand over months (level, chase or mixed strategies). MRP explodes the master schedule through the bill of materials and lead times. Single-machine scheduling: SPT minimises mean flow time; EDD minimises maximum lateness; Johnson's rule sequences two-machine flow shops.

**Work study and quality.** Standard time = normal time × (1 + allowance). Six Sigma targets 3.4 defects per million opportunities; lean manufacturing removes waste (muda) and uses pull (kanban). Reliability of series components is the product of their reliabilities.

*Worked example.* D = 4800, S = Rs 150, H = Rs 16: Q* = √(90 000) = 300 units.

*Traps.* Keep units consistent: H must be per unit per year when D is per year.

## GATE ME: Operations Research

**Linear programming.** The optimum of a bounded feasible LP lies at a corner point. Simplex moves between adjacent corners; slack variables turn ≤ constraints into equations. Transportation problems (m sources, n destinations) have m + n − 1 basic cells; the assignment problem is solved by the Hungarian method.

**Networks.** CPM: forward pass gives earliest start/finish, backward pass gives latest start/finish. Total float = LS − ES = LF − EF. Critical activities have zero total float and form the longest path. PERT: te = (a + 4m + b)/6 and variance ((b − a)/6)².

**Queuing (M/M/1).** ρ = λ/μ; mean number in system L = ρ/(1 − ρ); mean time in system W = 1/(μ − λ); Little's law L = λW.

*Worked example.* Activities P(2), Q(4), R(3, after P), S(5, after Q), T(2, after R and S). Paths: P–R–T = 7 and Q–S–T = 11, so the project takes 11 days. T must start by 9, so R (ES 2, EF 5, LF 9) has total float 4.

*Traps.* Free float can be smaller than total float; λ must be less than μ for a steady queue.
