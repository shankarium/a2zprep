# GATE EE: Electrical Engineering Revision Notes

These notes cover the subject part of the GATE Electrical Engineering (EE) paper, one section per area of the official syllabus. The subject part carries 85 marks in 55 questions, of which about 13 marks are Engineering Mathematics. Multiple-choice questions lose one third of their marks for a wrong answer; numerical-answer questions have no negative marking, so always attempt them. Each section gives the formulas that are asked again and again, one short worked example, and the traps that cost marks.

## GATE EE: Engineering Mathematics

### Linear algebra
- det(A) = product of eigenvalues; trace(A) = sum of eigenvalues. The eigenvalues of Aᵏ are λᵏ, of A⁻¹ are 1/λ, of A + cI are λ + c.
- A triangular matrix has its diagonal entries as eigenvalues.
- For Ax = b with n unknowns: unique solution if rank(A) = rank([A|b]) = n; infinitely many if rank(A) = rank([A|b]) < n; no solution if rank(A) < rank([A|b]).
- det(kA) = kⁿ det(A) for an n × n matrix.

### Calculus and vector calculus
- Green's theorem: ∮(P dx + Q dy) = ∬(∂Q/∂x − ∂P/∂y) dA, curve traversed counter-clockwise.
- Gauss (divergence) theorem: ∯ F·dS = ∭ ∇·F dV. Stokes: ∮ F·dl = ∬ (∇×F)·dS.
- Directional derivative of φ along unit vector â: ∇φ·â.

### Differential equations
- Constant-coefficient linear ODE: roots m of the auxiliary equation. Distinct real roots give C₁e^(m₁x) + C₂e^(m₂x); a repeated root m gives (C₁ + C₂x)e^(mx); complex roots α ± jβ give e^(αx)(C₁cos βx + C₂sin βx).
- Cauchy–Euler equation x²y″ + axy′ + by = 0: substitute x = eᵗ to get constant coefficients.

### Complex variables
- Residue at a simple pole z₀: lim (z − z₀)f(z). At a pole of order m: (1/(m−1)!) × the (m−1)th derivative of (z − z₀)ᵐ f(z) at z₀.
- Cauchy's residue theorem: ∮ f(z) dz = 2πj × (sum of residues inside C).

### Probability and statistics
- Total probability: P(B) = Σ P(Aᵢ)P(B|Aᵢ). Bayes: P(Aᵢ|B) = P(Aᵢ)P(B|Aᵢ)/P(B).
- For a pdf f(x): ∫f dx = 1, mean = ∫x f dx, variance = E[X²] − (E[X])².
- Binomial: mean np, variance npq. Poisson: mean = variance = λ. Uniform on (a, b): mean (a+b)/2, variance (b−a)²/12.

Worked example: f(x) = kx on 0 ≤ x ≤ 2. Then k·2 = 1 gives k = 1/2, and the mean is ∫x·(x/2) dx from 0 to 2 = 8/6 = 4/3.

Traps: a repeated root needs the factor x; Green's theorem sign flips for a clockwise path; "rank equal but less than n" means infinitely many solutions, not none.

## GATE EE: Electric Circuits

### Analysis tools
- Nodal analysis: KCL at each non-reference node, currents leaving = 0. Mesh analysis: KVL around each mesh. A dependent source is kept in the equations and its controlling variable is written in terms of node voltages or mesh currents.
- Thevenin: V_th = open-circuit voltage, R_th = V_oc/I_sc (use this when dependent sources are present; with independent sources only, kill them and look back).
- Maximum power transfer: R_L = R_th gives P_max = V_th²/(4R_th). For AC, Z_L = Z_th* gives P_max = |V_th|²/(4R_th).
- Superposition applies to independent sources only; never switch off a dependent source.

### Transients
- First-order: x(t) = x(∞) + [x(0⁺) − x(∞)]e^(−t/τ), with τ = RC or L/R using the Thevenin resistance seen by the element.
- Inductor current and capacitor voltage cannot jump. A resistor's voltage can jump at t = 0⁺.
- Series RLC: α = R/2L, ω₀ = 1/√(LC). Overdamped if α > ω₀, critically damped if α = ω₀, underdamped if α < ω₀.

### Resonance and AC power
- Series resonance: ω₀ = 1/√(LC), Q = ω₀L/R = (1/R)√(L/C), bandwidth = ω₀/Q. Parallel RLC: Q = R√(C/L).
- Complex power S = VI* = P + jQ; pf = P/|S|.
- Balanced three-phase: star V_L = √3V_ph, I_L = I_ph; delta V_L = V_ph, I_L = √3I_ph. P = √3 V_L I_L cos φ, Q = √3 V_L I_L sin φ in both.

### Two-port networks
- Z-parameters: V₁ = Z₁₁I₁ + Z₁₂I₂, V₂ = Z₂₁I₁ + Z₂₂I₂. Y = Z⁻¹. Reciprocal network: Z₁₂ = Z₂₁; symmetric: also Z₁₁ = Z₂₂.
- For a T network with series arms Za, Zb and shunt arm Zc: Z₁₁ = Za + Zc, Z₂₂ = Zb + Zc, Z₁₂ = Z₂₁ = Zc.
- ABCD: AD − BC = 1 for a reciprocal network.

Worked example: a 12 V source in series with 3 Ω feeds node A; 6 Ω connects A to ground. V_th = 12 × 6/9 = 8 V and R_th = 3 || 6 = 2 Ω, so the maximum power to a load across A and ground is 64/8 = 8 W.

Traps: a dependent current source in parallel can make a node voltage exceed the source voltage; use line voltage with √3 and phase voltage without it, never both.

## GATE EE: Electromagnetic Fields

### Electrostatics
- Coulomb: F = q₁q₂/(4πε₀r²), ε₀ = 8.854 × 10⁻¹² F/m. Point charge field E = Q/(4πε₀r²).
- Gauss's law: ∯ D·dS = Q_enclosed. Infinite line charge: E = ρ_L/(2πε₀r). Infinite sheet: E = ρ_s/(2ε₀). Uniformly charged sphere of radius a: E = Qr/(4πε₀a³) inside, Q/(4πε₀r²) outside.
- Potential V = −∫E·dl; E = −∇V. Energy density ½εE².
- Capacitance: parallel plate C = εA/d; coaxial C = 2πεl/ln(b/a); isolated sphere C = 4πεa. Dielectric layers in series: add d/ε terms.
- Boundary conditions: tangential E continuous; normal D jumps by the surface charge.

### Magnetostatics and induction
- Biot–Savart: dB = μ₀I dl × â_R/(4πR²). Infinite straight wire: B = μ₀I/(2πr). Centre of a circular loop: B = μ₀I/(2a). Long solenoid: B = μ₀nI.
- Ampère's law: ∮H·dl = I_enclosed.
- Lorentz force F = q(E + v × B); force on a conductor F = I l × B.
- Faraday's law: emf = −dλ/dt. Motional emf of a rod of length l moving at v perpendicular to B: e = Blv.
- Inductance L = Nφ/I = N²/ℜ, with reluctance ℜ = l/(μA). Mutual inductance M = k√(L₁L₂). Energy ½LI².
- Magnetic circuits mirror resistive circuits: mmf NI = φ × total reluctance; an air gap usually dominates.

Worked example: a rod 0.4 m long moves at 5 m/s across B = 0.5 T on rails closed by a 1 Ω resistor. e = 0.5 × 0.4 × 5 = 1 V, I = 1 A, and the force needed to keep it moving is BIl = 0.2 N, exactly balancing the electrical power I²R = 1 W = F × v.

Traps: centre of a loop has no π in the denominator but a long wire does; inside a uniformly charged sphere the field rises linearly with r.

## GATE EE: Signals and Systems

### Signals and system properties
- Sum of sinusoids is periodic only if the ratio of frequencies is rational; the fundamental frequency is the HCF of the individual frequencies.
- Linearity: additivity and homogeneity (y = x + 1 fails). Time invariance: a shift of input only shifts the output (y = t·x(t) and y = x(2t) fail). Causal: output depends on present and past input only. BIBO stable LTI system: ∫|h(t)|dt finite.
- RMS of a sum of a DC term and sinusoids of different frequencies: √(V_dc² + Σ V_rms,k²). A sinusoid of peak Vm has RMS Vm/√2 and full-cycle average 0.

### Transforms
- Fourier series of a periodic signal; Parseval's theorem relates power to the sum of |cₖ|².
- Fourier transform pairs: rect ↔ sinc; e^(−at)u(t) ↔ 1/(a + jω). Time shift multiplies by e^(−jωt₀).
- Laplace: e^(−at)u(t) ↔ 1/(s + a), tⁿe^(−at)u(t) ↔ n!/(s + a)ⁿ⁺¹. Initial value: x(0⁺) = lim sX(s) as s → ∞; final value: lim sX(s) as s → 0, only if all poles of sX(s) are in the left half-plane.
- Z-transform: aⁿu[n] ↔ z/(z − a), ROC |z| > |a|; −aⁿu[−n−1] ↔ z/(z − a), ROC |z| < |a|. A two-sided sequence has an annular ROC. An LTI system is stable if the ROC contains the unit circle, causal if the ROC is outside the outermost pole.

### Sampling
- Nyquist rate = 2 f_max. A tone of frequency f sampled at f_s appears at |f − k f_s| for the integer k that brings it into 0 to f_s/2 (aliasing).

Worked example: x(t) = cos(60πt) + cos(90πt) has frequencies 30 Hz and 45 Hz; their HCF is 15 Hz, so the period is 1/15 s.

Traps: same algebraic X(z) can belong to different sequences; always state the ROC. The final value theorem gives nonsense for unstable or oscillatory signals.

## GATE EE: Electrical Machines

### Transformers
- EMF equation E = 4.44 f N φ_m. Turns ratio a = N₁/N₂; referring impedance to primary multiplies by a².
- Open-circuit test (on the LV side): core loss and magnetising branch. Short-circuit test (on the HV side): full-load copper loss and series impedance.
- Approximate regulation: ε_r cos φ ± ε_x sin φ (plus for lagging, minus for leading). Zero regulation occurs at a leading pf with tan φ = ε_r/ε_x.
- Efficiency η = xS cos φ/(xS cos φ + P_core + x²P_cu,FL). Maximum efficiency at x = √(P_core/P_cu,FL), where copper loss equals core loss.
- Autotransformer saving in copper = 1 − 1/a for ratio a; parallel operation needs the same polarity, voltage ratio and phase sequence, and preferably equal per-unit impedance.

### DC machines
- E = PφZN/(60A); torque T = PφZI_a/(2πA). Motor: V = E_b + I_aR_a; speed N ∝ E_b/φ.
- Shunt motor: almost constant speed. Series motor: T ∝ I_a² at light saturation, never started on no load.
- Speed control: armature-voltage control below base speed, field weakening above base speed.

### Induction machines
- N_s = 120f/P; slip s = (N_s − N)/N_s; rotor frequency = sf.
- Power split: air-gap power P_ag : rotor copper loss : developed mechanical power = 1 : s : (1 − s).
- Torque T = (3/ω_s) × V²(R₂/s)/[(R₂/s)² + X₂²] with stator impedance neglected. Maximum torque at s_m = R₂/X₂, independent of R₂ in magnitude. T/T_max = 2/(s/s_m + s_m/s), so T_st/T_max = 2s_m/(1 + s_m²).
- Starting: star–delta gives one third of the direct-on-line starting current and torque. A single-phase induction motor has no starting torque without an auxiliary winding.

### Synchronous machines
- Per phase, generator: E = V + jI X_s (R_a neglected). Power to an infinite bus P = 3EV sin δ/X_s with per-phase quantities.
- Over-excited synchronous motor draws leading current (synchronous condenser); V-curves plot armature current against field current.

Worked example: a 4-pole, 50 Hz motor runs at 1455 rpm. N_s = 1500 rpm, s = 0.03, and the rotor current frequency is 1.5 Hz. With 10 kW air-gap power, rotor copper loss is 300 W.

Traps: in regulation use pf sign correctly; P_ag, not stator input, is split by slip; maximum efficiency depends on load fraction, not on pf.

## GATE EE: Power Systems

### Per-unit, lines and cables
- Z_base = kV²/MVA. Change of base: Z_new = Z_old × (MVA_new/MVA_old) × (kV_old/kV_new)².
- Short line: V_s = V_r + IZ. Medium line nominal-π: A = D = 1 + YZ/2, B = Z, C = Y(1 + YZ/4). Surge impedance Z_c = √(L/C); surge impedance loading SIL = V_L²/Z_c.
- Ferranti effect: on a lightly loaded long line the receiving-end voltage exceeds the sending-end voltage.
- HVDC is economical beyond the break-even distance and allows asynchronous ties.

### Load flow and dispatch
- Bus admittance matrix: Y_ii = sum of admittances connected to bus i (including line-charging halves), Y_ij = −(admittance between i and j).
- Gauss–Seidel: simple, slow, many iterations. Newton–Raphson: quadratic convergence, few iterations, Jacobian at each step.
- Economic dispatch without losses: all units run at equal incremental cost λ, with ΣP = demand.

### Faults and stability
- Symmetrical three-phase fault: I_f = E/X₁. Fault MVA = base MVA/X_pu.
- Line-to-ground fault: I_f = 3E/(Z₁ + Z₂ + Z₀ + 3Z_f). Line-to-line: I_f = √3E/(Z₁ + Z₂). Double line-to-ground: positive-sequence current E/(Z₁ + Z₂ || (Z₀ + 3Z_f)).
- Swing equation: (2H/ω_s) d²δ/dt² = P_m − P_e. Power–angle curve P = P_max sin δ, P_max = EV/X.
- Equal area criterion. For a fault that reduces electrical output to zero and is cleared with the original network restored: cos δ_cr = (π − 2δ₀) sin δ₀ − cos δ₀.

### Control and protection
- Frequency is tied to active power balance (governor droop R: Δf = −ΔP × R); voltage is tied to reactive power.
- Distance relays measure impedance; differential relays compare currents in and out of a zone. SF₆ and vacuum breakers dominate at high and medium voltage.

Worked example: a 25 MVA, 11 kV generator with X = 0.15 pu is moved to a 100 MVA base: X = 0.15 × 100/25 = 0.6 pu.

Traps: a line-to-ground fault on a solidly grounded generator can exceed the three-phase fault current when Z₀ < Z₁; line charging adds positive susceptance to the diagonal of Y_bus.

## GATE EE: Control Systems

### Modelling
- Closed-loop transfer function with negative feedback: G/(1 + GH). Mason's gain formula: T = Σ P_kΔ_k/Δ.
- Standard second-order: ω_n²/(s² + 2ζω_n s + ω_n²). Peak overshoot M_p = e^(−πζ/√(1−ζ²)); peak time π/ω_d; 2% settling time ≈ 4/(ζω_n); ω_d = ω_n√(1−ζ²).

### Steady-state error (unity feedback)
- K_p = lim G(s), K_v = lim sG(s), K_a = lim s²G(s), all as s → 0.
- Step error 1/(1 + K_p), ramp error 1/K_v, parabola error 1/K_a. A type-1 system has zero step error and finite ramp error.

### Stability
- Routh–Hurwitz: number of sign changes in the first column = number of right-half-plane roots. A full row of zeros signals symmetric roots; the auxiliary polynomial gives the frequency of sustained oscillation.
- For s³ + as² + bs + K: stable when 0 < K < ab, oscillating at ω = √b when K = ab.
- Nyquist: Z = N + P (clockwise encirclements of −1 plus open-loop right-half-plane poles).
- Gain margin = 1/|G(jω_pc)| at the phase crossover (phase −180°); phase margin = 180° + ∠G(jω_gc) at the gain crossover (|G| = 1).

### Compensators and state space
- Lead compensator adds phase near crossover and speeds response; lag improves steady-state error; PI removes step error, PD adds damping, PID does both.
- State model ẋ = Ax + Bu, y = Cx + Du. Transfer function C(sI − A)⁻¹B + D. State transition matrix Φ(t) = L⁻¹[(sI − A)⁻¹]. Controllability: rank [B AB …] = n.

Worked example: G(s) = 4/(s(s + 2)) with unity feedback gives s² + 2s + 4, so ω_n = 2 rad/s and ζ = 0.5; overshoot ≈ 16.3%.

Traps: ramp error is infinite for a type-0 system, not zero; a gain margin in dB is 20 log₁₀ of the ratio.

## GATE EE: Electrical and Electronic Measurements

### Instruments
- PMMC: deflecting torque ∝ I, uniform scale, DC only, reads average. Moving iron: torque ∝ I², reads RMS, AC or DC. Electrodynamometer wattmeter: reads average of v·i.
- Ammeter shunt R_sh = R_m/(m − 1) for range multiplication m. Voltmeter series multiplier R_se = V/I_fs − R_m.
- Instrument transformers: CT secondary must never be left open; ratio and phase-angle errors depend on burden.
- Energy meter constant in revolutions per kWh; creep is rotation at no load.

### Power measurement
- Two-wattmeter method for a balanced load: P = W₁ + W₂, tan φ = √3(W₁ − W₂)/(W₁ + W₂). At pf 0.5 one wattmeter reads zero; below 0.5 one reads negative.

### Bridges
- Wheatstone: P/Q = R/S. Maxwell inductance–capacitance bridge: L_x = R₂R₃C₁, R_x = R₂R₃/R₁, where R₁ is in parallel with C₁ in the arm opposite the unknown. Schering bridge: capacitance and loss angle. Wien bridge: frequency, f = 1/(2π√(R₁R₂C₁C₂)).
- General balance rule: products of opposite-arm impedances are equal, both in magnitude and angle.

### Errors and digital instruments
- Limiting error of a product or quotient: add the percentage errors. Of a sum: add the absolute errors.
- Resolution of an n-bit converter: full scale/2ⁿ. A 3½-digit meter shows up to 1999.
- Oscilloscope Lissajous figures: f_y/f_x = horizontal tangencies/vertical tangencies.

Worked example: a meter of 50 Ω with 2 mA full scale is to read 1 A. m = 500, so R_sh = 50/499 ≈ 0.1002 Ω.

Traps: the two-wattmeter formula uses the difference over the sum; a voltmeter multiplier subtracts the meter's own resistance.

## GATE EE: Analog and Digital Electronics

### Diodes and transistors
- Half-wave rectifier average Vm/π; full-wave 2Vm/π. A clamper shifts the waveform; a clipper cuts it.
- Zener regulator: I_s = (V_in − V_z)/R_s, I_L = V_z/R_L, I_z = I_s − I_L. The zener must keep I_z above its knee current.
- BJT voltage-divider bias (base current neglected): V_B = V_CC R₂/(R₁ + R₂), I_E = (V_B − V_BE)/R_E, V_CE = V_CC − I_C R_C − I_E R_E.

### Op-amps and circuits
- Ideal op-amp with negative feedback: virtual short, no input current. Inverting gain −R_f/R_in; non-inverting 1 + R_f/R₁; summing amplifier V_o = −R_f Σ(V_k/R_k).
- Integrator V_o = −(1/RC)∫V_in dt; differentiator V_o = −RC dV_in/dt. Schmitt trigger uses positive feedback for hysteresis.
- Barkhausen criterion for oscillation: loop gain 1 with phase 0° or 360°. RC phase-shift oscillator: f = 1/(2πRC√6), gain ≥ 29. Wien bridge: f = 1/(2πRC), gain 3.
- 555 astable: t_high = 0.693(R_A + R_B)C, t_low = 0.693R_B C.

### Digital logic
- Boolean algebra and K-maps: group 1s in powers of two, as large as possible. A 2ⁿ-to-1 multiplexer implements any n-variable function; a decoder with an OR gate does too.
- Flip-flops: D (Q⁺ = D), JK (Q⁺ = JQ′ + K′Q), T (Q⁺ = T ⊕ Q). An n-bit ring counter has n states; an n-bit Johnson counter has 2n.
- A synchronous counter is analysed by writing next-state equations from the flip-flop inputs and tabulating.
- ADC/DAC resolution = full scale/2ⁿ. Successive-approximation ADC takes n clock cycles; flash ADC uses 2ⁿ − 1 comparators.

Worked example: an inverting amplifier with R_f = 47 kΩ and R_in = 4.7 kΩ driven by 0.3 V gives V_o = −3 V.

Traps: in a zener regulator, the load can starve the zener; base current is ignored only when the question says β is large.

## GATE EE: Power Electronics

### Devices
- SCR: turned on by gate pulse when forward biased; turned off only when current falls below holding current. Latching current > holding current.
- MOSFET: voltage-controlled, fast, used at high frequency; IGBT combines MOSFET gate with bipolar conduction, used at medium frequency and high power.

### DC–DC converters (continuous conduction, ideal)
- Buck: V_o = DV_in; inductor ripple ΔI = (V_in − V_o)D/(Lf).
- Boost: V_o = V_in/(1 − D); average inductor current = I_o/(1 − D).
- Buck–boost: |V_o| = V_in D/(1 − D), polarity reversed; average inductor current = I_o/(1 − D).

### Rectifiers
- Single-phase full converter with continuous current: V_o = (2Vm/π) cos α. Semi-converter: (Vm/π)(1 + cos α).
- Three-phase full converter: V_o = (3√2 V_L/π) cos α ≈ 1.35 V_L cos α. Three-phase diode bridge: 1.35 V_L.
- Input power factor = distortion factor × displacement factor. For a single-phase full converter with ripple-free current, the supply current is a square wave with distortion factor 2√2/π ≈ 0.9.

### Inverters
- Single-phase full bridge, square wave: fundamental RMS = 4V_dc/(π√2) ≈ 0.9V_dc. Half bridge: half of this.
- Three-phase 180° conduction: line voltage RMS = 0.816V_dc. Sinusoidal PWM: fundamental amplitude proportional to modulation index m_a for m_a ≤ 1; harmonics move to around the carrier frequency.

Worked example: a buck converter with V_in = 60 V, D = 0.5, L = 0.5 mH and f = 30 kHz has V_o = 30 V and ripple ΔI = 30 × 0.5/(0.5 × 10⁻³ × 30 × 10³) = 1 A.

Traps: the boost and buck–boost inductor carries more than the load current; cos α applies to the full converter, (1 + cos α)/2 shape to the semi-converter.
