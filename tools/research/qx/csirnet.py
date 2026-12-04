from . import Q
X = 'CSIRNET'
A, LS, CS, PS = 'Part A: General Aptitude', 'Life Sciences (Parts B & C)', 'Chemical Sciences (Parts B & C)', 'Physical Sciences (Parts B & C)'
RE, QA, BI, CH, PH = 'Reasoning', 'Quantitative Aptitude', 'Biology', 'Chemistry', 'Physics'

Q(X, QA, A, 'Numerical reasoning', 'E', 'A clock gains 5 minutes every hour. It is set right at 12 noon. What time does it show when the correct time is 6 p.m.?',
  ['6:05 p.m.', '6:25 p.m.', '6:30 p.m.', '6:35 p.m.'], 2, '6 hours × 5 minutes = 30 minutes gained, so it shows 6:30 p.m.', '', '')
Q(X, QA, A, 'Numerical reasoning', 'E', 'A bacterial culture doubles every 20 minutes. Starting with 100 cells, how many cells are there after 2 hours?',
  ['1,200', '3,200', '6,400', '12,800'], 2, '2 hours = 6 doublings: 100 × 2⁶ = 6,400.', '', '')
Q(X, RE, A, 'Logical puzzle', 'M', 'Three boxes are labelled "Apples", "Oranges" and "Mixed". Every label is wrong. You take one fruit from the box labelled "Mixed" and it is an apple. What does the box labelled "Oranges" contain?',
  ['Apples', 'Oranges', 'Mixed fruit', 'Cannot be determined'], 2,
  'The box labelled "Mixed" is not mixed, so it holds only apples. The box labelled "Oranges" cannot hold oranges or apples (already placed), so it holds the mixed fruit. The "Apples" box holds oranges.', '', '')
Q(X, QA, A, 'Geometry', 'M', 'The radius of a cylinder is increased by 20% while its height is unchanged. By what percentage does its volume increase?',
  ['20%', '40%', '44%', '72.8%'], 2, 'V ∝ r²h: 1.2² = 1.44, a 44% increase.', '', '72.8% would apply if every dimension of a solid grew by 20% (1.2³).')
Q(X, QA, A, 'Number system', 'M', 'How many zeros are there at the end of 50! (50 factorial)?',
  ['10', '11', '12', '5'], 2, 'Count factors of 5: ⌊50/5⌋ + ⌊50/25⌋ = 10 + 2 = 12.', '', 'Do not forget the extra 5s in 25 and 50.')
Q(X, RE, A, 'Series', 'E', 'Find the next number: 1, 1, 2, 3, 5, 8, 13, ?',
  ['18', '20', '21', '26'], 2, 'Each term is the sum of the previous two (Fibonacci): 8 + 13 = 21.', '', '')
Q(X, QA, A, 'Statistics', 'E', 'What is the median of 3, 7, 1, 9, 5, 11?',
  ['5', '6', '7', '6.5'], 1, 'Sorted: 1, 3, 5, 7, 9, 11. Median = (5 + 7)/2 = 6.', '', 'Sort the data first.')
Q(X, QA, A, 'Probability', 'E', 'A fair coin is tossed three times. What is the probability of getting at least one head?',
  ['1/2', '3/4', '7/8', '1/8'], 2, '1 − P(no head) = 1 − 1/8 = 7/8.', '"At least one" → 1 − P(none).', '')
Q(X, QA, A, 'Geometry', 'E', 'A 13 m ladder leans against a wall and reaches 12 m up it. How far is its foot from the wall?',
  ['3 m', '5 m', '7 m', '1 m'], 1, '√(13² − 12²) = √25 = 5 m.', '', '')
Q(X, QA, A, 'Numerical reasoning', 'M', '10 litres of a solution contain 20% salt. How much water must evaporate to make it 25% salt?',
  ['1 litre', '2 litres', '2.5 litres', '5 litres'], 1, 'Salt = 2 L. For 25%, total volume = 8 L, so 2 L of water must evaporate.', '', '')
Q(X, RE, A, 'Venn diagrams', 'E', 'In a group of 50 students, 30 like tea, 25 like coffee and 10 like both. How many like neither?',
  ['0', '5', '10', '15'], 1, 'Tea or coffee = 30 + 25 − 10 = 45. Neither = 5.', '', '')
Q(X, QA, A, 'Graphical analysis', 'M', 'A quantity y is plotted against x and gives a straight line through the origin on a log–log graph with slope 2. Which relation fits?',
  ['y ∝ x', 'y ∝ x²', 'y ∝ 2ˣ', 'y ∝ √x'], 1, 'On a log–log plot, log y = n log x + c gives a line of slope n. Slope 2 means y ∝ x².', '', 'An exponential (2ˣ) is a straight line on a semi-log plot, not log–log.')

Q(X, BI, LS, 'Molecular biology', 'E', 'The semi-conservative nature of DNA replication was demonstrated by:',
  ['Hershey and Chase', 'Meselson and Stahl', 'Avery, MacLeod and McCarty', 'Watson and Crick'], 1, 'Meselson and Stahl (1958) used ¹⁵N/¹⁴N labelling and density-gradient centrifugation.', '', 'Hershey–Chase showed DNA is the genetic material.')
Q(X, BI, LS, 'Molecular biology', 'E', 'Which enzyme unwinds the DNA double helix at the replication fork?',
  ['DNA ligase', 'Helicase', 'Primase', 'Topoisomerase'], 1, 'Helicase breaks hydrogen bonds between bases to separate the strands.', '', 'Topoisomerase relieves the supercoiling ahead of the fork; it does not separate strands.')
Q(X, BI, LS, 'Cell biology', 'E', 'In eukaryotic cells, the citric acid (Krebs) cycle takes place in the:',
  ['cytoplasm', 'mitochondrial matrix', 'inner mitochondrial membrane', 'endoplasmic reticulum'], 1, 'Krebs cycle enzymes are in the matrix (succinate dehydrogenase is on the inner membrane).', '', 'Glycolysis occurs in the cytoplasm.')
Q(X, BI, LS, 'Population genetics', 'M', 'In a population in Hardy–Weinberg equilibrium, 16% of individuals show a recessive trait. What is the frequency of heterozygotes?',
  ['0.24', '0.32', '0.48', '0.60'], 2, 'q² = 0.16, q = 0.4, p = 0.6. Heterozygotes = 2pq = 0.48.', '', '0.24 is pq without the factor 2.')
Q(X, BI, LS, 'Genetic engineering', 'E', 'Type II restriction endonucleases typically recognise:',
  ['random sequences', 'palindromic DNA sequences', 'RNA sequences only', 'methylated proteins'], 1, 'They recognise specific palindromic sites, e.g. EcoRI recognises GAATTC.', '', '')
Q(X, BI, LS, 'Immunology', 'E', 'The CD4 marker is found mainly on:',
  ['cytotoxic T cells', 'helper T cells', 'B cells', 'red blood cells'], 1, 'Helper T cells carry CD4; cytotoxic T cells carry CD8. HIV targets CD4⁺ cells.', '', '')

Q(X, CH, CS, 'Coordination chemistry', 'M', 'How many unpaired electrons does a high-spin Fe³⁺ ion have?',
  ['1', '3', '4', '5'], 3, 'Fe³⁺ is d⁵. In a high-spin arrangement each of the five d orbitals holds one electron.', '', 'Low-spin d⁵ would have 1 unpaired electron.')
Q(X, CH, CS, 'Chemical bonding', 'M', 'What is the shape of XeF₄?',
  ['Tetrahedral', 'Square planar', 'See-saw', 'Octahedral'], 1, 'Xe has 4 bond pairs and 2 lone pairs (sp³d²). The lone pairs sit opposite each other, giving a square planar shape.', '', 'Octahedral is the electron geometry, not the molecular shape.')
Q(X, CH, CS, 'Chemical kinetics', 'E', 'The SI unit of the rate constant of a first-order reaction is:',
  ['mol L⁻¹ s⁻¹', 's⁻¹', 'L mol⁻¹ s⁻¹', 'mol⁻¹ s'], 1, 'For first order, rate = k[A], so k has units of time⁻¹.', 'Units of k = (mol L⁻¹)^(1 − n) s⁻¹.', '')
Q(X, CH, CS, 'Organic chemistry', 'M', 'Which of these species is aromatic?',
  ['Cyclobutadiene', 'Cyclooctatetraene', 'Cyclopentadienyl anion', 'Cycloheptatriene'], 2,
  'The cyclopentadienyl anion is cyclic, planar and fully conjugated with 6 π electrons (4n + 2, n = 1).', 'Hückel rule: 4n + 2 π electrons in a planar, conjugated ring.', 'Cyclobutadiene (4π) is antiaromatic; COT is tub-shaped and non-aromatic.')
Q(X, CH, CS, 'Coordination chemistry', 'M', 'How many unpaired electrons are there in [Co(NH₃)₆]³⁺?',
  ['0', '2', '4', '6'], 0, 'Co³⁺ is d⁶; NH₃ is a fairly strong-field ligand for Co³⁺, giving low-spin t₂g⁶: no unpaired electrons (diamagnetic).', '', '[CoF₆]³⁻ is high spin with 4 unpaired electrons.')

Q(X, PH, PS, 'Quantum mechanics', 'E', 'The commutator [x, p] of position and momentum operators equals:',
  ['0', 'ħ', 'iħ', '−iħ'], 2, '[x, p] = xp − px = iħ, the basis of the uncertainty principle.', '', '')
Q(X, PH, PS, 'Quantum mechanics', 'E', 'For a particle in a one-dimensional infinite well, what is the ratio E₂/E₁?',
  ['2', '4', '√2', '8'], 1, 'Eₙ ∝ n², so E₂/E₁ = 4.', '', '')
Q(X, PH, PS, 'Thermodynamics', 'E', 'How many degrees of freedom does a rigid diatomic molecule have at room temperature?',
  ['3', '5', '6', '7'], 1, '3 translational + 2 rotational = 5; vibration is not excited at room temperature.', '', '7 includes vibrational modes, active only at high temperature.')
Q(X, PH, PS, 'Thermodynamics', 'M', 'An ideal gas undergoes free expansion into a vacuum in an insulated container. Which statement is correct?',
  ['Its temperature falls', 'Its entropy stays the same', 'Its entropy increases', 'It does work on the surroundings'], 2,
  'No heat and no work (W = 0, Q = 0), so ΔU = 0 and T is unchanged. The process is irreversible, so entropy increases (ΔS = nR ln(V₂/V₁)).', '', '')
Q(X, PH, PS, 'Electromagnetic theory', 'E', 'The Maxwell equation ∇·B = 0 expresses that:',
  ['electric charge is conserved', 'magnetic monopoles do not exist', 'a changing magnetic field induces an electric field', 'light travels at speed c'], 1,
  'Zero divergence of B means magnetic field lines have no sources or sinks, so there are no isolated magnetic charges.', '', 'Faraday\'s law is ∇ × E = −∂B/∂t.')
