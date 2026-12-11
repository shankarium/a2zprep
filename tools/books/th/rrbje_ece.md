# RRB JE Electronics Engineering: Core Concepts

These notes are for candidates preparing for the Technical Abilities paper (Electronics and allied branches) of RRB Junior Engineer CBT 2, at diploma and JE level. They cover electronic components and materials, semiconductor devices and circuits, digital electronics, op-amps and the 555 timer, the 8085 microprocessor and 8051 microcontroller, electronic measurements, network theory with signals and systems, communication systems, and finally data communication, power electronics and consumer electronics. Each section ends with the most common traps.

## RRB JE Electronics: Electronic Components and Materials

### Resistors and the colour code

- Fixed resistors: carbon composition (cheap, noisy), carbon film, metal film (low noise, close tolerance), wire-wound (high power, but inductive, so avoided at high frequency).
- Variable: **potentiometer** (three terminals, voltage divider), **rheostat** (two terminals, controls current), preset.
- Special: **thermistor** (NTC resistance falls with temperature, PTC rises), **LDR** (cadmium sulphide; resistance falls as light increases), **varistor or MOV** (surge protection).
- Colour digits: black 0, brown 1, red 2, orange 3, yellow 4, green 5, blue 6, violet 7, grey 8, white 9. Mnemonic: "BB ROY of Great Britain had a Very Good Wife".
- Tolerance bands: brown ±1%, red ±2%, gold ±5%, silver ±10%, no band ±20%. Gold as a multiplier means × 0.1, silver × 0.01.
- Four-band reading: digit, digit, multiplier, tolerance.

Worked example: yellow, violet, red, gold = 47 × 100 = 4.7 kΩ ±5%, so the true value lies between 4465 Ω and 4935 Ω.

### Capacitors and inductors

- Ceramic and mica (small values, RF), paper and plastic film, **electrolytic** (aluminium oxide dielectric, large values, **polarised**), tantalum (polarised, compact), variable gang capacitors (radio tuning).
- Three-digit code in picofarads: first two digits significant, third is the number of zeros. 104 = 100,000 pF = 0.1 µF; 472 = 4.7 nF.
- C = ε₀εr A/d with ε₀ = 8.854 × 10⁻¹² F/m. Energy ½CV². X_C = 1/(2πfC).
- Inductors: air core (RF), laminated iron (power and audio), **ferrite** core (high frequency, because ferrites have high resistivity and low eddy loss). X_L = 2πfL, energy ½LI².

### Energy bands and semiconductors

| Material | Energy gap | Example |
|---|---|---|
| Conductor | Zero (bands overlap) | Copper |
| Semiconductor | About 1 eV | Si 1.12 eV, Ge about 0.67 eV, GaAs about 1.43 eV at 300 K |
| Insulator | Above about 5 eV | Diamond about 5.5 eV |

- **Intrinsic** semiconductor: n = p = ni. At 300 K, ni ≈ 1.5 × 10¹⁰ per cm³ (Si) and 2.5 × 10¹³ per cm³ (Ge).
- **n-type**: pentavalent donors (P, As, Sb), electrons are majority carriers. **p-type**: trivalent acceptors (B, Al, Ga, In), holes are majority carriers. A doped crystal stays electrically neutral.
- **Mass action law**: np = ni². **Conductivity** σ = q(nµn + pµp). Electron mobility exceeds hole mobility (Si: about 1350 and 480 cm²/V·s).
- Semiconductors have a **negative temperature coefficient** of resistance.
- **Drift current** comes from an electric field, **diffusion current** from a concentration gradient. Einstein relation: D/µ = V_T = kT/q ≈ 26 mV at 300 K.
- **Hall effect**: a transverse voltage appears across a current-carrying sample in a magnetic field. |R_H| = 1/(nq); negative for n-type, positive for p-type. Used to find carrier type, concentration and mobility.
- **Piezoelectric** materials (quartz, PZT) give a voltage under stress; quartz sets oscillator frequency. **Superconductors** have zero resistance below a critical temperature and expel flux (Meissner effect).

Worked example: Si doped with 10¹⁶ donors per cm³ has n ≈ 10¹⁶ and p = (1.5 × 10¹⁰)²/10¹⁶ = 2.25 × 10⁴ per cm³.

### Common traps

- The third band is a multiplier, not a third digit.
- Doping does not give a semiconductor a net charge.
- Electrolytic and tantalum capacitors are polarised; ceramic and mica are not.

## RRB JE Electronics: Semiconductor Diodes, BJTs and FETs

### PN junction

- The **depletion layer** holds fixed ions and a **barrier potential** of about 0.7 V (Si) or 0.3 V (Ge). Forward bias narrows it; reverse bias widens it.
- **Diode equation**: I = Is(e^(V/ηV_T) − 1), with η ≈ 1 for Ge and about 2 for Si in the classic form.
- Reverse saturation current roughly **doubles every 10°C**. Barrier potential falls by about 2 to 2.5 mV/°C.
- **Transition capacitance** dominates in reverse bias, **diffusion capacitance** in forward bias.
- **Zener breakdown**: heavy doping, field emission, below about 5 V, negative temperature coefficient. **Avalanche breakdown**: light doping, impact ionisation, above about 6 V, positive temperature coefficient.

### Special diodes

| Diode | Bias | Feature or use |
|---|---|---|
| Zener | Reverse | Voltage regulation |
| LED | Forward | Direct band-gap materials: GaAs (infrared), GaAsP (red, yellow), GaP (green), GaN (blue) |
| Photodiode | Reverse | Current rises with light |
| Solar cell | None | Photovoltaic generation |
| Varactor | Reverse | Voltage-variable capacitance; tuning |
| Schottky | Forward | Metal-semiconductor, drop about 0.2 to 0.3 V, very fast |
| Tunnel | Forward | Very heavy doping, negative resistance; microwave oscillators |

- Silicon has an indirect band gap, so it is not used for LEDs.
- A **clipper** cuts off part of a waveform; a **clamper** (diode with capacitor) shifts its DC level.

### Zener regulator

- Is = (Vin − Vz)/Rs and Iz = Is − I_L. Zener dissipation = Vz × Iz.

Worked example: Vin = 15 V, Vz = 10 V, Rs = 100 Ω, R_L = 1 kΩ. Is = 50 mA, I_L = 10 mA, Iz = 40 mA, dissipation 0.4 W.

### BJT

- **Emitter** heavily doped, **base** thin and lightly doped, **collector** moderately doped and largest. A current-controlled bipolar device.
- I_E = I_B + I_C; α = I_C/I_E; β = I_C/I_B; β = α/(1 − α); α = β/(1 + β); I_CEO = (1 + β)I_CBO.
- Regions: **active** (EB forward, CB reverse; amplifier), **saturation** (both forward; ON switch), **cut-off** (both reverse; OFF switch).

| Property | Common base | Common emitter | Common collector |
|---|---|---|---|
| Input impedance | Very low | Medium | Very high |
| Output impedance | Very high | Medium | Very low |
| Current gain | α (below 1) | β | 1 + β |
| Voltage gain | High | High | About 1 |
| Phase shift | 0° | 180° | 0° |

- Common emitter gives the highest power gain; common collector (**emitter follower**) is a buffer.
- **Biasing**: fixed bias is least stable (S = 1 + β); **voltage divider bias** with an emitter resistor is the most stable. Stability factor S = ΔI_C/ΔI_CBO, ideally 1.
- **Thermal runaway**: heat raises leakage, which raises I_C and heat further.

Worked examples: α = 0.98 gives β = 49. Voltage divider bias with Vcc = 12 V, R1 = 40 kΩ, R2 = 10 kΩ, R_E = 1 kΩ, R_C = 3 kΩ: V_B = 2.4 V, V_E = 1.7 V, I_C ≈ 1.7 mA, V_C = 12 − 5.1 = 6.9 V, V_CE = 5.2 V.

### FETs

- **Voltage-controlled**, **unipolar**, very high input impedance, low noise, no thermal runaway, but lower gain-bandwidth than a BJT.
- **JFET** (gate junction reverse biased): I_D = I_DSS(1 − V_GS/V_P)². g_m0 = 2I_DSS/|V_P|.
- **MOSFET**: gate insulated by SiO₂. **Depletion** type conducts at V_GS = 0; **enhancement** type needs V_GS above the threshold. Sensitive to static. **CMOS** pairs n and p channel devices and draws almost no static power.
- **UJT**: negative resistance, intrinsic stand-off ratio about 0.5 to 0.8; used in relaxation oscillators and SCR triggering. An **optocoupler** gives electrical isolation.

Worked example: I_DSS = 10 mA, V_P = −4 V, V_GS = −2 V: I_D = 10(0.5)² = 2.5 mA; g_m0 = 5 mS.

### Common traps

- The emitter follower's voltage gain is just under 1, not zero.
- Photodiodes work reverse biased; LEDs forward biased.
- Zener breakdown has a negative temperature coefficient, avalanche a positive one.

## RRB JE Electronics: Amplifiers, Feedback, Oscillators and Power Supplies

### Gain, bandwidth and coupling

- Voltage gain in dB = 20 log Av; power gain in dB = 10 log Ap. Gains of 10, 100 and 1000 are 20, 40 and 60 dB.
- **Bandwidth** lies between the two 3 dB (half-power, 0.707 voltage) frequencies.
- Cascaded stages: gains multiply (dB values add) and bandwidth narrows.
- **RC coupling** suits audio voltage amplifiers; **transformer coupling** gives impedance matching; **direct coupling** amplifies DC but drifts.
- **Darlington pair**: overall β ≈ β1β2, very high input impedance.

Worked example: stages with gains 20 and 50 give 1000, that is 60 dB.

### Power amplifiers

| Class | Conduction | Maximum efficiency | Remarks |
|---|---|---|---|
| A | 360° | 25% (resistive), 50% (transformer coupled) | Least distortion |
| B | 180° | 78.5% | Push-pull; crossover distortion |
| AB | 180° to 360° | Between A and B | Removes crossover distortion |
| C | Below 180° | Highest of A, B, C | Tuned RF amplifiers |

- Push-pull operation cancels even harmonics. Complementary symmetry (npn plus pnp) needs no centre-tapped transformer.

### Negative feedback

- Af = A/(1 + Aβ). If Aβ is much greater than 1, Af ≈ 1/β.
- It reduces gain, but increases bandwidth and gain stability and reduces distortion and noise. Gain × bandwidth stays roughly constant.
- **Voltage series** feedback raises input impedance and lowers output impedance (ideal voltage amplifier). **Current shunt** lowers input and raises output impedance (current amplifier). Series mixing raises input impedance; voltage sampling lowers output impedance.

Worked example: A = 1000, β = 0.01. Af = 1000/11 ≈ 90.9; a 20 kHz open-loop bandwidth becomes about 220 kHz.

### Oscillators and multivibrators

- **Barkhausen criterion**: |Aβ| = 1 and loop phase shift 0° or 360°.

| Oscillator | Frequency | Remarks |
|---|---|---|
| RC phase shift | 1/(2πRC√6) | Gain at least 29; audio |
| Wien bridge | 1/(2πRC) | Gain 3; audio, low distortion |
| Hartley | 1/(2π√(L_eq C)), L_eq = L1 + L2 + 2M | Tapped inductor; RF |
| Colpitts | 1/(2π√(L C_eq)), C_eq = C1C2/(C1 + C2) | Tapped capacitor; RF |
| Crystal | Set by quartz | Highest stability |

- **Astable** multivibrator has no stable state (square wave generator), **monostable** one (one-shot), **bistable** two (flip-flop). A **Schmitt trigger** is a comparator with hysteresis.

Worked example: Wien bridge with R = 10 kΩ, C = 10 nF: f = 1/(2π × 10⁻⁴) ≈ 1592 Hz.

### Power supplies

| Rectifier | DC output | Ripple factor | Max efficiency | PIV | Ripple frequency |
|---|---|---|---|---|---|
| Half-wave | Vm/π | 1.21 | 40.6% | Vm | 50 Hz |
| Centre-tap full-wave | 2Vm/π | 0.48 | 81.2% | 2Vm | 100 Hz |
| Bridge | 2Vm/π | 0.48 | 81.2% | Vm | 100 Hz |

- **Capacitor filter**: ripple ≈ 1/(4√3 fCR_L) for full-wave. A larger C or R_L gives less ripple. A **choke input** filter suits heavy currents; a **π filter** gives the least ripple.
- **Load regulation** (%) = (V_NL − V_FL)/V_FL × 100.
- IC regulators: **78xx** fixed positive (7805 gives +5 V), **79xx** fixed negative, **LM317** adjustable with Vout = 1.25(1 + R2/R1).
- An **SMPS** switches at high frequency, so it is smaller and more efficient than a linear supply but electrically noisier. An **online UPS** feeds the load through its inverter all the time; an offline UPS switches over on mains failure.

Worked example: LM317 with R1 = 240 Ω, R2 = 720 Ω gives 1.25 × 4 = 5 V. A half-wave rectifier with Vm = 20 V gives 6.37 V DC; a full-wave gives 12.73 V.

### Common traps

- Negative feedback lowers gain; positive feedback is for oscillators.
- Class B efficiency is 78.5%, class A (resistive load) only 25%.
- Bridge PIV is Vm; centre-tap PIV is 2Vm.

## RRB JE Electronics: Number Systems, Codes and Boolean Algebra

### Number systems and complements

- Bases: binary 2, octal 8, decimal 10, hexadecimal 16 (A to F = 10 to 15). Group binary digits in threes for octal and fours for hex.
- **1's complement** inverts bits; **2's complement** adds 1 to that. An n-bit 2's complement number ranges from −2^(n−1) to 2^(n−1) − 1 (8 bits: −128 to +127). Sign-magnitude and 1's complement have two zeros.

Worked examples: 45 = 101101₂ = 55₈ = 2D₁₆. −25 in 8 bits: 00011001 → 11100110 → 11100111 (E7H = 231 = 256 − 25).

### Codes

- **BCD (8421)**: 4 bits per decimal digit; 1010 to 1111 invalid. 59 = 0101 1001.
- **Excess-3** = BCD + 0011; self-complementing.
- **Gray code**: one bit changes between successive values; non-weighted; used in shaft encoders and K-maps. Binary to Gray: keep the MSB, then XOR adjacent bits. 1011 → 1110.
- **ASCII** is 7-bit ('A' = 65, 'a' = 97, '0' = 48); **EBCDIC** is 8-bit.
- **Parity** detects single-bit errors. **Hamming code** corrects them; parity bits p satisfy 2^p ≥ m + p + 1 (4 data bits need 3, giving Hamming (7,4)).

### Gates and Boolean laws

| Gate | Output 1 when |
|---|---|
| AND | All inputs 1 |
| OR | Any input 1 |
| NAND | Any input 0 |
| NOR | All inputs 0 |
| XOR (A'B + AB') | Odd number of 1s |
| XNOR | Inputs equal |

- **NAND and NOR are universal**. Using NAND only: NOT 1 gate, AND 2, OR 3, XOR 4, XNOR 5. Using NOR only: NOT 1, OR 2, AND 3, XNOR 4, XOR 5.
- Laws: A + AB = A; A(A + B) = A; A + A'B = A + B; A + BC = (A + B)(A + C); A + A = A; A + 1 = 1.
- **De Morgan**: (A + B)' = A'B' and (AB)' = A' + B'.
- **Consensus**: AB + A'C + BC = AB + A'C.
- n variables give 2^n truth-table rows and 2^(2^n) possible functions (16 for n = 2).

### K-maps

- Cells are in Gray order; group 1s in blocks of 1, 2, 4, 8, as large as possible, wrapping around edges. Don't-cares may be used as 1s. A group of 2^k cells removes k variables.

Worked example: F(A, B, C) = Σm(1, 3, 6, 7). Cells 001 and 011 give A'C; 110 and 111 give AB. F = A'C + AB.

### Common traps

- (A + B)' is A'B', not A' + B'.
- Gray and Excess-3 are not weighted codes.
- The 8-bit 2's complement range is −128 to +127.

## RRB JE Electronics: Combinational and Sequential Circuits, Logic Families and Converters

### Combinational circuits

- **Half adder**: S = A ⊕ B, C = AB. **Full adder**: S = A ⊕ B ⊕ Cin, Cout = AB + Cin(A ⊕ B); two half adders and an OR gate. **Half subtractor**: D = A ⊕ B, Borrow = A'B.
- **Carry look-ahead** adders are faster than ripple carry adders.
- **MUX**: 2^n inputs, n select lines; an 8:1 MUX realises any three-variable function. **Demux**: one input to 2^n outputs. **Decoder**: n to 2^n lines. **Encoder**: 2^n to n; a **priority encoder** codes the highest active input.
- Seven-segment displays are common anode (segment lights on 0) or common cathode (lights on 1).

### Flip-flops

| Type | Next state | Note |
|---|---|---|
| SR | Q+ = S + R'Q | S = R = 1 not allowed |
| JK | Q+ = JQ' + K'Q | J = K = 1 toggles |
| D | Q+ = D | Registers |
| T | Q+ = T ⊕ Q | Counters |

- **Race-around** in a level-triggered JK with J = K = 1 is removed by **master-slave** or edge triggering.
- Preset and clear are asynchronous. **Setup time** is before the clock edge, **hold time** after it.

### Counters and registers

- **Ripple** counters are simple but slow (delays add); **synchronous** counters clock all flip-flops together.
- Mod-N needs n flip-flops with 2^n ≥ N. Each ripple stage halves the frequency. **Ring counter**: n flip-flops, mod-n. **Johnson counter**: n flip-flops, mod-2n. A **decade counter** needs 4 flip-flops.
- Shift registers: SISO, SIPO, PISO, PIPO. One left shift multiplies by 2.

Worked example: a 4-bit ripple counter on a 16 kHz clock gives 1 kHz at its last output. A mod-12 counter needs 4 flip-flops; a 5-stage Johnson counter has 10 states.

### Logic families

| Family | Speed | Power | Notes |
|---|---|---|---|
| TTL (74 series) | About 10 ns per gate | About 10 mW per gate | 5 V supply, fan-out 10 |
| ECL | Fastest (non-saturating) | Highest | Negative supply |
| CMOS | Moderate | Lowest static power | Best noise margin, large fan-out |

- TTL levels: V_IL max 0.8 V, V_IH min 2.0 V, V_OL max 0.4 V, V_OH min 2.4 V; noise margin 0.4 V.
- A floating TTL input acts as logic 1; CMOS inputs must never float.
- **Open-collector** outputs allow wired-AND; **tristate** outputs allow bus sharing.
- Figure of merit: speed-power product (lower is better).

### DAC and ADC

- **R-2R ladder** DAC needs only two resistor values; the **weighted resistor** DAC needs a wide range.
- DAC step size = full-scale/(2^n − 1).

| ADC | Speed | Note |
|---|---|---|
| Flash | Fastest | 2^n − 1 comparators |
| Successive approximation | Fast | n clocks per conversion |
| Counter ramp | Slow | Up to 2^n clocks |
| Dual slope | Slowest | Best noise rejection; digital multimeters |

Worked example: an 8-bit DAC with 10.2 V full scale has a step of 10.2/255 = 0.04 V; input 128 gives 5.12 V. An 8-bit flash ADC needs 255 comparators.

### Memories

- **SRAM** (flip-flops, fast, cache, no refresh) and **DRAM** (capacitors, dense, needs refresh) are volatile.
- ROM types: mask ROM, **PROM** (one-time), **EPROM** (UV erasable), **EEPROM** (electrically erasable byte-wise), **flash** (block-wise).
- n address lines select 2^n locations: 2K × 8 needs 11 address and 8 data lines; 64 KB needs 16 address lines.

### Common traps

- Ring counter mod-n, Johnson counter mod-2n.
- Flash ADC needs 2^n − 1 comparators, not 2^n.
- DRAM needs refreshing; SRAM does not.

## RRB JE Electronics: Operational Amplifiers and the 555 Timer

### Op-amp characteristics

| Parameter | Ideal | Typical 741 |
|---|---|---|
| Open-loop gain | Infinite | About 2 × 10⁵ |
| Input impedance | Infinite | About 2 MΩ |
| Output impedance | Zero | About 75 Ω |
| Unity-gain bandwidth | Infinite | About 1 MHz |
| CMRR | Infinite | About 90 dB |
| Slew rate | Infinite | 0.5 V/µs |

- 741 pins: 2 inverting input, 3 non-inverting input, 6 output, 7 +V, 4 −V, 1 and 5 offset null.
- **Virtual short**: with negative feedback, the inputs are at practically the same voltage and draw no current.
- **CMRR** = Ad/Acm (in dB, 20 log). **Slew rate** must be at least 2πfVm for an undistorted sine output.
- Closed-loop bandwidth = unity-gain bandwidth/closed-loop gain.

Worked example: slew rate 0.5 V/µs and 10 V peak output allow at most 0.5 × 10⁶/(2π × 10) ≈ 7.96 kHz.

### Standard circuits

| Circuit | Output |
|---|---|
| Inverting | −(Rf/R1)Vin |
| Non-inverting | (1 + Rf/R1)Vin |
| Voltage follower | Vin |
| Summer | −Rf(V1/R1 + V2/R2 + ...) |
| Difference (equal ratios) | (Rf/R1)(V2 − V1) |
| Integrator | −(1/RC)∫Vin dt |
| Differentiator | −RC dVin/dt |

- An integrator turns a square wave into a triangle (low-pass action); a differentiator does the reverse (high-pass, noisy).
- **Instrumentation amplifier** (three op-amps): high input impedance and CMRR, for transducers. **Comparator** and **zero-crossing detector** use the open-loop op-amp; a **Schmitt trigger** adds positive feedback.
- **Active filters**: first order rolls off at 20 dB/decade, second order at 40 dB/decade; fc = 1/(2πRC). **Butterworth** has a maximally flat passband.

Worked example: R1 = 10 kΩ, Rf = 100 kΩ, Vin = 0.5 V: inverting output −5 V, non-inverting output 5.5 V. With 1 MHz unity-gain bandwidth, a gain of 10 leaves 100 kHz.

### 555 timer

- Pins: 1 ground, 2 trigger, 3 output, 4 reset, 5 control voltage, 6 threshold, 7 discharge, 8 Vcc (about 4.5 V to 15 V).
- Inside: three 5 kΩ resistors (references ⅓Vcc and ⅔Vcc), two comparators, an SR flip-flop and a discharge transistor.
- **Monostable**: pulse width T = 1.1RC.
- **Astable**: t_H = 0.693(R_A + R_B)C, t_L = 0.693R_BC, f ≈ 1.44/((R_A + 2R_B)C), duty cycle (R_A + R_B)/(R_A + 2R_B), above 50% unless a diode bypasses R_B.
- **PLL (565)**: phase detector, low-pass filter and VCO; capture range never exceeds lock range; used for FM demodulation and frequency synthesis.

Worked examples: monostable with 10 kΩ and 10 µF gives 0.11 s. Astable with R_A = 1 kΩ, R_B = 10 kΩ, C = 0.1 µF gives f ≈ 1.44/0.0021 ≈ 686 Hz and duty cycle 11/21 ≈ 52.4%.

### Common traps

- Monostable uses 1.1RC; astable uses 0.693.
- Non-inverting gain is 1 + Rf/R1, not Rf/R1.
- Slew rate limits large signals even within the small-signal bandwidth.

## RRB JE Electronics: 8085 Microprocessor and 8051 Microcontroller

### 8085 architecture

- 8-bit, 40-pin, NMOS, single +5 V supply. **16-bit address bus** (64 KB), **8-bit data bus**.
- AD0 to AD7 are multiplexed; **ALE** latches the low address byte (into a latch such as 74LS373).
- The crystal frequency is divided by 2: a 6 MHz crystal gives 3 MHz operation.
- Registers: accumulator A; B, C, D, E, H, L (pairs BC, DE, HL); 16-bit **SP** and **PC**. On reset, PC = 0000H.
- **Flags**: S (D7), Z (D6), AC (D4), P (D2, set for even parity) and CY (D0). A plus flags form the PSW.

### Interrupts

| Interrupt | Vector | Notes |
|---|---|---|
| TRAP | 0024H | Non-maskable, highest priority, edge and level triggered |
| RST 7.5 | 003CH | Rising edge |
| RST 6.5 | 0034H | Level |
| RST 5.5 | 002CH | Level |
| INTR | External | Non-vectored, lowest priority |

- Vector of RST n = n × 8 (in hex). **SIM** sets masks and serial output; **RIM** reads masks and serial input. HOLD and HLDA serve DMA.

### Instructions

- 74 instructions, 246 opcodes; 1, 2 or 3 bytes long.
- Addressing modes: **immediate** (MVI A, 32H), **register** (MOV A, B), **direct** (LDA 2050H), **register indirect** (MOV A, M uses HL; LDAX B), **implied** (CMA).
- Flag behaviour: INX and DCX affect no flags; INR and DCR affect all except CY; XRA A clears A and CY; CMP sets Z if equal and CY if A is smaller, leaving A unchanged; DAD affects only CY.
- **Stack** is LIFO and grows downward; PUSH lowers SP by 2. CALL saves the return address on the stack.
- **T-states**: opcode fetch usually 4. MOV r, r 4; MVI 7; LXI 10; LDA and STA 13; CALL 18.

Worked example (program): LDA 2050H; MOV B, A; LDA 2051H; ADD B; STA 2052H; HLT adds the bytes at 2050H and 2051H and stores the sum at 2052H.

Worked example (flags): A = 9AH, B = 89H, ADD B. 154 + 137 = 291 = 123H, so A = 23H, CY = 1, Z = 0, S = 0, P = 0 (three 1s) and AC = 1.

Worked example (timing): at 3 MHz a T-state is 0.333 µs, so MVI takes about 2.33 µs.

### Interfacing

- **I/O-mapped I/O** (IN, OUT, 8-bit port address) gives 256 input and 256 output ports; **memory-mapped I/O** uses memory instructions.
- Support chips: **8255** PPI (ports A, B, C), **8253/8254** timer, **8259** interrupt controller, **8257/8237** DMA, **8251** USART, **8279** keyboard and display.
- **8086**: 16-bit, 20-bit address bus (1 MB), segmentation (physical address = segment × 10H + offset), 6-byte instruction queue.

### 8051 microcontroller

- 8-bit, 40-pin, **Harvard architecture**. On chip: **4 KB ROM**, **128 bytes RAM**, **four 8-bit ports** (32 I/O lines), **two 16-bit timers**, one full-duplex **UART**, **five interrupt sources**.
- Four register banks (R0 to R7) at 00H to 1FH; bit-addressable RAM at 20H to 2FH. Port 0 needs external pull-ups.
- One machine cycle = 12 oscillator periods; a 12 MHz crystal gives 1 µs.
- A microcontroller has memory and I/O on chip for embedded control; a microprocessor needs external chips. **RISC** uses few simple fixed-length instructions; **CISC** many complex ones.

### Common traps

- TRAP is non-maskable; INTR is non-vectored.
- INX and DCX change no flags even when the result is zero.
- An 8051 machine cycle is 12 clock periods.

## RRB JE Electronics: Electronic Measurements and Instruments

### Errors and meters

- **Accuracy** is closeness to the true value; **precision** is repeatability; **resolution** is the smallest detectable change.
- Errors: gross, systematic (instrumental, environmental, observational) and random.
- **Limiting error** is quoted on full scale, so low readings have larger relative error. In products and quotients, percentage errors add.
- **PMMC** reads DC average, uniform scale. **Moving iron** reads RMS, square-law scale. **Rectifier type** uses a PMMC on AC.
- **Voltmeter sensitivity** (Ω/V) = 1/I_fs; input resistance = sensitivity × range. A low-sensitivity meter loads high-resistance circuits.
- A 3½-digit DMM reads up to 1999; on the 2 V range it resolves 1 mV.

Worked examples: V = 100 V ±1%, I = 10 A ±2% gives P = 1000 W ±3%. A 150 V meter of ±1% full-scale accuracy reading 75 V may be off by ±1.5 V, that is ±2%. A 50 µA movement gives 20 kΩ/V, so 200 kΩ on the 10 V range.

### Cathode ray oscilloscope

- CRT: electron gun (cathode, control grid for intensity, focusing and accelerating anodes), vertical and horizontal deflection plates, phosphor screen.
- A **sawtooth time base** on the horizontal plates sweeps the beam; **triggering** gives a stable trace; a **delay line** shows the leading edge.
- Frequency = 1/(divisions × time per division).
- **Lissajous figures**: f_y/f_x = horizontal-tangent touch points/vertical-tangent touch points. Equal frequencies and amplitudes: a line at 0° or 180°, a circle at 90°, otherwise an ellipse with sin φ = Y-intercept/Y-maximum.
- A **10:1 probe** reduces loading. Rise time ≈ 0.35/bandwidth. A **DSO** stores waveforms and can capture single events.

Worked examples: one cycle over 5 divisions at 2 µs/div gives 10 µs, that is 100 kHz. A figure touching the horizontal tangent twice and the vertical once with f_x = 1 kHz gives f_y = 2 kHz. A 100 MHz scope has a rise time of 3.5 ns.

### Other instruments

- **Q meter** (series resonance), **spectrum analyser** (frequency domain), **function generator**, **frequency counter**, **logic analyser**, **LCR meter**, **megger** (insulation).
- Bridges: Wheatstone (medium R), Kelvin double (low R), Maxwell (medium-Q coils), Hay (high-Q coils), Schering (capacitance and loss), Wien (frequency).

### Transducers

- **Active** (no supply): thermocouple, piezoelectric, photovoltaic cell, tachogenerator. **Passive**: strain gauge, LVDT, RTD, thermistor, capacitive.
- **Strain gauge**: GF = (ΔR/R)/(ΔL/L), about 2 for metal foil; used in a bridge and in load cells.
- **LVDT**: secondaries in series opposition, zero output at the null position; phase gives direction.
- **RTD**: platinum, Pt100 = 100 Ω at 0°C, nearly linear. **Thermocouple**: Seebeck effect (types J, K). **Thermistor**: very sensitive, non-linear.

Worked example: a 120 Ω gauge with GF 2 at strain 500 × 10⁻⁶ changes by 2 × 500 × 10⁻⁶ × 120 = 0.12 Ω.

### Common traps

- PMMC shows zero on pure AC.
- In Lissajous figures, horizontal-tangent points go with the vertical frequency.
- A thermocouple is active; an RTD is passive.

## RRB JE Electronics: Network Theory and Signals and Systems Basics

### Theorems and topology

- **Thevenin**: Vth in series with Rth. **Norton**: In = Vth/Rth in parallel with Rth. **Superposition** adds voltages and currents, not powers. Independent voltage sources are shorted and current sources opened when finding Rth.
- **Maximum power transfer**: R_L = Rth, P_max = Vth²/(4Rth), efficiency 50%. For AC, Z_L = conjugate of Z_s.
- **Tellegen's theorem**: the sum of powers in all branches is zero.
- Topology: n nodes and b branches give n − 1 twigs and b − n + 1 links (independent meshes).

Worked examples: 12 V with 2 Ω internal resistance gives P_max = 144/8 = 18 W. A graph with 4 nodes and 7 branches needs 4 mesh equations or 3 node equations.

### Transients and resonance

- τ = RC or L/R; 63.2% of the change in one τ, practically complete in 5τ.
- At switching, an uncharged capacitor acts as a short and an inductor with no current as an open. In steady DC, C is open and L is short.
- Series resonance f₀ = 1/(2π√(LC)), minimum impedance, Q = ω₀L/R, bandwidth f₀/Q. Parallel resonance gives maximum impedance L/(CR).

Worked example: L = 10 mH, C = 0.1 µF: f₀ = 1/(2π√(10⁻⁹)) ≈ 5.03 kHz.

### Two-port parameters

| Set | Reciprocal if | Symmetrical if |
|---|---|---|
| Z (open circuit) | Z12 = Z21 | Z11 = Z22 |
| Y (short circuit) | Y12 = Y21 | Y11 = Y22 |
| h (hybrid) | h12 = −h21 | h11h22 − h12h21 = 1 |
| ABCD (transmission) | AD − BC = 1 | A = D |

- h-parameters model transistors (h_fe = β). ABCD suits cascades and transmission lines.

### Laplace transform

| f(t) | F(s) |
|---|---|
| δ(t) | 1 |
| u(t) | 1/s |
| t | 1/s² |
| e^(−at) | 1/(s + a) |
| sin ωt | ω/(s² + ω²) |
| cos ωt | s/(s² + ω²) |

- Impedances: R, sL, 1/(sC). Initial value f(0+) = lim s→∞ of sF(s); final value f(∞) = lim s→0 of sF(s), only for stable systems.
- Transfer function = output/input transform with zero initial conditions; **poles** make it infinite, **zeros** make it zero.

Worked example: F(s) = 10/(s(s + 2)) has final value 10/2 = 5.

### Signals and systems

- Signals: continuous or discrete; periodic or aperiodic; **even** (cos t) or **odd** (sin t); **energy** signals (finite energy, zero power) or **power** signals (periodic, finite power). The impulse is the derivative of the step, and the step of the ramp.

| Property | Meaning | Fails it |
|---|---|---|
| Linear | Superposition holds | y = 2x + 3 |
| Time-invariant | Delayed input gives equally delayed output | y(t) = t x(t) |
| Causal | Uses only present and past input | y(t) = x(t + 1) |
| BIBO stable | Bounded in gives bounded out | Ideal integrator |
| Memoryless | Uses only present input | y(t) = x(t − 2) |

- An LTI system is described by its impulse response; output is the convolution of input with it (multiplication in the s or Fourier domain).
- Stability: poles in the left half s-plane, or inside the unit circle for discrete systems.
- **Sampling theorem**: f_s ≥ 2f_m (Nyquist rate). Undersampling causes **aliasing**; an anti-aliasing low-pass filter precedes sampling. Speech limited to 4 kHz is sampled at 8 kHz.

### Common traps

- Mesh equations equal the number of links, not twigs.
- h12 = −h21 for reciprocity.
- The final value theorem fails for unstable systems.

## RRB JE Electronics: Analog and Digital Communication Systems

### Basics and propagation

- Modulation allows practical antenna sizes (about λ/4), multiplexing and longer range. λ = c/f.

| Band | Range | Use |
|---|---|---|
| MF | 300 kHz to 3 MHz | AM broadcasting |
| HF | 3 to 30 MHz | Short wave |
| VHF | 30 to 300 MHz | FM radio (88 to 108 MHz), TV |
| UHF | 300 MHz to 3 GHz | TV, mobile phones |
| SHF | 3 to 30 GHz | Satellite, radar |

- **Ground wave** (LF, MF), **sky wave** (HF, reflected by the ionosphere; critical frequency and MUF), **space wave** (VHF and above, line of sight, horizon d = √(2Rh)).

Worked examples: at 1 MHz, λ = 300 m and λ/4 = 75 m. A 100 m antenna with R = 6400 km has d = √(1.28 × 10⁹) ≈ 35.8 km.

### Amplitude modulation

- s(t) = Ac[1 + m cos ω_m t] cos ω_c t; m = Am/Ac = (Vmax − Vmin)/(Vmax + Vmin).
- Sidebands at fc ± fm; **bandwidth 2fm**.
- Pt = Pc(1 + m²/2); each sideband Pc m²/4; efficiency m²/(2 + m²), only 33.3% at m = 1. It = Ic√(1 + m²/2). m > 1 is over-modulation.
- **DSB-SC** saves 66.7% power; **SSB-SC** saves 83.3% and needs only fm bandwidth; **VSB** is used for TV video.
- A **balanced modulator** gives DSB-SC. The **envelope detector** needs 1/fc much less than RC, and RC much less than 1/fm; DSB-SC and SSB need coherent detection.

Worked examples: Vmax = 15 V, Vmin = 5 V give m = 0.5. A 10 kW carrier at m = 0.6 gives Pt = 11.8 kW.

### Superheterodyne receiver

- RF amplifier, mixer and local oscillator, IF amplifier, detector, audio amplifier, with AGC.
- IF is 455 kHz for AM and 10.7 MHz for FM. f_LO = f_s + IF; **image frequency** = f_s + 2IF.
- **Sensitivity**, **selectivity** and **fidelity** are its figures of merit.

Worked example: tuned to 1000 kHz, f_LO = 1455 kHz and image = 1910 kHz.

### Frequency modulation

- β = Δf/fm. **Carson's rule**: BW ≈ 2(Δf + fm).
- Broadcast FM: deviation ±75 kHz, audio up to 15 kHz, channel spacing 200 kHz, Carson bandwidth 180 kHz.
- FM power is constant whatever β. FM has better noise immunity (limiter, capture effect) but needs more bandwidth. **Pre-emphasis** at the transmitter and **de-emphasis** at the receiver improve SNR.
- Generation: direct (varactor, VCO) or indirect (**Armstrong**). Detection: Foster-Seeley discriminator, **ratio detector** (insensitive to amplitude), PLL.

Worked example: Δf = 50 kHz, fm = 10 kHz give β = 5 and BW = 120 kHz.

### Pulse modulation, PCM and multiplexing

- Analog pulse types: PAM, PWM (PDM), PPM.
- **PCM**: sample, quantise, encode. Levels L = 2^n; bit rate = n f_s; SQNR ≈ 6.02n + 1.76 dB.
- **Companding**: µ-law (µ = 255, North America, Japan) and A-law (A = 87.6, Europe, India).
- **Delta modulation**: one bit per sample; slope overload and granular noise.
- FDM (analog), TDM (digital), WDM (optical). **E1** = 32 × 64 kbit/s = 2.048 Mbit/s (30 voice channels). **T1** = 193 bits × 8000 = 1.544 Mbit/s (24 channels).

Worked example: 4 kHz speech sampled at 8 kHz with 8 bits gives 64 kbit/s and SQNR ≈ 49.9 dB.

### Digital modulation and capacity

| Scheme | Bits per symbol | Note |
|---|---|---|
| ASK | 1 | Poorest noise immunity |
| FSK | 1 | Simple modems |
| BPSK | 1 | Best binary error performance |
| QPSK | 2 | Double BPSK's rate in the same bandwidth |
| 16-QAM | 4 | Amplitude and phase |
| GMSK | 1 | Used in GSM |

- **Shannon**: C = B log₂(1 + S/N), S/N as a ratio. **Nyquist** (noiseless): 2B log₂M.
- Thermal noise P = kTB, k = 1.38 × 10⁻²³ J/K. **Noise figure** F = (S/N)in/(S/N)out. **Friis**: F = F1 + (F2 − 1)/G1 + ..., so the first stage matters most.

Worked examples: B = 3 kHz, S/N = 1000 gives C ≈ 3000 × 9.97 ≈ 29.9 kbit/s. kTB at 290 K and 1 MHz ≈ 4.0 × 10⁻¹⁵ W.

### Antennas, lines, microwaves and satellites

- Half-wave dipole about 73 Ω; quarter-wave monopole about 36.5 Ω. **Yagi-Uda** for TV reception; **parabolic dish** for microwave and satellite links.
- Lossless line Z₀ = √(L/C). Γ = (Z_L − Z₀)/(Z_L + Z₀); VSWR = (1 + |Γ|)/(1 − |Γ|), equal to 1 when matched. A quarter-wave transformer has impedance √(Z₀Z_L).
- Rectangular waveguide: high-pass, dominant mode **TE10**, λc = 2a.
- **Klystron** (amplifier; reflex klystron oscillator), **magnetron** (high-power oscillator, radar, microwave ovens), **TWT** (broadband satellite amplifier), Gunn and IMPATT diodes.
- Radar range = ct/2.
- **Geostationary** orbit about 35,786 km above the equator. Uplink is higher than downlink: C band 6/4 GHz, Ku band 14/12 GHz approximately.

Worked examples: Z_L = 100 Ω on 50 Ω gives Γ = 1/3 and VSWR = 2. A waveguide with a = 2.286 cm has fc ≈ 6.56 GHz. A 100 µs echo means 15 km.

### Optical fibre and mobile systems

- Total internal reflection with n1 > n2. NA = √(n1² − n2²) = sin θa.
- Single-mode core about 8 to 10 µm; multimode 50 or 62.5 µm. Windows: 850, 1310 (low dispersion) and 1550 nm (lowest loss, about 0.2 dB/km). Sources LED and laser diode; detectors PIN and APD.
- **Cellular** systems reuse frequencies in distant cells and hand calls over between cells. **GSM**: FDMA with TDMA, 200 kHz carriers with 8 slots, GMSK. **CDMA** uses spreading codes. 4G LTE uses OFDM.

Worked example: n1 = 1.50, n2 = 1.48 gives NA = √0.0596 ≈ 0.244 and θa ≈ 14.1°.

### Common traps

- AM bandwidth 2fm; SSB fm.
- Image frequency is f_s + 2IF.
- Satellite uplink uses the higher frequency.
- VSWR is 1 for a matched line.

## RRB JE Electronics: Data Communication, Power Electronics and Consumer Electronics

### Data communication

- **Simplex**, **half-duplex** (one way at a time) and **full-duplex**. Asynchronous serial frames each character with start and stop bits; synchronous sends blocks with a common clock.
- Bit rate = baud rate × bits per symbol.
- **RS-232**: logic 1 is −3 to −15 V, logic 0 is +3 to +15 V, short distances. **RS-485**: differential, multi-drop, long distances. **USB**: hot-pluggable serial bus.
- Line codes: NRZ, RZ, **Manchester** (self-clocking, 10 Mbit/s Ethernet), AMI (no DC component).
- Error control: parity, checksum, **CRC** (burst errors), Hamming and FEC for correction, ARQ for retransmission.
- OSI layers (bottom up): physical, data link, network, transport, session, presentation, application. **Hub** works at the physical layer, **switch** at data link, **router** at network.
- A full mesh of n nodes needs n(n − 1)/2 links. MAC addresses are 48-bit, IPv4 32-bit, IPv6 128-bit.

Worked examples: 2400 baud with 16-QAM gives 9600 bit/s; with 10 bits per character (start, 8 data, stop) that is 960 characters per second. Six nodes in full mesh need 15 links.

### Power devices

| Device | Control | Key point |
|---|---|---|
| SCR | Gate turns on only | PNPN, three junctions |
| TRIAC | Bidirectional | Fan regulators, dimmers |
| DIAC | Breakover either way | Triggers TRIACs |
| GTO | Gate turns on and off | High-power inverters |
| Power MOSFET | Voltage | Fastest switching |
| IGBT | Voltage | MOSFET input, BJT-like output; drives and traction converters |

- SCR **latching current** exceeds **holding current**. Forward breakover voltage falls as gate current rises.
- Turn-on: gate (normal), forward over-voltage, dv/dt (unwanted), temperature, light (LASCR). Turn-off needs current below holding current: natural (line) or forced commutation.
- **RC snubber** limits dv/dt; series inductance limits di/dt.

### Converters

| Converter | Function |
|---|---|
| Controlled rectifier | AC to variable DC |
| Inverter | DC to AC |
| Chopper | DC to DC |
| Cycloconverter | AC to lower-frequency AC |
| AC voltage controller | AC to variable AC, same frequency |

- Half-wave controlled rectifier, R load: Vdc = (Vm/2π)(1 + cos α). Full bridge, R load: (Vm/π)(1 + cos α). Full bridge, continuous inductive load: (2Vm/π) cos α, negative above 90° (inverting).
- A **freewheeling diode** carries inductive load current and improves power factor.
- **Buck chopper**: Vo = DVs. **Boost chopper**: Vo = Vs/(1 − D). D = T_on/T.
- **PWM inverters** control voltage and cut low-order harmonics; **VVVF** drives keep V/f constant for induction motors.

Worked examples: Vm = 325 V, α = 60°, half-wave R load: Vdc = 51.7 × 1.5 ≈ 77.6 V. Vs = 200 V: buck at D = 0.4 gives 80 V; boost at D = 0.5 gives 400 V.

### Consumer electronics

- Audio range about 20 Hz to 20 kHz. Microphones: carbon, dynamic (moving coil), condenser and electret, crystal. Loudspeakers: woofer (low), tweeter (high), with a crossover network.
- **PAL TV** (India): 625 lines, 25 frames (50 fields) per second, line frequency 15,625 Hz, aspect ratio 4:3 (HD 16:9); video by VSB AM, sound by FM. Y = 0.3R + 0.59G + 0.11B.
- Displays: LCD (needs backlight), OLED (self-emissive). Lasers: CD 780 nm, DVD 650 nm, Blu-ray 405 nm.
- IR remote controls, microwave ovens (2.45 GHz magnetron), DTH in Ku band.
- Computer basics: CPU (ALU, control unit, registers), memory (RAM volatile, ROM non-volatile, cache), 1 KB = 1024 bytes; compilers translate whole programs, interpreters line by line.

### Common traps

- Latching current is higher than holding current.
- Only a GTO (not an SCR) can be turned off by its gate.
- A switch works at the data link layer, a router at the network layer.
- Baud rate equals bit rate only for one bit per symbol.
