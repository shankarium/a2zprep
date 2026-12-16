# GATE CE: Civil Engineering Revision Notes

These notes cover the subject part of the GATE Civil Engineering paper: 55 questions for 85 marks, of which about 13 marks are Engineering Mathematics. Multiple-choice questions carry a penalty of one-third of their marks for a wrong answer (−1/3 for a 1-mark question, −2/3 for a 2-mark question); numerical-answer (NAT) questions have no negative marking, so always attempt them. Each section gives the core results, a worked example and the usual traps. Code values quoted are the standard IS 456, IS 800 and IRC figures used in GATE.

## GATE CE: Engineering Mathematics

### Linear algebra
- A system Ax = b has a unique solution when rank(A) = rank([A|b]) = n; infinitely many when the two ranks are equal but less than n; no solution when they differ.
- Eigenvalues: their sum is the trace and their product is the determinant. For a triangular matrix the eigenvalues are the diagonal entries. If A has eigenvalue λ, then A⁻¹ has 1/λ, Aᵏ has λᵏ and A + cI has λ + c.
- det(A⁻¹) = 1/det(A); det(kA) = kⁿ det(A) for an n × n matrix.

### Calculus and vector calculus
- Double integrals: integrate the inner variable first with its limits, which may depend on the outer variable.
- Gradient ∇φ is normal to the surface φ = constant. The directional derivative of φ along a vector a is ∇φ · a/|a|.
- Divergence of F measures net outflow; curl of a gradient is always zero.

### Differential equations
- For ay″ + by′ + cy = 0 solve am² + bm + c = 0. Real distinct roots give C₁e^(m₁x) + C₂e^(m₂x); a repeated root m gives (C₁ + C₂x)e^(mx); complex roots α ± iβ give e^(αx)(C₁ cos βx + C₂ sin βx).
- Second-order PDE Auₓₓ + Buₓᵧ + Cuᵧᵧ + … = 0 is elliptic if B² − 4AC < 0 (Laplace equation), parabolic if B² − 4AC = 0 (heat or consolidation equation) and hyperbolic if B² − 4AC > 0 (wave equation).

### Probability and statistics
- Binomial: mean np, variance np(1 − p). Poisson with mean m: P(X = k) = e^(−m) mᵏ/k!, mean = variance = m. Scale m with the length or time interval.
- Normal distribution: z = (x − μ)/σ. Variances of independent variables add; standard deviations do not.

### Numerical methods
- Newton–Raphson: xₙ₊₁ = xₙ − f(xₙ)/f′(xₙ).
- Trapezoidal rule: (h/2)[y₀ + 2(y₁ + … + yₙ₋₁) + yₙ]; exact for straight lines.
- Simpson's 1/3 rule: (h/3)[y₀ + 4(odd ordinates) + 2(even interior ordinates) + yₙ]; needs an even number of intervals and is exact for polynomials up to degree three.

Worked example: Simpson's rule for ∫₀⁶ x² dx with h = 3 gives (3/3)(0 + 4 × 9 + 36) = 72, which equals the exact value.

Trap: in a Poisson problem asked "for 3 km" when the mean is given "per km", multiply the mean by 3 before using the formula.

## GATE CE: Engineering Mechanics and Solid Mechanics

### Statics
- Equilibrium of a planar body: ΣFx = 0, ΣFy = 0, ΣM = 0. A two-force member carries force along its own axis.
- Friction: limiting friction F = μN; angle of repose equals the angle of friction.

### Stress, strain and elastic constants
- E = 2G(1 + ν) = 3K(1 − 2ν). Poisson's ratio for isotropic materials lies between 0 and 0.5.
- Volumetric strain of a bar in uniaxial stress: εv = ε(1 − 2ν).

### Principal stresses and Mohr's circle
- For plane stress (σx, σy, τxy): centre C = (σx + σy)/2, radius R = √[((σx − σy)/2)² + τxy²]. Principal stresses σ₁,₂ = C ± R; maximum in-plane shear stress = R, acting on planes at 45° to the principal planes.
- Pure shear τ gives principal stresses +τ and −τ on planes at 45°.

### Bending, shear and torsion
- Cantilever of length L: free-end point load P gives fixed-end moment PL; a full UDL w gives wL²/2.
- Bending equation M/I = σ/y = E/R. Section modulus Z = I/y_max; for a rectangle bd²/6.
- Shear stress τ = VAȳ/(Ib). For a rectangle the peak is 1.5 times the average; for a solid circle 4/3 times.
- Torsion T/J = τ/r = Gθ/L; for a solid shaft τ_max = 16T/(πd³).

### Deflection and columns
| Beam and load | Maximum deflection |
|---|---|
| Simply supported, central point load P | PL³/(48EI) |
| Simply supported, full UDL w | 5wL⁴/(384EI) |
| Cantilever, end point load P | PL³/(3EI) |
| Cantilever, full UDL w | wL⁴/(8EI) |

Euler buckling load P = π²EI/Lₑ². Effective length Lₑ: both ends pinned L; one fixed and one free 2L; both fixed 0.5L; one fixed and one pinned about 0.7L.

Worked example: a pinned–pinned column 3 m long with EI = 900 kN·m² buckles at π² × 900/9 ≈ 987 kN.

Trap: when a cantilever carries both a UDL and an end load, add the two moments at the support; do not forget the lever arm L/2 for the UDL resultant.

## GATE CE: Structural Analysis

### Determinacy
- Plane frames: degree of static indeterminacy Ds = (number of reaction components + 3 × closed loops) − 3 − releases. A fixed base gives 3 reactions, a hinge 2 and a roller 1.
- Plane trusses: Ds = m + r − 2j.
- A portal frame with both bases fixed is indeterminate to degree 3; with one base hinged, degree 2; with both hinged, degree 1.

### Classical methods
- Propped cantilever with UDL w over span L: prop reaction 3wL/8, fixed-end moment wL²/8, maximum sagging moment 9wL²/128.
- Fixed-end moments: central point load PL/8; full UDL wL²/12.
- Slope-deflection and moment distribution: distribution factor = relative stiffness of the member ÷ sum at the joint; carry-over factor 1/2 to a fixed far end; stiffness 4EI/L for a far end fixed, 3EI/L for a far end pinned.

### Influence lines
- For a simply supported beam of span L, the influence line for bending moment at a section at distance a from the left support is a triangle of peak a(L − a)/L; at midspan the peak is L/4 and the ordinate falls by 1/2 per metre on either side.
- For a train of point loads, the moment at the section is Σ(load × ordinate). Try each heavy load at the section and keep the largest.
- Absolute maximum bending moment under a moving load train occurs under a load when the centre of the span bisects the distance between that load and the resultant.

Worked example: loads 80 kN and 40 kN, 3 m apart, on a 10 m simply supported span. Placing 80 kN at midspan: ordinates 2.5 and 1.0, moment = 200 + 40 = 240 kN·m.

Trap: a moving UDL longer than the span gives maximum midspan moment wL²/8 with the whole span loaded; a shorter UDL is placed so the section divides it in the same ratio as it divides the span.

## GATE CE: Construction Materials and Management

### Materials
- Cement: the main compounds are C₃S (early strength, heat), C₂S (later strength), C₃A (flash set, sulphate attack) and C₄AF. Gypsum controls setting. Initial setting time of OPC is not less than 30 minutes; final not more than 600 minutes.
- Concrete: strength falls as the water–cement ratio rises (Abrams' law). Workability is checked by slump, compaction factor or Vee-Bee time.
- Structural steel: yield strength, ultimate strength and elongation define the grade; high-strength deformed bars carry a 0.2 % proof stress.

### Estimation and scheduling
- CPM (deterministic times): earliest start EST, earliest finish EFT, latest start LST, latest finish LFT. Total float = LST − EST = LFT − EFT. Free float = EST of the next activity − EFT of the activity. Activities on the critical path have zero total float.
- PERT: expected time tₑ = (t₀ + 4tₘ + tₚ)/6 and variance σ² = ((tₚ − t₀)/6)². Project variance is the sum of variances along the critical path; take the square root for the standard deviation.
- Crashing reduces the duration of critical activities with the lowest cost slope first.

### Equipment and contracts
- Output of earthmoving equipment depends on bucket capacity, cycle time, fill factor and job efficiency.
- Item-rate contracts pay quantities actually executed at agreed unit rates; lump-sum contracts pay a fixed price for a defined scope.

Worked example: three critical activities with σ = 1, 2 and 2 days give a project σ of √(1 + 4 + 4) = 3 days, not 5.

Trap: never add standard deviations along a path; add the variances.

## GATE CE: Concrete Structures

### Limit state method (IS 456)
- Partial safety factors for material strength: 1.5 for concrete and 1.15 for steel. The design compressive stress in flexure is 0.67fck/1.5 = 0.446fck, and the stress block gives a compressive force 0.36fck b xᵤ acting 0.42xᵤ from the top.
- Steel design stress is 0.87fy.
- Limiting neutral-axis depth xᵤ,max/d: 0.53 for Fe 250, 0.48 for Fe 415 and 0.46 for Fe 500.

### Singly reinforced rectangular beam
1. Find xᵤ from 0.36fck b xᵤ = 0.87fy Ast.
2. If xᵤ ≤ xᵤ,max, the section is under-reinforced and Mᵤ = 0.87fy Ast (d − 0.42xᵤ).
3. If xᵤ > xᵤ,max, cap xᵤ at xᵤ,max and use Mᵤ,lim = 0.36fck b xᵤ,max (d − 0.42xᵤ,max).

Worked example: b = 250 mm, d = 450 mm, M 20, Fe 500, Ast = 942 mm². xᵤ = 0.87 × 500 × 942/(0.36 × 20 × 250) ≈ 228 mm > 0.46 × 450 = 207 mm, so the section is over-reinforced and the moment is capped at the limiting value.

### Other checks
- Shear: nominal shear stress τv = Vᵤ/(bd), compared with τc (depends on fck and the tension steel percentage) and τc,max.
- Serviceability: span/effective depth ratio 7 for cantilevers, 20 for simply supported and 26 for continuous beams (spans up to 10 m).
- Prestressed concrete: losses come from elastic shortening, creep, shrinkage, relaxation, friction and anchorage slip.

Trap: confusing 0.446fck (peak design stress) with 0.36fck (average over the depth xᵤ).

## GATE CE: Steel Structures

### Working basis (IS 800, limit state)
- Partial safety factors: γm0 = 1.10 for yielding and buckling, γm1 = 1.25 for ultimate (rupture). Welds: γmw = 1.25 for shop welds.
- Tension members: design strength is the least of gross yielding, net-section rupture and block shear.
- Compression members: slenderness λ = KL/r governs the design compressive stress through buckling curves a to d.

### Connections
- Fillet weld: effective throat = 0.7 × size; design strength per unit area fu/(√3 γmw); capacity = throat × effective length × that strength.
- Bolts: check shear, bearing and (for friction-grip bolts) slip.

### Plastic analysis
- Shape factor = plastic modulus Zp ÷ elastic modulus Ze: 1.5 for a rectangle, 16/(3π) ≈ 1.70 for a solid circle, 2.0 for a diamond (rhombus) section, about 1.12 to 1.15 for I-sections.
- Collapse loads: a simply supported beam with a central load collapses at 4Mp/L; a fixed beam with a central load at 8Mp/L; a fixed beam under UDL at 16Mp/L².

Worked example: an 8 mm fillet weld 120 mm long, fu = 410 MPa, shop weld: 5.6 × 120 × 410/(√3 × 1.25) ≈ 127 kN.

Trap: the throat, not the leg size, carries the stress.

## GATE CE: Soil Mechanics

### Phase relations and classification
- Se = wG; γd = Gγw/(1 + e); γsat = (G + e)γw/(1 + e). For a saturated soil w = e/G.
- Atterberg limits: plasticity index PI = LL − PL; liquidity index (w − PL)/PI. The A-line PI = 0.73(LL − 20) separates clays (above) from silts (below).
- Clay minerals: montmorillonite has the highest swelling and specific surface; kaolinite the least.

### Permeability and seepage
- Darcy's law v = ki. Flow net seepage per unit width q = kH(Nf/Nd).
- Critical hydraulic gradient ic = (G − 1)/(1 + e) = γ′/γw, usually close to 1. An upward gradient equal to ic gives quick (boiling) condition.

### Effective stress
- σ′ = σ − u. Below the water table use γsat for total stress and add pore pressure γw × depth below the water table, or work directly with submerged weight γ′ = γsat − γw.

### Consolidation
- Time t = Tᵥ Hd²/cᵥ, where Hd is the longest drainage path: half the thickness for double drainage, the full thickness for single drainage. T₅₀ = 0.197 and T₉₀ = 0.848.
- For the same degree of consolidation and same cᵥ, t ∝ Hd², which links a laboratory sample to the field layer.
- Settlement of normally consolidated clay: S = [Cc H/(1 + e₀)] log₁₀[(σ′₀ + Δσ)/σ′₀].

### Shear strength
- Mohr–Coulomb: τ = c′ + σ′ tan φ′. For cohesionless soil at failure sin φ = (σ₁ − σ₃)/(σ₁ + σ₃); σ₁ = σ₃ tan²(45° + φ/2).
- Unconfined compression strength qᵤ = 2cᵤ for a saturated clay (φᵤ = 0).

Worked example: a laboratory sample 25 mm thick, drained top and bottom, reaches 50 % consolidation in 8 min. A 5 m field layer drained top and bottom (Hd = 2.5 m) needs 8 × (2500/12.5)² = 320 000 min, about 222 days.

Trap: using the full sample thickness as Hd when the oedometer sample drains from both faces.

## GATE CE: Foundation Engineering

### Earth pressure
- Rankine: Kₐ = (1 − sin φ)/(1 + sin φ) and Kₚ = 1/Kₐ for a smooth vertical wall with horizontal backfill. At φ = 30°, Kₐ = 1/3 and Kₚ = 3.
- Active thrust for dry cohesionless backfill Pₐ = ½Kₐγ H², acting H/3 above the base. A surcharge q adds Kₐ q H acting at H/2.
- Earth pressure at rest K₀ ≈ 1 − sin φ′ for normally consolidated soil.

### Shallow foundations
- Terzaghi: qᵤ = cNc + qNq + 0.5γBNγ for a strip footing; for a square footing 1.3cNc + qNq + 0.4γBNγ. For φ = 0, Terzaghi's Nc = 5.7, Nq = 1, Nγ = 0; Skempton and Prandtl give 5.14 for a strip.
- A rising water table reduces the γ terms to submerged weight.
- Plate load tests and standard penetration test N-values give allowable pressures for settlement control.

### Deep foundations
- Pile in clay (α method): Qᵤ = α cᵤ (πdL) + 9cᵤ (πd²/4).
- Pile in sand: skin friction uses Kσ′ tan δ; base resistance uses σ′Nq up to a critical depth.
- Group capacity: the lesser of the sum of individual capacities × efficiency and the block failure capacity.

### Slopes and ground improvement
- Infinite slope in dry sand: factor of safety = tan φ/tan β. Ground improvement methods include preloading with vertical drains, compaction, stone columns and grouting.

Worked example: a 5 m wall with γ = 20 kN/m³ and φ = 30°: Pₐ = 0.5 × (1/3) × 20 × 25 ≈ 83.3 kN/m at 1.67 m above the base.

Trap: Terzaghi's value 5.7 and the Skempton value 5.14 are both quoted; read which method the question names.

## GATE CE: Fluid Mechanics and Hydraulics

### Basics
- Continuity Q = AV. Bernoulli along a streamline: p/ρg + V²/2g + z = constant.
- Venturimeter: Q = Cd a₁a₂√(2gh)/√(a₁² − a₂²), where h is the head difference in the flowing fluid. With a mercury manometer reading x, h = x(Sm/S − 1), i.e. 12.6x for water.

### Pipe flow
- Reynolds number Re = Vd/ν; laminar flow below about 2000. Laminar friction factor f = 64/Re.
- Darcy–Weisbach head loss hf = fLV²/(2gd).
- Hagen–Poiseuille: in laminar flow head loss is proportional to velocity.

### Boundary layer and forces
- Drag force FD = ½CD ρAV². Stokes' law applies for particle Reynolds number below about 1.

### Open-channel flow
- Specific energy E = y + V²/2g. For a rectangular channel the critical depth yc = (q²/g)^(1/3) and at critical flow yc = (2/3)E_min; Froude number is 1.
- Hydraulic jump in a rectangular channel: y₂/y₁ = ½[√(1 + 8F₁²) − 1]; energy loss = (y₂ − y₁)³/(4y₁y₂).
- Manning: V = (1/n)R^(2/3)S^(1/2). Gradually varied flow profiles are labelled M, S, C, H and A by slope type.

Worked example: y₁ = 0.4 m with F₁ = 3 gives y₂ = 0.2(√73 − 1) ≈ 1.51 m.

Trap: the manometer reading is not the pressure head; multiply by (13.6 − 1) for mercury under water.

## GATE CE: Hydrology and Irrigation

### Hydrologic cycle and rainfall
- Mean areal rainfall: arithmetic mean, Thiessen polygon or isohyetal method.
- Φ-index: the constant loss rate above which all rainfall becomes runoff. Find it by trial: assume all intervals contribute, compute Φ, then drop intervals whose intensity is below Φ and recompute. The W-index averages infiltration over the whole storm and is never larger than Φ.

### Runoff and hydrographs
- Rational formula: Q = CiA/3.6 (Q in m³/s, i in mm/h, A in km²).
- A unit hydrograph is the direct runoff hydrograph from 1 cm of effective rainfall of a given duration over the catchment. Area under a unit hydrograph (volume) = catchment area × 1 cm.
- Flood routing: Muskingum for channels; the storage (Puls) method for reservoirs.

### Groundwater
- Confined aquifer, steady radial flow (Thiem): Q = 2πKb(h₂ − h₁)/ln(r₂/r₁). Unconfined: Q = πK(h₂² − h₁²)/ln(r₂/r₁).

### Irrigation
- Duty D (ha/cumec), base period B (days) and delta Δ (m): Δ = 8.64B/D.
- Consumptive use, field capacity and permanent wilting point set irrigation intervals.
- Canal design: Lacey's regime theory; weirs on permeable foundations use Khosla's method for uplift and exit gradient.

Worked example: B = 120 days and D = 1728 ha/cumec give Δ = 8.64 × 120/1728 = 0.6 m.

Trap: in Φ-index problems, check that every interval kept in the calculation has intensity above the final Φ.

## GATE CE: Environmental Engineering

### Water quality and treatment
- Hardness as CaCO₃ = concentration × (50/equivalent weight). Equivalent weights: Ca²⁺ 20, Mg²⁺ about 12.
- Sedimentation: Stokes' law vs = g(Gs − 1)d²/(18ν) for laminar settling. An ideal settling tank removes all particles whose settling velocity exceeds the overflow rate Q/A.
- Chlorination: HOCl is a far stronger disinfectant than OCl⁻; lower pH favours HOCl.

### Wastewater
- BOD: BODt = L₀(1 − e^(−kt)) with k to base e. Ultimate BOD L₀ = BOD₅/(1 − e^(−5k)).
- Activated sludge: food-to-microorganism ratio F/M = QS₀/(VX); hydraulic retention time V/Q; mean cell residence time = VX/(mass of solids wasted per day).
- Sewer design uses self-cleansing velocity to avoid deposition.

### Air pollution and solid waste
- Plume shapes: looping in super-adiabatic (unstable) conditions, coning in neutral or slightly stable conditions, fanning under an inversion, lofting with an inversion below the stack and unstable air above, fumigation with the reverse.
- Municipal solid waste: collection, transfer, processing (composting, incineration) and sanitary landfill with liner and leachate control.

Worked example: BOD₅ = 150 mg/L with k = 0.2 /day gives L₀ = 150/(1 − e^(−1)) ≈ 237 mg/L.

Trap: k given to base 10 must be multiplied by 2.303 before use in e^(−kt).

## GATE CE: Transportation Engineering

### Geometric design
- Stopping sight distance = vt + v²/(2gf), with v in m/s, reaction time t (2.5 s in IRC practice) and longitudinal friction f.
- Superelevation: e + f = v²/(gR) = V²/(127R) with V in km/h. IRC procedure for mixed traffic: compute e for 75 % of the design speed ignoring friction; if it exceeds the maximum (0.07 for plain and rolling terrain), provide the maximum and check that the friction needed at full speed is within 0.15.

### Pavement design
- Vehicle damage factor by the fourth-power rule: (axle load/standard axle load)⁴, with the standard single axle 80 kN.
- Flexible pavements spread load through layers; rigid pavements are checked for wheel-load, temperature (warping) and friction stresses.

### Traffic engineering
- Fundamental relation q = k × v. Greenshields' linear speed–density model: maximum flow vf kj/4 occurs at half the free-flow speed and half the jam density.
- Webster's optimum signal cycle C₀ = (1.5L + 5)/(1 − Y), where L is total lost time per cycle and Y the sum of critical flow ratios.

### Railways and airports
- Railway: cant, cant deficiency and negative cant on curves. Airport runway length is corrected for elevation, temperature and gradient.

Worked example: V = 60 km/h, t = 2.5 s, f = 0.35: SSD = 16.67 × 2.5 + 16.67²/(2 × 9.81 × 0.35) ≈ 41.7 + 40.5 = 82.1 m.

Trap: converting km/h to m/s (divide by 3.6) before using g in SSD formulas.

## GATE CE: Surveying and Geomatics

### Levelling and traverse
- Height of instrument method: HI = RL of benchmark + backsight; RL of a point = HI − foresight.
- Curvature correction −0.0785d² and combined curvature and refraction −0.0673d² (metres, d in km). Reciprocal levelling cancels collimation error, curvature and refraction.
- Closed traverse: sum of interior angles = (2n − 4) × 90°.

### Tacheometry and curves
- Stadia with an analytic lens (additive constant zero), multiplying constant k, staff intercept s and vertical angle θ: horizontal distance D = ks cos²θ; vertical component V = ks sin 2θ/2.
- Simple circular curve: tangent length R tan(Δ/2); length of curve πRΔ/180.

### Geomatics
- Map projections preserve one property at the cost of others (conformal, equal-area, equidistant). UTM divides the globe into 6° zones.
- Photogrammetry: scale of a vertical photograph = f/(H − h). Relief displacement d = rh/H.
- GNSS positioning needs signals from at least four satellites; remote sensing uses spectral signatures.

Worked example: k = 100, s = 1.5 m, θ = 8°: D = 150 cos²8° ≈ 147.1 m.

Trap: taking D = ks cos θ (missing the square) for an inclined sight.
