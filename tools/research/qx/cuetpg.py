from . import Q
X = 'CUETPG'
V, G, A, R = 'Verbal Ability', 'General Awareness', 'Quantitative Ability', 'Analytical Reasoning'
EN, RE, QA, GA = 'English', 'Reasoning', 'Quantitative Aptitude', 'General Awareness'

Q(X, EN, V, 'Word usage', 'E', 'Which sentence uses the word correctly?',
  ['The new policy will effect all employees.', 'The new policy will affect all employees.', 'The policy had a strong affect on sales.', 'The medicine took affect quickly.'], 1,
  '"Affect" is usually the verb (to influence); "effect" is usually the noun (a result).', 'Affect = Action (verb); Effect = End result (noun).', '')
Q(X, EN, V, 'Synonyms', 'E', 'Choose the word closest in meaning to PRAGMATIC.',
  ['Idealistic', 'Practical', 'Emotional', 'Theoretical'], 1, 'Pragmatic means dealing with things sensibly and realistically.', '', '')
Q(X, EN, V, 'Antonyms', 'E', 'Choose the word opposite in meaning to OPTIMISTIC.',
  ['Hopeful', 'Pessimistic', 'Cheerful', 'Confident'], 1, 'Optimistic means expecting good outcomes; pessimistic means expecting the worst.', '', '')
Q(X, EN, V, 'Sentence correction', 'E', 'Choose the correct sentence.',
  ['One of my friends are coming today.', 'One of my friend is coming today.', 'One of my friends is coming today.', 'One of my friend are coming today.'], 2,
  '"One of" takes a plural noun ("friends") and a singular verb ("is").', '', '')
Q(X, EN, V, 'Para jumbles', 'M', 'Arrange the sentences in a logical order.\nP. The researchers then compared the yields of the two plots at harvest.\nQ. One plot was treated with the new fertiliser and the other was left untreated.\nR. A field was divided into two identical plots.\nS. The treated plot produced 18% more grain.',
  ['RQPS', 'QRPS', 'RPQS', 'PRQS'], 0, 'Set-up (R), treatment (Q), comparison (P), result (S).', 'Experiments follow set-up → method → measurement → result.', '')
Q(X, EN, V, 'Fill in the blanks', 'E', 'Choose the word that best fills the blank: "Despite his many ______, he remained humble."',
  ['failures', 'achievements', 'debts', 'complaints'], 1, '"Despite" sets up a contrast with "humble", so the blank needs something that might make a person proud.', '', '')
Q(X, EN, V, 'Idioms', 'E', 'What does "to bite the bullet" mean?',
  ['To get hurt', 'To face an unpleasant situation with courage', 'To speak angrily', 'To avoid a problem'], 1, 'It means to accept something difficult and deal with it bravely.', '', '')
Q(X, EN, V, 'Vocabulary in context', 'E', '"The speaker\'s candid remarks surprised the audience." Here, "candid" means:',
  ['rude', 'frank and honest', 'funny', 'very long'], 1, 'Candid means truthful and straightforward.', '', '')

Q(X, GA, G, 'Polity', 'E', 'Who was the first woman President of India?',
  ['Indira Gandhi', 'Pratibha Patil', 'Droupadi Murmu', 'Sarojini Naidu'], 1, 'Pratibha Patil served as President from 2007 to 2012.', '', 'Indira Gandhi was the first woman Prime Minister.')
Q(X, GA, G, 'Geography', 'E', 'Which Indian state has the longest coastline?',
  ['Tamil Nadu', 'Andhra Pradesh', 'Gujarat', 'Maharashtra'], 2, 'Gujarat has the longest mainland coastline of any state.', '', '')
Q(X, GA, G, 'Awards', 'E', 'For which discovery did C. V. Raman receive the Nobel Prize in Physics in 1930?',
  ['Photoelectric effect', 'Scattering of light (Raman effect)', 'Radioactivity', 'Electron spin'], 1, 'The Raman effect concerns inelastic scattering of light. National Science Day (28 February) marks its discovery.', '', 'The photoelectric effect earned Einstein his Nobel.')
Q(X, GA, G, 'History', 'E', 'The Arthashastra is attributed to:',
  ['Kalidasa', 'Kautilya', 'Banabhatta', 'Megasthenes'], 1, 'Kautilya (Chanakya), adviser to Chandragupta Maurya, is credited with the Arthashastra.', '', 'Megasthenes wrote Indica.')
Q(X, GA, G, 'International organisations', 'E', 'The headquarters of UNESCO is in:',
  ['Geneva', 'New York', 'Paris', 'Rome'], 2, 'UNESCO is headquartered in Paris.', '', 'FAO is in Rome.')

Q(X, QA, A, 'Simple and compound interest', 'M', 'What is the compound interest on ₹5,000 at 8% a year for 2 years, compounded annually?',
  ['₹800', '₹816', '₹832', '₹840'], 2, '5,000 × 1.08² = 5,000 × 1.1664 = 5,832; CI = ₹832.', 'For 2 years, CI = SI + P(r/100)² = 800 + 32.', '₹800 is simple interest.')
Q(X, QA, A, 'Time, speed and distance', 'E', 'A 150 m long train passes a pole in 15 seconds. What is its speed?',
  ['10 km/h', '30 km/h', '36 km/h', '54 km/h'], 2, '150/15 = 10 m/s = 10 × 18/5 = 36 km/h.', '', '')
Q(X, QA, A, 'HCF and LCM', 'E', 'What is the LCM of 12, 18 and 30?',
  ['60', '90', '180', '360'], 2, '12 = 2²·3, 18 = 2·3², 30 = 2·3·5. LCM = 2²·3²·5 = 180.', '', '')
Q(X, QA, A, 'Geometry', 'E', 'What is the sum of the interior angles of a hexagon?',
  ['540°', '720°', '900°', '1080°'], 1, '(n − 2) × 180° = 4 × 180° = 720°.', '', '')
Q(X, QA, A, 'Logarithms', 'E', 'If log 2 = 0.3010, what is log 8?',
  ['0.6020', '0.9030', '2.4080', '0.8030'], 1, 'log 8 = log 2³ = 3 × 0.3010 = 0.9030.', '', '')
Q(X, QA, A, 'Probability', 'E', 'A card is drawn at random from a standard pack of 52. What is the probability that it is a king?',
  ['1/52', '1/13', '1/4', '4/13'], 1, '4 kings out of 52 = 1/13.', '', '')
Q(X, QA, A, 'Time and work', 'E', '5 men can finish a job in 12 days. How many days will 6 men take?',
  ['8', '10', '12', '14.4'], 1, 'Work = 5 × 12 = 60 man-days; 60/6 = 10 days.', '', '14.4 treats it as direct proportion.')

Q(X, RE, R, 'Syllogism', 'E', 'Statements: All cats are animals. Some animals are dogs.\nConclusions: I. Some animals are cats. II. Some cats are dogs.',
  ['Only I follows', 'Only II follows', 'Both follow', 'Neither follows'], 0, '"All cats are animals" gives "Some animals are cats". Nothing links cats and dogs.', '', '')
Q(X, RE, R, 'Number series', 'M', 'Find the next number: 2, 5, 11, 23, 47, ?',
  ['94', '95', '96', '71'], 1, 'Each term is ×2 + 1: 47 × 2 + 1 = 95.', '', '')
Q(X, RE, R, 'Blood relations', 'M', 'A is B\'s brother. C is A\'s mother. D is C\'s father. How is B related to D?',
  ['Son', 'Grandchild', 'Nephew', 'Cannot be determined'], 1, 'B is C\'s child (A and B are siblings), and D is C\'s father, so B is D\'s grandchild.', '', 'B\'s gender is not given, so "grandchild" is the safe answer.')
Q(X, RE, R, 'Coding-decoding', 'E', 'If MONDAY is written as NPOEBZ, how is TUESDAY written?',
  ['UVFTEBZ', 'UVFTEAZ', 'SVFTEBZ', 'UWFTEBZ'], 0, 'Each letter moves one place forward.', '', '')
SEAT = 'Five friends P, Q, R, S and T sit in a row facing north. P is at the left end. R is in the middle. Q sits immediately to the right of R. S does not sit next to P.'
Q(X, RE, R, 'Seating arrangement', 'M', SEAT + '\n\nWho sits at the right end?',
  ['Q', 'S', 'T', 'R'], 1, 'Positions: P 1, R 3, Q 4. S cannot be at 2 (next to P), so S is at 5 and T at 2.', '', '', set='SEAT')
Q(X, RE, R, 'Seating arrangement', 'E', SEAT + '\n\nWho sits between P and R?',
  ['Q', 'S', 'T', 'No one'], 2, 'Order: P, T, R, Q, S.', '', '', set='SEAT')
Q(X, RE, R, 'Direction sense', 'M', 'Neha walks 10 m south, turns left and walks 6 m, then turns left again and walks 18 m. How far is she from her starting point?',
  ['8 m', '10 m', '14 m', '34 m'], 1, 'South 10 then north 18 leaves her 8 m north; she is also 6 m east. Distance = √(64 + 36) = 10 m.', '', '')
