from _kit import sc, q, summary, facts, GA
TOPIC = 'Flora and Fauna of India'; PART = 1; SUBJ = GA
TITLE = 'Flora and Fauna of India'
LEAD = 'National symbols from nature, famous national parks and their animals, forest types and biodiversity hotspots.'
SCENES = [
 facts('National symbols', 'India\'s national symbols include animals and plants.', [
    ('The national animal is the tiger, and the national bird is the peacock.', 'Animal: tiger · bird: peacock'),
    ('The national flower is the lotus, the national tree is the banyan, and the national fruit is the mango.', 'Flower: lotus · tree: banyan · fruit: mango'),
    ('The national aquatic animal is the Ganges river dolphin, and the national heritage animal is the elephant.', 'Aquatic: river dolphin · heritage: elephant')]),
 q('What is India\'s national aquatic animal?', ['Crocodile', 'Ganges river dolphin', 'Turtle', 'Whale shark'], 1, 'The Ganges river dolphin is India\'s national aquatic animal.'),
 facts('National parks', 'Some parks are famous for one animal.', [
    ('Kaziranga in Assam is famous for the one-horned rhinoceros.', 'Kaziranga, Assam: one-horned rhino'),
    ('Gir in Gujarat is the only home of the Asiatic lion in the wild.', 'Gir, Gujarat: Asiatic lion'),
    ('The Sundarbans in West Bengal has mangrove forests and the Royal Bengal tiger.', 'Sundarbans: mangroves, tiger'),
    ('Jim Corbett in Uttarakhand, set up in 1936 as Hailey National Park, is India\'s oldest national park.', 'Jim Corbett: oldest (1936)')]),
 q('Gir National Park is famous for:', ['One-horned rhinoceros', 'Asiatic lion', 'Snow leopard', 'Wild ass'], 1, 'Gir in Gujarat is the only wild home of the Asiatic lion.'),
 facts('Forests and hotspots', 'India has many forest types.', [
    ('Tropical evergreen forests grow in areas of heavy rain, like the Western Ghats.', 'Evergreen: heavy rain, Western Ghats'),
    ('Mangroves grow in coastal deltas, like the Sundarbans.', 'Mangroves: deltas'),
    ('The Western Ghats and the Himalayas are among the world\'s biodiversity hotspots.', 'Hotspots: Western Ghats, Himalayas')]),
 q('Kaziranga National Park is in which state?', ['West Bengal', 'Assam', 'Odisha', 'Meghalaya'], 1, 'Kaziranga is in Assam.'),
 summary(('Tiger, peacock, lotus, banyan and mango are national symbols.', 'National symbols'),
         ('Kaziranga rhino, Gir lion, Sundarbans tiger, Corbett the oldest park.', 'Parks'),
         ('Western Ghats and Himalayas are biodiversity hotspots.', 'Hotspots')),
]
