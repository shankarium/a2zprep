from . import Q
X = 'CDS'
E_, G, M = 'English', 'General Knowledge', 'Elementary Mathematics'
EN, GA, QA = 'English', 'General Awareness', 'Quantitative Aptitude'

Q(X, EN, E_, 'Synonyms', 'E', 'Choose the word nearest in meaning to OBSTINATE.',
  ['Flexible', 'Stubborn', 'Timid', 'Generous'], 1, 'Obstinate means refusing to change one\'s mind.', '', '')
Q(X, EN, E_, 'Antonyms', 'E', 'Choose the word opposite in meaning to CORDIAL.',
  ['Friendly', 'Hostile', 'Warm', 'Polite'], 1, 'Cordial means warm and friendly; hostile is the opposite.', '', '')
Q(X, EN, E_, 'Spotting errors', 'M', 'Identify the part with an error: "The Principal along with the teachers have (a) / arrived (b) / for the function. (c) / No error (d)"',
  ['(a)', '(b)', '(c)', '(d)'], 0, 'The subject is "The Principal"; "along with the teachers" does not change the number. Use "has".', '"Along with / as well as / together with" do not make the subject plural.', '')
Q(X, EN, E_, 'Sentence improvement', 'E', 'Improve the underlined part: "He is <u>senior than</u> me in service."',
  ['senior to', 'more senior than', 'senior from', 'No improvement'], 0, 'Senior, junior, superior, inferior and prior take "to", not "than".', '', '')
Q(X, EN, E_, 'Ordering of words', 'E', 'Arrange the parts to form a sentence: P: captured  Q: at dawn  R: the hill  S: The soldiers',
  ['SPRQ', 'SQPR', 'PRSQ', 'RSPQ'], 0, '"The soldiers captured the hill at dawn."', 'Subject → verb → object → time.', '')
CL = 'Discipline is the (1) ______ of an army. A soldier who (2) ______ orders only when he agrees with them is of little (3) ______ in battle.'
Q(X, EN, E_, 'Cloze test', 'E', CL + '\n\nBlank (1):', ['ornament', 'backbone', 'enemy', 'cost'], 1, 'Discipline is the main support, the backbone, of an army.', '', '', set='CL')
Q(X, EN, E_, 'Cloze test', 'E', CL + '\n\nBlank (2):', ['obeys', 'writes', 'forgets', 'cancels'], 0, 'The sentence is about following orders: "obeys".', '', '', set='CL')
Q(X, EN, E_, 'Cloze test', 'E', CL + '\n\nBlank (3):', ['use', 'size', 'price', 'colour'], 0, '"Of little use" means not very useful.', '', '', set='CL')
Q(X, EN, E_, 'Idioms', 'E', 'What does "to hold one\'s ground" mean?',
  ['To buy land', 'To refuse to retreat or give way', 'To dig a trench', 'To fall down'], 1, 'It means to stand firm under pressure.', '', '')
Q(X, EN, E_, 'One-word substitution', 'E', 'A soldier who fights for money for a foreign army is called a:',
  ['veteran', 'mercenary', 'recruit', 'cadet'], 1, 'A mercenary fights for pay rather than for his own country.', '', '')

Q(X, GA, G, 'Modern Indian history', 'E', 'The Battle of Plassey (1757) was fought between the English East India Company and:',
  ['Mir Qasim', 'Siraj-ud-Daulah', 'Tipu Sultan', 'Shuja-ud-Daulah'], 1, 'Robert Clive defeated Siraj-ud-Daulah, Nawab of Bengal, at Plassey.', '', 'Mir Qasim fought at Buxar (1764).')
Q(X, GA, G, 'Defence', 'E', 'Which is India\'s highest wartime gallantry award?',
  ['Ashoka Chakra', 'Param Vir Chakra', 'Maha Vir Chakra', 'Kirti Chakra'], 1, 'The Param Vir Chakra is the highest award for gallantry in the face of the enemy.', '', 'The Ashoka Chakra is the highest peacetime award.')
Q(X, GA, G, 'Defence', 'E', 'The Indian Military Academy is located at:',
  ['Pune', 'Dehradun', 'Chennai', 'Ezhimala'], 1, 'IMA, which trains Army officers (including CDS entrants to IMA), is in Dehradun.', '', 'Officers Training Academy is in Chennai; Indian Naval Academy at Ezhimala.')
Q(X, GA, G, 'Geography', 'E', 'The Ten Degree Channel separates:',
  ['Lakshadweep from the Maldives', 'the Andaman Islands from the Nicobar Islands', 'India from Sri Lanka', 'Great Nicobar from Sumatra (Indonesia)'], 1, 'The Ten Degree Channel lies between Little Andaman and Car Nicobar.', '', 'The Eight Degree Channel separates Minicoy (Lakshadweep) from the Maldives.')
Q(X, GA, G, 'Polity', 'E', 'The Supreme Commander of the Indian Armed Forces is:',
  ['the Prime Minister', 'the Defence Minister', 'the President', 'the Chief of Defence Staff'], 2, 'Article 53(2) vests the supreme command of the defence forces in the President.', '', '')
Q(X, GA, G, 'Defence', 'E', 'India\'s first indigenously built aircraft carrier, commissioned in 2022, is:',
  ['INS Vikramaditya', 'INS Vikrant', 'INS Viraat', 'INS Arihant'], 1, 'INS Vikrant was built by Cochin Shipyard and commissioned in September 2022.', '', 'Vikramaditya was bought from Russia; Arihant is a nuclear submarine.')
Q(X, GA, G, 'Economy', 'M', 'Fiscal deficit of the government is best described as:',
  ['total expenditure minus revenue receipts', 'total expenditure minus revenue receipts and non-debt capital receipts', 'revenue expenditure minus revenue receipts', 'imports minus exports'], 1,
  'Fiscal deficit shows the government\'s total borrowing requirement.', '', 'Option C is revenue deficit; option D is a trade deficit.')
Q(X, GA, G, 'Polity', 'E', 'A National Emergency is proclaimed under:',
  ['Article 352', 'Article 356', 'Article 360', 'Article 370'], 0, 'Article 352 covers war, external aggression or armed rebellion.', '', '356 is President\'s Rule; 360 is Financial Emergency.')

Q(X, QA, M, 'Heights and distances', 'E', 'A tower casts a shadow equal to its own height. What is the angle of elevation of the sun?',
  ['30°', '45°', '60°', '90°'], 1, 'tan θ = height/shadow = 1, so θ = 45°.', '', '')
Q(X, QA, M, 'Algebra', 'E', 'If a + b = 7 and ab = 12, find a² + b².',
  ['25', '37', '49', '61'], 0, 'a² + b² = (a + b)² − 2ab = 49 − 24 = 25.', '', '')
Q(X, QA, M, 'Geometry', 'E', 'The angle in a semicircle is:',
  ['45°', '60°', '90°', '180°'], 2, 'An angle subtended by a diameter at any point on the circle is a right angle.', '', '')
Q(X, QA, M, 'Mensuration', 'E', 'What is the area of an equilateral triangle of side 6 cm?',
  ['9√3 cm²', '18 cm²', '12√3 cm²', '36√3 cm²'], 0, 'Area = (√3/4) × 36 = 9√3 cm².', '', '')
Q(X, QA, M, 'Statistics', 'E', 'What is the mode of 2, 3, 3, 5, 5, 5, 7?',
  ['3', '5', '7', '4.3'], 1, '5 occurs most often (three times).', '', '')
Q(X, QA, M, 'HCF and LCM', 'E', 'What is the HCF of 36 and 84?',
  ['6', '12', '18', '252'], 1, '36 = 2²·3², 84 = 2²·3·7. HCF = 2²·3 = 12.', '', '252 is the LCM.')
Q(X, QA, M, 'Indices', 'E', 'Simplify (2⁵ × 2³) ÷ 2⁶.',
  ['2', '4', '8', '16'], 1, '2⁵⁺³⁻⁶ = 2² = 4.', '', '')
Q(X, QA, M, 'Simple interest', 'E', 'What is the simple interest on ₹2,000 at 5% a year for 3 years?',
  ['₹100', '₹300', '₹315.25', '₹600'], 1, 'SI = 2,000 × 5 × 3 / 100 = ₹300.', '', '₹315.25 is compound interest.')
