from . import Q
X = 'NAVY'
E_, S, M, G = 'English', 'Science', 'Mathematics', 'General Awareness'
EN, GA, QA, PH, CH, BI = 'English', 'General Awareness', 'Quantitative Aptitude', 'Physics', 'Chemistry', 'Biology'

Q(X, EN, E_, 'Synonyms', 'E', 'Choose the synonym of VAST.', ['Tiny', 'Huge', 'Narrow', 'Weak'], 1, 'Vast means very large.', '', '')
Q(X, EN, E_, 'Antonyms', 'E', 'Choose the antonym of BRAVE.', ['Bold', 'Fearless', 'Cowardly', 'Strong'], 2, 'Cowardly is the opposite of brave.', '', '')
Q(X, EN, E_, 'Error detection', 'E', 'Find the error: "She don\'t (a) / like coffee (b) / in the morning. (c) / No error (d)"', ['(a)', '(b)', '(c)', '(d)'], 0,
  'A singular third-person subject takes "doesn\'t".', '', '')
Q(X, EN, E_, 'Articles', 'E', 'Fill in the blank: "He is ___ honest man."', ['a', 'an', 'the', 'no article'], 1, '"Honest" begins with a vowel sound (the h is silent), so "an".', 'Article depends on sound, not spelling.', '')
Q(X, EN, E_, 'Tenses', 'M', 'Fill in the blank: "By next June, she ______ her training."', ['completes', 'will complete', 'will have completed', 'has completed'], 2,
  '"By" + a future time takes the future perfect.', '', '')
Q(X, EN, E_, 'One-word substitution', 'E', 'A place where ships are built or repaired is a:', ['harbour', 'dockyard', 'lighthouse', 'warehouse'], 1, 'A dockyard (shipyard) builds and repairs ships.', '', 'A harbour is where ships shelter or anchor.')
Q(X, EN, E_, 'Prepositions', 'E', 'Fill in the blank: "He has been ill ___ Monday."', ['for', 'since', 'from', 'by'], 1, '"Since" is used with a point in time.', '', '')

Q(X, PH, S, 'Physics', 'E', 'SONAR, used by ships and submarines, works with:', ['light waves', 'sound waves (ultrasound)', 'radio waves', 'X-rays'], 1, 'SONAR sends ultrasonic pulses and times their echoes to find depth or objects underwater.', '', 'RADAR uses radio waves.')
Q(X, PH, S, 'Physics', 'E', 'A ship made of steel floats on water because:', ['steel is lighter than water', 'its overall density, including the air inside, is less than that of water', 'water pushes it sideways', 'its engines keep it up'], 1,
  'By Archimedes\' principle, it displaces water equal to its weight before it is fully submerged.', '', 'Solid steel is denser than water and sinks.')
Q(X, PH, S, 'Physics', 'E', 'The refractive index of water is about:', ['1.0', '1.33', '1.5', '2.4'], 1, 'About 1.33.', '', '1.5 is glass; 2.4 is diamond.')
Q(X, PH, S, 'Physics', 'E', 'A 12 V battery drives a current of 3 A through a resistor. What is its resistance?', ['4 Ω', '9 Ω', '15 Ω', '36 Ω'], 0, 'R = V/I = 12/3 = 4 Ω.', '', '')
Q(X, CH, S, 'Chemistry', 'E', 'Rusting of iron needs:', ['only oxygen', 'only water', 'both oxygen and water', 'only carbon dioxide'], 2, 'Iron rusts when exposed to both oxygen and moisture, which is why ships are painted and protected.', '', '')
Q(X, CH, S, 'Chemistry', 'E', 'An acid turns blue litmus:', ['red', 'green', 'yellow', 'colourless'], 0, 'Acids turn blue litmus red; bases turn red litmus blue.', '', '')
Q(X, CH, S, 'Chemistry', 'E', 'What is the atomic number of oxygen?', ['6', '7', '8', '16'], 2, 'Oxygen has 8 protons.', '', '16 is its mass number.')
Q(X, BI, S, 'Biology', 'E', 'Photosynthesis takes place in the:', ['mitochondria', 'chloroplasts', 'nucleus', 'ribosomes'], 1, 'Chloroplasts contain chlorophyll.', '', '')

Q(X, QA, M, 'Quadratic equations', 'E', 'The roots of x² − 5x + 6 = 0 are:', ['1 and 6', '2 and 3', '−2 and −3', '−1 and 6'], 1, '(x − 2)(x − 3) = 0.', '', '')
Q(X, QA, M, 'Trigonometry', 'E', 'What is sin 30° × cos 60°?', ['1/2', '1/4', '√3/4', '1'], 1, '1/2 × 1/2 = 1/4.', '', '')
Q(X, QA, M, 'Probability', 'E', 'A die is rolled. What is the probability of an even number?', ['1/6', '1/3', '1/2', '2/3'], 2, '3 even numbers (2, 4, 6) out of 6.', '', '')
Q(X, QA, M, 'Time and distance', 'E', 'A ship covers 180 km in 3 hours. At the same speed, how long will it take to cover 300 km?', ['4 hours', '5 hours', '6 hours', '4.5 hours'], 1, 'Speed 60 km/h; 300/60 = 5 hours.', '', '')
Q(X, QA, M, 'Percentage', 'E', 'A value rises from 80 to 100. What is the percentage increase?', ['20%', '25%', '80%', '125%'], 1, 'Increase 20 on 80 = 25%.', 'Always divide by the original value.', '20% divides by the new value.')
Q(X, QA, M, 'Simplification', 'E', 'Simplify: 12 + 18 ÷ 3 × 2 − 5', ['5', '15', '19', '25'], 2, 'BODMAS: 18 ÷ 3 = 6; 6 × 2 = 12; 12 + 12 − 5 = 19.', '', '')
Q(X, QA, M, 'Coordinate geometry', 'E', 'What is the distance between the points (0, 0) and (6, 8)?', ['10', '14', '12', '7'], 0, '√(36 + 64) = 10.', '', '')
Q(X, QA, M, 'Mensuration', 'E', 'What is the volume of a cube with side 5 cm?', ['25 cm³', '75 cm³', '125 cm³', '150 cm³'], 2, '5³ = 125 cm³.', '', '150 cm² is its surface area.')

Q(X, GA, G, 'Defence', 'E', 'Navy Day is celebrated in India on:', ['15 January', '8 October', '4 December', '16 December'], 2,
  'It marks Operation Trident, the Navy\'s attack on Karachi harbour on 4 December 1971.', '', '16 December is Vijay Diwas.')
Q(X, GA, G, 'Defence', 'E', 'The headquarters of the Eastern Naval Command is at:', ['Mumbai', 'Kochi', 'Visakhapatnam', 'Chennai'], 2,
  'Eastern Command: Visakhapatnam; Western: Mumbai; Southern: Kochi.', '', '')
Q(X, GA, G, 'Defence', 'M', 'The motto of the Indian Navy is:', ['Nabhah Sparsham Deeptam', 'Sham No Varunah', 'Service Before Self', 'Satyameva Jayate'], 1,
  '"Sham No Varunah" means "May the Lord of the Oceans be auspicious unto us".', '', '"Nabhah Sparsham Deeptam" is the Air Force motto.')
Q(X, GA, G, 'Geography', 'E', 'Which is the largest ocean?', ['Atlantic', 'Indian', 'Pacific', 'Arctic'], 2, 'The Pacific is the largest and deepest.', '', '')
Q(X, GA, G, 'Defence', 'M', 'India\'s only tri-service (Army, Navy, Air Force) command is the:', ['Southern Naval Command', 'Andaman and Nicobar Command', 'Strategic Forces Command', 'Western Command'], 1,
  'The Andaman and Nicobar Command, set up in 2001, is India\'s only integrated theatre command.', '', 'Strategic Forces Command manages nuclear assets.')
Q(X, GA, G, 'Geography', 'M', 'The Strait of Malacca connects the Andaman Sea with the:', ['Arabian Sea', 'South China Sea', 'Red Sea', 'Persian Gulf'], 1,
  'It links the Indian Ocean (Andaman Sea) with the Pacific (South China Sea), a key shipping lane.', '', '')
