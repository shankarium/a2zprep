from . import Q
X = 'JAM'
P, C, M = 'Physics (PH)', 'Chemistry (CY)', 'Mathematics (MA)'
PH, CH, MA = 'Physics', 'Chemistry', 'Mathematics'

Q(X, PH, P, 'Mechanics', 'E', 'The moment of inertia of a uniform solid sphere of mass M and radius R about a diameter is:',
  ['(2/3) MR²', '(2/5) MR²', '(1/2) MR²', 'MR²'], 1, 'For a solid sphere, I = (2/5)MR².', '', '(2/3)MR² is for a thin spherical shell.')
Q(X, PH, P, 'Mechanics', 'E', 'The escape velocity from the Earth\'s surface is about:',
  ['7.9 km/s', '11.2 km/s', '15.0 km/s', '3.0 km/s'], 1, 'vₑ = √(2GM/R) ≈ 11.2 km/s.', '', '7.9 km/s is the orbital speed near the surface.')
Q(X, PH, P, 'Oscillations', 'E', 'For a simple harmonic oscillator, if the amplitude is doubled, the total energy becomes:',
  ['the same', 'double', 'four times', 'half'], 2, 'E = (1/2)kA², so doubling A multiplies E by 4.', '', '')
Q(X, PH, P, 'Optics', 'E', 'In Young\'s double-slit experiment, the slit separation is halved and everything else is unchanged. The fringe width:',
  ['halves', 'doubles', 'stays the same', 'becomes four times'], 1, 'β = λD/d, so halving d doubles β.', '', '')
Q(X, PH, P, 'Thermodynamics', 'E', 'A Carnot engine works between 500 K and 300 K. Its efficiency is:',
  ['40%', '60%', '25%', '67%'], 0, 'η = 1 − T_cold/T_hot = 1 − 300/500 = 0.4.', '', '')
Q(X, PH, P, 'Electromagnetism', 'E', 'The electric field inside a uniformly charged thin spherical shell is:',
  ['maximum at the centre', 'zero everywhere inside', 'equal to that on the surface', 'proportional to the distance from the centre'], 1,
  'A Gaussian sphere inside the shell encloses no charge, and by symmetry E = 0.', '', 'E ∝ r applies inside a uniformly charged solid sphere.')
Q(X, PH, P, 'Special relativity', 'E', 'What is the Lorentz factor γ for a particle moving at 0.6c?',
  ['1.25', '1.67', '0.8', '1.5'], 0, 'γ = 1/√(1 − 0.36) = 1/0.8 = 1.25.', '', '0.8 is √(1 − v²/c²), not its reciprocal.')
Q(X, PH, P, 'Modern physics', 'E', 'In the photoelectric effect, the stopping potential depends on:',
  ['the intensity of light only', 'the frequency of light (and the metal\'s work function)', 'the area of the metal plate', 'the exposure time'], 1,
  'eV₀ = hν − φ. Intensity changes the number of electrons, not their maximum energy.', '', '')
Q(X, PH, P, 'Solid state physics', 'E', 'Bragg\'s law for X-ray diffraction is:',
  ['nλ = d sin θ', 'nλ = 2d sin θ', 'nλ = 2d cos θ', 'λ = 2nd tan θ'], 1, 'Constructive interference occurs when the path difference 2d sin θ equals nλ.', '', '')
Q(X, PH, P, 'Electricity', 'M', 'A wire is stretched uniformly to twice its length (its volume stays constant). Its resistance becomes:',
  ['twice', 'four times', 'half', 'unchanged'], 1, 'R = ρL/A. Length doubles and area halves, so R × 2 × 2 = 4R.', '', 'Doubling only the length ignores the thinner cross-section.')

Q(X, CH, C, 'Ionic equilibrium', 'E', 'What is the pH of 0.001 M HCl?',
  ['1', '2', '3', '11'], 2, 'HCl is fully ionised: [H⁺] = 10⁻³ M, pH = 3.', '', '')
Q(X, CH, C, 'Chemical bonding', 'E', 'Which of these has the highest boiling point?',
  ['H₂O', 'H₂S', 'H₂Se', 'H₂Te'], 0, 'Water forms strong hydrogen bonds, giving it the highest boiling point despite its low molar mass.', '', 'Among the others, boiling point rises with molar mass.')
Q(X, CH, C, 'Molecular orbital theory', 'E', 'What is the bond order of O₂?',
  ['1', '1.5', '2', '2.5'], 2, '(Bonding − antibonding electrons)/2 = (10 − 6)/2 = 2.', '', '')
Q(X, CH, C, 'Acids and bases', 'E', 'Which of these is a Lewis acid?',
  ['NH₃', 'BF₃', 'H₂O', 'Cl⁻'], 1, 'BF₃ has an incomplete octet and accepts an electron pair.', '', 'NH₃ is a Lewis base (donates its lone pair).')
Q(X, CH, C, 'Organic reaction mechanisms', 'E', 'An SN2 reaction at a chiral carbon proceeds with:',
  ['retention of configuration', 'inversion of configuration', 'racemisation', 'no change in bonding'], 1, 'Backside attack by the nucleophile inverts the configuration (Walden inversion).', '', 'Racemisation is typical of SN1.')
Q(X, CH, C, 'Nomenclature', 'E', 'What is the IUPAC name of CH₃CH₂CHO?',
  ['Propanone', 'Propanal', 'Propanol', 'Ethanal'], 1, 'A three-carbon chain ending in an aldehyde group: propanal.', '', 'Propanone is CH₃COCH₃.')
Q(X, CH, C, 'Chemical equilibrium', 'M', 'For H₂(g) + I₂(g) ⇌ 2HI(g), increasing the total pressure at constant temperature will:',
  ['shift the equilibrium to the right', 'shift the equilibrium to the left', 'not shift the equilibrium', 'change Kc'], 2, 'Moles of gas are equal on both sides (2 = 2), so pressure has no effect on the position of equilibrium.', 'Compare total gaseous moles on each side.', 'Kc depends only on temperature.')
Q(X, CH, C, 'Chemical kinetics', 'E', 'A first-order reaction has k = 0.0693 min⁻¹. What is its half-life?',
  ['1 min', '6.93 min', '10 min', '100 min'], 2, 't½ = 0.693/k = 0.693/0.0693 = 10 min.', '', '')

Q(X, MA, M, 'Group theory', 'M', 'In the group ℤ₁₂ under addition modulo 12, what is the order of the element 8?',
  ['2', '3', '4', '12'], 1, 'Order = 12/gcd(8, 12) = 12/4 = 3. Check: 8, 16 ≡ 4, 24 ≡ 0.', '', '')
Q(X, MA, M, 'Linear algebra', 'E', 'What is the determinant of the upper triangular matrix [[1, 2, 3], [0, 4, 5], [0, 0, 6]]?',
  ['24', '12', '0', '30'], 0, 'For a triangular matrix, the determinant is the product of the diagonal: 1 × 4 × 6 = 24.', '', '')
Q(X, MA, M, 'Real analysis', 'E', 'The p-series Σ 1/nᵖ converges if and only if:',
  ['p > 0', 'p ≥ 1', 'p > 1', 'p < 1'], 2, 'By the integral test, it converges for p > 1 and diverges for p ≤ 1 (p = 1 is the harmonic series).', '', 'p = 1 diverges.')
Q(X, MA, M, 'Real analysis', 'M', 'The radius of convergence of the power series Σ xⁿ/n! is:',
  ['0', '1', 'e', 'Infinite'], 3, 'Ratio test: |x|/(n + 1) → 0 for every x, so it converges everywhere (it is eˣ).', '', '')
Q(X, MA, M, 'Differential equations', 'E', 'The general solution of y\'\' + y = 0 is:',
  ['y = Aeˣ + Be⁻ˣ', 'y = A cos x + B sin x', 'y = (A + Bx)eˣ', 'y = Ax + B'], 1, 'Auxiliary equation m² + 1 = 0 gives m = ±i, so y = A cos x + B sin x.', '', 'Aeˣ + Be⁻ˣ solves y\'\' − y = 0.')
Q(X, MA, M, 'Real analysis', 'E', 'The limit of (1 + 1/n)ⁿ as n → ∞ is:',
  ['1', 'e', '∞', '2'], 1, 'This limit defines e ≈ 2.718.', '', '')
Q(X, MA, M, 'Integral calculus', 'E', 'Evaluate ∫ sin x dx from 0 to π.',
  ['0', '1', '2', 'π'], 2, '[−cos x] from 0 to π = −(−1) + 1 = 2.', '', '')
Q(X, MA, M, 'Linear algebra', 'M', 'What is the dimension of the vector space of all 2 × 2 real symmetric matrices?',
  ['2', '3', '4', '1'], 1, 'A symmetric 2 × 2 matrix [[a, b], [b, c]] is fixed by a, b, c: dimension 3.', 'n × n symmetric: n(n + 1)/2.', '')
Q(X, MA, M, 'Real analysis', 'E', 'The function f(x) = |x| at x = 0 is:',
  ['neither continuous nor differentiable', 'continuous but not differentiable', 'differentiable but not continuous', 'continuous and differentiable'], 1,
  'The left and right limits both equal 0 (continuous), but the left derivative is −1 and the right derivative is +1.', '', '')
