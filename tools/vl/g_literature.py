from _kit import sc, q, summary, facts, GA
TOPIC = 'Indian Literature'; PART = 1; SUBJ = GA
TITLE = 'Indian Literature'
LEAD = 'The Vedas and epics, classical authors and works, modern writers, and India\'s major literary awards.'
SCENES = [
 facts('Ancient texts', 'India\'s oldest texts are the Vedas.', [
    ('There are four Vedas: Rigveda, Samaveda, Yajurveda and Atharvaveda. The Rigveda is the oldest.', '4 Vedas · Rigveda oldest'),
    ('The Ramayana is attributed to Valmiki.', 'Ramayana → Valmiki'),
    ('The Mahabharata is attributed to Ved Vyasa. The Bhagavad Gita is part of it.', 'Mahabharata → Ved Vyasa · Gita inside it')]),
 q('Which is the oldest of the four Vedas?', ['Samaveda', 'Rigveda', 'Yajurveda', 'Atharvaveda'], 1, 'The Rigveda is the oldest Veda.'),
 facts('Classical authors', 'These authors and works are asked often.', [
    ('Kalidasa wrote Abhijnanashakuntalam and Meghaduta.', 'Kalidasa → Abhijnanashakuntalam, Meghaduta'),
    ('Kautilya, also called Chanakya, wrote the Arthashastra, on statecraft.', 'Kautilya → Arthashastra'),
    ('Tulsidas wrote the Ramcharitmanas in Awadhi.', 'Tulsidas → Ramcharitmanas')]),
 facts('Modern writers', 'Modern Indian literature has many famous names.', [
    ('Rabindranath Tagore wrote Gitanjali and won the Nobel Prize in Literature in 1913, the first for an Indian.', 'Tagore → Gitanjali · Nobel 1913'),
    ('Munshi Premchand wrote Godaan.', 'Premchand → Godaan'),
    ('Bankim Chandra Chattopadhyay wrote Anandamath, which contains Vande Mataram.', 'Bankim Chandra → Anandamath (Vande Mataram)')]),
 q('Vande Mataram is taken from which novel?', ['Godaan', 'Anandamath', 'Gitanjali', 'Gora'], 1, 'Vande Mataram is from Bankim Chandra Chattopadhyay\'s Anandamath.'),
 facts('Literary awards', 'Two literary awards are asked often.', [
    ('The Jnanpith Award is India\'s highest literary award. The first one, in 1965, went to the Malayalam poet G. Sankara Kurup.', 'Jnanpith: first 1965, G. Sankara Kurup (Malayalam)'),
    ('The Sahitya Akademi Award is given every year for works in many Indian languages.', 'Sahitya Akademi Award')]),
 q('Who was the first recipient of the Jnanpith Award?', ['Rabindranath Tagore', 'G. Sankara Kurup', 'Amrita Pritam', 'Mahadevi Varma'], 1, 'Malayalam poet G. Sankara Kurup received the first Jnanpith Award in 1965.'),
 summary(('Four Vedas, Rigveda oldest. Valmiki and Vyasa for the epics.', 'Vedas · epics'),
         ('Kalidasa, Kautilya and Tulsidas for classical works.', 'Classical authors'),
         ('Tagore won the Nobel in 1913; Jnanpith is the top Indian literary award.', 'Tagore 1913 · Jnanpith')),
]
