"""Round 2b: XAT/CMAT verbal and critical reasoning, Sainik School GK (A2Z Prep, original)."""
import json, random
random.seed(9)
Q = []
def add(s, t, q, a, w, m, ex, lv='M'):
    o = [a] + w; assert len(set(o)) == 4; random.shuffle(o)
    Q.append(dict(subject=s, topic=t, q=q, o=o, a=o.index(a), m=m, level=lv, exams=ex))
V = [
 ('Critical reasoning', 'A city banned plastic bags and plastic litter in drains fell by 40% within a year. Which, if true, most strengthens the claim that the ban caused the fall?', 'Neighbouring cities without a ban saw no fall in plastic litter over the same year', ['The city also had less rain that year', 'Plastic bag makers moved to another state', 'Some shops still sell plastic bags illegally'], 'A comparison group without the ban rules out a general trend.'),
 ('Critical reasoning', 'A company says its new training programme raised productivity because output rose 15% after training. Which, if true, most weakens the claim?', 'New machines that increase output were installed in the same month', ['Employees enjoyed the training', 'The training lasted two weeks', 'The trainers were highly qualified'], 'A simultaneous change offers an alternative cause.'),
 ('Critical reasoning', '"All successful start-ups have a strong founding team. Kiran\'s start-up has a strong founding team, so it will succeed." The flaw in this argument is that it:', 'treats a necessary condition as if it were sufficient', ['uses a biased sample', 'attacks a person instead of the argument', 'relies on an emotional appeal'], 'A strong team may be needed for success but does not guarantee it.'),
 ('Critical reasoning', 'Sales of umbrellas and sales of raincoats rise together. A manager concludes that umbrella advertising increases raincoat sales. The best objection is that:', 'both may be caused by a third factor, rainfall', ['umbrellas are cheaper than raincoats', 'the manager is new', 'advertising is expensive'], 'Correlation can come from a common cause.'),
 ('Critical reasoning', 'Which assumption is needed for: "We should move our office to the suburbs because rent there is 30% lower"?', 'The savings in rent are not outweighed by other costs of moving', ['Suburbs have better weather', 'All employees live in the city', 'Rents in the city will fall soon'], 'The conclusion depends on net savings.'),
 ('Critical reasoning', 'A survey of gym members found that 90% exercise regularly. The magazine concluded that 90% of adults exercise regularly. The main flaw is:', 'an unrepresentative sample', ['a circular argument', 'a false analogy', 'an appeal to authority'], 'Gym members are not typical of all adults.'),
 ('Reading inference', '"The minister\'s speech was long on promises and short on details." What does this sentence imply?', 'The speech offered few specific plans', ['The speech was very short', 'The minister kept every promise', 'The speech was full of statistics'], '"Short on details" means lacking specifics.'),
 ('Reading inference', '"Despite the downpour, the stadium was packed." The word "despite" signals that:', 'a crowd was not expected in the rain', ['the rain caused the crowd', 'the match was cancelled', 'the stadium has a roof'], '"Despite" introduces contrast with the expectation.'),
 ('Vocabulary in context', 'Choose the word that best fits: The negotiations reached an ___; neither side was willing to move.', 'impasse', ['agreement', 'epilogue', 'overture'], 'An impasse is a deadlock.'),
 ('Vocabulary in context', 'Choose the word that best fits: Her ___ remarks, though brief, captured the issue completely.', 'pithy', ['verbose', 'rambling', 'vague'], 'Pithy means brief and full of meaning.'),
 ('Vocabulary in context', 'Choose the word that best fits: The scientist\'s claims were ___ by later experiments, which confirmed them.', 'vindicated', ['refuted', 'ignored', 'abandoned'], 'Vindicated means shown to be right.'),
 ('Vocabulary in context', 'Choose the word that best fits: Water is ___ to life; nothing survives without it.', 'indispensable', ['incidental', 'optional', 'detrimental'], 'Indispensable means absolutely necessary.'),
 ('Vocabulary in context', 'Choose the word that best fits: The CEO\'s ___ decision, made without consulting anyone, upset the board.', 'unilateral', ['collective', 'consensual', 'democratic'], 'Unilateral means made by one party alone.'),
 ('Vocabulary in context', 'Choose the word that best fits: The policy had the ___ effect of raising prices instead of lowering them.', 'unintended', ['planned', 'desired', 'immediate'], 'An outcome opposite to the aim is unintended.'),
 ('Para jumble', 'Arrange to form a logical paragraph: P: As a result, many farmers switched to drip irrigation. Q: Groundwater levels in the district fell sharply over a decade. R: Water use per acre dropped by nearly half. S: The government offered subsidies for water-saving methods.', 'QSPR', ['SQPR', 'QPSR', 'PQRS'], 'Problem (Q) → policy (S) → response (P) → result (R).'),
 ('Para jumble', 'Arrange: P: She practised every morning before school. Q: Within two years she won the state title. R: Meena began learning chess at the age of nine. S: Her coach entered her in district tournaments.', 'RPSQ', ['PRSQ', 'RSPQ', 'SRPQ'], 'Introduction (R) → effort (P) → step up (S) → outcome (Q).'),
]
for t, q, a, w, m in V: add('English', t, q, a, w, m, ['XAT', 'CMAT', 'RJCET'])
G = [
 ('Which is the largest ocean on Earth?', 'Pacific Ocean', ['Atlantic Ocean', 'Indian Ocean', 'Arctic Ocean'], 'The Pacific is the largest and deepest ocean.'),
 ('Which is the longest river in the world (by most measurements)?', 'Nile', ['Amazon', 'Ganga', 'Mississippi'], 'The Nile is usually listed as the longest; some measurements favour the Amazon.'),
 ('Which is the highest mountain peak in the world?', 'Mount Everest', ['K2', 'Kangchenjunga', 'Nanda Devi'], 'Everest is about 8,849 m high.'),
 ('Which is the highest mountain peak in India (in territory administered by India)?', 'Kangchenjunga', ['Nanda Devi', 'K2', 'Mount Everest'], 'Kangchenjunga, on the Sikkim–Nepal border, is about 8,586 m.'),
 ('The capital of Australia is:', 'Canberra', ['Sydney', 'Melbourne', 'Perth'], 'Canberra is the capital.'),
 ('Which instrument is used to measure atmospheric pressure?', 'Barometer', ['Thermometer', 'Hygrometer', 'Anemometer'], 'A barometer measures air pressure.'),
 ('Which blood cells help fight infection?', 'White blood cells', ['Red blood cells', 'Platelets', 'Plasma'], 'White blood cells defend the body.'),
 ('Which part of the plant makes food using sunlight?', 'Leaf', ['Root', 'Stem', 'Flower'], 'Leaves contain chlorophyll for photosynthesis.'),
 ('Who was the first Prime Minister of India?', 'Jawaharlal Nehru', ['Sardar Patel', 'Lal Bahadur Shastri', 'Rajendra Prasad'], 'Nehru served from 1947 to 1964.'),
 ('Who was the first President of India?', 'Dr Rajendra Prasad', ['Dr S. Radhakrishnan', 'Dr Zakir Husain', 'V. V. Giri'], 'Dr Rajendra Prasad served 1950–1962.'),
 ('Republic Day is celebrated on:', '26 January', ['15 August', '2 October', '14 November'], 'The Constitution came into force on 26 January 1950.'),
 ('The Indian Navy Day is observed on:', '4 December', ['15 January', '8 October', '7 December'], 'Navy Day marks Operation Trident (1971).'),
 ('Army Day in India is observed on:', '15 January', ['4 December', '8 October', '26 July'], 'It marks General K. M. Cariappa taking over as Commander-in-Chief in 1949.'),
 ('Air Force Day in India is observed on:', '8 October', ['15 January', '4 December', '1 May'], 'The Indian Air Force was established on 8 October 1932.'),
 ('Kargil Vijay Diwas is observed on:', '26 July', ['16 December', '15 August', '8 October'], 'It marks the 1999 Kargil victory.'),
 ('The "Missile Man of India" was:', 'Dr A. P. J. Abdul Kalam', ['Homi Bhabha', 'Vikram Sarabhai', 'C. V. Raman'], 'Dr Kalam led India\'s missile programme.'),
 ('Who is known as the "Father of the Indian Space Programme"?', 'Vikram Sarabhai', ['Homi Bhabha', 'A. P. J. Abdul Kalam', 'Satish Dhawan'], 'Vikram Sarabhai founded ISRO\'s predecessor work.'),
 ('Which is the national game of India most commonly cited in quizzes?', 'Hockey (no official declaration)', ['Cricket', 'Kabaddi', 'Football'], 'Hockey is popularly cited, but the government has not officially declared a national game.'),
 ('Which festival is called the festival of lights?', 'Diwali', ['Holi', 'Onam', 'Pongal'], 'Diwali is celebrated with lamps.'),
 ('The largest desert in India is the:', 'Thar Desert', ['Rann of Kutch', 'Ladakh cold desert', 'Deccan'], 'The Thar lies mainly in Rajasthan.'),
]
for q, a, w, m in G: add('General Awareness', 'General knowledge (school)', q, a, w, m, ['AISSEE'], 'E')
print(json.dumps(Q, ensure_ascii=False))
