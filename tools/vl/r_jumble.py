from _kit import sc, q, summary
TOPIC = 'Jumbling'; PART = 1; SUBJ = 'General Intelligence and Reasoning'
TITLE = 'Jumbling: Words, Letters and Sentences'
LEAD = 'Rearranging jumbled letters into a word, arranging words in dictionary order, and putting jumbled sentence parts in a logical sequence.'
SCENES = [
 sc('Jumbled letters',
    ('Rearrange the letters to make a meaningful word. Start with common beginnings and endings like "ing", "tion" and "er".', 'Look for -ing, -tion, -er, pre-, un-'),
    ('Letters: T, R, A, E, W. They make WATER.', 'T R A E W → <b>WATER</b>'),
    ('If the question asks for a category, check the word fits it. WATER is a liquid.', 'Check the category')),
 q('Rearrange the letters L, P, E, N, A, T to make a word. Which category does it belong to?', ['Fruit', 'Planet', 'Animal', 'Colour'], 1, 'The letters make PLANET.'),
 sc('Dictionary order',
    ('Compare words letter by letter from the left. The first different letter decides.', 'Compare from the first different letter'),
    ('Order: Pattern, Patient, Patrol, Path. All start P, A, T. The 4th letters are t, i, r, h.', 'Pat-t, Pat-i, Pat-r, Pat-h'),
    ('Alphabetical order of h, i, r, t gives: Path, Patient, Patrol, Pattern.', '<b>Path, Patient, Patrol, Pattern</b>')),
 q('Which word comes third in dictionary order: Measure, Meadow, Mechanic, Meaning?', ['Meadow', 'Measure', 'Meaning', 'Mechanic'], 1, 'Order: Meadow, Meaning, Measure, Mechanic. The third is Measure.'),
 sc('Logical order of steps',
    ('Some questions list steps of a process in jumbled order. Think about what must happen first.', 'What must come first?'),
    ('Seed, Plant, Flower, Fruit. A seed grows into a plant, which flowers and then bears fruit.', 'Seed → Plant → Flower → Fruit'),
    ('For a letter: Write, Post, Deliver, Read.', 'Write → Post → Deliver → Read')),
 q('Arrange in a logical order: 1. Cooking 2. Eating 3. Buying vegetables 4. Washing vegetables', ['3, 1, 4, 2', '3, 4, 1, 2', '4, 3, 1, 2', '1, 3, 4, 2'], 1, 'Buy, wash, cook, eat: 3, 4, 1, 2.'),
 summary(('For jumbled letters, try common prefixes and endings.', 'Prefixes and endings'),
         ('For dictionary order, the first different letter decides.', 'First different letter'),
         ('For steps, ask what must come first.', 'What comes first')),
]
assert sorted('TRAEW') == sorted('WATER') and sorted('LPENAT') == sorted('PLANET')
assert sorted(['Pattern', 'Patient', 'Patrol', 'Path']) == ['Path', 'Patient', 'Patrol', 'Pattern'] and sorted(['Measure', 'Meadow', 'Mechanic', 'Meaning'])[2] == 'Measure'
