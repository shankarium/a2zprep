# GATE EC: Electronics and Communication Revision Notes

These notes follow the eight sections of the official GATE EC syllabus, with Networks and Signals and Systems kept as two headings because they are tested as two separate skill sets. The subject part of the paper carries 85 marks: about 13 marks of Engineering Mathematics and the rest spread fairly evenly over the core areas. One-mark MCQs lose 1/3 mark when wrong, two-mark MCQs lose 2/3, and numerical-answer (NAT) questions carry no negative marking, so always attempt NATs. Each section gives the core results, a worked example and the traps that cost marks.

## GATE EC: Engineering Mathematics

### Linear algebra
- Rank = number of independent rows. For Ax = b with n unknowns: rank(A) ≠ rank([A|b]) gives no solution; equal ranks = n give a unique solution; equal ranks < n give infinitely many.
- Sum of eigenvalues = trace; product = determinant. If λ is an eigenvalue of A, then p(λ) is an eigenvalue of p(A) (for example λ² + 1 for A² + I) and 1/λ for A⁻¹.
- Real symmetric matrices have real eigenvalues and orthogonal eigenvectors.

### Calculus and vector analysis
- Local extremum of f(x, y): set fₓ = f_y = 0, then D = fₓₓf_yy − fₓy². D > 0 with fₓₓ > 0 is a minimum, D > 0 with fₓₓ < 0 a maximum, D < 0 a saddle.
- Divergence theorem: ∮ F·dS = ∫ (∇·F) dV. Stokes: ∮ F·dl = ∫ (∇×F)·dS. Green's theorem is Stokes in a plane.
- ∇×(∇f) = 0 and ∇·(∇×F) = 0 always.

### Differential equations
- For ay'' + by' + cy = 0, solve the auxiliary equation. Distinct roots give C₁e^(m₁x) + C₂e^(m₂x); a repeated root m gives (C₁ + C₂x)e^(mx); complex roots α ± jβ give e^(αx)(C₁cos βx + C₂sin βx).
- Euler–Cauchy x²y'' + axy' + by = 0: substitute y = x^m.

### Complex analysis
- f = u + jv is analytic where the Cauchy–Riemann equations uₓ = v_y and u_y = −vₓ hold.
- Residue at a simple pole a: lim (z − a)f(z). At a pole of order m: the (m − 1)th derivative of (z − a)^m f(z), divided by (m − 1)!.
- ∮ f dz = 2πj × (sum of residues inside the contour).

### Probability
- Bayes: P(A|B) = P(B|A)P(A)/P(B). Binomial mean np, variance np(1 − p); Poisson mean = variance = λ; exponential with rate λ has mean 1/λ and is memoryless.

Worked example: eigenvalues of A are 2 and −1, so the eigenvalues of A² − A are 2 and 2, and det(A² − A) = 4.

Trap: when a question gives the eigenvalues, never try to build the matrix. Work with eigenvalues directly.

## GATE EC: Networks

### Analysis tools
- Nodal analysis uses KCL with node voltages; mesh analysis uses KVL with loop currents. Supernodes and supermeshes handle sources between nodes or shared by meshes.
- Thevenin: V_th is the open-circuit voltage and R_th the resistance seen with independent sources switched off. With dependent sources, use a test source to find R_th.
- Maximum power transfer: a resistive load takes P_max = V_th²/(4R_th) at R_L = R_th. For a complex source impedance, Z_L = Z_th* (the conjugate).
- Delta to star: R_a = R_ab R_ac/(R_ab + R_bc + R_ca). Star to delta: R_ab = (R_aR_b + R_bR_c + R_cR_a)/R_c. Use this for an unbalanced bridge.

### Transients
- First order: x(t) = x(∞) + [x(0⁺) − x(∞)]e^(−t/τ), with τ = RC or L/R using the Thevenin resistance seen by C or L.
- Capacitor voltage and inductor current cannot jump.
- Series RLC: ω₀ = 1/√(LC), Q = (1/R)√(L/C), bandwidth = R/L rad/s. Parallel RLC: Q = R√(C/L).

### AC power
- Complex power S = V I* = P + jQ. For a load Z with rms voltage V, S = V²/Z*. Power factor = P/|S|.

### Two-port networks
- z, y, h and ABCD parameters. Reciprocal when z₁₂ = z₂₁ (y₁₂ = y₂₁, AD − BC = 1). Symmetric when z₁₁ = z₂₂ as well.
- Y = Z⁻¹, so y₁₁ = z₂₂/Δz.
- Superposition: switch off all independent sources but one (voltage sources become shorts, current sources become opens), then add the responses. Dependent sources always stay in the circuit.
- Reciprocity: in a network of linear passive elements, swapping the positions of an ideal source and an ideal ammeter leaves the reading unchanged.

Worked example: a 12 V source with a 4 Ω series resistor feeds a 12 Ω shunt resistor. Then V_th = 9 V, R_th = 3 Ω and P_max = 81/12 = 6.75 W.

Traps: use the conjugate when computing S = V I*. The time constant uses the resistance seen from the capacitor, not the source resistance alone.

## GATE EC: Signals and Systems

### System properties
- Linear means superposition holds. Time-invariant means a shift in the input gives the same shift in the output. Multiplying by a time function such as cos ω₀t keeps a system linear but makes it time-variant.
- Causal: h(t) = 0 for t < 0. BIBO stable: ∫|h(t)|dt < ∞. For a rational H(s) that is causal, all poles must lie in the left half-plane.
- Group delay = −dφ/dω; phase delay = −φ/ω. A linear-phase system has equal, constant delays.

### Fourier and sampling
- Fourier series power: P = a₀² + Σ|aₙ|²/2 for cosine amplitudes aₙ (Parseval).
- A product of sinusoids creates sum and difference frequencies. The Nyquist rate is twice the highest frequency present after expanding products.
- Ideal reconstruction uses a low-pass filter with cut-off between f_max and f_s − f_max.
- Sampling below the Nyquist rate folds a component at f to |f − kf_s|. For example, a 700 Hz tone sampled at 1 kHz appears at 300 Hz after reconstruction.
- Useful Fourier pairs: a rectangular pulse of width T has a sinc spectrum with first zero at 1/T; a time shift adds linear phase; multiplying by cos ω₀t shifts the spectrum to ±ω₀ with half the amplitude.

### Laplace and z-transform
- Partial fractions give the impulse response: A/(s + a) ↔ Ae^(−at)u(t).
- Region of convergence (ROC): right-sided sequences have ROC outside the outermost pole, left-sided ones inside the innermost pole, and two-sided ones an annulus.
- A discrete system is stable when the ROC contains |z| = 1. It is causal when the ROC is |z| > r_max.

### DFT and filters
- An N-point DFT gives samples of the DTFT; circular convolution corresponds to the product of DFTs.
- FIR filters can have exactly linear phase (symmetric coefficients) and are always stable. IIR filters need fewer coefficients but are designed from analog prototypes (bilinear transform: s = (2/T)(1 − z⁻¹)/(1 + z⁻¹)).

Worked example: x[n] = {1, 2, 3} and h[n] = {1, −1, 2} from n = 0. Linear convolution gives {1, 1, 3, 1, 6}.

Traps: a two-sided ROC can be stable yet non-causal. The Nyquist rate is the minimum sampling rate, which is twice the highest frequency, not the bandwidth.

## GATE EC: Electronic Devices

### Semiconductor basics
- Mass action: n·p = nᵢ². In n-type material n ≈ N_D and p = nᵢ²/N_D. With compensation, the net doping is N_D − N_A.
- Direct band-gap materials (GaAs, InP) emit light efficiently and are used in LEDs and lasers. Indirect band-gap materials (Si, Ge) need a phonon and are poor emitters. The emission wavelength is λ (μm) ≈ 1.24/E_g (eV).
- Conductivity σ = q(nμₙ + pμₚ), resistivity ρ = 1/σ and R = ρL/A.
- Drift current depends on the field and mobility. Diffusion current depends on the concentration gradient: J = qD dn/dx. The Einstein relation is D/μ = V_T.

### p-n junction
- Built-in potential V_bi = V_T ln(N_A N_D/nᵢ²). Depletion width W ∝ √(V_bi + V_R). Junction capacitance C ∝ 1/√(V_bi + V_R).
- Diode current I = I_s(e^(V/ηV_T) − 1). A tenfold current change needs about 60 mV (η = 1, room temperature).
- A Zener diode uses reverse breakdown. Zener breakdown dominates below about 5 V and avalanche breakdown above it.

### BJT and MOSFET
- BJT: I_C = βI_B, gₘ = I_C/V_T, r_π = β/gₘ.
- NMOS (square law, k = μₙC_ox W/L): it is in saturation when V_DS ≥ V_GS − V_t, with I_D = (k/2)(V_GS − V_t)². Otherwise it is in triode, with I_D = k[(V_GS − V_t)V_DS − V_DS²/2]. In saturation gₘ = k(V_GS − V_t) = 2I_D/(V_GS − V_t).
- MOS capacitor: accumulation, depletion and inversion. Threshold is reached when the surface potential equals 2φ_F.
- Constant-field scaling by κ: dimensions and voltages divide by κ, doping multiplies by κ. Then current and delay fall by κ, power per device falls by κ², and power density stays constant.

### Optoelectronics
- A photodiode works in reverse bias, and its photocurrent is proportional to light intensity. A solar cell works in the fourth quadrant (V > 0, I < 0) and delivers power.

Traps: check the operating region before using the saturation formula. For hole concentration in n-type material, divide nᵢ² by N_D.

## GATE EC: Analog Circuits

### Diode circuits
- Clipper: a diode with a reference voltage limits the output at that level.
- Clamper: a series capacitor plus a shunt diode shifts the waveform. If the diode conducts on the negative swing, the negative peak is pinned at 0 V and the whole waveform rises by Vₘ, giving 0 to 2Vₘ.
- Rectifiers: the half-wave average is Vₘ/π; the full-wave average is 2Vₘ/π. Ripple factor is 1.21 for half-wave and 0.48 for full-wave.

### BJT and MOSFET amplifiers
- Common emitter with a fully bypassed emitter: A_v = −gₘ(R_C ∥ R_L). With an unbypassed emitter resistor R_E: A_v = −β(R_C ∥ R_L)/[r_π + (β + 1)R_E] ≈ −(R_C ∥ R_L)/R_E for large β.
- A common-source stage has gain −gₘR_D. Common-drain and common-collector (follower) stages have gain near 1.
- Coupling and bypass capacitors set the low cut-off. Device capacitances set the high cut-off, and Miller multiplication makes C_μ(1 + |A_v|) dominant.
- BJT current mirror with two matched transistors: I_out = I_ref/(1 + 2/β). A MOSFET mirror copies current in the ratio of W/L.
- Differential pair: the differential gain is gₘR_C. The common-mode gain falls as the tail resistance rises. CMRR = |A_d/A_cm|.

### Op-amp circuits
- Inverting gain is −R_f/R₁; non-inverting gain is 1 + R_f/R₁. The integrator output is −(1/RC)∫vᵢ dt; the differentiator output is −RC dvᵢ/dt.
- Schmitt trigger (input on the inverting terminal, positive feedback divider R₂ to output and R₁ to ground): thresholds are ±V_sat R₁/(R₁ + R₂).
- Wien-bridge oscillator: f = 1/(2πRC) and the amplifier gain must be at least 3. RC phase-shift oscillator (three sections): f = 1/(2π√6 RC) with gain 29.
- Dominant-pole compensation: gain-bandwidth product A₀f_p is constant, so closed-loop bandwidth ≈ GBW/A_CL. Phase margin is 180° plus the loop phase at unity loop gain; about 45° to 60° gives a well-damped response.

Worked example: an op-amp with A₀ = 10⁵ and a 10 Hz pole, used with gain 20, has bandwidth 10 × (1 + 10⁵/20) ≈ 50 kHz.

Traps: include R_L in parallel with R_C. A clamper changes the DC level, not the peak-to-peak value.

## GATE EC: Digital Circuits

### Number representation
- To negate a two's complement number, invert all bits and add 1. Overflow in addition occurs when two operands of the same sign give a result of the opposite sign.
- An n-bit two's complement range is −2ⁿ⁻¹ to 2ⁿ⁻¹ − 1.
- IEEE 754 single precision has 1 sign bit, 8 exponent bits (bias 127) and 23 fraction bits. The value is (−1)^s × 1.f × 2^(e − 127).

### Combinational logic
- Karnaugh maps group 1, 2, 4 or 8 adjacent cells, wrapping round the edges. Use don't-cares only when they enlarge a group.
- Static CMOS: the pull-down NMOS network implements the complement of the function, and the pull-up PMOS network is its dual. A 2ⁿ:1 multiplexer can implement any function of n + 1 variables.
- A full adder gives S = A ⊕ B ⊕ C and C_out = AB + C(A ⊕ B). Carry look-ahead cuts the carry delay.

### Sequential logic
- Flip-flop timing: T_clk ≥ t_clk-q + t_logic(max) + t_setup (plus skew), and f_max = 1/T_min. Hold check: t_clk-q + t_logic(min) ≥ t_hold.
- Counters: a ring counter with n flip-flops has n states; a Johnson counter has 2n; a maximal-length LFSR has 2ⁿ − 1 (the all-zero state is excluded).
- Mealy outputs depend on the state and the input; Moore outputs depend on the state only.

### Converters and memory
- n-bit DAC: V_out = (code) × LSB step, with resolution 1/(2ⁿ − 1) of full scale. A flash ADC needs 2ⁿ − 1 comparators; a successive-approximation ADC needs n clock cycles.
- SRAM uses six transistors per cell and needs no refresh. DRAM uses one transistor and one capacitor and needs periodic refresh. ROM is non-volatile.

### Computer organization
- Addressing modes: immediate, direct, indirect, register, indexed and relative.
- Pipeline: with k stages and cycle time t_p, n instructions take (k + n − 1)t_p. The cycle time is the slowest stage plus latch delay. Speedup = non-pipelined time / pipelined time. Hazards (structural, data, control) add stalls.

Worked example: t_clk-q = 2 ns, longest logic 6 ns and setup 1.5 ns give T_min = 9.5 ns, so f_max ≈ 105 MHz.

Traps: the pipeline clock is set by the slowest stage, not the average. Hold time does not limit clock frequency.

## GATE EC: Control Systems

### Modelling
- Closed-loop transfer function = G/(1 + GH) for negative feedback. Mason's gain formula for signal flow graphs: T = Σ PₖΔₖ/Δ.
- Feedback reduces sensitivity to G and disturbance, and widens bandwidth, at the cost of gain.
- A first-order system 1/(τs + 1) reaches 63.2 percent of its final step value at t = τ and has no overshoot. Adding a zero speeds up the response and can add overshoot.

### Time response
- Second-order system ωₙ²/(s² + 2ζωₙs + ωₙ²): peak overshoot e^(−πζ/√(1 − ζ²)), peak time π/(ωₙ√(1 − ζ²)), 2 percent settling time ≈ 4/(ζωₙ).
- Steady-state error with unity feedback: K_p = lim G, K_v = lim sG, K_a = lim s²G as s → 0. Step error 1/(1 + K_p), ramp error 1/K_v, parabola error 1/K_a. The system type is the number of poles at the origin.

### Stability
- Routh–Hurwitz: the number of sign changes in the first column equals the number of right-half-plane roots. For s³ + a₂s² + a₁s + a₀, stability needs every coefficient positive and a₂a₁ > a₀.
- Root locus: it starts at open-loop poles and ends at zeros. Real-axis segments lie to the left of an odd number of poles plus zeros. Breakaway points solve dK/ds = 0. The jω crossing comes from the Routh row of zeros.
- Nyquist: Z = P + N, where N counts clockwise encirclements of −1.

### Frequency response
- Bode: each pole gives −20 dB/decade and −90°. Gain crossover is where |GH| = 1, and phase margin PM = 180° + ∠GH there. Gain margin is measured at the phase crossover (−180°).
- Compensators: lead adds phase (improves PM and speed); lag raises low-frequency gain (improves steady-state error). PID: P sets speed, I removes steady-state error, D adds damping.

### State variables
- ẋ = Ax + Bu, y = Cx + Du. Transfer function C(sI − A)⁻¹B + D. Solution x(t) = e^(At)x(0) + convolution term, where e^(At) is the inverse Laplace transform of (sI − A)⁻¹. The eigenvalues of A are the poles.

Worked example: G = 10/[s(s + 2)] with unity feedback is type 1, K_v = 5 and the ramp error is 0.2.

Traps: Routh needs the characteristic polynomial 1 + GH = 0, not the open-loop denominator. Phase margin uses the gain crossover frequency.

## GATE EC: Communications

### Random processes and noise
- Autocorrelation and power spectral density form a Fourier pair (Wiener–Khinchin). White noise with two-sided PSD N₀/2 has autocorrelation (N₀/2)δ(τ).
- Output PSD = |H(f)|² × input PSD. White noise through an RC low-pass filter gives output power N₀/(4RC). Noise-equivalent bandwidth of the RC filter is 1/(4RC).

### Analog modulation
- AM: s(t) = A_c[1 + μ cos ωₘt]cos ω_ct. Total power P_c(1 + μ²/2). Power efficiency μ²/(2 + μ²), at most 33.3 percent at μ = 1. Bandwidth 2fₘ.
- FM: β = Δf/fₘ. Carson bandwidth 2(Δf + fₘ). A frequency multiplier by n multiplies both the carrier and the deviation, not the message frequency.
- Superheterodyne receiver: image frequency = f_signal + 2f_IF (for a high-side local oscillator).

### Information theory
- Entropy H = −Σ pᵢ log₂ pᵢ bits per symbol, at most log₂ M for M equally likely symbols. Huffman coding approaches H.
- Mutual information I(X;Y) = H(X) − H(X|Y). Shannon capacity C = B log₂(1 + S/N).

### Digital communication
- PCM: bit rate = n × f_s with 2ⁿ levels; each extra bit adds about 6 dB of SQNR. DPCM sends differences to cut the bit rate.
- Bandwidth with raised-cosine pulses: B = (R_b/2)(1 + α) for binary baseband. Nyquist ISI-free minimum is R_b/2.
- Matched filter h(t) = s(T − t) maximizes output SNR at 2E/N₀. MAP detection uses priors; ML assumes equal priors.
- BER: BPSK Q(√(2E_b/N₀)). Coherent BFSK needs 3 dB more. QPSK has the same BER as BPSK at half the bandwidth.
- M-ary schemes: QAM and M-PSK carry log₂M bits per symbol, so the symbol rate and bandwidth fall by that factor for a given bit rate. Coherent ASK and FSK are less power-efficient than PSK.
- Hamming code: with m parity bits, codeword length up to 2^m − 1; it corrects one error (minimum distance 3). CRC detects burst errors using polynomial division.

Worked example: probabilities 1/2, 1/4, 1/8 and 1/8 give H = 0.5 + 0.5 + 0.375 + 0.375 = 1.75 bits.

Traps: AM efficiency is not μ²/2. After frequency multiplication, recompute β before using Carson's rule.

## GATE EC: Electromagnetics

### Maxwell's equations and boundaries
- ∇·D = ρ, ∇·B = 0, ∇×E = −∂B/∂t, ∇×H = J + ∂D/∂t.
- At a boundary, tangential E is continuous, and normal D jumps by the surface charge. Tangential H jumps by the surface current, and normal B is continuous.
- The Poynting vector S = E × H gives the power flow density. A plane wave has average power density E₀²/(2η).

### Plane waves
- η = √(μ/ε). Free space η₀ ≈ 377 Ω (120π). Velocity v = 1/√(με).
- Normal incidence: Γ = (η₂ − η₁)/(η₂ + η₁). Reflected power fraction is |Γ|² and transmitted fraction is 1 − |Γ|² for lossless media. For a non-magnetic dielectric, η = η₀/√εᵣ.
- Polarization: equal x and y amplitudes with a 90° phase difference give circular polarization. A 0° or 180° difference gives linear polarization. Anything else is elliptical.
- Skin depth δ = 1/√(πfμσ), so δ ∝ 1/√f.
- Phase velocity ω/β and group velocity dω/dβ. In a waveguide v_p v_g = c².

### Transmission lines
- Γ_L = (Z_L − Z₀)/(Z_L + Z₀). VSWR = (1 + |Γ|)/(1 − |Γ|).
- Zin = Z₀(Z_L + jZ₀ tan βl)/(Z₀ + jZ_L tan βl). Quarter-wave line: Zin = Z₀²/Z_L. Half-wave line: Zin = Z_L. A short-circuited line of length l has Zin = jZ₀ tan βl.
- The Smith chart plots Γ; moving toward the generator rotates clockwise, and one full turn is λ/2. S-parameters: S₁₁ is the input reflection and S₂₁ the transmission.

### Waveguides, fibres and antennas
- Rectangular guide: f_c(mn) = (c/2)√((m/a)² + (n/b)²). TE₁₀ is the dominant mode (f_c = c/2a). Guide wavelength λ_g = λ₀/√(1 − (f_c/f)²).
- Optical fibre: guiding needs core index above cladding index. Numerical aperture NA = √(n₁² − n₂²).
- A Hertzian dipole has radiation resistance 80π²(l/λ)². A half-wave dipole has about 73 Ω and directivity 1.64. A quarter-wave monopole over a ground plane has about 36.5 Ω.
- Linear array: array factor depends on the progressive phase. Broadside needs zero phase shift, and end-fire needs phase shift −βd.

Worked example: an air-filled guide with a = 2.5 cm has f_c = 6 GHz for TE₁₀. At 10 GHz, λ₀ = 3 cm and λ_g = 3/0.8 = 3.75 cm.

Traps: a quarter-wave line inverts the load impedance about Z₀. Skin depth falls as 1/√f, not 1/f.
