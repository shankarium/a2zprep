"""Round 4, set 3: engineering (SSC JE, RRB JE), biology, Hindi, Marathi and Malayalam questions. Numbers are computed in code."""
import random, math
R = random.Random(43); ITEMS = []; SEEN = set(); c, j = R.choice, R.randint
GA, HI = 'General Awareness', 'General Hindi'
def rows(ex, s, t, sec, txt, lv='M'):
    for ln in txt.strip().split('\n'):
        p = [x.strip() for x in ln.split('|')]
        if len(p) != 6: raise SystemExit(f'bad row {len(p)}: {ln[:90]}')
        if len(set(p[1:5])) < 4: raise SystemExit('dup option ' + ln[:80])
        ITEMS.append(dict(ex=ex, s=s, t=t, sec=sec, q=p[0], o=p[1:5], m=p[5] if p[5][-1] in '.!?।)' else p[5] + ('।' if s in (HI, 'Marathi') else '.'), lv=lv))
def g(x):
    x = float(f'{x:.4g}') if abs(x) < 1000 else round(x, 1); s = f'{x:,.3f}'.rstrip('0').rstrip('.'); return s.replace('-', '−')
CUR = [None]
def num(t, q, a, wrong, m, unit=''):
    if q in SEEN or a <= 0: return
    o = [g(a) + unit]
    for w in wrong + [a * 2, a / 2, a * 1.5, a * .75]:
        z = g(w) + unit
        if w > 0 and z not in o and len(o) < 4: o.append(z)
    SEEN.add(q); ITEMS.append(dict(ex=EX, s=SUBJ, t=t, sec=CUR[0], q=q, o=o, m=m, lv='M'))
def gen(n, f):
    a = len(ITEMS); k = 0; n = round(n * 1.6)
    while len(ITEMS) < a + n and k < 500: f(); k += 1
EX, SUBJ = ['SSCJE', 'RRBJE'], 'Engineering'
# ---------------------------------------------------------------- civil
CUR[0] = 'Civil and Structural Engineering'
def f(): d = c([10, 12, 16, 20, 25, 32]); A = math.pi * d * d / 4; P = max(2, round(A * j(40, 220) / 1000)); num('Strength of materials', f'A steel bar of {d} mm diameter carries a pull of {P} kN. What is the stress in it?', P * 1000 / A, [P * 1000 / (d * d), P * 1000 / (math.pi * d), P * 1000 / A * 4], f'Area = π × {d}²/4 = {g(A)} mm². Stress = {P * 1000:,} ÷ {g(A)} = {g(P * 1000 / A)} N/mm².', ' N/mm²')
gen(8, f)
def f(): w, L = j(4, 40), j(3, 9); num('Theory of structures', f'A simply supported beam of span {L} m carries a uniform load of {w} kN/m over the whole span. What is the maximum bending moment?', w * L * L / 8, [w * L * L / 2, w * L * L / 12, w * L / 2], f'M = wL²/8 = {w} × {L}² ÷ 8 = {g(w * L * L / 8)} kN·m.', ' kN·m')
gen(7, f)
def f(): w, L = j(5, 60), j(2, 10); num('Theory of structures', f'A simply supported beam of span {L} m has a point load of {w} kN at mid-span. What is the maximum bending moment?', w * L / 4, [w * L / 8, w * L / 2, w * L], f'M = WL/4 = {w} × {L} ÷ 4 = {g(w * L / 4)} kN·m.', ' kN·m')
gen(6, f)
def f(): b, d = c([200, 230, 250, 300]), c([300, 400, 450, 500, 600]); num('Strength of materials', f'What is the section modulus of a rectangular beam {b} mm wide and {d} mm deep?', b * d * d / 6 / 1e6, [b * d * d / 12 / 1e6, b * d * d / 4 / 1e6, b * d / 6 / 1e4], f'Z = bd²/6 = {b} × {d}² ÷ 6 = {g(b * d * d / 6 / 1e6)} × 10⁶ mm³.', ' × 10⁶ mm³')
gen(6, f)
def f(): e, G_ = j(40, 95) / 100, j(260, 272) / 100; w = j(8, 25); num('Soil mechanics', f'A soil has a void ratio of {e:g} and specific gravity of solids {G_:g}. What is its dry unit weight? (γw = 9.81 kN/m³)', G_ * 9.81 / (1 + e), [G_ * 9.81, 9.81 / (1 + e), (G_ + e) * 9.81 / (1 + e)], f'γd = Gγw ÷ (1 + e) = {G_:g} × 9.81 ÷ {1 + e:g} = {g(G_ * 9.81 / (1 + e))} kN/m³.', ' kN/m³')
gen(6, f)
def f(): e = j(25, 90) / 100; num('Soil mechanics', f'The void ratio of a soil is {e:g}. What is its porosity?', e / (1 + e) * 100, [e * 100, 100 / (1 + e), (1 - e) * 100], f'n = e ÷ (1 + e) = {e:g} ÷ {1 + e:g} = {g(e / (1 + e) * 100)}%.', '%')
gen(5, f)
def f(): b, y, v = j(2, 6), c([.5, .8, 1, 1.2, 1.5, 2]), 0; num('Hydraulics', f'A rectangular channel is {b} m wide with water {y} m deep. What is its hydraulic mean depth?', b * y / (b + 2 * y), [b * y, b * y / (b + y), y / 2], f'R = A ÷ P = ({b} × {y}) ÷ ({b} + 2 × {y}) = {g(b * y / (b + 2 * y))} m.', ' m')
gen(6, f)
def f(): h = c([1.25, 5, 20, 3.2, 1.8, 7.2]); num('Hydraulics', f'Water flows out of a small opening under a head of {h} m. What is the theoretical velocity? (g = 10 m/s²)', math.sqrt(20 * h), [math.sqrt(10 * h), 20 * h, 2 * h], f'v = √(2gh) = √(2 × 10 × {h}) = {g(math.sqrt(20 * h))} m/s.', ' m/s')
gen(5, f)
def f(): n_, t_ = c([20, 30]), j(100, 500); num('Surveying', f'A survey line is measured as {t_} m with a {n_} m chain that was found to be {n_ + .1:g} m long. What is the true length?', t_ * (n_ + .1) / n_, [t_ * n_ / (n_ + .1), t_ + .1, t_ - 1], f'True length = (L′ ÷ L) × measured length = {n_ + .1:g} ÷ {n_} × {t_} = {g(t_ * (n_ + .1) / n_)} m.', ' m')
gen(6, f)
def f(): B_ = j(181, 359); num('Surveying', f'The fore bearing of a line is {B_}°. What is its back bearing?', B_ - 180, [360 - B_, B_ - 90, B_ / 2], f'Back bearing = fore bearing − 180° = {B_ - 180}°.', '°')
gen(4, f)
def f(): a, b, c_ = c([(1, 1.5, 3), (1, 2, 4), (1, 3, 6), (1, 1, 2)]); v = j(1, 10); s = a + b + c_; num('Building materials', f'How much cement is needed for {v} m³ of {a:g}:{b:g}:{c_:g} concrete, taking dry volume as 1.54 times the wet volume and cement as 1,440 kg/m³?', v * 1.54 / s * 1440, [v / s * 1440, v * 1.54 / s * 1000, v * 1.54 * 1440 / (s + 1)], f'Dry volume = {v * 1.54:g} m³. Cement = {v * 1.54:g} × {a} ÷ {s:g} × 1,440 = {g(v * 1.54 / s * 1440)} kg.', ' kg')
gen(7, f)
def f(): V, Rr = c([50, 60, 65, 80, 100]), c([200, 250, 300, 360, 400, 500]); num('Transportation engineering', f'What superelevation is needed for a speed of {V} km/h on a curve of {Rr} m radius on a mixed-traffic road (e = V²/225R)?', V * V / 225 / Rr * 100, [V * V / 127 / Rr * 100, V / Rr * 100, V * V / 225 / Rr * 200], f'e = {V}² ÷ (225 × {Rr}) = {g(V * V / 225 / Rr * 100)}%.', '%')
gen(6, f)
def f(): Q_, A = j(20, 90) * 100, j(2, 9) * 50; num('Environmental engineering', f'A tank of surface area {A} m² treats {Q_:,} m³ of water a day. What is the surface overflow rate?', Q_ / A, [Q_ / A / 24, A / Q_ * 100, Q_ / A * 2 + 1], f'Overflow rate = flow ÷ surface area = {Q_:,} ÷ {A} = {g(Q_ / A)} m³/m²/day.', ' m³/m²/day')
gen(5, f)
def rw(txt, topic): rows(EX, SUBJ, topic, CUR[0], txt)
rw("""
The initial setting time of ordinary Portland cement should not be less than:|30 minutes|10 minutes|60 minutes|600 minutes|The final setting time should not exceed 600 minutes.
The compound of cement mainly responsible for early strength is:|tricalcium silicate|dicalcium silicate|tricalcium aluminate|gypsum|Dicalcium silicate gives strength later.
Gypsum is added to cement to:|delay quick setting|raise the colour|cut cost|increase heat|It controls the reaction of tricalcium aluminate.
The slump test measures the:|workability of concrete|strength of steel|setting time|permeability|It is done with a cone 300 mm high.
The standard size of a modular brick in India with mortar is:|200 × 100 × 100 mm|190 × 90 × 90 mm|230 × 115 × 75 mm|250 × 120 × 80 mm|Without mortar it is 190 × 90 × 90 mm.
A good brick should not absorb water by weight more than:|20%|5%|40%|50%|The limit is 20% for ordinary bricks after 24 hours in water.
Seasoning of timber is done to:|remove moisture|add colour|raise weight|kill trees|It cuts shrinkage and decay.
Quicklime is chemically:|calcium oxide|calcium carbonate|calcium hydroxide|calcium sulphate|Slaked lime is calcium hydroxide.
The test on hardened concrete that uses a rebound number is the:|Schmidt hammer test|slump test|Vicat test|Le Chatelier test|It is a non-destructive test of surface hardness.
""", 'Building materials')
rw("""
In limit state design, the partial safety factor for concrete strength is:|1.5|1.15|1.0|2.0|It is 1.15 for steel.
The minimum grade of concrete for reinforced concrete work under IS 456:2000 is:|M20|M10|M15|M30|Higher grades are needed for severe exposure.
Stirrups in a beam mainly resist:|shear|bending|axial load|torsion in slabs|They also hold the main bars in place.
A slab is designed as one-way when the ratio of long span to short span is more than:|2|1|1.5|3 only|It bends mainly in the shorter direction.
The minimum number of bars in a circular column is:|6|4|8|3|A rectangular column needs at least four.
Clear cover for a column under mild exposure is normally:|40 mm|15 mm|75 mm|100 mm|Footings usually have 50 mm.
A column is short when its slenderness ratio is not more than:|12|30|50|3|Beyond this it is treated as slender under IS 456.
""", 'RCC design')
rw("""
The liquid limit of soil is found with the:|Casagrande apparatus|Vicat apparatus|Proctor mould|core cutter|It uses 25 blows as the standard.
Plasticity index equals:|liquid limit − plastic limit|plastic limit − shrinkage limit|liquid limit + plastic limit|water content ÷ void ratio|It is the range of water content over which soil stays plastic.
Darcy's law holds for:|laminar flow|turbulent flow|only gases|flow in open channels|It relates discharge velocity to hydraulic gradient.
Quick sand condition happens when the effective stress becomes:|zero|maximum|equal to total stress|negative pore stress|Upward seepage causes it in sand.
The settlement of saturated clay over time as water is squeezed out is:|consolidation|compaction|swelling|heaving|Compaction removes air, not water.
The standard penetration test uses a hammer of weight:|63.5 kg|50 kg|10 kg|100 kg|It falls 75 cm; blows for the last 30 cm are counted.
""", 'Soil mechanics')
rw("""
The working principle of surveying is to work from:|the whole to the part|the part to the whole|low to high ground|the boundary inward only|It stops small errors from adding up.
Lines joining points of equal elevation are:|contours|isobars|isohyets|meridians|Closely spaced contours show a steep slope.
In levelling, the first staff reading after setting the instrument is the:|back sight|fore sight|intermediate sight|turning point|The fore sight is the last reading before shifting.
A line of zero magnetic declination is called an:|agonic line|isogonic line|aclinic line|isoclinic line|Isogonic lines join points of equal declination.
""", 'Surveying')
rw("""
A Pitot tube measures:|velocity of flow|pressure drop only|viscosity|temperature|It uses the stagnation pressure.
Flow in a pipe is laminar when the Reynolds number is below about:|2,000|10,000|4,000|50,000|It is turbulent above about 4,000.
A hydraulic jump forms when flow changes from:|supercritical to subcritical|subcritical to supercritical|laminar to turbulent|steady to uniform|Much energy is lost in the jump.
The most efficient rectangular channel has a depth equal to:|half the width|the width|twice the width|one-third of the width|Its hydraulic mean depth is half the depth.
The Francis turbine is a:|reaction turbine|impulse turbine|pump|water wheel|The Pelton wheel is an impulse turbine.
""", 'Hydraulics')
rw("""
The permissible limit of fluoride in drinking water under IS 10500 is desirable up to:|1.0 mg/l|10 mg/l|5 mg/l|0.1 mg/l|It may go up to 1.5 mg/l where there is no other source.
BOD is normally measured at 20 °C over:|5 days|1 day|10 days|30 days|India also uses 3 days at 27 °C.
Which chemical is most used for coagulation of water?|Alum|Bleaching powder|Lime only|Copper sulphate|It forms a floc that traps fine particles.
The camber on a road is given mainly to:|drain rainwater|raise speed|cut noise|save material|It is the cross slope of the surface.
The ruling gradient on plain roads as per IRC is:|1 in 30|1 in 10|1 in 60|1 in 15|This is a slope of 3.3%.
""", 'Environmental and transportation engineering')
# ---------------------------------------------------------------- electrical
CUR[0] = 'Electrical Engineering'
def f(): V, Rr = c([12, 24, 110, 220, 230]), c([4, 5, 8, 10, 11, 20, 22, 40, 46]); num('Basic concepts', f'A resistor of {Rr} Ω is joined to a {V} V supply. What power does it use?', V * V / Rr, [V / Rr, V * Rr, V * V / Rr / 1.732], f'P = V²/R = {V}² ÷ {Rr} = {g(V * V / Rr)} W.', ' W')
gen(6, f)
def f(): a, b = j(2, 30), j(2, 60); num('Circuit laws', f'What is the combined resistance of {a} Ω and {b} Ω in parallel?', a * b / (a + b), [a + b, (a + b) / 2, a * b / (a + b) * 2], f'R = {a} × {b} ÷ ({a} + {b}) = {g(a * b / (a + b))} Ω.', ' Ω')
gen(6, f)
def f(): r, x = c([(3, 4), (6, 8), (5, 12), (8, 15), (9, 12), (12, 16), (7, 24), (20, 21)]); num('AC fundamentals', f'A series circuit has a resistance of {r} Ω and an inductive reactance of {x} Ω. What is the impedance?', math.hypot(r, x), [r + x, abs(x - r) or 2, r * x / (r + x)], f'Z = √({r}² + {x}²) = {g(math.hypot(r, x))} Ω.', ' Ω')
gen(6, f)
def f(): r, x = c([(3, 4), (6, 8), (5, 12), (8, 15), (12, 16), (4, 3), (8, 6)]); num('AC fundamentals', f'What is the power factor of a circuit with a resistance of {r} Ω in series with an inductive reactance of {x} Ω?', r / math.hypot(r, x), [x / math.hypot(r, x), r / x, x / r], f'cos φ = R ÷ Z = {r} ÷ {g(math.hypot(r, x))} = {g(r / math.hypot(r, x))} lagging.')
gen(5, f)
def f(): Vm = c([100, 141.4, 200, 311, 325, 400, 170]); num('AC fundamentals', f'A sine wave voltage has a peak value of {Vm:g} V. What is its RMS value?', Vm / math.sqrt(2), [Vm * .637, Vm * 1.414, Vm / 2], f'RMS = peak ÷ √2 = {Vm:g} × 0.707 = {g(Vm / math.sqrt(2))} V.', ' V')
gen(5, f)
def f(): P_, fr = c([2, 4, 6, 8, 10, 12]), c([50, 60]); num('Electrical machines', f'What is the synchronous speed of a {P_}-pole machine on a {fr} Hz supply?', 120 * fr / P_, [60 * fr / P_, 120 * P_, 120 * fr / P_ * .9], f'Ns = 120f ÷ P = 120 × {fr} ÷ {P_} = {g(120 * fr / P_)} rpm.', ' rpm')
gen(7, f)
def f(): P_, s = c([2, 4, 6, 8]), c([2, 3, 4, 5]); N = 6000 / P_; num('Electrical machines', f'A {P_}-pole, 50 Hz induction motor runs with a slip of {s}%. What is its speed?', N * (1 - s / 100), [N, N * (1 + s / 100), N * s / 100], f'Ns = {g(N)} rpm. N = Ns(1 − s) = {g(N * (1 - s / 100))} rpm.', ' rpm')
gen(6, f)
def f(): n1, n2, v = c([400, 500, 800, 1000]), c([50, 80, 100, 200]), c([220, 230, 440, 3300, 6600, 11000]); num('Electrical machines', f'A transformer has {n1} turns on the primary and {n2} on the secondary. If {v:,} V is applied to the primary, what is the secondary voltage on no load?', v * n2 / n1, [v * n1 / n2, v / n1, v * n2 / n1 * 2], f'V₂ = V₁ × N₂/N₁ = {v:,} × {n2} ÷ {n1} = {g(v * n2 / n1)} V.', ' V')
gen(6, f)
def f(): i_, cu, o_ = j(100, 900), j(100, 1200), j(5, 40); num('Electrical machines', f'A {o_} kVA transformer has an iron loss of {i_} W and a full-load copper loss of {cu} W. What is its full-load efficiency at unity power factor?', o_ * 1000 / (o_ * 1000 + i_ + cu) * 100, [100 - (i_ + cu) / 100, o_ * 1000 / (o_ * 1000 + cu * 4) * 100, 50], f'η = output ÷ (output + losses) = {o_ * 1000:,} ÷ {o_ * 1000 + i_ + cu:,} = {g(o_ * 1000 / (o_ * 1000 + i_ + cu) * 100)}%.', '%')
gen(5, f)
def f(): V, Ia, Ra = c([220, 230, 440, 250]), j(10, 60), c([.1, .2, .25, .5]); num('Electrical machines', f'A DC shunt motor on a {V} V supply takes an armature current of {Ia} A. The armature resistance is {Ra} Ω. What is the back EMF?', V - Ia * Ra, [V + Ia * Ra, V, Ia * Ra], f'Eb = V − IaRa = {V} − {Ia} × {Ra} = {g(V - Ia * Ra)} V.', ' V')
gen(6, f)
def f(): VL, IL, pf = c([400, 415, 440]), j(5, 60), c([.8, .85, .9, .75]); num('Power systems', f'A balanced three-phase load takes {IL} A at {VL} V (line values) and a power factor of {pf}. What is the power used?', math.sqrt(3) * VL * IL * pf / 1000, [VL * IL * pf / 1000, 3 * VL * IL * pf / 1000, math.sqrt(3) * VL * IL / 1000], f'P = √3 V I cos φ = 1.732 × {VL} × {IL} × {pf} = {g(math.sqrt(3) * VL * IL * pf / 1000)} kW.', ' kW')
gen(6, f)
def f(): w, h, d = c([40, 60, 100, 500, 1000, 1500]), j(2, 10), 30; num('Utilization of electrical energy', f'A {w} W appliance runs {h} hours a day. How many units does it use in 30 days?', w * h * d / 1000, [w * h / 1000, w * d / 1000, w * h * d / 100], f'Energy = {w} × {h} × 30 ÷ 1,000 = {g(w * h * d / 1000)} kWh.', ' units')
gen(6, f)
def f(): I_, S_, x = c([1, 5, 10, 15]), 0, c([50, 100, 200]); a = I_ / 1000; num('Measurements', f'A meter of {x} Ω resistance gives full-scale deflection at {I_} mA. What series resistance turns it into a voltmeter reading up to 10 V?', 10 / a - x, [10 / a, 10 / a + x, x * a], f'R = V/I − Rm = 10 ÷ {a:g} − {x} = {g(10 / a - x)} Ω.', ' Ω')
gen(5, f)
rw("""
Kirchhoff's current law is based on the conservation of:|charge|energy|mass|momentum|The voltage law is based on conservation of energy.
Maximum power goes to a load when its resistance equals:|the internal resistance of the source|zero|infinity|twice the source resistance|Efficiency is then 50%.
A Thevenin equivalent circuit has:|a voltage source in series with a resistance|a current source in series with a resistance|two current sources|only a resistance|Norton's form has a current source in parallel.
The unit of magnetic flux is the:|weber|tesla|henry|ampere-turn|Tesla is weber per square metre.
Lenz's law gives the:|direction of induced EMF|size of the current|resistance of a coil|flux density|The induced current opposes the change that causes it.
""", 'Circuit laws')
rw("""
Transformer cores are laminated to cut:|eddy current loss|copper loss|friction loss|hysteresis loss only|Silicon steel is used to cut hysteresis loss.
A transformer does not work on:|DC|50 Hz AC|60 Hz AC|sine wave voltage|A steady flux induces no EMF in the secondary.
Maximum efficiency of a transformer occurs when copper loss equals:|iron loss|stray loss|output|zero|This holds at any power factor.
The part of a DC machine that turns AC in the armature into DC at the terminals is the:|commutator|yoke|pole shoe|field coil|It works as a mechanical rectifier.
The motor with the highest starting torque is the:|DC series motor|DC shunt motor|synchronous motor|split-phase motor|It is used in traction and cranes.
A DC series motor should not be started without load because:|its speed becomes dangerously high|it will not start|it draws no current|its torque is zero|Weak flux at light load raises the speed.
The slip of an induction motor at standstill is:|1|0|0.5|infinity|At synchronous speed the slip is zero.
A three-phase synchronous motor is by itself:|not self-starting|self-starting|a generator only|a DC machine|Damper windings are used to start it.
A capacitor-start motor is a type of:|single-phase induction motor|DC motor|synchronous generator|stepper motor|The capacitor gives the phase shift needed for starting torque.
The open-circuit test on a transformer gives the:|iron loss|copper loss|leakage reactance only|efficiency directly|The short-circuit test gives the copper loss.
""", 'Electrical machines')
rw("""
Power is sent at high voltage mainly to:|reduce line losses|raise the current|avoid insulators|lower frequency|For the same power, higher voltage means lower current.
Bundled conductors are used in extra-high-voltage lines to reduce:|corona|cost of towers|sag to zero|short circuits|They also lower the line reactance.
The device that protects equipment from lightning surges is a:|surge arrester|fuse|isolator|relay|It leads the surge to earth.
An isolator is operated:|on no load|during a fault|on full load|at any time|It has no arc-quenching ability.
SF₆ is used in circuit breakers because it:|puts out arcs very well|conducts electricity|is cheap|is lighter than air|It is also a strong insulating gas.
The Buchholz relay protects a:|transformer with oil|DC motor|transmission line|battery|It senses gas from faults inside the tank.
The main purpose of earthing metal frames is to:|prevent electric shock|save energy|raise voltage|reduce noise|Leakage current finds a low-resistance path to earth.
Improving the power factor of a factory reduces:|the current drawn for the same power|the real power needed|the voltage|the supply frequency|Capacitors are the usual method.
""", 'Power systems')
rw("""
An energy meter used in homes is an:|integrating instrument|indicating instrument|recording instrument|absolute instrument|It adds up energy over time.
A megger is used to measure:|insulation resistance|very low resistance|current|frequency|It gives a high test voltage.
An ammeter should have:|very low resistance|very high resistance|no coil|a high voltage drop|It is joined in series.
Moving-coil instruments can measure:|DC only|AC only|both without change|frequency|The torque reverses with the current, so AC gives no steady reading.
A Zener diode is mostly used as a:|voltage regulator|rectifier for high power|amplifier|switch for AC motors|It works in reverse breakdown.
The number of diodes in a full-wave bridge rectifier is:|4|2|1|6|Two diodes conduct in each half cycle.
""", 'Measurements and basic electronics')
# ---------------------------------------------------------------- mechanical
CUR[0] = 'Mechanical Engineering'
def f(): T1, T2 = j(500, 1200), j(280, 400); num('Thermal engineering', f'A Carnot engine works between {T1} K and {T2} K. What is its efficiency?', (1 - T2 / T1) * 100, [T2 / T1 * 100, (T1 - T2) / T2 * 100, (1 - T2 / T1) * 50], f'η = 1 − T₂/T₁ = 1 − {T2}/{T1} = {g((1 - T2 / T1) * 100)}%.', '%')
gen(8, f)
def f(): r = c([6, 7, 8, 9, 10, 11]); num('Thermal engineering', f'What is the air-standard efficiency of an Otto cycle with a compression ratio of {r}? (γ = 1.4)', (1 - r ** -.4) * 100, [r ** -.4 * 100, (1 - 1 / r) * 100, (1 - r ** -.4) * 80], f'η = 1 − 1/r^0.4 = 1 − 1/{r}^0.4 = {g((1 - r ** -.4) * 100)}%.', '%')
gen(5, f)
def f(): N, T = j(3, 30) * 100, j(20, 300); num('Machine design', f'A shaft turns at {N:,} rpm with a torque of {T} N·m. What power does it carry?', 2 * math.pi * N * T / 60000, [N * T / 60000, 2 * math.pi * N * T / 1e6, N * T / 9550 * 2], f'P = 2πNT/60 = 2π × {N:,} × {T} ÷ 60 = {g(2 * math.pi * N * T / 60000)} kW.', ' kW')
gen(8, f)
def f(): d1, d2, N = c([100, 150, 200, 250]), c([300, 400, 500, 600]), j(4, 14) * 100; num('Theory of machines', f'A pulley of {d1} mm diameter turning at {N:,} rpm drives a pulley of {d2} mm diameter by a belt without slip. What is the speed of the driven pulley?', N * d1 / d2, [N * d2 / d1, N, N * d1 / d2 / 2], f'N₂ = N₁d₁/d₂ = {N:,} × {d1} ÷ {d2} = {g(N * d1 / d2)} rpm.', ' rpm')
gen(7, f)
def f(): t1, t2, N = j(15, 30), j(35, 90), j(3, 15) * 100; num('Theory of machines', f'A gear with {t1} teeth turning at {N:,} rpm drives a gear with {t2} teeth. What is the speed of the driven gear?', N * t1 / t2, [N * t2 / t1, N / t2, N * t1 / t2 * 1.2], f'N₂ = N₁T₁/T₂ = {N:,} × {t1} ÷ {t2} = {g(N * t1 / t2)} rpm.', ' rpm')
gen(7, f)
def f(): D, N = c([20, 25, 40, 50, 75, 100]), j(2, 15) * 100; num('Production engineering', f'A job of {D} mm diameter is turned at {N:,} rpm. What is the cutting speed?', math.pi * D * N / 1000, [D * N / 1000, math.pi * D * N / 60000, math.pi * D * N / 2000], f'V = πDN/1000 = π × {D} × {N:,} ÷ 1,000 = {g(math.pi * D * N / 1000)} m/min.', ' m/min')
gen(7, f)
def f(): P1, V1, V2 = j(1, 8), j(2, 9), j(10, 30); num('Thermal engineering', f'A gas at {P1} bar and {V1} m³ expands at constant temperature to {V2} m³. What is its final pressure?', P1 * V1 / V2, [P1 * V2 / V1, P1 / V2, P1 * (V1 / V2) ** 1.4], f'P₁V₁ = P₂V₂, so P₂ = {P1} × {V1} ÷ {V2} = {g(P1 * V1 / V2)} bar.', ' bar')
gen(7, f)
def f(): Q_, W = j(100, 900), j(20, 95); num('Thermal engineering', f'A closed system takes in {Q_} kJ of heat and does {W} kJ of work. What is the change in its internal energy?', Q_ - W, [Q_ + W, Q_, W], f'ΔU = Q − W = {Q_} − {W} = {Q_ - W} kJ.', ' kJ')
gen(6, f)
def f(): Ql, W = j(5, 30), j(2, 9); num('Thermal engineering', f'A refrigerator removes {Ql} kW of heat while using {W} kW of power. What is its coefficient of performance?', Ql / W, [(Ql + W) / W, W / Ql, Ql / (Ql + W)], f'COP = heat removed ÷ work = {Ql} ÷ {W} = {g(Ql / W)}.')
gen(6, f)
def f(): h = j(5, 60); num('Fluid mechanics', f'What is the gauge pressure at a depth of {h} m in water? (g = 9.81 m/s²)', 9.81 * h, [98.1 * h, h, 9.81 * h + 101.3], f'p = ρgh = 1,000 × 9.81 × {h} = {g(9.81 * h)} kPa.', ' kPa')
gen(6, f)
def f(): d1, d2, v = c([100, 200, 300]), c([50, 75, 150, 250]), j(1, 6); num('Fluid mechanics', f'Water flows at {v} m/s in a pipe of {d1} mm diameter, which then changes to {d2} mm. What is the velocity in the second part?', v * d1 ** 2 / d2 ** 2, [v * d1 / d2, v * d2 ** 2 / d1 ** 2, v], f'A₁v₁ = A₂v₂, so v₂ = {v} × ({d1}/{d2})² = {g(v * d1 ** 2 / d2 ** 2)} m/s.', ' m/s')
gen(7, f)
def f(): k, x = j(5, 60), j(10, 80); num('Machine design', f'A spring of stiffness {k} N/mm is pressed by {x} mm. How much energy does it store?', .5 * k * x * x / 1000, [k * x * x / 1000, k * x / 1000, .25 * k * x * x / 1000], f'U = ½kx² = 0.5 × {k} × {x}² = {g(.5 * k * x * x / 1000)} J.', ' J')
gen(6, f)
rw("""
The zeroth law of thermodynamics is the basis of:|temperature measurement|work transfer|entropy|enthalpy|Two bodies in balance with a third are in balance with each other.
In a throttling process, what stays constant?|Enthalpy|Pressure|Entropy|Volume|There is no heat or work transfer.
A process at constant entropy is:|isentropic|isobaric|isothermal|isochoric|It is a reversible adiabatic process.
Petrol engines work on the:|Otto cycle|Diesel cycle|Brayton cycle|Rankine cycle|Gas turbines work on the Brayton cycle.
Steam power plants work on the:|Rankine cycle|Otto cycle|Carnot cycle in practice|Stirling cycle|Its main parts are boiler, turbine, condenser and pump.
The device that mixes air and petrol in older engines is the:|carburettor|injector|governor|radiator|Newer engines use fuel injection.
Knocking in a petrol engine is reduced by using fuel with a higher:|octane number|cetane number|viscosity|sulphur content|The cetane number is for diesel.
A fire-tube boiler has:|hot gases inside the tubes|water inside the tubes|no tubes|steam outside the shell|Babcock and Wilcox is a water-tube boiler.
""", 'Thermal engineering')
rw("""
The ratio of lateral strain to longitudinal strain is:|Poisson's ratio|Young's modulus|bulk modulus|modulus of rigidity|It is about 0.3 for steel.
Failure under repeated loads below the static strength is:|fatigue|creep|yielding|buckling|Creep is slow strain under steady load at high temperature.
The property that lets a metal be drawn into wire is:|ductility|malleability|hardness|brittleness|Malleability lets it be beaten into sheets.
A key is used to:|join a shaft and a hub|hold two plates|seal a joint|support a bearing|It stops relative rotation.
Wear and friction in a journal bearing are cut by:|lubrication|hardening the oil|a higher load|paint|A film of oil separates the surfaces.
""", 'Machine design and strength of materials')
rw("""
The carbon content of mild steel is about:|0.05 to 0.25%|0.8 to 1.2%|2 to 4%|above 4.3%|Cast iron has more than 2% carbon.
The heat treatment that makes steel hard and brittle is:|quenching|annealing|normalising|tempering|Tempering is done after quenching to give back toughness.
In arc welding, the electrode coating mainly:|shields the weld from air|colours the weld|cools the job|holds the plates|It burns to form gas and slag.
The process of making a hole larger with a single-point tool is:|boring|drilling|tapping|reaming|Reaming gives a fine finish to a drilled hole.
In casting, extra metal to feed shrinkage is kept in the:|riser|gate|core|chaplet|It should be the last part to freeze.
A cemented carbide tool is mainly made of:|tungsten carbide|aluminium oxide|high carbon steel|diamond dust only|Cobalt is the usual binder.
Which gauge checks both the upper and lower limits of a hole?|Go/no-go plug gauge|Feeler gauge|Ring gauge|Radius gauge|A ring gauge checks a shaft.
A vernier caliper with 50 divisions on the vernier equal to 49 mm reads to:|0.02 mm|0.1 mm|0.05 mm|0.01 mm|Least count = 1 − 49/50 = 0.02 mm.
""", 'Production engineering')
rw("""
A flywheel in an engine:|smooths changes in speed within a cycle|sets the average speed with load|cools the engine|starts the ignition|The governor controls mean speed when the load changes.
The minimum number of links in a closed kinematic chain with turning pairs is:|4|3|2|5|This is the four-bar chain.
Cavitation in a pump is caused by:|pressure falling to vapour pressure|high discharge pressure|too much oil|cold water|Bubbles form and then collapse on the blades.
Bernoulli's equation is a statement of conservation of:|energy|mass|momentum|volume|It holds for steady, ideal, incompressible flow along a streamline.
The unit of dynamic viscosity in SI is:|Pa·s|m²/s|N/m|stokes|Kinematic viscosity is in m²/s.
A priming operation is needed in a:|centrifugal pump|reciprocating pump|gear pump|screw pump|Air in the casing must be replaced by water.
""", 'Theory of machines and fluid mechanics')
# ---------------------------------------------------------------- RRB JE CBT-2 general parts
rows(['RRBJE'], GA, 'Environment and pollution control', 'Basics of Environment and Pollution Control', """
The gas most responsible for the ozone hole is:|chlorofluorocarbons|carbon dioxide|nitrogen|argon|Chlorine atoms freed by sunlight break ozone.
Acid rain is mainly caused by oxides of:|sulphur and nitrogen|carbon and hydrogen|iron and zinc|calcium|They form sulphuric and nitric acids in rain water.
An electrostatic precipitator removes:|dust particles from flue gas|carbon dioxide|noise|heat|Particles are charged and collected on plates.
The unit of noise level is the:|decibel|hertz|lux|pascal-second|It is a logarithmic scale.
PM2.5 means particles smaller than:|2.5 micrometres|2.5 millimetres|2.5 nanometres|25 micrometres|They can reach deep into the lungs.
A catalytic converter in a car changes carbon monoxide into:|carbon dioxide|carbon|methane|ozone|It also turns nitrogen oxides into nitrogen.
Eutrophication of a lake is caused by excess:|nutrients|oxygen|salt|sand|Algae grow fast and later use up the oxygen.
The Air (Prevention and Control of Pollution) Act was passed in:|1981|1974|1986|1991|The Water Act is of 1974.
The Montreal Protocol deals with:|ozone-depleting substances|greenhouse gas targets|wetlands|trade in wild animals|It was signed in 1987.
Which of these is a renewable source of energy?|Wind|Coal|Petroleum|Natural gas|Fossil fuels take millions of years to form.
Which waste can be turned into compost?|Vegetable peels|Glass|Plastic bags|Batteries|Only biodegradable waste breaks down.
E-waste is harmful because it has:|lead, mercury and cadmium|only iron|sugar|sand|These metals can enter soil and water.
A rise in biochemical oxygen demand of river water shows:|more organic pollution|cleaner water|less bacteria|more oxygen|Microbes use oxygen to break down the waste.
The main greenhouse gas added by human activity is:|carbon dioxide|oxygen|neon|hydrogen|It comes mostly from burning fossil fuels.
The Central Pollution Control Board was set up under the:|Water Act, 1974|Air Act, 1981|Forest Act, 1927|Wildlife Act, 1972|It works under the environment ministry.
Bhopal gas tragedy was caused by the leak of:|methyl isocyanate|chlorine|ammonia|carbon monoxide|It happened on the night of 2–3 December 1984.
The three Rs of waste management are reduce, reuse and:|recycle|remove|release|refuse only|Reducing waste at source comes first.
The layer of the atmosphere with most of the ozone is the:|stratosphere|troposphere|mesosphere|thermosphere|It lies about 15 to 35 km up.
Septic tanks treat sewage mainly by:|anaerobic bacteria|sunlight|chlorine|filtration through cloth|Solids settle and are digested without oxygen.
Minamata disease was caused by:|mercury|lead|arsenic|cadmium|Cadmium caused itai-itai disease.
An environmental impact assessment is done:|before a project starts|after ten years|only after an accident|when a project closes|It helps decide whether and how to go ahead.
World Environment Day is observed on:|5 June|22 April|16 September|22 March|Earth Day is on 22 April.
Which gas in landfills can be used as a fuel?|Methane|Nitrogen|Oxygen|Helium|It forms when waste rots without air.
Scrubbers are used to remove:|gases such as sulphur dioxide|large stones|noise|heat from water|The gas is washed with a liquid.
Turbidity of water is caused by:|suspended particles|dissolved oxygen|low temperature|high pH only|It is measured in NTU.
Which is an indoor air pollutant from cooking with wood?|Carbon monoxide|Helium|Neon|Water vapour only|LPG use lowers this risk.
Chipko movement was started to:|protect trees|save rivers|stop mining of coal|ban plastic|It began in Uttarakhand in the 1970s.
The safe daytime noise limit in residential areas of India is:|55 dB|75 dB|90 dB|30 dB|At night it is 45 dB.
Bioaccumulation means that a pollutant:|builds up in a living body over time|breaks down quickly|floats in air|is lost in urine at once|DDT is the classic example.
The National Green Tribunal has its main bench in:|New Delhi|Bhopal|Pune|Chennai|The other four benches are in these cities and Kolkata.
""")
# ---------------------------------------------------------------- biology for NEET, CUET, teacher exams
rows(['NEET', 'CUET'], 'Biology', 'Human physiology', None, """
The functional unit of the kidney is the:|nephron|neuron|alveolus|sarcomere|Each kidney has about a million nephrons.
Most glucose in the filtrate is reabsorbed in the:|proximal convoluted tubule|loop of Henle|distal tubule|collecting duct|Its cells have a brush border and many mitochondria.
The pacemaker of the human heart is the:|sinoatrial node|atrioventricular node|bundle of His|Purkinje fibres|It has the highest rate of self-excitation.
The first heart sound is made by closing of the:|tricuspid and bicuspid valves|semilunar valves|aorta|vena cava|The second sound comes from the semilunar valves.
Carbon dioxide is carried in blood mostly as:|bicarbonate ions|dissolved gas|carbaminohaemoglobin|carbonic acid|About 70% travels as bicarbonate.
The oxygen–haemoglobin curve is:|sigmoid|a straight line|a parabola|hyperbolic|Binding of one oxygen helps the next to bind.
Bile is stored in the:|gall bladder|liver|pancreas|duodenum|The liver makes it.
Pepsinogen is released by:|chief cells|parietal cells|goblet cells|Kupffer cells|Acid from parietal cells turns it into pepsin.
Intrinsic factor, needed for vitamin B₁₂, is made by:|parietal cells|chief cells|islet cells|Brunner's glands|Its lack leads to pernicious anaemia.
Insulin is secreted by which cells of the islets?|Beta cells|Alpha cells|Delta cells|Acinar cells|Alpha cells secrete glucagon.
The hormone that regulates the day–night cycle is:|melatonin|thyroxine|oxytocin|aldosterone|The pineal gland makes it.
Deficiency of ADH causes:|diabetes insipidus|diabetes mellitus|Addison's disease|goitre|The person passes large volumes of dilute urine.
The gap between two neurons is the:|synaptic cleft|node of Ranvier|axon hillock|myelin sheath|Neurotransmitters cross it.
The part of the brain that controls balance is the:|cerebellum|medulla|hypothalamus|thalamus|The medulla controls breathing and heartbeat.
The contractile unit of a muscle fibre is the:|sarcomere|myofibril|actin filament|motor unit|It is the part between two Z lines.
During muscle contraction, which band shortens?|I band|A band|both A and I bands|the Z line|The A band keeps its length.
The ion that binds troponin to start contraction is:|calcium|sodium|chloride|magnesium|The sarcoplasmic reticulum releases it.
Rods in the retina help in:|dim light vision|colour vision|sharp daylight vision|eye movement|Cones give colour vision.
The largest gland of the human body is the:|liver|pancreas|thyroid|pituitary|It weighs about 1.2 to 1.5 kg.
Universal donor blood group is:|O negative|AB positive|A positive|B negative|It has no A, B or Rh antigen on the red cells.
The total lung volume left after the hardest breath out is the:|residual volume|tidal volume|vital capacity|expiratory reserve|It is about 1.1 to 1.2 litres.
""")
rows(['NEET', 'CUET'], 'Biology', 'Genetics', None, """
The phenotypic ratio in the F₂ of a dihybrid cross is:|9 : 3 : 3 : 1|3 : 1|1 : 2 : 1|1 : 1 : 1 : 1|The two pairs of alleles sort independently.
A test cross is made with a plant that is:|homozygous recessive|homozygous dominant|heterozygous|of unknown genotype on both sides|It shows the genotype of the other parent.
Pink flowers in the F₁ of snapdragon show:|incomplete dominance|codominance|epistasis|linkage|Neither red nor white is fully dominant.
ABO blood groups show codominance and:|multiple alleles|polygenic control|sex linkage|pleiotropy only|Three alleles exist, but a person has only two.
Haemophilia is a disorder that is:|X-linked recessive|autosomal dominant|Y-linked|mitochondrial|Males are affected much more often.
A person with Down's syndrome has an extra chromosome:|21|18|13|X|The total number is 47.
Turner's syndrome has the karyotype:|45, X|47, XXY|47, XYY|46, XX|Klinefelter's syndrome is 47, XXY.
In sickle-cell anaemia, glutamic acid is replaced by:|valine|lysine|glycine|alanine|This happens at the sixth position of the beta chain.
The backbone of a DNA strand is made of:|sugar and phosphate|bases|amino acids|hydrogen bonds|Bases pair in the middle.
If a DNA molecule has 20% adenine, its cytosine content is:|30%|20%|40%|60%|A + T = 40%, so G + C = 60% and C is 30%.
RNA is made from DNA by the process of:|transcription|translation|replication|transformation|RNA polymerase carries it out.
The start codon is:|AUG|UAA|UGA|UAG|It codes for methionine.
Which of these is a stop codon?|UAA|AUG|UUU|GGG|UAG and UGA are the other two.
In the lac operon, lactose acts as the:|inducer|repressor|promoter|operator|It binds the repressor and frees the operator.
Okazaki fragments are joined by:|DNA ligase|helicase|primase|topoisomerase|They form on the lagging strand.
The Hershey–Chase experiment proved that:|DNA is the genetic material|RNA makes protein|proteins are genes|DNA is single-stranded|They used viruses labelled with ³²P and ³⁵S.
Crossing over takes place in:|pachytene|leptotene|zygotene|diakinesis|It happens between non-sister chromatids.
The Human Genome Project found about how many genes in humans in its first reports?|30,000|3,000|3,00,000|1,00,000|NCERT gives about 30,000; later counts are lower.
DNA fingerprinting uses regions called:|VNTRs|exons|codons|plasmids|They vary in number between people.
""")
rows(['NEET', 'CUET'], 'Biology', 'Reproduction', None, """
Double fertilisation is seen in:|angiosperms|gymnosperms|bryophytes|pteridophytes|One male gamete joins the egg and the other joins the polar nuclei.
The endosperm of a typical angiosperm is:|triploid|haploid|diploid|tetraploid|It forms from one male gamete and two polar nuclei.
A typical embryo sac at maturity is:|7-celled and 8-nucleate|8-celled and 8-nucleate|7-celled and 7-nucleate|4-celled|The central cell has two polar nuclei.
Pollen grains can last as fossils because of:|sporopollenin|cellulose|pectin|lignin|It forms the exine and resists strong chemicals.
Transfer of pollen to the stigma of another flower on the same plant is:|geitonogamy|autogamy|xenogamy|cleistogamy|Genetically it is like self-pollination.
Fertilisation in humans takes place in the:|ampulla of the fallopian tube|uterus|ovary|cervix|The embryo then moves to the uterus.
The hormone detected in pregnancy tests is:|hCG|FSH|LH|prolactin|The placenta secretes it.
Ovulation is set off by a surge of:|LH|progesterone|oxytocin|prolactin|It happens around day 14 of a 28-day cycle.
Sperms gain motility in the:|epididymis|testis|prostate|urethra|They are stored there too.
The acrosome of a sperm has:|enzymes|mitochondria|the nucleus|the tail fibres|They help the sperm enter the egg.
The corpus luteum secretes mainly:|progesterone|testosterone|FSH|relaxin only|It keeps the lining of the uterus ready.
Copper-T prevents pregnancy mainly by:|reducing sperm motility|stopping ovulation|blocking the vas deferens|removing the uterus|Copper ions act on sperms.
The first milk, rich in antibodies, is:|colostrum|casein|lactose|whey|It has IgA.
Spermatogenesis from one primary spermatocyte gives how many sperms?|4|1|2|8|One primary oocyte gives only one ovum.
""")
rows(['NEET', 'CUET'], 'Biology', 'Cell biology', None, """
The fluid mosaic model of the cell membrane was given by:|Singer and Nicolson|Watson and Crick|Schleiden and Schwann|Robertson|They proposed it in 1972.
The powerhouse of the cell is the:|mitochondrion|ribosome|lysosome|Golgi body|It makes most of the ATP.
Protein synthesis takes place on:|ribosomes|lysosomes|centrioles|vacuoles|Ribosomes have no membrane.
Which organelle has its own DNA?|Chloroplast|Golgi body|Lysosome|Ribosome|Mitochondria have their own DNA too.
Chromosomes line up at the equator during:|metaphase|prophase|anaphase|telophase|Sister chromatids separate in anaphase.
DNA is replicated in which phase of the cell cycle?|S phase|G₁ phase|G₂ phase|M phase|The DNA content doubles from 2C to 4C.
Meiosis produces cells with:|half the chromosome number|double the number|the same number|no chromosomes|It keeps the number constant from one generation to the next.
Prokaryotic ribosomes are of the type:|70S|80S|60S|40S|They have 50S and 30S parts.
The cell wall of fungi has:|chitin|cellulose|peptidoglycan|lignin|Bacterial walls have peptidoglycan.
Enzymes are mostly:|proteins|fats|sugars|vitamins|A few RNA molecules, called ribozymes, also act as enzymes.
A competitive inhibitor of an enzyme:|raises Km and leaves Vmax unchanged|lowers Vmax only|lowers Km|destroys the enzyme|More substrate can overcome it.
The bond between two amino acids is a:|peptide bond|glycosidic bond|ester bond|hydrogen bond|Water is lost when it forms.
""")
rows(['NEET', 'CUET'], 'Biology', 'Plant physiology', None, """
The light reaction of photosynthesis takes place in the:|thylakoid membrane|stroma|cytoplasm|outer membrane|The Calvin cycle works in the stroma.
The first stable product of the C₄ pathway is:|oxaloacetic acid|3-phosphoglyceric acid|pyruvic acid|glucose|3-PGA is the first product in C₃ plants.
Kranz anatomy is found in:|C₄ plants|C₃ plants|all succulents|water plants|Maize and sugarcane are examples.
The enzyme that fixes carbon dioxide in the Calvin cycle is:|RuBisCO|PEP carboxylase|ATP synthase|nitrogenase|It is the most abundant enzyme on Earth.
The oxygen released in photosynthesis comes from:|water|carbon dioxide|glucose|chlorophyll|Water is split in photosystem II.
Net gain of ATP in glycolysis from one glucose is:|2|4|36|8|Four are made and two are used.
The Krebs cycle takes place in the:|mitochondrial matrix|cytoplasm|stroma|inner membrane only|Glycolysis is in the cytoplasm.
The respiratory quotient of carbohydrates is:|1.0|0.7|0.9|1.4|For fats it is about 0.7.
The hormone that causes stomata to close in dry conditions is:|abscisic acid|auxin|gibberellin|cytokinin|It is called the stress hormone.
Fruit ripening is speeded up by:|ethylene|auxin|abscisic acid|gibberellin|It is a gas.
Bolting in rosette plants is caused by:|gibberellins|cytokinins|ethylene|abscisic acid|The stem grows fast just before flowering.
Apical dominance is due to:|auxin|cytokinin|ethylene|gibberellin|Cutting the tip lets side buds grow.
""")
rows(['NEET', 'CUET'], 'Biology', 'Ecology', None, """
A relation in which both species gain is:|mutualism|commensalism|parasitism|amensalism|Lichens are an example.
The pyramid of energy is always:|upright|inverted|spindle-shaped|flat|Energy is lost at each step.
About how much energy passes from one trophic level to the next?|10%|1%|50%|90%|This is Lindeman's rule.
The logistic growth curve of a population is:|S-shaped|J-shaped|a straight line|bell-shaped|The environment has a carrying capacity.
"Two species competing for the same resources cannot live together for long" is:|Gause's principle|Allen's rule|Lindeman's rule|Hardy–Weinberg law|It is also called competitive exclusion.
Primary productivity is highest among these in:|tropical rainforest|desert|tundra|open ocean per unit area|Warmth, light and water are plentiful.
The first species to settle on bare rock is usually:|lichens|ferns|grasses|shrubs|They are pioneer species in a xerarch succession.
In-situ conservation includes:|national parks|seed banks|zoos|botanical gardens|The others are ex-situ methods.
The species–area relationship on a log scale is:|a straight line|a circle|a parabola|a sine curve|Humboldt first noted the relation.
Keystone species are those that:|have a large effect for their number|are the most numerous|are always plants|live only in water|Losing them changes the whole community.
""")
rows(['NEET', 'CUET'], 'Biology', 'Biotechnology', None, """
Restriction enzymes cut DNA at:|specific base sequences|random places|only the ends|the sugar only|EcoRI cuts within GAATTC.
The enzyme used in PCR that withstands heat is:|Taq polymerase|DNA ligase|reverse transcriptase|EcoRI|It comes from Thermus aquaticus.
The correct order of steps in a PCR cycle is:|denaturation, annealing, extension|annealing, extension, denaturation|extension, denaturation, annealing|annealing, denaturation, extension|About 30 cycles give a billion copies.
In gel electrophoresis, DNA moves towards the:|anode|cathode|centre|wells|DNA has a negative charge.
Bt cotton is resistant to:|bollworms|drought|weeds|fungi only|The cry genes come from Bacillus thuringiensis.
The first human insulin made by recombinant DNA was sold under the name:|Humulin|Golden rice|Dolly|Covaxin|Eli Lilly made it in bacteria in 1983.
The first gene therapy, in 1990, treated deficiency of:|adenosine deaminase|insulin|factor VIII|growth hormone|It was given to a four-year-old girl.
A plasmid is:|a small circular DNA outside the chromosome|a protein|a virus coat|a type of RNA only|It is used as a cloning vector.
""")
rows(['NEET', 'CUET'], 'Biology', 'Human health and disease', None, """
Malaria is caused by:|Plasmodium|Entamoeba|Wuchereria|Leishmania|The female Anopheles mosquito carries it.
The confirming test for typhoid is the:|Widal test|ELISA|Mantoux test|biopsy|NCERT names it; blood culture is used in practice.
HIV mainly attacks:|helper T cells|red blood cells|B cells|platelets|Its number falls and immunity drops.
The antibody that crosses the placenta is:|IgG|IgM|IgA|IgE|It protects the newborn for some months.
Allergies involve which antibody?|IgE|IgG|IgA|IgD|Mast cells release histamine.
A vaccine gives:|active immunity|passive immunity|innate immunity|no memory|The body makes its own antibodies and memory cells.
The spread of cancer cells to other parts of the body is:|metastasis|contact inhibition|apoptosis|mutation|It is the most feared property of malignant tumours.
Morphine is obtained from:|Papaver somniferum|Cannabis sativa|Erythroxylum coca|Atropa belladonna|It is taken from the latex of the poppy.
""")
rows(['NEET', 'CUET'], 'Biology', 'Diversity of life', None, """
The five-kingdom classification was given by:|R. H. Whittaker|Linnaeus|Haeckel|Bentham and Hooker|He proposed it in 1969.
Organisms without a cell wall among bacteria are:|mycoplasma|cyanobacteria|archaebacteria|actinomycetes|They are the smallest known cells.
Which group is called the amphibians of the plant kingdom?|Bryophytes|Pteridophytes|Gymnosperms|Algae|They need water for fertilisation.
Naked seeds are found in:|gymnosperms|angiosperms|bryophytes|pteridophytes|The ovules are not enclosed in an ovary.
Agar is obtained from:|Gelidium|Chlorella|Volvox|Sargassum|Gracilaria is another source.
A water vascular system is found in:|echinoderms|arthropods|molluscs|annelids|It helps in movement and feeding.
The largest phylum of animals is:|Arthropoda|Mollusca|Chordata|Porifera|Over two-thirds of named species belong to it.
Flame cells are the excretory structures of:|flatworms|earthworms|insects|sponges|Insects have Malpighian tubules.
A cold-blooded animal with a four-chambered heart is the:|crocodile|frog|shark|lizard|Other reptiles mostly have three chambers.
Viroids differ from viruses in having:|only RNA without a protein coat|only protein|DNA and RNA|a cell wall|T. O. Diener found them in 1971.
""")
# ---------------------------------------------------------------- languages
rows(['UPPC', 'RPAPO', 'CTET', 'REET', 'UPTET', 'HTET', 'DSSSBT', 'UPPET'], HI, 'Hindi grammar', None, """
"समुद्र" का पर्यायवाची शब्द कौन-सा है?|जलधि|जलद|जलज|जलचर|जलद का अर्थ बादल और जलज का अर्थ कमल है
"बादल" का पर्यायवाची शब्द कौन-सा है?|वारिद|वारिज|वारिधि|वारि|वारिज का अर्थ कमल और वारिधि का अर्थ समुद्र है
"चंद्रमा" का पर्यायवाची शब्द कौन-सा है?|सुधाकर|दिवाकर|प्रभाकर|भास्कर|शेष तीनों शब्द सूर्य के लिए आते हैं
"पक्षी" का पर्यायवाची शब्द कौन-सा है?|विहग|विटप|विपिन|विवर|विहग और खग पक्षी के पर्यायवाची हैं
"पर्वत" का पर्यायवाची शब्द कौन-सा है?|भूधर|भूतल|भूपति|भूसुर|भूधर का अर्थ है पृथ्वी को धारण करने वाला
"स्थूल" का विलोम शब्द क्या है?|सूक्ष्म|मोटा|विशाल|भारी|स्थूल का अर्थ मोटा और सूक्ष्म का अर्थ बारीक है
"अनुकूल" का विलोम शब्द क्या है?|प्रतिकूल|अनुरूप|सहायक|उचित|प्रतिकूल का अर्थ है विपरीत
"सजीव" का विलोम शब्द क्या है?|निर्जीव|जीवंत|प्राणी|अमर|निर्जीव में प्राण नहीं होते
"आय" का विलोम शब्द क्या है?|व्यय|लाभ|वेतन|धन|आय का अर्थ आमदनी और व्यय का अर्थ खर्च है
"ज्ञानी" का विलोम शब्द क्या है?|अज्ञानी|विद्वान|पंडित|चतुर|"अ" उपसर्ग से विपरीत अर्थ बनता है
"नीरस" का विलोम शब्द क्या है?|सरस|विरस|फीका|कठोर|सरस का अर्थ है रस से भरा
"रमेश" का सही संधि विच्छेद क्या है?|रमा + ईश|रम + ईश|रमे + श|रमा + एश|आ + ई = ए, यह गुण संधि है
"सूर्योदय" का सही संधि विच्छेद क्या है?|सूर्य + उदय|सूर्यो + दय|सूर्य + ओदय|सूर + योदय|अ + उ = ओ, यह गुण संधि है
"जगन्नाथ" का सही संधि विच्छेद क्या है?|जगत् + नाथ|जगन् + नाथ|जग + नाथ|जगत + अनाथ|त् के बाद न आने पर त् का न् हो जाता है
"निर्बल" में कौन-सी संधि है?|विसर्ग संधि|यण संधि|दीर्घ संधि|अयादि संधि|निः + बल = निर्बल
"नयन" में कौन-सी संधि है?|अयादि संधि|यण संधि|गुण संधि|वृद्धि संधि|ने + अन में ए का अय् हो जाता है
"स्वागत" का सही संधि विच्छेद क्या है?|सु + आगत|स्व + आगत|स्वा + गत|सु + अगत|उ के बाद आ आने पर उ का व् होता है
"पंचवटी" में कौन-सा समास है?|द्विगु समास|द्वंद्व समास|कर्मधारय समास|तत्पुरुष समास|पाँच वटों का समूह
"प्रतिदिन" में कौन-सा समास है?|अव्ययीभाव समास|तत्पुरुष समास|द्वंद्व समास|बहुव्रीहि समास|"प्रति" अव्यय है
"लंबोदर" में कौन-सा समास है?|बहुव्रीहि समास|द्विगु समास|द्वंद्व समास|अव्ययीभाव समास|लंबा है उदर जिसका, अर्थात गणेश
"रसोईघर" में कौन-सा समास है?|तत्पुरुष समास|द्वंद्व समास|द्विगु समास|अव्ययीभाव समास|रसोई के लिए घर
"दाल-रोटी" में कौन-सा समास है?|द्वंद्व समास|कर्मधारय समास|द्विगु समास|बहुव्रीहि समास|दाल और रोटी
"उपकार" शब्द में उपसर्ग कौन-सा है?|उप|उ|कार|उपक|उप + कार
"दुर्गम" शब्द में उपसर्ग कौन-सा है?|दुर्|दु|दुर्ग|गम|दुर् + गम
"घबराहट" शब्द में प्रत्यय कौन-सा है?|आहट|हट|ट|घबरा|घबरा + आहट
"बचपन" शब्द में प्रत्यय कौन-सा है?|पन|न|बच|चपन|बच्चा + पन
"भारतीय" शब्द में प्रत्यय कौन-सा है?|ईय|य|तीय|भार|भारत + ईय
"नाक कटना" मुहावरे का अर्थ क्या है?|इज़्ज़त जाना|चोट लगना|साँस रुकना|नाराज़ होना|बदनामी होने पर इसका प्रयोग होता है
"कान भरना" मुहावरे का अर्थ क्या है?|चुगली करना|गाना सुनाना|कान साफ़ करना|ध्यान देना|किसी के विरुद्ध भड़काने को कहते हैं
"आग बबूला होना" मुहावरे का अर्थ क्या है?|बहुत क्रोधित होना|जल जाना|डर जाना|थक जाना|अधिक गुस्से के लिए यह आता है
"दाँत खट्टे करना" मुहावरे का अर्थ क्या है?|पराजित करना|खट्टा खिलाना|मज़ाक करना|दाँत निकालना|युद्ध या खेल में हराने को कहते हैं
"पहाड़ टूट पड़ना" मुहावरे का अर्थ क्या है?|भारी विपत्ति आना|भूकंप आना|काम पूरा होना|यात्रा करना|अचानक बड़ा दुख आने पर कहते हैं
"एक पंथ दो काज" लोकोक्ति का अर्थ क्या है?|एक काम से दो लाभ|दो रास्ते पर चलना|काम अधूरा छोड़ना|दो लोगों का झगड़ा|एक ही प्रयास से दो काम पूरे होना
"नाच न जाने आँगन टेढ़ा" लोकोक्ति का अर्थ क्या है?|अपनी कमी का दोष दूसरे पर डालना|नाच सीखना|आँगन ठीक करना|मेहनत करना|अयोग्य व्यक्ति साधन को दोष देता है
"ऊँट के मुँह में जीरा" लोकोक्ति का अर्थ क्या है?|आवश्यकता से बहुत कम|बहुत अधिक खाना|जानवर पालना|मसाले का स्वाद|बड़ी ज़रूरत के सामने बहुत थोड़ी चीज़
जो ईश्वर में विश्वास रखता हो, उसके लिए एक शब्द क्या है?|आस्तिक|नास्तिक|साधु|तपस्वी|नास्तिक इसका विलोम है
जिसकी उपमा न हो, उसके लिए एक शब्द क्या है?|अनुपम|अद्भुत|अनंत|अमूल्य|अनुपम का अर्थ है जिसकी तुलना न हो सके
जो कम बोलता हो, उसके लिए एक शब्द क्या है?|मितभाषी|वाचाल|मौन|मृदुभाषी|वाचाल अधिक बोलने वाले को कहते हैं
जो सब कुछ जानता हो, उसके लिए एक शब्द क्या है?|सर्वज्ञ|अल्पज्ञ|विशेषज्ञ|कृतज्ञ|सर्व + ज्ञ
जहाँ पहुँचना कठिन हो, उसके लिए एक शब्द क्या है?|दुर्गम|सुगम|अगम्य|निर्जन|अगम्य वह है जहाँ पहुँचा ही न जा सके
उपकार को मानने वाला क्या कहलाता है?|कृतज्ञ|कृतघ्न|दानी|उदार|कृतघ्न उपकार भूल जाता है
इनमें से शुद्ध वर्तनी वाला शब्द चुनिए।|अतिथि|अतिथी|अतीथि|अतिथिः|सही रूप अतिथि है
इनमें से शुद्ध वर्तनी वाला शब्द चुनिए।|परीक्षा|परिक्षा|परीछा|परिक्छा|परि + ईक्षा = परीक्षा
इनमें से शुद्ध वर्तनी वाला शब्द चुनिए।|श्रीमती|श्रीमति|श्रिमती|श्रीमत्ती|सही रूप श्रीमती है
इनमें से शुद्ध वर्तनी वाला शब्द चुनिए।|निरोग|नीरोगि|निरोज|निरौग|व्याकरण में नीरोग भी शुद्ध माना जाता है, पर दिए विकल्पों में निरोग ठीक है
"मैंने पत्र लिखा" वाक्य किस वाच्य में है?|कर्तृवाच्य|कर्मवाच्य|भाववाच्य|इनमें से कोई नहीं|कर्ता के साथ क्रिया सीधे आई है
"मुझसे चला नहीं जाता" वाक्य किस वाच्य में है?|भाववाच्य|कर्तृवाच्य|कर्मवाच्य|इनमें से कोई नहीं|क्रिया अकर्मक है और भाव प्रधान है
"वह धीरे-धीरे चलता है" में "धीरे-धीरे" क्या है?|क्रियाविशेषण|विशेषण|संज्ञा|सर्वनाम|यह चलने की रीति बताता है
"काला घोड़ा दौड़ रहा है" में "काला" क्या है?|गुणवाचक विशेषण|संख्यावाचक विशेषण|सर्वनाम|क्रियाविशेषण|यह घोड़े का रंग बताता है
"कोई आ रहा है" में "कोई" कौन-सा सर्वनाम है?|अनिश्चयवाचक|निश्चयवाचक|प्रश्नवाचक|संबंधवाचक|व्यक्ति निश्चित नहीं है
"जो करेगा सो भरेगा" में "जो...सो" कौन-सा सर्वनाम है?|संबंधवाचक|निजवाचक|पुरुषवाचक|प्रश्नवाचक|ये दो उपवाक्यों को जोड़ते हैं
"आँख" शब्द का तत्सम रूप क्या है?|अक्षि|अग्नि|अंश|अक्षर|आँख तद्भव शब्द है
"आग" शब्द का तत्सम रूप क्या है?|अग्नि|अंगार|अनल|आतप|आग शब्द अग्नि से बना है
"रात" शब्द का तत्सम रूप क्या है?|रात्रि|रजनी|निशा|यामिनी|रजनी और निशा पर्यायवाची हैं, तत्सम मूल रूप नहीं
हिंदी में मूल स्वर कितने माने जाते हैं, यदि "ऋ" को भी गिनें?|11|10|13|16|अ, आ, इ, ई, उ, ऊ, ऋ, ए, ऐ, ओ, औ
हास्य रस का स्थायी भाव क्या है?|हास|रति|उत्साह|जुगुप्सा|जुगुप्सा वीभत्स रस का स्थायी भाव है
श्रृंगार रस का स्थायी भाव क्या है?|रति|शोक|भय|क्रोध|प्रेम का भाव रति कहलाता है
"कनक कनक ते सौ गुनी" में कौन-सा अलंकार है?|यमक|उपमा|अनुप्रास|अतिशयोक्ति|कनक दो बार अलग-अलग अर्थ में आया है
जहाँ एक वस्तु की तुलना दूसरी से "सा, सी, जैसा" शब्दों से हो, वहाँ कौन-सा अलंकार होता है?|उपमा|रूपक|यमक|श्लेष|ये तुलना बताने वाले वाचक शब्द हैं
चौपाई के प्रत्येक चरण में कितनी मात्राएँ होती हैं?|16|11|13|24|यह सम मात्रिक छंद है
"मीरा गीत गाती है" वाक्य में कर्म क्या है?|गीत|मीरा|गाती|है|"क्या गाती है" का उत्तर गीत है
"यद्यपि वह गरीब है तथापि ईमानदार है" कैसा वाक्य है?|मिश्र वाक्य|सरल वाक्य|संयुक्त वाक्य|आज्ञावाचक वाक्य|एक प्रधान और एक आश्रित उपवाक्य है
"सूरज निकला और पक्षी चहचहाने लगे" कैसा वाक्य है?|संयुक्त वाक्य|सरल वाक्य|मिश्र वाक्य|प्रश्नवाचक वाक्य|दो स्वतंत्र उपवाक्य "और" से जुड़े हैं
"घोड़ा" शब्द का बहुवचन क्या है?|घोड़े|घोड़ा|घोड़ियाँ|घोड़ाएँ|आकारांत पुल्लिंग शब्द में आ का ए होता है
"नेता" शब्द का स्त्रीलिंग रूप क्या है?|नेत्री|नेतिन|नेताइन|नेतानी|जैसे अभिनेता का अभिनेत्री
""")
for it in ITEMS:   # drop a debatable spelling item
    pass
ITEMS[:] = [x for x in ITEMS if 'नीरोग भी शुद्ध' not in x['m']]
rows(['MAHATET', 'MPSCC'], 'Marathi', 'मराठी व्याकरण', 'Marathi', """
"सूर्य" या शब्दाचा समानार्थी शब्द कोणता?|रवी|शशी|धरा|नभ|शशी म्हणजे चंद्र.
"पाणी" या शब्दाचा समानार्थी शब्द कोणता?|जल|अनल|अनिल|धरणी|अनल म्हणजे अग्नी.
"झाड" या शब्दाचा समानार्थी शब्द कोणता?|वृक्ष|वेल|पान|मूळ|वृक्ष आणि तरू हे समानार्थी शब्द आहेत.
"आकाश" या शब्दाचा समानार्थी शब्द कोणता?|गगन|धरा|सागर|सरिता|गगन, नभ आणि अंबर हे समानार्थी आहेत.
"आई" या शब्दाचा समानार्थी शब्द कोणता?|माता|कन्या|भगिनी|भार्या|जननी हाही समानार्थी शब्द आहे.
"फूल" या शब्दाचा समानार्थी शब्द कोणता?|सुमन|पर्ण|फळ|बीज|पुष्प हाही समानार्थी शब्द आहे.
"दिवस" या शब्दाचा विरुद्धार्थी शब्द कोणता?|रात्र|सकाळ|वार|पहाट|रात्र हा विरुद्धार्थी शब्द आहे.
"सुख" या शब्दाचा विरुद्धार्थी शब्द कोणता?|दुःख|आनंद|समाधान|हर्ष|आनंद हा समानार्थी शब्द आहे.
"उंच" या शब्दाचा विरुद्धार्थी शब्द कोणता?|ठेंगणा|मोठा|लांब|रुंद|उंच म्हणजे जास्त उंचीचा.
"नवीन" या शब्दाचा विरुद्धार्थी शब्द कोणता?|जुना|ताजा|कोरा|सुंदर|जुना म्हणजे पूर्वीचा.
"स्वातंत्र्य" या शब्दाचा विरुद्धार्थी शब्द कोणता?|पारतंत्र्य|स्वराज्य|मुक्ती|सत्ता|पारतंत्र्य म्हणजे दुसऱ्याच्या अधीन असणे.
"स्वदेश" या शब्दाचा विरुद्धार्थी शब्द कोणता?|परदेश|मायदेश|गाव|राज्य|स्व आणि पर हे विरुद्ध आहेत.
मराठीत शब्दांच्या एकूण जाती किती मानल्या जातात?|आठ|पाच|सहा|दहा|चार विकारी आणि चार अविकारी.
"राम शाळेत जातो" या वाक्यातील क्रियापद कोणते?|जातो|राम|शाळेत|यापैकी नाही|क्रिया दाखवणारा शब्द म्हणजे क्रियापद.
"सुंदर मुलगी गाते" या वाक्यातील विशेषण कोणते?|सुंदर|मुलगी|गाते|यापैकी नाही|विशेषण नामाबद्दल अधिक माहिती देते.
"तो हळू चालतो" या वाक्यातील क्रियाविशेषण कोणते?|हळू|तो|चालतो|यापैकी नाही|हळू हा शब्द चालण्याची रीत सांगतो.
"मी, तू, तो" हे शब्द कोणत्या जातीचे आहेत?|सर्वनाम|नाम|विशेषण|अव्यय|ही पुरुषवाचक सर्वनामे आहेत.
"गोडवा" हे कोणत्या प्रकारचे नाम आहे?|भाववाचक नाम|विशेषनाम|सामान्यनाम|समूहवाचक नाम|ते गुणाचे नाव आहे.
"गोदावरी" हे कोणत्या प्रकारचे नाम आहे?|विशेषनाम|सामान्यनाम|भाववाचक नाम|धातुसाधित नाम|ते एका विशिष्ट नदीचे नाव आहे.
"आणि" हे कोणते अव्यय आहे?|उभयान्वयी अव्यय|शब्दयोगी अव्यय|केवलप्रयोगी अव्यय|क्रियाविशेषण अव्यय|ते दोन शब्द किंवा वाक्ये जोडते.
"अरेरे!" हे कोणते अव्यय आहे?|केवलप्रयोगी अव्यय|उभयान्वयी अव्यय|शब्दयोगी अव्यय|क्रियाविशेषण अव्यय|ते मनातील भावना दाखवते.
"टेबलाखाली" यातील "खाली" हे कोणते अव्यय आहे?|शब्दयोगी अव्यय|उभयान्वयी अव्यय|केवलप्रयोगी अव्यय|यापैकी नाही|ते नामाला जोडून येते.
"विद्यार्थी" या शब्दाचा योग्य संधिविग्रह कोणता?|विद्या + अर्थी|विद्य + अर्थी|विद्या + आर्थी|विद + यार्थी|आ + अ = आ, ही दीर्घ संधी आहे.
"सूर्यास्त" या शब्दाचा योग्य संधिविग्रह कोणता?|सूर्य + अस्त|सूर्या + स्त|सूर्य + आस्त|सूर + यास्त|अ + अ = आ.
"महोत्सव" या शब्दाचा योग्य संधिविग्रह कोणता?|महा + उत्सव|मह + उत्सव|महो + त्सव|महा + ओत्सव|आ + उ = ओ.
"गणेश" या शब्दाचा योग्य संधिविग्रह कोणता?|गण + ईश|गणे + श|गणा + ईश|गण + एश|अ + ई = ए.
"आईवडील" हा कोणता समास आहे?|द्वंद्व समास|द्विगू समास|अव्ययीभाव समास|बहुव्रीही समास|आई आणि वडील, दोन्ही पदे प्रधान आहेत.
"त्रिकोण" हा कोणता समास आहे?|द्विगू समास|द्वंद्व समास|अव्ययीभाव समास|तत्पुरुष समास|पहिले पद संख्यावाचक आहे.
"दररोज" हा कोणता समास आहे?|अव्ययीभाव समास|द्वंद्व समास|द्विगू समास|बहुव्रीही समास|पहिले पद प्रधान आणि अव्यय आहे.
"राजपुत्र" हा कोणता समास आहे?|तत्पुरुष समास|द्वंद्व समास|द्विगू समास|अव्ययीभाव समास|राजाचा पुत्र, दुसरे पद प्रधान आहे.
"मुलगा" या शब्दाचे अनेकवचन कोणते?|मुलगे|मुलगी|मुली|मुलांनी|आकारान्त पुल्लिंगी नामाचे अनेकवचन एकारान्त होते.
"झाड" या शब्दाचे अनेकवचन कोणते?|झाडे|झाडी|झाडा|झाडांना|नपुंसकलिंगी नामाचे अनेकवचन एकारान्त होते.
"शिक्षक" या शब्दाचे स्त्रीलिंगी रूप कोणते?|शिक्षिका|शिक्षकी|शिक्षका|शिक्षकीण|लेखक, लेखिका याप्रमाणे.
"राजा" या शब्दाचे स्त्रीलिंगी रूप कोणते?|राणी|राजी|राजकन्या|राजाणी|राजकन्या म्हणजे राजाची मुलगी.
"मी आंबा खाल्ला" या वाक्याचा काळ कोणता?|भूतकाळ|वर्तमानकाळ|भविष्यकाळ|यापैकी नाही|क्रिया घडून गेली आहे.
"ती उद्या येईल" या वाक्याचा काळ कोणता?|भविष्यकाळ|वर्तमानकाळ|भूतकाळ|यापैकी नाही|क्रिया पुढे घडणार आहे.
"राम आंबा खातो" या वाक्यातील प्रयोग कोणता?|कर्तरी प्रयोग|कर्मणी प्रयोग|भावे प्रयोग|यापैकी नाही|क्रियापद कर्त्याप्रमाणे बदलते.
"रामाने आंबा खाल्ला" या वाक्यातील प्रयोग कोणता?|कर्मणी प्रयोग|कर्तरी प्रयोग|भावे प्रयोग|यापैकी नाही|क्रियापद कर्माप्रमाणे बदलते.
"हात वर करणे" या वाक्प्रचाराचा अर्थ कोणता?|जबाबदारी नाकारणे|व्यायाम करणे|नमस्कार करणे|आशीर्वाद देणे|मदत करण्यास नकार देणे असा अर्थ आहे.
"डोळे उघडणे" या वाक्प्रचाराचा अर्थ कोणता?|सत्य परिस्थिती कळणे|झोपेतून उठणे|डोळे दुखणे|आश्चर्य वाटणे|चूक लक्षात येणे असा अर्थ आहे.
"पाठ दाखवणे" या वाक्प्रचाराचा अर्थ कोणता?|पळून जाणे|धडा शिकवणे|मदत करणे|वाचन करणे|संकटात पळ काढणे असा अर्थ आहे.
"कानाडोळा करणे" या वाक्प्रचाराचा अर्थ कोणता?|दुर्लक्ष करणे|लक्ष देणे|ऐकणे|रागावणे|मुद्दाम लक्ष न देणे असा अर्थ आहे.
"अति तेथे माती" या म्हणीचा अर्थ कोणता?|कोणत्याही गोष्टीचा अतिरेक वाईट असतो|माती फार उपयोगी असते|कष्टाने फळ मिळते|पैसा वाईट असतो|मर्यादा पाळावी असा उपदेश आहे.
"उथळ पाण्याला खळखळाट फार" या म्हणीचा अर्थ कोणता?|कमी ज्ञान असणारा जास्त दिखावा करतो|नदीला पूर येतो|पाणी जपून वापरावे|शांत माणूस धोकादायक असतो|ज्ञानी माणूस शांत असतो.
"नाचता येईना अंगण वाकडे" या म्हणीचा अर्थ कोणता?|स्वतःचा दोष दुसऱ्यावर ढकलणे|नाच शिकणे|अंगण झाडणे|आनंद साजरा करणे|आपली उणीव झाकण्यासाठी कारण सांगणे.
"ज्याला शत्रू नाही असा" यासाठी एक शब्द कोणता?|अजातशत्रू|अजिंक्य|निर्भय|अमर|अजिंक्य म्हणजे जिंकता न येणारा.
"कधीही न मरणारा" यासाठी एक शब्द कोणता?|अमर|अजर|अपार|अनंत|अजर म्हणजे म्हातारा न होणारा.
"कमी बोलणारा" यासाठी एक शब्द कोणता?|मितभाषी|बोलका|वाचाळ|अबोल|वाचाळ म्हणजे जास्त बोलणारा.
"दररोज प्रसिद्ध होणारे" यासाठी एक शब्द कोणता?|दैनिक|साप्ताहिक|मासिक|वार्षिक|साप्ताहिक आठवड्यातून एकदा प्रसिद्ध होते.
"लिहिता वाचता न येणारा" यासाठी एक शब्द कोणता?|निरक्षर|साक्षर|अडाणी नसलेला|विद्वान|साक्षर हा विरुद्धार्थी शब्द आहे.
शुद्ध शब्द ओळखा.|आशीर्वाद|आर्शीवाद|आशिर्वाद|आशीरवाद|आशीर्वाद हे शुद्ध रूप आहे.
शुद्ध शब्द ओळखा.|परीक्षा|परिक्षा|परीक्शा|परिक्क्षा|परि + ईक्षा = परीक्षा.
"तू अभ्यास कर" हे कोणत्या प्रकारचे वाक्य आहे?|आज्ञार्थी|प्रश्नार्थी|उद्गारार्थी|संकेतार्थी|आज्ञा किंवा विनंती दाखवते.
"तुझे नाव काय?" हे कोणत्या प्रकारचे वाक्य आहे?|प्रश्नार्थी|आज्ञार्थी|विधानार्थी|उद्गारार्थी|वाक्यात प्रश्न विचारला आहे.
"जर पाऊस पडला, तर पीक येईल" हे कोणत्या प्रकारचे वाक्य आहे?|संकेतार्थी|आज्ञार्थी|उद्गारार्थी|प्रश्नार्थी|एक गोष्ट दुसरीवर अवलंबून आहे.
"ज्ञानेश्वरी" हा ग्रंथ कोणी लिहिला?|संत ज्ञानेश्वर|संत तुकाराम|संत एकनाथ|संत नामदेव|तो भगवद्गीतेवरील भाष्य आहे.
"दासबोध" हा ग्रंथ कोणी लिहिला?|समर्थ रामदास|संत तुकाराम|संत एकनाथ|मोरोपंत|रामदास स्वामींनी तो सांगितला.
संत तुकारामांच्या रचना कोणत्या नावाने ओळखल्या जातात?|अभंग|आर्या|पोवाडा|लावणी|त्यांचा संग्रह "तुकारामांची गाथा" म्हणून ओळखला जातो.
""")
rows(['KTET', 'KLDC', 'KLDEG', 'KLSI'], 'Malayalam', 'മലയാളം', 'Malayalam', """
"സൂര്യൻ" എന്ന പദത്തിന്റെ പര്യായം ഏത്?|ആദിത്യൻ|ചന്ദ്രൻ|അനിലൻ|വാരിദം|അർക്കൻ, ഭാനു എന്നിവയും പര്യായങ്ങളാണ്.
"ഭൂമി" എന്ന പദത്തിന്റെ പര്യായം ഏത്?|ധര|വ്യോമം|വാരി|അനലൻ|ധരണി, ക്ഷിതി എന്നിവയും പര്യായങ്ങളാണ്.
"വെള്ളം" എന്ന പദത്തിന്റെ പര്യായം ഏത്?|ജലം|അഗ്നി|വായു|മരുത്ത്|വാരി, തോയം എന്നിവയും പര്യായങ്ങളാണ്.
"അഗ്നി" എന്ന പദത്തിന്റെ പര്യായം ഏത്?|അനലൻ|അനിലൻ|സലിലം|ഗഗനം|അനിലൻ കാറ്റാണ്.
"ആകാശം" എന്ന പദത്തിന്റെ പര്യായം ഏത്?|ഗഗനം|ധരണി|സാഗരം|വിപിനം|വാനം, നഭസ്സ് എന്നിവയും പര്യായങ്ങളാണ്.
"താമര" എന്ന പദത്തിന്റെ പര്യായം ഏത്?|പങ്കജം|വാരിദം|വാരിധി|നീരദം|പങ്കത്തിൽ ജനിക്കുന്നത് എന്നർത്ഥം.
"കടൽ" എന്ന പദത്തിന്റെ പര്യായം ഏത്?|സാഗരം|തടാകം|നദി|കുളം|ആഴി, സമുദ്രം എന്നിവയും പര്യായങ്ങളാണ്.
"പക്ഷി" എന്ന പദത്തിന്റെ പര്യായം ഏത്?|ഖഗം|മൃഗം|നാഗം|തുരഗം|ആകാശത്തിൽ ഗമിക്കുന്നത് എന്നർത്ഥം.
"കുതിര" എന്ന പദത്തിന്റെ പര്യായം ഏത്?|തുരഗം|ഗജം|ഖഗം|ഹരിണം|അശ്വം എന്നതും പര്യായമാണ്.
"ആന" എന്ന പദത്തിന്റെ പര്യായം ഏത്?|ഗജം|അശ്വം|വ്യാഘ്രം|ഹരിണം|കരി, ദന്തി എന്നിവയും പര്യായങ്ങളാണ്.
"ഗുണം" എന്ന പദത്തിന്റെ വിപരീതം ഏത്?|ദോഷം|നന്മ|മേന്മ|ലാഭം|നന്മ ഗുണത്തോട് അടുത്ത അർത്ഥമുള്ള പദമാണ്.
"ലാഭം" എന്ന പദത്തിന്റെ വിപരീതം ഏത്?|നഷ്ടം|നേട്ടം|ധനം|വരവ്|നേട്ടം സമാന അർത്ഥമുള്ള പദമാണ്.
"വിജയം" എന്ന പദത്തിന്റെ വിപരീതം ഏത്?|പരാജയം|ജയം|നേട്ടം|പരിശ്രമം|തോൽവി എന്നർത്ഥം.
"സ്വദേശി" എന്ന പദത്തിന്റെ വിപരീതം ഏത്?|വിദേശി|നാട്ടുകാരൻ|പരിചിതൻ|അയൽക്കാരൻ|വിദേശത്തുള്ളവൻ എന്നർത്ഥം.
"ഉദയം" എന്ന പദത്തിന്റെ വിപരീതം ഏത്?|അസ്തമയം|പ്രഭാതം|മധ്യാഹ്നം|വെളിച്ചം|സൂര്യൻ മറയുന്ന സമയം.
"കൃതജ്ഞത" എന്ന പദത്തിന്റെ വിപരീതം ഏത്?|കൃതഘ്നത|നന്ദി|സ്നേഹം|ആദരവ്|നന്ദികേട് എന്നർത്ഥം.
"സുലഭം" എന്ന പദത്തിന്റെ വിപരീതം ഏത്?|ദുർലഭം|ലളിതം|സമൃദ്ധം|സാധാരണം|കിട്ടാൻ പ്രയാസമുള്ളത്.
"ശത്രു" എന്ന പദത്തിന്റെ വിപരീതം ഏത്?|മിത്രം|വൈരി|രിപു|അരി|വൈരി, രിപു, അരി എന്നിവ ശത്രുവിന്റെ പര്യായങ്ങളാണ്.
"രാജാവ്" എന്ന പദത്തിന്റെ സ്ത്രീലിംഗം ഏത്?|രാജ്ഞി|രാജകുമാരി|രാജപുത്രി|തോഴി|റാണി എന്നും പറയും.
"കവി" എന്ന പദത്തിന്റെ സ്ത്രീലിംഗം ഏത്?|കവയിത്രി|കവിത|കവിയിത്രി|കവിണി|കവയിത്രി ആണ് ശരിയായ രൂപം.
"അധ്യാപകൻ" എന്ന പദത്തിന്റെ സ്ത്രീലിംഗം ഏത്?|അധ്യാപിക|അധ്യാപകി|അധ്യാപിനി|അധ്യാപകിനി|ഗായകൻ, ഗായിക എന്ന പോലെ.
"കുട്ടി" എന്ന പദത്തിന്റെ ബഹുവചനം ഏത്?|കുട്ടികൾ|കുട്ടിമാർ|കുട്ടിയർ|കുട്ടിൾ|"കൾ" എന്ന പ്രത്യയം ചേരുന്നു.
"അധ്യാപകർ" എന്നത് ഏത് തരം ബഹുവചനമാണ്?|അലിംഗ ബഹുവചനം|നപുംസക ബഹുവചനം|ഏകവചനം|സംഖ്യാവാചകം|ആണും പെണ്ണും ഉൾപ്പെടുന്നു.
"മരം + ഇൽ" ചേർത്തെഴുതുമ്പോൾ കിട്ടുന്നത് ഏത്?|മരത്തിൽ|മരമിൽ|മരംഇൽ|മരയിൽ|അനുസ്വാരം "ത്ത്" ആയി മാറുന്നു.
"വഴി + അമ്പലം" ചേർത്തെഴുതുമ്പോൾ കിട്ടുന്നത് ഏത്?|വഴിയമ്പലം|വഴിവമ്പലം|വഴമ്പലം|വഴിത്തമ്പലം|"യ" ആഗമിക്കുന്നു; ഇത് ആഗമസന്ധി.
"തിരു + ഓണം" ചേർത്തെഴുതുമ്പോൾ കിട്ടുന്നത് ഏത്?|തിരുവോണം|തിരുയോണം|തിരോണം|തിരുഓണം|"വ" ആഗമിക്കുന്നു; ഇത് ആഗമസന്ധി.
"പച്ച + കുതിര" ചേർത്തെഴുതുമ്പോൾ കിട്ടുന്നത് ഏത്?|പച്ചക്കുതിര|പച്ചകുതിര|പച്ചയ്കുതിര|പച്ചംകുതിര|"ക" ഇരട്ടിക്കുന്നു; ഇത് ദ്വിത്വസന്ധി.
"കണ്ടില്ല" പിരിച്ചെഴുതിയാൽ കിട്ടുന്നത് ഏത്?|കണ്ടു + ഇല്ല|കണ്ട + ഇല്ല|കണ്ടി + ല്ല|കൺ + ടില്ല|സംവൃതോകാരം ലോപിക്കുന്നു; ഇത് ലോപസന്ധി.
"അവൻ" എന്നത് ഏത് വിഭാഗത്തിൽപ്പെടുന്ന പദമാണ്?|സർവനാമം|ക്രിയ|വിശേഷണം|അവ്യയം|നാമത്തിനു പകരം നിൽക്കുന്നു.
"ഓടുന്നു" എന്നത് ഏത് വിഭാഗത്തിൽപ്പെടുന്ന പദമാണ്?|ക്രിയ|നാമം|സർവനാമം|വിശേഷണം|പ്രവൃത്തിയെ കുറിക്കുന്നു.
"നല്ല പുസ്തകം" എന്നതിൽ "നല്ല" ഏത് വിഭാഗമാണ്?|നാമവിശേഷണം|ക്രിയാവിശേഷണം|സർവനാമം|ക്രിയ|പുസ്തകം എന്ന നാമത്തെ വിശേഷിപ്പിക്കുന്നു.
"രാമനെ" എന്നതിലെ വിഭക്തി ഏത്?|പ്രതിഗ്രാഹിക|നിർദേശിക|സംബന്ധിക|ആധാരിക|"എ" ആണ് പ്രത്യയം.
"വീട്ടിൽ" എന്നതിലെ വിഭക്തി ഏത്?|ആധാരിക|ഉദ്ദേശിക|പ്രയോജിക|സംയോജിക|"ഇൽ, കൽ" എന്നിവയാണ് പ്രത്യയങ്ങൾ.
"രാമനോട്" എന്നതിലെ വിഭക്തി ഏത്?|സംയോജിക|പ്രതിഗ്രാഹിക|ആധാരിക|സംബന്ധിക|"ഓട്" ആണ് പ്രത്യയം.
"രാമന്റെ" എന്നതിലെ വിഭക്തി ഏത്?|സംബന്ധിക|സംയോജിക|നിർദേശിക|പ്രയോജിക|"ന്റെ, ഉടെ" എന്നിവയാണ് പ്രത്യയങ്ങൾ.
"വന്നു" എന്ന ക്രിയയുടെ കാലം ഏത്?|ഭൂതകാലം|വർത്തമാനകാലം|ഭാവികാലം|ഇവയൊന്നുമല്ല|കഴിഞ്ഞ പ്രവൃത്തിയെ കുറിക്കുന്നു.
"വരും" എന്ന ക്രിയയുടെ കാലം ഏത്?|ഭാവികാലം|ഭൂതകാലം|വർത്തമാനകാലം|ഇവയൊന്നുമല്ല|"ഉം" ആണ് പ്രത്യയം.
ആധുനിക കവിത്രയത്തിൽ ഉൾപ്പെടാത്ത കവി ആര്?|ചെറുശ്ശേരി|കുമാരനാശാൻ|ഉള്ളൂർ|വള്ളത്തോൾ|ചെറുശ്ശേരി "കൃഷ്ണഗാഥ"യുടെ കർത്താവാണ്.
മലയാള ഭാഷയുടെ പിതാവ് എന്നറിയപ്പെടുന്നത് ആര്?|തുഞ്ചത്ത് എഴുത്തച്ഛൻ|കുഞ്ചൻ നമ്പ്യാർ|ചെറുശ്ശേരി|കുമാരനാശാൻ|കിളിപ്പാട്ട് പ്രസ്ഥാനത്തിന്റെ പ്രധാന കവിയാണ്.
തുള്ളൽ പ്രസ്ഥാനത്തിന്റെ ഉപജ്ഞാതാവ് ആര്?|കുഞ്ചൻ നമ്പ്യാർ|എഴുത്തച്ഛൻ|ഉണ്ണായി വാര്യർ|രാമപുരത്ത് വാര്യർ|ഓട്ടൻ, ശീതങ്കൻ, പറയൻ എന്നിവ തുള്ളൽ രൂപങ്ങളാണ്.
"നളചരിതം ആട്ടക്കഥ" രചിച്ചത് ആര്?|ഉണ്ണായി വാര്യർ|കുഞ്ചൻ നമ്പ്യാർ|വള്ളത്തോൾ|ഇരയിമ്മൻ തമ്പി|കഥകളിക്കുള്ള പ്രശസ്ത കൃതിയാണ്.
"വീണപൂവ്" രചിച്ചത് ആര്?|കുമാരനാശാൻ|വള്ളത്തോൾ|ഉള്ളൂർ|ചങ്ങമ്പുഴ|1907-ൽ പുറത്തുവന്ന കാവ്യമാണ്.
"രമണൻ" രചിച്ചത് ആര്?|ചങ്ങമ്പുഴ|കുമാരനാശാൻ|ജി. ശങ്കരക്കുറുപ്പ്|വൈലോപ്പിള്ളി|സുഹൃത്തായ ഇടപ്പള്ളി രാഘവൻ പിള്ളയുടെ മരണമാണ് പശ്ചാത്തലം.
"ചെമ്മീൻ" എന്ന നോവൽ രചിച്ചത് ആര്?|തകഴി ശിവശങ്കരപ്പിള്ള|എസ്. കെ. പൊറ്റെക്കാട്ട്|വൈക്കം മുഹമ്മദ് ബഷീർ|പി. കേശവദേവ്|1956-ൽ പ്രസിദ്ധീകരിച്ചു.
"ബാല്യകാലസഖി" രചിച്ചത് ആര്?|വൈക്കം മുഹമ്മദ് ബഷീർ|തകഴി ശിവശങ്കരപ്പിള്ള|എം. ടി. വാസുദേവൻ നായർ|ഒ. വി. വിജയൻ|ബേപ്പൂർ സുൽത്താൻ എന്നറിയപ്പെടുന്ന എഴുത്തുകാരൻ.
ആദ്യ ജ്ഞാനപീഠ പുരസ്കാരം നേടിയ മലയാള കവി ആര്?|ജി. ശങ്കരക്കുറുപ്പ്|ഒ. എൻ. വി. കുറുപ്പ്|വള്ളത്തോൾ|വൈലോപ്പിള്ളി|"ഓടക്കുഴൽ" എന്ന കൃതിക്കാണ് ലഭിച്ചത്.
"ഖസാക്കിന്റെ ഇതിഹാസം" രചിച്ചത് ആര്?|ഒ. വി. വിജയൻ|എം. മുകുന്ദൻ|എം. ടി. വാസുദേവൻ നായർ|ആനന്ദ്|1969-ൽ പുസ്തകരൂപത്തിൽ വന്നു.
"അണ്ണാൻ കുഞ്ഞും തന്നാലായത്" എന്ന ചൊല്ലിന്റെ അർത്ഥം ഏത്?|ചെറിയവരും കഴിയുന്ന സഹായം ചെയ്യണം|അണ്ണാൻ വേഗത്തിൽ ഓടും|വലിയവർ സഹായിക്കില്ല|ജോലി ഒഴിവാക്കണം|രാമസേതു നിർമാണ കഥയുമായി ബന്ധപ്പെട്ടതാണ്.
"മിന്നുന്നതെല്ലാം പൊന്നല്ല" എന്ന ചൊല്ലിന്റെ അർത്ഥം ഏത്?|പുറംഭംഗി കണ്ട് വിലയിരുത്തരുത്|പൊന്ന് വാങ്ങരുത്|പൊന്ന് തിളങ്ങില്ല|എല്ലാം വിലപ്പെട്ടതാണ്|യഥാർത്ഥ ഗുണം നോക്കണം.
"കാലുമാറുക" എന്ന ശൈലിയുടെ അർത്ഥം ഏത്?|കൂറുമാറുക|നടക്കുക|കാൽ മുറിയുക|ഓടുക|പക്ഷം മാറുന്നതിനെ കുറിക്കുന്നു.
"കണ്ണുതുറക്കുക" എന്ന ശൈലിയുടെ അർത്ഥം ഏത്?|യാഥാർത്ഥ്യം മനസ്സിലാക്കുക|ഉറങ്ങുക|കരയുക|നോക്കാതിരിക്കുക|തെറ്റ് തിരിച്ചറിയുമ്പോൾ പറയുന്നു.
ശരിയായ പദം ഏത്?|വിദ്യാർഥി|വിദ്യാർതി|വിധ്യാർഥി|വിദ്യാർദി|വിദ്യ + അർഥി.
ശരിയായ പദം ഏത്?|അനുഗ്രഹം|അനുഗ്രഗം|അനുഘ്രഹം|അനുഗ്രഹമ്|"ഗ്ര" ആണ് ശരിയായ കൂട്ടക്ഷരം.
""")
