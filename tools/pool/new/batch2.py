"""Batch 2 of new pool questions (original, A2Z Prep): English vocabulary, voice, narration and spelling.
Run: python3 tools/pool/new/batch2.py > tools/pool/new/batch2.json
Every item has four distinct options; the key's position is shuffled with a fixed seed."""
import json, random
random.seed(2162)
Q = []
EN = 'English'


def add(topic, q, right, wrong, m, level='M'):
    opts = [right] + wrong
    assert len(opts) == 4 and len(set(o.lower() for o in opts)) == 4, (q, opts)
    random.shuffle(opts)
    Q.append(dict(subject=EN, topic=topic, q=q, o=opts, a=opts.index(right), m=m, level=level))


# ---- synonyms and antonyms
SA = 'Synonyms and antonyms'
add(SA, 'Choose the word closest in meaning to FRUGAL.', 'Thrifty', ['Lavish', 'Fragile', 'Wealthy'],
    'Frugal means careful not to waste money; thrifty has the same sense. Lavish is its opposite and fragile only looks similar.', 'E')
add(SA, 'Choose the word opposite in meaning to METICULOUS.', 'Careless', ['Careful', 'Precise', 'Thorough'],
    'Meticulous means paying great attention to detail; careless is its opposite. The other three are close in meaning to it.', 'E')
add(SA, 'Choose the word closest in meaning to AFFLUENT.', 'Wealthy', ['Fluent', 'Generous', 'Needy'],
    'Affluent means having plenty of money. Needy is the opposite and fluent only looks similar.', 'E')
add(SA, 'Choose the word opposite in meaning to TRANQUIL.', 'Turbulent', ['Peaceful', 'Silent', 'Gentle'],
    'Tranquil means calm and quiet; turbulent means disturbed and restless.', 'E')
add(SA, 'In the sentence "The new rules aim to curb late-night noise", which word can replace "curb" without changing the meaning?', 'Restrain',
    ['Encourage', 'Measure', 'Record'], 'Here curb is a verb meaning to keep under control, the same as restrain.', 'M')
add(SA, 'Choose the word closest in meaning to LOQUACIOUS.', 'Talkative', ['Reserved', 'Luxurious', 'Logical'],
    'From the root loqu (speak) with -acious (full of): full of talk. Reserved is nearer the opposite.', 'M')
add(SA, 'Choose the word opposite in meaning to CANDID.', 'Evasive', ['Frank', 'Open', 'Sincere'],
    'Candid means frank and open. Someone evasive avoids giving direct answers, the reverse of candid.', 'M')
add(SA, 'Choose the word closest in meaning to CIRCUMSPECT.', 'Cautious', ['Circular', 'Reckless', 'Suspicious'],
    'Circumspect (circum, around + spect, look) means looking around before acting, that is, cautious. Reckless is its opposite.', 'M')
add(SA, 'In "The leader gave an equivocal answer when asked about the tax plan", the word closest in meaning to "equivocal" is:', 'Ambiguous',
    ['Balanced', 'Angry', 'Immediate'], 'An equivocal statement can be understood in more than one way, so it is ambiguous. The "equi-" part tempts readers towards balanced.', 'H')
add(SA, 'Choose the word opposite in meaning to SANGUINE as used in "She was sanguine about her chances".', 'Pessimistic', ['Bloody', 'Hopeful', 'Reddish'],
    'Sanguine here means cheerfully optimistic; its opposite is pessimistic. The blood-related words come from its Latin root and do not fit the sentence.', 'H')
add(SA, 'Choose the word closest in meaning to PERSPICACIOUS.', 'Shrewd', ['Sweaty', 'Stubborn', 'Transparent'],
    'A perspicacious person notices and understands things quickly, that is, is shrewd. Sweaty is a look-alike trap from "perspire".', 'H')

# ---- one-word substitution
OW = 'One-word substitution'
add(OW, 'One word for "a place where bees are kept":', 'Apiary', ['Aviary', 'Granary', 'Armoury'],
    'Apiary comes from the Latin for bee. An aviary is for birds, a granary for grain and an armoury for weapons.', 'E')
add(OW, 'One word for "a person who collects coins":', 'Numismatist', ['Philatelist', 'Cartographer', 'Archivist'],
    'A numismatist studies or collects coins. A philatelist collects stamps; a cartographer draws maps.', 'E')
add(OW, 'One word for "a person who walks in his or her sleep":', 'Somnambulist', ['Insomniac', 'Hypnotist', 'Pedestrian'],
    'A somnambulist is a sleepwalker. An insomniac cannot sleep; a pedestrian walks, but while awake.', 'E')
add(OW, 'One word for "writing that cannot be read":', 'Illegible', ['Illegal', 'Ineligible', 'Invisible'],
    'Illegible describes writing too unclear to read. Ineligible means not qualified; illegal means against the law.', 'E')
add(OW, 'One word for "a government in which power is held by a small group of people":', 'Oligarchy', ['Anarchy', 'Monarchy', 'Democracy'],
    'Oligarchy is rule by a few. Anarchy is the absence of government; monarchy is rule by a king or queen.', 'M')
add(OW, 'One word for "a disease that is regularly found among people of a particular region":', 'Endemic', ['Pandemic', 'Epidemic', 'Chronic'],
    'Endemic means native to and regularly present in an area. An epidemic is a sudden widespread outbreak; a pandemic spreads across countries.', 'M')
add(OW, 'One word for "a person who is indifferent to pleasure and pain":', 'Stoic', ['Hedonist', 'Epicure', 'Cynic'],
    'A stoic endures pleasure and pain without showing feeling. A hedonist and an epicure seek pleasure.', 'M')
add(OW, 'One word for "a remedy for all ills":', 'Panacea', ['Antidote', 'Placebo', 'Sedative'],
    'A panacea is a cure for every problem. An antidote counters a particular poison; a placebo is a dummy treatment.', 'M')
add(OW, 'One word for "a person who is unable to pay debts":', 'Insolvent', ['Indigent', 'Miser', 'Spendthrift'],
    'Insolvent means legally unable to pay what one owes. Indigent only means poor; a spendthrift wastes money.', 'H')
add(OW, 'One word for "the practice of having more than one husband at the same time":', 'Polyandry', ['Polygyny', 'Bigamy', 'Monogamy'],
    'Polyandry is having more than one husband; polygyny is having more than one wife; bigamy is marrying again while still married.', 'H')

# ---- idioms and phrases
IP = 'Idioms and phrases'
add(IP, 'What does "to see eye to eye" mean?', 'To agree fully', ['To stare at someone', 'To meet face to face', 'To quarrel openly'],
    'People who see eye to eye share the same opinion.', 'E')
add(IP, 'What does "to be in hot water" mean?', 'To be in trouble', ['To be very busy', 'To feel feverish', 'To be very angry'],
    'Someone in hot water is in trouble, usually for something they did.', 'E')
add(IP, 'What does "to get cold feet" mean?', 'To lose courage just before doing something', ['To fall ill in winter', 'To walk slowly', 'To feel lonely'],
    'Getting cold feet means becoming nervous and holding back from a planned action.', 'E')
add(IP, 'Choose the correct phrasal verb: "Because of the heavy rain, the organisers had to ______ the open-air concert."', 'call off', ['call on', 'call up', 'call in'],
    'Call off means cancel. Call on is to visit, call up is to telephone or summon, and call in is to ask someone to come and help.', 'E')
add(IP, 'What does "a storm in a teacup" mean?', 'A big fuss about something unimportant', ['A sudden disaster', 'A quarrel between friends', 'A hot drink served quickly'],
    'A storm in a teacup is great excitement or anger over a trivial matter.', 'M')
add(IP, 'Choose the idiom that fits: "Despite the long strike, the workers stood by their union ______."', 'through thick and thin',
    ['once in a blue moon', 'at sixes and sevens', 'by fits and starts'], 'Through thick and thin means loyally, in good times and bad, which fits standing by someone.', 'M')
add(IP, 'What does "to take something with a pinch of salt" mean?', 'Not to believe it completely', ['To make it more interesting', 'To accept it gladly', 'To reject it angrily'],
    'Taking a claim with a pinch of salt means treating it with some doubt.', 'M')
add(IP, 'Choose the correct phrasal verb: "It took her weeks to ______ the loss of her pet."', 'get over', ['get through', 'get along', 'get by'],
    'Get over means recover from. Get through is to pass or to reach; get along is to be friendly; get by is to manage with little.', 'M')
add(IP, 'What does "to cross the Rubicon" mean?', 'To take a step that cannot be undone', ['To travel abroad', 'To cheat in a contest', 'To avoid a difficult choice'],
    'The phrase refers to Julius Caesar crossing the river Rubicon with his army, an act that made war unavoidable; it means passing a point of no return.', 'H')
add(IP, 'In "The critic damned the novel with faint praise", what does the idiom suggest about the critic\'s view?', 'The weak praise was really a criticism',
    ['The critic loved the novel', 'The critic praised it loudly', 'The critic refused to comment'], 'To damn with faint praise is to praise so half-heartedly that it signals disapproval.', 'H')
add(IP, 'Choose the correct phrasal verb: "The old wooden stairs suddenly ______ under the weight of the cupboard."', 'gave way', ['gave up', 'gave off', 'gave in'],
    'Give way means collapse. Give up is to stop trying; give off is to send out smell or smoke; give in is to surrender.', 'H')

# ---- active and passive voice
AP = 'Active and passive voice'
add(AP, 'Choose the passive form of: "The caretaker sweeps the two courtyards every evening."', 'The two courtyards are swept by the caretaker every evening.',
    ['The two courtyards were swept by the caretaker every evening.', 'The two courtyards are being swept by the caretaker every evening.', 'The two courtyards is swept by the caretaker every evening.'],
    'Simple present active becomes is/are + past participle (swept). The plural subject "the two courtyards" takes "are".', 'E')
add(AP, 'Choose the passive form of: "Meera painted the gate."', 'The gate was painted by Meera.', ['The gate is painted by Meera.', 'The gate had been painted by Meera.', 'The gate was paint by Meera.'],
    'Simple past becomes was/were + past participle (painted).', 'E')
add(AP, 'Choose the passive form of: "The workers are repairing the bridge."', 'The bridge is being repaired by the workers.',
    ['The bridge is repaired by the workers.', 'The bridge was being repaired by the workers.', 'The bridge has been repaired by the workers.'],
    'Present continuous takes is/are being + past participle in the passive.', 'E')
add(AP, 'Choose the passive form of: "Who wrote this letter?"', 'By whom was this letter written?', ['Who was written this letter?', 'By whom is this letter written?', 'Whom was this letter written?'],
    'A question about the doer in the simple past becomes "By whom was … written?"', 'M')
add(AP, 'Choose the passive form of: "Close the windows before you leave."', 'Let the windows be closed before you leave.',
    ['The windows are closed before you leave.', 'Let the windows closed before you leave.', 'The windows will close before you leave.'],
    'An order in the imperative becomes "Let + object + be + past participle".', 'M')
add(AP, 'Choose the passive form of: "Everyone knows this singer."', 'This singer is known to everyone.', ['This singer is known with everyone.', 'This singer was known to everyone.', 'This singer is knowing to everyone.'],
    '"Know" takes "to" in the passive in standard usage: known to everyone. The tense stays simple present.', 'M')
add(AP, 'Choose the passive form of: "Did the committee accept the proposal?"', 'Was the proposal accepted by the committee?',
    ['Is the proposal accepted by the committee?', 'Did the proposal accepted by the committee?', 'Has the proposal been accepted by the committee?'],
    'A yes/no question in the simple past becomes Was/Were + subject + past participle.', 'M')
add(AP, 'Choose the passive form of: "Someone must have switched off the main supply."', 'The main supply must have been switched off.',
    ['The main supply must be switched off.', 'The main supply must had been switched off.', 'The main supply must have switched off.'],
    'Modal perfect becomes modal + have been + past participle; the vague doer "someone" is dropped.', 'H')
add(AP, 'Choose the passive form of: "People believe that the old fort hides a tunnel."', 'The old fort is believed to hide a tunnel.',
    ['The old fort was believed to hide a tunnel.', 'The old fort is believed hiding a tunnel.', 'The old fort believes to hide a tunnel.'],
    'With verbs like believe, the passive can be "subject + is believed + to-infinitive". The present tense is kept.', 'H')
add(AP, 'Choose the active form of: "The thief was seen to climb the wall by the watchman."', 'The watchman saw the thief climb the wall.',
    ['The watchman saw the thief to climb the wall.', 'The watchman sees the thief climb the wall.', 'The watchman had seen the thief climbing the wall.'],
    'In the active, "see" is followed by the bare infinitive (climb, not to climb), and the simple past is kept.', 'H')

# ---- direct and indirect speech
DI = 'Direct and indirect speech'
add(DI, 'Choose the indirect form of: Amit said, "I am hungry."', 'Amit said that he was hungry.', ['Amit said that I was hungry.', 'Amit said that he is hungry.', 'Amit told that he was hungry.'],
    'The past reporting verb shifts "am" to "was", and "I" becomes "he" to match the speaker.', 'E')
add(DI, 'Choose the indirect form of: The coach said to the players, "Stand in a line."', 'The coach told the players to stand in a line.',
    ['The coach told the players that stand in a line.', 'The coach said the players to stand in a line.', 'The coach told the players that they stood in a line.'],
    'An order is reported with told/ordered + object + to-infinitive.', 'E')
add(DI, 'Choose the indirect form of: She said to me, "Have you finished the report?"', 'She asked me if I had finished the report.',
    ['She asked me if I have finished the report.', 'She asked me had I finished the report.', 'She told me that I had finished the report.'],
    'A yes/no question takes asked + if/whether, statement word order, and present perfect shifts to past perfect.', 'M')
add(DI, 'Choose the indirect form of: He said to me, "I met your sister yesterday."', 'He told me that he had met my sister the previous day.',
    ['He told me that he met your sister yesterday.', 'He told me that I had met his sister the previous day.', 'He said me that he had met my sister the previous day.'],
    'Simple past shifts to past perfect, "your" refers to the listener (me) so it becomes "my", and "yesterday" becomes "the previous day".', 'M')
add(DI, 'Choose the indirect form of: The teacher said, "Light travels faster than sound."', 'The teacher said that light travels faster than sound.',
    ['The teacher said that light travelled faster than sound.', 'The teacher said that light had travelled faster than sound.', 'The teacher asked that light travels faster than sound.'],
    'A scientific fact keeps its present tense even after a past reporting verb.', 'M')
add(DI, 'Choose the indirect form of: I said to the shopkeeper, "Where do you keep the envelopes?"', 'I asked the shopkeeper where he kept the envelopes.',
    ['I asked the shopkeeper where did he keep the envelopes.', 'I asked the shopkeeper where do you keep the envelopes.', 'I told the shopkeeper where he kept the envelopes.'],
    'A wh- question keeps its wh- word but takes statement order; "do keep" becomes "kept".', 'M')
add(DI, 'Choose the indirect form of: Mother said to Riya, "Don\'t open the door to strangers."', 'Mother told Riya not to open the door to strangers.',
    ['Mother told Riya to not opened the door to strangers.', 'Mother told Riya that don\'t open the door to strangers.', 'Mother asked Riya if she opened the door to strangers.'],
    'A negative command is reported with told/warned + object + not to + verb.', 'M')
add(DI, 'Choose the indirect form of: He said, "Let\'s take a short break."', 'He suggested that they should take a short break.',
    ['He ordered that they take a short break.', 'He said let them take a short break.', 'He suggested that let us take a short break.'],
    'A "Let\'s" suggestion is reported with suggested/proposed and "should" (or with a gerund: suggested taking a short break).', 'H')
add(DI, 'Choose the direct form of: She asked her friend whether he would lend her his bicycle for a day.', 'She said to her friend, "Will you lend me your bicycle for a day?"',
    ['She said to her friend, "Would he lend her his bicycle for a day?"', 'She said to her friend, "Will you lend her your bicycle for a day?"', 'She said to her friend, "You will lend me your bicycle for a day."'],
    'Reversing the changes: "whether" gives a yes/no question, "would" becomes "will", "her" (the speaker) becomes "me" and "his" (the listener) becomes "your".', 'H')
add(DI, 'Choose the indirect form of: The guide said, "We will leave here at dawn tomorrow."', 'The guide said that they would leave there at dawn the next day.',
    ['The guide said that we would leave here at dawn tomorrow.', 'The guide said that they will leave there at dawn the next day.', 'The guide said that they would leave here at dawn the previous day.'],
    'Will becomes would, "we" (the speaker\'s group) becomes "they", "here" becomes "there" and "tomorrow" becomes "the next day".', 'H')

# ---- spelling
SP = 'Spelling'
add(SP, 'Choose the correctly spelt word.', 'Receive', ['Recieve', 'Receve', 'Receeve'], 'After "c", with an "ee" sound, "e" comes before "i": receive.', 'E')
add(SP, 'Choose the correctly spelt word.', 'Beginning', ['Begining', 'Beggining', 'Begginning'],
    '"Begin" is stressed on its last syllable and ends in one vowel and one consonant, so the "n" doubles before -ing; the "g" does not.', 'E')
add(SP, 'Choose the correctly spelt word.', 'Rhythm', ['Rythm', 'Rhythym', 'Rhytm'], 'Rhythm has an "h" after both the "r" and the "t", and no vowel after "y".', 'E')
add(SP, 'Choose the correctly spelt word.', 'Separate', ['Seperate', 'Separete', 'Seprate'], 'The middle vowel is "a": sep-a-rate.', 'E')
add(SP, 'Find the misspelt word.', 'Refered', ['Occurrence', 'Transferred', 'Preference'],
    '"Refer" is stressed on its last syllable, so the "r" doubles before -ed: referred. Preference keeps one "r" because its stress moves to the first syllable.', 'M')
add(SP, 'Choose the correctly spelt word.', 'Maintenance', ['Maintainance', 'Maintenence', 'Maintanance'],
    'The noun from "maintain" changes its middle: maintenance.', 'M')
add(SP, 'Find the misspelt word.', 'Embarass', ['Harass', 'Accommodate', 'Committee'],
    'The correct spelling is "embarrass", with double r and double s. Harass has a single r.', 'M')
add(SP, 'Choose the correctly spelt word.', 'Pronunciation', ['Pronounciation', 'Pronunciasion', 'Pronountiation'],
    'The verb is "pronounce", but the noun drops the "o": pronunciation.', 'M')
add(SP, 'Find the misspelt word.', 'Supercede', ['Questionnaire', 'Millennium', 'Liaison'],
    'The correct form is "supersede"; it is the only common verb ending in -sede.', 'H')
add(SP, 'Choose the correctly spelt word.', 'Perseverance', ['Perseverence', 'Perserverance', 'Persevirance'], 'The verb is "persevere" (no "r" before "s"), and the noun ends in -ance: perseverance.', 'H')
add(SP, 'Choose the word that is spelt correctly for the sentence: "The ward ______ approved the new park."', 'council', ['counsel', 'counsil', 'councel'],
    'A council is an elected body. Counsel means advice or a lawyer; the other two are not words.', 'H')

if __name__ == '__main__':
    print(json.dumps(Q, ensure_ascii=False, indent=1))
