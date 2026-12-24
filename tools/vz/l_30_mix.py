from kit import *
NB, DF, AG, CP, EV, IS = 'neighbours/', 'defence/', 'agniveer-special-topics/', 'upsc-capf-internal-security-human-rights/', 'ctet-evs-content-pedagogy/', 'indian-society-notes/'
def box(x, y, w, h, a, c, z=14, tc=WH, lines=2): return R(x, y, w, h, c, 10) + tx(x + w / 2, y + h / 2, a, z, tc, True, 'middle', w - 12, lines)

lesson(NB + 'borders-and-boundary-lines', 'Borders of India',
 bars('Longest land borders', [('Bangladesh', 4096, '4,096 km', 'The longest is with Bangladesh: 4,096 kilometres.'), ('China', 3488, '3,488 km', 'Then China: 3,488.'), ('Pakistan', 3323, '3,323 km', 'Then Pakistan: 3,323.'), ('Nepal', 1751, '1,751 km', 'Nepal: 1,751.'), ('Myanmar', 1643, '1,643 km', 'Myanmar: 1,643.'), ('Bhutan', 699, '699 km', 'Bhutan: 699.')]),
 cards('Names of lines', [('🇵🇰', 'Radcliffe', 'India – Pakistan, Bangladesh; 1947', 'Radcliffe Line: with Pakistan and Bangladesh, 1947.'), ('🇨🇳', 'McMahon', 'Arunachal – Tibet; 1914', 'McMahon Line: Arunachal and Tibet, 1914.'), ('🏔️', 'LAC', 'India – China, on the ground', 'L A C: between India and China, on the ground.'), ('🪖', 'LoC', 'in Jammu and Kashmir', 'L o C: in Jammu and Kashmir.'), ('🇦🇫', 'Durand', 'Pakistan – Afghanistan; 1893', 'Durand Line: Pakistan and Afghanistan, 1893.')]),
 india('States on the edge', ['Five states touch Bangladesh: West Bengal, Assam, Meghalaya, Tripura and Mizoram.', 'Four touch Myanmar: Arunachal, Nagaland, Manipur and Mizoram.'], states=[('West Bengal', OR, 0), ('Assam', OR, 0), ('Meghalaya', OR, 0), ('Tripura', OR, 0), ('Arunachal Pradesh', BL, 1), ('Nagaland', BL, 1), ('Manipur', BL, 1), ('Mizoram', PU, 1)], pts=[(88, 24, 'to Bangladesh', 0, 'l'), (94.3, 26, 'to Myanmar', 1, 't')]),
 quiz('The line between Pakistan and Afghanistan is:', ['Radcliffe', 'McMahon', 'Durand', 'LoC'], 2, 'It was drawn in 1893.'),
 remember('Longest: Bangladesh', 'McMahon: 1914, Simla', 'Durand: Pakistan–Afghanistan', 'Palk Strait: India–Sri Lanka'))

lesson(NB + 'country-profiles', 'Neighbours: Capital, Money, Parliament',
 cards('West and north', [('🇵🇰', 'Pakistan', 'Islamabad · rupee', 'Pakistan: Islamabad, rupee.'), ('🇦🇫', 'Afghanistan', 'Kabul · afghani', 'Afghanistan: Kabul, afghani.'), ('🇨🇳', 'China', 'Beijing · yuan', 'China: Beijing, yuan.'), ('🇳🇵', 'Nepal', 'Kathmandu · rupee', 'Nepal: Kathmandu, rupee.'), ('🇧🇹', 'Bhutan', 'Thimphu · ngultrum', 'Bhutan: Thimphu, ngultrum.')]),
 cards('East and south', [('🇧🇩', 'Bangladesh', 'Dhaka · taka', 'Bangladesh: Dhaka, taka.'), ('🇲🇲', 'Myanmar', 'Naypyidaw · kyat', 'Myanmar: Naypyidaw, kyat.'), ('🇱🇰', 'Sri Lanka', 'Kotte, Colombo · rupee', 'Sri Lanka: Kotte for parliament, Colombo for trade.'), ('🇲🇻', 'Maldives', 'Malé · rufiyaa', 'Maldives: Malé, rufiyaa.')]),
 cards('Parliament', [('🇵🇰', 'Majlis-e-Shoora', 'Pakistan', 'Majlis e Shoora: Pakistan.'), ('🇧🇩', 'Jatiya Sangsad', 'Bangladesh', 'Jatiya Sangsad: Bangladesh.'), ('🇲🇻', "People's Majlis", 'Maldives', "People's Majlis: Maldives."), ('🇲🇲', 'Pyidaungsu Hluttaw', 'Myanmar', 'Pyidaungsu Hluttaw: Myanmar.'), ('🇨🇳', "National People's Congress", 'China', "National People's Congress: China.")]),
 quiz('Jatiya Sangsad is the parliament of:', ['Nepal', 'Bhutan', 'Bangladesh', 'Maldives'], 2, 'It sits in Dhaka.'),
 remember('Kyat: Myanmar. Taka: Bangladesh', 'Ngultrum: Bhutan', 'Rufiyaa: Maldives', 'Majlis-e-Shoora: Pakistan'))

lesson(NB + 'geography-of-the-neighbours', 'Land and Rivers of the Neighbours',
 raw('Indus Waters Treaty, 1960', ['Six rivers were shared. The World Bank helped.', 'Three eastern ones, Ravi, Beas and Sutlej, came to India.', 'Three western ones, Indus, Jhelum and Chenab, went mainly to Pakistan.'],
  [(0, tx(180, 20, 'six rivers', 15, INK)), (1, ''.join(P(f'M{210 + 44 * i} 40Q{222 + 44 * i} 90 {210 + 44 * i} 140', OR, 6) + tx(210 + 44 * i, 158, a, 12.5, OR) for i, a in enumerate(('Ravi', 'Beas', 'Sutlej'))) + tx(254, 180, 'India', 15, OR)), (2, ''.join(P(f'M{36 + 50 * i} 40Q{48 + 50 * i} 90 {36 + 50 * i} 140', GR, 6) + tx(36 + 50 * i, 158, a, 12.5, GR) for i, a in enumerate(('Indus', 'Jhelum', 'Chenab'))) + tx(86, 180, 'Pakistan', 15, GR))], 196),
 cards('High and long', [('🏔️', 'Everest', 'Nepal–China: 8,849 m', 'Everest: Nepal and China.'), ('🌊', 'Yarlung Tsangpo', 'Brahmaputra in Tibet', 'Yarlung Tsangpo: the Brahmaputra in Tibet.'), ('🌊', 'Yangtze', 'longest in China', 'Yangtze: the longest in China.'), ('🌊', 'Irrawaddy', 'main river of Myanmar', 'Irrawaddy: the main river of Myanmar.'), ('⛰️', 'Hindu Kush', 'Afghanistan', 'Hindu Kush: Afghanistan.')]),
 cards('Shape of the land', [('🔒', 'Landlocked', 'Nepal, Bhutan, Afghanistan', 'Landlocked: Nepal, Bhutan and Afghanistan.'), ('🏝️', 'Islands', 'Sri Lanka, Maldives', 'Islands: Sri Lanka and Maldives.'), ('🏞️', 'Delta', 'Bangladesh', 'A great delta: Bangladesh.'), ('📏', 'Lowest country', 'Maldives', 'The lowest country in the world: Maldives.')]),
 quiz('Which river was given to India by the Indus Waters Treaty?', ['Jhelum', 'Chenab', 'Sutlej', 'Indus'], 2, 'India got Ravi, Beas and Sutlej.'),
 remember('Ravi, Beas, Sutlej: India', 'Yarlung Tsangpo = Brahmaputra', 'Landlocked: Nepal, Bhutan, Afghanistan', 'Maldives: lowest country'))

lesson(NB + 'history-and-culture-of-the-neighbours', 'Shared History',
 cards('Old places we share', [('🧱', 'Harappa, Mohenjo-daro', 'Pakistan', 'Harappa and Mohenjo daro are in Pakistan.'), ('🎓', 'Taxila', 'Pakistan: old university', 'Taxila, an old seat of learning, is in Pakistan.'), ('🪷', 'Lumbini', 'Nepal: Buddha was born', 'Lumbini, in Nepal: the Buddha was born there.'), ('🗿', 'Bamiyan', 'Afghanistan: giant Buddhas, destroyed 2001', 'Bamiyan, in Afghanistan, had giant Buddhas.'), ('🌳', 'Anuradhapura', 'Sri Lanka: Bodhi tree', 'Anuradhapura, in Sri Lanka, has a sacred Bodhi tree.')]),
 timeline('Freedom', [('1947', 'Pakistan', '14 August', 'Pakistan: 1947.'), ('1948', 'Myanmar, Sri Lanka', '4 January, 4 February', 'Myanmar and Sri Lanka: 1948.'), ('1965', 'Maldives', '', 'Maldives: 1965.'), ('1971', 'Bangladesh', '16 December: Vijay Diwas', 'Bangladesh: 1971. India keeps 16th December as Vijay Diwas.')]),
 cards('Leaders', [('🇵🇰', 'Jinnah', 'Pakistan', 'Jinnah: Pakistan.'), ('🇧🇩', 'Sheikh Mujibur Rahman', 'Bangladesh', 'Sheikh Mujibur Rahman: Bangladesh.'), ('🇲🇲', 'Aung San', 'Myanmar', 'Aung San: Myanmar.')]),
 quiz('Lumbini, the birthplace of the Buddha, is in:', ['India', 'Nepal', 'Bhutan', 'Sri Lanka'], 1, 'Ashoka put up a pillar there.'),
 remember('Taxila: Pakistan', 'Myanmar and Sri Lanka: 1948', '16 December 1971: Vijay Diwas', 'Lumbini: Nepal'))

# ------------------------------------------------ REASONING, BANK
lesson('non-verbal-reasoning/word-building-and-trends', 'Word Building and Trends',
 raw('Can we make it?', ['The big word is EXAMINATION. Can we make NATION?', 'N, A, T, I, O, N. All are there. Yes.', 'Can we make MOTION? It needs two O. The big word has only one. No.'],
  [(0, ''.join(R(16 + 30 * i, 16, 27, 34, BL, 6) + tx(29.5 + 30 * i, 33, a, 17, WH) for i, a in enumerate('EXAMINATION'))), (1, ''.join(R(70 + 34 * i, 74, 30, 34, GR, 6) + tx(85 + 34 * i, 91, a, 17, WH) for i, a in enumerate('NATION')) + tx(300, 91, '✓', 24, GR)), (2, ''.join(R(70 + 34 * i, 128, 30, 34, RD if i == 4 else MU, 6) + tx(85 + 34 * i, 145, a, 17, WH) for i, a in enumerate('MOTION')) + tx(300, 145, '✗', 24, RD))], 178),
 cards('Quick check', [('🔎', 'Rare letter first', 'Q, X, Z, K', 'Look at the rare letter first.'), ('👯', 'Then double letters', 'two O, two S', 'Then at double letters.'), ('🧩', 'Common endings', '-TION, -MENT, -ING', 'For jumbled words, look for common endings.')]),
 raw('Trend: which way does it go?', ['3, 6, 12, 24. It doubles.', 'So the next is 48. Ask: up or down? By adding or by multiplying?'],
  [(0, ''.join(R(30 + 52 * i, 160 - h, 36, h, OR, 5) + tx(48 + 52 * i, 148 - h, v, 14, INK) for i, (v, h) in enumerate(((3, 10), (6, 18), (12, 34), (24, 66))))), (1, R(238, 30, 36, 130, GR, 5) + tx(256, 18, '48', 15, GR) + tx(316, 90, '× 2', 20, RD))], 172),
 quiz('Which word can NOT be made from “CORRESPOND”?', ['SPOON', 'ROPE', 'SPIDER', 'CORD'], 2, 'There is no I in CORRESPOND.'),
 remember('Each letter only as often as given', 'Check rare and double letters', 'Trend: up or down, + or ×', 'Test the rule on every step'))

lesson('non-verbal-reasoning/emotional-and-social-intelligence', 'Emotional and Social Intelligence',
 cards('Five parts (Goleman)', [('🪞', 'Know yourself', 'self-awareness', 'Self awareness: know your feeling.'), ('🧯', 'Control yourself', 'self-regulation', 'Self regulation: control it.'), ('🔥', 'Move yourself', 'motivation', 'Motivation: move yourself.'), ('🤗', 'Feel for others', 'empathy', 'Empathy: feel for others.'), ('🤝', 'Work with others', 'social skill', 'Social skill: work with others.')]),
 flow('In any situation question', [('🧘', 'Be calm', 'no anger', 'First be calm.'), ('👂', 'Listen', 'know the facts', 'Listen, and know the facts.'), ('🛠️', 'Act yourself', 'do what you can now', 'Do what you can now.'), ('📣', 'Tell the right person', 'if it is above you', 'If it is above you, tell the right person.')]),
 versus('Which answer to choose?', ('✅', 'Choose'), ('❌', 'Avoid'), [('honest, calm, helpful', 'angry, rude', 'Choose honest, calm and helpful. Avoid angry and rude.'), ('solves the problem', 'runs away from it', 'Choose what solves the problem. Avoid what runs from it.'), ('follows the rule', 'breaks it for a friend', 'Choose what follows the rule. Not what breaks it for a friend.')]),
 quiz('Your friend copies in an exam and asks you to stay silent. The best answer:', ['Help him', 'Shout at him', 'Tell him it is wrong, and do not join', 'Do nothing and laugh'], 2, 'It is honest and calm.'),
 remember('Self-awareness, control, motivation, empathy, social skill', 'Calm → listen → act → report', 'Honest and helpful wins', 'Read NOT and LEAST with care'))

lesson('bank-reasoning-other-types/input-output-machine-input', 'Input–Output Machine',
 raw('Watch the machine', ['Input: 45, cat, 12, ball. The machine puts one thing right in each step.', 'Step 1: the first word in the alphabet, ball, goes to the left end.', 'Step 2: the smallest number, 12, comes next. Step 3: then cat. And 45 is already last.'],
  [(0, ''.join(box(14 + 86 * i, 12, 78, 34, a, MU, 15) for i, a in enumerate(('45', 'cat', '12', 'ball')))), (1, ''.join(box(14 + 86 * i, 66, 78, 34, a, GR if i == 0 else MU, 15) for i, a in enumerate(('ball', '45', 'cat', '12')))), (2, ''.join(box(14 + 86 * i, 120, 78, 34, a, GR if i < 2 else MU, 15) for i, a in enumerate(('ball', '12', '45', 'cat'))) + ''.join(box(14 + 86 * i, 174, 78, 34, a, GR, 15) for i, a in enumerate(('ball', '12', 'cat', '45'))))], 222),
 flow('How to crack it', [('🏁', 'See the last step', 'what is the final order?', 'See the last step first. What is the final order?'), ('1️⃣', 'Compare input and step 1', 'what moved, and where?', 'Compare the input and step 1. What moved, and where?'), ('2️⃣', 'Check with step 2', '', 'Check your rule with step 2.'), ('✍️', 'Now do the new input', 'write only the change', 'Then do the new input.')]),
 cards('Common rules', [('🔤', 'A to Z', 'words', 'Words from A to Z.'), ('🔢', 'Small to big', 'numbers', 'Numbers from small to big.'), ('↔️', 'Two ends', 'one left, one right in a step', 'One to the left and one to the right in each step.'), ('➕', 'Number changes', 'digits added', 'Sometimes the number itself changes.')]),
 quiz('In such questions, which line should you look at first?', ['Input', 'Step 2', 'The last step', 'Any'], 2, 'It shows the final order.'),
 remember('Last step first', 'One change at a time', 'Check with step 2', 'Count steps for the new input'))

lesson('banking-awareness-system-rbi/banking-terms-and-concepts', 'Banking Words',
 cards('Send money', [('📱', 'UPI', 'phone, at once', 'U P I: by phone, at once.'), ('⚡', 'IMPS', 'at once, 24 hours', 'I M P S: at once, day and night.'), ('🚌', 'NEFT', 'in half-hour groups', 'N E F T: in groups, each half hour.'), ('🚕', 'RTGS', '₹2 lakh or more, one by one', 'R T G S: 2 lakh or more, one by one.')]),
 versus('Two kinds of deposit', ('👛', 'Demand'), ('🔒', 'Time'), [('savings, current', 'fixed, recurring', 'Demand deposits: savings and current. Time deposits: fixed and recurring.'), ('take out any day', 'wait till the date', 'Take one out any day. For the other, wait till the date.'), ('CASA', 'more interest', 'The first are called CASA. The second give more interest.')]),
 cards('Kinds of cheque', [('🚶', 'Bearer', 'who holds it, gets it', 'Bearer: who holds it, gets the money.'), ('✖️', 'Crossed', 'only into an account', 'Crossed: only into an account.'), ('📅', 'Post-dated', 'a later date', 'Post dated: with a later date.'), ('🥀', 'Stale', 'older than 3 months', 'Stale: older than three months.')]),
 versus('Two rates', ('🏦', 'Repo'), ('🔁', 'Reverse repo'), [('bank borrows from RBI', 'bank keeps money with RBI', 'Repo: the bank borrows from R B I. Reverse repo: the bank keeps money with R B I.')]),
 quiz('The minimum amount for RTGS is:', ['₹1', '₹50,000', '₹2 lakh', '₹10 lakh'], 2, 'NEFT has no minimum.'),
 remember('RTGS: ₹2 lakh, real time', 'CASA: current + savings', 'Cheque valid: 3 months', 'Repo: RBI lends to banks'))

# ------------------------------------------------ DEFENCE
lesson(DF + 'the-armed-forces-structure-ranks-and-commands', 'The Armed Forces',
 tree('Who commands?', 'President', [('🪖', 'Army', 'General', 'The President is the Supreme Commander. The Army is led by a General,'), ('⚓', 'Navy', 'Admiral', 'the Navy by an Admiral,'), ('✈️', 'Air Force', 'Air Chief Marshal', 'and the Air Force by an Air Chief Marshal.')], e='🇮🇳'),
 india('Commands of the Army', ['Northern: Udhampur. Western: Chandimandir.', 'South Western: Jaipur. Central: Lucknow.', 'Eastern: Kolkata. Southern: Pune. Training: Shimla.'], pts=[(75.14, 32.92, 'Udhampur', 0), (76.9, 30.72, 'Chandimandir', 0, 'l'), (75.79, 26.91, 'Jaipur', 1, 'l'), (80.95, 26.85, 'Lucknow', 1), (88.36, 22.57, 'Kolkata', 2, 'b'), (73.86, 18.52, 'Pune', 2, 'l'), (77.17, 31.1, 'Shimla', 2)]),
 versus('Same step, different name', ('🪖', 'Army'), ('⚓✈️', 'Navy · Air Force'), [('Captain', 'Lieutenant · Flight Lieutenant', 'An Army Captain equals a Navy Lieutenant.'), ('Major', 'Lt Commander · Squadron Leader', 'A Major equals a Squadron Leader.'), ('Colonel', 'Captain · Group Captain', 'A Colonel equals a Navy Captain.'), ('Brigadier', 'Commodore · Air Commodore', 'A Brigadier equals a Commodore.')]),
 cards('Days', [('🪖', '15 January', 'Army Day', 'Army Day: 15th January.'), ('✈️', '8 October', 'Air Force Day', 'Air Force Day: 8th October.'), ('⚓', '4 December', 'Navy Day', 'Navy Day: 4th December.'), ('🎖️', '26 July', 'Kargil Vijay Diwas', 'Kargil Vijay Diwas: 26th July.')]),
 quiz('A Major in the Army is equal to which rank in the Air Force?', ['Wing Commander', 'Squadron Leader', 'Group Captain', 'Flight Lieutenant'], 1, 'Wing Commander equals Lieutenant Colonel.'),
 remember('Supreme Commander: President', 'First CDS: Bipin Rawat, 2020', 'Northern Command: Udhampur', 'Navy Day 4 December'), also=[AG + 'indian-army-structure-history-and-facts'])

lesson(DF + 'the-ssb-interview', 'The SSB Interview',
 flow('Five days', [('1️⃣', 'Day 1: Screening', 'OIR test, picture story', 'Day 1: a reasoning test, and a picture story. Many go home.'), ('2️⃣', 'Day 2: Psychology', 'TAT, WAT, SRT, self-description', 'Day 2: psychology tests.'), ('3️⃣', 'Days 3–4: Ground', 'GTO tasks, interview', 'Days 3 and 4: group tasks on the ground, and the interview.'), ('5️⃣', 'Day 5: Conference', 'all officers decide', 'Day 5: all officers meet, and decide.')]),
 cards('Four written tests', [('🖼️', 'TAT', '12 pictures: write a story', 'T A T: 12 pictures. Write a story on each.'), ('💬', 'WAT', '60 words: first thought', 'W A T: 60 words. Write the first thought.'), ('🚨', 'SRT', '60 situations: what will you do?', 'S R T: 60 situations. What will you do?'), ('🪞', 'SD', 'what do others say of you?', 'S D: what do others say of you?')]),
 raw('Three people see you', ['The psychologist sees your mind in your writing.', 'The group officer sees you work with others.', 'The interviewing officer hears you talk. All three must see the same you. So be honest.'],
  [(0, em(60, 60, '🧠', 44) + tx(60, 106, 'mind', 15, PU)), (1, em(180, 60, '✋', 44) + tx(180, 106, 'work', 15, GR)), (2, em(300, 60, '🗣️', 44) + tx(300, 106, 'words', 15, BL) + tx(180, 142, 'manasa · karmana · vacha', 15, INK))], 162),
 quiz('In WAT, you are shown:', ['12 pictures', '60 words', '60 situations', 'a map'], 1, 'About 15 seconds for each word.'),
 remember('Screening → psychology → ground → conference', 'TAT 12, WAT 60, SRT 60', 'Be the same person in all', 'Speak clearly, help the group'))

lesson(AG + 'the-agnipath-scheme', 'The Agnipath Scheme',
 raw('Four years, then two roads', ['A youth of 17 and a half to 21 joins as an Agniveer, for four years.', 'After four years, up to 25% stay in the force.', 'Others go home with the Seva Nidhi: about 11.7 lakh rupees, free of tax.'],
  [(0, em(46, 90, '🧑', 40) + arr(74, 90, 150, 90, INK, 4) + tx(112, 72, '4 years', 14, INK) + em(180, 90, '🪖', 44)), (1, arr(208, 76, 258, 40, GR, 4) + tx(306, 30, 'up to 25%', 15, GR) + tx(306, 50, 'stay', 14, GR)), (2, arr(208, 104, 258, 142, OR, 4) + tx(306, 134, '₹11.7 lakh', 15, OR) + tx(306, 154, 'Seva Nidhi', 13, OR))], 176),
 bars('Monthly package', [('Year 1', 30000, '₹30,000', 'Year 1: 30,000.'), ('Year 2', 33000, '₹33,000', 'Year 2: 33,000.'), ('Year 3', 36500, '₹36,500', 'Year 3: 36,500.'), ('Year 4', 40000, '₹40,000', 'Year 4: 40,000.')], note='30% goes to the Corpus Fund; the government adds the same'),
 cards('Remember', [('📅', '14 June 2022', 'announced', 'It was announced on 14th June 2022.'), ('🛡️', 'Life cover', '₹48 lakh', 'Life cover is 48 lakh.'), ('🚫', 'No pension', 'for those who leave', 'There is no pension for those who leave.')]),
 quiz('What part of an Agniveer batch can be kept for regular service?', ['Up to 10%', 'Up to 25%', 'Up to 50%', 'All'], 1, 'By merit, and as the force needs.'),
 remember('17½ to 21 years', '4 years', '₹30,000 → ₹40,000', 'Seva Nidhi about ₹11.7 lakh'))

lesson(AG + 'indian-navy-and-indian-air-force-facts', 'Navy and Air Force Facts',
 india('Navy commands', ['Western: Mumbai. Eastern: Visakhapatnam. Southern: Kochi, for training.', 'Port Blair has the only command of all three forces.'], pts=[(72.88, 18.95, 'Mumbai', 0, 'l'), (83.3, 17.7, 'Visakhapatnam', 0), (76.26, 9.96, 'Kochi', 0, 'l'), (92.75, 11.65, 'Port Blair', 1, 'l')]),
 cards('Mottos', [('🪖', 'Army', 'Service Before Self', 'Army: service before self.'), ('⚓', 'Navy', 'Sham No Varunah', 'Navy: Sham No Varunah. May the lord of water be good to us.'), ('✈️', 'Air Force', 'Nabhah Sparsham Deeptam', 'Air Force: Nabhah Sparsham Deeptam. Touch the sky with glory.')]),
 cards('Ships and planes', [('🚢', 'INS Vikrant', 'first carrier made in India, 2022', 'I N S Vikrant: the first carrier made in India, 2022.'), ('🌊', 'INS Arihant', 'nuclear submarine', 'I N S Arihant: a nuclear submarine.'), ('✈️', 'Rafale', 'from France', 'Rafale: from France.'), ('✈️', 'Tejas', 'made in India', 'Tejas: made in India.')]),
 quiz('“Touch the sky with glory” is the motto of the:', ['Army', 'Navy', 'Air Force', 'Coast Guard'], 2, 'It is from the Bhagavad Gita.'),
 remember('Navy Day 4 December: Karachi, 1971', 'Eastern Naval Command: Visakhapatnam', 'INS Vikrant 2022', 'Andaman: tri-service'))

lesson(AG + 'selection-process-and-physical-standards', 'Agniveer Selection',
 flow('Army', [('💻', 'Online exam: CEE', '', 'First the online exam.'), ('🏃', 'Rally', 'run, pull-ups, ditch, balance', 'Then the rally: run, pull ups, ditch and balance.'), ('🩺', 'Medical', '', 'Then the medical test.'), ('📋', 'Merit list', '', 'Then the merit list.')]),
 raw('The run', ['The run is 1.6 kilometres: four rounds of a 400 metre track.', 'Run the first round slowly. Keep the same speed. Go fast in the last 200 metres.'],
  [(0, P('M110 40H250A50 50 0 0 1 250 140H110A50 50 0 0 1 110 40Z', OR, 14, draw=False) + tx(180, 90, '4 × 400 m', 18, INK) + em(110, 34, '🏃', 28)), (1, tx(180, 172, 'slow → steady → fast', 15, GR))], 190),
 cards('Get ready', [('📅', 'Begin 3 months early', '', 'Begin three months early.'), ('🏃', 'Run 5 days a week', 'rest 2 days', 'Run five days, and rest two.'), ('💪', 'Pull-ups, push-ups', 'a few more each week', 'Do pull ups and push ups. A few more each week.'), ('👁️', 'Check early', 'eyes, ears, teeth', 'Check your eyes, ears and teeth early.')]),
 quiz('How many rounds of a 400 m track make 1.6 km?', ['2', '3', '4', '5'], 2, '4 × 400 = 1600 metres.'),
 remember('Exam → rally → medical → merit', '1.6 km = 4 rounds', 'Read the notification for time limits', 'If a pain stays, see a doctor'))

lesson(CP + 'the-five-capfs-assam-rifles-and-nsg-roles-and-origins', 'Our Central Forces',
 cards('Who guards which border?', [('🇵🇰', 'BSF, 1965', 'Pakistan, Bangladesh', 'B S F: Pakistan and Bangladesh.'), ('🇨🇳', 'ITBP, 1962', 'China', 'I T B P: China.'), ('🇳🇵', 'SSB, 1963', 'Nepal, Bhutan', 'S S B: Nepal and Bhutan.'), ('🇲🇲', 'Assam Rifles, 1835', 'Myanmar', 'Assam Rifles, the oldest: Myanmar.')]),
 cards('Who works inside?', [('🛡️', 'CRPF, 1939', 'law and order', 'C R P F: law and order.'), ('🏭', 'CISF, 1969', 'airports, factories', 'C I S F: airports and factories.'), ('🐈‍⬛', 'NSG, 1984', 'terror, hostages: Black Cats', 'N S G, the Black Cats: terror attacks.')]),
 cards('Mottos', [('🏜️', 'BSF', 'Duty Unto Death', 'B S F: duty unto death.'), ('🛡️', 'CRPF', 'Service and Loyalty', 'C R P F: service and loyalty.'), ('🏭', 'CISF', 'Protection and Security', 'C I S F: protection and security.'), ('🏔️', 'ITBP', 'Valour, Steadfastness, Commitment', 'I T B P: valour, steadfastness, commitment.'), ('🤝', 'SSB', 'Service, Security, Brotherhood', 'S S B: service, security, brotherhood.')]),
 quiz('Which force guards the borders with Nepal and Bhutan?', ['BSF', 'ITBP', 'SSB', 'Assam Rifles'], 2, 'Sashastra Seema Bal.'),
 remember('BSF Pakistan, Bangladesh; ITBP China', 'SSB Nepal, Bhutan', 'Assam Rifles: oldest; Myanmar', 'All under the Home Ministry'), also=['ssc-gd-special-topics/central-armed-police-forces-and-defence'])

lesson(CP + 'capf-internal-security-challenges-lwe-north-east-terrorism-cyber-and-borders', 'Dangers Inside the Country',
 hub('Five dangers', 'Inside', [('🌳', 'Left extremism', 'Left wing extremism, in the forest belt.'), ('🏞️', 'North-East groups', 'Armed groups in the north east.'), ('💣', 'Terrorism', 'Terrorism, often helped from outside.'), ('💻', 'Cyber attacks', 'Attacks on computers.'), ('🚧', 'Open borders', 'And smuggling over the border.')]),
 raw('Two hands against Naxalism', ['One hand is security: police, camps and roads.', 'The other hand is development: schools, phones and jobs. It needs both.'],
  [(0, em(90, 60, '🛡️', 56) + tx(90, 116, 'security', 15, BL)), (1, em(270, 60, '🏫', 56) + tx(270, 116, 'development', 15, GR) + tx(180, 62, '+', 34, INK) + tx(180, 146, 'both together', 14, INK))], 164),
 cards('Words', [('1967', 'Naxalbari', 'West Bengal: where it began', 'It began at Naxalbari in 1967.'), ('📜', 'UAPA', 'Act of 1967 on terror', 'U A P A: the Act on terror.'), ('🕵️', 'NIA', '2008, after Mumbai', 'N I A: set up in 2008, after the Mumbai attack.'), ('🖥️', 'CERT-In', 'cyber emergency', 'CERT In: for cyber emergency.')]),
 quiz('NIA was set up after the attack on:', ['Parliament, 2001', 'Mumbai, 2008', 'Pathankot, 2016', 'Pulwama, 2019'], 1, 'The NIA Act came in December 2008.'),
 remember('Naxalbari 1967', 'Security + development', 'NIA 2008, UAPA 1967', 'CERT-In: cyber'))

lesson(CP + 'constitutional-and-legal-framework-for-india-s-internal-security', 'Law and Security',
 cards('Articles', [('33', 'Limit rights of forces', '', 'Article 33: Parliament can limit the rights of the forces.'), ('352', 'National Emergency', 'war, attack, armed rebellion', 'Article 352: National Emergency.'), ('355', 'Union must protect states', '', 'Article 355: the Union must protect the states.'), ('356', "President's Rule", '', "Article 356: President's Rule.")]),
 versus('Whose work is it?', ('🏛️', 'State List'), ('🇮🇳', 'Union List'), [('police, public order', 'defence, central forces', 'Police and public order are with the states. Defence and central forces are with the Union.')]),
 cards('Acts', [('🏞️', 'AFSPA, 1958', 'powers in disturbed areas', 'A F S P A, 1958: powers in disturbed areas.'), ('📜', 'UAPA, 1967', 'terror', 'U A P A, 1967: on terror.'), ('🔒', 'NSA, 1980', 'detention before a crime', 'N S A, 1980: detention before a crime.'), ('🕵️', 'NIA Act, 2008', '', 'N I A Act, 2008.')]),
 quiz('“Public order” and “police” are in the:', ['Union List', 'State List', 'Concurrent List', 'None'], 1, 'Central forces come to help the state.'),
 remember('Article 355: duty to protect states', 'Police: State List', 'AFSPA 1958: disturbed areas', 'Article 33: rights of forces'))

lesson(CP + 'human-rights-framework-udhr-phra-1993-nhrc-and-arrest-safeguards', 'Human Rights',
 timeline('Steps', [('1948', 'UDHR', '10 December; 30 articles', '1948: the Universal Declaration, with 30 articles.'), ('1966', 'Two covenants', 'civil; economic', '1966: two covenants, civil and economic.'), ('1993', 'NHRC', 'India', '1993: India sets up the N H R C.')]),
 cards('When someone is arrested', [('❓', 'Tell him why', 'Article 22', 'Tell him why.'), ('⚖️', 'A lawyer', 'he may choose', 'He may have a lawyer of his choice.'), ('📞', 'Tell the family', 'D. K. Basu case', 'Tell the family. The Basu case said so.'), ('⏰', '24 hours', 'before a magistrate', 'Bring him before a magistrate in 24 hours.')]),
 cards('NHRC', [('👩‍⚖️', 'Chair', 'a retired CJI or Supreme Court judge', 'The chair is a retired Chief Justice or judge of the Supreme Court.'), ('📨', 'It can', 'ask, visit jails, advise', 'It can ask, visit jails, and advise.'), ('🚫', 'It cannot', 'punish', 'It cannot punish.')]),
 cards('An Indian in the UDHR', [('👩', 'Hansa Mehta', '“all men” → “all human beings”', 'Hansa Mehta changed all men to all human beings.')], cols=1),
 quiz('An arrested person must be produced before a magistrate within:', ['12 hours', '24 hours', '48 hours', '7 days'], 1, 'Article 22 of the Constitution.'),
 remember('Human Rights Day: 10 December', 'UDHR: 30 articles', 'NHRC: 1993; advises', 'D. K. Basu: arrest rules'))

lesson(CP + 'india-and-international-security-peacekeeping-nuclear-doctrine-and-arms-control', 'India and World Security',
 cards('Blue helmets', [('🪖', 'UN peacekeeping', 'India is a top sender', 'India is one of the top senders of U N peacekeepers.'), ('1950s', 'Korea, Gaza', 'first missions', 'It began in the 1950s, in Korea and Gaza.'), ('👩', 'Liberia, 2007', 'first all-women police unit', 'In 2007 India sent the first all women police unit, to Liberia.')]),
 cards('Nuclear doctrine, 2003', [('🚫', 'No first use', '', 'No first use.'), ('🛡️', 'Credible minimum deterrent', 'just enough', 'Keep just enough.'), ('💥', 'Massive reply', 'if attacked', 'If attacked, a massive reply.'), ('👨‍💼', 'Only civil leaders decide', 'Nuclear Command Authority', 'Only civil leaders can order it.')]),
 versus('In or out?', ('✅', 'India is in'), ('❌', 'India is not in'), [('MTCR 2016', 'NPT', 'India is in M T C R since 2016. It has not signed the N P T.'), ('Wassenaar 2017', 'CTBT', 'It is in Wassenaar since 2017. It has not signed the C T B T.'), ('Australia Group 2018', 'NSG', 'It is in the Australia Group since 2018. It is not in the N S G.')]),
 quiz('Which club does India NOT belong to?', ['MTCR', 'Wassenaar', 'Australia Group', 'NSG'], 3, 'India applied in 2016.'),
 remember('No first use', 'MTCR 2016, Wassenaar 2017, Australia 2018', 'Not in NPT, CTBT, NSG', 'Liberia 2007: women’s unit'))

# ------------------------------------------------ TEACHING, OTHER
lesson(EV + 'evs-content-family-and-friends-relationships-work-and-play-animals-plants', 'EVS: Family, Animals, Plants',
 cards('Senses of animals', [('🐕', 'Dog', 'smell', 'A dog knows by smell.'), ('🐜', 'Ant', 'follows a smell trail', 'Ants follow a trail of smell.'), ('🦅', 'Eagle', 'sees four times farther', 'An eagle sees about four times as far as we do.'), ('🐍', 'Snake', 'feels shaking of the ground', 'A snake feels the ground shake.'), ('🦋', 'Silkworm moth', 'smells its mate from far', 'A silk moth finds its mate by smell, from kilometres away.')]),
 cards('Birds: beak and food', [('🦜', 'Parrot', 'curved: cracks nuts', 'Parrot: a curved beak to crack nuts.'), ('🦆', 'Duck', 'flat: filters mud', 'Duck: a flat beak to filter mud.'), ('🦅', 'Eagle', 'hooked: tears meat', 'Eagle: a hooked beak to tear meat.'), ('🐦', 'Hummingbird', 'long: sucks nectar', 'Hummingbird: a long beak for nectar.')]),
 cards('Plants', [('🪤', 'Pitcher plant', 'eats insects: Meghalaya', 'The pitcher plant eats insects. It grows in Meghalaya.'), ('🌵', 'Khejri', 'desert: needs little water', 'Khejri grows in the desert with little water.'), ('🥥', 'Coconut', 'seed travels by water', 'The coconut seed travels by water.'), ('🌾', 'Burdock', 'sticks to fur: idea of Velcro', 'Burdock seeds stick to fur. This gave the idea of Velcro.')]),
 cards('Family', [('👨‍👩‍👦', 'Nuclear', '', 'Nuclear family: parents and children.'), ('👨‍👩‍👧‍👦', 'Joint', 'grandparents, uncles too', 'Joint family: grandparents and uncles too.'), ('🚚', 'Why families change', 'birth, marriage, new job', 'Families change by birth, marriage or a new job.')]),
 quiz('The idea of Velcro came from the seeds of:', ['coconut', 'burdock', 'cotton', 'khejri'], 1, 'George de Mestral saw them on his dog in 1948.'),
 remember('Dog: smell. Eagle: sight', 'Beak shape tells the food', 'Pitcher plant: Meghalaya', 'Burdock → Velcro'))

lesson(EV + 'evs-content-food-shelter-water-travel-and-things-we-make-and-do', 'EVS: Food, House, Water',
 cards('Houses fit the weather', [('🧊', 'Igloo', 'snow: air inside keeps warm', 'Igloo, of snow. The air inside keeps it warm.'), ('🎋', 'Assam', 'bamboo, on poles: flood', 'Assam: bamboo, on poles, for the flood.'), ('🏜️', 'Rajasthan', 'thick mud walls: heat', 'Rajasthan: thick mud walls, for the heat.'), ('🏔️', 'Ladakh', 'stone, flat roof', 'Ladakh: stone, with a flat roof to dry food.'), ('🛶', 'Kashmir', 'houseboat, donga', 'Kashmir: houseboat and donga.')]),
 cards('How we save food', [('☀️', 'Dry', 'papad, chips', 'Dry it: papad.'), ('🧂', 'Salt, oil', 'pickle', 'Salt and oil: pickle.'), ('🍯', 'Sugar', 'jam', 'Sugar: jam.'), ('❄️', 'Cold', 'fridge', 'Cold: the fridge.')]),
 raw('Float or sink?', ['Oil floats on water, as it is lighter.', 'A nail sinks. But a big ship floats, as it pushes away much water.', 'In very salty water, as the Dead Sea, even you float.'],
  [(0, R(20, 70, 90, 90, mix(BL, .5), 6) + R(20, 60, 90, 20, YE, 6) + tx(65, 180, 'oil on water', 12.5)), (1, R(132, 70, 100, 90, mix(BL, .5), 6) + em(196, 62, '🚢', 34) + L(156, 146, 172, 156, INK, 4) + tx(182, 180, 'nail and ship', 12.5)), (2, R(254, 70, 92, 90, mix(BL, .3), 6) + em(300, 62, '🏊', 34) + tx(300, 180, 'Dead Sea', 12.5))], 198),
 cards('Two old stories', [('🔬', 'Dr Beaumont, 1822', 'saw food digest through a hole', 'Doctor Beaumont saw food digest, through a hole in the stomach of a soldier.'), ('🚶', 'Al-Biruni', 'praised the ponds of India', 'Al Biruni praised the ponds of India.')]),
 quiz('Houses on bamboo poles are common in Assam because of:', ['snow', 'flood', 'heat', 'sand'], 1, 'Water flows below, and snakes stay away.'),
 remember('House fits the weather', 'Dry, salt, sugar, cold', 'Salty water lifts more', 'Jhansi, Jaisalmer: old water works'))

lesson('ctet-mathematics-pedagogy/ctet-maths-content-paper-i-and-paper-ii-checklists', 'CTET Maths: Key Ideas',
 raw('From thing to number', ['First, real things: three apples.', 'Then a picture: three circles.', 'Last, the sign: 3. Teach in this order: concrete, picture, symbol.'],
  [(0, em(40, 60, '🍎', 30) + em(74, 60, '🍎', 30) + em(57, 92, '🍎', 30) + tx(57, 134, 'thing', 14, RD)), (1, arr(100, 76, 134, 76, INK, 3) + ''.join(C(156 + 26 * i, 76, 10, BL) for i in range(3)) + tx(182, 134, 'picture', 14, BL)), (2, arr(228, 76, 262, 76, INK, 3) + tx(300, 78, '3', 52, GR) + tx(300, 134, 'symbol', 14, GR))], 152),
 raw('Van Hiele: how children see shapes', ['Level 0: it looks like a door, so it is a rectangle.', 'Level 1: it has four right angles.', 'Level 2: a square is also a rectangle. Level 3: I can prove it.'],
  [(0, box(14, 128, 104, 40, '0: looks', BL, 14)), (1, box(126, 96, 104, 72, '1: parts', OR, 14)), (2, box(238, 60, 108, 108, '2, 3: links, proof', GR, 14))], 184),
 cards('Common mistakes tell us something', [('➕', '27 + 15 = 312', 'did not carry', '27 plus 15 is 312? The child did not carry.'), ('🔢', '0.5 < 0.25', 'reads like whole numbers', '0.5 less than 0.25? He reads it like whole numbers.'), ('½', '1/4 > 1/2', '“4 is more than 2”', 'One fourth more than half? He looks only at 4 and 2.')]),
 quiz('A child says a square is not a rectangle. His Van Hiele level is:', ['3', 'below 2', '4', '5'], 1, 'He does not yet see links between shapes.'),
 remember('Concrete → picture → symbol', 'Van Hiele: look, parts, links, proof', 'A mistake shows how a child thinks', 'Paper I: 1–5, Paper II: 6–8'))

lesson('ctet-science-social-studies-pedagogy/ctet-science-and-social-studies-content-checklists-classes-6-8', 'CTET Paper II: What to Revise',
 versus('Choose one', ('🔬', 'Maths and Science'), ('🌏', 'Social Science'), [('60 marks', '60 marks', 'You choose one. Each has 60 marks.'), ('food, materials, living things, light, electricity', 'history, geography, civics', 'Science: food, materials, living things, light and electricity. Social science: history, geography and civics.')]),
 raw('How marks are shared', ['Out of 60, about 40 are for content and 20 for teaching.', 'So learn both what to teach and how to teach.'],
  [(0, R(20, 50, 213, 44, BL, 8) + R(236, 50, 104, 44, OR, 8) + tx(126, 72, 'content 40', 16, WH) + tx(288, 72, 'teaching 20', 14, WH)), (1, tx(126, 116, 'what', 15, BL) + tx(288, 116, 'how', 15, OR))], 134),
 flow('Revise in 4 weeks', [('1️⃣', 'NCERT class 6', '', 'Week 1: the class 6 books.'), ('2️⃣', 'NCERT class 7', '', 'Week 2: class 7.'), ('3️⃣', 'NCERT class 8', '', 'Week 3: class 8.'), ('4️⃣', 'Teaching + full tests', '', 'Week 4: teaching methods and full tests.')]),
 quiz('In the 60-mark subject part, teaching questions carry about:', ['10', '20', '40', '60'], 1, 'About one-third.'),
 remember('Choose Maths–Science or Social Science', '40 content + 20 teaching', 'NCERT 6, 7, 8', 'Think of the child in each answer'))

lesson('electrical-basics-power-company-exams/power-company-basics-the-law-and-the-sector', 'Power Sector and the Law',
 flow('From plant to home', [('🏭', 'Generation company', 'makes power', 'One company makes power.'), ('🗼', 'Transmission company', 'high voltage lines', 'One carries it on high voltage lines.'), ('🏘️', 'Distribution company', 'DISCOM: sends the bill', 'One brings it home, and sends the bill.')]),
 cards('Electricity Act, 2003', [('135', 'Theft', '', 'Section 135: theft.'), ('126', 'Unauthorised use', '', 'Section 126: unauthorised use.'), ('⚖️', 'APTEL', 'appeals', 'APTEL hears appeals.')]),
 cards('Who does what?', [('🇮🇳', 'CERC', 'central regulator', 'C E R C: the central regulator.'), ('🏛️', 'SERC', 'one in each state', 'S E R C: one in each state.'), ('📐', 'CEA', 'technical adviser', 'C E A: the technical adviser.'), ('⭐', 'BEE', 'star label', 'B E E: the star label on your fridge.')]),
 raw('AT&C loss', ['100 units are sent.', '10 are lost as heat in the wires. 6 are stolen or not paid.', 'Money comes for only 84. So the loss is 16%.'],
  [(0, R(20, 40, 320, 40, YE, 6) + tx(180, 60, '100 units sent', 15, INK)), (1, R(20, 110, 268, 40, GR, 6) + R(288, 110, 32, 40, RD, 0) + R(320, 110, 20, 40, PU, 0) + tx(300, 166, 'heat, theft', 12.5, RD)), (2, tx(154, 130, '84 paid', 16, WH))], 182),
 quiz('Theft of electricity comes under section:', ['126', '135', '142', '56'], 1, 'Electricity Act, 2003.'),
 remember('Generation → transmission → distribution', 'Section 135: theft', 'BEE: stars', 'AT&C: technical + commercial loss'))

lesson('ssc-cgl-finance-economics-paper-3/cag-finance-commission-and-governance', 'CAG and Finance Commission',
 versus('Two bodies', ('🔍', 'CAG'), ('🍰', 'Finance Commission'), [('Article 148', 'Article 280', 'C A G: Article 148. Finance Commission: Article 280.'), ('checks how money was spent', 'says how tax is shared', 'One checks how money was spent. The other says how tax is shared.'), ('6 years or age 65', 'every 5 years', 'C A G has six years, or till 65. The Commission is set up every five years.')]),
 raw('Sharing the cake twice', ['First cut: the centre and all the states. This is vertical. The 15th and 16th Commissions gave 41% to the states.', 'Second cut: among the states. This is horizontal. By people, area, income gap and others.'],
  [(0, R(30, 24, 300, 44, BL, 8) + R(207, 24, 123, 44, OR, 8) + tx(118, 46, 'centre 59%', 15, WH) + tx(268, 46, 'states 41%', 15, WH) + tx(180, 84, 'vertical', 13, MU)), (1, arr(268, 72, 268, 106, OR, 3) + ''.join(R(30 + 60 * i, 112, 56, 40, mix(OR, .15 * i), 4) for i in range(5)) + tx(180, 170, 'horizontal: state by state', 13, MU))], 188),
 flow('Where does the CAG report go?', [('📄', 'CAG report', '', 'The C A G makes a report.'), ('🏛️', 'President', '', 'It goes to the President,'), ('🏛️', 'Parliament', '', 'and is laid before Parliament.'), ('👥', 'Public Accounts Committee', '', 'The Public Accounts Committee studies it.')]),
 quiz('Vertical devolution means sharing between:', ['state and state', 'centre and states', 'state and panchayat', 'banks'], 1, 'Horizontal is among the states.'),
 remember('CAG: Article 148, 6 years or 65', 'Finance Commission: Article 280', 'Vertical, horizontal', 'Report → President → Parliament → PAC'))

lesson(IS + 'structure-of-indian-society', 'Structure of Indian Society',
 flow('Four stages of life', [('📚', 'Brahmacharya', 'student', 'Brahmacharya: the student.'), ('🏠', 'Grihastha', 'family', 'Grihastha: the family.'), ('🌳', 'Vanaprastha', 'retired', 'Vanaprastha: retired.'), ('🕉️', 'Sannyasa', 'gives up all', 'Sannyasa: gives up all.')]),
 cards('Four aims of life', [('⚖️', 'Dharma', 'duty', 'Dharma: duty.'), ('💰', 'Artha', 'wealth', 'Artha: wealth.'), ('❤️', 'Kama', 'love, joy', 'Kama: love and joy.'), ('🕊️', 'Moksha', 'freedom', 'Moksha: freedom.')]),
 raw('Jajmani: work for grain', ['The barber, the potter and the smith served the farmer.', 'At harvest the farmer gave grain to each. There was little money.'],
  [(0, ''.join(em(50, 36 + 54 * i, e, 32) + arr(80, 36 + 54 * i, 220, 76 + 8 * i, OR, 2.5) for i, e in enumerate('💈🏺🔨')) + em(270, 90, '🧑‍🌾', 50)), (1, arr(236, 120, 92, 160, GR, 4) + em(320, 130, '🌾', 34) + tx(210, 164, 'grain at harvest', 14, GR))], 184),
 quiz('Work given in return for grain in a village was the:', ['ashrama system', 'jajmani system', 'ryotwari system', 'hundi system'], 1, 'The one who was served was the jajman.'),
 remember('Ashramas: student, family, retired, renouncer', 'Dharma, artha, kama, moksha', 'Ghurye: six features of caste', 'Srinivas: Sanskritisation, dominant caste'))

lesson(IS + 'family-marriage-and-kinship', 'Family, Marriage and Kinship',
 versus('One and many', ('👫', 'Monogamy'), ('👥', 'Polygamy'), [('one husband, one wife', 'more than one', 'Monogamy: one husband and one wife. Polygamy: more than one.'), ('law today', 'polygyny: many wives; polyandry: many husbands', 'Polygyny is many wives. Polyandry is many husbands.')]),
 versus('Up or down', ('⬆️', 'Anuloma'), ('⬇️', 'Pratiloma'), [('husband of higher group', 'wife of higher group', 'Anuloma: the husband is of the higher group. Pratiloma: the wife is.')]),
 cards('Where polyandry was seen', [('🏔️', 'Jaunsar', 'Uttarakhand', 'Jaunsar in Uttarakhand.'), ('🏔️', 'Kinnaur', 'Himachal', 'Kinnaur in Himachal.'), ('🐃', 'Toda', 'Nilgiri', 'The Todas of the Nilgiris.')]),
 cards('Line of descent', [('👨', 'Patrilineal', 'by father: most of India', 'Patrilineal: by the father.'), ('👩', 'Matrilineal', 'by mother: Khasi, Garo', 'Matrilineal: by the mother, as the Khasi and Garo.')]),
 quiz('One woman with many husbands is:', ['polygyny', 'polyandry', 'monogamy', 'endogamy'], 1, 'Andro means man.'),
 remember('Gyny: wives. Andry: husbands', 'Endogamy in, exogamy out', 'Anuloma: husband higher', 'Khasi, Garo: matrilineal'))

lesson(IS + 'tribes-of-india', 'Tribes of India',
 india('Some big tribes', ['Bhil in the west, and Gond in the middle.', 'Santhal, Munda and Oraon in the east.', 'Naga, Khasi and Bodo in the north east.', 'Toda in the Nilgiris, and Jarawa in the Andamans.'], pts=[(74.2, 23, 'Bhil', 0, 'l'), (80, 21.8, 'Gond', 0), (86.9, 24.2, 'Santhal', 1, 't'), (85.3, 23, 'Munda', 1, 'l'), (94.3, 26, 'Naga', 2), (91.4, 25.4, 'Khasi', 2, 'b'), (76.7, 11.4, 'Toda', 3, 'l'), (92.7, 12.3, 'Jarawa', 3, 'l')]),
 bars('Share of people, 2011', [('Scheduled Castes', 16.6, '16.6%', 'Scheduled Castes: 16.6%.'), ('Scheduled Tribes', 8.6, '8.6%', 'Scheduled Tribes: 8.6%.')]),
 cards('Protection', [('5', 'Fifth Schedule', 'tribal areas of most states', 'Fifth Schedule: tribal areas of most states.'), ('6', 'Sixth Schedule', 'Assam, Meghalaya, Tripura, Mizoram', 'Sixth Schedule: Assam, Meghalaya, Tripura and Mizoram.'), ('🏘️', 'PESA, 1996', 'power to gram sabha', 'PESA, 1996: power to the gram sabha.'), ('🌳', 'Forest Rights Act, 2006', 'right to forest land', 'Forest Rights Act, 2006.')]),
 quiz('Sixth Schedule covers tribal areas of Assam, Meghalaya, Tripura and:', ['Nagaland', 'Manipur', 'Mizoram', 'Sikkim'], 2, 'Remember AMTM.'),
 remember('ST 8.6%, SC 16.6% (2011)', '75 vulnerable groups', 'Sixth Schedule: AMTM', 'PESA 1996, FRA 2006'))

lesson(IS + 'social-issues', 'Social Issues',
 cards('Problem and law', [('👧', 'Child labour', 'Act of 1986, changed 2016', 'Child labour: the Act of 1986, changed in 2016.'), ('💍', 'Dowry', 'Act of 1961', 'Dowry: the Act of 1961.'), ('👰', 'Child marriage', 'Act of 2006', 'Child marriage: the Act of 2006.'), ('🚫', 'Untouchability', 'Article 17', 'Untouchability: Article 17.')]),
 bars('Girls per 1000 boys, age 0–6', [('1991', 945, '945', '1991: 945.'), ('2001', 927, '927', '2001: 927.'), ('2011', 919, '919', '2011: 919. It kept falling.')]),
 cards('More problems', [('😡', 'Communalism', 'faith against faith', 'Communalism.'), ('💊', 'Addiction', '', 'Addiction.'), ('🎓', 'No jobs', 'for educated youth', 'No jobs for the educated.'), ('👵', 'Old age', 'alone at home', 'Old people left alone.')]),
 quiz('Child sex ratio (0–6) in Census 2011:', ['943', '927', '919', '972'], 2, '943 is for all ages.'),
 remember('Dowry Act 1961', 'Child labour 1986 / 2016', 'Child sex ratio 919', 'Article 17'))

lesson(IS + 'welfare-laws-and-safeguards', 'Welfare Laws',
 timeline('Laws for women', [('1961', 'Dowry Prohibition', '', '1961: Dowry Prohibition.'), ('2005', 'Domestic Violence', '', '2005: Domestic Violence.'), ('2006', 'Child Marriage', '', '2006: Child Marriage.'), ('2013', 'Harassment at work', 'POSH', '2013: harassment at the work place.')]),
 timeline('Laws for others', [('1955', 'Civil Rights', 'untouchability', '1955: Protection of Civil Rights.'), ('1989', 'SC/ST Atrocities', '', '1989: Atrocities on S C and S T.'), ('2007', 'Senior Citizens', 'children must care', '2007: Senior Citizens.'), ('2012', 'POCSO', 'children', '2012: POCSO, for children.'), ('2016', 'Disabilities', '', '2016: Disabilities.'), ('2019', 'Transgender Persons', '', '2019: Transgender Persons.')]),
 cards('Three commissions', [('338', 'Scheduled Castes', '', 'Article 338: Scheduled Castes.'), ('338A', 'Scheduled Tribes', '', 'Article 338 A: Scheduled Tribes.'), ('338B', 'Backward Classes', '', 'Article 338 B: Backward Classes.')]),
 raw('Reservation', ['S C 15, S T 7.5 and O B C 27.', 'Together 49.5. The Supreme Court set a limit of 50, in the Indra Sawhney case.', 'In 2019 the 103rd Amendment added 10 for poorer people of the general group.'],
  [(0, R(20, 60, 45, 44, BL, 0) + R(65, 60, 23, 44, GR, 0) + R(88, 60, 81, 44, OR, 0) + tx(42, 82, '15', 15, WH) + tx(76, 82, '7.5', 12, WH) + tx(128, 82, '27', 15, WH) + tx(42, 120, 'SC', 12.5, BL) + tx(76, 120, 'ST', 12.5, GR) + tx(128, 120, 'OBC', 12.5, OR)), (1, L(170, 40, 170, 124, RD, 3) + tx(170, 28, '50% line', 13, RD)), (2, R(172, 60, 30, 44, PU, 0) + tx(187, 82, '10', 14, WH) + tx(196, 120, 'EWS', 12.5, PU))], 138),
 quiz('Article 338A is on the commission for:', ['Women', 'Scheduled Castes', 'Scheduled Tribes', 'Minorities'], 2, '338 SC, 338A ST, 338B OBC.'),
 remember('338 SC, 338A ST, 338B OBC', 'POCSO 2012', 'Indra Sawhney 1992: 50%', '103rd: EWS 10%'))

# ------------------------------------------------ RAILWAY / JE BASICS
RB = 'railway-basic-science-engineering/'
lesson(RB + 'levers-and-simple-machines', 'Levers and Simple Machines',
 raw('Three classes of lever', ['Class 1: the support, F, is in the middle. As a see saw or scissors.', 'Class 2: the load, L, is in the middle. As a wheelbarrow.', 'Class 3: the effort, E, is in the middle. As tongs or a fishing rod.'],
  [(i, L(30, 46 + 62 * i, 230, 46 + 62 * i, INK, 5) + poly([(f, 48 + 62 * i), (f - 10, 64 + 62 * i), (f + 10, 64 + 62 * i)], MU, MU, 1) + tx(f + 20, 60 + 62 * i, 'F', 14, MU) + R(l - 10, 26 + 62 * i, 20, 20, RD, 3) + tx(l, 36 + 62 * i, 'L', 13, WH) + (arr(e, 20 + 62 * i, e, 42 + 62 * i, GR, 4) if i == 0 else arr(e, 44 + 62 * i, e, 18 + 62 * i, GR, 4)) + tx(e + 14, 26 + 62 * i, 'E', 14, GR) + tx(300, 46 + 62 * i, t, 13, INK, True, 'middle', 104, 2)) for i, (f, l, e, t) in enumerate(((130, 44, 214, '1: scissors'), (40, 130, 214, '2: wheelbarrow'), (40, 214, 130, '3: tongs')))], 206),
 formula('Balance', 'E × effort arm = L × load arm', [('long effort arm', 'less effort', 'A long effort arm needs less effort.'), ('MA', 'load ÷ effort', 'Mechanical advantage is load divided by effort.')]),
 cards('Six simple machines', [('⚖️', 'Lever', '', 'Lever.'), ('🎡', 'Wheel and axle', '', 'Wheel and axle.'), ('🏗️', 'Pulley', '', 'Pulley.'), ('🛝', 'Inclined plane', '', 'Inclined plane.'), ('🪓', 'Wedge', '', 'Wedge.'), ('🔩', 'Screw', '', 'Screw.')]),
 board('Example', ('A load of 60 kg is 1 m from the support. Effort is 3 m away. Find the effort.', 'A load of 60 kilograms is 1 metre from the support. The effort is 3 metres away.'), [('E × 3 = 60 × 1', 'E times 3 is 60 times 1.'), ('E = 20 kg', 'So the effort is 20 kilograms.')]),
 quiz('A wheelbarrow is a lever of class:', ['1', '2', '3', 'none'], 1, 'The load is between the wheel and your hands.'),
 remember('Middle: F, L, E for class 1, 2, 3', 'MA = load ÷ effort', 'Class 3: MA less than 1', 'Efficiency is always below 100%'))

lesson(RB + 'units-measurement-mass-weight-and-density', 'Units, Mass and Density',
 cards('Seven base units', [('📏', 'Length', 'metre', 'Length: metre.'), ('⚖️', 'Mass', 'kilogram', 'Mass: kilogram.'), ('⏱️', 'Time', 'second', 'Time: second.'), ('⚡', 'Current', 'ampere', 'Current: ampere.'), ('🌡️', 'Temperature', 'kelvin', 'Temperature: kelvin.'), ('🧪', 'Amount', 'mole', 'Amount: mole.'), ('💡', 'Light', 'candela', 'Light: candela.')]),
 versus('Mass and weight', ('📦', 'Mass'), ('⬇️', 'Weight'), [('same everywhere', 'changes with g', 'Mass is the same everywhere. Weight changes with gravity.'), ('kilogram', 'newton', 'Mass is in kilograms. Weight is in newtons.'), ('60 kg on Moon too', '1/6 on Moon', 'Your mass is the same on the Moon. Your weight is one sixth.')]),
 formula('Density', 'mass ÷ volume', [('water', '1 g/cm³ = 1000 kg/m³', 'Water: 1 gram in a cubic centimetre.'), ('iron', 'about 7.8 g/cm³: sinks', 'Iron: about 7.8. It sinks.'), ('wood', 'below 1: floats', 'Most wood: below 1. It floats.')]),
 cards('Tools', [('📐', 'Vernier caliper', '0.1 mm (0.02 also)', 'Vernier caliper: to 0.1 millimetre.'), ('🔩', 'Micrometer', '0.01 mm', 'Micrometer, or screw gauge: to 0.01 millimetre.'), ('🥛', 'Lactometer', 'purity of milk', 'Lactometer: purity of milk.'), ('🧪', 'Hydrometer', 'density of a liquid', 'Hydrometer: density of a liquid.')]),
 quiz('Least count of a common screw gauge is:', ['1 mm', '0.1 mm', '0.01 mm', '1 cm'], 2, 'Pitch 0.5 or 1 mm divided by 50 or 100 parts.'),
 remember('Mass: kg. Weight: newton', 'Density = mass ÷ volume', 'Micrometer: 0.01 mm', 'Moon: weight one-sixth'))

lesson(RB + 'engineering-drawing-basics', 'Engineering Drawing',
 raw('Three views of one block', ['Look at the block from the front. You see an L. This is the front view.', 'Look from above. This is the top view.', 'Look from the side. This is the side view.'],
  [(0, poly([(20, 90), (20, 30), (50, 30), (50, 60), (100, 60), (100, 90)], mix(BL, .4), BL, 3) + tx(60, 108, 'front', 14, BL)), (1, R(140, 40, 80, 50, mix(OR, .4), 0, OR, 3) + L(170, 40, 170, 90, OR, 3) + tx(180, 108, 'top', 14, OR)), (2, R(270, 30, 50, 60, mix(GR, .4), 0, GR, 3) + L(270, 60, 320, 60, GR, 3) + tx(295, 108, 'side', 14, GR))], 124),
 raw('Lines speak', ['A thick line: an edge that you see.', 'A dashed line: an edge that is hidden.', 'Long dash and dot: the centre line.'],
  [(0, L(20, 30, 200, 30, INK, 5) + tx(280, 30, 'visible edge', 14, INK)), (1, L(20, 74, 200, 74, INK, 3, '12 8') + tx(280, 74, 'hidden edge', 14, INK)), (2, L(20, 118, 200, 118, BL, 2, '24 6 4 6') + tx(280, 118, 'centre line', 14, BL))], 140),
 versus('First or third angle?', ('1️⃣', 'First angle'), ('3️⃣', 'Third angle'), [('India (BIS)', 'USA', 'India uses first angle. America uses third angle.'), ('top view below front', 'top view above front', 'In first angle the top view is below the front view. In third angle it is above.')]),
 cards('Scale and paper', [('📏', '1 : 2', 'half size', 'Scale 1 to 2: half size.'), ('🔍', '2 : 1', 'double size', 'Scale 2 to 1: double size.'), ('📄', 'A0', '841 × 1189 mm: 1 m²', 'A 0 paper is one square metre.'), ('✏️', 'H and B', 'H hard, B soft', 'H is a hard pencil. B is soft.')]),
 quiz('A scale of 1 : 2 means the drawing is:', ['double', 'half', 'the same', 'four times'], 1, '1 unit on paper stands for 2 real units.'),
 remember('Dashed: hidden edge', 'India: first angle', '1 : 2 half, 2 : 1 double', 'A0 = 1 m²'))

lesson(RB + 'occupational-safety-health-and-environment-education', 'Safety at Work',
 cards('Colours of signs', [('🔴', 'Red', 'stop, do not', 'Red: stop, or do not.'), ('🟡', 'Yellow', 'take care', 'Yellow: take care.'), ('🔵', 'Blue', 'you must', 'Blue: you must.'), ('🟢', 'Green', 'safe way, first aid', 'Green: safe way and first aid.')]),
 cards('Fire and what kills it', [('🪵', 'A: wood, paper', 'water', 'Class A, wood: use water.'), ('🛢️', 'B: oil', 'foam', 'Class B, oil: use foam. Never water.'), ('⛽', 'C: gas', 'dry powder', 'Class C, gas: use dry powder.'), ('⚡', 'Electric', 'CO₂, not water', 'Electric fire: carbon dioxide. Never water.')]),
 cards('Wear it', [('⛑️', 'Helmet', '', 'Helmet.'), ('🥽', 'Goggles', '', 'Goggles.'), ('🧤', 'Gloves', '', 'Gloves.'), ('🥾', 'Safety boots', '', 'Safety boots.'), ('🎧', 'Ear plugs', 'above 85–90 dB', 'Ear plugs in loud noise.')]),
 flow('A man got a shock', [('🔌', 'Switch off first', 'do not touch him', 'Switch off first. Do not touch him.'), ('🪵', 'Or use dry wood', 'to push the wire away', 'If you cannot, push the wire away with dry wood.'), ('📞', 'Call 112', '', 'Call 1 1 2.'), ('❤️', 'Not breathing? CPR', '', 'If he is not breathing, start C P R.')]),
 quiz('What should you never use on an oil fire?', ['Foam', 'Sand', 'Water', 'Dry powder'], 2, 'Burning oil floats on water and spreads.'),
 remember('Red stop, yellow care, blue must, green safe', 'Oil and electric fire: no water', 'Shock: switch off first', 'Reduce, reuse, recycle'))

# ------------------------------------------------ MATHS LEFT OVER
lesson('nda-algebra/number-systems-binary-and-decimal', 'Binary Numbers',
 raw('Bulbs: on is 1, off is 0', ['Four bulbs stand for 8, 4, 2 and 1.', 'On, off, on, on is 1 0 1 1.', 'Add the ones that are on: 8 plus 2 plus 1 is 11.'],
  [(0, ''.join(tx(50 + 86 * i, 20, v, 18, MU) for i, v in enumerate((8, 4, 2, 1)))), (1, ''.join(C(50 + 86 * i, 74, 26, YE if v else LINE, INK, 2) + tx(50 + 86 * i, 74, v, 22, INK) for i, v in enumerate((1, 0, 1, 1)))), (2, tx(180, 130, '8 + 2 + 1 = 11', 20, GR))], 152),
 raw('Decimal to binary: keep dividing by 2', ['13 by 2: 6, and 1 is left.', '6 by 2: 3, and 0 is left.', '3 by 2: 1, and 1 is left. 1 by 2: 0, and 1 is left.', 'Read from the bottom up: 1 1 0 1.'],
  [(0, tx(120, 24, '13 ÷ 2 = 6', 17) + tx(240, 24, '1', 19, RD)), (1, tx(120, 58, '6 ÷ 2 = 3', 17) + tx(240, 58, '0', 19, RD)), (2, tx(120, 92, '3 ÷ 2 = 1', 17) + tx(240, 92, '1', 19, RD) + tx(120, 126, '1 ÷ 2 = 0', 17) + tx(240, 126, '1', 19, RD)), (3, arr(276, 130, 276, 20, GR, 4) + tx(180, 164, '13 = 1101', 20, GR))], 184),
 cards('Adding', [('0+0', '0', '', '0 plus 0 is 0.'), ('0+1', '1', '', '0 plus 1 is 1.'), ('1+1', '10', 'write 0, carry 1', '1 plus 1 is 1 0. Write 0, carry 1.'), ('1+1+1', '11', 'write 1, carry 1', 'Three ones: 1 1. Write 1, carry 1.')]),
 quiz('Binary 1010 in decimal is:', ['8', '10', '12', '5'], 1, '8 + 2 = 10.'),
 remember('Places: 8, 4, 2, 1', 'Divide by 2, read upwards', '1 + 1 = 10', 'Last digit 1: odd number'))

lesson('nda-matrices-trigonometry/properties-of-triangles', 'Properties of Triangles',
 raw('Sine rule', ['Name each side by the angle in front of it.', 'Side divided by the sine of its angle is the same for all three. It is 2R.'],
  [(0, poly([(60, 150), (300, 150), (220, 30)], mix(BL, .85), BL, 3) + tx(48, 158, 'B', 16) + tx(314, 158, 'C', 16) + tx(220, 16, 'A', 16) + tx(180, 168, 'a', 17, RD) + tx(272, 86, 'b', 17, RD) + tx(128, 82, 'c', 17, RD)), (1, tx(180, 200, 'a/sin A = b/sin B = c/sin C = 2R', 16, INK))], 218),
 formula('Cosine rule', 'cos A = (b² + c² − a²) ÷ 2bc', [('use it when', 'three sides are known', 'Use it when three sides are known,'), ('or', 'two sides and the angle between', 'or two sides and the angle between them.'), ('A = 90°', 'a² = b² + c²', 'If A is 90 degrees, it becomes Pythagoras.')]),
 cards('Area: three ways', [('½bh', 'base and height', '', 'Half base into height.'), ('½bc sin A', 'two sides, angle', '', 'Half b c sine A.'), ('Heron', '√s(s−a)(s−b)(s−c)', '', 'Heron: with three sides.')]),
 cards('Two circles', [('⭕', 'Outside: R', 'abc ÷ 4Δ', 'The outer radius is a b c by 4 times the area.'), ('🔵', 'Inside: r', 'Δ ÷ s', 'The inner radius is area by s.')]),
 board('Example: sides 3, 4, 5', ('Find R and r.', 'The sides are 3, 4 and 5. Find both radii.'), [('Δ = 6, s = 6', 'Area is 6, and s is 6.'), ('r = 6 ÷ 6 = 1', 'r is 1.'), ('R = 60 ÷ 24 = 2.5', 'R is 2.5, half of the longest side.')]),
 quiz('In a triangle with sides 6, 8, 10 the circumradius is:', ['4', '5', '6', '10'], 1, 'Right triangle: half the hypotenuse.'),
 remember('a/sin A = 2R', 'cos A = (b² + c² − a²)/2bc', 'R = abc/4Δ, r = Δ/s', 'Right triangle: R = half hypotenuse'))

lesson('nda-coordinate-geometry-vectors/three-dimensional-geometry', 'Three-Dimensional Geometry',
 raw('A room corner', ['The corner of a room gives three axes: x, y and z.', 'To reach the lamp, go 3 along x, 2 along y and 4 up z.', 'So its address is 3, 2, 4.'],
  [(0, arr(130, 140, 290, 140, BL, 3) + arr(130, 140, 60, 196, GR, 3) + arr(130, 140, 130, 20, RD, 3) + tx(304, 140, 'x', 17, BL) + tx(50, 204, 'y', 17, GR) + tx(130, 10, 'z', 17, RD)), (1, L(130, 140, 220, 140, OR, 4) + L(220, 140, 184, 169, OR, 4) + arr(184, 169, 184, 72, OR, 4)), (2, em(184, 54, '💡', 28) + tx(246, 56, '(3, 2, 4)', 17, INK))], 216),
 formula('Distance', '√(Δx² + Δy² + Δz²)', [('to (1,2,2)', '√(1 + 4 + 4) = 3', 'From the origin to 1, 2, 2: root of 9. That is 3.')], 'It is Pythagoras, used twice.'),
 formula('Direction cosines', 'l² + m² + n² = 1', [('l, m, n', 'cosines of angles with the axes', 'l, m and n are cosines of the angles with the axes.'), ('ratios 1, 2, 2', '1/3, 2/3, 2/3', 'For ratios 1, 2, 2, divide by 3.')]),
 cards('Plane', [('📄', 'ax + by + cz = d', 'a, b, c: the normal', 'A plane: a x plus b y plus c z is d. a, b, c show the normal.'), ('📏', 'Distance of a point', '|ax₁ + by₁ + cz₁ − d| ÷ √(a² + b² + c²)', 'Put the point in, and divide by the root.'), ('⟂', 'Two planes at right angles', 'a₁a₂ + b₁b₂ + c₁c₂ = 0', 'At right angles, the products add to zero.')], cols=1),
 quiz('Distance of (2, 3, 6) from the origin:', ['5', '7', '9', '11'], 1, '√(4 + 9 + 36) = √49.'),
 remember('Distance: Pythagoras twice', 'l² + m² + n² = 1', 'Normal of plane: (a, b, c)', 'Perpendicular: products add to 0'))

lesson('nda-calculus/integration', 'Integration',
 raw('Area by thin strips', ['We want the area under the curve.', 'Cut it into thin strips. Add them all.', 'Make the strips thinner and thinner. The sum becomes the exact area.'],
  [(0, L(30, 160, 340, 160, INK, 2) + L(30, 160, 30, 20, INK, 2) + P('M40 140Q140 120 200 70T330 36', BL, 4)), (1, ''.join(R(60 + 44 * i, 160 - h, 40, h, mix(OR, .3), 0, OR, 1.5) for i, h in enumerate((26, 42, 70, 98, 112)))), (2, tx(180, 186, '∫ f(x) dx', 20, GR))], 206),
 cards('Reverse of differentiation', [('xⁿ', 'xⁿ⁺¹ ÷ (n+1)', '', 'x to the n gives x to the n plus 1, by n plus 1.'), ('1/x', 'log |x|', '', '1 by x gives log x.'), ('eˣ', 'eˣ', '', 'e to the x stays the same.'), ('cos x', 'sin x', '', 'Cos gives sine.'), ('sin x', '−cos x', '', 'Sine gives minus cos.'), ('sec² x', 'tan x', '', 'Sec square gives tan.')]),
 board('By substitution', ('∫ 2x (x² + 1)³ dx', 'Integrate 2 x, times x square plus 1, to the power 3.'), [('t = x² + 1, dt = 2x dx', 'Take t as x square plus 1. Then d t is 2 x d x.'), ('∫ t³ dt = t⁴/4', 'It becomes t cube. The answer is t to the 4 by 4.'), ('(x² + 1)⁴/4 + C', 'Put x back. Add C.')]),
 formula('By parts', '∫ u dv = uv − ∫ v du', [('ILATE', 'choose u in this order', 'Choose u by the word ILATE.'), ('I L A T E', 'inverse, log, algebra, trig, exponential', 'Inverse, log, algebra, trigonometry, exponential.')]),
 quiz('∫ 3x² dx =', ['6x + C', 'x³ + C', '3x³ + C', 'x² + C'], 1, 'Differentiate x³ to check.'),
 remember('Reverse of differentiation', 'Do not forget + C', 'Substitute the inside part', 'By parts: ILATE'))

lesson('nda-statistics-probability/measures-of-dispersion-correlation-and-regression', 'Spread and Correlation',
 raw('Same average, different spread', ['Ravi scored 48, 50 and 52. Average 50.', 'Sita scored 20, 50 and 80. Average also 50.', 'Ravi is steady. Sita is not. Spread shows this.'],
  [(0, L(30, 50, 330, 50, LINE, 6) + ''.join(C(30 + 3 * v, 50, 8, BL) for v in (46, 50, 54)) + tx(180, 24, 'Ravi', 14, BL)), (1, L(30, 124, 330, 124, LINE, 6) + ''.join(C(30 + 3 * v, 124, 8, OR) for v in (20, 50, 80)) + tx(180, 98, 'Sita', 14, OR)), (2, tx(180, 158, 'small spread: steady', 15, GR))], 176),
 board('Standard deviation of 2, 4, 6', ('Mean = 4', 'Take 2, 4 and 6. The mean is 4.'), [('gaps: −2, 0, 2', 'The gaps from the mean are minus 2, 0 and 2.'), ('squares: 4 + 0 + 4 = 8', 'Square and add: 8.'), ('variance = 8 ÷ 3 = 2.67', 'Divide by 3: 2.67. This is the variance.'), ('SD = √2.67 = 1.63', 'Its root is the standard deviation: 1.63.')]),
 raw('Correlation r', ['Plus: both go up together. As height and weight.', 'Minus: one goes up, the other goes down. As price and demand.', 'Zero: no link.'],
  [(k, R(14 + 116 * k, 20, 100, 100, WH, 6, LINE, 2) + ''.join(C(14 + 116 * k + a, 20 + b, 5, c) for a, b in p) + tx(64 + 116 * k, 138, t, 14, c)) for k, (c, t, p) in enumerate(((GR, 'near +1', [(14, 86), (30, 72), (44, 62), (60, 44), (74, 32), (88, 14)]), (RD, 'near −1', [(14, 14), (30, 30), (44, 40), (60, 58), (74, 70), (88, 88)]), (MU, 'near 0', [(20, 30), (34, 76), (50, 20), (58, 60), (76, 84), (84, 36)])))], 158),
 formula('Coefficient of variation', 'SD ÷ mean × 100', [('smaller CV', 'more steady', 'The smaller it is, the more steady the data.')]),
 quiz('If every value is increased by 5, the standard deviation:', ['rises by 5', 'falls by 5', 'stays the same', 'becomes 5 times'], 2, 'The gaps do not change.'),
 remember('Variance = SD²', 'Add a number: SD same', 'Multiply by k: SD × k', 'r lies between −1 and +1'), also=['ssc-cgl-statistics-paper-2/measures-of-dispersion', 'ssc-cgl-statistics-paper-2/correlation-and-regression'])

ST = 'ssc-cgl-statistics-paper-2/'
lesson(ST + 'collection-classification-and-presentation-of-data', 'Collect and Show Data',
 versus('Two kinds of data', ('🖐️', 'Primary'), ('📚', 'Secondary'), [('you collect it', 'someone else did', 'Primary data: you collect it. Secondary: someone else did.'), ('census worker at your door', 'you read the census book', 'The census worker collects primary data. You read it as secondary.')]),
 cards('Pick the right picture', [('📊', 'Bar', 'compare things', 'Bars: to compare things.'), ('🥧', 'Pie', 'parts of a whole', 'Pie: parts of a whole.'), ('📈', 'Line', 'change with time', 'Line: change with time.'), ('▮', 'Histogram', 'classes, no gaps', 'Histogram: for classes, with no gaps.')]),
 raw('Ogives cross at the median', ['The less than curve goes up.', 'The more than curve comes down.', 'They cross at the median.'],
  [(0, L(30, 170, 340, 170, INK, 2) + L(30, 170, 30, 16, INK, 2) + P('M40 164C120 156 150 40 320 30', BL, 4) + tx(292, 50, 'less than', 13, BL)), (1, P('M40 30C140 40 180 156 320 164', OR, 4) + tx(290, 142, 'more than', 13, OR)), (2, C(158, 96, 7, RD) + L(158, 96, 158, 170, RD, 2, '5 5') + tx(158, 186, 'median', 14, RD))], 202),
 quiz('To show the parts of a family budget, the best is a:', ['histogram', 'pie chart', 'ogive', 'line graph'], 1, 'It shows shares of one whole.'),
 remember('Primary: first hand', 'Histogram: no gaps', 'Ogives cross at the median', 'Histogram gives the mode'))

lesson(ST + 'moments-skewness-and-kurtosis', 'Skewness and Kurtosis',
 raw('Which side is the tail?', ['Tail to the right: positive. The mean is the biggest.', 'No tail: symmetric. Mean, median and mode are the same.', 'Tail to the left: negative. The mean is the smallest.'],
  [(0, P('M8 120C20 120 20 40 34 40S62 112 114 118', OR, 4) + tx(60, 142, 'positive', 13, OR)), (1, P('M128 120C150 120 158 40 180 40S210 120 232 120', GR, 4) + tx(180, 142, 'zero', 13, GR)), (2, P('M246 118C298 112 312 40 326 40S340 120 352 120', PU, 4) + tx(300, 142, 'negative', 13, PU))], 160),
 formula('Pearson', '3(mean − median) ÷ SD', [('+', 'tail right', 'Plus: the tail is on the right.'), ('−', 'tail left', 'Minus: the tail is on the left.')]),
 raw('Kurtosis: how sharp is the top?', ['Leptokurtic: a sharp top. Beta 2 is more than 3.', 'Mesokurtic: the normal curve. Beta 2 is 3.', 'Platykurtic: a flat top. Beta 2 is less than 3.'],
  [(0, P('M40 150C150 150 162 14 180 14S210 150 320 150', RD, 4) + tx(236, 26, 'sharp: > 3', 13, RD)), (1, P('M30 150C130 150 140 54 180 54S230 150 330 150', GR, 4) + tx(276, 70, 'normal: 3', 13, GR)), (2, P('M20 150C80 150 90 94 180 94S280 150 340 150', BL, 4) + tx(80, 84, 'flat: < 3', 13, BL))], 166),
 quiz('If mean > median > mode, the curve is:', ['symmetric', 'positively skewed', 'negatively skewed', 'flat'], 1, 'A few big values pull the mean to the right.'),
 remember('Mean runs to the tail', 'μ₂ = variance, μ₃: skewness', 'β₂ = 3: normal', 'Lepto thin, platy flat'))

lesson(ST + 'sampling-theory-and-statistical-inference', 'Sampling and Testing',
 raw('Taste one spoon', ['The whole pot is the population.', 'One spoon is the sample. If you stir well, one spoon tells about all.', 'Stirring means to choose at random.'],
  [(0, em(110, 80, '🍲', 80) + tx(110, 146, 'population', 14, BL)), (1, arr(160, 70, 226, 70, INK, 3) + em(262, 74, '🥄', 44) + tx(262, 146, 'sample', 14, OR)), (2, tx(180, 172, 'stir = choose at random', 14, GR))], 190),
 cards('Ways to choose', [('🎲', 'Simple random', 'draw lots', 'Simple random: draw lots.'), ('🪜', 'Stratified', 'some from each group', 'Stratified: some from each group.'), ('🔢', 'Systematic', 'every 10th', 'Systematic: every tenth.'), ('🏘️', 'Cluster', 'choose some villages', 'Cluster: choose some villages, and take all in them.')]),
 versus('Two mistakes', ('1️⃣', 'Type I'), ('2️⃣', 'Type II'), [('reject a true H₀', 'accept a false H₀', 'Type 1: we reject what is true. Type 2: we accept what is false.'), ('jail an innocent man', 'free a thief', 'Type 1 is to jail an innocent man. Type 2 is to free a thief.')]),
 cards('Which test?', [('Z', 'large sample', '30 or more', 'Z test: large samples.'), ('t', 'small sample', 'SD not known', 't test: small samples.'), ('χ²', 'counts', 'are two things linked?', 'Chi square: for counts.'), ('F', 'two variances', 'ANOVA', 'F test: two variances.')]),
 quiz('Rejecting a true null hypothesis is a:', ['Type I error', 'Type II error', 'standard error', 'sampling error'], 0, 'Its chance is α, the level of significance.'),
 remember('SE of mean = σ ÷ √n', 'Stratified: from each group', 'Type I: innocent in jail', 'Small sample: t test'))

lesson(ST + 'analysis-of-variance-and-time-series', 'ANOVA and Time Series',
 raw('Four parts of a time series', ['Trend: the long road, up or down.', 'Seasonal: it comes back every year. As ice cream in summer.', 'Cyclical: good and bad years of business.', 'Irregular: a flood or a strike. No one can tell it.'],
  [(i, P(d, c, 4) + tx(284, 30 + 44 * i, t, 13, c)) for i, (d, c, t) in enumerate((('M20 44L200 16', BL, 'trend'), ('M20 74Q35 52 50 74T80 74T110 74T140 74T170 74T200 74', OR, 'seasonal'), ('M20 118Q65 86 110 118T200 118', GR, 'cyclical'), ('M20 162L60 160L74 136L88 172L104 160L200 162', RD, 'irregular'))) ], 190),
 board('3-year moving average', ('Sales: 10, 14, 12, 16', 'The sales are 10, 14, 12 and 16.'), [('(10 + 14 + 12) ÷ 3 = 12', 'The first three: 12.'), ('(14 + 12 + 16) ÷ 3 = 14', 'Move one step: 14. The line becomes smooth.')]),
 raw('ANOVA: are three groups different?', ['Three classes with three teachers. Marks differ inside a class, and between classes.', 'If the gap between classes is much bigger than the gap inside, the teachers matter. F is between, divided by within.'],
  [(0, ''.join(R(20 + 112 * k, 20, 96, 100, mix(c, .85), 8, c, 2) + ''.join(C(40 + 112 * k + 14 * j, b, 5, c) for j, b in enumerate(v)) for k, (c, v) in enumerate(((BL, (90, 100, 94, 104, 96)), (OR, (66, 74, 60, 70, 68)), (GR, (34, 44, 38, 50, 40)))))), (1, tx(180, 146, 'F = between ÷ within', 18, INK))], 166),
 quiz('Sale of umbrellas each July is an example of:', ['trend', 'seasonal change', 'cyclical change', 'irregular change'], 1, 'It repeats within a year.'),
 remember('Trend, seasonal, cyclical, irregular', 'Moving average smooths', 'F = between ÷ within', 'ANOVA: compare 3 or more means'))

lesson(ST + 'index-numbers', 'Index Numbers',
 raw('A basket of goods', ['In 2020 the basket cost 500 rupees. Call it 100.', 'Now the same basket costs 650.', '650 by 500 into 100 is 130. Prices rose by 30%.'],
  [(0, em(70, 60, '🧺', 50) + tx(70, 106, '₹500 = 100', 15, BL)), (1, arr(110, 60, 196, 60, INK, 3) + em(240, 60, '🧺', 50) + tx(240, 106, '₹650', 15, OR)), (2, tx(180, 142, '650 ÷ 500 × 100 = 130', 18, RD))], 162),
 cards('Whose quantity?', [('L', 'Laspeyres', 'old quantity: base year', 'Laspeyres: old quantity. L comes before P, and old before new.'), ('P', 'Paasche', 'new quantity: current year', 'Paasche: new quantity.'), ('F', 'Fisher', '√(L × P): ideal', 'Fisher: the root of L into P. It is called ideal.')]),
 cards('Two tests', [('⏪', 'Time reversal', 'P₀₁ × P₁₀ = 1', 'Time reversal: forward into backward is 1.'), ('🔁', 'Factor reversal', 'price × quantity = value', 'Factor reversal: price index into quantity index is value.'), ('🏆', 'Fisher passes both', '', 'Fisher passes both.')]),
 quiz('Which index is called “ideal”?', ['Laspeyres', 'Paasche', 'Fisher', 'Simple'], 2, 'It passes both tests.'),
 remember('Base year = 100', 'Laspeyres: base quantity', 'Paasche: current quantity', 'Fisher = √(L × P)'))
