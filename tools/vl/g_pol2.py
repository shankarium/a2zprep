from _kit import sc, q, summary, facts, GA
TOPIC = 'Indian Polity and Governance: Constitution and Political System'; PART = 2; SUBJ = GA
TITLE = 'Indian Polity (part 2): Parliament, the Executive and Emergencies'
LEAD = 'The President, Prime Minister and Parliament, minimum ages, money bills, emergency provisions, and constitutional bodies.'
SCENES = [
 facts('The Union executive', 'The President is the head of the state.', [
    ('The President is elected by an electoral college of elected MPs and MLAs. The minimum age is 35.', 'President: electoral college · age 35'),
    ('The Prime Minister heads the Council of Ministers and is the real head of the government.', 'PM: head of government'),
    ('The Vice-President is the Chairman of the Rajya Sabha.', 'Vice-President = Chairman, Rajya Sabha')]),
 facts('Parliament', 'Parliament has the President, the Lok Sabha and the Rajya Sabha.', [
    ('The minimum age is 25 for the Lok Sabha and 30 for the Rajya Sabha.', 'Lok Sabha 25 · Rajya Sabha 30'),
    ('The Rajya Sabha is a permanent house; one third of its members retire every two years.', 'Rajya Sabha: permanent, ⅓ retire every 2 years'),
    ('A money bill, defined in Article 110, can be introduced only in the Lok Sabha.', 'Money bill (Art 110) → only in Lok Sabha')]),
 q('What is the minimum age to become a member of the Rajya Sabha?', ['25', '30', '35', '21'], 1, 'The minimum age for the Rajya Sabha is 30 years.'),
 facts('Emergency provisions', 'The Constitution provides for three kinds of emergency.', [
    ('Article 352 is a national emergency.', 'Art 352: national emergency'),
    ('Article 356 is President\'s rule in a state.', 'Art 356: President\'s rule'),
    ('Article 360 is a financial emergency. It has never been declared.', 'Art 360: financial emergency (never used)')]),
 q('President\'s rule in a state is imposed under:', ['Article 352', 'Article 356', 'Article 360', 'Article 370'], 1, 'Article 356 deals with President\'s rule in a state.'),
 facts('Constitutional bodies', 'These bodies are set up by the Constitution itself.', [
    ('The Election Commission is under Article 324.', 'Election Commission: Art 324'),
    ('The Comptroller and Auditor General is under Article 148.', 'CAG: Art 148'),
    ('The Union Public Service Commission is under Article 315, and the Finance Commission under Article 280.', 'UPSC: Art 315 · Finance Commission: Art 280')]),
 q('The Election Commission of India is provided for in:', ['Article 148', 'Article 324', 'Article 280', 'Article 315'], 1, 'Article 324 provides for the Election Commission.'),
 summary(('President: age 35, elected by an electoral college. Lok Sabha 25, Rajya Sabha 30.', 'Ages 35 · 25 · 30'),
         ('Money bills start only in the Lok Sabha.', 'Money bill: Art 110'),
         ('Emergencies: 352, 356, 360. Election Commission 324, CAG 148.', '352 · 356 · 360')),
]
