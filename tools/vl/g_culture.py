from _kit import sc, q, summary, facts, GA
TOPIC = 'Art and Culture of India'; PART = 1; SUBJ = GA
TITLE = 'Art and Culture of India'
LEAD = 'Classical dances and their states, major folk dances, traditional painting styles, and classical music basics.'
SCENES = [
 facts('Classical dances', 'The Sangeet Natak Akademi recognises eight classical dance forms.', [
    ('Bharatanatyam is from Tamil Nadu. Kuchipudi is from Andhra Pradesh.', 'Bharatanatyam → Tamil Nadu · Kuchipudi → Andhra Pradesh'),
    ('Kathakali and Mohiniyattam are from Kerala.', 'Kathakali · Mohiniyattam → Kerala'),
    ('Odissi is from Odisha, Manipuri from Manipur, and Sattriya from Assam.', 'Odissi → Odisha · Manipuri → Manipur · Sattriya → Assam'),
    ('Kathak is from north India, especially Uttar Pradesh.', 'Kathak → north India (UP)')]),
 q('Sattriya is a classical dance of which state?', ['Manipur', 'Assam', 'Odisha', 'West Bengal'], 1, 'Sattriya comes from the Vaishnava monasteries (sattras) of Assam.'),
 facts('Folk dances', 'Folk dances are linked to a state.', [
    ('Bihu is from Assam, and Garba is from Gujarat.', 'Bihu → Assam · Garba → Gujarat'),
    ('Bhangra and Giddha are from Punjab.', 'Bhangra · Giddha → Punjab'),
    ('Lavani is from Maharashtra, and Ghoomar from Rajasthan.', 'Lavani → Maharashtra · Ghoomar → Rajasthan')]),
 q('Lavani is a folk dance of:', ['Rajasthan', 'Maharashtra', 'Gujarat', 'Punjab'], 1, 'Lavani is a folk form of Maharashtra.'),
 facts('Painting styles', 'Many painting styles are named after their region.', [
    ('Madhubani painting is from Bihar.', 'Madhubani → Bihar'),
    ('Warli painting is from Maharashtra.', 'Warli → Maharashtra'),
    ('Pattachitra is from Odisha, and Kalamkari from Andhra Pradesh.', 'Pattachitra → Odisha · Kalamkari → Andhra Pradesh')]),
 sc('Classical music',
    ('Indian classical music has two main traditions.', 'Two traditions'),
    ('Hindustani music is the tradition of the north, and Carnatic music of the south.', 'Hindustani → north · Carnatic → south'),
    ('The sitar and sarod are common in Hindustani music; the veena and mridangam in Carnatic music.', 'Sitar, sarod · veena, mridangam')),
 q('Madhubani painting belongs to which state?', ['Odisha', 'Bihar', 'Maharashtra', 'West Bengal'], 1, 'Madhubani painting comes from the Mithila region of Bihar.'),
 summary(('Learn the eight classical dances with their states.', '8 classical dances'),
         ('Match folk dances and paintings to states.', 'Folk & paintings → state'),
         ('Hindustani is north, Carnatic is south.', 'Hindustani N · Carnatic S')),
]
