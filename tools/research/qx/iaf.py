from . import Q
X = 'IAF'
E_, P, M, R = 'English', 'Physics', 'Mathematics', 'Reasoning & General Awareness (RAGA)'
EN, PH, MA, GA, RE, QA = 'English', 'Physics', 'Mathematics', 'General Awareness', 'Reasoning', 'Quantitative Aptitude'

Q(X, EN, E_, 'Synonyms', 'E', 'Choose the synonym of ABUNDANT.', ['Scarce', 'Plentiful', 'Empty', 'Rare'], 1, 'Abundant means existing in large quantities.', '', '')
Q(X, EN, E_, 'Antonyms', 'E', 'Choose the antonym of ANCIENT.', ['Old', 'Historic', 'Modern', 'Aged'], 2, 'Modern is the opposite of ancient.', '', '')
Q(X, EN, E_, 'Error detection', 'E', 'Find the error: "Each of the students (a) / have (b) / a book. (c) / No error (d)"', ['(a)', '(b)', '(c)', '(d)'], 1, '"Each" is singular: "has".', '', '')
Q(X, EN, E_, 'Prepositions', 'E', 'Fill in the blank: "He insisted ___ paying the bill."', ['at', 'in', 'on', 'for'], 2, 'The verb "insist" takes "on".', '', '')
Q(X, EN, E_, 'Voice', 'E', 'Choose the passive form of: "They are building a bridge."', ['A bridge is built by them.', 'A bridge was being built by them.', 'A bridge is being built by them.', 'A bridge has been built by them.'], 2,
  'Present continuous active → is/are being + past participle.', '', '')
Q(X, EN, E_, 'Idioms', 'E', 'What does "once in a blue moon" mean?', ['Every night', 'Very rarely', 'At midnight', 'Very often'], 1, 'It means very seldom.', '', '')
Q(X, EN, E_, 'Sentence correction', 'E', 'Choose the correct sentence.', ['I prefer tea than coffee.', 'I prefer tea to coffee.', 'I prefer tea over than coffee.', 'I prefer tea from coffee.'], 1, '"Prefer" is followed by "to".', '', '')
Q(X, EN, E_, 'Spelling', 'E', 'Choose the correctly spelt word.', ['Leiutenant', 'Lieutenant', 'Lieutanant', 'Lieuttenant'], 1, 'The correct spelling is "Lieutenant".', '', '')

Q(X, PH, P, 'Units and dimensions', 'E', 'The dimensional formula of force is:', ['[MLT⁻¹]', '[MLT⁻²]', '[ML²T⁻²]', '[M⁰LT⁻²]'], 1, 'F = ma: [M][LT⁻²].', '', '[ML²T⁻²] is energy.')
Q(X, PH, P, 'Projectile motion', 'E', 'For a given launch speed, the horizontal range of a projectile on level ground is greatest at an angle of:', ['30°', '45°', '60°', '90°'], 1, 'R = u² sin 2θ / g is greatest when sin 2θ = 1, i.e. θ = 45°.', '', '')
Q(X, PH, P, 'Laws of motion', 'E', 'A jet engine or rocket works mainly on:', ['Newton\'s first law', 'Newton\'s third law (conservation of momentum)', 'Ohm\'s law', 'Hooke\'s law'], 1,
  'Exhaust gases are pushed backward and the engine is pushed forward with an equal and opposite force.', '', '')
Q(X, PH, P, 'Fluid mechanics', 'E', 'The lift on an aircraft wing is mainly explained by:', ['Pascal\'s law', 'Bernoulli\'s principle', 'Archimedes\' principle', 'Boyle\'s law'], 1,
  'Air flows faster over the curved upper surface, lowering pressure above the wing relative to below.', '', '')
Q(X, PH, P, 'Work and energy', 'E', 'If the speed of a body is doubled, its kinetic energy becomes:', ['double', 'four times', 'half', 'the same'], 1, 'KE = (1/2)mv², so KE ∝ v².', '', '')
Q(X, PH, P, 'Current electricity', 'E', 'Two 6 Ω resistors are connected in parallel. The equivalent resistance is:', ['12 Ω', '6 Ω', '3 Ω', '2 Ω'], 2, '1/R = 1/6 + 1/6, R = 3 Ω.', 'Two equal resistors in parallel: R/2.', '12 Ω is the series value.')
Q(X, PH, P, 'Ray optics', 'E', 'A spherical mirror has a radius of curvature of 20 cm. Its focal length is:', ['5 cm', '10 cm', '20 cm', '40 cm'], 1, 'f = R/2 = 10 cm.', '', '')
Q(X, PH, P, 'Gravitation', 'E', 'The acceleration due to gravity on the Moon is about what fraction of that on Earth?', ['1/2', '1/4', '1/6', '1/10'], 2, 'g on the Moon ≈ 1.62 m/s², about one-sixth of 9.8 m/s².', '', '')

Q(X, MA, M, 'Differentiation', 'E', 'd/dx (sin x) =', ['−cos x', 'cos x', 'sin x', '−sin x'], 1, 'The derivative of sin x is cos x.', '', '')
Q(X, MA, M, 'Integration', 'E', '∫ 2x dx =', ['x + C', 'x² + C', '2x² + C', '2 + C'], 1, '∫ 2x dx = 2 × x²/2 + C = x² + C.', '', '')
Q(X, MA, M, 'Sets', 'E', 'How many subsets does a set with 3 elements have?', ['3', '6', '8', '9'], 2, '2³ = 8, including the empty set and the set itself.', '', '')
Q(X, MA, M, 'Permutations and combinations', 'E', 'Find ⁵C₂.', ['5', '10', '20', '25'], 1, '5!/(2! 3!) = 10.', '', '20 is ⁵P₂.')
Q(X, MA, M, 'Complex numbers', 'E', 'What is i⁴ + i²?', ['0', '1', '2', '−1'], 0, 'i² = −1 and i⁴ = 1, so the sum is 0.', '', '')
Q(X, MA, M, 'Trigonometry', 'M', 'What is sin 15° × cos 15°?', ['1/2', '1/4', '√3/4', '1'], 1, 'sin θ cos θ = (1/2) sin 2θ = (1/2) sin 30° = 1/4.', '', '')
Q(X, MA, M, 'Sequences and series', 'E', 'What is the sum 1 + 2 + 3 + … + 20?', ['200', '210', '220', '420'], 1, 'n(n + 1)/2 = 20 × 21 / 2 = 210.', '', '')

Q(X, GA, R, 'Defence awareness', 'E', 'Indian Air Force Day is observed on:', ['15 January', '8 October', '4 December', '26 January'], 1, 'The IAF was established on 8 October 1932.', '', '')
Q(X, GA, R, 'Defence awareness', 'E', 'The motto of the Indian Air Force, "Nabhah Sparsham Deeptam", is taken from:', ['the Rigveda', 'the Bhagavad Gita', 'the Ramayana', 'the Arthashastra'], 1,
  'The phrase, meaning "Touch the sky with glory", comes from the Bhagavad Gita (Chapter 11).', '', '')
Q(X, GA, R, 'Defence awareness', 'E', 'Tejas, India\'s indigenous light combat aircraft, is manufactured by:', ['DRDO', 'HAL', 'BEL', 'ISRO'], 1,
  'It was designed by the Aeronautical Development Agency and is built by Hindustan Aeronautics Limited.', '', '')
Q(X, RE, R, 'Number series', 'E', 'Find the next number: 3, 6, 11, 18, 27, ?', ['36', '38', '40', '35'], 1, 'Differences 3, 5, 7, 9, 11: 27 + 11 = 38.', '', '')
Q(X, RE, R, 'Coding-decoding', 'E', 'If SKY is coded as TLZ, how is FLY coded?', ['GMZ', 'EKX', 'GLZ', 'HMA'], 0, 'Each letter moves one place forward.', '', '')
Q(X, QA, R, 'Numerical ability', 'E', 'What is 40% of 250?', ['80', '100', '120', '150'], 1, '0.4 × 250 = 100.', '', '')
