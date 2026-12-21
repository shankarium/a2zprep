# Basic Electrical Engineering

Basic Electrical Engineering is the first-year B.Tech paper that every branch studies. It builds the circuit ideas you need for later courses and for daily life: how DC and AC circuits behave, how three-phase power is supplied, how transformers and motors work, and how a house wiring system is kept safe. These notes follow the common core of the AICTE model curriculum in five units. Each unit has notes with worked examples, five exam questions with model answers (2, 5 and 10 marks), and a six-question quiz. Since diagrams cannot be drawn here, every circuit is described in words: read "in series" and "in parallel" carefully and sketch the circuit yourself as you go.

## Unit 1: DC Circuits and Network Theorems

### Basic quantities

- **Current (I)** is the rate of flow of charge, I = Q/t, measured in amperes (A).
- **Voltage (V)** is the work done per unit charge in moving it between two points, measured in volts (V).
- **Resistance (R)** opposes current, measured in ohms (Ω). For a wire, R = ρl/a, where ρ is resistivity, l is length and a is cross-sectional area.
- **Power** P = VI = I²R = V²/R, in watts (W). **Energy** = P × t; one "unit" on your electricity bill is 1 kWh.

**Ohm's law:** at constant temperature, the current through a conductor is directly proportional to the voltage across it, so V = IR. It does not hold for non-linear devices such as diodes, or for a lamp filament whose resistance rises as it heats.

### Series and parallel

| Arrangement | Equivalent resistance | What is common |
|---|---|---|
| Series | R = R1 + R2 + R3 | Same current; voltages add |
| Parallel | 1/R = 1/R1 + 1/R2 + 1/R3 | Same voltage; currents add |

For two resistors in parallel, R = R1R2/(R1 + R2). A **voltage divider** (two resistors in series across V) gives V2 = V × R2/(R1 + R2). A **current divider** (two resistors in parallel fed with I) gives I1 = I × R2/(R1 + R2).

### Kirchhoff's laws

- **Kirchhoff's current law (KCL):** the algebraic sum of currents meeting at a node is zero; current entering equals current leaving. It follows from conservation of charge.
- **Kirchhoff's voltage law (KVL):** the algebraic sum of all voltages around any closed loop is zero. It follows from conservation of energy.

**Sign convention:** going round a loop in the direction of the assumed current, a resistor gives a drop (−IR); going from the − to the + terminal of a source gives a rise (+E).

### Mesh and nodal analysis

**Mesh analysis** assigns a clockwise current to each mesh (a loop with no other loop inside it), writes KVL for each mesh, and solves the equations. A resistor shared by two meshes carries the difference of the two mesh currents.

**Nodal analysis** takes one node as reference (0 V), assigns voltages to the other nodes, and writes KCL at each of them, expressing each branch current as (difference in node voltages)/resistance. It is preferred when the circuit has fewer nodes than meshes, or contains current sources.

**Example:** Mesh 1 contains a 10 V source, a 2 Ω resistor and a 4 Ω resistor in series. The 4 Ω resistor is shared with mesh 2, which also contains a 6 Ω resistor and a 5 V source placed so that it opposes the clockwise mesh current I2. Find the mesh currents and the current in the 4 Ω resistor.

**Solution:**
- Mesh 1: 10 = 2I1 + 4(I1 − I2), so 6I1 − 4I2 = 10.
- Mesh 2: −5 = 6I2 + 4(I2 − I1), so −4I1 + 10I2 = −5.
- Determinant = 6 × 10 − (−4)(−4) = 60 − 16 = 44.
- I1 = (10 × 10 − (−4)(−5))/44 = 80/44 = 1.818 A.
- I2 = (6 × (−5) − (−4)(10))/44 = 10/44 = 0.227 A.
- Current in 4 Ω = I1 − I2 = 70/44 = 1.591 A, flowing in the direction of I1.

### Network theorems

- **Superposition theorem:** in a linear circuit with several sources, the current in any branch is the algebraic sum of the currents produced by each source acting alone, with the other sources replaced by their internal resistances (ideal voltage sources shorted, ideal current sources opened). It applies to currents and voltages, not to power.
- **Thevenin's theorem:** any linear two-terminal network can be replaced by a single voltage source **Vth** (the open-circuit voltage at the terminals) in series with a resistance **Rth** (the resistance seen from the terminals with all independent sources replaced by their internal resistances).
- **Norton's theorem:** the same network can be replaced by a current source **IN** (the short-circuit current at the terminals) in parallel with **RN = Rth**. The two are linked by Vth = IN × Rth.
- **Maximum power transfer theorem:** a DC source delivers maximum power to a load when the load resistance equals the Thevenin resistance, RL = Rth. Then Pmax = Vth²/(4Rth), and efficiency is only 50%, so the theorem is used in communication circuits, not in power systems.

**Key points to remember**
- V = IR; P = VI = I²R = V²/R; 1 unit = 1 kWh.
- KCL comes from conservation of charge, KVL from conservation of energy.
- Shared mesh resistor carries the difference of mesh currents.
- To "kill" sources: short ideal voltage sources, open ideal current sources.
- Thevenin: Vth = open-circuit voltage; Norton: IN = short-circuit current; Rth = RN.
- Maximum power at RL = Rth; Pmax = Vth²/(4Rth); efficiency 50%.

### Exam questions

#### Q1 (2 marks): State Kirchhoff's current law and voltage law.
Kirchhoff's current law states that the algebraic sum of currents meeting at any node of a circuit is zero, that is, total current entering a node equals total current leaving it. Kirchhoff's voltage law states that in any closed loop the algebraic sum of the source EMFs and the voltage drops is zero. KCL follows from conservation of charge and KVL from conservation of energy.

#### Q2 (2 marks): State the maximum power transfer theorem. What is the efficiency at maximum power?
A linear DC network delivers maximum power to a load resistance when the load resistance equals the Thevenin resistance of the network seen from the load terminals (RL = Rth). The maximum power is Vth²/(4Rth). Since equal power is lost in Rth, the efficiency at this condition is 50%.

#### Q3 (5 marks): State and explain the superposition theorem with an example.
**Statement:** In a linear, bilateral network containing more than one independent source, the current through (or voltage across) any element equals the algebraic sum of the currents (or voltages) produced by each source acting alone, all other independent sources being replaced by their internal resistances.

**Procedure:**
1. Keep one source; replace ideal voltage sources by short circuits and ideal current sources by open circuits.
2. Find the required current due to that source.
3. Repeat for every source.
4. Add the individual currents with proper signs.

**Example:** A 10 V source in series with a 2 Ω resistor feeds a node; from the node a 3 Ω resistor goes to the reference; a 2 A current source also feeds current into the same node from the reference. Find the current in the 3 Ω resistor.

- 10 V acting alone (current source opened): 2 Ω and 3 Ω are in series, I' = 10/5 = 2 A.
- 2 A acting alone (voltage source shorted): 2 Ω and 3 Ω are in parallel, I'' = 2 × 2/(2 + 3) = 0.8 A.
- Both currents flow downward through 3 Ω, so I = 2 + 0.8 = 2.8 A.

**Check by nodal analysis:** (10 − V)/2 + 2 = V/3 gives V = 8.4 V and I = 8.4/3 = 2.8 A.

**Limitation:** superposition cannot be applied to power, since power varies with the square of current.

#### Q4 (5 marks): Using nodal analysis, find the node voltage and branch currents: a 24 V source in series with 4 Ω feeds a node; from the node a 12 Ω resistor goes to the reference; a 1 A current source feeds current into the node.
**Method:** Take the bottom node as reference (0 V) and let the top node voltage be V. Write KCL at the top node: currents entering = current leaving.

**Branch currents in terms of V:**
- Current from the 24 V branch into the node = (24 − V)/4.
- Current from the current source into the node = 1 A.
- Current leaving through 12 Ω = V/12.

**KCL:**
(24 − V)/4 + 1 = V/12

Multiply both sides by 12: 3(24 − V) + 12 = V, so 72 − 3V + 12 = V, giving 84 = 4V and **V = 21 V**.

**Branch currents:**
- Current in 4 Ω = (24 − 21)/4 = **0.75 A** (from the source into the node).
- Current in 12 Ω = 21/12 = **1.75 A** (downward).

**Check:** entering = 0.75 + 1 = 1.75 A = leaving. KCL is satisfied.

Nodal analysis needed only one equation here, while mesh analysis would have needed care with the current source; this is why nodal analysis is preferred for circuits with current sources.

#### Q5 (10 marks): State Thevenin's theorem. A 12 V battery in series with a 4 Ω resistor is connected across a 6 Ω resistor. From the junction of the 4 Ω and 6 Ω resistors, a 2 Ω resistor leads to terminal a; the other end of the 6 Ω resistor (the battery's negative side) is terminal b. Find the Thevenin equivalent across a–b, the current in a 6 Ω load, and the load for maximum power with that power.
**Introduction:** Thevenin's theorem simplifies the analysis of a network when the load changes, because the rest of the circuit is calculated once.

**Statement:** Any linear, bilateral two-terminal network can be replaced by an equivalent circuit made of a voltage source Vth in series with a resistance Rth, where Vth is the open-circuit voltage across the terminals and Rth is the resistance seen from the terminals with all independent sources replaced by their internal resistances.

**Step 1: Vth (load removed).**
With a–b open, no current flows in the 2 Ω resistor, so it has no drop. The 12 V battery drives current through 4 Ω and 6 Ω in series:
I = 12/(4 + 6) = 1.2 A
Voltage across 6 Ω = 1.2 × 6 = 7.2 V. Hence **Vth = 7.2 V**.

**Step 2: Rth (battery shorted).**
Looking in from a–b: 4 Ω and 6 Ω are now in parallel, and this combination is in series with 2 Ω.
4 ∥ 6 = (4 × 6)/(4 + 6) = 2.4 Ω
**Rth = 2.4 + 2 = 4.4 Ω**

**Step 3: Thevenin equivalent.** A 7.2 V source in series with 4.4 Ω across a–b.

**Step 4: Load current for RL = 6 Ω.**
IL = Vth/(Rth + RL) = 7.2/(4.4 + 6) = 7.2/10.4 = **0.692 A**

**Step 5: Maximum power transfer.**
Maximum power occurs when RL = Rth = **4.4 Ω**.
Current = 7.2/(4.4 + 4.4) = 0.818 A
Pmax = Vth²/(4Rth) = 7.2²/(4 × 4.4) = 51.84/17.6 = **2.945 W**
Check: I²RL = 0.818² × 4.4 = 2.945 W.

**Norton equivalent (for comparison):** IN = Vth/Rth = 7.2/4.4 = 1.636 A in parallel with 4.4 Ω.

**Conclusion:** The network reduces to 7.2 V in series with 4.4 Ω. A 6 Ω load draws 0.692 A, and a 4.4 Ω load receives the maximum power of 2.945 W at 50% efficiency.

### Quiz

Q: Kirchhoff's voltage law is based on the conservation of
A) charge
B) energy
C) momentum
D) mass
ANS: B
EXP: The sum of voltage rises and drops around a loop is zero because energy given to a charge equals the energy it loses.

Q: Three resistors of 6 Ω each are connected in parallel. The equivalent resistance is
A) 18 Ω
B) 6 Ω
C) 3 Ω
D) 2 Ω
ANS: D
EXP: For n equal resistors in parallel, R = 6/3 = 2 Ω.

Q: While finding Rth, an ideal current source is replaced by
A) an open circuit
B) a short circuit
C) a 1 Ω resistor
D) a voltage source
ANS: A
EXP: An ideal current source has infinite internal resistance, so it is opened.

Q: A network has Vth = 20 V and Rth = 5 Ω. The maximum power it can deliver to a load is
A) 80 W
B) 40 W
C) 20 W
D) 10 W
ANS: C
EXP: Pmax = Vth²/(4Rth) = 400/20 = 20 W.

Q: Norton's current source IN is equal to
A) the open-circuit voltage divided by load resistance
B) the short-circuit current at the terminals
C) the current through the load
D) the source current
ANS: B
EXP: IN is the current that flows when the output terminals are shorted.

Q: A 100 W lamp runs for 10 hours. The energy used is
A) 1 unit
B) 10 units
C) 100 units
D) 0.1 unit
ANS: A
EXP: 100 W × 10 h = 1000 Wh = 1 kWh = 1 unit.

## Unit 2: Single-phase AC Circuits

### Sinusoidal quantities

An alternating voltage is written v = Vm sin ωt, where **Vm** is the peak (maximum) value and ω = 2πf is the angular frequency in rad/s. In India the supply frequency is 50 Hz, so ω ≈ 314 rad/s and the time period T = 1/f = 20 ms.

- **RMS (effective) value:** the steady DC that produces the same heat in a resistor in the same time. For a sine wave, Vrms = Vm/√2 = 0.707 Vm.
- **Average value:** over a full cycle the average of a sine wave is zero, so it is taken over a half cycle: Vavg = 2Vm/π = 0.637 Vm.
- **Form factor** = RMS/average = 1.11; **peak (crest) factor** = peak/RMS = 1.414.

Domestic supply of 230 V is an RMS value; its peak is 230 × √2 ≈ 325 V.

**Example:** v = 325 sin 314t. Find the RMS value, average value and frequency.
**Solution:** Vrms = 325/√2 = 229.8 V; Vavg = 2 × 325/π = 206.9 V; f = 314/(2π) = 49.97 ≈ 50 Hz.

### Phasors

A **phasor** is a rotating line whose length represents the RMS value and whose angle represents the phase. Quantities of the same frequency are added as phasors, not arithmetically. In rectangular form a phasor is a + jb; in polar form it is r∠θ, with r = √(a² + b²) and θ = tan⁻¹(b/a).

### Behaviour of R, L and C

| Element | Opposition | Phase of current |
|---|---|---|
| Pure R | R | In phase with V |
| Pure L | XL = 2πfL | Lags V by 90° |
| Pure C | XC = 1/(2πfC) | Leads V by 90° |

A pure inductor or capacitor consumes no average power; it only stores and returns energy.

### Series circuits

- **RL series:** Z = √(R² + XL²), current lags voltage by φ = tan⁻¹(XL/R).
- **RC series:** Z = √(R² + XC²), current leads voltage by φ = tan⁻¹(XC/R).
- **RLC series:** Z = √(R² + (XL − XC)²). If XL > XC the circuit is inductive (lagging); if XC > XL it is capacitive (leading).

### Power and power factor

- **Active power** P = VI cos φ (W): the power actually converted to heat or work.
- **Reactive power** Q = VI sin φ (VAR): power that surges back and forth.
- **Apparent power** S = VI (VA), with S² = P² + Q² (the power triangle).
- **Power factor** = cos φ = R/Z = P/S.

A low power factor means more current for the same power, which raises line losses and the size of cables and transformers. Industries in India are penalised by electricity boards for low power factor, so they connect **capacitor banks** in parallel with inductive loads to raise it.

**Example:** A coil with R = 30 Ω and XL = 40 Ω is connected to 230 V, 50 Hz. Find Z, I, power factor, P, Q and S.
**Solution:** Z = √(30² + 40²) = 50 Ω; I = 230/50 = 4.6 A; pf = 30/50 = 0.6 lagging; P = I²R = 4.6² × 30 = 634.8 W; Q = I²XL = 846.4 VAR; S = 230 × 4.6 = 1058 VA. Check: √(634.8² + 846.4²) = 1058 VA.

### Series resonance

In an RLC series circuit, **resonance** occurs when XL = XC. The resonant frequency is f0 = 1/(2π√(LC)). At resonance:
- impedance is minimum and equals R;
- current is maximum, V/R;
- power factor is unity;
- voltages across L and C can be many times the supply voltage (voltage magnification).

The **quality factor** Q = XL/R = (1/R)√(L/C) at f0, and the **bandwidth** = f0/Q = R/(2πL). Series resonance is used in radio tuning circuits.

**Key points to remember**
- Vrms = 0.707 Vm, Vavg = 0.637 Vm, form factor 1.11, peak factor 1.414.
- Current lags in L, leads in C, is in phase in R.
- XL = 2πfL rises with frequency; XC = 1/(2πfC) falls with frequency.
- pf = cos φ = R/Z = P/S; improve it with parallel capacitors.
- Resonance: XL = XC, f0 = 1/(2π√(LC)), Z = R, unity pf, maximum current.

### Exam questions

#### Q1 (2 marks): Define RMS value of an alternating current. Give its relation to the peak value for a sine wave.
The RMS value of an alternating current is the value of the steady direct current which, flowing through a given resistor for a given time, produces the same amount of heat as the alternating current does in the same resistor in the same time. For a sinusoidal current, Irms = Im/√2 = 0.707 Im.

#### Q2 (2 marks): What is power factor? Why is a low power factor undesirable?
Power factor is the cosine of the phase angle between voltage and current, equal to the ratio of active power to apparent power (P/S). A low power factor makes the load draw a larger current for the same active power, which increases copper losses and voltage drop in lines and needs larger cables, switchgear and transformers.

#### Q3 (5 marks): Derive the RMS and average values of a sinusoidal voltage v = Vm sin θ.
**RMS value:** It is the square root of the mean of the squares of instantaneous values over one cycle.
- Mean of v² over 0 to 2π = (1/2π) ∫ Vm² sin²θ dθ.
- Using sin²θ = (1 − cos 2θ)/2, the integral of (1 − cos 2θ)/2 from 0 to 2π is π, because cos 2θ integrates to zero over a full cycle.
- Mean square = Vm² × π/(2π) = Vm²/2.
- **Vrms = Vm/√2 = 0.707 Vm.**

**Average value:** Over a full cycle the positive and negative halves cancel, so the average is taken over a half cycle.
- Vavg = (1/π) ∫ Vm sin θ dθ from 0 to π.
- ∫ sin θ dθ from 0 to π = [−cos θ] from 0 to π = 1 − (−1) = 2.
- **Vavg = 2Vm/π = 0.637 Vm.**

**Derived factors:**
- Form factor = Vrms/Vavg = 0.707/0.637 = 1.11.
- Peak factor = Vm/Vrms = √2 = 1.414.

**Example:** For the 230 V domestic supply, Vm = 230√2 = 325.3 V and Vavg = 0.637 × 325.3 ≈ 207 V. Meters for AC are calibrated to read RMS values.

#### Q4 (5 marks): Explain series resonance in an RLC circuit and state its characteristics.
**Meaning:** In a series RLC circuit, XL = 2πfL rises with frequency while XC = 1/(2πfC) falls. At one frequency they become equal and cancel each other. This condition is called **series resonance**.

**Resonant frequency:** Setting 2πf0L = 1/(2πf0C) gives
f0 = 1/(2π√(LC))

**Characteristics at resonance:**
1. Net reactance is zero, so impedance is minimum: Z = R.
2. Current is maximum: I0 = V/R.
3. Current is in phase with voltage, so the power factor is unity.
4. The voltages across L and C are equal and opposite; each can be much larger than the supply voltage. This is called **voltage magnification**, and Q = VL/V = XL/R.
5. Below f0 the circuit is capacitive; above f0 it is inductive.

**Quality factor and bandwidth:** Q = (1/R)√(L/C); bandwidth = f0/Q. A high Q gives a sharp response, which is used for selecting one station in a radio receiver.

**Example:** R = 10 Ω, L = 0.1 H, C = 150 µF: f0 = 1/(2π√(0.1 × 150 × 10⁻⁶)) = 41.1 Hz, Q = (1/10) × √(0.1/(150 × 10⁻⁶)) = 2.58 and bandwidth = 41.1/2.58 = 15.9 Hz.

#### Q5 (10 marks): A series circuit has R = 10 Ω, L = 0.1 H and C = 150 µF, connected across 230 V, 50 Hz. Find XL, XC, impedance, current, power factor, power consumed and the voltage across each element. Draw the phasor diagram in words and comment on the result.
**Introduction:** In a series RLC circuit the same current flows through all elements, and the element voltages add as phasors.

**Step 1: Reactances.**
XL = 2πfL = 2π × 50 × 0.1 = **31.42 Ω**
XC = 1/(2πfC) = 1/(2π × 50 × 150 × 10⁻⁶) = **21.22 Ω**
Net reactance X = XL − XC = 31.42 − 21.22 = 10.20 Ω (inductive)

**Step 2: Impedance.**
Z = √(R² + X²) = √(10² + 10.20²) = √(100 + 104.0) = **14.28 Ω**

**Step 3: Current.**
I = V/Z = 230/14.28 = **16.11 A**

**Step 4: Power factor and phase angle.**
cos φ = R/Z = 10/14.28 = **0.700 lagging**; φ = tan⁻¹(10.20/10) = 45.6°. The current lags because XL > XC.

**Step 5: Power.**
P = I²R = 16.11² × 10 = **2594 W** (about 2.59 kW)
Check: VI cos φ = 230 × 16.11 × 0.700 = 2594 W.

**Step 6: Element voltages.**

| Element | Formula | Voltage |
|---|---|---|
| R | I × R | 161.1 V |
| L | I × XL | 506.0 V |
| C | I × XC | 341.8 V |

**Phasor diagram (in words):** Take current I as the reference along the horizontal axis. VR (161.1 V) lies along I. VL (506.0 V) points vertically upward, 90° ahead of I. VC (341.8 V) points vertically downward. The net vertical component is 506.0 − 341.8 = 164.2 V upward. The supply voltage is the resultant of 161.1 V horizontal and 164.2 V vertical: √(161.1² + 164.2²) = 230 V, leading I by 45.6°.

**Comments:**
- VL (506 V) and VC (342 V) are each greater than the 230 V supply. This is normal in series AC circuits because they are 180° apart and partly cancel; arithmetic addition of element voltages is wrong.
- The resonant frequency of this circuit is 41.1 Hz. At 50 Hz the circuit is above resonance, hence inductive.

**Conclusion:** Z = 14.28 Ω, I = 16.11 A, pf = 0.70 lagging and P ≈ 2.59 kW.

### Quiz

Q: The RMS value of the 230 V domestic supply has a peak value of about
A) 230 V
B) 163 V
C) 400 V
D) 325 V
ANS: D
EXP: Vm = √2 × 230 ≈ 325 V.

Q: In a purely capacitive circuit, the current
A) lags the voltage by 90°
B) leads the voltage by 90°
C) is in phase with the voltage
D) leads the voltage by 45°
ANS: B
EXP: A capacitor's current is proportional to the rate of change of voltage, so it leads by 90°.

Q: The form factor of a sine wave is
A) 1.11
B) 1.414
C) 0.707
D) 0.637
ANS: A
EXP: Form factor = RMS/average = 0.707Vm/0.637Vm = 1.11.

Q: If frequency is doubled, the inductive reactance of a coil
A) becomes half
B) stays the same
C) doubles
D) becomes four times
ANS: C
EXP: XL = 2πfL is directly proportional to frequency.

Q: At series resonance, the power factor of an RLC circuit is
A) zero
B) 0.5 lagging
C) 0.707 leading
D) unity
ANS: D
EXP: XL and XC cancel, so Z = R and current is in phase with voltage.

Q: A load takes 800 W at 1000 VA. Its reactive power is
A) 200 VAR
B) 600 VAR
C) 1800 VAR
D) 400 VAR
ANS: B
EXP: Q = √(S² − P²) = √(1000² − 800²) = 600 VAR.

## Unit 3: Three-phase AC Circuits

### Why three-phase?

A three-phase supply has three alternating voltages of equal magnitude and frequency, displaced by 120° from each other. In India the phases are named R, Y and B (red, yellow, blue), and the normal phase sequence is RYB. Generation, transmission and distribution are almost entirely three-phase because:

- for the same power and losses, it needs less conductor material than single-phase;
- three-phase power is constant, not pulsating, so motors run smoothly;
- three-phase induction motors are self-starting;
- a three-phase machine gives more output than a single-phase machine of the same size.

Low-voltage distribution in India is 400 V line-to-line (230 V line-to-neutral), 50 Hz.

### Star (Y) connection

The three similar ends of the windings are joined at a common **neutral** point, and three lines are taken from the other ends. A fourth wire may be taken from the neutral.

- Line current = phase current: IL = Iph.
- Line voltage = √3 × phase voltage: VL = √3 Vph, and line voltages lead the corresponding phase voltages by 30°.

### Delta (Δ) connection

The windings are connected end to end to form a closed loop, and lines are taken from the three junctions. There is no neutral.

- Line voltage = phase voltage: VL = Vph.
- Line current = √3 × phase current: IL = √3 Iph.

### Power in a balanced three-phase system

Whether star or delta, for a balanced load:

**P = √3 VL IL cos φ** (W), **Q = √3 VL IL sin φ** (VAR), **S = √3 VL IL** (VA)

Here φ is the angle between phase voltage and phase current, that is, the load impedance angle.

| Quantity | Star | Delta |
|---|---|---|
| Line voltage | √3 Vph | Vph |
| Line current | Iph | √3 Iph |
| Neutral | Available | Not available |
| Power | √3 VL IL cos φ | √3 VL IL cos φ |

**Example:** Three identical impedances, each 8 + j6 Ω, are connected in star to a 400 V, 50 Hz three-phase supply. Find phase voltage, line current, power factor and total power.
**Solution:** Vph = 400/√3 = 230.9 V; Zph = √(8² + 6²) = 10 Ω; Iph = IL = 230.9/10 = 23.09 A; pf = 8/10 = 0.8 lagging; P = √3 × 400 × 23.09 × 0.8 = 12,800 W = 12.8 kW. Check: 3 × Iph² × R = 3 × 23.09² × 8 = 12.8 kW.

If the same impedances are connected in delta to the same supply, Vph = 400 V, Iph = 40 A, IL = 69.28 A and P = 3 × 40² × 8 = 38.4 kW, which is three times the star power. This is the principle behind the star-delta starter, which starts a motor in star to cut the starting current to one-third.

### Power measurement

- **Three-wattmeter method:** one wattmeter in each phase (current coil in the line, pressure coil between that line and the neutral). Total power = W1 + W2 + W3. It suits four-wire systems, balanced or unbalanced.
- **Two-wattmeter method:** the current coils are in any two lines, and each pressure coil is connected between its own line and the third line. Total power = W1 + W2 for any three-wire load, balanced or not, star or delta (this follows from Blondel's theorem).

For a balanced load with lagging power factor:
W1 = VL IL cos(30° − φ) and W2 = VL IL cos(30° + φ)

so **tan φ = √3 (W1 − W2)/(W1 + W2)**.

| Power factor | Wattmeter readings |
|---|---|
| 1 (φ = 0°) | W1 = W2 |
| 0.5 (φ = 60°) | One wattmeter reads zero |
| Below 0.5 | One reads negative (reverse its pressure coil and subtract) |
| 0 (φ = 90°) | W1 = −W2, total zero |

**Key points to remember**
- Phases are 120° apart; Indian sequence RYB; 400 V line, 230 V phase.
- Star: VL = √3 Vph, IL = Iph. Delta: VL = Vph, IL = √3 Iph.
- P = √3 VL IL cos φ for any balanced load.
- Same impedances take three times more power in delta than in star.
- Two-wattmeter method: P = W1 + W2; tan φ = √3(W1 − W2)/(W1 + W2).

### Exam questions

#### Q1 (2 marks): State the relation between line and phase values of voltage and current in a star connection.
In a balanced star connection, the line current equals the phase current (IL = Iph), because each line is in series with one phase winding. The line voltage is √3 times the phase voltage (VL = √3 Vph) and leads the corresponding phase voltage by 30°.

#### Q2 (2 marks): Give any four advantages of three-phase supply over single-phase supply.
(1) For the same power, distance and losses, a three-phase line needs less copper. (2) Three-phase power is constant, so machines run without vibration. (3) Three-phase induction motors are self-starting. (4) A three-phase machine of a given frame size gives a higher output and better efficiency than a single-phase one.

#### Q3 (5 marks): Derive the relation between line and phase quantities in a balanced delta connection and the expression for total power.
**Connection:** The three phase windings are connected end to end in a closed loop, and the three lines are taken from the junctions. Each phase winding lies directly between two lines.

**Voltage:** Since each phase is connected directly across two lines, **VL = Vph**.

**Current:** At each junction, KCL gives the line current as the phasor difference of the two phase currents meeting there. For example, the R line current IR = IRY − IBR. The two phase currents are equal in magnitude (Iph) and 120° apart. Reversing one of them makes the angle between them 60°, so the resultant is
IL = 2 Iph cos 30° = 2 Iph × (√3/2) = **√3 Iph**
and the line current lags the corresponding phase current by 30°.

**Power:** Power per phase = Vph Iph cos φ, where φ is the angle between phase voltage and phase current.
Total power P = 3 Vph Iph cos φ = 3 × VL × (IL/√3) × cos φ = **√3 VL IL cos φ**.

**Example:** A balanced delta load of 8 + j6 Ω per phase on 400 V: Iph = 400/10 = 40 A, IL = √3 × 40 = 69.28 A, P = √3 × 400 × 69.28 × 0.8 = 38.4 kW.

#### Q4 (5 marks): Two wattmeters measuring power in a balanced three-phase load read 5 kW and 2 kW. Find the total power, power factor and reactive power.
**Method:** In the two-wattmeter method, total power = W1 + W2, and for a balanced load tan φ = √3 (W1 − W2)/(W1 + W2).

**Total power:**
P = W1 + W2 = 5 + 2 = **7 kW**

**Phase angle:**
tan φ = √3 × (5 − 2)/(5 + 2) = 1.732 × 3/7 = 0.7423
φ = tan⁻¹(0.7423) = **36.6°**

**Power factor:**
cos φ = cos 36.6° = **0.803** (lagging, assuming an inductive load, since the higher reading is taken as W1)

**Reactive power:**
Q = √3 (W1 − W2) = 1.732 × 3 = **5.196 kVAR**
Check: tan φ = Q/P = 5.196/7 = 0.742.

**Apparent power:**
S = √(7² + 5.196²) = 8.72 kVA, and P/S = 7/8.72 = 0.803, which agrees.

**Note:** Both readings are positive, so the power factor is above 0.5, as the table of readings predicts.

#### Q5 (10 marks): Three identical coils, each of resistance 8 Ω and inductive reactance 6 Ω, are connected (a) in star and (b) in delta across a 400 V, 50 Hz, three-phase supply. Calculate phase current, line current, power factor, active power, reactive power and apparent power in each case, and compare.
**Introduction:** For a balanced load, it is enough to solve one phase and multiply by three. Star and delta differ only in the voltage each phase receives.

**Common data:** Zph = √(R² + XL²) = √(8² + 6²) = 10 Ω; pf = cos φ = R/Z = 8/10 = 0.8 lagging; sin φ = 6/10 = 0.6.

**(a) Star connection**
- Phase voltage: Vph = VL/√3 = 400/1.732 = 230.9 V
- Phase current: Iph = 230.9/10 = **23.09 A**
- Line current: IL = Iph = **23.09 A**
- Active power: P = √3 VL IL cos φ = 1.732 × 400 × 23.09 × 0.8 = **12.8 kW**
- Reactive power: Q = √3 VL IL sin φ = 1.732 × 400 × 23.09 × 0.6 = **9.6 kVAR**
- Apparent power: S = √3 VL IL = **16.0 kVA**
- Check: P = 3 Iph² R = 3 × 533.3 × 8 = 12,800 W.

**(b) Delta connection**
- Phase voltage: Vph = VL = 400 V
- Phase current: Iph = 400/10 = **40 A**
- Line current: IL = √3 × 40 = **69.28 A**
- Active power: P = 1.732 × 400 × 69.28 × 0.8 = **38.4 kW**
- Reactive power: Q = 1.732 × 400 × 69.28 × 0.6 = **28.8 kVAR**
- Apparent power: S = **48.0 kVA**
- Check: P = 3 × 40² × 8 = 38,400 W.

**Comparison**

| Quantity | Star | Delta | Ratio Δ/Y |
|---|---|---|---|
| Phase voltage | 230.9 V | 400 V | √3 |
| Phase current | 23.09 A | 40 A | √3 |
| Line current | 23.09 A | 69.28 A | 3 |
| Power factor | 0.8 lag | 0.8 lag | 1 |
| Active power | 12.8 kW | 38.4 kW | 3 |

**Conclusion:** The power factor depends only on the load impedance and is the same in both cases. Shifting the same load from star to delta raises the phase voltage by √3, the phase current by √3, and the line current and power by three times. This is why a star-delta starter, which starts a motor in star and then switches to delta, cuts the starting line current to one-third.

### Quiz

Q: In a balanced star system with line voltage 400 V, the phase voltage is about
A) 400 V
B) 693 V
C) 231 V
D) 133 V
ANS: C
EXP: Vph = VL/√3 = 400/1.732 ≈ 231 V.

Q: In a delta connection, line current is
A) equal to phase current
B) √3 times phase current
C) 3 times phase current
D) phase current divided by √3
ANS: B
EXP: Each line current is the phasor difference of two phase currents 120° apart, giving √3 Iph.

Q: The phase displacement between the voltages of a three-phase supply is
A) 120°
B) 90°
C) 60°
D) 180°
ANS: A
EXP: A three-phase supply has three voltages displaced by 360°/3 = 120°.

Q: In the two-wattmeter method, one wattmeter reads zero when the power factor is
A) unity
B) 0.8
C) zero
D) 0.5
ANS: D
EXP: W2 = VL IL cos(30° + φ) becomes zero when φ = 60°, that is, pf = 0.5.

Q: Total power in a balanced three-phase load is given by
A) 3 VL IL cos φ
B) VL IL cos φ
C) √3 VL IL cos φ
D) √3 VL IL sin φ
ANS: C
EXP: P = 3 Vph Iph cos φ = √3 VL IL cos φ for both star and delta.

Q: The same three impedances are reconnected from star to delta on the same supply. The power drawn becomes
A) three times
B) one-third
C) √3 times
D) unchanged
ANS: A
EXP: Phase voltage rises by √3, so phase current also rises by √3 and power per phase (Iph² × R) rises three times.

## Unit 4: Single-phase Transformers

### Principle and construction

A **transformer** is a static device that transfers electrical energy from one circuit to another by mutual induction, without change of frequency, usually changing the voltage level. When an alternating voltage is applied to the **primary** winding, it sets up an alternating flux in the core. This flux links the **secondary** winding and induces an EMF in it (Faraday's law). A transformer cannot work on steady DC, because a constant flux induces no EMF.

**Main parts:**
- **Core:** made of thin laminations of cold-rolled grain-oriented (CRGO) silicon steel, about 0.35 to 0.5 mm thick, insulated from each other to reduce eddy current loss.
- **Windings:** copper or aluminium; the high-voltage (HV) and low-voltage (LV) windings.
- **Tank, transformer oil and conservator** in larger units, for insulation and cooling.

| Feature | Core type | Shell type |
|---|---|---|
| Winding position | Windings surround the core limbs | Core surrounds the windings |
| Magnetic path | Single | Two parallel paths (divided flux) |
| Typical use | High voltage | Low voltage, high current |

### EMF equation

Let the flux be φ = Φm sin ωt. The flux changes from +Φm to −Φm in half a cycle, that is, 2Φm in 1/(2f) seconds.

- Average rate of change = 2Φm × 2f = 4fΦm, so average EMF per turn = 4fΦm.
- RMS EMF per turn = form factor × average = 1.11 × 4fΦm = 4.44 fΦm.
- **E1 = 4.44 f N1 Φm** and **E2 = 4.44 f N2 Φm**.

Hence E2/E1 = N2/N1 = **K**, the transformation ratio. For an ideal transformer, V2/V1 = N2/N1 = I1/I2. If K > 1 it is a step-up transformer; if K < 1 it is step-down.

**Example:** A 25 kVA, 2200/220 V, 50 Hz transformer has 500 primary turns. Find the maximum core flux, secondary turns and full-load currents.
**Solution:** Φm = 2200/(4.44 × 50 × 500) = 0.0198 Wb; N2 = 500 × 220/2200 = 50 turns; I1 = 25,000/2200 = 11.36 A; I2 = 25,000/220 = 113.6 A.

### Losses

- **Iron (core) loss Pi:** made up of **hysteresis loss** (proportional to f Bm^1.6 by Steinmetz's relation, reduced by using silicon steel) and **eddy current loss** (proportional to f² Bm² t², reduced by laminations). It depends on voltage and frequency, not on load, so it is constant.
- **Copper loss Pcu:** I1²R1 + I2²R2 in the windings. It varies with the square of the load. At a fraction x of full load, Pcu = x² × Pcu,FL.

Iron loss is measured by the **open-circuit test** (rated voltage on the LV side, HV open). Full-load copper loss is measured by the **short-circuit test** (LV side shorted, reduced voltage on the HV side until rated current flows).

### Efficiency

η = output/(output + losses) = x S cos φ / (x S cos φ + Pi + x² Pcu,FL)

where S is the rated kVA. **Efficiency is maximum when copper loss equals iron loss**, at the load fraction x = √(Pi/Pcu,FL). Transformers have very high efficiency (often 95 to 99%) because they have no moving parts.

**All-day efficiency** (energy output over 24 hours divided by energy input) is used for distribution transformers, which stay energised all day but are lightly loaded at night.

### Voltage regulation

**Voltage regulation** is the change in secondary terminal voltage from no load to full load, expressed as a percentage of the no-load voltage:

% regulation = (E2 − V2)/E2 × 100

An approximate formula is % regulation ≈ (εr cos φ ± εx sin φ), where εr and εx are the percentage resistance and reactance drops; use + for lagging and − for leading power factor. Regulation can be negative at leading power factor, meaning the voltage rises on load. A good transformer has a small regulation.

**Key points to remember**
- Works on mutual induction; does not work on DC; frequency unchanged.
- E = 4.44 f N Φm; V2/V1 = N2/N1 = I1/I2.
- Iron loss is constant (OC test); copper loss ∝ (load)² (SC test).
- Maximum efficiency when Pcu = Pi, at x = √(Pi/Pcu,FL).
- Regulation ≈ εr cos φ + εx sin φ (lagging); may be negative at leading pf.

### Exam questions

#### Q1 (2 marks): Why is the core of a transformer laminated?
The core is built from thin, insulated laminations of silicon steel so that eddy currents are confined to each thin sheet. Since eddy current loss is proportional to the square of the lamination thickness, laminating the core greatly reduces this loss and the heating it causes.

#### Q2 (2 marks): Why is the transformer rating expressed in kVA and not in kW?
Transformer losses depend on current (copper loss) and voltage (iron loss), not on the power factor of the load. Since the manufacturer does not know what power factor the load will have, the rating is given in volt-amperes, that is, kVA, which fixes the safe current and voltage.

#### Q3 (5 marks): Derive the EMF equation of a transformer.
**Assumption:** The flux in the core is sinusoidal: φ = Φm sin 2πft, where Φm is the maximum flux and f is the supply frequency.

**Average EMF per turn:**
- In one quarter cycle (time 1/(4f)), the flux rises from 0 to Φm.
- Average rate of change of flux = Φm ÷ (1/(4f)) = 4fΦm webers per second.
- By Faraday's law, the average EMF induced per turn = 4fΦm volts.

**RMS EMF per turn:**
- For a sine wave, form factor = RMS/average = 1.11.
- RMS EMF per turn = 1.11 × 4fΦm = 4.44 fΦm volts.

**Winding EMFs:**
- Primary with N1 turns: **E1 = 4.44 f N1 Φm** volts.
- Secondary with N2 turns: **E2 = 4.44 f N2 Φm** volts.

**Transformation ratio:** Dividing, E2/E1 = N2/N1 = K.

Writing Φm = Bm × A, the equation can also be written E = 4.44 f N Bm A, where Bm is the maximum flux density and A is the net core area.

**Example:** With 500 turns on 2200 V, 50 Hz, Φm = 2200/(4.44 × 50 × 500) = 0.0198 Wb.

#### Q4 (5 marks): Explain the losses in a transformer and how each is reduced.
A transformer has no moving parts, so it has no friction or windage losses. Its losses are of two kinds.

**1. Iron (core) loss** – occurs in the core due to the alternating flux.
- **Hysteresis loss:** energy lost in repeatedly reversing the magnetism of the core. It is proportional to f Bm^1.6 (Steinmetz). Reduced by using silicon steel (CRGO), which has a narrow hysteresis loop.
- **Eddy current loss:** circulating currents induced in the core itself. It is proportional to f² Bm² t², where t is the lamination thickness. Reduced by building the core from thin insulated laminations.
- Iron loss is practically constant from no load to full load, since flux depends on supply voltage and frequency. It is found by the open-circuit test.

**2. Copper loss** – the I²R loss in the primary and secondary windings.
- Pcu = I1²R1 + I2²R2; it varies as the square of the load current.
- Reduced by using conductors of adequate cross-section and good conductivity.
- Full-load copper loss is found by the short-circuit test.

**Summary:** iron loss is constant, copper loss is variable, and maximum efficiency occurs at the load where the two are equal.

#### Q5 (10 marks): A 25 kVA single-phase transformer has an iron loss of 300 W and a full-load copper loss of 500 W. Find its efficiency at (a) full load, 0.8 pf, (b) half load, 0.8 pf, and (c) the load in kVA at which efficiency is maximum, with the maximum efficiency at 0.8 pf. Also find the regulation at 0.8 pf lagging and leading if the percentage resistance and reactance drops are 2% and 4%.
**Introduction:** Efficiency η = output/(output + iron loss + copper loss). Iron loss is constant; copper loss at a fraction x of full load is x² × full-load copper loss.

**Data:** S = 25 kVA, Pi = 300 W, Pcu,FL = 500 W, cos φ = 0.8.

**(a) Full load (x = 1)**
- Output = 25,000 × 0.8 = 20,000 W
- Losses = 300 + 500 = 800 W
- η = 20,000/20,800 = **96.15%**

**(b) Half load (x = 0.5)**
- Output = 0.5 × 20,000 = 10,000 W
- Copper loss = 0.5² × 500 = 125 W
- Losses = 300 + 125 = 425 W
- η = 10,000/10,425 = **95.92%**

**(c) Maximum efficiency**
- Condition: copper loss = iron loss, so x² × 500 = 300.
- x = √(300/500) = 0.7746
- Load = 0.7746 × 25 = **19.36 kVA**
- Output = 0.7746 × 20,000 = 15,492 W
- Losses = 300 + 300 = 600 W
- ηmax = 15,492/16,092 = **96.27%**

**Summary table**

| Load | Output (W) | Losses (W) | Efficiency |
|---|---|---|---|
| Full | 20,000 | 800 | 96.15% |
| 77.5% (19.36 kVA) | 15,492 | 600 | 96.27% |
| Half | 10,000 | 425 | 95.92% |

**(d) Voltage regulation** with εr = 2%, εx = 4%, cos φ = 0.8, sin φ = 0.6:
- Lagging: εr cos φ + εx sin φ = 2 × 0.8 + 4 × 0.6 = 1.6 + 2.4 = **4.0%**
- Leading: εr cos φ − εx sin φ = 1.6 − 2.4 = **−0.8%** (the terminal voltage rises on load)

**Conclusion:** The transformer is most efficient (96.27%) at about 77.5% of full load, where copper loss equals iron loss. Regulation is 4% at 0.8 lagging and −0.8% at 0.8 leading.

### Quiz

Q: A transformer works on the principle of
A) self induction
B) electrostatic induction
C) mutual induction
D) the motor effect
ANS: C
EXP: The flux set up by the primary links the secondary and induces an EMF in it.

Q: The EMF equation of a transformer is
A) E = 4.44 f N Φm
B) E = 2.22 f N Φm
C) E = 1.11 f N Φm
D) E = 4.44 N Φm/f
ANS: A
EXP: RMS EMF per turn = 1.11 × 4fΦm = 4.44 fΦm.

Q: Iron loss in a transformer is found by the
A) short-circuit test
B) load test
C) polarity test
D) open-circuit test
ANS: D
EXP: At no load the copper loss is negligible, so the input power is almost entirely iron loss.

Q: A transformer has its maximum efficiency when
A) copper loss is zero
B) copper loss equals iron loss
C) iron loss is twice copper loss
D) it runs at no load
ANS: B
EXP: Setting dη/dx = 0 gives x²Pcu,FL = Pi.

Q: A 230/23 V transformer draws 2 A on the primary side. The secondary current is about
A) 0.2 A
B) 2 A
C) 46 A
D) 20 A
ANS: D
EXP: I2 = I1 × V1/V2 = 2 × 10 = 20 A for an ideal transformer.

Q: Voltage regulation of a transformer can be negative when the load power factor is
A) leading
B) lagging
C) unity
D) zero lagging
ANS: A
EXP: With a leading pf, εr cos φ − εx sin φ can be negative, so the voltage rises on load.

## Unit 5: Electrical Machines and Electrical Installations

### DC machines: construction

A DC machine works as a **generator** (mechanical to electrical energy, by Faraday's law) or as a **motor** (electrical to mechanical energy, by the force on a current-carrying conductor in a magnetic field, F = BIl). Its main parts are:

- **Yoke:** outer frame; carries the flux and gives mechanical support.
- **Poles and field winding:** produce the main magnetic field.
- **Armature:** laminated, slotted core carrying the armature winding, which rotates.
- **Commutator and brushes:** the commutator converts the alternating EMF in the armature conductors into unidirectional (DC) voltage at the brushes; carbon brushes collect the current.

### EMF and torque equations

**Generated EMF:** E = PΦZN/(60A), where P = number of poles, Φ = flux per pole (Wb), Z = total armature conductors, N = speed (rpm) and A = number of parallel paths (A = P for lap winding, A = 2 for wave winding).

**Motor back EMF:** In a running motor, the armature also acts as a generator and produces a **back EMF** Eb that opposes the supply. V = Eb + Ia Ra. Mechanical power developed = Eb Ia, and torque T = 9.55 Eb Ia/N N·m. Since Eb is zero at standstill, the starting current V/Ra is very high, so a **starter** (such as a three-point starter) is used to add resistance during starting.

**Example:** A 4-pole, lap-wound DC generator has 480 conductors and a flux of 0.025 Wb per pole, running at 1000 rpm. Find the EMF. What would it be if wave-wound?
**Solution:** Lap: A = 4, E = 4 × 0.025 × 480 × 1000/(60 × 4) = 200 V. Wave: A = 2, E = 400 V.

### Types of DC machines

| Type | Field connection | Typical use (as motor) |
|---|---|---|
| Shunt | Field in parallel with armature | Nearly constant speed: lathes, fans, pumps |
| Series | Field in series with armature | High starting torque: traction, cranes, hoists |
| Compound | Both shunt and series fields | Presses, shears, rolling mills |
| Separately excited | Field from separate supply | Wide speed control |

A **DC series motor must never be started without load**, because its speed rises to dangerous values at no load.

### Three-phase induction motor

The induction motor is the most widely used motor in Indian industry and agriculture (for pumps, compressors and machine tools) because it is rugged, cheap and needs little maintenance.

- **Stator:** carries a three-phase winding. When fed from a three-phase supply, it produces a **rotating magnetic field** of constant magnitude running at **synchronous speed** Ns = 120f/P rpm.
- **Rotor:** either **squirrel cage** (copper or aluminium bars shorted by end rings; most common) or **slip ring/wound** (three-phase winding brought out through slip rings, allowing external resistance for high starting torque).
- **Working:** the rotating field cuts the rotor conductors and induces currents in them. By Lenz's law, the rotor turns in the direction of the field to reduce the relative speed.
- **Slip:** s = (Ns − N)/Ns. The rotor can never reach Ns, because then there would be no relative motion, no induced current and no torque. Typical full-load slip is 2 to 5%. Rotor current frequency = s f.

**Example:** A 4-pole, 50 Hz induction motor runs at 1440 rpm. Ns = 120 × 50/4 = 1500 rpm; s = (1500 − 1440)/1500 = 0.04 (4%); rotor frequency = 0.04 × 50 = 2 Hz.

A **single-phase induction motor** (ceiling fans, mixers, small pumps) produces a pulsating, not rotating, field and is **not self-starting**. An auxiliary winding with a capacitor creates a phase split to start it; this is why a fan with a failed capacitor hums but does not start.

### Electrical installations and safety

- **Fuse:** a thin wire that melts and opens the circuit when current exceeds a safe value. Rewirable (kit-kat) fuses are cheap but unreliable; **HRC fuses** are used for high fault currents.
- **MCB (miniature circuit breaker):** a switch that trips automatically on overload (thermal bimetal strip, time delayed) and short circuit (magnetic coil, instant). It can be reset. Curve types: B trips at 3–5 times rated current (lighting), C at 5–10 times (motors, ACs), D at 10–20 times (heavy inductive loads).
- **RCCB / ELCB:** detects the difference between phase and neutral currents (leakage to earth) and trips, usually at 30 mA for protection against electric shock.
- **Earthing:** connecting the metal body of equipment to the general mass of earth through a low-resistance path, so that a fault current flows to earth and operates the protective device instead of passing through a person. Common types are **plate earthing** and **pipe earthing**. The Indian code of practice for earthing is IS 3043.
- **Safety practice:** switch off and isolate before work, use insulated tools and rubber mats, never bypass a fuse with thicker wire, use three-pin plugs for appliances with metal bodies, and keep switches in the phase wire, not the neutral.

**Key points to remember**
- Generator EMF E = PΦZN/(60A); A = P (lap), A = 2 (wave).
- Motor: V = Eb + IaRa; starter limits starting current; series motor never at no load.
- Ns = 120f/P; slip s = (Ns − N)/Ns; rotor frequency = s f.
- Single-phase induction motors need a capacitor or auxiliary winding to start.
- Fuse melts; MCB trips and resets; RCCB trips on 30 mA leakage; earthing protects people.

### Exam questions

#### Q1 (2 marks): What is slip in an induction motor? Why can the rotor never run at synchronous speed?
Slip is the difference between synchronous speed and rotor speed expressed as a fraction of synchronous speed: s = (Ns − N)/Ns. If the rotor ran at synchronous speed there would be no relative motion between the rotating field and the rotor conductors, so no EMF, no rotor current and no torque would be produced.

#### Q2 (2 marks): What is the purpose of earthing in an electrical installation?
Earthing connects the metal body of equipment to earth through a low-resistance path. If a live wire touches the body, the fault current flows to earth and blows the fuse or trips the MCB or RCCB, so the body does not stay at a dangerous voltage and a person touching it is protected from shock.

#### Q3 (5 marks): Explain the working principle of a three-phase induction motor. A 6-pole, 50 Hz motor runs with 3% slip; find its speed and rotor current frequency.
**Construction in brief:** The stator carries a three-phase distributed winding; the rotor is usually a squirrel cage of bars shorted by end rings.

**Working principle:**
1. When the stator winding is connected to a three-phase supply, the three currents, 120° apart in time, flowing in windings 120° apart in space, produce a **rotating magnetic field** of constant magnitude.
2. This field rotates at synchronous speed Ns = 120f/P.
3. The field cuts the stationary rotor conductors and induces an EMF in them (Faraday's law). Since the rotor circuit is closed, currents flow.
4. The current-carrying rotor conductors in the magnetic field experience a force, producing torque.
5. By Lenz's law, the rotor turns in the same direction as the field, trying to reduce the relative speed. It settles at a speed slightly below Ns; the difference is the slip.

**Numerical:**
- Ns = 120 × 50/6 = **1000 rpm**
- N = Ns(1 − s) = 1000 × (1 − 0.03) = **970 rpm**
- Rotor current frequency fr = s f = 0.03 × 50 = **1.5 Hz**

**Conclusion:** The motor is self-starting and runs at almost constant speed, which makes it the workhorse of industry.

#### Q4 (5 marks): Compare a fuse and an MCB.
**Fuse:** a short piece of wire of low melting point placed in series with the circuit. When the current exceeds its rating, the wire heats up and melts, opening the circuit.

**MCB:** an electromechanical switch that opens automatically. A bimetal strip bends under sustained overload and trips the switch after a time delay; a magnetic coil trips it instantly on a short circuit.

| Point | Fuse | MCB |
|---|---|---|
| Operation | Wire melts | Mechanism trips |
| After operation | Must be replaced or rewired | Reset by switching on |
| Accuracy | Rewirable fuse varies with wire used | Fixed tripping curve (B, C, D) |
| Speed on short circuit | HRC fuse is very fast | Fast (magnetic trip) |
| Overload protection | Limited | Good (thermal trip) |
| Also used as a switch | No | Yes |
| Cost | Low | Higher |
| Safety | Risk of wrong wire being used | Tamper-resistant, safer |

**Conclusion:** MCBs have largely replaced rewirable fuses in Indian homes because they are reusable, reliable and also act as switches. HRC fuses are still used where very large fault currents must be interrupted.

#### Q5 (10 marks): Explain the construction and working of a DC motor with the significance of back EMF. A 220 V DC shunt motor has an armature resistance of 0.5 Ω and takes an armature current of 20 A at 1000 rpm. Find the back EMF, mechanical power developed and torque. If the armature current rises to 40 A with the same flux, find the new speed.
**Introduction:** A DC motor converts electrical energy into mechanical energy. It is used where good speed control or high starting torque is needed.

**Construction:**
- **Yoke:** outer cast-iron or steel frame; carries flux and protects the machine.
- **Poles and field winding:** pole cores with field coils produce the main flux.
- **Armature:** laminated, slotted cylindrical core with the armature winding, mounted on the shaft.
- **Commutator:** copper segments insulated by mica; reverses the current in each armature conductor as it passes from one pole to the next, so torque stays in one direction.
- **Brushes:** carbon brushes pressing on the commutator carry current into the armature.

**Working principle:** A current-carrying conductor placed in a magnetic field experiences a force F = BIl, whose direction is given by Fleming's left-hand rule. The forces on the armature conductors under the poles together produce a torque that rotates the armature.

**Back EMF:** As the armature rotates, its conductors cut the field flux, so an EMF is induced in them. By Lenz's law it opposes the applied voltage, so it is called **back EMF** Eb = PΦZN/(60A).

**Significance:**
1. V = Eb + IaRa, so Ia = (V − Eb)/Ra; the motor draws only the current the load needs.
2. When load increases, speed falls slightly, Eb falls, and Ia rises to give more torque: the motor regulates itself.
3. At start, Eb = 0, so the current V/Ra is dangerous; a starter is used.
4. Eb Ia is the electrical power converted into mechanical power.

**Numerical:**
- Back EMF: Eb1 = V − IaRa = 220 − 20 × 0.5 = **210 V**
- Mechanical power developed: Pm = Eb Ia = 210 × 20 = **4200 W**
- Torque: T = Pm/ω = 4200/(2π × 1000/60) = 4200/104.72 = **40.1 N·m**
- New back EMF at Ia = 40 A: Eb2 = 220 − 40 × 0.5 = 200 V
- With constant flux, N ∝ Eb, so N2 = N1 × Eb2/Eb1 = 1000 × 200/210 = **952 rpm**

**Conclusion:** Doubling the load current lowers the speed only from 1000 to 952 rpm (about 4.8%), which shows that a shunt motor is a nearly constant-speed motor. Back EMF is what makes the motor self-regulating.

### Quiz

Q: Synchronous speed of a 4-pole, 50 Hz induction motor is
A) 3000 rpm
B) 1000 rpm
C) 750 rpm
D) 1500 rpm
ANS: D
EXP: Ns = 120f/P = 120 × 50/4 = 1500 rpm.

Q: In a DC machine, the part that converts alternating EMF in the armature into DC at the terminals is the
A) yoke
B) commutator
C) field winding
D) brush spring
ANS: B
EXP: The commutator reverses the connections of each coil at the right moment, giving a unidirectional output.

Q: A DC series motor should never be started without load because
A) its speed becomes dangerously high
B) it will not start
C) it draws no current
D) its field winding burns out at once
ANS: A
EXP: At no load the series field current is small, flux is low and speed rises excessively.

Q: An RCCB used for protection against shock in homes usually trips at a leakage current of
A) 3 A
B) 300 mA
C) 30 mA
D) 3 mA
ANS: C
EXP: A 30 mA rating is the usual sensitivity for protecting people against electric shock.

Q: A 220 V DC motor with armature resistance 1 Ω draws 10 A. Its back EMF is
A) 230 V
B) 220 V
C) 200 V
D) 210 V
ANS: D
EXP: Eb = V − IaRa = 220 − 10 × 1 = 210 V.

Q: A ceiling fan hums but does not start. The most likely faulty part is the
A) capacitor
B) blade
C) regulator knob
D) ceiling rod
ANS: A
EXP: A single-phase induction motor needs its capacitor to create a starting phase split; without it there is no starting torque.
