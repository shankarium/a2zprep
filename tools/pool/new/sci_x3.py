"""Science and maths 3x batch, every number computed: JEE Main, IIT JAM, Air Force Agniveer, Sainik School (AISSEE).
A2Z Prep, original. Run: python3 tools/pool/new/sci_x3.py > tools/pool/new/sci_x3.json"""
import json, random, re, math
from fractions import Fraction as F
random.seed(20270101)
R = random.Random(11)
Q = []
seen = set()
PH, CH, MA, GA, EN, RS = 'Physics', 'Chemistry', 'Mathematics', 'General Awareness', 'English', 'Reasoning'


def n(x, d=2):
    if isinstance(x, float):
        s = f'{x:.{d}f}'.rstrip('0').rstrip('.'); return s
    x = F(x)
    return str(x.numerator) if x.denominator == 1 else f'{x.numerator}/{x.denominator}'


def add(s, t, q, right, wrong, m, lv, ex):
    if q in seen: return
    seen.add(q)
    opts = [str(right)]
    for w in map(str, wrong):
        k = 1
        while w in opts:
            mt = re.search(r'\d+', w); assert mt, (q, w)
            w = w[:mt.start()] + str(int(mt.group(0)) + k) + w[mt.end():]; k += 1
        opts.append(w)
    assert len(set(opts)) == 4, (q, opts)
    random.shuffle(opts)
    Q.append(dict(subject=s, topic=t, q=q, o=opts, a=opts.index(str(right)), m=m, level=lv, exams=ex))


JEE, JAM, IAF, AIS = ['JEEM'], ['JAM'], ['IAF'], ['AISSEE']
JI = ['JEEM', 'IAF']
g = 10
# ---------- Physics ----------
for u, a_, t in [(5, 2, 4), (10, 3, 5), (0, 4, 6), (8, 1.5, 10), (20, -2, 5)]:
    a = F(str(a_)); s = u * t + a * t * t / 2; v = u + a * t
    add(PH, 'Kinematics', f'A body starts with velocity {u} m/s and moves with uniform acceleration {a_} m/s². What distance does it cover in {t} s?', f'{n(s)} m', [f'{n(u * t)} m', f'{n(s + 10)} m', f'{n(a * t * t)} m'], f's = ut + ½at² = {u}×{t} + ½×{a_}×{t}² = {n(s)} m.', 'E', JI)
    add(PH, 'Kinematics', f'A body has initial velocity {u} m/s and acceleration {a_} m/s². What is its velocity after {t} s?', f'{n(v)} m/s', [f'{n(v + 5)} m/s', f'{n(u + a)} m/s', f'{n(a * t)} m/s' if n(a * t) != n(v) else f'{n(v - 3)} m/s'], f'v = u + at = {u} + {a_}×{t} = {n(v)} m/s.', 'E', JI)
for v0, ang in [(20, 30), (40, 30), (30, 60), (20, 45)]:
    th = math.radians(ang)
    T = 2 * v0 * math.sin(th) / g; H = (v0 * math.sin(th)) ** 2 / (2 * g); Rr = v0 * v0 * math.sin(2 * th) / g
    add(PH, 'Projectile motion', f'A ball is projected at {v0} m/s at {ang}° above the horizontal (g = 10 m/s²). What is the maximum height reached?', f'{n(H)} m', [f'{n(H * 2)} m', f'{n(H / 2)} m', f'{n(Rr)} m' if n(Rr) != n(H) else f'{n(H + 5)} m'], f'H = u²sin²θ/2g = {v0}² × sin²{ang}° / 20 = {n(H)} m.', 'M', JI)
    add(PH, 'Projectile motion', f'A ball is projected at {v0} m/s at {ang}° above the horizontal (g = 10 m/s²). What is its time of flight?', f'{n(T)} s', [f'{n(T / 2)} s', f'{n(T * 2)} s', f'{n(T + 1)} s'], f'T = 2u sinθ / g = 2 × {v0} × sin{ang}° / 10 = {n(T)} s.', 'M', JI)
for m_, F_, mu in [(5, 30, 0.2), (10, 50, 0.3), (2, 20, 0.5), (4, 40, 0.25)]:
    a = (F_ - mu * m_ * g) / m_
    add(PH, 'Laws of motion', f'A {m_} kg block on a rough floor (coefficient of kinetic friction {mu}) is pulled horizontally with {F_} N. What is its acceleration? (g = 10 m/s²)', f'{n(a)} m/s²', [f'{n(F_ / m_)} m/s²', f'{n(a + 1)} m/s²', f'{n(mu * g)} m/s²' if n(mu * g) != n(a) else f'{n(a + 2)} m/s²'], f'Friction = μmg = {n(mu * m_ * g)} N; a = ({F_} − {n(mu * m_ * g)})/{m_} = {n(a)} m/s².', 'M', JI)
for m1, m2 in [(3, 2), (5, 3), (4, 1), (6, 4)]:
    a = F(m1 - m2, m1 + m2) * g; T = F(2 * m1 * m2, m1 + m2) * g
    add(PH, 'Laws of motion', f'Two masses of {m1} kg and {m2} kg hang over a frictionless pulley (Atwood machine). What is the acceleration of the system? (g = 10 m/s²)', f'{n(a)} m/s²', [f'{n(F(m1, m2) * g)} m/s²', f'{n(a * 2)} m/s²', f'{g} m/s²'], f'a = (m₁ − m₂)g/(m₁ + m₂) = {m1 - m2}×10/{m1 + m2} = {n(a)} m/s².', 'M', JEE)
    add(PH, 'Laws of motion', f'In an Atwood machine with masses {m1} kg and {m2} kg (g = 10 m/s²), what is the tension in the string?', f'{n(T)} N', [f'{n(m1 * g)} N', f'{n(m2 * g)} N', f'{n(T + 5)} N'], f'T = 2m₁m₂g/(m₁ + m₂) = {n(T)} N.', 'M', JEE)
for m_, v in [(2, 3), (4, 5), (0.5, 20), (10, 2)]:
    ke = F(str(m_)) * v * v / 2
    add(PH, 'Work, energy and power', f'What is the kinetic energy of a {m_} kg object moving at {v} m/s?', f'{n(ke)} J', [f'{n(ke * 2)} J', f'{n(F(str(m_)) * v)} J', f'{n(ke + 10)} J'], f'KE = ½mv² = {n(ke)} J.', 'E', JI)
for m_, h in [(5, 10), (2, 25), (60, 3)]:
    add(PH, 'Work, energy and power', f'A {m_} kg mass falls freely from {h} m. What is its speed just before hitting the ground? (g = 10 m/s²)', f'{n(math.sqrt(2 * g * h))} m/s', [f'{n(2 * g * h)} m/s', f'{n(math.sqrt(g * h))} m/s', f'{n(math.sqrt(2 * g * h) + 3)} m/s'], f'v = √(2gh) = √(2×10×{h}) = {n(math.sqrt(2 * g * h))} m/s (independent of mass).', 'E', JI)
for M_, r in [(2, 0.5), (4, 1), (10, 0.2)]:
    for shape, k_, nm in [('solid sphere', F(2, 5), '2/5'), ('ring', F(1), '1'), ('disc', F(1, 2), '1/2')]:
        I = k_ * F(str(M_)) * F(str(r)) ** 2
        add(PH, 'Rotational motion', f'What is the moment of inertia of a {shape} of mass {M_} kg and radius {r} m about its central axis (for a sphere, about a diameter)?', f'{n(float(I), 3)} kg m²', [f'{n(float(F(str(M_)) * F(str(r)) ** 2 * (F(1) if k_ != 1 else F(1, 2))), 3)} kg m²', f'{n(float(I * 2), 3)} kg m²', f'{n(float(I + F(1, 10)), 3)} kg m²'], f'I = {nm} MR² = {nm} × {M_} × {r}² = {n(float(I), 3)} kg m².', 'M', JEE)
for h in [R_ for R_ in [6400, 3200]]:
    pass
for L, T_ in [(1, None), (0.25, None), (4, None)]:
    T = 2 * math.pi * math.sqrt(L / 9.8)
    add(PH, 'Oscillations', f'What is the time period of a simple pendulum of length {L} m? (g = 9.8 m/s², π = 3.14)', f'{n(2 * 3.14 * math.sqrt(L / 9.8))} s', [f'{n(2 * 3.14 * math.sqrt(L / 9.8) * 2)} s', f'{n(3.14 * math.sqrt(L / 9.8))} s', f'{n(2 * 3.14 * math.sqrt(L / 9.8) + 0.5)} s'], f'T = 2π√(L/g) = 2 × 3.14 × √({L}/9.8) ≈ {n(2 * 3.14 * math.sqrt(L / 9.8))} s.', 'E', JI)
for k_, m_ in [(100, 1), (400, 4), (200, 0.5)]:
    w = math.sqrt(k_ / m_)
    add(PH, 'Oscillations', f'A {m_} kg mass on a spring of constant {k_} N/m oscillates. What is the angular frequency?', f'{n(w)} rad/s', [f'{n(k_ * m_)} rad/s', f'{n(w * 2)} rad/s', f'{n(math.sqrt(m_ / k_), 3)} rad/s'], f'ω = √(k/m) = √({k_}/{m_}) = {n(w)} rad/s.', 'M', JEE)
for V, rs in [(12, (2, 3, 6)), (6, (1, 2, 3)), (24, (4, 4, 2))]:
    ser = sum(rs); par = 1 / sum(F(1, r) for r in rs)
    add(PH, 'Current electricity', f'Resistors of {rs[0]} Ω, {rs[1]} Ω and {rs[2]} Ω are connected in parallel. What is the equivalent resistance?', f'{n(par)} Ω', [f'{ser} Ω', f'{n(par * 2)} Ω', f'{n(F(ser, 3))} Ω' if n(F(ser, 3)) != n(par) else f'{n(par + 1)} Ω'], f'1/R = 1/{rs[0]} + 1/{rs[1]} + 1/{rs[2]}, so R = {n(par)} Ω.', 'E', JI)
    add(PH, 'Current electricity', f'Resistors of {rs[0]} Ω, {rs[1]} Ω and {rs[2]} Ω in series are connected to a {V} V battery. What current flows?', f'{n(F(V, ser))} A', [f'{n(F(V, ser) * 2)} A', f'{n(V / par)} A', f'{n(F(V, rs[0]))} A' if n(F(V, rs[0])) != n(F(V, ser)) else f'{n(F(V, ser) + 1)} A'], f'R = {ser} Ω; I = V/R = {V}/{ser} = {n(F(V, ser))} A.', 'E', JI)
for E_, r_, Rl in [(12, 1, 5), (6, 0.5, 2.5), (9, 1, 2)]:
    I = F(E_) / (F(str(r_)) + F(str(Rl)))
    add(PH, 'Current electricity', f'A cell of emf {E_} V and internal resistance {r_} Ω is connected to a {Rl} Ω resistor. What is the terminal voltage?', f'{n(I * F(str(Rl)))} V', [f'{E_} V', f'{n(I)} V', f'{n(I * F(str(r_)))} V'], f'I = E/(R + r) = {n(I)} A; V = IR = {n(I * F(str(Rl)))} V.', 'M', JEE)
for C, V in [(2, 10), (5, 12), (10, 100)]:
    U = F(C * V * V, 2)
    add(PH, 'Capacitance', f'What energy is stored in a {C} μF capacitor charged to {V} V?', f'{n(float(U), 4)} μJ', [f'{n(float(U * 2), 4)} μJ', f'{C * V} μJ', f'{n(float(U / 2), 4)} μJ'], f'U = ½CV² = ½ × {C} μF × {V}² = {n(float(U), 4)} μJ.', 'M', JEE)
for f_, u in [(10, 30), (15, 45), (20, 60), (10, 15)]:
    v = F(1) / (F(1, f_) - F(1, u))  # real-is-positive convention, object distance u
    mag = v / u
    add(PH, 'Ray optics', f'An object is placed {u} cm in front of a convex lens of focal length {f_} cm. Where is the image formed?', f'{n(v)} cm on the other side', [f'{n(v + 10)} cm on the other side', f'{n(v)} cm on the same side', f'{f_} cm on the other side'], f'1/v − 1/u = 1/f with u = −{u}: 1/v = 1/{f_} − 1/{u}, so v = {n(v)} cm (real image).', 'M', JI)
for lam, d, D in [(600, 0.5, 1), (500, 1, 2), (450, 0.3, 1.5)]:
    beta = lam * 1e-9 * D / (d * 1e-3) * 1000  # mm
    add(PH, 'Wave optics', f'In Young\'s double-slit experiment, λ = {lam} nm, slit separation {d} mm and screen distance {D} m. What is the fringe width?', f'{n(beta, 3)} mm', [f'{n(beta * 2, 3)} mm', f'{n(beta / 2, 3)} mm', f'{n(beta + 0.5, 3)} mm'], f'β = λD/d = {lam}×10⁻⁹ × {D} / ({d}×10⁻³) = {n(beta, 3)} mm.', 'M', JEE)
for nu_ev, phi in [(5, 2), (6.2, 4.2), (3.5, 2.3)]:
    add(PH, 'Modern physics', f'Photons of energy {nu_ev} eV fall on a metal of work function {phi} eV. What is the maximum kinetic energy of emitted electrons?', f'{n(nu_ev - phi)} eV', [f'{n(nu_ev + phi)} eV', f'{nu_ev} eV', f'{n((nu_ev - phi) / 2)} eV'], f'Kmax = hν − φ = {nu_ev} − {phi} = {n(nu_ev - phi)} eV.', 'E', JEE)
for t_half, t in [(5, 15), (10, 40), (2, 6)]:
    frac = F(1, 2 ** (t // t_half))
    add(PH, 'Modern physics', f'A radioactive sample has a half-life of {t_half} days. What fraction remains after {t} days?', n(frac), [n(frac * 2), n(F(1, t // t_half)), n(frac / 2)], f'{t}/{t_half} = {t // t_half} half-lives: (1/2)^{t // t_half} = {n(frac)}.', 'E', JEE)
for T1, T2 in [(500, 300), (600, 400), (400, 300)]:
    eta = F(T1 - T2, T1) * 100
    add(PH, 'Thermodynamics', f'What is the efficiency of a Carnot engine working between {T1} K and {T2} K?', f'{n(float(eta))}%', [f'{n(float(F(T2, T1) * 100))}%', f'{n(float(eta / 2))}%', f'{n(float(eta + 10))}%'], f'η = 1 − T₂/T₁ = 1 − {T2}/{T1} = {n(float(eta))}%.', 'M', JEE)
# ---------- Chemistry ----------
for comp, M_ in [('H₂O', 18), ('CO₂', 44), ('NaCl', 58.5), ('CaCO₃', 100), ('H₂SO₄', 98), ('NH₃', 17)]:
    g_ = R.choice([9, 22, 50, 117, 196, 34])
    mol = F(str(g_)) / F(str(M_))
    add(CH, 'Mole concept', f'How many moles are there in {g_} g of {comp} (molar mass {M_} g/mol)?', n(float(mol), 3), [n(float(mol * 2), 3), n(float(F(str(M_)) / g_), 3), n(float(mol + F(1, 2)), 3)], f'n = mass/M = {g_}/{M_} = {n(float(mol), 3)} mol.', 'E', JEE)
for g_, M_, V in [(4, 40, 500), (5.85, 58.5, 250), (9.8, 98, 1000)]:
    mol = F(str(g_)) / F(str(M_)); M = mol / (F(V) / 1000)
    add(CH, 'Solutions', f'{g_} g of a solute (molar mass {M_} g/mol) is dissolved to make {V} mL of solution. What is the molarity?', f'{n(float(M), 3)} M', [f'{n(float(mol), 3)} M', f'{n(float(M * 2), 3)} M', f'{n(float(M / 2), 3)} M'], f'Moles = {n(float(mol), 3)}; M = moles/volume in L = {n(float(M), 3)} mol/L.', 'E', JEE)
for c in [1e-3, 1e-5, 1e-2, 1e-4]:
    pH = round(-math.log10(c))
    add(CH, 'Ionic equilibrium', f'What is the pH of a {c:.0e} M solution of HCl (a strong acid)?'.replace('e-0', ' × 10^-'), str(pH), [str(14 - pH), str(pH + 1), str(pH - 1) if pH > 1 else '7'], f'HCl ionises fully: [H⁺] = {c:.0e} M, pH = −log[H⁺] = {pH}.'.replace('e-0', ' × 10^-'), 'E', JEE)
for P1, V1, P2 in [(1, 10, 2), (2, 6, 3), (4, 5, 1)]:
    V2 = F(P1 * V1, P2)
    add(CH, 'States of matter', f'A gas occupies {V1} L at {P1} atm. At constant temperature, what volume will it occupy at {P2} atm?', f'{n(V2)} L', [f'{n(F(P2 * V1, P1))} L', f'{n(V2 + 2)} L', f'{V1} L'], f'Boyle\'s law: P₁V₁ = P₂V₂, V₂ = {P1}×{V1}/{P2} = {n(V2)} L.', 'E', JEE)
CHF = [
 ('Periodic table', 'Which element has the highest electronegativity?', 'Fluorine', ['Oxygen', 'Chlorine', 'Nitrogen'], 'Fluorine has the highest electronegativity (about 4.0 on the Pauling scale).'),
 ('Periodic table', 'Across a period from left to right, atomic radius generally:', 'decreases', ['increases', 'stays the same', 'first increases then doubles'], 'Nuclear charge increases while electrons enter the same shell, pulling them closer.'),
 ('Periodic table', 'Which group of the periodic table contains the noble gases?', 'Group 18', ['Group 1', 'Group 17', 'Group 2'], 'Helium, neon, argon and the other noble gases are in group 18.'),
 ('Chemical bonding', 'What is the hybridisation of carbon in methane (CH₄)?', 'sp³', ['sp', 'sp²', 'sp³d'], 'Carbon forms four equivalent σ bonds using sp³ hybrid orbitals.'),
 ('Chemical bonding', 'What is the shape of the water molecule?', 'Bent (V-shaped)', ['Linear', 'Trigonal planar', 'Tetrahedral'], 'Two lone pairs on oxygen give water a bent shape, about 104.5°.'),
 ('Chemical bonding', 'What is the bond angle in a BF₃ molecule?', '120°', ['109.5°', '90°', '180°'], 'BF₃ is trigonal planar with sp² boron.'),
 ('Chemical bonding', 'Which molecule has a linear shape?', 'CO₂', ['H₂O', 'NH₃', 'CH₄'], 'CO₂ (O=C=O) is linear with sp carbon.'),
 ('Organic chemistry', 'What is the IUPAC name of CH₃CH₂OH?', 'Ethanol', ['Methanol', 'Ethanal', 'Propanol'], 'Two carbons with an –OH group: ethanol.'),
 ('Organic chemistry', 'Which reagent is used to distinguish aldehydes from ketones?', 'Tollens\' reagent', ['Lucas reagent', 'Baeyer\'s reagent only for alkanes', 'Grignard reagent'], 'Aldehydes reduce Tollens\' reagent to a silver mirror; most ketones do not.'),
 ('Organic chemistry', 'The general formula of alkenes is:', 'CₙH₂ₙ', ['CₙH₂ₙ₊₂', 'CₙH₂ₙ₋₂', 'CₙHₙ'], 'Alkenes have one C=C double bond: CₙH₂ₙ.'),
 ('Organic chemistry', 'Benzene undergoes mainly which type of reaction?', 'Electrophilic substitution', ['Nucleophilic addition', 'Free-radical addition only', 'Elimination'], 'Aromatic stability makes benzene prefer substitution over addition.'),
 ('Organic chemistry', 'Which type of isomerism is shown by but-2-ene?', 'Geometrical (cis–trans) isomerism', ['Optical isomerism', 'Metamerism', 'Tautomerism'], 'Restricted rotation about C=C with two different groups on each carbon gives cis and trans forms.'),
 ('Electrochemistry', 'In an electrochemical cell, oxidation takes place at the:', 'anode', ['cathode', 'salt bridge', 'electrolyte only'], 'Oxidation at the anode, reduction at the cathode.'),
 ('Electrochemistry', 'One faraday of charge is approximately:', '96,500 C', ['9,650 C', '1,602 C', '6.022 × 10²³ C'], 'One mole of electrons carries about 96,500 coulombs.'),
 ('Chemical kinetics', 'For a first-order reaction, the half-life:', 'is independent of the initial concentration', ['doubles when concentration doubles', 'is zero', 'depends on the square of concentration'], 't½ = 0.693/k for a first-order reaction.'),
 ('Coordination compounds', 'What is the oxidation state of iron in K₄[Fe(CN)₆]?', '+2', ['+3', '+4', '0'], '4(+1) + x + 6(−1) = 0 gives x = +2.'),
 ('Coordination compounds', 'What is the coordination number of the metal in [Co(NH₃)₆]³⁺?', '6', ['3', '4', '9'], 'Six NH₃ ligands each donate one pair.'),
 ('s-block elements', 'Which alkali metal is the most reactive?', 'Caesium (among stable ones)', ['Lithium', 'Sodium', 'Potassium'], 'Reactivity increases down group 1; caesium is the most reactive stable alkali metal.'),
 ('Thermodynamics (chemistry)', 'A reaction is spontaneous at constant temperature and pressure when ΔG is:', 'negative', ['positive', 'zero', 'equal to ΔH always'], 'Spontaneous processes have ΔG < 0.'),
 ('Biomolecules', 'Which vitamin is also called ascorbic acid?', 'Vitamin C', ['Vitamin A', 'Vitamin D', 'Vitamin B12'], 'Ascorbic acid is vitamin C.'),
]
for t, q, a, w, m in CHF: add(CH, t, q, a, w, m, 'M', JEE)
# ---------- Mathematics (JEE) ----------
for a_, b_, c_ in [(1, -5, 6), (2, -7, 3), (1, 1, -12), (3, -10, 3), (1, -2, -15)]:
    D = b_ * b_ - 4 * a_ * c_; r1 = F(-b_ + int(math.isqrt(D)), 2 * a_); r2 = F(-b_ - int(math.isqrt(D)), 2 * a_)
    add(MA, 'Quadratic equations', f'What are the roots of {a_ if a_ != 1 else ""}x² {"+" if b_ > 0 else "−"} {abs(b_)}x {"+" if c_ > 0 else "−"} {abs(c_)} = 0?'.replace('1x', 'x'), f'{n(r1)} and {n(r2)}', [f'{n(-r1)} and {n(-r2)}', f'{n(r1 + 1)} and {n(r2)}', f'{n(r1)} and {n(r2 - 2)}'], f'Discriminant = {D}; x = ({-b_} ± {math.isqrt(D)})/{2 * a_} gives {n(r1)} and {n(r2)}.', 'E', JEE)
    add(MA, 'Quadratic equations', f'For {a_ if a_ != 1 else ""}x² {"+" if b_ > 0 else "−"} {abs(b_)}x {"+" if c_ > 0 else "−"} {abs(c_)} = 0, what is the sum of the squares of the roots?'.replace('1x', 'x'), n(r1 * r1 + r2 * r2), [n((r1 + r2) ** 2), n(r1 * r1 + r2 * r2 + 2), n(r1 * r2)], f'α² + β² = (α + β)² − 2αβ = ({n(F(-b_, a_))})² − 2({n(F(c_, a_))}) = {n(r1 * r1 + r2 * r2)}.', 'M', JEE)
for a_, d, k in [(3, 4, 20), (5, 3, 15), (-2, 5, 12), (10, -2, 10)]:
    S = F(k, 2) * (2 * a_ + (k - 1) * d)
    add(MA, 'Sequences and series', f'What is the sum of the first {k} terms of the AP {a_}, {a_ + d}, {a_ + 2 * d}, …?', n(S), [n(S + d * k), n(a_ + (k - 1) * d), n(S - 10)], f'S = n/2 [2a + (n − 1)d] = {k}/2 [{2 * a_} + {k - 1}×{d}] = {n(S)}.', 'E', JEE)
for n_, r_ in [(8, 3), (10, 4), (7, 2), (12, 5)]:
    c = math.comb(n_, r_); p = math.perm(n_, r_)
    add(MA, 'Permutations and combinations', f'In how many ways can a committee of {r_} be chosen from {n_} people?', c, [p, c * 2, math.comb(n_, r_ + 1)], f'ⁿCᵣ = {n_}C{r_} = {c}.', 'E', JEE)
    add(MA, 'Permutations and combinations', f'In how many ways can {r_} prizes (first, second, …) be given to {n_} students, one prize each?', p, [c, p // 2, n_ ** r_], f'Order matters: ⁿPᵣ = {n_}P{r_} = {p}.', 'E', JEE)
for n_, k in [(6, 2), (8, 3), (5, 2), (10, 4)]:
    add(MA, 'Probability', f'A fair coin is tossed {n_} times. What is the probability of getting exactly {k} heads?', n(F(math.comb(n_, k), 2 ** n_)), [n(F(k, n_)), n(F(1, 2 ** k)), n(F(math.comb(n_, k) + 1, 2 ** n_))], f'P = ⁿCₖ/2ⁿ = {math.comb(n_, k)}/{2 ** n_} = {n(F(math.comb(n_, k), 2 ** n_))}.', 'M', JEE)
for s_ in [5, 7, 9, 10]:
    ways = sum(1 for a in range(1, 7) for b in range(1, 7) if a + b == s_)
    add(MA, 'Probability', f'Two dice are thrown. What is the probability that the sum is {s_}?', n(F(ways, 36)), [n(F(ways + 1, 36)), n(F(1, s_)), n(F(ways, 12))], f'{ways} favourable outcomes out of 36: {n(F(ways, 36))}.', 'E', JEE)
for (x1, y1), (x2, y2) in [((1, 2), (4, 6)), ((-2, 3), (4, -5)), ((0, 0), (5, 12)), ((3, -1), (-3, 7))]:
    d = math.hypot(x2 - x1, y2 - y1); mslope = F(y2 - y1, x2 - x1)
    add(MA, 'Coordinate geometry', f'What is the distance between the points ({x1}, {y1}) and ({x2}, {y2})?', n(d), [n(d + 1), n(abs(x2 - x1) + abs(y2 - y1)), n(d * 2)], f'd = √[({x2 - x1})² + ({y2 - y1})²] = {n(d)}.', 'E', JEE + IAF)
    add(MA, 'Coordinate geometry', f'What is the slope of the line through ({x1}, {y1}) and ({x2}, {y2})?', n(mslope), [n(-mslope), n(1 / mslope), n(mslope + 1)], f'm = ({y2} − {y1})/({x2} − {x1}) = {n(mslope)}.', 'E', JEE + IAF)
for h, k, r in [(2, -3, 5), (-1, 4, 3), (0, 2, 6)]:
    c = h * h + k * k - r * r
    eq = f'x² + y² {"−" if h > 0 else "+"} {abs(2 * h)}x {"−" if k > 0 else "+"} {abs(2 * k)}y {"+" if c >= 0 else "−"} {abs(c)} = 0'.replace(' + 0x', '').replace(' − 0x', '')
    add(MA, 'Circles', f'What are the centre and radius of the circle {eq}?', f'centre ({h}, {k}), radius {r}', [f'centre ({-h}, {-k}), radius {r}', f'centre ({h}, {k}), radius {r * r}', f'centre ({k}, {h}), radius {r}'], f'Compare with x² + y² + 2gx + 2fy + c = 0: centre (−g, −f) = ({h}, {k}), radius √(g² + f² − c) = {r}.', 'M', JEE)
for k in [2, 3, 4]:
    add(MA, 'Limits and derivatives', f'What is lim (x→0) sin({k}x)/x?', k, [1, 0, F(1, k)], f'sin({k}x)/x = {k} × sin({k}x)/({k}x) → {k} × 1 = {k}.', 'E', JEE)
for a_, p in [(3, 4), (5, 3), (2, 5), (7, 2)]:
    add(MA, 'Limits and derivatives', f'What is the derivative of {a_}x^{p} with respect to x?', f'{a_ * p}x^{p - 1}' if p - 1 != 1 else f'{a_ * p}x', [f'{a_}x^{p - 1}', f'{a_ * p}x^{p}', f'{a_ * (p + 1)}x^{p - 1}' if p - 1 != 1 else f'{a_ * (p + 1)}x'], f'd/dx (axⁿ) = naxⁿ⁻¹ = {a_ * p}x^{p - 1}.', 'E', JEE + IAF + JAM)
for a_, b_ in [(0, 2), (1, 3), (0, 1), (2, 4)]:
    val = F(b_ ** 3 - a_ ** 3, 3)
    add(MA, 'Integrals', f'Evaluate the definite integral of x² from {a_} to {b_}.', n(val), [n(F(b_ ** 2 - a_ ** 2, 2)), n(val + 1), n(b_ ** 3 - a_ ** 3)], f'∫x² dx = x³/3; [{b_}³ − {a_}³]/3 = {n(val)}.', 'E', JEE + JAM)
for mtx in [((2, 3), (1, 4)), ((5, -2), (3, 1)), ((1, 2), (3, 4)), ((4, 6), (2, 3))]:
    (a, b), (c, d) = mtx; det = a * d - b * c
    add(MA, 'Matrices and determinants', f'What is the determinant of the matrix [[{a}, {b}], [{c}, {d}]]?', det, [a * d + b * c, det + 2, a * b - c * d], f'det = ad − bc = {a}×{d} − {b}×{c} = {det}.', 'E', JEE + JAM)
for z in [(3, 4), (5, 12), (8, 6), (1, 1)]:
    mod = math.hypot(*z)
    add(MA, 'Complex numbers', f'What is the modulus of the complex number {z[0]} + {z[1]}i?', n(mod), [n(z[0] + z[1]), n(mod * mod), n(mod + 1)], f'|z| = √({z[0]}² + {z[1]}²) = {n(mod)}.', 'E', JEE)
for n_ in [5, 6, 8]:
    k = 2
    add(MA, 'Binomial theorem', f'What is the coefficient of x² in the expansion of (1 + x)^{n_}?', math.comb(n_, k), [n_, math.comb(n_, 3), n_ * 2], f'Coefficient = ⁿC₂ = {n_}C2 = {math.comb(n_, k)}.', 'E', JEE)
# ---------- JAM maths and physics ----------
for mtx in [((2, 0), (0, 3)), ((4, 1), (2, 3)), ((3, 1), (0, 5)), ((2, 1), (1, 2))]:
    (a, b), (c, d) = mtx; tr = a + d; det = a * d - b * c; D = tr * tr - 4 * det; s = math.isqrt(D)
    e1, e2 = F(tr + s, 2), F(tr - s, 2)
    add(MA, 'Linear algebra', f'What are the eigenvalues of the matrix [[{a}, {b}], [{c}, {d}]]?', f'{n(e1)} and {n(e2)}', [f'{a} and {d}' if {a, d} != {e1, e2} else f'{n(e1 + 1)} and {n(e2)}', f'{n(e1 + 1)} and {n(e2 + 1)}', f'{n(-e1)} and {n(-e2)}'], f'λ² − (trace)λ + det = 0 → λ² − {tr}λ + {det} = 0, so λ = {n(e1)}, {n(e2)}.', 'M', JAM)
for p in [2, 3, 0.5]:
    conv = p > 1
    add(MA, 'Sequences and series (real analysis)', f'The series Σ 1/n^{p} (n = 1 to ∞) is:', 'convergent' if conv else 'divergent', ['divergent' if conv else 'convergent', 'oscillatory', 'convergent only for even n'], f'The p-series converges iff p > 1; here p = {p}.', 'M', JAM)
for f_, x0, ans, why in [('x³ − 3x', 1, 'local minimum', 'f″(1) = 6 > 0'), ('x³ − 3x', -1, 'local maximum', 'f″(−1) = −6 < 0'), ('x⁴', 0, 'local minimum', 'f(x) ≥ 0 = f(0) for all x')]:
    add(MA, 'Calculus (real analysis)', f'For f(x) = {f_}, the point x = {x0} is a:', ans, ['local maximum' if ans == 'local minimum' else 'local minimum', 'point of inflection only', 'point where f is not differentiable'], f'f′({x0}) = 0 and {why}, so it is a {ans}.', 'M', JAM)
for a_, b_ in [(1, 2), (2, 3), (3, 1)]:
    add(MA, 'Differential equations', f'What is the general solution of dy/dx = {a_}y?', f'y = Ce^({a_}x)', [f'y = Ce^(−{a_}x)', f'y = {a_}x + C', f'y = Cx^{a_}'], f'Separate variables: dy/y = {a_} dx, so ln y = {a_}x + c, y = Ce^({a_}x).', 'E', JAM)
for grp, o in [('Z₆ (integers mod 6 under addition)', '6'), ('S₃ (permutations of 3 objects)', '6'), ('Z₄ × Z₂', '8')]:
    add(MA, 'Group theory', f'What is the order of the group {grp}?', o, [str(int(o) // 2), str(int(o) * 2), str(int(o) + 1)], f'The group {grp} has {o} elements.', 'E', JAM)
add(MA, 'Group theory', 'Which of these groups is NOT abelian?', 'S₃', ['Z₆', 'Z₂ × Z₃', 'Z₄'], 'S₃ is the smallest non-abelian group; cyclic groups are abelian.', 'M', JAM)
for v in [(1, 2, 2), (3, 0, 4), (2, 3, 6)]:
    mag = math.sqrt(sum(x * x for x in v))
    add(MA, 'Vector calculus', f'What is the magnitude of the vector {v[0]}i + {v[1]}j + {v[2]}k?', n(mag), [n(sum(v)), n(mag * mag), n(mag + 1)], f'|v| = √({v[0]}² + {v[1]}² + {v[2]}²) = {n(mag)}.', 'E', JAM + JEE)
add(MA, 'Vector calculus', 'What is the divergence of the vector field F = x i + y j + z k?', '3', ['0', '1', 'x + y + z'], '∇·F = ∂x/∂x + ∂y/∂y + ∂z/∂z = 3.', 'M', JAM)
add(MA, 'Vector calculus', 'The curl of the gradient of any twice-differentiable scalar field is:', 'zero', ['the Laplacian', 'the field itself', 'undefined'], '∇ × (∇φ) = 0 identically.', 'M', JAM)
for T, wl in [(5000, None), (6000, None), (3000, None)]:
    lam = 2.898e-3 / T * 1e9
    add(PH, 'Thermal physics', f'Using Wien\'s law (b = 2.898 × 10⁻³ m K), at what wavelength does a black body at {T} K emit most strongly?', f'{n(lam, 0)} nm', [f'{n(lam * 2, 0)} nm', f'{n(lam / 2, 0)} nm', f'{n(lam + 100, 0)} nm'], f'λmax = b/T = 2.898 × 10⁻³ / {T} m ≈ {n(lam, 0)} nm.', 'M', JAM + JEE)
for nq in [2, 3, 4]:
    E = -13.6 / nq ** 2
    add(PH, 'Quantum and atomic physics', f'What is the energy of the electron in the n = {nq} level of a hydrogen atom?', f'{n(E)} eV', [f'{n(-13.6 / nq)} eV', f'{n(13.6 / nq ** 2)} eV', f'{n(E - 1)} eV'], f'Eₙ = −13.6/n² eV = −13.6/{nq * nq} = {n(E)} eV.', 'E', JAM + JEE)
for L_ in [1, 2]:
    add(PH, 'Quantum and atomic physics', f'For a particle in a one-dimensional infinite box, how does the energy of level n depend on n?', 'proportional to n²', ['proportional to n', 'proportional to 1/n²', 'independent of n'], 'Eₙ = n²h²/(8mL²), so energy grows as n².', 'M', JAM) if L_ == 1 else None
add(PH, 'Special relativity', 'A particle moves at 0.6c. What is its Lorentz factor γ?', '1.25', ['1.6', '0.8', '1.67'], 'γ = 1/√(1 − 0.36) = 1/0.8 = 1.25.', 'M', JAM)
add(PH, 'Special relativity', 'A rod of proper length 1 m moves along its length at 0.8c. What length does a stationary observer measure?', '0.6 m', ['0.8 m', '1.67 m', '0.36 m'], 'L = L₀√(1 − 0.64) = 0.6 m.', 'M', JAM)
add(PH, 'Electromagnetism', 'Gauss\'s law relates the electric flux through a closed surface to:', 'the charge enclosed divided by ε₀', ['the current through the surface', 'the magnetic field inside', 'the surface area only'], 'Φ = Q_enclosed/ε₀.', 'E', JAM + JEE)
add(PH, 'Electromagnetism', 'Which Maxwell equation expresses that there are no magnetic monopoles?', '∇·B = 0', ['∇·E = ρ/ε₀', '∇×E = −∂B/∂t', '∇×B = μ₀J'], 'Zero divergence of B means magnetic field lines have no sources.', 'M', JAM)
# ---------- AISSEE (Class 6 and 9 level maths and GK) ----------
for a_, b_ in [(348, 276), (1205, 987), (4560, 3999), (782, 619)]:
    add(MA, 'Arithmetic (school)', f'What is {a_} − {b_}?', a_ - b_, [a_ - b_ + 10, a_ - b_ - 1, a_ + b_], f'{a_} − {b_} = {a_ - b_}.', 'E', AIS)
for a_, b_ in [(24, 15), (36, 25), (125, 8), (48, 12)]:
    add(MA, 'Arithmetic (school)', f'What is {a_} × {b_}?', a_ * b_, [a_ * b_ + a_, a_ * b_ - b_, a_ + b_], f'{a_} × {b_} = {a_ * b_}.', 'E', AIS)
for x in [(3, 'x + 5 = 12', 7), (2, '3x − 4 = 11', 5), (4, '2x + 9 = 25', 8), (5, '5x = 45', 9)]:
    add(MA, 'Algebra (school)', f'Solve: {x[1]}. What is x?', x[2], [x[2] + 1, x[2] - 2, x[2] * 2], f'Solving {x[1]} gives x = {x[2]}.', 'E', AIS)
for s_ in [(3, 4, 5), (6, 8, 10), (5, 12, 13), (8, 15, 17)]:
    add(MA, 'Geometry (school)', f'In a right-angled triangle the two shorter sides are {s_[0]} cm and {s_[1]} cm. What is the hypotenuse?', f'{s_[2]} cm', [f'{s_[0] + s_[1]} cm', f'{s_[2] + 1} cm', f'{s_[1]} cm'], f'By Pythagoras, √({s_[0]}² + {s_[1]}²) = {s_[2]} cm.', 'E', AIS)
for r_ in [7, 14]:
    add(MA, 'Mensuration (school)', f'Taking π = 22/7, what is the area of a circle of radius {r_} cm?', f'{22 * r_ * r_ // 7} cm²', [f'{44 * r_ // 7} cm²', f'{22 * r_ * r_ // 7 + 22} cm²', f'{2 * r_ * r_} cm²'], f'A = πr² = 22/7 × {r_}² = {22 * r_ * r_ // 7} cm².', 'E', AIS)
for a_ in [2, 3, 5]:
    add(MA, 'Algebra (school)', f'What is the value of (a + b)² when a = {a_} and b = {a_ + 1}?', (2 * a_ + 1) ** 2, [a_ ** 2 + (a_ + 1) ** 2, (2 * a_ + 1) ** 2 + 2, 2 * a_ + 1], f'a + b = {2 * a_ + 1}; squared = {(2 * a_ + 1) ** 2}.', 'E', AIS)
AG = [
 ('Who is known as the "Father of the Indian Constitution"?', 'Dr B. R. Ambedkar', ['Jawaharlal Nehru', 'Mahatma Gandhi', 'Rajendra Prasad'], 'Dr Ambedkar chaired the Drafting Committee.'),
 ('Which is the national aquatic animal of India?', 'Ganges river dolphin', ['Blue whale', 'Crocodile', 'Olive ridley turtle'], 'The Gangetic dolphin was declared the national aquatic animal in 2009.'),
 ('The Indian Military Academy is located at:', 'Dehradun', ['Pune', 'Chennai', 'Secunderabad'], 'IMA, which trains Army officers, is at Dehradun.'),
 ('The National Defence Academy is located at:', 'Khadakwasla, Pune', ['Dehradun', 'Ezhimala', 'Gwalior'], 'NDA trains cadets of all three services at Khadakwasla near Pune.'),
 ('The highest gallantry award of India in wartime is the:', 'Param Vir Chakra', ['Ashoka Chakra', 'Maha Vir Chakra', 'Kirti Chakra'], 'The Param Vir Chakra is the highest wartime gallantry award; the Ashoka Chakra is its peacetime equivalent.'),
 ('Who was the first Field Marshal of India?', 'Sam Manekshaw', ['K. M. Cariappa', 'Bipin Rawat', 'Arjan Singh'], 'Sam Manekshaw was made Field Marshal in January 1973; K. M. Cariappa in 1986.'),
 ('Sainik Schools are run by the Sainik Schools Society under which ministry?', 'Ministry of Defence', ['Ministry of Education', 'Ministry of Home Affairs', 'Ministry of Sports'], 'The Sainik Schools Society works under the Ministry of Defence.'),
 ('Which planet is the largest in our solar system?', 'Jupiter', ['Saturn', 'Earth', 'Neptune'], 'Jupiter is the largest planet.'),
 ('Which gas is most abundant in the Earth\'s atmosphere?', 'Nitrogen', ['Oxygen', 'Carbon dioxide', 'Argon'], 'About 78% of air is nitrogen.'),
 ('The Tropic of Cancer passes through how many Indian states?', '8', ['6', '10', '12'], 'It passes through Gujarat, Rajasthan, MP, Chhattisgarh, Jharkhand, West Bengal, Tripura and Mizoram.'),
 ('Which is the smallest state of India by area?', 'Goa', ['Sikkim', 'Tripura', 'Kerala'], 'Goa is the smallest state by area.'),
 ('India\'s first satellite was:', 'Aryabhata', ['Rohini', 'Bhaskara', 'INSAT-1A'], 'Aryabhata was launched in 1975.'),
 ('Which organ of the human body produces insulin?', 'Pancreas', ['Liver', 'Kidney', 'Heart'], 'Beta cells of the pancreas produce insulin.'),
 ('Who wrote the national anthem "Jana Gana Mana"?', 'Rabindranath Tagore', ['Bankim Chandra Chattopadhyay', 'Sarojini Naidu', 'Muhammad Iqbal'], 'Tagore wrote it; "Vande Mataram" is by Bankim Chandra.'),
 ('The Dandi March of 1930 was against the tax on:', 'salt', ['cotton', 'land', 'tea'], 'Gandhi led the Salt March to Dandi in 1930.'),
]
for q, a, w, m in AG: add(GA, 'General knowledge (school)', q, a, w, m, 'E', AIS)
# ---------- Air Force: English ----------
IE = [
 ('Choose the word closest in meaning to "abundant".', 'plentiful', ['scarce', 'tiny', 'hidden'], 'Abundant means existing in large quantities.'),
 ('Choose the word opposite in meaning to "expand".', 'contract', ['enlarge', 'extend', 'swell'], 'Expand means grow larger; contract means shrink.'),
 ('Fill in the blank: The pilot, along with his crew, ___ ready for take-off.', 'is', ['are', 'were', 'have been'], 'The subject is "the pilot" (singular); "along with his crew" does not change it.'),
 ('Fill in the blank: He is good ___ mathematics.', 'at', ['in', 'on', 'with'], 'We say "good at" a subject or skill.'),
 ('Choose the correctly spelt word.', 'manoeuvre', ['maneouvre', 'manouvre', 'manoeuver'], 'The British spelling used in India is "manoeuvre".'),
 ('One word for "a place where aircraft are kept and repaired":', 'hangar', ['hanger', 'harbour', 'garage'], 'A hangar houses aircraft; a hanger holds clothes.'),
 ('The idiom "to keep one\'s fingers crossed" means:', 'to hope for a good outcome', ['to be confused', 'to cheat', 'to stay silent'], 'It means hoping that something turns out well.'),
 ('Choose the correct sentence.', 'Neither of the answers is correct.', ['Neither of the answers are correct.', 'Neither of the answer is correct.', 'Neither of the answers were correct.'], '"Neither" is singular and takes "is".'),
 ('Change to indirect speech: She said, "I will come tomorrow."', 'She said that she would come the next day.', ['She said that I will come tomorrow.', 'She said that she will come tomorrow.', 'She says that she would come the next day.'], '"Will" becomes "would" and "tomorrow" becomes "the next day" after a past reporting verb.'),
 ('Choose the passive form: The engineers are repairing the runway.', 'The runway is being repaired by the engineers.', ['The runway was repaired by the engineers.', 'The runway has been repaired by the engineers.', 'The runway is repaired by the engineers.'], 'Present continuous passive: is/are being + past participle.'),
]
for q, a, w, m in IE: add(EN, 'English (Air Force)', q, a, w, m, 'E', IAF)

print(json.dumps([x for x in Q if x], ensure_ascii=False, indent=0))
