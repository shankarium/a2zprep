# RRB JE Electrical Engineering: Core Concepts

These notes are for candidates preparing for the Technical Abilities paper (Electrical branch) of RRB Junior Engineer CBT 2, at diploma and JE level. They cover the core laws, formulas and standard facts the exam tests most: circuit laws and theorems, AC fundamentals, magnetism, measuring instruments, transformers, DC machines, induction and synchronous machines, and power systems from generation to protection. A final section covers utilisation (with railway traction basics and illumination) and basic electronics. Each section ends with the most common traps.

## RRB JE Electrical: Circuit Laws and Network Theorems

### Basic quantities

- **Ohm's law**: V = IR, at constant temperature.
- **Resistance** R = ρL/A. Copper has a resistivity of about 1.7 × 10⁻⁸ Ω·m at room temperature.
- **Temperature effect**: R_t = R_0(1 + αΔT). Metals have a positive temperature coefficient. Carbon, semiconductors and insulators have a negative one.
- Power P = VI = I²R = V²/R. Energy is billed in kWh (1 kWh = 3.6 MJ).
- **Conductance** G = 1/R, unit siemens.

Worked example: a coil has 10 Ω at 20°C with α = 0.004 per °C (referred to 20°C). At 70°C, R = 10(1 + 0.004 × 50) = 12 Ω.

### Series and parallel combinations

| Element | Series | Parallel |
|---|---|---|
| Resistors | R = R1 + R2 + ... | 1/R = 1/R1 + 1/R2 + ... |
| Inductors (no coupling) | L = L1 + L2 + ... | 1/L = 1/L1 + 1/L2 + ... |
| Capacitors | 1/C = 1/C1 + 1/C2 + ... | C = C1 + C2 + ... |

- In series, current is common and voltage divides in proportion to resistance. In parallel, voltage is common and current divides in inverse proportion to resistance.
- Two resistors in parallel: R = R1R2/(R1 + R2).

### Kirchhoff's laws

- **KCL**: the algebraic sum of currents meeting at a node is zero. It follows from conservation of charge.
- **KVL**: the algebraic sum of voltages around any closed loop is zero. It follows from conservation of energy.
- **Nodal analysis** applies KCL at nodes. **Mesh analysis** applies KVL around meshes (planar circuits only).

### Star-delta transformation

- Delta to star: R_A = R_AB × R_CA/(R_AB + R_BC + R_CA), and similarly for the others.
- Star to delta: R_AB = R_A + R_B + R_A R_B/R_C, and similarly.
- For a balanced network, R_star = R_delta/3.

### Network theorems

- **Superposition**: in a linear network with several independent sources, the response is the sum of the responses to each source acting alone. Other voltage sources are replaced by short circuits, current sources by open circuits. It cannot be used to add powers directly.
- **Thevenin's theorem**: any linear two-terminal network can be replaced by a voltage source Vth (the open-circuit voltage) in series with Rth (the resistance seen from the terminals with sources replaced by their internal resistances).
- **Norton's theorem**: the same network can be replaced by a current source In (short-circuit current) in parallel with Rn = Rth. Also In = Vth/Rth.
- **Maximum power transfer**: a DC source delivers maximum power to the load when R_L = Rth. Then P_max = Vth²/(4Rth) and the efficiency is only 50%. For AC, maximum power needs the load impedance to be the complex conjugate of the source impedance.
- **Reciprocity theorem**: in a linear, bilateral, single-source network, swapping the source and the ammeter does not change the ammeter reading.
- **Millman's theorem** combines several parallel voltage sources with series resistances into one equivalent source.

Worked example: a network has Vth = 12 V and Rth = 4 Ω. Maximum power occurs with R_L = 4 Ω and equals 12²/(4 × 4) = 9 W.

### Capacitors and inductors

- Capacitance C = Q/V. For a parallel-plate capacitor C = ε₀εr A/d.
- Energy stored: capacitor ½CV², inductor ½LI².
- **RC circuit**: time constant τ = RC. A charging capacitor reaches about 63.2% of the final voltage in one time constant and is taken as fully charged after about 5τ.
- **RL circuit**: τ = L/R. Current rises as i = I(1 − e^(−t/τ)).
- A capacitor blocks steady DC and opposes sudden changes of voltage. An inductor opposes sudden changes of current and acts as a short circuit to steady DC.

Worked example: R = 10 kΩ and C = 100 µF give τ = 10,000 × 100 × 10⁻⁶ = 1 s.

### Sources

- An ideal voltage source has zero internal resistance. An ideal current source has infinite internal resistance.
- A practical voltage source (V with series r) converts to a current source V/r with r in parallel.

### Common traps

- When finding Rth, short-circuit voltage sources and open-circuit current sources (independent sources only).
- Maximum power transfer gives 50% efficiency, not maximum efficiency.
- Capacitors in series combine like resistors in parallel.

## RRB JE Electrical: AC Fundamentals, Resonance and Three-Phase Circuits

### Sinusoidal quantities

- v = Vm sin(ωt + φ), where ω = 2πf. Indian supply frequency is 50 Hz.
- **RMS value** = Vm/√2 ≈ 0.707Vm. **Average value** over a half cycle = 2Vm/π ≈ 0.637Vm.
- **Form factor** = RMS/average = 1.11. **Peak (crest) factor** = peak/RMS = 1.414.

| Waveform | RMS | Average (half cycle) | Form factor | Peak factor |
|---|---|---|---|---|
| Sine | Vm/√2 | 2Vm/π | 1.11 | 1.414 |
| Square | Vm | Vm | 1 | 1 |
| Triangular | Vm/√3 | Vm/2 | 1.155 | 1.732 |

### Phasors and single-phase circuits

- A **phasor** is a rotating vector whose length is the RMS value and whose angle is the phase.
- Pure resistance: V and I in phase. Pure inductance: current lags voltage by 90°, X_L = 2πfL. Pure capacitance: current leads voltage by 90°, X_C = 1/(2πfC).
- Pure L or pure C consumes no average power.
- Series RLC impedance: Z = √(R² + (X_L − X_C)²). Phase angle tan φ = (X_L − X_C)/R.
- Admittance Y = 1/Z = G + jB, in siemens.

### Power and power factor

- Active power P = VI cos φ (W). Reactive power Q = VI sin φ (VAR). Apparent power S = VI (VA). S² = P² + Q².
- **Power factor** = cos φ = R/Z = P/S. It is lagging for inductive loads and leading for capacitive loads.
- Low power factor means higher current for the same power, so larger conductors and equipment, more copper loss and poorer voltage regulation.
- **Power factor improvement**: static capacitors in parallel with the load, synchronous condensers, and phase advancers for induction motors.

Worked example: a series circuit with R = 10 Ω, X_L = 20 Ω and X_C = 10 Ω is fed at 230 V. Z = √(10² + 10²) ≈ 14.14 Ω, I ≈ 16.26 A, power factor = 10/14.14 ≈ 0.707 lagging, and P = I²R ≈ 2645 W.

### Resonance

- **Series resonance** occurs when X_L = X_C, at f₀ = 1/(2π√(LC)). Impedance is minimum (equal to R), current is maximum and the power factor is unity. It is called an **acceptor circuit**.
- **Quality factor** Q = (1/R)√(L/C) = ω₀L/R. The voltage across L or C at resonance is Q times the supply voltage (voltage magnification).
- **Bandwidth** = f₂ − f₁ = f₀/Q = R/(2πL). A higher Q means a sharper, more selective circuit.
- **Parallel resonance** (tank circuit): impedance is maximum (dynamic impedance L/(CR)), line current is minimum, and current is magnified inside the loop. It is called a **rejector circuit**.

Worked example: with L = 0.1 H, C = 10 µF and R = 10 Ω, f₀ = 1/(2π√(10⁻⁶)) ≈ 159.2 Hz and Q = (1/10)√(0.1/10⁻⁵) = 10.

### Three-phase systems

- Three voltages of equal magnitude 120° apart. The usual phase sequence is RYB.
- **Star connection**: V_L = √3 V_ph and I_L = I_ph. Line voltages lead the corresponding phase voltages by 30°. With a balanced load the neutral current is zero.
- **Delta connection**: V_L = V_ph and I_L = √3 I_ph.
- Total power in a balanced system: P = √3 V_L I_L cos φ, whatever the connection. Reactive power Q = √3 V_L I_L sin φ.
- The same three impedances draw three times as much power in delta as in star from the same supply.

Worked example: a balanced load takes 10 A at 415 V line voltage and 0.8 power factor. P = √3 × 415 × 10 × 0.8 ≈ 5.75 kW.

### Two-wattmeter method

- Total power P = W1 + W2 for any balanced or unbalanced three-phase, three-wire load.
- For a balanced load, tan φ = √3(W1 − W2)/(W1 + W2).
- Readings: equal at unity power factor; one reads zero at power factor 0.5; one reads negative below 0.5 (reverse its current coil and subtract); equal and opposite at zero power factor.

Worked example: W1 = 4 kW and W2 = 2 kW give tan φ = √3 × 2/6 ≈ 0.577, so φ = 30° and power factor ≈ 0.866.

### Common traps

- Power factor is cos φ, not sin φ. Reactive power uses sin φ.
- At series resonance the voltage across L or C can be much higher than the supply voltage.
- In star, line current equals phase current. In delta, line voltage equals phase voltage.

## RRB JE Electrical: Magnetic Circuits and Electromagnetic Induction

### Magnetic quantities

| Quantity | Symbol and formula | Unit |
|---|---|---|
| Magnetic flux | Φ | weber (Wb) |
| Flux density | B = Φ/A | tesla (T = Wb/m²) |
| Magnetising force (field strength) | H = NI/l | ampere-turn per metre |
| Magnetomotive force | MMF = NI | ampere-turn (AT) |
| Reluctance | S = l/(μ₀μr A) | AT/Wb |
| Permeance | 1/S | Wb/AT |

- B = μH = μ₀μr H, where μ₀ = 4π × 10⁻⁷ H/m.
- **Magnetic circuit analogy**: MMF is like EMF, flux like current, reluctance like resistance. So Φ = MMF/S.
- Differences from electric circuits: flux does not flow, there is no perfect magnetic insulator, and reluctance changes with flux density because μr is not constant.
- **Leakage flux** does not follow the intended path. **Fringing** is the spreading of flux at an air gap.

Worked example: a coil of 500 turns carries 2 A on a 0.5 m mean path. H = 500 × 2/0.5 = 2000 AT/m. In air, B = 4π × 10⁻⁷ × 2000 ≈ 2.51 mT.

### Magnetic materials

- **Diamagnetic**: μr slightly below 1 (bismuth, copper). **Paramagnetic**: μr slightly above 1 (aluminium, platinum). **Ferromagnetic**: μr very large (iron, nickel, cobalt).
- Ferromagnetic materials lose their ferromagnetism above the **Curie temperature**.
- **Hysteresis loop** (B-H loop): retentivity (B left when H is zero) and coercivity (H needed to bring B back to zero). Loop area represents energy lost per cycle per unit volume.
- **Soft magnetic materials** (silicon steel, soft iron) have narrow loops and low hysteresis loss. They suit transformer and machine cores. **Hard magnetic materials** have high retentivity and coercivity and suit permanent magnets.

### Core losses

- **Hysteresis loss** (Steinmetz): P_h = η B_max^1.6 f V. Reduced by silicon steel.
- **Eddy current loss**: P_e ∝ B_max² f² t², where t is lamination thickness. Reduced by thin insulated laminations.
- Together they form iron loss or core loss.

### Electromagnetic induction

- **Faraday's laws**: an EMF is induced when the flux linking a circuit changes, and its magnitude is e = N dΦ/dt.
- **Lenz's law**: the induced EMF drives a current that opposes the change causing it, hence e = −N dΦ/dt.
- **Dynamically induced EMF** (conductor moving in a field): e = Blv sin θ. The direction is given by **Fleming's right-hand rule** (generators).
- **Statically induced EMF**: self-induced or mutually induced, with no motion.
- **Force on a current-carrying conductor**: F = BIl sin θ. The direction is given by **Fleming's left-hand rule** (motors).
- Parallel conductors carrying currents in the same direction attract; opposite directions repel. Force per metre = μ₀I₁I₂/(2πd).

### Inductance

- **Self-inductance** L = NΦ/I = N²/S = μ₀μr N²A/l. Unit: henry.
- **Mutual inductance** M = N₂Φ₁₂/I₁. **Coefficient of coupling** k = M/√(L₁L₂), with k ≤ 1.
- Coupled coils in series: L = L₁ + L₂ + 2M (aiding) or L₁ + L₂ − 2M (opposing).
- Energy stored in a magnetic field: ½LI². Energy density B²/(2μ₀) in air.
- **Lifting force** of a magnet face: F = B²A/(2μ₀).

Worked example: an iron ring with mean length 0.5 m, cross-section 10 cm² (10⁻³ m²) and μr = 1000 carries 500 turns. S = 0.5/(4π × 10⁻⁷ × 1000 × 10⁻³) ≈ 3.98 × 10⁵ AT/Wb, so L = 500²/S ≈ 0.63 H.

### Fields of simple conductors

- At the centre of a circular coil: B = μ₀NI/(2r).
- Inside a long solenoid: B = μ₀nI, where n is turns per metre.
- Around a long straight conductor at distance d: B = μ₀I/(2πd).

### Common traps

- Fleming's right-hand rule is for generators, left-hand rule for motors.
- Eddy loss depends on the square of frequency, hysteresis loss on frequency to the first power.
- Laminations reduce eddy loss. Silicon steel reduces hysteresis loss.

## RRB JE Electrical: Measuring Instruments and Bridges

### Classification and essential torques

- Instruments are **absolute** (give the value from constants of the instrument, such as the tangent galvanometer) or **secondary** (calibrated against an absolute instrument).
- Secondary instruments are **indicating** (ammeter, voltmeter), **recording** (chart recorders) or **integrating** (energy meter).
- An indicating instrument needs three torques:
  - **Deflecting torque** moves the pointer.
  - **Controlling torque** (spring or gravity) brings the pointer to rest at the correct value and returns it to zero.
  - **Damping torque** (air friction, fluid friction or eddy current) stops oscillation. Ideally the instrument is slightly under-damped.

### Types of meters

| Instrument | Works on | Scale | Damping | Notes |
|---|---|---|---|---|
| PMMC | DC only | Uniform | Eddy current (aluminium former) | Most accurate for DC; reads average value |
| Moving iron (attraction or repulsion) | AC and DC | Non-uniform (square law) | Air friction | Cheap, robust; reads RMS |
| Electrodynamometer | AC and DC | Square law for V and I, uniform as wattmeter | Air friction | Used as wattmeter and transfer standard |
| Induction type | AC only | Uniform | Eddy current (brake magnet) | Used as energy meter |
| Electrostatic | AC and DC | Non-uniform | Air or fluid | High voltage measurement |

- Moving iron instruments use air friction damping because a damping magnet would distort their weak operating field.
- A **rectifier-type** instrument uses a PMMC with a rectifier to read AC. A **thermocouple** instrument suits high-frequency currents.

### Extending ranges

- **Ammeter shunt**: R_sh = R_m/(m − 1), where m = I/I_m is the multiplying factor.
- **Voltmeter multiplier**: R_se = R_m(m − 1), where m = V/V_m. Equivalently R_se = V/I_m − R_m.
- Voltmeter sensitivity in ohm per volt = 1/I_fs. A more sensitive voltmeter loads the circuit less.

Worked example: a meter of 50 Ω resistance gives full-scale deflection at 1 mA. To read 1 A, R_sh = 50/999 ≈ 0.0501 Ω. To read 100 V, R_se = 100/0.001 − 50 = 99,950 Ω.

### Power and energy measurement

- A **wattmeter** has a current coil (low resistance, in series) and a pressure or voltage coil (high resistance, in parallel).
- **Blondel's theorem**: an n-wire system needs n − 1 wattmeters. A three-phase, three-wire system needs two.
- **Induction energy meter**: an aluminium disc driven by shunt and series magnets, with a brake magnet for braking torque. Holes in the disc prevent **creeping** (slow rotation with no load). The meter constant is in revolutions per kWh.
- Electronic (static) energy meters have largely replaced induction meters.

### Instrument transformers

- **Current transformer (CT)**: secondary usually rated 5 A or 1 A. The secondary must never be left open while the primary carries current, because a dangerous high voltage appears and the core saturates.
- **Potential transformer (PT)**: secondary usually rated 110 V. It works nearly at no load.
- A **clamp-on (tong) tester** uses the CT principle to measure AC current without breaking the circuit.

### Measurement of resistance

- **Low resistance** (below about 1 Ω): Kelvin double bridge, potentiometer method.
- **Medium resistance**: Wheatstone bridge (balance when P/Q = R/S), ammeter-voltmeter method, substitution.
- **High resistance** (insulation): megger (insulation tester), loss-of-charge method.
- An **earth tester** measures the resistance of earth electrodes.

### AC bridges

| Bridge | Measures |
|---|---|
| Maxwell (inductance-capacitance) | Inductance of medium-Q coils (Q roughly 1 to 10) |
| Hay | Inductance of high-Q coils |
| Anderson | Inductance, over a wide range |
| Owen | Inductance |
| Schering | Capacitance and dielectric loss (tan δ), including at high voltage |
| De Sauty | Capacitance of lossless capacitors |
| Wien | Frequency; also used in oscillators |

### Other instruments and errors

- A **DC potentiometer** measures voltage by a null method, drawing no current at balance, so it is very accurate.
- A **CRO** displays waveforms and measures voltage, frequency and phase. Lissajous figures compare frequencies.
- Errors: **gross** (human mistakes), **systematic** (instrumental, environmental, observational) and **random**.
- **Accuracy** is closeness to the true value. **Precision** is closeness of repeated readings to each other. **Resolution** is the smallest detectable change.

### Common traps

- PMMC does not read AC directly. It shows zero on pure sinusoidal AC because the average is zero.
- A shunt goes in parallel with an ammeter, a multiplier in series with a voltmeter.
- Never open-circuit a CT secondary under load.

## RRB JE Electrical: Transformer Principles, Tests and Efficiency

### Working principle and construction

- A transformer transfers power between circuits by **mutual induction** at the same frequency. It needs a changing flux, so it does not work on steady DC. A primary connected to DC draws a heavy current limited only by winding resistance and may burn out.
- Core: laminated silicon steel (often cold-rolled grain-oriented, CRGO) to cut hysteresis and eddy losses.
- **Core type**: windings surround the limbs. **Shell type**: the core surrounds the windings, which sit on the central limb.
- Transformers are rated in **kVA**, not kW, because copper loss depends on current and iron loss on voltage, neither on power factor.

### EMF equation and ratios

- E = 4.44 f N Φ_m (RMS), so EMF per turn = 4.44 f Φ_m.
- Ideal transformer: V₁/V₂ = N₁/N₂ = I₂/I₁. K = N₂/N₁ is the transformation ratio.
- Impedance referred from secondary to primary: Z' = Z/K².

Worked example: a 230 V, 50 Hz primary has 500 turns. Φ_m = 230/(4.44 × 50 × 500) ≈ 2.07 mWb.

### Practical transformer and equivalent circuit

- On no load the primary takes a small current (a few percent of full load) with a low power factor. It has a magnetising component (sets up flux) and a working component (supplies core loss).
- Equivalent resistance referred to primary: R₀₁ = R₁ + R₂/K². Similarly for leakage reactance.
- **Leakage reactance** arises from flux that links only one winding.

### Losses and tests

- **Iron (core) loss**: hysteresis plus eddy current. Practically constant at all loads because voltage and frequency are constant.
- **Copper loss**: I²R in the windings. Varies with the square of the load.
- **Open-circuit test**: done on the low-voltage side with the high-voltage side open. Gives iron loss and the shunt branch (R₀, X₀).
- **Short-circuit test**: done on the high-voltage side with the low-voltage side shorted, at reduced voltage. Gives full-load copper loss and the series equivalent impedance.

### Efficiency

- η = output/(output + iron loss + copper loss). At fraction x of full load: η = xS cos φ/(xS cos φ + P_i + x²P_cu,FL).
- **Maximum efficiency** occurs when copper loss equals iron loss, at load fraction x = √(P_i/P_cu,FL).
- **All-day (energy) efficiency** = output energy/input energy over 24 hours. Distribution transformers are judged by it because they stay energised all day at varying load, so they are designed with low iron loss.

Worked example: a 100 kVA transformer has iron loss 1 kW and full-load copper loss 2 kW. At full load and unity power factor, η = 100/103 ≈ 97.1%. Maximum efficiency occurs at √(1/2) ≈ 70.7% load, where η = 70.7/(70.7 + 1 + 1) ≈ 97.2%.

### Voltage regulation

- Regulation = (no-load secondary voltage − full-load secondary voltage)/no-load voltage.
- Approximately, regulation ≈ ε_r cos φ ± ε_x sin φ (per unit resistance and reactance drops), with plus for lagging and minus for leading power factor.
- At a leading power factor the regulation can be zero or negative (voltage rises on load).

### Autotransformer

- A single winding serves as both primary and secondary, so the windings are electrically connected (no isolation).
- Copper needed = (1 − K) times that of an equivalent two-winding transformer, where K is the ratio of lower to higher voltage. The saving is K times the two-winding copper.
- Most economical when the ratio is close to 1. Used as starters for induction motors and as variacs.

Worked example: for 250 V to 200 V, K = 0.8, so an autotransformer uses only 20% of the copper of a two-winding unit, saving 80%.

### Three-phase transformers and parallel operation

- Common connections: star-star, delta-delta, star-delta (step-down at the receiving end) and delta-star (step-up at generating stations, and distribution transformers with neutral available).
- **Open delta (V-V)**: two transformers supply a three-phase load. Capacity is 57.7% of the delta-delta bank, or 86.6% of the rating of the two units used.
- **Scott connection** converts three-phase to two-phase supply.
- Conditions for **parallel operation**: same voltage ratio, same polarity, similar per-unit impedance (for proper load sharing), and for three-phase units the same phase sequence and phase displacement.

### Accessories and cooling

- **Conservator** tank allows oil expansion. **Breather** with silica gel dries incoming air; the gel changes colour when moist.
- **Buchholz relay**: a gas-operated relay in the pipe between the main tank and conservator of oil-filled transformers. It detects slow internal faults (gas accumulation) and severe faults (oil surge).
- **Tap changers** adjust voltage. They are placed on the high-voltage winding because it carries less current.
- Cooling codes: ONAN (oil natural, air natural), ONAF (air forced), OFAF (oil forced, air forced) and water-cooled versions.

### Common traps

- Maximum efficiency is at the load where copper loss equals iron loss, not necessarily at full load.
- The OC test is on the LV side, the SC test on the HV side.
- Frequency does not change in a transformer.

## RRB JE Electrical: DC Generators and DC Motors

### Construction

- Main parts: yoke, field poles with field windings, armature (laminated core with conductors), **commutator** and carbon brushes.
- In a generator, the commutator turns the alternating EMF induced in armature conductors into unidirectional output. In a motor it reverses current in each conductor at the right moment so torque stays in one direction.
- **Lap winding**: number of parallel paths A = P (number of poles). Suits low-voltage, high-current machines. Equaliser rings are used.
- **Wave winding**: A = 2 for any number of poles. Suits high-voltage, low-current machines. Dummy coils may be needed.

### EMF equation and generator types

- Generated EMF: E = PΦZN/(60A), where Z is total armature conductors and N is speed in rpm.
- Types by excitation: **separately excited**; **self-excited** as shunt, series or compound (cumulative or differential; over-, flat- or under-compounded).
- Terminal voltage: V = E − IaRa (minus brush drop) for a generator.
- A **self-excited shunt generator** builds up voltage only if there is residual magnetism, the field is connected so that it aids the residual flux, the field circuit resistance is below the **critical resistance**, and the speed is above the critical speed.
- A series generator's voltage rises with load. It has been used as a booster on feeders.

Worked example: a 4-pole machine with 500 armature conductors and 0.02 Wb per pole runs at 1200 rpm. Lap winding (A = 4): E = 4 × 0.02 × 500 × 1200/(60 × 4) = 200 V. Wave winding (A = 2): E = 400 V.

### Armature reaction and commutation

- **Armature reaction** is the effect of armature flux on the main field. It distorts the field (cross-magnetising) and, with brush shift, weakens it (demagnetising). It shifts the magnetic neutral axis forward in a generator and backward in a motor.
- Remedies: **interpoles** (commutating poles, in series with the armature, also improve commutation) and **compensating windings** (in the pole faces, for machines with heavy or fluctuating loads).
- **Commutation** is the reversal of current in a coil while it is short-circuited by a brush. **Reactance voltage** opposes it and causes sparking. Carbon brushes help (resistance commutation) and interpoles help (voltage commutation).

### DC motor fundamentals

- **Back EMF**: Eb = V − IaRa. It regulates armature current automatically.
- Torque: Ta = 0.159 Φ Z Ia (P/A) N·m.
- Speed: N ∝ Eb/Φ = (V − IaRa)/Φ.
- Mechanical power developed = Eb Ia. This is a maximum when Eb = V/2, but efficiency is then below 50%, so motors are never run there.

Worked example: a 220 V motor with Ra = 0.5 Ω takes Ia = 20 A at 1000 rpm. Eb = 220 − 20 × 0.5 = 210 V. Power developed = 210 × 20 = 4200 W, and torque = 4200/(2π × 1000/60) ≈ 40.1 N·m.

### Motor characteristics and applications

| Motor | Torque vs armature current | Speed behaviour | Typical uses |
|---|---|---|---|
| Shunt | T ∝ Ia | Nearly constant speed | Lathes, fans, machine tools |
| Series | T ∝ Ia² (before saturation) | Speed falls sharply with load; dangerously high at no load | Traction, cranes, hoists |
| Cumulative compound | Between the two | Drops more than shunt | Presses, shears, rolling mills (with flywheel) |

- A **series motor must never be started or run without load**, because speed rises dangerously. It is always directly coupled, never belt-driven.
- The high starting torque of the series motor made it the traditional traction motor.

### Starters

- At start, Eb = 0, so without resistance the current V/Ra would be very large. A starter adds resistance that is cut out as speed builds up.
- **Three-point starter**: the no-volt release coil is in series with the shunt field. Weakening the field for speed control can make the motor trip.
- **Four-point starter**: the no-volt coil is connected across the supply, independent of the field circuit.
- Starters also include **overload release**.

### Speed control

- **Shunt motor**: field (flux) control for speeds above base speed; armature resistance or armature voltage control for speeds below base speed; **Ward-Leonard system** for smooth control over a wide range in both directions.
- **Series motor**: field diverter, tapped field, armature diverter and **series-parallel control** (used with pairs of traction motors, as it saves energy at starting).

### Braking

- **Plugging**: reversing the armature supply. Quick but wasteful.
- **Dynamic (rheostatic) braking**: the motor runs as a generator into a resistor.
- **Regenerative braking**: energy is fed back to the supply when Eb exceeds V.

### Losses and testing

- Losses: copper (armature and field), iron (hysteresis and eddy) and mechanical (friction and windage). Iron plus mechanical losses are called stray or rotational losses.
- Maximum efficiency occurs when variable (copper) loss equals constant loss.
- **Swinburne's test**: no-load test that finds constant losses. Not suitable for series motors.
- **Hopkinson's test**: back-to-back regenerative test on two identical machines, taking only the losses from the supply.
- **Brake test**: direct loading, for small machines. **Field test**: for series machines.

### Common traps

- Lap winding: A = P. Wave winding: A = 2.
- The three-point starter's weakness is field-related tripping during field control, fixed in the four-point starter.
- Series motors give high starting torque but must never run unloaded.

## RRB JE Electrical: Induction Motors and Synchronous Machines

### Three-phase induction motor basics

- A balanced three-phase supply to a three-phase winding produces a **rotating magnetic field** of constant magnitude turning at **synchronous speed** Ns = 120f/P.
- The rotor is either **squirrel cage** (bars short-circuited by end rings, rugged, cheap) or **slip-ring (wound)** (external resistance can be added through slip rings).
- **Slip** s = (Ns − N)/Ns. The rotor can never reach synchronous speed as a motor, because then no EMF would be induced in it. Full-load slip is typically a few percent.
- Rotor frequency = sf. Rotor EMF and reactance at slip s are sE₂ and sX₂.

### Torque

- T ∝ sE₂²R₂/(R₂² + (sX₂)²).
- **Maximum (breakdown) torque** occurs at slip s = R₂/X₂ and is independent of rotor resistance. Adding rotor resistance only shifts the slip at which it occurs.
- **Starting torque** is maximum when R₂ = X₂.
- Torque is proportional to the square of supply voltage (T ∝ V²).
- Torque-slip curve: roughly linear (T ∝ s) in the normal low-slip region, and T ∝ 1/s at high slip.

### Power flow

- Stator input − stator losses = rotor input (air-gap power) P₂.
- Rotor copper loss = sP₂. Gross mechanical power = (1 − s)P₂.
- So rotor input : rotor copper loss : gross mechanical power = 1 : s : (1 − s).

Worked example: a 4-pole, 50 Hz motor runs at 1440 rpm. Ns = 120 × 50/4 = 1500 rpm, s = 60/1500 = 0.04, rotor frequency = 0.04 × 50 = 2 Hz. If rotor input is 10 kW, rotor copper loss = 400 W and gross mechanical power = 9.6 kW.

### Starting and speed control

- **Direct-on-line (DOL)**: simple, used for small motors. Starting current is several times full-load current.
- **Star-delta starter**: the motor starts in star, so starting current and starting torque both fall to one-third of their DOL values.
- **Autotransformer starter**: starting current (from supply) and torque both fall by K², where K is the tapping ratio.
- **Rotor resistance starter**: for slip-ring motors. Raises starting torque while lowering starting current.
- **Speed control**: varying supply frequency with voltage (constant V/f, using VVVF drives), changing the number of poles, changing stator voltage, rotor resistance (slip-ring motors), cascade connection.

### Other induction motor points

- **Crawling**: the motor runs steadily at a low speed (about one-seventh of Ns) because of space harmonics.
- **Cogging** (magnetic locking): the motor refuses to start when stator and rotor slot numbers are equal. **Skewed rotor slots** reduce it and also reduce noise.
- **No-load test** and **blocked-rotor test** give the equivalent circuit, and the **circle diagram** predicts performance.
- Driven above synchronous speed (negative slip), the machine works as an **induction generator**.

### Single-phase motors

- A single-phase winding produces a pulsating field, which by **double revolving field theory** equals two equal fields rotating in opposite directions. So the motor is **not self-starting**.
- Starting methods: **split-phase** (auxiliary winding with higher resistance), **capacitor-start** (high starting torque), **capacitor-start capacitor-run**, **permanent split capacitor** (ceiling fans) and **shaded-pole** (low starting torque, small fans).
- A **universal motor** is a series motor that runs on AC or DC (mixers, drills, vacuum cleaners).

### Alternators (synchronous generators)

- Most alternators have a **stationary armature and rotating field**: high-voltage windings are easier to insulate when stationary, and only two slip rings carry the low-voltage field current.
- **Salient-pole rotors**: many poles, large diameter and short length, low speed. Used with hydro turbines.
- **Cylindrical (non-salient) rotors**: two or four poles, small diameter and long length, high speed. Used with steam and gas turbines (turbo-alternators).
- EMF per phase: E = 4.44 f Φ T K_p K_d, where T is turns per phase.
- **Pitch factor** K_p = cos(α/2), where α is the angle by which the coil falls short of full pitch. Short pitching reduces harmonics.
- **Distribution factor** K_d = sin(mβ/2)/(m sin(β/2)), with m slots per pole per phase and β the slot angle.
- **Voltage regulation** methods: EMF (synchronous impedance) method gives a pessimistic (higher) value; MMF (ampere-turn) method gives an optimistic (lower) value; ZPF (Potier) method is the most accurate.
- **Parallel operation (synchronising)** needs equal voltage, equal frequency, the same phase sequence and the voltages in phase. Checked with synchronising lamps or a synchroscope.
- On an infinite bus, the **prime mover input** controls the active power shared, and the **field excitation** controls the reactive power.

### Synchronous motors

- Run only at synchronous speed, whatever the load (within the pull-out limit).
- **Not self-starting**. Usually started as an induction motor using **damper (amortisseur) windings**, which also reduce hunting.
- Power developed per phase P = (EV/X_s) sin δ, maximum at load angle δ = 90°.
- **V-curves**: armature current against field current at constant load. An **under-excited** motor draws lagging current; an **over-excited** motor draws leading current.
- An over-excited synchronous motor running at no load is a **synchronous condenser**, used to improve power factor.
- **Hunting** is oscillation of the rotor about its steady position after a sudden load change.

### Common traps

- Maximum torque of an induction motor does not depend on rotor resistance.
- Star-delta starting reduces both current and torque to one-third, not 1/√3.
- An under-excited synchronous motor works at lagging power factor, an over-excited one at leading.

## RRB JE Electrical: Power Generation and Transmission Lines

### Generation

- **Thermal (steam) plants** work on the Rankine cycle: coal-fired boiler, steam turbine, condenser, cooling tower. Suited to base load.
- **Hydroelectric plants**: P = ρgQHη watts, roughly 9.81QHη kW with Q in m³/s and H in metres. Quick to start and good for peak load. **Pumped storage** plants pump water uphill at off-peak times.
- **Nuclear plants** use fission. The **moderator** (heavy water, graphite, light water) slows neutrons. **Control rods** (boron, cadmium) absorb neutrons. Indian pressurised heavy water reactors use natural uranium with heavy water as moderator and coolant.
- **Gas turbine plants** work on the Brayton cycle and start quickly. **Diesel plants** suit small or standby supply.
- **Wind**: power in the wind = ½ρAv³. The theoretical maximum fraction that a turbine can extract (Betz limit) is 16/27, about 59.3%.
- **Solar PV** converts sunlight directly to DC electricity, which inverters change to AC.

Worked example: a hydro plant has Q = 10 m³/s, H = 50 m and η = 0.8. P ≈ 9.81 × 10 × 50 × 0.8 ≈ 3924 kW.

### Load and plant factors

- **Demand factor** = maximum demand/connected load (usually less than 1).
- **Load factor** = average load/maximum demand over a period. A higher load factor lowers the cost per unit.
- **Diversity factor** = sum of individual maximum demands/maximum demand of the whole system (more than 1).
- **Plant capacity factor** = actual energy produced/maximum energy possible at rated capacity.
- The area under a load curve gives the energy consumed.

Worked example: a station with 100 MW maximum demand supplies 438,000 MWh in a year. Average load = 438,000/8760 = 50 MW, so load factor = 50%.

### Transmission

- Transmitting at higher voltage reduces current for the same power. Line loss falls as 1/V², and so does the conductor volume needed for a given loss.
- Common AC transmission voltages in India include 66, 132, 220, 400 and 765 kV.
- Conductors are usually **ACSR** (aluminium conductor steel reinforced): aluminium for conductivity, steel core for strength.
- **Line classification** by length (approximate): short (up to about 80 km, capacitance ignored), medium (about 80 to 250 km, nominal T or π models), long (beyond about 250 km, distributed parameters).
- **ABCD constants**: AD − BC = 1. For a symmetrical network A = D.
- **Ferranti effect**: on a long line at light load or no load, receiving-end voltage exceeds sending-end voltage because of line capacitance.
- **Skin effect**: alternating current crowds towards the conductor surface, raising effective resistance. It increases with frequency and conductor size and is absent for DC.
- **Corona**: ionisation of air around conductors at high voltage, with a violet glow, hissing, power loss, radio interference and ozone. Reduced by larger diameter conductors and **bundled conductors**. More severe in bad weather.
- **Sag** for supports at equal level: S = wl²/(8T), where w is weight per unit length, l the span and T the tension.
- **HVDC** transmission has no reactive power or skin effect, needs fewer conductors and has no stability limit. It becomes cheaper than AC beyond a break-even distance of several hundred kilometres, and is also used to link grids.

### Insulators and cables

- **Pin insulators** are used up to about 33 kV. **Suspension (disc) insulators** are used above that, with more discs for higher voltage. **Strain insulators** are used at dead ends, corners and sharp curves. **Shackle insulators** suit low-voltage distribution.
- In a suspension string, the disc nearest the conductor carries the largest voltage. **String efficiency** = voltage across string/(number of discs × voltage across the disc nearest the conductor). It is improved by longer cross-arms, grading of discs and a **guard ring**.
- An underground cable has a conductor, insulation (paper, PVC, XLPE), metallic sheath, bedding, armouring and serving. Dielectric stress is maximum at the conductor surface. The most economical conductor radius makes the ratio of sheath to conductor radius equal to e (about 2.718). **Grading** (capacitance or intersheath) evens out the stress.

### Common traps

- Ferranti effect is a voltage rise at light load, not at heavy load.
- Diversity factor is more than 1; demand factor is less than 1.
- Skin effect raises AC resistance only; it does not occur with steady DC.

## RRB JE Electrical: Distribution Systems, Switchgear and Protection

This section follows power from the transmission network to the consumer and covers the devices that isolate faults and protect equipment and people.

### Distribution

- Primary distribution commonly at 11 kV or 33 kV. Secondary distribution is three-phase, four-wire at 400/230 V (older books write 415/240 V).
- **Feeders** carry power to distribution points without tappings. **Distributors** have tappings along their length. **Service mains** connect consumers.
- Systems: **radial** (simple, cheap, a fault cuts supply to all beyond it), **ring main** (supply from both directions, more reliable), **interconnected**.
- **Kelvin's law**: the most economical conductor cross-section is the one for which the annual cost of energy lost equals the annual interest and depreciation on the part of capital cost that depends on conductor size.

### Switchgear

- An **isolator** is operated only when no current flows (off-load). A **circuit breaker** makes and breaks normal and fault currents.
- **Fuse**: the simplest protection. **Fusing factor** = minimum fusing current/current rating, always more than 1. **HRC fuses** have a silver element in quartz sand and a high breaking capacity.
- **MCB**: thermal trip for overload, magnetic trip for short circuit. **RCCB/ELCB** trips on earth leakage current, protecting people from shock.
- **Arc interruption**: AC breakers interrupt at current zero. **Restriking voltage** is the transient voltage across the contacts just after current zero. **Recovery voltage** is the normal-frequency voltage after the transients die out. The **rate of rise of restriking voltage** (RRRV) decides whether the arc re-strikes.
- Types: oil (bulk oil and minimum oil), air-break (low voltage), air-blast, **SF₆** (sulphur hexafluoride, an electronegative gas with excellent arc quenching, used at the highest voltages and in gas-insulated substations) and **vacuum** (mainly medium voltage, long contact life).
- **Making capacity** = 2.55 × symmetrical breaking current (RMS).

### Protective relays

- **Overcurrent relays**, commonly with an inverse definite minimum time (**IDMT**) characteristic. Plug setting multiplier = fault current/(relay current setting × CT ratio).
- **Differential relays** (Merz-Price circulating current scheme) protect transformers, generators and busbars.
- **Distance relays**: impedance; **reactance** (short lines, unaffected by arc resistance); **mho** (long lines, inherently directional).
- **Buchholz relay** for oil-filled transformers, **reverse power relay** for generators, earth fault relays.
- Among faults, single line-to-ground faults are the most common, and symmetrical three-phase faults are the least common but most severe.

### Lightning protection and earthing

- **Overhead earth (ground) wires** shield lines from direct strokes.
- **Lightning arresters** (surge diverters) pass surges to earth: rod gap, horn gap, expulsion type, valve type and **metal oxide (zinc oxide)** type, the most widely used today.
- **Equipment earthing** (pipe or plate earth) protects people. **Neutral earthing** may be solid, through resistance or reactance, or resonant (**Peterson coil** or arc suppression coil).

### Common traps

- Isolators must never be opened under load.
- Fusing factor is always more than 1, and making capacity (2.55 times) is larger than breaking capacity.
- Reactance relays suit short lines; mho relays suit long lines.

## RRB JE Electrical: Utilisation, Railway Traction, Illumination and Basic Electronics

### Illumination terms and laws

| Quantity | Meaning | Unit |
|---|---|---|
| Luminous flux | Light energy radiated per second | lumen (lm) |
| Luminous intensity | Flux per unit solid angle in a direction | candela (cd = lm/sr) |
| Illuminance | Flux falling per unit area | lux (lx = lm/m²) |
| Luminous efficacy | Lumens per watt of input | lm/W |

- **Inverse square law**: E = I/d².
- **Lambert's cosine law**: E = I cos θ/d², where θ is the angle between the incident ray and the normal to the surface.
- **Utilisation factor** = lumens reaching the working plane/lumens emitted. **Maintenance factor** allows for dirt and lamp ageing.
- **Lumen method**: number of lamps N = E × A/(φ × UF × MF), where φ is lumens per lamp.

Worked examples: a 200 cd lamp 2 m directly above a point gives E = 200/2² = 50 lux. If the surface is tilted so light falls at 60° to its normal, E = 50 × cos 60° = 25 lux. A 10 m × 8 m room needs 300 lux with 3000 lm lamps, UF 0.5 and MF 0.8: N = 300 × 80/(3000 × 0.5 × 0.8) = 20 lamps.

### Lamps

- **Incandescent** (tungsten filament): lowest efficacy. **LEDs**: high efficacy and long life.
- **Fluorescent tube**: mercury vapour gives ultraviolet light, which the phosphor coating turns into visible light. The **choke (ballast)** gives a voltage kick to strike the tube and then limits current.
- **Low-pressure sodium vapour**: monochromatic yellow light, very high efficacy, poor colour rendering; used on highways.
- **Stroboscopic effect**: discharge lamps flicker at twice supply frequency, so rotating machines can appear still. Feeding adjacent lamps from different phases reduces it.

### Electric traction systems

- Systems: DC (600 to 750 V for urban transit, also 1500 V and 3000 V), single-phase AC and composite.
- **Indian Railways main lines use 25 kV, 50 Hz single-phase AC** through overhead equipment. Some metro systems use 750 V DC through a third rail, while others use 25 kV AC overhead.
- 25 kV AC needs less current, so overhead equipment is lighter and substations fewer. Drawbacks are **interference with telecommunication lines** and **unbalance** on the three-phase grid, since each substation draws a single-phase load; adjacent substations use different phase pairs, separated by **neutral sections**.
- **Overhead equipment (OHE)**: catenary, droppers and contact wire, given a zig-zag **stagger** so the **pantograph** strip wears evenly. Current returns through the rails.

### Train movement

- **Speed-time curve**: acceleration, free running, **coasting** (power off) and braking.
- **Average speed** = distance/running time. **Schedule speed** = distance/(running time + stop time). Schedule speed is always lower.
- Tractive effort needed = force for acceleration + force against gradient + force against train resistance.
- Force for acceleration ≈ 277.8 W_e α newtons, with W_e the effective mass in tonnes (dead mass plus an allowance, about 10%, for rotating parts) and α in km/h per second. Force against a gradient of G% ≈ 98.1 W G newtons, with W in tonnes.
- Maximum tractive effort before wheel slip = **coefficient of adhesion** × weight on driving axles. Sanding the rails improves adhesion.

Worked example: stations 3 km apart, running time 4 min, stop 1 min. Average speed = 3/(4/60) = 45 km/h. Schedule speed = 3/(5/60) = 36 km/h.

### Traction motors and braking

- The **DC series motor** was the traditional traction motor because of its high starting torque.
- Modern three-phase locomotives (such as the WAP-7 and WAG-9 classes) use **three-phase induction motors** fed through power-electronic converters, which also allow **regenerative braking** (energy returned to the supply). **Rheostatic braking** burns the energy in resistors.

### Basic electronics

- **Semiconductors**: silicon and germanium. **n-type** is doped with pentavalent donors (phosphorus, arsenic, antimony). **p-type** is doped with trivalent acceptors (boron, aluminium, gallium, indium). Majority carriers are electrons in n-type and holes in p-type.
- **PN junction diode**: conducts in forward bias. Barrier potential is about 0.7 V for silicon and 0.3 V for germanium.
- **Zener diode**: operates in reverse breakdown as a voltage regulator.
- **Rectifiers**:

| Rectifier | DC output | Ripple factor | Maximum efficiency | Peak inverse voltage |
|---|---|---|---|---|
| Half-wave | Vm/π | 1.21 | 40.6% | Vm |
| Full-wave centre-tap | 2Vm/π | 0.48 | 81.2% | 2Vm |
| Bridge | 2Vm/π | 0.48 | 81.2% | Vm |

- **BJT**: I_E = I_B + I_C. α = I_C/I_E (just below 1), β = I_C/I_B and α = β/(1 + β). **Common emitter** is the most used amplifier (180° phase shift). **Common collector** (emitter follower) has voltage gain close to 1 and serves as a buffer. **FETs and MOSFETs** are voltage-controlled with very high input impedance.
- **SCR (thyristor)**: four-layer PNPN device, turned on by a gate pulse when forward biased. It stays on until current falls below the **holding current**, which is lower than the **latching current**. A **TRIAC** conducts both ways.
- **Logic gates**: NAND and NOR are **universal gates**; any logic function can be built from either alone.

Worked example: a half-wave rectifier with Vm = 20 V gives Vdc = 20/π ≈ 6.37 V. A full-wave rectifier gives 2 × 20/π ≈ 12.73 V. A transistor with β = 100 has α = 100/101 ≈ 0.990.

### Common traps

- Schedule speed includes stop time and is lower than average speed.
- The bridge rectifier's PIV is Vm, while the centre-tap rectifier's is 2Vm.
- An SCR cannot be turned off by its gate; current must fall below the holding current.
