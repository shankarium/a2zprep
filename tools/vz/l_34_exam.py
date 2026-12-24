from kit import *
from short import K, T
def box(x, y, w, h, a, c, z=14, tc=WH, lines=2): return R(x, y, w, h, c, 10) + tx(x + w / 2, y + h / 2, a, z, tc, True, 'middle', w - 12, lines)
PP = '-past-papers-2027/'
B = {'ibps-rrb-clerk-mains': 'ibps-rrb-office-assistant-mains', 'bpsc-prelims': 'bpsc-cce-prelims', 'ca-foundation': 'ca-foundation', 'jee-main': 'jee-main', 'kerala-psc-si': 'kerala-psc-si-main', 'xat': 'xat', 'cmat': 'cmat', 'mpsc-group-c': 'mpsc-group-c-prelims', 'rajasthan-cet': 'rajasthan-cet-graduation-level', 'rrb-ntpc': 'rrb-ntpc-cbt-1', 'ssc-gd': 'ssc-gd-constable', 'tnpsc-group-4': 'tnpsc-group-4'}
YR = {'ibps-rrb-clerk-mains': '2021-2025', 'bpsc-prelims': '2020-2025', 'ca-foundation': '2025-2026', 'jee-main': '2023-2026', 'kerala-psc-si': '2023-2025', 'xat': '2021-2026', 'cmat': '2021-2026', 'mpsc-group-c': '2017-2023', 'rajasthan-cet': '2023-2024', 'rrb-ntpc': '2016-2026', 'ssc-gd': '2021-2024', 'tnpsc-group-4': '2022-2025'}
def al(t): return [f'{a}{PP}{b}-{t.replace("YEARS", YR[a])}' for a, b in B.items()]
def first(t): u = al(t); return u[0], u[1:]

u, a = first('exam-pattern-marking-and-strategy-2027')
lesson(u, 'Marks, Time and Guessing',
 raw('What does a wrong answer cost?', ['Say one right answer gives 1 mark, and a wrong one takes away a quarter.', 'Four wrong answers eat one right answer.', 'Some exams take away more, and some take away nothing. Read the pattern of your exam on this page.'],
  [(0, box(30, 24, 120, 44, 'right: +1', GR, 17) + box(200, 24, 130, 44, 'wrong: −¼', RD, 17)), (1, ''.join(C(60 + 44 * i, 110, 16, RD) + tx(60 + 44 * i, 110, '✗', 15, WH) for i in range(4)) + tx(244, 110, '=', 22, INK) + C(290, 110, 18, GR) + tx(290, 110, '✓', 17, WH)), (2, tx(180, 158, 'check your exam’s own rule', 15, INK))], 178),
 raw('Should I guess?', ['Four options, and you know nothing. Leave it.', 'You can cut two options. Now it is one in two. With a quarter taken away, a guess is good.', 'So first cut, and then guess.'],
  [(0, ''.join(box(20 + 84 * i, 20, 74, 36, x, MU, 16) for i, x in enumerate('ABCD')) + tx(180, 72, 'no idea: leave it', 14, RD)), (1, ''.join(box(20 + 84 * i, 96, 74, 36, x, MU if i in (0, 2) else GR, 16) + (L(26 + 84 * i, 100, 88 + 84 * i, 128, RD, 4) if i in (0, 2) else '') for i, x in enumerate('ABCD'))), (2, tx(180, 156, 'two cut: guess', 15, GR))], 174),
 flow('Three rounds in the hall', [('🟢', 'Round 1', 'easy ones, fast', 'Round 1: the easy ones, fast.'), ('🟡', 'Round 2', 'those that need a sum', 'Round 2: those that need some work.'), ('🔴', 'Round 3', 'hard ones, if time is left', 'Round 3: the hard ones, only if time is left.')]),
 board('Know your speed', ('100 questions in 90 minutes. How long for each?', 'Take an exam of 100 questions in 90 minutes.'), [('90 × 60 = 5,400 seconds', 'It is 5,400 seconds.'), ('5,400 ÷ 100 = 54 seconds', 'That is 54 seconds for each. If one takes two minutes, move on.')]),
 quiz('Right +1, wrong −1/4. You get 60 right and 20 wrong. Score?', ['60', '55', '50', '40'], 1, '60 − 20 × ¼ = 55.'),
 remember('Read the marking rule of your exam', 'Cut options first, then guess', 'Easy → medium → hard', 'Know your seconds per question'), also=a)

u, a = first('what-past-papers-ask-YEARS')
lesson(u, 'How to Use Past Papers',
 flow('Four steps', [('📄', 'Take the last 3 to 5 papers', 'from the official site', 'Take the last three to five papers, from the official site.'), ('🏷️', 'Mark the topic of each question', '', 'Write the topic beside each question.'), ('🔢', 'Count', 'which topic comes most?', 'Count. Which topic comes the most?'), ('🎯', 'Study in that order', '', 'Study in that order.')]),
 raw('A few topics give most marks', ['Count the questions, and put the tall bars first.', 'The first few topics often give more than half of the marks. Learn them very well.'],
  [(0, L(20, 160, 340, 160, INK, 2) + ''.join(R(30 + 38 * i, 160 - h, 30, h, LINE, 4) for i, h in enumerate((130, 104, 84, 50, 36, 26, 18, 12)))), (1, ''.join(R(30 + 38 * i, 160 - h, 30, h, GR, 4) for i, h in enumerate((130, 104, 84))) + tx(86, 180, 'learn first', 14, GR) + tx(250, 180, 'then these', 14, MU))], 198),
 versus('Do not only read', ('❌', 'Weak way'), ('✅', 'Strong way'), [('read question and answer', 'solve with a clock', 'Do not only read the answer. Solve it with a clock.'), ('forget the wrong ones', 'write why it was wrong', 'Write why you were wrong.'), ('wait for the same question', 'learn the idea behind it', 'The same question may not come. The idea will.')]),
 quiz('Best use of a past paper:', ['learn answers by heart', 'solve it in time and study your mistakes', 'read it the night before', 'collect many PDFs'], 1, 'Mistakes show what to study next.'),
 remember('Mark topic, count, order', 'A few topics give most marks', 'Solve with a clock', 'Keep a notebook of mistakes'), also=a)

u, a = first('likely-questions-and-how-to-solve-them')
lesson(u, 'Solve Any Question in Order',
 flow('One question, five steps', [('👀', 'Read the last line first', 'what do they want?', 'Read the last line first. What do they want?'), ('✏️', 'Mark the words', 'NOT, least, only', 'Mark the words not, least and only.'), ('✂️', 'Cut wrong options', '', 'Cut the wrong options.'), ('🧮', 'Solve, or try the options', '', 'Solve it, or try the options one by one.'), ('✅', 'Check the unit and sign', '', 'Check the unit and the sign.')]),
 raw('Work back from the options', ['A number times 7, plus 5, is 40. Options are 4, 5, 6 and 7.', 'Try 5. 5 times 7 is 35, plus 5 is 40. Done. No algebra.'],
  [(0, tx(180, 28, '7 × ? + 5 = 40', 22, INK) + ''.join(box(30 + 80 * i, 56, 64, 40, v, MU, 18) for i, v in enumerate((4, 5, 6, 7)))), (1, box(110, 56, 64, 40, '5', GR, 18) + tx(180, 122, '7 × 5 + 5 = 40 ✓', 18, GR))], 142),
 K('Traps', '⚠️|NOT, except|you want the wrong one\n🔁|Half answer|asks cost, you found profit\n📏|Units|minutes or hours?\n♾️|Always, never|often wrong'),
 quiz('“Which of these is NOT correct?” You should look for:', ['a true line', 'the false line', 'the longest line', 'any line'], 1, 'Mark the word NOT before you read the options.'),
 remember('Last line first', 'Mark NOT and EXCEPT', 'Try the options', 'Check units'), also=a + ['upsc-ese-prelims-past-papers-2027/upsc-ese-prelims-likely-questions-and-how-to-solve-them'])

u, a = first('final-two-week-revision-plan')
lesson(u, 'The Last Two Weeks',
 flow('Fourteen days', [('📚', 'Days 14 to 8', 'one subject a day; one mock every second day', 'Days 14 to 8: one subject a day, and a mock test every second day.'), ('🧪', 'Days 7 to 3', 'a mock a day; study mistakes', 'Days 7 to 3: one mock a day. Study your mistakes.'), ('🗒️', 'Day 2', 'only short notes', 'Day 2: only short notes.'), ('😴', 'Day 1', 'pack the bag, sleep early', 'Day 1: pack your bag, and sleep early.')]),
 raw('Nothing new now', ['Do not start a new book in these days.', 'Read again what you already know. It will come to your mind in the hall.'],
  [(0, em(90, 60, '📕', 50) + tx(90, 60, '✗', 50, RD) + tx(90, 112, 'new book', 14, RD)), (1, em(270, 60, '🗒️', 50) + tx(270, 112, 'own notes', 14, GR))], 130),
 K('Pack your bag', '🎫|Admit card|print two copies\n🪪|Photo ID|the original\n📸|Photo|same as in the form\n🖊️|Pen|as the admit card says\n🗺️|Centre|see the way before\n⏰|Reach early|gate closes on time'),
 K('Take care of yourself', '😴|Sleep 7 hours|memory settles in sleep\n💧|Water, light food|\n🚶|A short walk|\n🗣️|Worried?|talk to someone at home'),
 quiz('In the last two days you should:', ['start a new subject', 'read your short notes and sleep well', 'stay awake all night', 'join a new course'], 1, 'A tired mind forgets.'),
 remember('Nothing new', 'Mock → mistakes → notes', 'Admit card and ID', 'Sleep'), also=a)

lesson('hindi-ras-chhand-alankar-sahitya/apathit-gadyansh-hal-karne-ki-vidhi', 'अपठित गद्यांश कैसे हल करें',
 flow('पाँच कदम', [('❓', 'पहले प्रश्न देखें', '', 'पहले प्रश्न देखें।'), ('📖', 'फिर गद्यांश पढ़ें', 'एक बार पूरा', 'फिर गद्यांश एक बार पूरा पढ़ें।'), ('🔎', 'पंक्ति खोजें', 'उत्तर वहीं है', 'उत्तर वाली पंक्ति खोजें।'), ('✂️', 'गलत विकल्प काटें', '', 'गलत विकल्प काटें।'), ('✅', 'उत्तर चुनें', 'गद्यांश से, अपने मन से नहीं', 'उत्तर गद्यांश से चुनें, अपने मन से नहीं।')]),
 raw('शीर्षक कैसे चुनें?', ['बहुत बड़ा शीर्षक नहीं। वह गद्यांश से ज़्यादा कहता है।', 'बहुत छोटा भी नहीं। वह एक ही बात पकड़ता है।', 'जो पूरे गद्यांश को ढके, वही ठीक है।'],
  [(0, C(180, 90, 84, mix(RD, .8), RD, 3) + tx(180, 20, 'बहुत बड़ा', 14, RD)), (1, C(180, 90, 22, mix(OR, .3), OR, 3) + tx(180, 90, 'छोटा', 12, INK)), (2, C(180, 90, 52, 'none', GR, 5) + tx(292, 90, 'ठीक', 18, GR))], 184),
 cards('जाल से बचें', [('⚠️', 'सदा, कभी नहीं', 'अक्सर गलत', 'सदा और कभी नहीं वाले विकल्प अक्सर गलत होते हैं।'), ('🧠', 'अपना ज्ञान', 'गद्यांश से बाहर न जाएँ', 'अपना ज्ञान न मिलाएँ।'), ('🔤', 'शब्द का अर्थ', 'वाक्य के अनुसार', 'शब्द का अर्थ वाक्य के अनुसार लें।'), ('⚡', 'व्याकरण प्रश्न', 'पहले निपटा लें', 'व्याकरण के प्रश्न पहले निपटा लें।')]),
 quiz('गद्यांश के प्रश्नों का उत्तर कहाँ से देना चाहिए?', ['अपने अनुभव से', 'गद्यांश से', 'अख़बार से', 'अनुमान से'], 1, 'जो गद्यांश में नहीं है, वह उत्तर नहीं है।'),
 remember('पहले प्रश्न, फिर गद्यांश', 'शीर्षक: पूरा सार', 'सदा, केवल: सावधान', 'उत्तर गद्यांश में ही है'), also=['upsssc-pet-data-interpretation-hindi-passage/hindi-unseen-passage-for-upsssc-pet'])
lesson('sanskrit-ctet-uptet-reet/sanskrit-books-and-authors', 'संस्कृत ग्रंथ और रचनाकार',
 cards('कालिदास की रचनाएँ', [('💍', 'अभिज्ञानशाकुन्तलम्', 'नाटक', 'अभिज्ञानशाकुन्तलम्: नाटक।'), ('☁️', 'मेघदूतम्', 'बादल दूत बना', 'मेघदूतम्: बादल दूत बना।'), ('👑', 'रघुवंशम्', 'महाकाव्य', 'रघुवंशम्: महाकाव्य।'), ('🏔️', 'कुमारसम्भवम्', 'महाकाव्य', 'कुमारसम्भवम्: महाकाव्य।')]),
 cards('नाटक', [('💭', 'स्वप्नवासवदत्तम्', 'भास', 'स्वप्नवासवदत्तम्: भास।'), ('🏹', 'उत्तररामचरितम्', 'भवभूति', 'उत्तररामचरितम्: भवभूति।'), ('🛺', 'मृच्छकटिकम्', 'शूद्रक: मिट्टी की गाड़ी', 'मृच्छकटिकम्: शूद्रक। मिट्टी की गाड़ी।'), ('💍', 'मुद्राराक्षसम्', 'विशाखदत्त', 'मुद्राराक्षसम्: विशाखदत्त।')]),
 cards('महाकाव्य, गद्य, कथा', [('⚔️', 'किरातार्जुनीयम्', 'भारवि', 'किरातार्जुनीयम्: भारवि।'), ('🗡️', 'शिशुपालवधम्', 'माघ', 'शिशुपालवधम्: माघ।'), ('📖', 'कादम्बरी, हर्षचरितम्', 'बाणभट्ट', 'कादम्बरी और हर्षचरितम्: बाणभट्ट।'), ('🦊', 'पञ्चतन्त्रम्', 'विष्णुशर्मा', 'पञ्चतन्त्रम्: विष्णुशर्मा।'), ('🐦', 'हितोपदेशः', 'नारायण पण्डित', 'हितोपदेश: नारायण पण्डित।')]),
 cards('शास्त्र', [('🔤', 'अष्टाध्यायी', 'पाणिनि: व्याकरण', 'अष्टाध्यायी: पाणिनि।'), ('📚', 'महाभाष्यम्', 'पतञ्जलि', 'महाभाष्यम्: पतञ्जलि।'), ('🎭', 'नाट्यशास्त्रम्', 'भरतमुनि', 'नाट्यशास्त्रम्: भरतमुनि।'), ('🏔️', 'राजतरङ्गिणी', 'कल्हण: कश्मीर', 'राजतरङ्गिणी: कल्हण।')]),
 quiz('“मृच्छकटिकम्” के रचनाकार:', ['भास', 'शूद्रक', 'माघ', 'दण्डी'], 1, 'मृत् = मिट्टी, शकटिका = छोटी गाड़ी।'),
 remember('कालिदास: शाकुन्तलम्, मेघदूतम्', 'भास: स्वप्नवासवदत्तम्', 'बाणभट्ट: कादम्बरी', 'पाणिनि: अष्टाध्यायी'))

W = 'upsc-capf-paper-2-essay-comprehension/'
lesson(W + 'capf-essay-writing-structure-planning-and-typical-themes', 'Write a Good Essay',
 raw('Shape of an essay', ['Head: one short paragraph. Say what you will say.', 'Body: three or four paragraphs. One idea in each, with an example.', 'Tail: one short paragraph. Look ahead with hope.'],
  [(0, box(100, 10, 160, 34, 'opening', BL, 15)), (1, box(60, 52, 240, 32, 'idea 1 + example', OR, 14) + box(60, 90, 240, 32, 'idea 2 + example', OR, 14) + box(60, 128, 240, 32, 'idea 3 + example', OR, 14)), (2, box(100, 168, 160, 34, 'closing', GR, 15))], 214),
 flow('Before you write: 5 minutes', [('💭', 'Throw ideas on paper', '', 'Throw your ideas on rough paper.'), ('🔢', 'Put them in order', '', 'Put them in order.'), ('⚖️', 'Both sides', 'for and against', 'Think of both sides.'), ('📌', 'One example for each', 'fact, law, name', 'Find one example for each.')]),
 K('Marks go up with', '✂️|Short sentences|\n🔢|Real facts|only if sure\n🧱|One idea, one paragraph|\n✍️|Clean hand|\n🔁|Read once again|spelling'),
 quiz('Each paragraph in the body should have:', ['many ideas', 'one idea', 'only quotes', 'no example'], 1, 'One idea with one example.'),
 remember('Opening, body, closing', '5 minutes to plan', 'Both sides', 'Read it once again'), also=[W + 'capf-argumentative-writing-and-report-writing', 'bank-static-gk-computer-descriptive/descriptive-writing-for-bank-po'])
lesson(W + 'capf-pr-cis-writing-rules-and-a-worked-example', 'How to Write a Précis',
 raw('Make it one third', ['A passage has 300 words. The précis has about 100.', 'Keep the main ideas. Drop examples, repeats and extra words.'],
  [(0, ''.join(L(30, 24 + 14 * i, 150, 24 + 14 * i, MU, 5) for i in range(9)) + tx(90, 160, '300 words', 14, MU)), (1, arr(164, 80, 214, 80, INK, 4) + ''.join(L(230, 60 + 14 * i, 340, 60 + 14 * i, GR, 5) for i in range(3)) + tx(285, 120, '100 words', 14, GR))], 178),
 flow('Steps', [('📖', 'Read twice', '', 'Read it twice.'), ('🖍️', 'Mark main lines', '', 'Mark the main lines.'), ('✍️', 'Write in your own words', 'past tense, third person', 'Write in your own words, in the third person.'), ('🔢', 'Count, cut', '', 'Count the words and cut.'), ('🏷️', 'Give a title', '', 'Give a title.')]),
 versus('Keep or drop?', ('✅', 'Keep'), ('❌', 'Drop'), [('main idea', 'examples', 'Keep the main idea. Drop the examples.'), ('cause and result', 'repeats, quotes', 'Keep cause and result. Drop repeats and quotes.')]),
 quiz('A précis of a 330-word passage should be about:', ['50 words', '110 words', '200 words', '330 words'], 1, 'One third.'),
 remember('One third', 'Own words, third person', 'No new idea of your own', 'Give a title'))
