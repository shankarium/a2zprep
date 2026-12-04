from . import Q
X = 'JEEA'
P, C, M = 'Physics', 'Chemistry', 'Mathematics'
PH, CH, MA = 'Physics', 'Chemistry', 'Mathematics'

Q(X, PH, P, 'Work, energy and power', 'M', 'A block is released from rest at height h on a smooth incline. At the bottom it moves onto a rough horizontal floor with coefficient of kinetic friction μ. How far does it slide on the floor before stopping?',
  ['h', 'μh', 'h/μ', 'h/(2μ)'], 2, 'Energy: mgh = μmg·d, so d = h/μ. The incline angle does not matter because the incline is smooth.', 'Work–energy theorem avoids finding the speed at the bottom.', '')
Q(X, PH, P, 'Capacitors', 'E', 'Capacitors of 2 μF and 3 μF are connected in series across a 10 V battery. What charge does each capacitor carry?',
  ['12 μC', '20 μC', '30 μC', '50 μC'], 0, 'C_eq = (2 × 3)/(2 + 3) = 1.2 μF. Q = 1.2 × 10 = 12 μC, the same on each in series.', '', '50 μC uses the parallel combination.')
Q(X, PH, P, 'Kinematics', 'M', 'A projectile is launched at 60° to the horizontal. What is the ratio of its maximum height to its horizontal range?',
  ['√3 : 4', '√3 : 2', '1 : 4', '4 : √3'], 0, 'H/R = (u² sin²θ / 2g)/(u² sin 2θ / g) = tan θ / 4 = √3/4.', 'H/R = tan θ / 4.', '')
Q(X, PH, P, 'Rotational motion', 'M', 'A thin ring rolls without slipping on a horizontal surface. What fraction of its total kinetic energy is rotational?',
  ['1/3', '1/2', '2/3', '2/5'], 1, 'For a ring I = MR², so rotational KE = (1/2)MR²(v/R)² = (1/2)Mv², equal to translational KE. Fraction = 1/2.', '', '1/3 applies to a solid cylinder.')
Q(X, PH, P, 'Ray optics', 'H', 'A thin glass lens (μ = 1.5) has a focal length of 20 cm in air. What is its focal length when immersed in water (μ = 4/3)?',
  ['20 cm', '40 cm', '60 cm', '80 cm'], 3, 'By the lens-maker formula, 1/f ∝ (μ_rel − 1). In air: 0.5. In water: 1.5/(4/3) − 1 = 0.125. f increases by 0.5/0.125 = 4 times: 80 cm.', '', '')
Q(X, PH, P, 'Nuclear physics', 'E', 'What fraction of a radioactive sample remains undecayed after three half-lives?',
  ['1/3', '1/6', '1/8', '1/9'], 2, '(1/2)³ = 1/8.', '', '')
Q(X, PH, P, 'Thermodynamics', 'H', 'A monatomic ideal gas is compressed adiabatically to half its volume. Its absolute temperature becomes:',
  ['2 times', '2^(2/3) times', '2^(5/3) times', '2^(1/3) times'], 1, 'TV^(γ − 1) is constant with γ = 5/3, so T₂/T₁ = (V₁/V₂)^(2/3) = 2^(2/3).', '', '2^(5/3) is the pressure ratio.')
Q(X, PH, P, 'Magnetic effects of current', 'M', 'A wire carrying current I is bent into a semicircle of radius R. What is the magnetic field at the centre due to the semicircular part?',
  ['μ₀I/(2R)', 'μ₀I/(4R)', 'μ₀I/(4πR)', 'μ₀I/(2πR)'], 1, 'A full loop gives μ₀I/(2R); half the loop gives half: μ₀I/(4R).', '', '')
Q(X, PH, P, 'Atoms', 'M', 'In the Bohr model, what is the ratio of the radius of the n = 2 orbit of He⁺ to the radius of the n = 1 orbit of hydrogen?',
  ['1', '2', '4', '1/2'], 1, 'r ∝ n²/Z: He⁺ (n = 2, Z = 2) gives 4/2 = 2; H (n = 1, Z = 1) gives 1. Ratio 2.', '', '')
Q(X, PH, P, 'Oscillations', 'M', 'A mass m hangs from two identical springs of constant k connected in series. What is the period of oscillation?',
  ['2π√(m/k)', '2π√(m/(2k))', '2π√(2m/k)', 'π√(m/k)'], 2, 'Series: k_eq = k/2. T = 2π√(m/k_eq) = 2π√(2m/k).', '', 'Parallel springs would give 2π√(m/2k).')

Q(X, CH, C, 'Coordination compounds', 'E', 'How many geometrical isomers does the octahedral complex [Co(NH₃)₄Cl₂]⁺ have?',
  ['1', '2', '3', '4'], 1, 'MA₄B₂ shows cis and trans isomers.', '', '')
Q(X, CH, C, 'Ionic solids', 'M', 'Which of these has the highest lattice energy?',
  ['NaCl', 'KCl', 'MgO', 'CaO'], 2, 'Lattice energy rises with ionic charge and falls with ionic size. MgO has 2+/2− ions and the smaller cation (Mg²⁺ vs Ca²⁺).', '', '')
Q(X, CH, C, 'Hydrocarbons', 'E', 'Ozonolysis of but-2-ene followed by reductive work-up (Zn/H₂O) gives:',
  ['two molecules of ethanal', 'one molecule of propanone', 'methanal and propanal', 'ethanoic acid'], 0, 'Cleaving CH₃CH=CHCH₃ at the double bond gives 2 CH₃CHO.', '', 'Oxidative work-up would give ethanoic acid.')
Q(X, CH, C, 'Thermodynamics', 'M', 'A reaction has ΔH = +40 kJ mol⁻¹ and ΔS = +100 J K⁻¹ mol⁻¹. Above what temperature is it spontaneous?',
  ['40 K', '400 K', '4,000 K', 'At all temperatures'], 1, 'ΔG = ΔH − TΔS < 0 when T > ΔH/ΔS = 40,000/100 = 400 K.', '', 'Convert kJ to J before dividing.')
Q(X, CH, C, 'Redox', 'E', 'How many moles of electrons are needed to reduce 1 mol of MnO₄⁻ to Mn²⁺?',
  ['3', '5', '7', '2'], 1, 'Mn goes from +7 to +2: 5 electrons.', '', '')
Q(X, CH, C, 'Solutions', 'M', 'What is the depression in freezing point of a 0.1 molal aqueous NaCl solution? (K_f = 1.86 K kg mol⁻¹; assume complete dissociation.)',
  ['0.186 K', '0.372 K', '0.558 K', '0.093 K'], 1, 'ΔT_f = i K_f m = 2 × 1.86 × 0.1 = 0.372 K.', '', 'Forgetting i = 2 gives 0.186 K.')
Q(X, CH, C, 'Chemical bonding', 'E', 'What is the hybridisation of sulfur in SF₆?',
  ['sp³', 'sp³d', 'sp³d²', 'dsp²'], 2, 'Six bond pairs, no lone pairs: octahedral, sp³d².', '', '')
Q(X, CH, C, 'Alcohols and phenols', 'M', 'Which is the most acidic?',
  ['Phenol', 'p-Nitrophenol', 'p-Cresol', 'Ethanol'], 1, 'The –NO₂ group at the para position stabilises the phenoxide ion by resonance and induction.', '', 'The –CH₃ in p-cresol donates electrons and lowers acidity.')
Q(X, CH, C, 'Aldehydes and ketones', 'E', 'Which of these undergoes the Cannizzaro reaction?',
  ['Ethanal', 'Propanal', 'Benzaldehyde', 'Propanone'], 2, 'The Cannizzaro reaction needs an aldehyde with no α-hydrogen; benzaldehyde has none.', '', 'Ethanal and propanal undergo aldol condensation instead.')
Q(X, CH, C, 'd- and f-block elements', 'M', 'What is the spin-only magnetic moment of Cr³⁺?',
  ['1.73 BM', '2.83 BM', '3.87 BM', '4.90 BM'], 2, 'Cr³⁺ is d³ with 3 unpaired electrons: μ = √(n(n + 2)) = √15 ≈ 3.87 BM.', '', '')

Q(X, MA, M, 'Quadratic equations', 'M', 'How many real solutions does |x|² − 3|x| + 2 = 0 have?',
  ['2', '3', '4', '0'], 2, '(|x| − 1)(|x| − 2) = 0, so |x| = 1 or 2, giving x = ±1, ±2.', '', '')
Q(X, MA, M, 'Definite integrals', 'E', 'Evaluate ∫ sin²x dx from 0 to π/2.',
  ['π/2', 'π/4', '1/2', '1'], 1, 'sin²x = (1 − cos 2x)/2. Integral = [x/2 − sin 2x / 4] from 0 to π/2 = π/4.', '', '')
Q(X, MA, M, 'Complex numbers', 'E', 'The locus of z satisfying |z − 1| = |z + 1| in the complex plane is:',
  ['the real axis', 'the imaginary axis', 'a circle of radius 1', 'the line y = x'], 1, 'z is equidistant from 1 and −1, so it lies on their perpendicular bisector, x = 0.', '', '')
Q(X, MA, M, 'Probability', 'E', 'Two cards are drawn without replacement from a pack of 52. What is the probability that both are aces?',
  ['1/169', '1/221', '1/26', '4/221'], 1, '(4/52) × (3/51) = 12/2652 = 1/221.', '', '1/169 assumes replacement.')
Q(X, MA, M, 'Area under curves', 'M', 'Find the area enclosed between y = x² and y = x.',
  ['1/2', '1/3', '1/6', '1/12'], 2, 'They meet at x = 0 and 1. Area = ∫₀¹ (x − x²) dx = 1/2 − 1/3 = 1/6.', '', '')
Q(X, MA, M, 'Binomial theorem', 'M', 'How many terms are there in the expansion of (a + b + c)⁴?',
  ['5', '12', '15', '81'], 2, 'Number of terms = C(n + 2, 2) = C(6, 2) = 15.', 'Terms in (a + b + c)ⁿ = (n + 1)(n + 2)/2.', '81 counts ordered products, not distinct terms.')
Q(X, MA, M, 'Limits', 'E', 'Evaluate the limit of (1 − cos x)/x² as x → 0.',
  ['0', '1/2', '1', '2'], 1, '1 − cos x = 2 sin²(x/2) ≈ x²/2, so the limit is 1/2.', '', '')
Q(X, MA, M, 'Matrices and determinants', 'M', 'A is a 3 × 3 matrix with |A| = 3. Find |adj A|.',
  ['3', '9', '27', '1/3'], 1, '|adj A| = |A|ⁿ⁻¹ = 3² = 9.', '', '')
Q(X, MA, M, 'Quadratic equations', 'E', 'If α and β are the roots of x² − 5x + 6 = 0, find α² + β².',
  ['11', '13', '25', '37'], 1, 'α + β = 5, αβ = 6. α² + β² = 25 − 12 = 13.', '', '')
Q(X, MA, M, 'Straight lines', 'E', 'What is the distance between the parallel lines 3x + 4y = 5 and 3x + 4y = 15?',
  ['1', '2', '3', '10'], 1, 'd = |15 − 5|/√(3² + 4²) = 10/5 = 2.', '', '')
