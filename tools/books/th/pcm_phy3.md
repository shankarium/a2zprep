# Physics III: Electricity and Magnetism

Electricity and magnetism is the largest block of Class 12 physics. In JEE Main 2025, electric charges and fields, moving charges, and capacitance were all among the ten most-asked chapters; NEET always asks current electricity and magnetism, and the Air Force and Navy papers lean on circuits.

## Electric Charge and Coulomb's Law

- **Charge** is quantised (q = ne, e = 1.6 × 10⁻¹⁹ C), conserved and additive. Like charges repel, unlike attract. Charging by friction, conduction and **induction** (induction does not reduce the inducing body's charge).
- **Coulomb's law:** F = kq₁q₂/r², k = 1/4πε₀ = 9 × 10⁹ N m² C⁻²; ε₀ = 8.85 × 10⁻¹² C² N⁻¹ m⁻². In a medium of dielectric constant K the force becomes F/K.
- **Superposition:** the net force on a charge is the vector sum of forces from each of the others.
- **Electric field** E = F/q₀; from a point charge E = kq/r², pointing away from a positive charge. Field lines start on positive and end on negative charges, never cross, and are perpendicular to a conductor's surface.
- **Electric dipole** (charges ±q, separation 2a, dipole moment p = q × 2a, from − to +):
    - Axial field E = 2kp/r³; equatorial field E = kp/r³ (opposite to p). Field falls as 1/r³.
    - In a uniform field: net force zero, torque τ = p × E (pE sin θ); potential energy U = −pE cos θ; stable at θ = 0, unstable at θ = 180°.
- **Continuous charge:** ring on its axis E = kQx/(x² + R²)^(3/2) (maximum at x = R/√2; zero at the centre); infinite line E = λ/2πε₀r; infinite plane sheet E = σ/2ε₀ (independent of distance).
- **Gauss's law:** flux through a closed surface Φ = q_enclosed/ε₀. Uses: field of a charged sphere (outside kQ/r²; inside a conducting or hollow sphere zero; inside a uniformly charged solid sphere kQr/R³), line and sheet charges.
- **Conductors in equilibrium:** field inside is zero, charge resides on the outer surface, the surface is equipotential, field just outside is σ/ε₀, and charge density is highest at sharp points (lightning conductors, corona discharge). **Electrostatic shielding:** a hollow conductor shields its inside (stay in a car during lightning).

!!! note "Asked in past papers"
    Expect superposition of forces at the corners of a square or triangle, the point where the net field is zero, flux through a cube face with a charge at its centre or corner (q/6ε₀ or q/24ε₀), field of a ring or sheet, and dipole torque and energy questions.

## Electric Potential and Capacitance

- **Potential** V = W/q; from a point charge V = kq/r (scalar, add algebraically). E = −dV/dr; field points towards lower potential. Potential due to a dipole on its axis kp/r², on the equatorial line zero.
- **Potential energy** of two charges U = kq₁q₂/r; for a system, sum over all pairs.
- **Equipotential surfaces** are perpendicular to field lines; no work is done moving a charge along one.
- **Electron-volt:** energy gained by an electron through 1 V = 1.6 × 10⁻¹⁹ J.
- **Capacitance** C = Q/V (farad). Parallel-plate capacitor C = ε₀A/d; with a dielectric slab filling it, C = Kε₀A/d; with a slab of thickness t, C = ε₀A/[d − t(1 − 1/K)]; a metal slab acts like K = ∞. Spherical C = 4πε₀R (Earth ≈ 711 μF).
- **Combinations:** series 1/C = 1/C₁ + 1/C₂ (same charge on each); parallel C = C₁ + C₂ (same voltage).
- **Energy stored** U = ½CV² = Q²/2C = ½QV; energy density ½ε₀E².
- **Inserting a dielectric:**
    - Battery connected (V fixed): C rises K times, Q rises K times, energy rises K times.
    - Battery removed (Q fixed): C rises K times, V falls K times, energy falls K times.
- **Sharing charge:** connecting two charged capacitors gives a common potential V = (C₁V₁ + C₂V₂)/(C₁ + C₂); energy is lost as heat: C₁C₂(V₁ − V₂)²/2(C₁ + C₂).
- **Dielectrics:** polarisation reduces the field inside by K; dielectric strength is the maximum field before breakdown (air ≈ 3 × 10⁶ V/m).

!!! note "Asked in past papers"
    Potential and capacitance had 21 questions across the 2025 JEE Main shifts. Frequent types: capacitor networks, dielectric insertion with and without the battery, energy loss on sharing charge, work to assemble charges, and the potential of a charged shell inside and outside.

## Current Electricity

- **Current** I = dq/dt; **drift velocity** v_d = I/(neA) (very small, about 10⁻⁴ m/s; the signal travels at nearly the speed of light). **Current density** J = I/A = nev_d. **Mobility** μ = v_d/E.
- **Ohm's law** V = IR; R = ρL/A. **Resistivity** ρ depends on material and temperature: for metals it rises with temperature (R_T = R₀(1 + αΔT)); for semiconductors it falls; alloys like **nichrome, manganin and constantan** have high ρ and small α (used in heaters and standard resistors).
- Stretching a wire to n times its length (volume constant) makes its resistance **n²** times.
- **Combinations:** series R = R₁ + R₂ (same current); parallel 1/R = 1/R₁ + 1/R₂ (same voltage). Symmetry and **balanced Wheatstone bridge** (P/Q = R/S, no current through the galvanometer) simplify networks.
- **Colour code:** black 0, brown 1, red 2, orange 3, yellow 4, green 5, blue 6, violet 7, grey 8, white 9; gold ±5%, silver ±10% (mnemonic "BB ROY of Great Britain had a Very Good Wife").
- **EMF and internal resistance:** V = E − Ir (discharging), V = E + Ir (charging). Maximum power is delivered to a load when **R = r**.
- **Cells:** n in series: E_total = nE, r_total = nr; m in parallel (identical): E, r/m.
- **Kirchhoff's laws:** junction law (ΣI = 0; charge conservation) and loop law (ΣV = 0; energy conservation).
- **Power** P = VI = I²R = V²/R. In series, the higher resistance (lower-wattage bulb) glows brighter; in parallel, the lower resistance (higher-wattage bulb) glows brighter. 1 unit = 1 kWh.
- **Instruments:** **meter bridge** (balanced Wheatstone bridge; R/S = l/(100 − l)); **potentiometer** (compares emfs E₁/E₂ = l₁/l₂; finds internal resistance r = R(l₁ − l₂)/l₂; ideal because it draws no current at balance).
- **RC circuits:** charging q = Q(1 − e^(−t/RC)); discharging q = Q e^(−t/RC); time constant τ = RC.

!!! note "Asked in past papers"
    Equivalent resistance of networks, drift velocity, power ratings of bulbs in series and parallel, potentiometer and meter bridge readings, Kirchhoff's laws on two-loop circuits, and the colour code are standard in JEE Main and NEET; Air Force and Navy papers ask simple series–parallel circuits and electricity bills in kWh.

## Magnetic Effects of Current

- **Biot–Savart law:** dB = (μ₀/4π)(I dl × r̂)/r²; μ₀ = 4π × 10⁻⁷ T m/A.
- **Standard fields:**
    - Long straight wire: B = μ₀I/2πr (circles around the wire; right-hand thumb rule).
    - Centre of a circular loop: B = μ₀I/2R (N turns: μ₀NI/2R); on its axis μ₀IR²/2(R² + x²)^(3/2). Arc subtending angle θ: (μ₀I/4πR)θ.
    - **Long solenoid:** B = μ₀nI inside (n turns per metre), uniform; half that at the ends. **Toroid:** B = μ₀NI/2πr inside, zero outside.
- **Ampère's circuital law:** ∮B·dl = μ₀I_enclosed.
- **Force on a moving charge (Lorentz force):** F = q(E + v × B). Magnetic force does no work; it changes direction, not speed.
    - Circular motion in a uniform field: r = mv/qB; time period T = 2πm/qB (independent of speed). A **cyclotron** uses this; its frequency f = qB/2πm.
    - Velocity at an angle → **helical path**; pitch = v cos θ × T.
    - **Velocity selector:** undeflected when v = E/B.
- **Force on a current-carrying wire:** F = I L × B (Fleming's left-hand rule). Two parallel wires attract if currents are in the **same** direction: force per length μ₀I₁I₂/2πd (the old definition of the ampere).
- **Current loop as a magnet:** magnetic moment m = NIA; torque τ = m × B; energy U = −m·B.
- **Moving-coil galvanometer:** deflection ∝ current (radial field). Convert to an **ammeter** with a small **shunt** in parallel: S = I_gG/(I − I_g); to a **voltmeter** with a large resistance in series: R = V/I_g − G. An ideal ammeter has zero resistance; an ideal voltmeter infinite.

!!! note "Asked in past papers"
    Moving charges and magnetism had 24 questions across the 2025 JEE Main shifts. Expect fields at the centre of loops and arcs, forces between parallel wires, radius and period of charged particles, cyclotron frequency, and galvanometer conversion; NEET often asks the same types.

## Magnetism and Matter

- **Bar magnet:** dipole moment m (S to N); field on the axis 2km/r³ and on the equator km/r³ (k = μ₀/4π). Magnetic field lines form closed loops (no magnetic monopoles: Gauss's law for magnetism ∮B·dA = 0).
- **Earth's magnetism:** at any place described by declination (angle between geographic and magnetic meridians), **dip or inclination** (angle of the field with the horizontal: 0° at the magnetic equator, 90° at the magnetic poles) and the horizontal component B_H = B cos δ.
- **Magnetic quantities:** intensity H, magnetisation M, susceptibility χ = M/H, relative permeability μ_r = 1 + χ.

| Type | χ | Behaviour | Examples |
|---|---|---|---|
| **Diamagnetic** | small, negative | weakly repelled; independent of temperature | bismuth, copper, water, gold, superconductors (perfect diamagnets: Meissner effect) |
| **Paramagnetic** | small, positive | weakly attracted; χ ∝ 1/T (**Curie's law**) | aluminium, sodium, oxygen, platinum |
| **Ferromagnetic** | large, positive | strongly attracted; domains; become paramagnetic above the **Curie temperature** | iron, cobalt, nickel, gadolinium |

- **Hysteresis:** the B–H loop. **Soft iron** (narrow loop, low coercivity and retentivity) suits electromagnet cores and transformers; **steel and alnico** (wide loop, high coercivity) suit permanent magnets.

!!! note "Asked in past papers"
    Classifying substances, Curie's law, the properties of soft iron versus steel, and dip and Earth's field components are typical; NEET often asks which material suits a permanent magnet or a transformer core.

## Electromagnetic Induction

- **Magnetic flux** Φ = B·A = BA cos θ (weber).
- **Faraday's law:** induced emf ε = −dΦ/dt (N turns: −N dΦ/dt). **Lenz's law:** the induced current opposes the change that causes it (energy conservation).
- **Motional emf** ε = Bvl for a rod moving ⟂ to B; a rotating rod ε = ½Bωl²; a rotating coil ε = NBAω sin ωt (AC generator).
- **Eddy currents:** induced in bulk metal; used in **induction furnaces, electromagnetic brakes, speedometers and damping of galvanometers**; reduced in transformers by laminating the core.
- **Self-inductance:** ε = −L dI/dt; solenoid L = μ₀n²Al; energy stored ½LI². Inductors oppose changes in current (like inertia).
- **Mutual inductance** ε₂ = −M dI₁/dt.
- **LR circuit:** growth I = I₀(1 − e^(−Rt/L)); time constant L/R.

!!! note "Asked in past papers"
    Direction of induced current by Lenz's law (a magnet falling through a ring falls with acceleration less than g), motional emf in rods, rotating-rod emf, energy in an inductor and LR growth are standard in JEE Main and NEET.

## Alternating Current and Transformers

- AC: V = V₀ sin ωt. **RMS value** V_rms = V₀/√2 (household 230 V is rms; peak ≈ 325 V); average over half a cycle 2V₀/π. Frequency in India **50 Hz**.
- **Reactance:** inductive X_L = ωL (current lags voltage by 90°); capacitive X_C = 1/ωC (current leads by 90°). A capacitor blocks DC; an inductor passes it.
- **Series LCR:** impedance Z = √[R² + (X_L − X_C)²]; phase tan φ = (X_L − X_C)/R.
    - **Resonance** when X_L = X_C: f₀ = 1/(2π√LC); Z = R (minimum), current maximum. **Quality factor** Q = ω₀L/R (sharpness; used in radio tuning).
- **Power** P = V_rms I_rms cos φ; **power factor** cos φ = R/Z. A pure L or C circuit uses no average power (**wattless current**).
- **LC oscillations:** energy swaps between the capacitor and inductor at ω = 1/√LC.
- **Transformer:** works on mutual induction, only with AC. V_s/V_p = N_s/N_p = I_p/I_s (ideal). Step-up raises voltage and lowers current; electricity is transmitted at high voltage to cut I²R losses. Losses: copper (I²R), eddy currents (laminated core), hysteresis (soft iron core), flux leakage.
- **AC generator** (rotating coil, slip rings) and **DC motor** (commutator) are the main machines.

!!! note "Asked in past papers"
    Resonance frequency and impedance of LCR circuits, power factor, rms values, and transformer turns-ratio and efficiency questions recur in JEE Main and NEET; the Air Force and Navy ask why power is transmitted at high voltage and what a transformer can and cannot do.

## Electromagnetic Waves

- **Displacement current** I_d = ε₀ dΦ_E/dt (Maxwell) completes Ampère's law; a changing electric field produces a magnetic field.
- EM waves are **transverse**: E and B oscillate perpendicular to each other and to the direction of travel; c = 1/√(μ₀ε₀) = 3 × 10⁸ m/s in vacuum; E₀/B₀ = c. They carry energy and momentum (radiation pressure) and need no medium.
- **Spectrum** (increasing frequency):

| Band | Wavelength (approx.) | Source and use |
|---|---|---|
| Radio | > 0.1 m | oscillating circuits; broadcasting, mobile phones |
| Microwaves | 1 mm – 0.1 m | klystron, magnetron; radar, microwave ovens |
| Infrared | 700 nm – 1 mm | hot bodies; remote controls, night vision, greenhouse effect |
| Visible | 400–700 nm | the eye's range; violet shortest, red longest |
| Ultraviolet | 1–400 nm | Sun, arcs; sterilisation, vitamin D; absorbed by ozone |
| X-rays | 0.01–10 nm | X-ray tubes; medical imaging, crystal structure |
| Gamma rays | < 0.01 nm | nuclear decay; cancer treatment, sterilising food |

!!! note "Asked in past papers"
    Ordering the spectrum by wavelength or frequency, matching a band to its use, the relation E₀ = cB₀, intensity and energy density of a wave, and displacement current appear regularly in JEE Main and NEET.
