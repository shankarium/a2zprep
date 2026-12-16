from _kit import sc, q, summary, facts, GA
TOPIC = 'UN and Other Important World Organisations'; PART = 1; SUBJ = GA
TITLE = 'UN and Other World Organisations'
LEAD = 'The United Nations and its main organs, UN agencies and their headquarters, and regional groups like SAARC and ASEAN.'
SCENES = [
 facts('The United Nations', 'The United Nations was founded on 24 October 1945.', [
    ('Its headquarters are in New York. It has 193 member states.', 'HQ New York · 193 members'),
    ('The Security Council has 15 members. Five are permanent: the USA, the UK, France, Russia and China.', 'Security Council: 15 · P5'),
    ('The International Court of Justice is at The Hague, in the Netherlands.', 'ICJ: The Hague')]),
 q('How many permanent members does the UN Security Council have?', ['10', '5', '15', '6'], 1, 'Five permanent members: USA, UK, France, Russia and China.'),
 facts('Agencies and headquarters', 'Each agency has its own headquarters.', [
    ('The World Health Organization, the World Trade Organization and the International Labour Organization are in Geneva.', 'WHO · WTO · ILO → Geneva'),
    ('UNESCO is in Paris, and the Food and Agriculture Organization is in Rome.', 'UNESCO → Paris · FAO → Rome'),
    ('The IMF and the World Bank are in Washington, D.C. UNICEF is in New York.', 'IMF · World Bank → Washington, D.C. · UNICEF → New York')]),
 q('Where is the headquarters of UNESCO?', ['Geneva', 'Paris', 'Rome', 'New York'], 1, 'UNESCO is headquartered in Paris.'),
 facts('Regional groups', 'India is part of several regional groups.', [
    ('SAARC was set up in 1985. Its secretariat is in Kathmandu, Nepal.', 'SAARC: 1985, Kathmandu'),
    ('ASEAN\'s secretariat is in Jakarta, Indonesia.', 'ASEAN: Jakarta'),
    ('BRICS began with Brazil, Russia, India, China and later South Africa.', 'BRICS')]),
 q('The SAARC secretariat is located in:', ['New Delhi', 'Kathmandu', 'Dhaka', 'Colombo'], 1, 'SAARC\'s secretariat is in Kathmandu.'),
 summary(('UN: 24 October 1945, New York, 193 members.', 'UN 1945 · New York'),
         ('Geneva hosts WHO, WTO and ILO; Paris has UNESCO; Rome has FAO.', 'Geneva · Paris · Rome'),
         ('SAARC is in Kathmandu; ASEAN in Jakarta.', 'SAARC · ASEAN')),
]
