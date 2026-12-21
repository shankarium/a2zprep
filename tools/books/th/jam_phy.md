# IIT JAM Physics: Core Concepts and Results

IIT JAM Physics (PH) covers mathematical methods, mechanics and general properties of matter, oscillations and waves, electricity and magnetism, kinetic theory and thermodynamics, modern physics and solid state physics with electronics. This chapter lists the laws, formulae and standard results that questions are built on, with short worked examples. Learn each formula together with the conditions in which it holds; many questions test exactly those conditions.

## Mathematical Methods

- **Vectors:** dot product A·B = AB cos θ; cross product |A × B| = AB sin θ; scalar triple product gives the volume of a parallelepiped.
- **Vector calculus:** gradient, divergence and curl; ∇×(∇φ) = 0 and ∇·(∇×A) = 0; Gauss, Stokes and Green theorems.
- **Matrices:** eigenvalues and eigenvectors; Hermitian matrices have real eigenvalues; unitary matrices preserve length.
- **Differential equations:** first-order linear equations; second-order linear equations with constant coefficients, as in the damped oscillator.
- **Fourier series** of periodic functions; even functions have only cosine terms and odd functions only sine terms.

## Mechanics and General Properties of Matter

- **Newton's laws** in inertial frames; pseudo-forces in non-inertial frames (centrifugal and Coriolis).
- **Work–energy theorem:** net work equals change in kinetic energy. Conservative forces have a potential energy with F = −∇U.
- **Conservation laws:** linear momentum (no external force), angular momentum (no external torque), energy (no non-conservative work).
- **Central forces:** angular momentum is conserved and motion is planar; Kepler's laws follow for the inverse-square force. Kepler's third law: T² ∝ a³.
- **Gravitation:** escape velocity √(2GM/R) ≈ 11.2 km/s for Earth; orbital velocity near the surface √(gR) ≈ 7.9 km/s.
- **Rigid bodies:** moments of inertia about the centre:
  - ring: MR²
  - disc: ½MR²
  - solid sphere: ⅖MR²
  - hollow sphere: ⅔MR²
  - rod about its centre: ML²/12
- **Parallel axis theorem:** I = I_cm + Md²; **perpendicular axis theorem** for planar bodies: I_z = I_x + I_y.
- **Rolling without slipping:** v = ωR; acceleration down an incline a = g sin θ/(1 + k²/R²).
- **Lagrangian mechanics:** L = T − V; Euler–Lagrange equation d/dt(∂L/∂q̇) − ∂L/∂q = 0; the Hamiltonian H = T + V for conservative systems.
- **Elasticity:** Young's modulus Y = stress/strain; relation Y = 3K(1 − 2σ) = 2η(1 + σ), where σ is Poisson's ratio.
- **Fluids:** Bernoulli's equation P + ½ρv² + ρgh = constant along a streamline; Stokes' law F = 6πηrv; terminal velocity in a viscous fluid.

Worked example: a solid sphere rolling down an incline has a = g sin θ/(1 + 2/5) = (5/7) g sin θ.

## Oscillations, Waves and Optics

- **Simple harmonic motion:** x = A sin(ωt + φ), ω = √(k/m); period of a simple pendulum 2π√(L/g).
- **Damped oscillator:** underdamped, critically damped and overdamped cases; quality factor Q = ω₀/(2β).
- **Forced oscillations and resonance:** amplitude peaks near the natural frequency; sharper for lightly damped systems.
- **Waves:** v = fλ; speed on a string √(T/μ); superposition, beats (frequency f₁ − f₂) and standing waves.
- **Doppler effect** for sound and light.
- **Interference:** Young's double slit fringe width β = λD/d; thin films; Newton's rings.
- **Diffraction:** single slit minima at a sin θ = nλ; grating maxima at d sin θ = nλ; resolving power.
- **Polarisation:** Malus's law I = I₀ cos² θ; Brewster's angle tan θ_B = n. Only transverse waves can be polarised.

Worked example: two tuning forks of 256 Hz and 260 Hz sounded together give 4 beats per second.

## Electricity and Magnetism

- **Coulomb's law** and electric field; **Gauss's law:** flux through a closed surface = Q_enclosed/ε₀.
- **Fields of standard charge distributions:**
  - infinite line charge: λ/(2πε₀r)
  - infinite plane sheet: σ/(2ε₀)
  - inside a conductor: zero
- **Potential and capacitance:** parallel-plate C = ε₀A/d; energy ½CV²; dielectrics increase C by the factor K.
- **Current electricity:** Ohm's law, Kirchhoff's laws, Wheatstone bridge, RC circuits with time constant RC.
- **Magnetism:** Biot–Savart law; Ampère's law ∮B·dl = μ₀I.
  - field of a long straight wire: μ₀I/(2πr)
  - at the centre of a circular loop: μ₀I/(2R)
  - inside a long solenoid: μ₀nI
- **Lorentz force** F = q(E + v × B); radius of circular motion r = mv/(qB).
- **Faraday's law** of induction emf = −dΦ/dt; Lenz's law gives the direction.
- **Self-inductance:** energy stored ½LI²; LR circuits have time constant L/R; LC circuits oscillate at ω = 1/√(LC).
- **Maxwell's equations:** ∇·E = ρ/ε₀; ∇·B = 0 (no magnetic monopoles); ∇×E = −∂B/∂t; ∇×B = μ₀J + μ₀ε₀∂E/∂t.
- **Electromagnetic waves** travel at c = 1/√(μ₀ε₀).

Worked example: a proton moving at 10⁶ m/s perpendicular to a 0.1 T field moves in a circle of radius mv/(qB) = (1.67 × 10⁻²⁷ × 10⁶)/(1.6 × 10⁻¹⁹ × 0.1) ≈ 0.10 m.

## Kinetic Theory and Thermodynamics

- **Ideal gas:** PV = nRT; mean kinetic energy per molecule (3/2)kT; rms speed √(3RT/M).
- **Equipartition:** ½kT per quadratic degree of freedom; Cᵥ = (3/2)R for a monatomic gas and (5/2)R for a diatomic gas at ordinary temperatures; γ = Cₚ/Cᵥ.
- **First law:** dQ = dU + dW.
  - isothermal: ΔU = 0, W = nRT ln(V₂/V₁)
  - adiabatic: Q = 0, PV^γ = constant
  - isochoric: W = 0
  - isobaric: W = PΔV
- **Second law:** Carnot efficiency η = 1 − T₂/T₁; entropy of an isolated system never decreases in a spontaneous process.
- **Thermodynamic potentials** and **Maxwell relations**; **Clausius–Clapeyron equation** dP/dT = L/(TΔV).
- **Black-body radiation:**
  - Stefan–Boltzmann law: E = σT⁴
  - Wien's displacement law: λ_max T = 2.898 × 10⁻³ m K
  - Planck's law explains the full spectrum

Worked example: a Carnot engine between 600 K and 300 K has efficiency 1 − 300/600 = 50%.

## Modern Physics

- **Special relativity:**
  - Lorentz factor γ = 1/√(1 − v²/c²)
  - time dilation Δt = γΔt₀
  - length contraction L = L₀/γ
  - mass–energy E = mc², with E² = p²c² + m²c⁴
- **Photoelectric effect:** K_max = hν − φ; the stopping potential is independent of intensity.
- **Compton effect:** Δλ = (h/mc)(1 − cos θ).
- **de Broglie wavelength:** λ = h/p.
- **Bohr model of hydrogen:** Eₙ = −13.6/n² eV; radius rₙ ∝ n²; spectral series (Lyman, Balmer, Paschen).
- **Uncertainty principle:** Δx Δp ≥ ħ/2.
- **Particle in a one-dimensional box:** Eₙ = n²h²/(8mL²).
- **Nuclear physics:** radioactive decay N = N₀e^(−λt), half-life t½ = 0.693/λ; binding energy from the mass defect.

Worked example: an electron at 0.6c has γ = 1/√(1 − 0.36) = 1.25.

## Solid State Physics, Devices and Electronics

- **Crystal structure:** simple cubic, BCC and FCC lattices have 1, 2 and 4 atoms per unit cell; coordination numbers 6, 8 and 12. **Bragg's law:** 2d sin θ = nλ.
- **Band theory:** conductors have overlapping bands; semiconductors a small gap (Si about 1.1 eV); insulators a large gap.
- **Semiconductors:** intrinsic, n-type (donor, electrons majority) and p-type (acceptor, holes majority).
- **Devices:**
  - p–n junction diode: rectifier
  - Zener diode: voltage regulator
  - LED, photodiode and solar cell
  - transistor (BJT): amplifier and switch
- **Digital electronics:** Boolean algebra, De Morgan's theorems, logic gates; NAND and NOR are universal gates.
- **Op-amps:** inverting gain −R_f/R_in; non-inverting gain 1 + R_f/R_in.

Worked example: in an inverting amplifier with R_f = 100 kΩ and R_in = 10 kΩ, the gain is −10.

## JAM Physics: Exam Strategy

- Keep a one-page sheet of constants (h, e, mₑ, c, k, ε₀, μ₀) and conversion factors.
- Check units and limiting cases (for example v → 0 in relativity formulas) to eliminate wrong options quickly.
- For numerical answers, keep two extra significant figures in working and round at the end.
- Use official JAM papers only to learn the pattern; the questions on A2Z Prep are original.
