from _kit import sc, q, summary, facts, GA
TOPIC = 'Famous Personalities of India and the World'; PART = 1; SUBJ = GA
TITLE = 'Famous Personalities of India and the World'
LEAD = 'Indian Nobel laureates, scientists and their contributions, social reformers, and world figures often asked in exams.'
SCENES = [
 facts('Indian Nobel laureates', 'These Indians have won the Nobel Prize.', [
    ('Rabindranath Tagore won for Literature in 1913.', 'Tagore: Literature 1913'),
    ('C. V. Raman won for Physics in 1930, for the Raman effect.', 'C. V. Raman: Physics 1930'),
    ('Mother Teresa won the Peace Prize in 1979, Amartya Sen won for Economics in 1998, and Kailash Satyarthi won the Peace Prize in 2014.', 'Mother Teresa 1979 · Amartya Sen 1998 · Kailash Satyarthi 2014')]),
 q('C. V. Raman won the Nobel Prize in which field?', ['Chemistry', 'Physics', 'Medicine', 'Peace'], 1, 'C. V. Raman won the 1930 Nobel Prize in Physics for the Raman effect.'),
 facts('Indian scientists', 'These scientists are linked to famous work.', [
    ('Srinivasa Ramanujan was a great mathematician. National Mathematics Day, 22 December, is his birthday.', 'Ramanujan: 22 Dec, Mathematics Day'),
    ('A. P. J. Abdul Kalam led missile development and was President of India. He is called the Missile Man.', 'Abdul Kalam: Missile Man'),
    ('Jagadish Chandra Bose showed that plants respond to stimuli, and invented the crescograph.', 'J. C. Bose: crescograph')]),
 facts('Social reformers', 'Reformers changed Indian society.', [
    ('Raja Ram Mohan Roy founded the Brahmo Samaj and fought against the practice of sati.', 'Raja Ram Mohan Roy: Brahmo Samaj'),
    ('Swami Dayanand Saraswati founded the Arya Samaj.', 'Dayanand Saraswati: Arya Samaj'),
    ('Savitribai Phule and Jyotirao Phule opened schools for girls.', 'Phules: girls\' schools')]),
 q('Who founded the Arya Samaj?', ['Raja Ram Mohan Roy', 'Swami Dayanand Saraswati', 'Swami Vivekananda', 'Jyotirao Phule'], 1, 'Swami Dayanand Saraswati founded the Arya Samaj in 1875.'),
 facts('World figures', 'Some world figures are asked often.', [
    ('Isaac Newton gave the laws of motion and gravitation. Albert Einstein gave the theory of relativity.', 'Newton: gravitation · Einstein: relativity'),
    ('Marie Curie won two Nobel Prizes, in Physics and Chemistry.', 'Marie Curie: two Nobel Prizes'),
    ('Nelson Mandela led the fight against apartheid and became South Africa\'s first Black president.', 'Nelson Mandela: anti-apartheid')]),
 q('Who won Nobel Prizes in both Physics and Chemistry?', ['Albert Einstein', 'Marie Curie', 'Isaac Newton', 'Niels Bohr'], 1, 'Marie Curie won Physics (1903) and Chemistry (1911).'),
 summary(('Tagore 1913, Raman 1930, Mother Teresa 1979, Amartya Sen 1998, Satyarthi 2014.', 'Indian Nobel laureates'),
         ('Ramanujan, Kalam and J. C. Bose for science.', 'Scientists'),
         ('Roy, Dayanand and the Phules for social reform.', 'Reformers')),
]
