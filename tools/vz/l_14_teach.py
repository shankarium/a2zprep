from kit import *
CD, CI_, CL, CM, CE, CS_, UP, CR = 'ctet-child-development/', 'ctet-inclusive-education-learning-pedagogy/', 'ctet-language-pedagogy/', 'ctet-mathematics-pedagogy/', 'ctet-evs-content-pedagogy/', 'ctet-science-social-studies-pedagogy/', 'uttar-pradesh-gk/', 'criminal-law-bns-bnss-bsa/'

lesson(CM + 'nature-of-mathematics-and-mathematical-thinking', 'Mathematical Thinking',
 raw('Look, find a rule, test it', ['Look at these: 1, 4, 9. What comes next?', 'A child sees it: 1 times 1, 2 times 2, 3 times 3. So the next is 16.', 'She made a rule from examples. This is inductive thinking.'],
  [(0, ''.join(''.join(R(20 + x0 + 16 * i, 86 - 16 * j, 14, 14, c, 2) for i in range(m) for j in range(m)) for m, x0, c in [(1, 0, BL), (2, 44, OR), (3, 104, GR)]) + tx(28, 116, '1', 16, BL) + tx(80, 116, '4', 16, OR) + tx(148, 116, '9', 16, GR)), (1, ''.join(R(220 + 16 * i, 86 - 16 * j, 14, 14, PK, 2) for i in range(4) for j in range(4)) + tx(252, 116, '16', 16, PK)), (2, tx(180, 146, 'examples → rule = inductive', 16, INK))], 166),
 flow('Van Hiele: how children see shapes', [('0️⃣', 'Looks', '“it is like a door”', 'Level zero: a rectangle is like a door. The child goes by looks.'), ('1️⃣', 'Properties', '“4 sides, 4 right angles”', 'Level one: it has four sides and four right angles.'), ('2️⃣', 'Links', '“every square is a rectangle”', 'Level two: every square is a rectangle.'), ('3️⃣', 'Proof', 'can prove it', 'Level three: the child can prove it.')]),
 versus('Narrow and higher aim', ('🔢', 'Narrow'), ('🧠', 'Higher'), [('to calculate', 'to think: mathematisation', 'The narrow aim is to calculate. The higher aim is to think.'), ('right answer', 'why it is right', 'The narrow aim wants the right answer. The higher aim asks why.')], ca=OR, cb=GR),
 quiz('“This is a rectangle because it looks like a door.” The child is at:', ['level 0', 'level 1', 'level 2', 'level 3'], 0, 'Visualisation: only by looks.'),
 remember('NCF 2005: mathematise the child’s thinking', 'Inductive: examples → rule', 'Deductive: rule → example'), also=[CM + 'place-of-mathematics-in-the-curriculum-and-the-language-of-mathematics'])

lesson(CM + 'community-mathematics-teaching-methods-and-learning-materials', 'Teaching Maths',
 flow('From hand to head', [('🍎', 'Real things', 'count 3 apples', 'First, real things: count three apples.'), ('🖼️', 'Picture', 'draw 3 apples', 'Then a picture of three apples.'), ('3️⃣', 'Symbol', 'write 3', 'Only then the symbol: 3.')]),
 cards('Things to use', [('🧮', 'Abacus', 'place value', 'Abacus: for place value.'), ('📌', 'Geoboard', 'shapes, area', 'Geoboard: shapes and area.'), ('🟦', 'Dienes blocks', 'ones, tens, hundreds', 'Dienes blocks: ones, tens and hundreds.'), ('🍕', 'Fraction strips', 'half, quarter', 'Fraction strips: half and quarter.')]),
 cards('Maths in the village', [('🛒', 'Market', 'money, weight', 'The market: money and weight.'), ('🧱', 'Mason', 'length, right angle', 'The mason: length and right angle.'), ('🎨', 'Rangoli', 'symmetry', 'Rangoli: symmetry.'), ('🚌', 'Bus stand', 'time table', 'The bus stand: time.')]),
 quiz('To teach fractions for the first time, begin with:', ['a rule', 'folding paper', 'a test', 'a definition'], 1, 'Concrete first, then abstract.'),
 remember('Concrete → picture → symbol', 'A wrong answer shows how the child thinks', 'Community maths: use daily life'))

lesson(CL + 'teaching-grammar-methods-and-approaches', 'Teaching Grammar',
 versus('Two ways to teach a rule', ('📏', 'Deductive'), ('🔍', 'Inductive'), [('rule first, then examples', 'examples first, then the rule', 'Deductive: the rule comes first. Inductive: the examples come first.'), ('teacher tells', 'child finds out', 'In one the teacher tells. In the other the child finds out.'), ('fast, but soon forgotten', 'slower, but it stays', 'One is fast. The other is slower, but it stays.')], ca=OR, cb=GR),
 cards('Methods in one line', [('📖', 'Grammar translation', 'mother tongue used, reading', 'Grammar translation: uses the mother tongue, and reading.'), ('🗣️', 'Direct', 'only the new language', 'Direct method: only the new language.'), ('🎧', 'Audio-lingual', 'listen, repeat, drill', 'Audio lingual: listen, repeat, drill.'), ('💬', 'Communicative', 'talk for a real reason', 'Communicative: talk for a real reason.')]),
 raw('Correct without hurting', ['A child says: I goed to market.', 'Do not say, wrong. Say it back in the right way: Oh, you went to the market! What did you buy?', 'This is called recasting. The child hears the right form and goes on talking.'],
  [(0, em(40, 40, '🧒', 36) + R(70, 20, 200, 38, mix(OR, .8), 10, OR) + tx(170, 40, '“I goed to market”', 15, INK)), (1, em(320, 104, '👩‍🏫', 36) + R(60, 84, 226, 38, mix(GR, .8), 10, GR) + tx(173, 104, '“Oh, you WENT to the market!”', 14, INK)), (2, tx(180, 148, 'recasting', 18, GR))], 170),
 quiz('A teacher gives ten sentences and asks children to find the rule. This is:', ['deductive', 'inductive', 'translation', 'drill'], 1, 'Examples first, then the rule.'),
 remember('Error: does not know yet', 'Mistake: a slip', 'Grammar in context, not alone'), also=[CL + 'teaching-learning-materials-diverse-classrooms-evaluation-and-remedial-teaching'])

lesson(CD + 'socialisation-family-teachers-and-peers', 'Socialisation',
 raw('Who shapes the child?', ['The family is first. This is primary socialisation.', 'Then come the school, teachers and friends.', 'Then the bigger world: media, religion, community. These are secondary.'],
  [(2, C(180, 100, 92, mix(PU, .8), PU, 3) + tx(180, 25, 'media', 13, PU)), (1, C(180, 108, 66, mix(OR, .75), OR, 3) + tx(180, 61, 'school', 13, OR)), (0, C(180, 116, 38, mix(GR, .6), GR, 3) + em(180, 112, '🧒', 30) + tx(180, 140, 'family', 12, INK))], 204),
 cards('Kinds of parents (Baumrind)', [('🤗', 'Authoritative', 'rules + love: best', 'Authoritative: rules with love. The best.'), ('👮', 'Authoritarian', 'rules, little love', 'Authoritarian: rules, little love.'), ('🎈', 'Permissive', 'love, no rules', 'Permissive: love, but no rules.'), ('🚪', 'Neglectful', 'no rules, no care', 'Neglectful: no rules and no care.')]),
 quiz('Primary socialisation takes place mainly in:', ['school', 'family', 'office', 'media'], 1, 'The family is the first teacher.'),
 remember('Primary: family', 'Secondary: school, friends, media', 'Bronfenbrenner: circles around the child'))

lesson(CI_ + 'basic-processes-of-teaching-and-learning-children-s-learning-strategies', 'How Children Learn',
 versus('Two pictures of a child', ('🫙', 'Empty pot'), ('🌱', 'Growing plant'), [('teacher pours, child gets', 'child builds, teacher helps', 'Old idea: the child is an empty pot. New idea: the child is a growing plant that builds its own knowledge.'), ('learn by heart', 'ask, try, talk', 'One learns by heart. The other asks, tries and talks.')], ca=RD, cb=GR),
 flow('Why does a child fail?', [('🍽️', 'Hungry or ill', '', 'He may be hungry or ill.'), ('😟', 'Afraid', 'fear stops thinking', 'He may be afraid. Fear stops thinking.'), ('🗣️', 'Different language at home', '', 'The school language may be new to him.'), ('📚', 'Method does not fit', 'the school must change too', 'The method may not fit him. The school must change too.')], arrows=False),
 quiz('A child’s wrong answer is best seen as:', ['a sign of laziness', 'a window into his thinking', 'a reason to punish', 'a failure'], 1, 'It shows how he is thinking now.'),
 remember('Child builds knowledge', 'Errors are part of learning', 'Failure of the child = question for the school'))

lesson(CE + 'evs-pedagogy-concept-scope-and-approaches', 'Teaching EVS',
 hub('Six themes', 'EVS', [('👨‍👩‍👧', 'Family, friends', 'Family and friends.'), ('🍛', 'Food', 'Food.'), ('🏠', 'Shelter', 'Shelter.'), ('💧', 'Water', 'Water.'), ('🚌', 'Travel', 'Travel.'), ('🛠️', 'Things we make', 'Things we make and do.')]),
 flow('Go this way', [('🏡', 'Near to far', 'my home → my village → world', 'From near to far: my home, my village, the world.'), ('🥭', 'Known to unknown', 'mango → other fruits', 'From known to unknown.'), ('✋', 'Concrete to abstract', 'touch a leaf, then talk of plants', 'From concrete to abstract: first touch a leaf.')], arrows=False),
 cards('Skills it builds', [('👀', 'Observe', 'watch the ants', 'Observe: watch the ants.'), ('🗂️', 'Classify', 'sort the leaves', 'Classify: sort the leaves.'), ('❓', 'Ask', 'why is it so?', 'Ask: why is it so?'), ('🔮', 'Predict', 'what will happen?', 'Predict: what will happen?')]),
 quiz('Children sort leaves by their edge. The skill is:', ['predicting', 'classifying', 'measuring', 'copying'], 1, 'Putting like things together.'),
 remember('EVS = science + social science + environment', 'Classes 3 to 5', 'NCF 2005: theme based'), also=[CE + 'evs-pedagogy-activities-experimentation-cce-materials-and-problems'])

lesson(CS_ + 'science-pedagogy-nature-of-science-aims-and-approaches', 'Teaching Science',
 cycle('How science works', [('👀', 'Observe', 'See something: a plant bends to the window.'), ('❓', 'Ask', 'Ask why.'), ('💭', 'Guess', 'Make a guess: it wants light.'), ('🧪', 'Test', 'Test it: turn the pot.'), ('✅', 'Conclude', 'Conclude, and tell others. If it fails, guess again.')], 'scientific method'),
 cards('The 5 E lesson', [('🎣', 'Engage', 'catch interest', 'Engage: catch their interest.'), ('🔍', 'Explore', 'let them try', 'Explore: let them try.'), ('💬', 'Explain', 'talk about it', 'Explain: talk about it.'), ('➕', 'Elaborate', 'use it in a new place', 'Elaborate: use it in a new place.'), ('📝', 'Evaluate', 'check', 'Evaluate: check.')]),
 quiz('Scientific knowledge is:', ['final, never changes', 'open to change with new proof', 'only in books', 'a matter of belief'], 1, 'It is tentative: new evidence can change it.'),
 remember('Science is a way of finding out', '5 E: engage, explore, explain, elaborate, evaluate', 'Scientific temper: ask for proof'), also=[CS_ + 'science-pedagogy-text-material-evaluation-problems-and-remedial-teaching'])

lesson(CS_ + 'social-studies-pedagogy-concept-nature-and-approaches', 'Teaching Social Studies',
 cards('Four windows', [('🏺', 'History', 'what happened?', 'History: what happened?'), ('🗺️', 'Geography', 'where, and why there?', 'Geography: where, and why there?'), ('🗳️', 'Civics', 'how do we live together?', 'Civics: how do we live together?'), ('💰', 'Economics', 'how do we use money?', 'Economics: how do we use money and goods?')]),
 versus('Two kinds of sources', ('📜', 'Primary'), ('📗', 'Secondary'), [('from that time', 'written later', 'Primary sources are from that time. Secondary ones are written later.'), ('coin, letter, photo', 'textbook, film', 'A coin, a letter, a photo. A textbook, a film.')]),
 quiz('Which is a primary source?', ['A textbook', 'A coin of Ashoka’s time', 'A film on Akbar', 'An encyclopaedia'], 1, 'It comes from that time itself.'),
 remember('Discuss, do not dictate', 'Show many sides of an event', 'Maps, projects, visits, interviews'), also=[CS_ + 'social-studies-pedagogy-sources-projects-evaluation-and-problems'])

# ------------------------------------------------ UTTAR PRADESH
BX = (76.4, 85.2, 23.4, 31.2)
lesson(UP + 'history-of-uttar-pradesh', 'History of Uttar Pradesh',
 india('Places of history', ['Sarnath: the Buddha’s first sermon. Kushinagar: his death.', 'Mathura: art of the Kushanas. Kannauj: Harsha’s capital.', 'Agra and Fatehpur Sikri: the Mughals.', 'Meerut: the revolt began on 10 May 1857. Kanpur, Lucknow and Jhansi joined.', 'Chauri Chaura, 1922, and Kakori, 1925.'], [('Uttar Pradesh', mix(OR, .5), 0)], [(83.02, 25.38, 'Sarnath', 0), (83.89, 26.74, 'Kushinagar', 0, 't'), (77.68, 27.5, 'Mathura', 1, 'r'), (79.92, 27.05, 'Kannauj', 1, 't'), (78.0, 27.17, 'Agra', 2, 'b'), (77.7, 28.98, 'Meerut', 3), (80.33, 26.45, 'Kanpur', 3, 'l'), (80.95, 26.85, 'Lucknow', 3), (78.57, 25.45, 'Jhansi', 3, 'l'), (83.5, 26.65, 'Chauri Chaura', 4, 'b')], box=BX),
 cards('Heroes of 1857', [('👸', 'Lakshmibai', 'Jhansi', 'Rani Lakshmibai: Jhansi.'), ('👑', 'Hazrat Mahal', 'Lucknow', 'Begum Hazrat Mahal: Lucknow.'), ('⚔️', 'Nana Saheb', 'Kanpur', 'Nana Saheb: Kanpur.'), ('🛡️', 'Tatya Tope', 'Kanpur, then Gwalior', 'Tatya Tope: Kanpur and Gwalior.')]),
 quiz('Which event made Gandhiji stop the Non-Cooperation Movement?', ['Kakori', 'Chauri Chaura', 'Meerut', 'Champaran'], 1, 'In Gorakhpur district, February 1922.'),
 remember('Meerut: 10 May 1857', 'Kakori train action: 9 August 1925', 'Bara Imambara: Asaf-ud-Daula, 1784'))

lesson(UP + 'economy-and-agriculture-of-uttar-pradesh', 'Economy of Uttar Pradesh',
 india('One city, one craft', ['Moradabad: brass. Aligarh: locks.', 'Firozabad: glass bangles. Agra and Kanpur: leather.', 'Lucknow: chikankari. Bhadohi: carpets.', 'Varanasi: silk sarees.'], [('Uttar Pradesh', mix(GR, .55), 0)], [(78.78, 28.84, 'Moradabad', 0), (78.08, 27.88, 'Aligarh', 0), (78.4, 27.15, 'Firozabad', 1), (77.95, 27.1, 'Agra', 1, 'b'), (80.33, 26.45, 'Kanpur', 1, 'b'), (80.95, 26.85, 'Lucknow', 2), (82.57, 25.4, 'Bhadohi', 2, 'l'), (83.0, 25.32, 'Varanasi', 3, 'b')], box=BX),
 cards('Number one in India', [('🌾', 'Wheat', 'largest producer', 'Wheat: the largest producer.'), ('🎋', 'Sugarcane', 'largest producer', 'Sugarcane: the largest producer.'), ('🥔', 'Potato', 'largest producer', 'Potato: the largest producer.'), ('🥛', 'Milk', 'largest producer', 'Milk: the largest producer.')]),
 quiz('Which city is called Peetal Nagari, the brass city?', ['Aligarh', 'Moradabad', 'Firozabad', 'Kanpur'], 1, 'Moradabad.'),
 remember('ODOP: 2018', 'Ganga Expressway: Meerut to Prayagraj', 'Coal: Sonbhadra'))

lesson(UP + 'culture-and-tourism-of-uttar-pradesh', 'Culture of Uttar Pradesh',
 cards('Songs and dances', [('💃', 'Kathak', 'Lucknow and Banaras gharanas', 'Kathak: the Lucknow and Banaras gharanas.'), ('🪔', 'Charkula', 'Braj; lamps on the head', 'Charkula: of Braj, with lamps on the head.'), ('🌧️', 'Kajri', 'song of the rains', 'Kajri: the song of the rains.'), ('⚔️', 'Alha', 'heroes of Mahoba', 'Alha: the song of the heroes of Mahoba.')]),
 cards('Fairs and festivals', [('🏺', 'Kumbh', 'Prayagraj', 'Kumbh: Prayagraj.'), ('🎨', 'Lathmar Holi', 'Barsana', 'Lathmar Holi: Barsana.'), ('🪔', 'Dev Deepawali', 'Varanasi', 'Dev Deepawali: Varanasi.'), ('🛕', 'Deepotsav', 'Ayodhya', 'Deepotsav: Ayodhya.')]),
 cards('World Heritage in UP', [('🕌', 'Taj Mahal', '1983', 'Taj Mahal, 1983.'), ('🏰', 'Agra Fort', '1983', 'Agra Fort, 1983.'), ('🚪', 'Fatehpur Sikri', '1986', 'Fatehpur Sikri, 1986.')], cols=3),
 quiz('Lathmar Holi is famous at:', ['Ayodhya', 'Barsana', 'Jhansi', 'Sarnath'], 1, 'Near Mathura.'),
 remember('Kajri: rains, Chaiti: spring', 'Premchand: born at Lamhi', 'Tulsidas, Kabir, Raidas: Varanasi'))

lesson(UP + 'administration-and-schemes-of-uttar-pradesh', 'Administration of Uttar Pradesh',
 bars('Uttar Pradesh in numbers', [('Vidhan Sabha', 403, '403 seats', 'The Vidhan Sabha has 403 seats.'), ('Vidhan Parishad', 100, '100 seats', 'The Vidhan Parishad has 100.'), ('Lok Sabha', 80, '80 seats', '80 Lok Sabha seats, the most of all States.'), ('Rajya Sabha', 31, '31 seats', '31 Rajya Sabha seats, also the most.')]),
 layers('Who works under whom', [('Division', 'Commissioner: 18', 'A division, under a Commissioner. There are 18.'), ('District', 'District Magistrate: 75', 'A district, under the District Magistrate. There are 75.'), ('Tehsil', 'Tehsildar, SDM', 'A tehsil.'), ('Block', 'BDO', 'A block, under the B D O.'), ('Village', 'Gram Panchayat, Pradhan', 'The village, with its Pradhan.')]),
 quiz('How many districts does Uttar Pradesh have?', ['70', '75', '80', '18'], 1, '75 districts in 18 divisions.'),
 remember('Two houses: Sabha 403, Parishad 100', 'High Court: Prayagraj', '75 districts, 18 divisions'))

# ------------------------------------------------ LAW
lesson(CR + 'special-criminal-laws', 'Special Criminal Laws',
 cards('Whom does it protect?', [('🛡️', 'SC/ST Act, 1989', 'special courts; no anticipatory bail', 'S C S T Act, 1989: Special Courts, and no anticipatory bail.'), ('🧒', 'POCSO, 2012', 'every person below 18', 'POCSO, 2012: every person below 18.'), ('⚖️', 'JJ Act, 2015', 'children who broke the law, or need care', 'Juvenile Justice Act, 2015: children who broke the law, or who need care.'), ('🌱', 'Probation, 1958', 'a second chance', 'Probation of Offenders Act, 1958: a second chance.'), ('🔫', 'Arms Act, 1959', 'licence; two firearms at most', 'Arms Act, 1959: a licence, and two firearms at most.')]),
 flow('A child of 16 to 18 and a heinous crime', [('🧑‍⚖️', 'Juvenile Justice Board', 'magistrate + 2 social workers', 'He goes to the Juvenile Justice Board: a magistrate and two social workers.'), ('🧠', 'Preliminary assessment', 'did he understand?', 'The Board checks: did he understand what he did?'), ('🏛️', 'Children’s Court', 'may be tried as an adult', 'It may send him to the Children’s Court, to be tried as an adult.'), ('🚫', 'Never', 'death, or life without release', 'But never death, and never life in jail without a chance of release.')]),
 cards('POCSO clock', [('📣', 'Report', 'everyone must report', 'Everyone who knows must report.'), ('🗓️', '30 days', 'record the child’s evidence', 'The child’s evidence: within 30 days.'), ('🏁', '1 year', 'finish the trial, if possible', 'Finish the trial in one year, if possible.')], cols=3),
 quiz('Under POCSO, a child is a person below:', ['14', '16', '18', '21'], 2, 'Boys and girls both.'),
 remember('SC/ST: 1989, POCSO: 2012, JJ: 2015', 'Heinous: 7 years or more', 'Firearms: 3 → 2 in 2019'), also=['criminal-law-section-finder-procedure/special-laws-one-page-revision'])
