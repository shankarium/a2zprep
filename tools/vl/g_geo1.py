from _kit import sc, q, summary, facts, GA
TOPIC = 'Physical, Social and Economic Geography of India and World'; PART = 1; SUBJ = GA
TITLE = 'Geography (part 1): India'
LEAD = 'India\'s location and size, mountains and rivers, soils, climate and monsoon, and major crops.'
SCENES = [
 facts('Location and size', 'India lies in the northern hemisphere.', [
    ('The Tropic of Cancer passes through the middle of India.', 'Tropic of Cancer crosses India'),
    ('India\'s area is about 3.28 million square kilometres, about 2.4 percent of the world\'s land.', '≈ 3.28 million km² · ≈ 2.4% of world land'),
    ('It is the seventh largest country by area.', '7th largest by area')]),
 facts('Mountains and rivers', 'The Himalayas lie in the north.', [
    ('The Ganga is the longest river within India. It rises at Gangotri glacier as the Bhagirathi.', 'Ganga: longest in India · Gangotri'),
    ('The Godavari is the longest river of peninsular India and is called the Dakshin Ganga.', 'Godavari: Dakshin Ganga'),
    ('The Narmada and the Tapi flow west into the Arabian Sea. Most other peninsular rivers flow east into the Bay of Bengal.', 'Narmada, Tapi → west · most others → east')]),
 q('Which river is called the Dakshin Ganga?', ['Krishna', 'Godavari', 'Kaveri', 'Narmada'], 1, 'The Godavari, the longest peninsular river, is called the Dakshin Ganga.'),
 facts('Soils', 'Different soils suit different crops.', [
    ('Alluvial soil covers the largest area and is very fertile.', 'Alluvial: largest area'),
    ('Black soil, also called regur, is good for cotton.', 'Black (regur) soil → cotton'),
    ('Red soil gets its colour from iron. Laterite soil forms in hot, rainy areas.', 'Red: iron · laterite: hot, wet areas')]),
 sc('Monsoon and crops',
    ('Most of India\'s rain comes from the south-west monsoon, from June to September.', 'SW monsoon: Jun–Sep'),
    ('Kharif crops like rice and cotton are sown with the monsoon.', 'Kharif: rice, cotton (monsoon)'),
    ('Rabi crops like wheat and mustard are sown in winter.', 'Rabi: wheat, mustard (winter)')),
 q('Black soil is most suitable for growing:', ['Tea', 'Cotton', 'Rice', 'Coffee'], 1, 'Black (regur) soil holds moisture and suits cotton.'),
 q('Wheat is a:', ['Kharif crop', 'Rabi crop', 'Zaid crop', 'Plantation crop'], 1, 'Wheat is sown in winter, so it is a rabi crop.'),
 summary(('India is about 3.28 million square kilometres, and the Tropic of Cancer crosses it.', 'Size & location'),
         ('Ganga is the longest river in India; Narmada and Tapi flow west.', 'Rivers'),
         ('Black soil for cotton; kharif with the monsoon, rabi in winter.', 'Soils & crops')),
]
