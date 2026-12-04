from . import Q
X = 'CUET'
L, GT = 'Section IA: English Language', 'Section III: General Test'
EN, RE, QA, GA = 'English', 'Reasoning', 'Quantitative Aptitude', 'General Awareness'

P = ("When the monsoon failed for the second year running, my grandfather did something no one in the village expected. Instead of waiting for canal water that never came, he dug a shallow pond at the lowest corner of his field and lined it with clay from the riverbed. "
     "The neighbours laughed; a pond, they said, needs rain to fill it. But the next year, when the first heavy shower came, the water that once ran off the hard fields collected in his pond. "
     "He used it carefully, a bucket at a time, through the dry weeks of September. By the third year, four other farmers had dug ponds of their own, and the laughter had stopped.")
Q(X, EN, L, 'Reading comprehension', 'E', P + '\n\nWhy did the neighbours laugh at the grandfather?',
  ['They thought the pond was too small', 'They believed a pond could not fill without rain, which had failed', 'They did not like clay from the riverbed', 'They wanted canal water instead'], 1,
  '"A pond, they said, needs rain to fill it", and the monsoon had failed twice.', '', '', set='RC')
Q(X, EN, L, 'Reading comprehension', 'M', P + '\n\nWhy was the pond useful in the following year?',
  ['It was filled with canal water', 'It collected rain water that would otherwise have run off the fields', 'It was dug near the river', 'The rains were heavier than usual all year'], 1,
  'The passage says the water "that once ran off the hard fields collected in his pond".', '', '', set='RC')
Q(X, EN, L, 'Reading comprehension', 'E', P + '\n\nThe narrator\'s attitude towards the grandfather is best described as:',
  ['mocking', 'indifferent', 'admiring', 'angry'], 2, 'The narrator shows how the grandfather\'s unexpected idea worked and was copied, which reflects admiration.', '', '', set='RC')
Q(X, EN, L, 'Reading comprehension', 'M', P + '\n\n"The laughter had stopped" suggests that the neighbours:',
  ['had moved away from the village', 'had come to see the value of the idea', 'were angry with the grandfather', 'had forgotten about the pond'], 1,
  'Four farmers had dug their own ponds, so the neighbours now accepted the idea.', '', '', set='RC')
Q(X, EN, L, 'Synonyms', 'E', 'Choose the word closest in meaning to ELOQUENT.',
  ['Fluent and persuasive', 'Silent', 'Confused', 'Rude'], 0, 'An eloquent speaker expresses ideas fluently and persuasively.', '', '')
Q(X, EN, L, 'Antonyms', 'E', 'Choose the word opposite in meaning to ARTIFICIAL.',
  ['Fake', 'Natural', 'Plastic', 'Modern'], 1, 'Artificial means made by people; natural is the opposite.', '', '"Fake" is close to a synonym.')
Q(X, EN, L, 'Spelling', 'E', 'Choose the correctly spelt word.',
  ['Acommodation', 'Accomodation', 'Accommodation', 'Acomodation'], 2, 'Accommodation has a double "c" and a double "m".', '', '')
Q(X, EN, L, 'Voice', 'E', 'Choose the passive form of: "The committee approved the plan."',
  ['The plan is approved by the committee.', 'The plan was approved by the committee.', 'The plan has been approved by the committee.', 'The committee was approved by the plan.'], 1,
  'Simple past active → was/were + past participle.', '', '')
Q(X, EN, L, 'Idioms', 'E', 'What does the idiom "a blessing in disguise" mean?',
  ['A hidden enemy', 'Something that seems bad at first but turns out to be good', 'A religious ceremony', 'A gift wrapped in paper'], 1,
  'It describes an apparent misfortune that brings an unexpected benefit.', '', '')

Q(X, GA, GT, 'Polity', 'E', 'Who is known as the chief architect of the Indian Constitution?',
  ['Jawaharlal Nehru', 'B. R. Ambedkar', 'Rajendra Prasad', 'Sardar Patel'], 1, 'Dr B. R. Ambedkar chaired the Drafting Committee.', '', 'Rajendra Prasad was President of the Constituent Assembly.')
Q(X, GA, GT, 'Science', 'E', 'Which is the largest planet in the Solar System?',
  ['Saturn', 'Earth', 'Jupiter', 'Neptune'], 2, 'Jupiter is the largest planet.', '', '')
Q(X, GA, GT, 'Environment', 'E', 'Which is the national aquatic animal of India?',
  ['Olive ridley turtle', 'Ganges river dolphin', 'Dugong', 'Whale shark'], 1, 'The Ganges river dolphin was declared the national aquatic animal in 2009.', '', '')
Q(X, GA, GT, 'History', 'E', 'The Chipko movement was mainly about:',
  ['land reform', 'protecting forests from felling', 'women\'s right to vote', 'river pollution'], 1,
  'In the 1970s villagers in the Garhwal Himalaya (now Uttarakhand) hugged trees to stop them being cut.', '', '')
Q(X, GA, GT, 'Science', 'E', 'Which part of the human eye controls the amount of light entering it?',
  ['Retina', 'Cornea', 'Iris', 'Lens'], 2, 'The iris changes the size of the pupil to control light.', '', 'The retina is where the image forms.')
Q(X, QA, GT, 'Percentage', 'E', 'What is 15% of 240?',
  ['32', '36', '40', '24'], 1, '0.15 × 240 = 36.', '10% = 24, 5% = 12, total 36.', '')
Q(X, QA, GT, 'Algebra', 'E', 'If 3x − 7 = 11, what is x?',
  ['4', '5', '6', '7'], 2, '3x = 18, x = 6.', '', '')
Q(X, QA, GT, 'Ratio and proportion', 'E', '₹720 is divided between A and B in the ratio 4 : 5. What is B\'s share?',
  ['₹320', '₹360', '₹400', '₹450'], 2, '720 × 5/9 = 400.', '', '320 is A\'s share.')
Q(X, QA, GT, 'Time, speed and distance', 'E', 'A speed of 72 km/h is equal to:',
  ['15 m/s', '20 m/s', '25 m/s', '30 m/s'], 1, '72 × 5/18 = 20 m/s.', 'km/h → m/s: multiply by 5/18.', '')
Q(X, QA, GT, 'Mensuration', 'E', 'A rectangle is 12 cm long and 5 cm wide. What is the length of its diagonal?',
  ['13 cm', '17 cm', '15 cm', '11 cm'], 0, '√(144 + 25) = √169 = 13 cm.', '', '')
Q(X, QA, GT, 'Statistics', 'E', 'What is the mean of 4, 8, 12, 16 and 20?',
  ['10', '12', '14', '60'], 1, 'Sum 60 ÷ 5 = 12.', 'Evenly spaced numbers: mean = middle term.', '')
Q(X, QA, GT, 'Profit, loss and discount', 'E', 'After a 20% discount, a shirt is sold for ₹800. What is its marked price?',
  ['₹960', '₹1,000', '₹1,200', '₹900'], 1, '0.8 × MP = 800, MP = 1,000.', '', '₹960 adds 20% to 800, which is wrong.')
Q(X, RE, GT, 'Alphabet series', 'M', 'Find the next letter: A, C, F, J, O, ?',
  ['S', 'T', 'U', 'V'], 2, 'Gaps 2, 3, 4, 5, then 6: O (15) + 6 = U (21).', '', '')
Q(X, RE, GT, 'Coding-decoding', 'E', 'If FRIEND is coded as HTKGPF, how is CANDLE coded?',
  ['ECPFNG', 'DBOEMF', 'ECPENG', 'FDQGOH'], 0, 'Each letter is moved two places forward: C→E, A→C, N→P, D→F, L→N, E→G.', '', '')
Q(X, RE, GT, 'Analogy', 'E', 'Author : Novel :: Composer : ?',
  ['Orchestra', 'Symphony', 'Piano', 'Singer'], 1, 'Creator : what he or she creates. An author writes a novel; a composer writes a symphony.', '', '')
Q(X, RE, GT, 'Calendar', 'M', 'If 1 January 2025 was a Wednesday, what day of the week was 1 March 2025?',
  ['Friday', 'Saturday', 'Sunday', 'Thursday'], 1, 'January (31) + February (28) = 59 days later. 59 = 8 weeks + 3 days, so Wednesday + 3 = Saturday.', 'Count odd days: Jan 3, Feb 0 (non-leap year).', '2025 is not a leap year.')
Q(X, RE, GT, 'Classification', 'E', 'Find the odd one out: Triangle, Square, Pentagon, Cube',
  ['Triangle', 'Square', 'Pentagon', 'Cube'], 3, 'The others are flat (2-D) shapes; a cube is a solid (3-D).', '', '')
Q(X, RE, GT, 'Direction sense', 'E', 'Riya faces north. She turns 90° clockwise and then turns 180°. Which direction does she face now?',
  ['North', 'South', 'East', 'West'], 3, 'North → 90° clockwise → East → 180° → West.', '', '')
Q(X, RE, GT, 'Order and ranking', 'E', 'A is taller than B. C is shorter than B. D is taller than A. Who is the tallest?',
  ['A', 'B', 'C', 'D'], 3, 'Order: D > A > B > C.', '', '')
