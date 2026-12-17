"""Batch 3 of new pool questions (original, A2Z Prep): English sentence improvement, error spotting, word swap,
sentence rearrangement, cloze test and reading comprehension.
Run: python3 tools/pool/new/batch3.py > tools/pool/new/batch3.json
Every item has four distinct options. The key's position is shuffled with a fixed seed, except where the options
have a natural order (sentence parts, sentence labels), which is kept and the key position varies by design."""
import json, random
random.seed(777)
Q = []
EN = 'English'


def add(topic, q, right, wrong, m, level='M', shuffle=True, order=None):
    opts = [right] + wrong
    assert len(opts) == 4 and len(set(o.lower() for o in opts)) == 4, (q, opts)
    if order is not None:  # options given in natural order; 'right' must be among them
        opts = order
        assert len(opts) == 4 and len(set(o.lower() for o in opts)) == 4 and right in opts and set(opts) == set([right] + wrong), (q, opts)
    elif shuffle:
        random.shuffle(opts)
    assert ' option ' not in m.lower() and not any(f'({c})' in m for c in 'ABCD'), m  # never name an option letter
    Q.append(dict(subject=EN, topic=topic, q=q, o=opts, a=opts.index(right), m=m, level=level))


# ---- sentence improvement
SI = 'Sentence improvement'
NI = 'No improvement'
add(SI, 'Improve the underlined part: I will message you as soon as I <u>will reach</u> the office.', 'reach', ['reached', 'had reached', NI],
    'After time words such as "as soon as", "when" and "until", a future idea takes the simple present: as soon as I reach.', 'E')
add(SI, 'Improve the underlined part: She has been teaching in this school <u>since six years</u>.', 'for six years', ['from six years', 'since six year', NI],
    '"Six years" is a length of time, so it takes "for". "Since" is used with a starting point, such as since 2019.', 'E')
add(SI, 'Improve the underlined part: Neither the manager nor his assistants <u>was present</u> at the meeting.', 'were present', ['is present', 'has been present', NI],
    'With neither … nor, the verb agrees with the nearer subject. "Assistants" is plural and the sentence is in the past, so: were present.', 'E')
add(SI, 'Improve the underlined part: My uncle prefers tea <u>than coffee</u>.', 'to coffee', ['over than coffee', 'then coffee', NI],
    '"Prefer" is followed by "to" when two things are compared: prefers tea to coffee.', 'E')
add(SI, 'Improve the underlined part: If I <u>would have known</u> about the strike, I would have taken the train.', 'had known', ['have known', 'knew', NI],
    'An unreal past condition takes the past perfect in the if-clause and "would have" only in the main clause.', 'M')
add(SI, 'Improve the underlined part: <u>Hardly had the match started than</u> it began to rain.', 'Hardly had the match started when',
    ['Hardly the match had started than', 'Hardly did the match start than', NI],
    '"Hardly" pairs with "when" ("no sooner" pairs with "than"), and the inverted order "had the match started" is kept.', 'M')
add(SI, 'Improve the underlined part: The ministry\'s report, together with two appendices, <u>have been published</u> online.', 'has been published',
    ['were published', 'are being published', NI],
    '"Together with two appendices" does not join the subjects; the verb agrees with "report", which is singular.', 'M')
add(SI, 'Improve the underlined part: Each of the trainees <u>was given</u> a laptop on the first day.', NI, ['were given', 'have been given', 'are given'],
    '"Each" is singular, the passive form is correct, and the simple past matches "on the first day", so nothing needs to change.', 'M')
add(SI, 'Improve the underlined part: It is high time the town <u>repairs</u> its drains before the rains.', 'repaired', ['will repair', 'has repaired', NI],
    '"It is high time" is followed by the past form with a present meaning: it is high time the town repaired its drains.', 'M')
add(SI, 'Improve the underlined part: <u>Driving along the coast road, a herd of goats blocked our car.</u>',
    'Driving along the coast road, we found our car blocked by a herd of goats.',
    ['A herd of goats, driving along the coast road, blocked our car.', 'Driving along the coast road, our car was blocked by a herd of goats.', NI],
    'The opening phrase describes the people who were driving, so "we" must follow the comma. Otherwise the goats, or the car itself, seem to be driving.', 'H')
add(SI, 'Improve the underlined part: Of the two plans the committee examined, the second was <u>the most practical</u>.', 'the more practical',
    ['the much practical', 'more practical than', NI],
    'Only two plans are being compared, so the comparative is needed: the more practical.', 'H')

# ---- error spotting (parts kept in sentence order; "No error" last)
ES = 'Error spotting'
NE = 'No error'


def es(parts, wrong_part, m, level):
    q = 'Find the part of the sentence that has an error. If there is none, choose "No error".\n\n' + ' / '.join(parts)
    order = parts + [NE]
    right = wrong_part if wrong_part else NE
    add(ES, q, right, [o for o in order if o != right], m, level, order=order)


es(['Each of the cadets', 'have polished', 'his boots before the parade.'], 'have polished', '"Each" is singular, so the verb must be "has polished".', 'E')
es(['My sister and myself', 'visited our grandparents', 'during the holidays.'], 'My sister and myself',
   'A reflexive pronoun cannot be the subject of a sentence; it should be "My sister and I".', 'E')
es(['The furniture in the hall', 'was bought', 'only last month.'], None,
   '"Furniture" is uncountable and takes a singular verb, and the simple past suits "last month". The sentence is correct.', 'E')
es(['She is one of the doctors', 'who has volunteered', 'at the flood relief camp.'], 'who has volunteered',
   '"Who" refers to "doctors", which is plural, so the verb should be "have volunteered".', 'M')
es(['The climate of Ooty', 'is cooler than', 'Chennai.'], 'Chennai.',
   'A climate must be compared with a climate: "cooler than that of Chennai".', 'M')
es(['Unless you do not book', 'the tickets early,', 'you will not get a seat.'], 'Unless you do not book',
   '"Unless" already means "if not", so adding "do not" makes a double negative. It should be "Unless you book".', 'M')
es(['As the storm had closed the runway,', 'a number of passengers', 'was stranded overnight.'], 'was stranded overnight.',
   '"A number of" means many and takes a plural verb: were stranded.', 'M')
es(['The committee has finalised', 'its schedule, which they', 'will announce on Monday.'], 'its schedule, which they',
   'The committee is treated as one body ("has", "its"), so the pronoun must stay singular: which it will announce.', 'H')
es(['Because of the hailstorm,', 'many a farmer in the valley', 'have lost his crop.'], 'have lost his crop.',
   '"Many a" is followed by a singular noun and a singular verb: has lost his crop.', 'H')
es(['He availed of', 'the travel concession', 'offered to senior citizens.'], 'He availed of',
   '"Avail" in this sense needs a reflexive pronoun: he availed himself of the concession.', 'H')
es(['The number of applicants', 'has risen sharply', 'since the deadline was extended.'], None,
   '"The number of" takes a singular verb, and "since" correctly goes with the present perfect "has risen". The sentence is correct.', 'H')

# ---- word swap and phrase replacement
WS = 'Word swap and phrase replacement'
NX = 'No interchange needed'
WQ = 'Which two words in bold should be interchanged to make the sentence logical and correct?\n\n'
add(WS, WQ + 'The <b>tailor</b> stitched a new <b>shirt</b> for the <b>customer</b> in two <b>days</b>.', NX,
    ['tailor and customer', 'shirt and days', 'tailor and shirt'], 'A tailor stitches a shirt for a customer; every bold word is already in its right place.', 'E')
add(WS, WQ + 'The <b>tiger</b> was chased by the <b>deer</b> into the <b>forest</b> at <b>dusk</b>.', 'tiger and deer',
    ['forest and dusk', 'deer and forest', NX], 'A deer does not chase a tiger. With the two animals interchanged, the deer is chased by the tiger.', 'E')
add(WS, WQ + 'Fresh <b>bread</b> is baked by the <b>village</b> every <b>morning</b> for the <b>baker</b>.', 'village and baker',
    ['bread and baker', 'morning and village', NX], 'The baker bakes bread for the village, so "village" and "baker" must change places.', 'E')
add(WS, WQ + 'The <b>umbrella</b> opened her <b>girl</b> as the first <b>drops</b> of <b>rain</b> fell.', 'umbrella and girl',
    ['drops and rain', 'girl and rain', NX], 'The girl opened her umbrella. The other words already make sense where they are.', 'M')
add(WS, WQ + 'Heavy <b>traffic</b> on the narrow <b>bridge</b> slowed the <b>buses</b> to a <b>crawl</b>.', NX,
    ['traffic and bridge', 'buses and crawl', 'bridge and buses'], 'Traffic on a bridge slowing buses to a crawl is a sensible scene, so no words need to move.', 'M')
add(WS, WQ + 'The <b>loud</b> engine made a <b>rusty</b> noise as the <b>old</b> tractor climbed the <b>steep</b> hill.', 'loud and rusty',
    ['old and steep', 'rusty and old', NX], 'An engine can be rusty and a noise can be loud, but a noise cannot be rusty: the rusty engine made a loud noise.', 'M')
add(WS, WQ + 'The <b>monsoon</b> was delayed by a late <b>harvest</b>, so the <b>prices</b> of vegetables rose in the city <b>markets</b>.', 'monsoon and harvest',
    ['prices and markets', 'harvest and prices', NX], 'A late monsoon delays the harvest, not the other way round. With the two interchanged, the cause comes first.', 'M')
add(WS, WQ + 'Since the <b>patient</b> had high blood pressure, the <b>doctor</b> told him to cut down on <b>exercise</b> and get more <b>salt</b>.', 'exercise and salt',
    ['patient and doctor', 'doctor and salt', NX], 'For high blood pressure the advice is to cut down on salt and get more exercise.', 'H')
add(WS, WQ + 'Seeing the <b>constable</b> run out of the shop, the <b>thief</b> blew his <b>whistle</b> and chased the <b>man</b> down the lane.', 'constable and thief',
    ['whistle and man', 'thief and man', NX], 'It is the constable who blows a whistle and gives chase, and the thief who runs out of the shop.', 'H')
add(WS, 'Which of the italic parts must be corrected?\n\nThe new library, (I) <i>which was opened last month</i>, (II) <i>attract</i> hundreds of readers every day.',
    'Only II', ['Only I', 'Both I and II', 'Neither I nor II'],
    'The first part is correct. The subject "library" is singular, so the second part should read "attracts".', 'H')
add(WS, 'Which of the italic parts must be corrected?\n\n(I) <i>Despite of</i> the heavy rain, the final (II) <i>was completed</i> on time.',
    'Only I', ['Only II', 'Both I and II', 'Neither I nor II'],
    '"Despite" never takes "of" (use "despite" or "in spite of"). The passive "was completed" is correct.', 'M')

# ---- sentence rearrangement
SR = 'Sentence rearrangement'
RQ = 'Rearrange the sentences to form a meaningful paragraph.\n\n'
add(SR, RQ + 'P. He planted a mango sapling near the gate.\nQ. Twenty years ago, Mr Iyer bought a small house in the town.\nR. Today the tree gives shade to the whole street.\nS. He watered it every evening without fail.',
    'QPSR', ['PQSR', 'QSPR', 'QPRS'], 'Q names Mr Iyer and opens the story. P (he planted) and S (he watered it) follow, and R (today) closes it.', 'E')
add(SR, RQ + 'P. The tickets were sold out within an hour.\nQ. A popular band announced a concert in the city.\nR. Those who missed out are hoping for a second show.\nS. Fans began queuing outside the box office at dawn.',
    'QSPR', ['QPSR', 'SQPR', 'QSRP'], 'Q announces the concert, S shows fans queuing, P says tickets sold out, and R (those who missed out) follows from P.', 'E')
add(SR, RQ + 'P. However, it cost more to build than a borewell.\nQ. A small village in the hills has built a pipeline from a mountain spring.\nR. Water now reaches every house by gravity, without any pump.\nS. The villagers say the cost was worth it, since they no longer pay for electricity to pump water.',
    'QRPS', ['QPRS', 'RQPS', 'QRSP'], 'Q introduces the pipeline, R gives its benefit, P (However) raises the cost, and S answers that point.', 'M')
add(SR, RQ + 'P. The blocks are then wrapped and sent to market.\nQ. Making jaggery begins with crushing sugarcane to extract its juice.\nR. The juice is boiled in large iron pans until it thickens.\nS. The thick syrup is poured into moulds, where it sets into blocks.',
    'QRSP', ['QSRP', 'RQSP', 'QRPS'], 'The steps follow the process: crush (Q), boil the juice (R), pour the syrup into moulds (S), then send the blocks to market (P).', 'M')
add(SR, 'The first and last sentences are fixed. Arrange the middle four.\n\n1. Many students are afraid of speaking in front of a class.\nP. One simple remedy is to start with a small audience.\nQ. Then they can move on to speaking before the whole class.\nR. Speaking first to two or three friends builds confidence.\nS. This fear often comes from worrying about making mistakes.\n6. With such steady practice, the fear usually fades within a term.',
    'SPRQ', ['PSRQ', 'SRPQ', 'PRQS'], 'S (This fear) follows sentence 1, P offers a remedy, R explains it, and Q (Then) leads to the practice that sentence 6 mentions.', 'M')
add(SR, 'After rearranging, which sentence comes first?\n\nP. It was the first time anyone in her family had gone to college.\nQ. Last week, Kavita received her engineering degree.\nR. Her parents travelled two days by train to attend the ceremony.\nS. They watched with pride as she went up to the stage.',
    'Q', ['P', 'R', 'S'], 'Only Q names Kavita and needs no earlier sentence; P, R and S all point back with "her" or "they". The order is QPRS.', 'M', order=['P', 'Q', 'R', 'S'])
add(SR, RQ + 'P. As a result, the shop\'s sales doubled within six months.\nQ. A small bookshop was losing customers to online sellers.\nR. Its owner began hosting free reading sessions for children every Sunday.\nS. Parents who came with their children often stayed to buy books.',
    'QRSP', ['QRPS', 'RQSP', 'QSRP'], 'Q states the problem, R the owner\'s idea, S its effect on parents, and P (As a result) the outcome.', 'M')
add(SR, RQ + 'P. This has raised fears that they could be used to look into private homes.\nQ. Some experts have therefore called for clear rules on where drones may fly.\nR. Camera-equipped drones are now cheap enough for hobbyists to buy.\nS. Such rules would have to balance the right to information with the right to privacy.',
    'RPQS', ['RQPS', 'PRQS', 'RPSQ'], 'R introduces drones; P (This … they) follows; Q (therefore) proposes rules; S (Such rules) discusses them.', 'H')
add(SR, 'Which sentence does not belong to the paragraph?\n\nP. Millets need far less water than rice.\nQ. They also grow well in poor, dry soils.\nR. This makes them a sensible crop for areas with low rainfall.\nS. Rice is the staple food in much of eastern India.',
    'S', ['P', 'Q', 'R'], 'P, Q and R build one argument about why millets suit dry areas. S mentions rice but moves away from that point.', 'H', order=['P', 'Q', 'R', 'S'])
add(SR, 'After rearranging, which sentence comes third?\n\nP. The first trains on the line were pulled by steam engines.\nQ. Later, these were replaced by diesel locomotives.\nR. Today electric trains run on most of the route.\nS. A railway line was laid between two hill towns more than a century ago.\nT. Each change made the journey faster and cleaner.',
    'Q', ['P', 'R', 'S'], 'S introduces the line, P the steam engines, Q (Later, these) the diesel locomotives, R the present day, and T sums up. The third sentence is Q.', 'H', order=['P', 'Q', 'R', 'S'])

# ---- cloze test
CZ = 'Cloze test'
PA = ('The village school had only one (1) ______ for its eighty pupils. Every morning she taught the younger children, and (2) ______ the afternoon '
      'she took the older ones. When the district office finally (3) ______ a second teacher, the parents held a small celebration.')
add(CZ, PA + '\n\nBlank (1):', 'teacher', ['classroom', 'bench', 'book'], 'The next sentence says "she taught", so the blank must name a person who teaches.', 'E')
add(CZ, PA + '\n\nBlank (2):', 'in', ['on', 'at', 'by'], 'Parts of the day take "in": in the morning, in the afternoon.', 'E')
add(CZ, PA + '\n\nBlank (3):', 'appointed', ['appoints', 'appointing', 'was appointed'],
    'The story is in the past and the office is the doer with "a second teacher" as the object, so the active simple past fits.', 'M')
PB = ('Plastic waste that reaches the sea does not simply (1) ______. Sunlight and waves break it into tiny pieces, (2) ______ remain in the water '
      'for many years. Fish and birds often mistake these pieces for food, and the plastic can (3) ______ up in the animals\' stomachs.')
add(CZ, PB + '\n\nBlank (1):', 'disappear', ['disappears', 'appear', 'disappoint'],
    'After "does not" the base form of the verb is needed, and the sense is that the plastic does not vanish.', 'M')
add(CZ, PB + '\n\nBlank (2):', 'which', ['who', 'that', 'what'],
    'After a comma, a clause adding information about things takes "which"; "that" is not used after a comma, and "who" is for people.', 'H')
add(CZ, PB + '\n\nBlank (3):', 'build', ['make', 'give', 'take'], '"Build up" means collect gradually, which is what happens to the swallowed plastic.', 'M')
add(CZ, 'Fill in the blank: The road was blocked by a fallen tree; ______, the school bus took a longer route.', 'therefore', ['however', 'although', 'unless'],
    'The longer route is the result of the blocked road, so a result connector is needed.', 'E')
add(CZ, 'Fill in the blank: Despite the heavy rain, the turnout at the polling booth was ______ high.', 'surprisingly', ['surprised', 'surprising', 'surprise'],
    'A word that modifies the adjective "high" must be an adverb.', 'M')
add(CZ, 'Fill in the blank: The company decided to ______ the cost of the repairs itself rather than pass it on to customers.', 'bear', ['bare', 'carry on', 'hold up'],
    '"Bear the cost" means pay for it. "Bare" sounds the same but means uncovered or to uncover.', 'M')
add(CZ, 'In a cloze passage the sentence reads: "The panel recommended that the old bridge <b>is</b> closed to heavy vehicles." What should be done with the word in bold?',
    'Replace it with "be"', ['Keep it as it is', 'Replace it with "was"', 'Replace it with "will be"'],
    'After "recommend that", formal English uses the base form (or "should be"): that the old bridge be closed.', 'H')

# ---- reading comprehension (original passages)
RC = 'Reading comprehension'
P1 = ('Read the passage and answer the question.\n\n'
      'In many small towns, the public library was once a quiet room that few people visited. Its books were old, its hours were short, and borrowing '
      'required a long form. Over the last decade, some libraries have changed this picture. They have added reading corners for children, evening hours '
      'for working adults and free internet for students preparing for exams. One librarian in a district town found that visits tripled within two years '
      'after she began lending books without a deposit. She says the change was not about money but about trust: when people were treated as readers rather '
      'than suspects, they returned the books on time.\n\n')
add(RC, P1 + 'According to the passage, what happened after the librarian stopped asking for a deposit?', 'Visits to the library tripled within two years',
    ['Many books were never returned', 'The library had to close in the evenings', 'The library ran short of money'],
    'The passage says visits tripled within two years, and that people returned books on time.', 'E')
add(RC, P1 + 'Which of the following changes is NOT mentioned in the passage?', 'Home delivery of books',
    ['Evening hours for working adults', 'Free internet for students', 'Reading corners for children'],
    'The passage lists reading corners, evening hours and free internet; it says nothing about delivering books to homes.', 'M')
add(RC, P1 + 'The word "suspects" in the passage suggests that readers were earlier treated as:', 'people who might not return books',
    ['people accused of crimes in court', 'people who read too slowly', 'people who donated books'],
    'The deposit was a guard against books not being returned, so "suspects" here means people not trusted to bring books back.', 'M')
add(RC, P1 + 'Which of the following best states the main idea of the passage?', 'Libraries that became welcoming and trusting drew many more readers',
    ['Small-town libraries should charge higher deposits', 'Internet access has made libraries unnecessary', 'Every library in the country has tripled its visitors'],
    'The passage describes libraries that made themselves easier and more trusting to use, and the rise in visits that followed. The other statements reverse the passage, go outside it or over-generalise.', 'H')
P2 = ('Read the passage and answer the question.\n\n'
      'Some schools have begun asking teachers to read aloud to pupils for ten minutes every day, even in senior classes. Critics call it a waste of teaching '
      'time, since older students can read for themselves. Supporters reply that listening to a skilled reader does something silent reading cannot: it lets '
      'students hear how a sentence should sound, where its stress falls and how a pause can change its meaning. Students who struggle with reading also get to '
      'enjoy stories that are still too hard for them to read alone. Ten minutes, the supporters argue, is a small price for a habit that may last a lifetime.\n\n')
add(RC, P2 + 'What reason do critics give against reading aloud in senior classes?', 'Older students can read for themselves',
    ['Teachers read too fast', 'The stories are too hard for seniors', 'It makes students lose interest in books'],
    'The critics call it a waste of time "since older students can read for themselves".', 'E')
add(RC, P2 + 'According to the supporters, students who struggle with reading benefit because they:', 'can enjoy stories that are still too hard for them to read alone',
    ['no longer need to read silently', 'are excused from reading tests', 'learn to write faster'],
    'The passage says struggling readers "get to enjoy stories that are still too hard for them to read alone".', 'M')
add(RC, P2 + 'Which of the following can be inferred from the passage?', 'Supporters believe the benefits of reading aloud outweigh the time it takes',
    ['All schools now require reading aloud in senior classes', 'Critics believe students should never read silently', 'Reading aloud raises exam marks by a fixed amount'],
    'Calling ten minutes "a small price" for a lasting habit shows that supporters think the gain is worth the time. The other statements over-generalise, distort or go beyond the passage.', 'H')
P3 = ('Read the passage and answer the question.\n\n'
      'The old boatman had ferried people across the river for forty years. When a bridge was built a short walk upstream, everyone expected him to give up. '
      'Instead he painted his boat bright blue, tied a few cushions to its seats and began offering evening rides to families who wanted to watch the sunset '
      'from the water. Within a month, he had more passengers than before. "The bridge took away my work," he told a visitor, "but it could not take away the river."\n\n')
add(RC, P3 + 'Why did people expect the boatman to give up his work?', 'A bridge had been built nearby',
    ['He had grown too old to row', 'His boat had been damaged', 'The river had dried up'], 'The passage says everyone expected him to give up when a bridge was built a short walk upstream.', 'E')
add(RC, P3 + 'What did the boatman begin to offer?', 'Evening rides to watch the sunset',
    ['Rides across the new bridge', 'Fishing trips at dawn', 'Lessons in rowing'], 'He began "offering evening rides to families who wanted to watch the sunset from the water".', 'M')
add(RC, P3 + 'The boatman\'s last remark suggests that he:', 'had found a new use for what he still had',
    ['was angry with the people who built the bridge', 'wanted the bridge to be removed', 'planned to leave the river for good'],
    'He accepts that his ferry work is gone but points out that the river remains, which he now uses for sunset rides.', 'H')

if __name__ == '__main__':
    print(json.dumps(Q, ensure_ascii=False, indent=1))
