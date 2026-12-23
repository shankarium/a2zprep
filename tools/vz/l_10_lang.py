from kit import *
EN, E2, HI, HS, SK = 'english-language/', 'english-in-depth-synonyms-one-word-substitution-idioms/', 'general-hindi/', 'hindi-ras-chhand-alankar-sahitya/', 'sanskrit-ctet-uptet-reet/'

# ------------------------------------------------ ENGLISH
lesson(EN + 'parts-of-speech', 'Parts of Speech',
 cards('Eight jobs for words', [('🧒', 'Noun', 'a name: boy, Delhi', 'A noun is a name. Boy, Delhi.'), ('👉', 'Pronoun', 'in place of a noun: he', 'A pronoun stands in place of a noun. He, she, it.'), ('🏃', 'Verb', 'an action: run, is', 'A verb is an action or a state. Run, is.'), ('🎨', 'Adjective', 'tells about a noun: red', 'An adjective tells about a noun. A red pen.'), ('⚡', 'Adverb', 'tells about a verb: fast', 'An adverb tells about a verb. He runs fast.'), ('📍', 'Preposition', 'shows place: in, on', 'A preposition shows place or time. In, on, at.'), ('🔗', 'Conjunction', 'joins: and, but', 'A conjunction joins. And, but.'), ('😮', 'Interjection', 'a feeling: oh! wow!', 'An interjection shows a feeling. Oh! Wow!')]),
 raw('Same word, different job', ['Fast can be an adjective: a fast car. It tells about the car.', 'Fast can be an adverb: he runs fast. It tells about the running.', 'Fast can be a noun: she kept a fast. So look at the job, not the word.'],
  [(0, R(16, 12, 328, 44, mix(BL, .85), 10) + tx(32, 34, 'a fast car', 17, INK, True, 'start') + tx(330, 34, 'adjective', 15, BL, True, 'end')), (1, R(16, 64, 328, 44, mix(OR, .85), 10) + tx(32, 86, 'he runs fast', 17, INK, True, 'start') + tx(330, 86, 'adverb', 15, OR, True, 'end')), (2, R(16, 116, 328, 44, mix(GR, .85), 10) + tx(32, 138, 'she kept a fast', 17, INK, True, 'start') + tx(330, 138, 'noun', 15, GR, True, 'end'))], 172),
 quiz('In “She sings sweetly”, sweetly is:', ['an adjective', 'an adverb', 'a noun', 'a verb'], 1, 'It tells how she sings.'),
 remember('Look at the job, not the word', 'Adjective → noun', 'Adverb → verb, adjective or adverb'))

lesson(EN + 'nouns-and-their-number', 'Nouns and Number',
 versus('Can you count it?', ('🍎', 'You can'), ('💧', 'You cannot'), [('one apple, two apples', 'water, furniture, advice', 'You can count apples. You cannot count water, furniture or advice.'), ('many apples', 'much water', 'Many apples, but much water.'), ('an apple', 'a piece of advice', 'An apple, but a piece of advice.')], ca=GR, cb=BL),
 cards('One and many', [('🦶', 'foot', 'feet', 'Foot, feet.'), ('👶', 'child', 'children', 'Child, children.'), ('🐑', 'sheep', 'sheep', 'Sheep, sheep. No change.'), ('📏', 'criterion', 'criteria', 'Criterion, criteria.')]),
 cards('The four traps', [('📰', 'news, maths', 'look plural, take “is”', 'News and mathematics look plural, but take is.'), ('✂️', 'scissors, trousers', 'take “are”', 'Scissors and trousers take are.'), ('👮', 'police, cattle', 'take “are”', 'Police and cattle take are.'), ('🪑', 'furniture, luggage', 'never add s', 'Furniture and luggage never take an s.')]),
 quiz('Which is correct?', ['The news are good.', 'The news is good.', 'The newses are good.', 'A news are good.'], 1, 'News is singular.'),
 remember('Never: advices, informations, furnitures', 'The police are…', 'a five-rupee note, not rupees'))

lesson(EN + 'pronouns', 'Pronouns',
 flow('Which form?', [('🏃', 'Doing the work', 'I, he, she, we, they', 'If the person does the work: I, he, she, we, they.'), ('🎯', 'Getting the work', 'me, him, her, us, them', 'If the work falls on the person: me, him, her, us, them.'), ('📍', 'After in, to, between', 'me, him, her: between you and me', 'After a preposition, the same: between you and me.'), ('🎒', 'Owning', 'my book, the book is mine', 'For owning: my book, or the book is mine.')], arrows=False),
 raw('Who or whom?', ['Put he or him in the answer.', 'Who came? He came. So, who.', 'Whom did you meet? I met him. So, whom. Both him and whom end in m.'],
  [(0, tx(180, 22, 'answer with he / him', 15, MU)), (1, R(16, 42, 328, 46, mix(BL, .85), 10) + tx(180, 65, 'Who came?  →  He came.', 17, BL)), (2, R(16, 98, 328, 46, mix(OR, .85), 10) + tx(180, 121, 'Whom did you meet?  →  I met him.', 15.5, OR))], 158),
 cards('Who, which, that', [('🧑', 'who', 'people', 'Who is for people.'), ('📱', 'which', 'things, animals', 'Which is for things and animals.'), ('🏆', 'that', 'after best, only, all', 'That comes after best, only and all.')], cols=3),
 quiz('Choose: “This is between you and ____.”', ['I', 'me', 'mine', 'myself'], 1, 'After between, use me.'),
 remember('between you and me', 'who = he, whom = him', 'Polite order: you, he and I', 'its = owning, it’s = it is'))

lesson(EN + 'adjectives-and-adverbs', 'Adjectives and Adverbs',
 bars('Tall, taller, tallest', [('Ravi', 5, 'tall', 'Ravi is tall. One person.', ), ('Anu', 6.5, 'taller', 'Anu is taller than Ravi. Two people.'), ('Joy', 8, 'tallest', 'Joy is the tallest of all. Three or more.')]),
 versus('Adjective or adverb?', ('🎨', 'Adjective'), ('⚡', 'Adverb'), [('a quick boy', 'he ran quickly', 'A quick boy. He ran quickly.'), ('good food', 'she sings well', 'Good food. She sings well.'), ('hard work', 'he works hard', 'Hard work. He works hard.')]),
 raw('One small letter', ['Hardly does not mean with force. It means almost not.', 'He works hard: he works a lot. He hardly works: he does almost nothing.', 'Late and lately: he came late. I have not seen him lately, that is, in recent days.'],
  [(0, tx(180, 26, 'hard  ≠  hardly', 23, RD)), (1, tx(180, 68, 'works hard = 💪     hardly works = 😴', 15.5, INK)), (2, tx(180, 108, 'late = not on time   |   lately = recently', 14.5, BL))], 128),
 quiz('Choose the correct sentence:', ['He is more taller than me.', 'He is taller than me.', 'He is most tall than me.', 'He is tallest than me.'], 1, 'Never use more with -er.'),
 remember('2 people: -er, 3 or more: -est', 'Never “more better”', 'senior, junior, prefer → to, not than', 'too = more than needed'))

lesson(EN + 'conjunctions-and-linking-words', 'Linking Words',
 cards('Four bridges', [('➕', 'Add', 'and, also, moreover', 'To add: and, also, moreover.'), ('↔️', 'Turn', 'but, however, although', 'To turn: but, however, although.'), ('❓', 'Reason', 'because, since, as', 'For the reason: because, since, as.'), ('➡️', 'Result', 'so, therefore, hence', 'For the result: so, therefore, hence.')]),
 raw('Words that walk in pairs', ['Some linking words come in pairs.', 'Not only, but also. Either, or. Neither, nor.', 'No sooner, than. Hardly, when. Though, yet.'],
  [(1, ''.join(R(16, 10 + 40 * i, 156, 32, BL, 8) + R(188, 10 + 40 * i, 156, 32, OR, 8) + tx(94, 26 + 40 * i, a, 15, WH) + tx(266, 26 + 40 * i, b, 15, WH) for i, (a, b) in enumerate([('not only', 'but also'), ('either', 'or'), ('neither', 'nor')]))), (2, ''.join(R(16, 130 + 40 * i, 156, 32, GR, 8) + R(188, 130 + 40 * i, 156, 32, PK, 8) + tx(94, 146 + 40 * i, a, 15, WH) + tx(266, 146 + 40 * i, b, 15, WH) for i, (a, b) in enumerate([('no sooner', 'than'), ('hardly, scarcely', 'when'), ('though', 'yet')])))], 256),
 quiz('No sooner did the bell ring ____ the boys ran out.', ['when', 'then', 'than', 'but'], 2, 'No sooner takes than.'),
 remember('unless = if not (no second “not”)', 'lest … should', 'Never “although … but”', 'as well as: verb goes with the first noun'), also=[EN + 'cloze-passages'])

lesson(EN + 'vocabulary-synonyms-and-antonyms', 'Learn Words by Roots',
 hub('One root, many words', 'bene = good', [('🎁', 'benefit', 'Bene means good. A benefit is something good.'), ('🤲', 'benevolent', 'Benevolent: a person who wishes good.'), ('👼', 'benefactor', 'Benefactor: one who does good to you.'), ('🙌', 'benediction', 'Benediction: good words, a blessing.')]),
 versus('Good root, bad root', ('👼', 'bene'), ('👿', 'mal'), [('benevolent: kind', 'malevolent: wishing harm', 'Mal means bad. Malevolent is the opposite of benevolent.'), ('benefit', 'malnutrition, malice', 'Malnutrition is bad food. Malice is bad feeling.')], ca=GR, cb=RD),
 cards('Small roots, big help', [('❤️', 'phil', 'love: philanthropist', 'Phil is love. A philanthropist loves people.'), ('😱', 'phobia', 'fear: hydrophobia', 'Phobia is fear. Hydrophobia, fear of water.'), ('🗣️', 'dict', 'say: predict', 'Dict is say. Predict, say before.'), ('👀', 'spect', 'look: inspect', 'Spect is look. Inspect, look into.'), ('🌍', 'geo', 'earth: geology', 'Geo is earth.'), ('🔢', 'mono', 'one: monopoly', 'Mono is one. Monopoly, only one seller.')], cols=3),
 quiz('Benevolent is the opposite of:', ['kind', 'malevolent', 'generous', 'gentle'], 1, 'Bene is good, mal is bad.'),
 remember('Read the root first', 'in-, un-, dis- turn the meaning', '10 words a day, revise after 1, 7, 30 days'), also=[E2 + 'synonyms-and-antonyms'])

lesson(EN + 'one-word-substitution', 'One Word for Many',
 cards('-cide means killing', [('🧍', 'homicide', 'of a person', 'Homicide: killing of a person.'), ('👑', 'regicide', 'of a king', 'Regicide: killing of a king.'), ('🐛', 'insecticide', 'of insects', 'Insecticide: it kills insects.'), ('👥', 'genocide', 'of a whole people', 'Genocide: killing of a whole people.')]),
 cards('-logy means study', [('🦠', 'biology', 'life', 'Biology: life.'), ('🪨', 'geology', 'rocks, earth', 'Geology: rocks and the earth.'), ('🐦', 'ornithology', 'birds', 'Ornithology: birds.'), ('🧠', 'psychology', 'the mind', 'Psychology: the mind.'), ('🐜', 'entomology', 'insects', 'Entomology: insects.'), ('🏺', 'archaeology', 'old remains', 'Archaeology: old remains.')], cols=3),
 cards('-cracy means rule', [('🗳️', 'democracy', 'by the people', 'Democracy: rule by the people.'), ('👤', 'autocracy', 'by one person', 'Autocracy: rule by one person.'), ('💰', 'plutocracy', 'by the rich', 'Plutocracy: rule by the rich.'), ('🗂️', 'bureaucracy', 'by officials', 'Bureaucracy: rule by officials.')]),
 quiz('One who believes in God is a:', ['atheist', 'theist', 'sceptic', 'heretic'], 1, 'Theist believes. Atheist does not. Agnostic is not sure.'),
 remember('-cide kill, -logy study', '-cracy rule, -phobia fear', 'omni = all, ambi = both'), also=[E2 + 'one-word-substitution'])

lesson(EN + 'idioms-and-phrases', 'Idioms in Pictures',
 cards('See the picture, find the meaning', [('🧊', 'Break the ice', 'start the talk', 'Break the ice: start a talk with a new person.'), ('🍰', 'A piece of cake', 'very easy', 'A piece of cake: very easy.'), ('🐘', 'White elephant', 'costly but useless', 'A white elephant: costly, but useless.'), ('🌙', 'Once in a blue moon', 'very rarely', 'Once in a blue moon: very rarely.'), ('🥛', 'Cry over spilt milk', 'be sad for what is gone', 'Cry over spilt milk: be sad for what cannot be changed.'), ('🐱', 'Let the cat out of the bag', 'tell a secret', 'Let the cat out of the bag: tell a secret.')]),
 cards('Colours and body', [('🟥', 'Red tape', 'too many office rules', 'Red tape: too many office rules.'), ('🐎', 'Dark horse', 'an unknown winner', 'A dark horse: an unknown person who wins.'), ('🦶', 'Cold feet', 'sudden fear', 'Cold feet: sudden fear.'), ('👂', 'All ears', 'listening well', 'All ears: listening well.')]),
 quiz('“To burn the midnight oil” means:', ['to waste money', 'to work late into the night', 'to start a fire', 'to sleep early'], 1, 'Think of a lamp burning at night.'),
 remember('Never translate word by word', 'Look at the sentence for a clue', 'Learn 5 a day with a picture'), also=[E2 + 'idioms-and-phrases'])

lesson(EN + 'spelling', 'Spelling',
 cards('Tricks that stay in mind', [('🏨', 'accommodate', '2 c, 2 m: room for all', 'Accommodate has two c and two m. It has room for all.'), ('🏜️', 'desert', 'one s: Sahara', 'Desert has one s, like Sahara.'), ('🍨', 'dessert', '2 s: sweet stuff', 'Dessert has two s: sweet stuff.'), ('✂️', 'separate', 'there is “a rat” in it', 'Separate has a rat in it. Sep, a rat, e.')]),
 flow('Three useful rules', [('1️⃣', 'i before e', 'believe; but after c: receive', 'I before e: believe. But after c, e comes first: receive.'), ('2️⃣', 'Double it', 'run → running, begin → beginning', 'Short sound and stress at the end? Double the letter. Running, beginning.'), ('3️⃣', 'Drop the e', 'hope → hoping; but hopeful', 'Before i n g, drop the e: hoping. Before f u l, keep it: hopeful.')], arrows=False),
 quiz('Which spelling is correct?', ['occured', 'occurred', 'ocurred', 'ocurrred'], 1, 'Two c and two r.'),
 remember('necessary: 1 c, 2 s', 'embarrass: 2 r, 2 s', 'committee: 2 m, 2 t, 2 e', 'seize, weird: no rule, just learn'), also=['english-in-depth-voice-narration-spelling/spelling'])

# ------------------------------------------------ HINDI
lesson(HI + 'sangya-sarvanam-visheshan-kriya', 'संज्ञा, सर्वनाम, विशेषण, क्रिया',
 cards('चार दोस्त', [('🧒', 'संज्ञा', 'नाम: राम, नदी, दया', 'संज्ञा किसी का नाम है। राम, नदी, दया।'), ('👉', 'सर्वनाम', 'नाम की जगह: वह, मैं', 'सर्वनाम नाम की जगह आता है। वह, मैं।'), ('🎨', 'विशेषण', 'गुण बताए: लाल, बड़ा', 'विशेषण गुण बताता है। लाल, बड़ा।'), ('🏃', 'क्रिया', 'काम: दौड़ना, खाना', 'क्रिया काम बताती है। दौड़ना, खाना।')]),
 cards('संज्ञा के भेद', [('🧍', 'व्यक्तिवाचक', 'राम, दिल्ली, गंगा', 'व्यक्तिवाचक: एक खास नाम। राम, दिल्ली, गंगा।'), ('👦', 'जातिवाचक', 'लड़का, शहर, नदी', 'जातिवाचक: पूरी जाति। लड़का, शहर, नदी।'), ('❤️', 'भाववाचक', 'दया, बचपन, मिठास', 'भाववाचक: भाव या गुण। दया, बचपन, मिठास।')], cols=3),
 raw('एक वाक्य में सब', ['वह लाल गेंद फेंकता है। वह सर्वनाम है।', 'लाल विशेषण है, क्योंकि वह गेंद का गुण बताता है।', 'गेंद संज्ञा है।', 'फेंकता है, यह क्रिया है।'],
  [(0, R(12, 30, 62, 44, BL, 10) + tx(43, 52, 'वह', 19, WH) + tx(43, 92, 'सर्वनाम', 13, BL)), (1, R(82, 30, 66, 44, OR, 10) + tx(115, 52, 'लाल', 19, WH) + tx(115, 92, 'विशेषण', 13, OR)), (2, R(156, 30, 66, 44, GR, 10) + tx(189, 52, 'गेंद', 19, WH) + tx(189, 92, 'संज्ञा', 13, GR)), (3, R(230, 30, 118, 44, PK, 10) + tx(289, 52, 'फेंकता है', 19, WH) + tx(289, 92, 'क्रिया', 13, PK))], 112),
 quiz('“बुढ़ापा” कौन-सी संज्ञा है?', ['व्यक्तिवाचक', 'जातिवाचक', 'भाववाचक', 'कोई नहीं'], 2, 'यह एक अवस्था का भाव है।'),
 remember('नाम → संज्ञा', 'नाम की जगह → सर्वनाम', 'गुण → विशेषण', 'काम → क्रिया'), also=[HI + 'hindi-niyamon-ka-saransh'])

lesson(HI + 'ling-aur-vachan', 'लिंग और वचन',
 versus('पुल्लिंग और स्त्रीलिंग', ('👦', 'पुल्लिंग'), ('👧', 'स्त्रीलिंग'), [('लड़का', 'लड़की', 'लड़का, लड़की।'), ('लेखक', 'लेखिका', 'लेखक, लेखिका।'), ('विद्वान', 'विदुषी', 'विद्वान, विदुषी।'), ('कवि', 'कवयित्री', 'कवि, कवयित्री।')], ca=BL, cb=PK),
 raw('लिंग पहचानने की तरकीब', ['शब्द के आगे “अच्छा” या “अच्छी” लगाकर बोलो।', 'अच्छा दही। दही पुल्लिंग है।', 'अच्छी रोटी। रोटी स्त्रीलिंग है।'],
  [(0, tx(180, 24, 'अच्छा या अच्छी?', 20, INK)), (1, em(94, 72, '🥣', 36) + tx(94, 112, 'अच्छा दही', 17, BL)), (2, em(266, 72, '🫓', 36) + tx(266, 112, 'अच्छी रोटी', 17, PK))], 134),
 cards('एक से अनेक', [('👦', 'लड़का → लड़के', 'आ → ए', 'लड़का, लड़के।'), ('📖', 'पुस्तक → पुस्तकें', 'अ → एँ', 'पुस्तक, पुस्तकें।'), ('👧', 'लड़की → लड़कियाँ', 'ई → इयाँ', 'लड़की, लड़कियाँ।'), ('💧', 'आँसू, प्राण, दर्शन', 'सदा बहुवचन', 'आँसू, प्राण और दर्शन सदा बहुवचन होते हैं।')]),
 quiz('“कवि” का स्त्रीलिंग रूप है:', ['कविता', 'कवयित्री', 'कवियत्री', 'कविनी'], 1, 'शुद्ध रूप कवयित्री है।'),
 remember('अच्छा / अच्छी लगाकर देखो', 'सदा बहुवचन: प्राण, आँसू, दर्शन, होश', 'नदियाँ, भाषाएँ, तिथियाँ: स्त्रीलिंग'))

lesson(HI + 'karak', 'कारक',
 raw('राम ने रावण को बाण से मारा', ['किसने मारा? राम ने। यह कर्ता है।', 'किसको मारा? रावण को। यह कर्म है।', 'किससे मारा? बाण से। यह करण है।'],
  [(0, em(60, 46, '🏹', 40) + tx(60, 90, 'राम ने', 18, BL) + tx(60, 116, 'कर्ता', 14, MU)), (1, em(300, 46, '👹', 40) + tx(300, 90, 'रावण को', 18, OR) + tx(300, 116, 'कर्म', 14, MU)), (2, arr(94, 46, 264, 46, GR, 4) + tx(180, 90, 'बाण से', 18, GR) + tx(180, 116, 'करण', 14, MU))], 136),
 cards('आठ कारक, आठ चिह्न', [('1️⃣', 'कर्ता', 'ने', 'कर्ता: ने।'), ('2️⃣', 'कर्म', 'को', 'कर्म: को।'), ('3️⃣', 'करण', 'से (साधन)', 'करण: से, यानी साधन।'), ('4️⃣', 'संप्रदान', 'के लिए, को', 'संप्रदान: के लिए।'), ('5️⃣', 'अपादान', 'से (अलग होना)', 'अपादान: से, यानी अलग होना।'), ('6️⃣', 'संबंध', 'का, के, की', 'संबंध: का, के, की।'), ('7️⃣', 'अधिकरण', 'में, पर', 'अधिकरण: में, पर।'), ('8️⃣', 'संबोधन', 'हे! अरे!', 'संबोधन: हे, अरे।')]),
 versus('दो “से” का फ़र्क', ('✏️', 'करण'), ('🍂', 'अपादान'), [('साधन', 'अलग होना', 'करण में से साधन है। अपादान में से अलग होना है।'), ('कलम से लिखो', 'पेड़ से पत्ता गिरा', 'कलम से लिखो। पेड़ से पत्ता गिरा।')], ca=BL, cb=OR),
 quiz('“गंगा हिमालय से निकलती है” में “से” है:', ['करण', 'अपादान', 'कर्म', 'अधिकरण'], 1, 'हिमालय से अलग होना, इसलिए अपादान।'),
 remember('साधन वाला “से” → करण', 'अलग होने वाला “से” → अपादान', 'देना हो → संप्रदान'))

lesson(HI + 'upsarg-aur-pratyay', 'उपसर्ग और प्रत्यय',
 raw('आगे जुड़े या पीछे?', ['मूल शब्द है हार।', 'आगे प्र जोड़ो: प्रहार, यानी चोट। आगे जुड़ने वाला उपसर्ग है।', 'आगे आ जोड़ो: आहार, यानी भोजन। अर्थ बदल गया।'],
  [(0, R(180, 14, 90, 42, INK, 8) + tx(225, 35, 'हार', 20, WH)), (1, R(110, 14, 66, 42, BL, 8) + tx(143, 35, 'प्र', 20, WH) + tx(180, 80, 'प्र + हार = प्रहार (चोट)', 18, BL)), (2, tx(180, 116, 'आ + हार = आहार (भोजन)', 18, OR) + tx(180, 150, 'वि + हार = विहार (घूमना)', 18, GR))], 172),
 raw('प्रत्यय पीछे जुड़ता है', ['लिख में आवट जोड़ो: लिखावट।', 'बूढ़ा में आपा जोड़ो: बुढ़ापा।', 'धन में वान जोड़ो: धनवान।'],
  [(k, R(20, 10 + 50 * k, 92, 40, INK, 8) + tx(66, 30 + 50 * k, a, 18, WH) + tx(124, 30 + 50 * k, '+', 18, INK) + R(138, 10 + 50 * k, 80, 40, c, 8) + tx(178, 30 + 50 * k, b, 18, WH) + tx(288, 30 + 50 * k, '= ' + r_, 18, c)) for k, (a, b, r_, c) in enumerate([('लिख', 'आवट', 'लिखावट', BL), ('बूढ़ा', 'आपा', 'बुढ़ापा', OR), ('धन', 'वान', 'धनवान', GR)])], 166),
 quiz('“अत्यंत” में उपसर्ग है:', ['अ', 'अति', 'अत्', 'अन्'], 1, 'अति + अंत = अत्यंत।'),
 remember('आगे → उपसर्ग', 'पीछे → प्रत्यय', 'क्रिया में लगे → कृत्, बाकी में → तद्धित'))

lesson(HI + 'tatsam-aur-tadbhav', 'तत्सम और तद्भव',
 raw('एक शब्द की यात्रा', ['संस्कृत में था अग्नि। यह तत्सम है।', 'लोगों ने बोलते-बोलते इसे आग बना दिया। यह तद्भव है।'],
  [(0, R(20, 24, 120, 46, BL, 10) + tx(80, 47, 'अग्नि', 21, WH) + tx(80, 90, 'तत्सम', 14, BL)), (1, arr(146, 47, 212, 47, OR, 4) + tx(180, 30, 'बोलते-बोलते', 11, MU) + R(220, 24, 120, 46, OR, 10) + tx(280, 47, 'आग 🔥', 21, WH) + tx(280, 90, 'तद्भव', 14, OR))], 108),
 versus('जोड़े याद करो', ('📜', 'तत्सम'), ('🗣️', 'तद्भव'), [('दुग्ध', 'दूध', 'दुग्ध से दूध।'), ('हस्त', 'हाथ', 'हस्त से हाथ।'), ('कर्ण', 'कान', 'कर्ण से कान।'), ('सर्प', 'साँप', 'सर्प से साँप।'), ('मयूर', 'मोर', 'मयूर से मोर।')]),
 cards('चार परिवार', [('📜', 'तत्सम', 'संस्कृत जैसा', 'तत्सम: संस्कृत जैसा।'), ('🗣️', 'तद्भव', 'बदला हुआ', 'तद्भव: बदला हुआ।'), ('🏡', 'देशज', 'गाँव में बना: लोटा, खिड़की', 'देशज: यहीं बना। लोटा, खिड़की।'), ('✈️', 'विदेशी', 'बाहर से: स्कूल, किताब', 'विदेशी: बाहर से आया। स्कूल, किताब।')]),
 quiz('“घोटक” का तद्भव है:', ['घड़ा', 'घोड़ा', 'घाट', 'गधा'], 1, 'घोटक से घोड़ा।'),
 remember('क्ष, ऋ, श्र, ज्ञ दिखे → प्रायः तत्सम', 'चंद्रबिंदु या ड़, ढ़ → प्रायः तद्भव'))

lesson(HI + 'vilom-shabd', 'विलोम शब्द',
 cards('चित्र में उलटे शब्द', [('🌅', 'उदय ↔ अस्त', 'सूरज निकला, डूबा', 'उदय का विलोम अस्त।'), ('🌞', 'प्रकाश ↔ अंधकार', '', 'प्रकाश का विलोम अंधकार।'), ('⬆️', 'आरोह ↔ अवरोह', 'चढ़ना, उतरना', 'आरोह का विलोम अवरोह।'), ('🤝', 'मित्र ↔ शत्रु', '', 'मित्र का विलोम शत्रु।')]),
 raw('उपसर्ग से विलोम बनाओ', ['सु को कु करो: सुपुत्र, कुपुत्र।', 'आगे अप जोड़ो: यश, अपयश।', 'अनु को प्रति करो: अनुकूल, प्रतिकूल।'],
  [(0, tx(180, 26, 'सुपुत्र  ↔  कुपुत्र', 20, BL)), (1, tx(180, 68, 'यश  ↔  अपयश', 20, OR)), (2, tx(180, 110, 'अनुकूल  ↔  प्रतिकूल', 20, GR))], 134),
 quiz('“कृतज्ञ” का विलोम है:', ['अज्ञ', 'कृतघ्न', 'सर्वज्ञ', 'विज्ञ'], 1, 'कृतज्ञ उपकार मानता है, कृतघ्न नहीं मानता।'),
 remember('तत्सम का विलोम तत्सम ही', 'आय ↔ व्यय, सगुण ↔ निर्गुण', 'स्थावर ↔ जंगम, आदान ↔ प्रदान'))

lesson(HI + 'paryayvachi-shabd', 'पर्यायवाची शब्द',
 hub('कमल के नाम', 'पानी से कमल', [('🌸', 'जलज', 'ज का अर्थ है जन्मा। जल में जन्मा, जलज।'), ('🌸', 'नीरज', 'नीर में जन्मा, नीरज।'), ('🌸', 'वारिज', 'वारि में जन्मा, वारिज।'), ('🌸', 'पंकज', 'पंक यानी कीचड़ में जन्मा, पंकज।'), ('🌸', 'अंबुज', 'अंबु में जन्मा, अंबुज।')]),
 versus('ज, द और धि का जादू', ('💧', 'पानी'), ('✨', 'नया शब्द'), [('जल, नीर, वारि', 'पानी के नाम', 'जल, नीर, वारि पानी के नाम हैं।'), ('+ ज', 'कमल: जलज', 'ज जोड़ो तो कमल।'), ('+ द', 'बादल: जलद', 'द जोड़ो तो बादल, यानी जल देने वाला।'), ('+ धि', 'समुद्र: जलधि', 'धि जोड़ो तो समुद्र।')], ca=BL, cb=GR),
 cards('रोज़ पूछे जाते हैं', [('🔥', 'अग्नि', 'पावक, अनल, आग', 'अग्नि: पावक, अनल।'), ('💨', 'वायु', 'पवन, अनिल, समीर', 'वायु: पवन, अनिल, समीर।'), ('🌞', 'सूर्य', 'रवि, दिनकर, भानु', 'सूर्य: रवि, दिनकर, भानु।'), ('🌙', 'चंद्रमा', 'शशि, राकेश, मयंक', 'चंद्रमा: शशि, राकेश, मयंक।')]),
 quiz('“नीरद” का अर्थ है:', ['कमल', 'बादल', 'समुद्र', 'मछली'], 1, 'नीर देने वाला, यानी बादल।'),
 remember('-ज = कमल, -द = बादल, -धि = समुद्र', 'अनल = आग, अनिल = हवा'))

lesson(HI + 'vakyansh-ke-liye-ek-shabd', 'वाक्यांश के लिए एक शब्द',
 cards('अ = नहीं', [('👁️', 'अदृश्य', 'जो दिखाई न दे', 'जो दिखाई न दे, अदृश्य।'), ('♾️', 'अमर', 'जो कभी न मरे', 'जो कभी न मरे, अमर।'), ('🤐', 'अकथनीय', 'जो कहा न जा सके', 'जो कहा न जा सके, अकथनीय।'), ('🏆', 'अजेय', 'जो जीता न जा सके', 'जो जीता न जा सके, अजेय।')]),
 cards('सर्व, आ, पर', [('🧠', 'सर्वज्ञ', 'सब कुछ जानने वाला', 'सब कुछ जानने वाला, सर्वज्ञ।'), ('🙏', 'आस्तिक', 'ईश्वर को मानने वाला', 'ईश्वर को मानने वाला, आस्तिक। न मानने वाला, नास्तिक।'), ('🤲', 'परोपकारी', 'दूसरों का भला करने वाला', 'दूसरों का भला करने वाला, परोपकारी।'), ('🥗', 'शाकाहारी', 'केवल शाक खाने वाला', 'केवल शाक खाने वाला, शाकाहारी।')]),
 quiz('जिसके आने की तिथि न हो, वह है:', ['अनाथ', 'अतिथि', 'अज्ञात', 'अनंत'], 1, 'अ + तिथि: जिसकी तिथि तय नहीं।'),
 remember('अ-, अन- = नहीं', 'सर्व- = सब', '-ज्ञ = जानने वाला', '-आहारी = खाने वाला'))

lesson(HI + 'muhavare-aur-lokoktiyan', 'मुहावरे और लोकोक्तियाँ',
 cards('चित्र देखो, अर्थ समझो', [('👃', 'नाक कटना', 'इज़्ज़त जाना', 'नाक कटना: इज़्ज़त जाना।'), ('👁️', 'आँखों का तारा', 'बहुत प्यारा', 'आँखों का तारा: बहुत प्यारा।'), ('🐍', 'आस्तीन का साँप', 'धोखा देने वाला मित्र', 'आस्तीन का साँप: धोखा देने वाला मित्र।'), ('🔥', 'आग बबूला होना', 'बहुत गुस्सा', 'आग बबूला होना: बहुत गुस्सा होना।'), ('🌙', 'ईद का चाँद', 'बहुत दिन बाद दिखना', 'ईद का चाँद होना: बहुत दिन बाद दिखना।'), ('🧂', 'जले पर नमक', 'दुखी को और दुख देना', 'जले पर नमक छिड़कना: दुखी को और दुख देना।')]),
 versus('मुहावरा या लोकोक्ति?', ('🧩', 'मुहावरा'), ('💬', 'लोकोक्ति'), [('वाक्य का टुकड़ा', 'पूरा वाक्य', 'मुहावरा वाक्य का टुकड़ा है। लोकोक्ति पूरा वाक्य है।'), ('नौ दो ग्यारह होना', 'नाच न जाने आँगन टेढ़ा', 'नौ दो ग्यारह होना: मुहावरा। नाच न जाने आँगन टेढ़ा: लोकोक्ति।'), ('रूप बदलता है', 'रूप नहीं बदलता', 'मुहावरे का रूप बदलता है, लोकोक्ति का नहीं।')]),
 quiz('“नौ दो ग्यारह होना” का अर्थ है:', ['गिनना', 'भाग जाना', 'जीत जाना', 'मिल जाना'], 1, 'यानी भाग जाना।'),
 remember('शब्दों का सीधा अर्थ मत लो', 'मुहावरा: टुकड़ा', 'लोकोक्ति: पूरी बात, एक सीख'))

lesson(HI + 'vartani-aur-vakya-shuddhi', 'वर्तनी और वाक्य शुद्धि',
 versus('सही वर्तनी', ('❌', 'अशुद्ध'), ('✅', 'शुद्ध'), [('आर्शीवाद', 'आशीर्वाद', 'शुद्ध है आशीर्वाद।'), ('उज्वल', 'उज्ज्वल', 'शुद्ध है उज्ज्वल।'), ('कवियत्री', 'कवयित्री', 'शुद्ध है कवयित्री।'), ('अत्याधिक', 'अत्यधिक', 'शुद्ध है अत्यधिक।'), ('श्रीमति', 'श्रीमती', 'शुद्ध है श्रीमती।')], ca=RD, cb=GR),
 raw('वाक्य ठीक करो', ['मैंने घर जाना है, यह गलत है। कहो, मुझे घर जाना है।', 'मेरे से बात करो, यह गलत है। कहो, मुझसे बात करो।', 'एक ही बात दो बार मत कहो। “वापस लौट आओ” नहीं, “लौट आओ”।'],
  [(k, R(14, 8 + 58 * k, 332, 50, mix(c, .88), 10) + tx(180, 22 + 58 * k, '✗ ' + a, 14, RD) + tx(180, 44 + 58 * k, '✓ ' + b, 15.5, GR)) for k, (a, b, c) in enumerate([('मैंने घर जाना है', 'मुझे घर जाना है', BL), ('मेरे से बात करो', 'मुझसे बात करो', OR), ('वापस लौट आओ', 'लौट आओ', GR)])], 186),
 quiz('शुद्ध शब्द चुनिए:', ['अनाधिकार', 'अनधिकार', 'अनाधीकार', 'अनधीकार'], 1, 'अन् + अधिकार = अनधिकार।'),
 remember('आशीर्वाद: र् “व” के ऊपर', 'प्राण, दर्शन, आँसू: बहुवचन', 'एक अर्थ के दो शब्द साथ नहीं'))

lesson(HS + 'chhand-matrik-aur-varnik', 'छंद',
 raw('मात्रा कैसे गिनें?', ['छोटा स्वर एक मात्रा। अ, इ, उ। इसे लघु कहते हैं।', 'बड़ा स्वर दो मात्रा। आ, ई, ऊ, ए, ओ। इसे गुरु कहते हैं।', 'राम में रा की दो, म की एक। कुल तीन।'],
  [(0, C(90, 44, 30, BL) + tx(90, 45, '।', 28, WH) + tx(90, 92, 'लघु = 1', 16, BL)), (1, C(270, 44, 30, OR) + tx(270, 45, 'ऽ', 28, WH) + tx(270, 92, 'गुरु = 2', 16, OR)), (2, tx(180, 132, 'रा (2) + म (1) = 3 मात्रा', 19, INK))], 156),
 bars('मात्रिक छंद', [('दोहा', 24, '13 + 11 = 24', 'दोहा: 13 और 11, कुल 24 मात्रा।'), ('सोरठा', 24, '11 + 13 = 24', 'सोरठा: दोहे का उलटा, 11 और 13।'), ('चौपाई', 16, '16 मात्रा', 'चौपाई: हर चरण में 16 मात्रा।'), ('रोला', 24, '11 + 13 = 24', 'रोला: हर चरण में 24 मात्रा, 11 और 13 पर रुकना।')]),
 raw('जोड़ से बने छंद', ['दोहा और रोला मिलकर बनता है कुंडलिया।', 'रोला और उल्लाला मिलकर बनता है छप्पय।'],
  [(0, tx(180, 30, 'दोहा + रोला = कुंडलिया', 20, BL)), (1, tx(180, 76, 'रोला + उल्लाला = छप्पय', 20, OR))], 102),
 quiz('दोहे के पहले चरण में कितनी मात्राएँ होती हैं?', ['11', '13', '16', '24'], 1, 'पहले और तीसरे में 13, दूसरे और चौथे में 11।'),
 remember('दोहा 13-11, सोरठा 11-13', 'चौपाई 16', 'गण 8: यमाताराजभानसलगा'))

lesson(HS + 'hindi-sahitya-ka-itihas', 'हिंदी साहित्य का इतिहास',
 timeline('चार काल (संवत् में)', [('1050–1375', 'आदिकाल', 'वीर गाथाएँ: चंदबरदाई', 'आदिकाल: वीरों की गाथाएँ। चंदबरदाई।'), ('1375–1700', 'भक्तिकाल', 'कबीर, सूर, तुलसी, जायसी', 'भक्तिकाल: कबीर, सूर, तुलसी, जायसी। इसे स्वर्ण युग कहते हैं।'), ('1700–1900', 'रीतिकाल', 'शृंगार: बिहारी, केशव', 'रीतिकाल: शृंगार। बिहारी, केशव।'), ('1900 से', 'आधुनिक काल', 'गद्य का युग', 'आधुनिक काल: गद्य का युग।')], 'यह बँटवारा संवत् में है, रामचंद्र शुक्ल के अनुसार।'),
 tree('भक्तिकाल की दो धाराएँ', 'भक्तिकाल', [('🌫️', 'निर्गुण', 'ईश्वर का रूप नहीं: कबीर, जायसी', 'निर्गुण: ईश्वर का कोई रूप नहीं। कबीर, जायसी।'), ('🪈', 'सगुण', 'राम, कृष्ण: तुलसी, सूर', 'सगुण: राम और कृष्ण की भक्ति। तुलसी, सूर।')], e='🙏'),
 cards('छायावाद के चार स्तंभ', [('🌊', 'जयशंकर प्रसाद', 'कामायनी', 'जयशंकर प्रसाद: कामायनी।'), ('🔥', 'निराला', 'राम की शक्ति-पूजा', 'निराला: राम की शक्ति पूजा।'), ('🌸', 'सुमित्रानंदन पंत', 'पल्लव, चिदंबरा', 'पंत: पल्लव, चिदंबरा।'), ('🕯️', 'महादेवी वर्मा', 'यामा, दीपशिखा', 'महादेवी वर्मा: यामा, दीपशिखा।')]),
 quiz('हिंदी साहित्य का “स्वर्ण युग” है:', ['आदिकाल', 'भक्तिकाल', 'रीतिकाल', 'आधुनिक काल'], 1, 'कबीर, सूर, तुलसी इसी काल के हैं।'),
 remember('आदि → भक्ति → रीति → आधुनिक', 'गोदान: प्रेमचंद, 1936', 'रामचरितमानस: अवधी में'), also=[HS + 'pramukh-hindi-rachnayen-aur-rachnakar'])

# ------------------------------------------------ SANSKRIT
lesson(SK + 'sanskrit-cases-verbs-and-suffixes', 'संस्कृत विभक्ति',
 cards('बालक शब्द: एकवचन', [('1️⃣', 'बालकः', 'बालक ने (कर्ता)', 'बालकः: बालक ने।'), ('2️⃣', 'बालकम्', 'बालक को (कर्म)', 'बालकम्: बालक को।'), ('3️⃣', 'बालकेन', 'बालक से (करण)', 'बालकेन: बालक से, बालक के द्वारा।'), ('4️⃣', 'बालकाय', 'बालक के लिए', 'बालकाय: बालक के लिए।'), ('5️⃣', 'बालकात्', 'बालक से (अलग)', 'बालकात्: बालक से अलग।'), ('6️⃣', 'बालकस्य', 'बालक का', 'बालकस्य: बालक का।'), ('7️⃣', 'बालके', 'बालक में, पर', 'बालके: बालक में, बालक पर।'), ('8️⃣', 'हे बालक!', 'पुकारना', 'हे बालक: पुकारना।')]),
 versus('किसके साथ कौन-सी विभक्ति?', ('🔤', 'शब्द'), ('🎯', 'विभक्ति'), [('सह (साथ)', 'तृतीया: रामेण सह', 'सह के साथ तृतीया। रामेण सह।'), ('नमः', 'चतुर्थी: गणेशाय नमः', 'नमः के साथ चतुर्थी। गणेशाय नमः।'), ('प्रति', 'द्वितीया: ग्रामं प्रति', 'प्रति के साथ द्वितीया। ग्रामं प्रति।')]),
 raw('पठ् धातु: लट् लकार', ['वह पढ़ता है: पठति। वे पढ़ते हैं: पठन्ति।', 'तू पढ़ता है: पठसि।', 'मैं पढ़ता हूँ: पठामि। हम पढ़ते हैं: पठामः।'],
  [(0, tx(180, 26, 'सः पठति  |  ते पठन्ति', 19, BL)), (1, tx(180, 66, 'त्वं पठसि  |  यूयं पठथ', 19, OR)), (2, tx(180, 106, 'अहं पठामि  |  वयं पठामः', 19, GR))], 130),
 quiz('“नमः” के योग में कौन-सी विभक्ति आती है?', ['द्वितीया', 'तृतीया', 'चतुर्थी', 'षष्ठी'], 2, 'जैसे शिवाय नमः।'),
 remember('सह → तृतीया, नमः → चतुर्थी', 'पठति, पठतः, पठन्ति', '3 वचन: एक, द्वि, बहु'))
