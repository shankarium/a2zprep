from _kit import sc, q, summary, facts, GA
TOPIC = 'Monuments and Places of India'; PART = 1; SUBJ = GA
TITLE = 'Monuments and Places of India'
LEAD = 'Famous monuments, where they are and who built them, with cave and temple sites often asked in exams.'
SCENES = [
 facts('Mughal monuments', 'Many famous monuments were built by Mughal rulers.', [
    ('The Taj Mahal in Agra was built by Shah Jahan in memory of Mumtaz Mahal.', 'Taj Mahal, Agra → Shah Jahan'),
    ('The Red Fort in Delhi was also built by Shah Jahan.', 'Red Fort, Delhi → Shah Jahan'),
    ('Fatehpur Sikri, with the Buland Darwaza, was built by Akbar.', 'Fatehpur Sikri, Buland Darwaza → Akbar')]),
 q('Buland Darwaza is located at:', ['Agra Fort', 'Fatehpur Sikri', 'Delhi', 'Lahore'], 1, 'Akbar built the Buland Darwaza at Fatehpur Sikri.'),
 facts('Other famous monuments', 'Here are more monuments and their cities.', [
    ('The Qutub Minar in Delhi was begun by Qutb-ud-din Aibak.', 'Qutub Minar, Delhi → begun by Qutb-ud-din Aibak'),
    ('The Charminar is in Hyderabad. The Gol Gumbaz is in Vijayapura, also called Bijapur, in Karnataka.', 'Charminar → Hyderabad · Gol Gumbaz → Vijayapura'),
    ('The Hawa Mahal is in Jaipur. The Victoria Memorial is in Kolkata.', 'Hawa Mahal → Jaipur · Victoria Memorial → Kolkata'),
    ('The Gateway of India is in Mumbai, and India Gate, a war memorial, is in New Delhi.', 'Gateway of India → Mumbai · India Gate → New Delhi')]),
 q('The Gol Gumbaz is located in which state?', ['Telangana', 'Karnataka', 'Maharashtra', 'Madhya Pradesh'], 1, 'The Gol Gumbaz is at Vijayapura (Bijapur), Karnataka.'),
 facts('Caves, stupas and temples', 'Ancient sites are popular questions.', [
    ('The Ajanta and Ellora caves are in Maharashtra.', 'Ajanta, Ellora → Maharashtra'),
    ('The Great Stupa at Sanchi in Madhya Pradesh was first built under Emperor Ashoka.', 'Sanchi Stupa, MP → Ashoka'),
    ('The Sun Temple at Konark is in Odisha. The Brihadeeswara Temple at Thanjavur, in Tamil Nadu, was built by the Chola king Rajaraja the First.', 'Konark → Odisha · Brihadeeswara, Thanjavur → Rajaraja I')]),
 q('The Sun Temple at Konark is in:', ['Tamil Nadu', 'Odisha', 'Andhra Pradesh', 'West Bengal'], 1, 'Konark Sun Temple is in Odisha.'),
 summary(('Shah Jahan built the Taj Mahal and the Red Fort; Akbar built Fatehpur Sikri.', 'Shah Jahan · Akbar'),
         ('Match each monument to its city.', 'Monument → city'),
         ('Ajanta and Ellora are in Maharashtra; Sanchi is in Madhya Pradesh.', 'Caves & stupas')),
]
