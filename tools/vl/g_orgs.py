from _kit import sc, q, summary, facts, GA
TOPIC = 'Important Government and Public Sector Organisations of India'; PART = 1; SUBJ = GA
TITLE = 'Important Government and Public Sector Organisations'
LEAD = 'Public sector undertakings and the Maharatna and Navratna tags, research and defence bodies, and key regulators and their roles.'
SCENES = [
 facts('Public sector undertakings', 'Public sector undertakings, or PSUs, are companies owned mainly by the government.', [
    ('The biggest are given Maharatna status, which gives them more freedom to invest. Next come Navratna and Miniratna.', 'Maharatna > Navratna > Miniratna'),
    ('Examples of Maharatnas include ONGC, NTPC, Indian Oil, SAIL, Coal India and BHEL.', 'ONGC · NTPC · IOC · SAIL · Coal India · BHEL'),
    ('NTPC is India\'s largest power generation company.', 'NTPC: largest power producer')]),
 q('Which PSU is India\'s largest power generation company?', ['BHEL', 'NTPC', 'SAIL', 'ONGC'], 1, 'NTPC is India\'s largest power generating company.'),
 facts('Research and defence bodies', 'These bodies lead science and defence work.', [
    ('DRDO, set up in 1958, develops defence technology.', 'DRDO: 1958'),
    ('ISRO handles space research, and BARC, the Bhabha Atomic Research Centre in Mumbai, handles nuclear research.', 'ISRO: space · BARC: nuclear, Mumbai'),
    ('CSIR, the Council of Scientific and Industrial Research, runs a network of national laboratories.', 'CSIR: national labs')]),
 q('BARC is mainly concerned with:', ['Space research', 'Nuclear research', 'Agricultural research', 'Medical research'], 1, 'Bhabha Atomic Research Centre works on nuclear science.'),
 facts('Regulators and their roles', 'Regulators make sure sectors follow the rules.', [
    ('TRAI regulates telecom. IRDAI regulates insurance.', 'TRAI: telecom · IRDAI: insurance'),
    ('SEBI regulates the securities market, and the RBI regulates banks.', 'SEBI: markets · RBI: banks'),
    ('FSSAI sets standards for food safety.', 'FSSAI: food safety')]),
 q('Which body regulates the telecom sector in India?', ['SEBI', 'TRAI', 'IRDAI', 'FSSAI'], 1, 'The Telecom Regulatory Authority of India regulates telecom.'),
 summary(('Maharatna is the highest PSU status; NTPC, ONGC and SAIL are examples.', 'Maharatna'),
         ('DRDO for defence, ISRO for space, BARC for nuclear research.', 'DRDO · ISRO · BARC'),
         ('TRAI telecom, IRDAI insurance, SEBI markets, FSSAI food.', 'Regulators')),
]
