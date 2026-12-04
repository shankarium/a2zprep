from . import Q
X = 'GATE'
G, M = 'General Aptitude', 'Engineering Mathematics'
EN, RE, QA, MA = 'English', 'Reasoning', 'Quantitative Aptitude', 'Mathematics'

Q(X, EN, G, 'Verbal aptitude', 'E', 'Choose the word that best fills the blank: "Her argument was so ______ that no one in the panel could find a flaw in it."',
  ['cogent', 'tenuous', 'verbose', 'ambiguous'], 0, 'Cogent means clear, logical and convincing.', '', '"Tenuous" means weak, the opposite.')
Q(X, EN, G, 'Verbal aptitude', 'E', 'Select the word closest in meaning to EPHEMERAL.',
  ['Eternal', 'Transient', 'Enormous', 'Essential'], 1, 'Ephemeral means lasting a very short time, i.e. transient.', '', '')
Q(X, EN, G, 'Verbal aptitude', 'E', 'Choose the correct option: "If I ______ about the meeting, I would have attended it."',
  ['know', 'knew', 'had known', 'have known'], 2, 'A past unreal condition (third conditional) takes "had + past participle" in the if-clause.', 'If + had + V3 … would have + V3.', '')
Q(X, EN, G, 'Verbal aptitude', 'E', 'Pen : Write :: Knife : ?',
  ['Sharp', 'Steel', 'Cut', 'Kitchen'], 2, 'A pen is used to write; a knife is used to cut (tool : function).', '', '')
Q(X, QA, G, 'Quantitative aptitude', 'E', 'How many three-digit numbers with all digits different can be formed using the digits 1, 2, 3, 4 and 5?',
  ['60', '125', '120', '24'], 0, '5 × 4 × 3 = 60.', '', '125 allows repetition.')
Q(X, QA, G, 'Quantitative aptitude', 'M', 'A square is inscribed in a circle. What is the ratio of the area of the square to the area of the circle?',
  ['1 : π', '2 : π', 'π : 2', '4 : π'], 1, 'The diagonal of the square is the diameter 2r, so side² = 2r². Ratio = 2r² : πr² = 2 : π.', '', '4 : π is for a circle inscribed in a square, inverted.')
Q(X, QA, G, 'Quantitative aptitude', 'E', 'What is the average of the first 10 odd natural numbers?',
  ['9', '10', '11', '10.5'], 1, 'Sum of the first n odd numbers is n² = 100, so the average is 10.', 'Average of first n odd numbers = n.', '')
Q(X, RE, G, 'Analytical aptitude', 'M', 'Statements: Some engineers are artists. No artist is lazy.\nWhich conclusion follows?',
  ['All engineers are lazy', 'Some engineers are not lazy', 'No engineer is lazy', 'Some artists are lazy'], 1,
  'The engineers who are artists cannot be lazy, so at least some engineers are not lazy.', '', '"No engineer is lazy" goes too far; engineers who are not artists are unknown.')
Q(X, RE, G, 'Analytical aptitude', 'E', 'In a family, X is the father of Y. Y is the sister of Z. W is the mother of Z. How is W related to X?',
  ['Sister', 'Daughter', 'Wife', 'Mother'], 2, 'Y and Z are siblings, so they share parents: X is their father and W their mother. W is X\'s wife.', '', '')

Q(X, MA, M, 'Linear algebra', 'E', 'What is the determinant of the matrix [[2, 1], [4, 3]]?',
  ['2', '10', '−2', '6'], 0, '2 × 3 − 1 × 4 = 2.', '', '')
Q(X, MA, M, 'Linear algebra', 'M', 'The eigenvalues of the matrix [[4, 1], [2, 3]] are:',
  ['1 and 6', '2 and 5', '3 and 4', '−2 and −5'], 1, 'Characteristic equation λ² − (trace)λ + det = λ² − 7λ + 10 = 0, so λ = 2, 5.', 'Sum of eigenvalues = trace (7), product = determinant (10).', '')
Q(X, MA, M, 'Linear algebra', 'M', 'What is the rank of the matrix [[1, 2, 3], [2, 4, 6], [1, 1, 1]]?',
  ['1', '2', '3', '0'], 1, 'Row 2 = 2 × Row 1, so it is dependent. Rows 1 and 3 are independent. Rank = 2.', '', '')
Q(X, MA, M, 'Linear algebra', 'M', 'A is a 3 × 3 matrix with det(A) = 4. What is det(2A)?',
  ['8', '16', '32', '64'], 2, 'det(kA) = kⁿ det(A) for an n × n matrix: 2³ × 4 = 32.', '', '8 multiplies the determinant by 2 only.')
Q(X, MA, M, 'Calculus', 'E', 'The derivative of x eˣ with respect to x is:',
  ['eˣ', 'x eˣ', 'eˣ (1 + x)', 'eˣ (x − 1)'], 2, 'Product rule: eˣ + x eˣ = eˣ(1 + x).', '', '')
Q(X, MA, M, 'Calculus', 'E', 'Evaluate ∫ x² dx from 0 to 1.',
  ['1/2', '1/3', '1', '2/3'], 1, '[x³/3] from 0 to 1 = 1/3.', '', '')
Q(X, MA, M, 'Calculus', 'E', 'What is the maximum value of f(x) = x(4 − x)?',
  ['2', '4', '8', '16'], 1, 'f\'(x) = 4 − 2x = 0 at x = 2; f(2) = 4. f\'\'(x) = −2 < 0 confirms a maximum.', '', '2 is where the maximum occurs, not its value.')
Q(X, MA, M, 'Differential equations', 'E', 'The solution of dy/dx = 2y with y(0) = 3 is:',
  ['y = 3e²ˣ', 'y = 2e³ˣ', 'y = e²ˣ + 2', 'y = 3 + 2x'], 0, 'Separating variables gives y = Ce²ˣ; y(0) = 3 gives C = 3.', '', '')
Q(X, MA, M, 'Probability and statistics', 'E', 'A Poisson random variable has variance 4. What is its mean?',
  ['2', '4', '16', '8'], 1, 'For a Poisson distribution, mean = variance = λ = 4.', '', '2 is the standard deviation.')
Q(X, MA, M, 'Probability and statistics', 'E', 'A and B are independent events with P(A) = 0.5 and P(B) = 0.4. Find P(A ∪ B).',
  ['0.9', '0.7', '0.2', '0.6'], 1, 'P(A ∪ B) = 0.5 + 0.4 − 0.5 × 0.4 = 0.7.', '', '0.9 forgets to subtract P(A ∩ B).')
Q(X, MA, M, 'Probability and statistics', 'E', 'What is the expected value of the number shown when a fair six-sided die is rolled?',
  ['3', '3.5', '4', '6'], 1, '(1 + 2 + 3 + 4 + 5 + 6)/6 = 21/6 = 3.5.', '', '')
Q(X, MA, M, 'Probability and statistics', 'M', 'What is the population variance of the data 2, 4, 6, 8?',
  ['4', '5', '6.67', '20'], 1, 'Mean = 5. Squared deviations: 9, 1, 1, 9 = 20. Population variance = 20/4 = 5.', '', '6.67 is the sample variance (divide by n − 1).')
Q(X, MA, M, 'Numerical methods', 'M', 'Using the Newton–Raphson method to find √2 from f(x) = x² − 2 with x₀ = 1, what is x₁?',
  ['1.25', '1.5', '1.414', '2'], 1, 'x₁ = x₀ − f(x₀)/f\'(x₀) = 1 − (1 − 2)/2 = 1.5.', '', '')
Q(X, MA, M, 'Complex variables', 'E', 'What is the modulus of the complex number 3 + 4i?',
  ['5', '7', '25', '1'], 0, '|3 + 4i| = √(9 + 16) = 5.', '', '')
Q(X, MA, M, 'Vector calculus', 'E', 'What is the divergence of the vector field F = x i + y j + z k?',
  ['0', '1', '3', 'x + y + z'], 2, '∇·F = ∂x/∂x + ∂y/∂y + ∂z/∂z = 1 + 1 + 1 = 3.', '', '')
Q(X, MA, M, 'Numerical methods', 'M', 'Using the trapezoidal rule with step h = 1, estimate ∫ x² dx from 0 to 2.',
  ['8/3', '3', '2', '4'], 1, '(h/2)[f(0) + 2f(1) + f(2)] = 0.5 × (0 + 2 + 4) = 3. (Exact value 8/3.)', '', '8/3 is the exact value, not the trapezoidal estimate.')
