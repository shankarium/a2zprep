from _kit import sc, q, summary
TOPIC = 'Relationships'; PART = 1; SUBJ = 'General Intelligence and Reasoning'
TITLE = 'Relationships (Blood Relations)'
LEAD = 'Family words, drawing a family tree with symbols, "pointing to a photo" questions and coded relations.'
SCENES = [
 sc('Draw, do not imagine',
    ('Blood relation questions get easy when you draw a small family tree.', 'Always draw a tree'),
    ('Use a plus for male and a minus for female. A vertical line joins generations; a horizontal line joins brothers and sisters; a double line joins a married couple.', '+ male · − female · | generation · — siblings · = couple')),
 sc('Key words',
    ('Your father\'s or mother\'s brother is your uncle. Their sister is your aunt.', 'Parent\'s brother = uncle · sister = aunt'),
    ('Your uncle\'s or aunt\'s children are your cousins.', 'Their children = cousins'),
    ('Your brother\'s son is your nephew; his daughter is your niece.', 'Sibling\'s son = nephew · daughter = niece'),
    ('Your wife\'s brother, or your sister\'s husband, is your brother-in-law.', 'Brother-in-law')),
 sc('Pointing to a photo',
    ('Ravi points to a man and says, "He is the only son of my grandfather\'s only son."', '"…only son of my grandfather\'s only son"'),
    ('Ravi\'s grandfather\'s only son is Ravi\'s father.', 'grandfather\'s only son = father'),
    ('The only son of Ravi\'s father is Ravi himself. So the man in the photo is Ravi.', 'father\'s only son = <b>Ravi himself</b>')),
 q('Pointing to a woman, Arun says, "She is the daughter of my mother\'s only brother." How is the woman related to Arun?', ['Sister', 'Cousin', 'Niece', 'Aunt'], 1, 'Arun\'s mother\'s only brother is his maternal uncle. The uncle\'s daughter is Arun\'s cousin.'),
 sc('Coded relations',
    ('Let A plus B mean A is the father of B, and A minus B mean A is the wife of B.', 'A + B: A is father of B · A − B: A is wife of B'),
    ('P minus Q plus R means P is the wife of Q, and Q is the father of R.', 'P − Q + R'),
    ('So P is R\'s mother.', 'P is R\'s <b>mother</b>')),
 q('A is B\'s sister. C is B\'s mother. D is C\'s father. How is A related to D?', ['Daughter', 'Granddaughter', 'Grandmother', 'Niece'], 1, 'C is the mother of A and B. D is C\'s father, so A (female) is D\'s granddaughter.'),
 q('Meena says, "Sunil\'s father is the only son of my father." How is Meena related to Sunil?', ['Mother', 'Aunt', 'Sister', 'Grandmother'], 1, 'The only son of Meena\'s father is Meena\'s brother. He is Sunil\'s father, so Meena is Sunil\'s aunt (father\'s sister).'),
 summary(('Draw the tree with plus and minus for gender.', 'Draw it'),
         ('Start from the end of the sentence and work back to the speaker.', 'Work backwards'),
         ('Do not assume gender unless it is given.', 'Never assume gender')),
]
