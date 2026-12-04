#!/usr/bin/env python3
"""Build an exam study book (PDF) from shared chapters + the A2Z Prep question bank.

Usage: python3 tools/books/make_book.py NTPC [NTPC ...]
Output: study-material/<slug>-study-book.pdf
"""
import html, json, os, re, sys, random
import markdown
from pypdf import PdfReader
from playwright.sync_api import sync_playwright

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.dirname(HERE))
D = json.load(open(os.path.join(ROOT, 'tools', 'data.json'), encoding='utf-8'))
G, S, Q, TOP = D['guide'], D['syllabus'], D['questions'], D['topics']
OUT = os.path.join(ROOT, 'tools', 'books', 'out') if os.path.exists(os.path.join(ROOT, 'tools', 'auth.json')) else os.path.join(ROOT, 'study-material')
e = lambda s: html.escape(str(s), quote=True)

import importlib.util
spec = importlib.util.spec_from_file_location('build', os.path.join(ROOT, 'tools', 'build.py'))
B = importlib.util.module_from_spec(spec)
_argv = sys.argv; sys.argv = ['build.py']
spec.loader.exec_module(B)  # reuse SLUG, SHORT, EXSUBJ, pay_range, agefull ... (does not build)
sys.argv = _argv

QA, RE, EN, GA, CO, CD = B.SUBJ[:6]
SUBJ_TITLE = {QA: 'Mathematics', RE: 'General Intelligence & Reasoning', EN: 'English Language', GA: 'General Awareness & Science',
              CO: 'Computer Knowledge', CD: 'Child Development & Pedagogy'}

BOOKS = {
    'NTPC': dict(chapters=['maths_a', 'maths_b', 'reasoning', 'ga1', 'ga5', 'history', 'polity', 'economy', 'science', 'ga2', 'ga3', 'ga4', 'ga6', 'current', 'deeper'],
                 practice={GA: 108, QA: 81, RE: 50},
                 mock=dict(name='Model Paper: CBT 1', time='90 minutes', neg='1/3 mark per wrong answer',
                           parts=[(GA, 40, 'General Awareness'), (QA, 30, 'Mathematics'), (RE, 30, 'General Intelligence & Reasoning')]),
                 focus=[('Mathematics', 'Percentage, profit and loss, time and work, time–speed–distance, mensuration, simplification, ratio, average, SI/CI, number system.'),
                        ('Reasoning', 'Series, coding–decoding, analogy, classification, seating arrangement, blood relations, direction, syllogism, Venn diagrams, calendar and clock.'),
                        ('General Awareness', 'Current affairs is the single biggest block (about 6–13 of 40 in CBT 1 shifts of 2025), then polity, history, geography, science and static GK including railways.')]),
}

COVER = {'NTPC': {
 'Number System': ['Number System'], 'Decimals and Fractions': ['Decimals and Fractions', 'Simplification and Approximation'],
 'LCM and HCF': ['HCF and LCM'], 'Ratio and Proportions': ['Ratio and Proportion', 'Partnership', 'Mixture and Alligation'],
 'Percentage': ['Percentage'], 'Mensuration': ['Mensuration: Plane Figures', 'Mensuration: Solids'],
 'Time and Work': ['Time and Work', 'Pipes and Cisterns'], 'Time and Distance': ['Time, Speed and Distance', 'Problems on Trains', 'Boats and Streams'],
 'Simple and Compound Interest': ['Simple and Compound Interest'], 'Profit and Loss': ['Profit, Loss and Discount'],
 'Elementary Algebra': ['Elementary Algebra', 'Surds and Indices'], 'Geometry and Trigonometry': ['Geometry', 'Trigonometry', 'Heights and Distances'],
 'Elementary Statistics': ['Elementary Statistics', 'Average', 'Data Interpretation'],
 'Analogies': ['Analogy'], 'Completion of Number and Alphabetical Series': ['Series: Numbers, Letters and Mixed', 'The Alphabet: Positions and Pairs', 'Reasoning Patterns in Depth'],
 'Coding and Decoding': ['Coding and Decoding'], 'Mathematical Operations': ['Mathematical Operations'],
 'Similarities and Differences': ['Classification (Odd One Out)', 'Analogy'], 'Relationships': ['Blood Relations'],
 'Analytical Reasoning': ['Seating Arrangement', 'Order and Ranking', 'Direction Sense'], 'Syllogism': ['Syllogism'],
 'Jumbling': ['Jumbling: Words and Logical Order'], 'Venn Diagrams': ['Venn Diagrams (Relationships Between Classes)'], 'Puzzles': ['Puzzles'],
 'Data Sufficiency': ['Data Sufficiency'], 'Statement and Conclusion': ['Statement and Conclusion, Assumption and Course of Action'],
 'Statement and Courses of Action': ['Statement and Conclusion, Assumption and Course of Action'], 'Decision Making': ['Decision Making'],
 'Maps': ['Maps'], 'Interpretation of Graphs': ['Interpretation of Graphs', 'Data Interpretation Formats'],
 'Current Events of National and International Importance': ['Current Affairs: A Framework for the Exam', 'Categories Examiners Use'],
 'Games and Sports': ['Games and Sports', 'Sports in More Depth'], 'Art and Culture of India': ['Art, Culture and Monuments of India', 'Art and Culture in More Depth'],
 'Indian Literature': ['Indian Literature'], 'Monuments and Places of India': ['Art, Culture and Monuments of India'],
 'General Science and Life Science (up to Class 10 CBSE)': ['Motion, Force and Laws of Motion', 'Matter and Its Nature', 'The Cell', 'Life Processes'],
 'History of India and Freedom Struggle': ['Prehistoric India and the Indus Valley Civilisation', 'The Mauryan Empire', 'The Delhi Sultanate', 'The Mughal Empire', 'The Revolt of 1857', 'The Gandhian Era, 1915–1947'],
 'Physical, Social and Economic Geography of India and World': ['Indian Geography', 'World Geography', 'States and Union Territories', 'World Geography: Countries and Features'],
 'Indian Polity and Governance: Constitution and Political System': ['Making of the Constitution', 'Fundamental Rights (Part III, Articles 12–35)', 'Parliament', 'The Judiciary'],
 'General Scientific and Technological Developments, including Space and Nuclear Programmes of India': ['Science and Technology: Space and Nuclear Programmes'],
 'UN and Other Important World Organisations': ['UN and World Organisations', 'International Groupings and Indices'], 'Environmental Issues concerning India and the World': ['Environment'],
 'Basics of Computers and Computer Applications': ['Computer Basics'], 'Common Abbreviations': ['Common Abbreviations'],
 'Transport Systems in India': ['Transport Systems in India', 'Indian Railways GK'], 'Indian Economy': ['Indian Economy'],
 'Famous Personalities of India and the World': ['Famous Personalities'], 'Flagship Government Programmes': ['Flagship Government Programmes'],
 'Flora and Fauna of India': ['Flora and Fauna of India'], 'Important Government and Public Sector Organisations of India': ['Important Government and Public Sector Organisations'],
}}
# question-bank topic -> book section (proves the notes cover every topic the practice/mock questions test)
TOPIC_MAP = {
 'Computer basics': 'Computer Basics', 'Cyber security': 'Computer Basics', 'Input and output devices': 'Computer Basics', 'Internet': 'Computer Basics', 'Memory and storage': 'Computer Basics',
 'Art and culture': 'Art, Culture and Monuments of India', 'Awards': 'Static GK', 'Biology': 'The Cell', 'Books and authors': 'Indian Literature', 'Chemistry': 'Chemical Reactions and Equations',
 'Economy and banking': 'Indian Economy', 'Geography': 'Indian Geography', 'History': 'The Gandhian Era, 1915–1947', 'Physics': 'Light: Reflection and Refraction', 'Polity': 'Parliament', 'Sports': 'Games and Sports',
 'Algebra': 'Elementary Algebra', 'Average': 'Average', 'Boats and streams': 'Boats and Streams', 'Data interpretation': 'Data Interpretation', 'Geometry': 'Geometry', 'HCF and LCM': 'HCF and LCM',
 'Heights and distances': 'Heights and Distances', 'Mensuration': 'Mensuration: Plane Figures', 'Mixture and alligation': 'Mixture and Alligation', 'Number series': 'Number Series',
 'Number system': 'Number System', 'Partnership': 'Partnership', 'Percentage': 'Percentage', 'Pipes and cisterns': 'Pipes and Cisterns', 'Problems on ages': 'Problems on Ages',
 'Profit, loss and discount': 'Profit, Loss and Discount', 'Ratio and proportion': 'Ratio and Proportion', 'Simple and compound interest': 'Simple and Compound Interest',
 'Simplification': 'Simplification and Approximation', 'Statistics': 'Elementary Statistics', 'Time and work': 'Time and Work', 'Time, speed and distance': 'Time, Speed and Distance', 'Trigonometry': 'Trigonometry',
 'Alphabet test': 'The Alphabet: Positions and Pairs', 'Analogy': 'Analogy', 'Blood relations': 'Blood Relations', 'Classification': 'Classification (Odd One Out)', 'Clock and calendar': 'Calendar',
 'Coding-decoding': 'Coding and Decoding', 'Cube and dice': 'Cubes and Dice', 'Dictionary order': 'Jumbling: Words and Logical Order', 'Direction sense': 'Direction Sense',
 'Mathematical operations': 'Mathematical Operations', 'Mirror and water image': 'Mirror Images, Water Images, Paper Folding and Embedded Figures', 'Missing number': 'Series: Numbers, Letters and Mixed',
 'Number and alphabet series': 'Series: Numbers, Letters and Mixed', 'Order and ranking': 'Order and Ranking', 'Puzzles': 'Puzzles', 'Seating arrangement': 'Seating Arrangement',
 'Statement and assumption': 'Statement and Conclusion, Assumption and Course of Action', 'Statement and conclusion': 'Statement and Conclusion, Assumption and Course of Action',
 'Syllogism': 'Syllogism', 'Venn diagram': 'Venn Diagrams (Relationships Between Classes)', 'Inequality': 'Syllogism', 'Paper folding': 'Mirror Images, Water Images, Paper Folding and Embedded Figures',
 'Counting figures': 'Counting Figures', 'Number test': 'Number System', 'Permutation and combination': 'Probability (Basics)', 'Probability': 'Probability (Basics)',
 'Quadratic equations': 'Elementary Algebra', 'Surds and indices': 'Surds and Indices', 'Simplification and approximation': 'Simplification and Approximation',
}

BOOKS['NTPC'].update(
    analysis='<p>Recent RRB NTPC papers follow a steady pattern. In General Awareness, current events take the largest share (about 10–12 of 40 questions in CBT 1), followed by general science (about 7–8), history (5–6), static GK such as awards, books, days and sports (5–7), geography (3–4), polity, economy, science and technology and computers (2–3 each), and one question each on art and culture, literature, monuments, world organisations, environment and famous personalities. In Mathematics, nearly every shift has questions on percentage, profit and loss, simple and compound interest, ratio, time and work, time and distance, mensuration, number system, simplification and data interpretation, with one or two from algebra, geometry, trigonometry and statistics. In Reasoning, series, coding–decoding, analogy, classification, blood relations, direction, ranking, syllogism, Venn diagrams, calendar and clock, and a seating or puzzle set appear in almost every shift.</p>',
    plan=[('Week', 'Mathematics', 'Reasoning', 'General Awareness'),
          ('1', 'Number system, HCF–LCM, simplification', 'Alphabet test, analogy, classification', 'Ancient and medieval history'),
          ('2', 'Percentage, profit–loss–discount', 'Series, coding–decoding', 'Modern history and freedom struggle'),
          ('3', 'SI–CI, ratio, partnership, average, ages', 'Blood relations, direction, ranking', 'Polity'),
          ('4', 'Time and work, pipes, mixtures', 'Seating arrangement, puzzles', 'Geography (India and world)'),
          ('5', 'Time–speed–distance, trains, boats', 'Syllogism, Venn diagrams, statements', 'Economy and schemes'),
          ('6', 'Mensuration, algebra, geometry', 'Calendar, clock, dice, figures', 'Physics, chemistry'),
          ('7', 'Trigonometry, statistics, data interpretation', 'Mixed practice sets', 'Biology, static GK, railways, computers'),
          ('8', 'Practice sets and model paper', 'Practice sets and model paper', 'Current affairs (last 6–8 months) revision')],
    strategy=['Negative marking is {NEG}: attempt a question only if you can eliminate at least two options.',
              'Do General Awareness first (fast, no calculation), then Reasoning, then Mathematics.',
              'Do not spend more than 60–70 seconds on any question in the first round; mark it and return.',
              'Keep the last 5 minutes to review marked questions.'])

BOOKS['CHSL'] = dict(
    chapters=['english', 'maths_a', 'maths_b', 'maths_c', 'reasoning', 'reasoning_nv', 'history', 'polity', 'economy', 'ga1', 'ga5',
              'neighbours', 'science', 'ga3', 'ga4', 'ga6', 'ga2', 'computer', 'current'],
    focus=[('English', 'Error spotting, fill in the blanks, synonyms and antonyms, idioms, one-word substitution, voice, narration, cloze and comprehension.'),
           ('Quantitative Aptitude', 'Geometry, mensuration, trigonometry and algebra carry more weight than in railway papers; percentage, profit and loss, SI–CI, time–work and time–distance appear every shift; one DI set.'),
           ('General Intelligence', 'Analogy, classification, series, coding–decoding and blood relations, plus figure-based questions: mirror images, paper folding, embedded figures and counting figures.'),
           ('General Awareness', 'History, polity, geography and science dominate (static GK), with a smaller share of current affairs than railway papers.')],
    analysis='<p>Recent SSC CHSL Tier 1 papers are evenly split: 25 questions each in English, General Intelligence, Quantitative Aptitude and General Awareness. In English, nearly every shift has two or three questions each on synonyms, antonyms, idioms, one-word substitution, spelling and error spotting, one or two on voice, narration and sentence improvement, a cloze passage of five blanks and a short comprehension passage. In Quantitative Aptitude, geometry, mensuration, trigonometry and algebra together supply about a third of the questions, alongside percentage, profit and loss, interest, ratio, time and work, time and distance, averages and a data-interpretation set. In General Intelligence, verbal and number questions (analogy, classification, series, coding, blood relations, direction, order) mix with non-verbal ones (mirror and water images, paper folding, embedded figures, counting figures, figure series). General Awareness leans on static knowledge: history and polity (four or five questions each), geography and general science (about five each), economy, art and culture, sports, awards, books and important days, with only three or four current-affairs questions. Tier 2 asks harder versions of the same topics and adds a qualifying Computer Knowledge module.</p>',
    plan=[('Week', 'English', 'Quantitative Aptitude', 'Reasoning', 'General Awareness'),
          ('1', 'Parts of speech, nouns, pronouns, articles', 'Number system, HCF–LCM, simplification, surds', 'Analogy, classification, series', 'Ancient and medieval history'),
          ('2', 'Tenses, subject–verb agreement, error spotting', 'Percentage, profit and loss, discount', 'Coding–decoding, operations, alphabet', 'Modern history, neighbours'),
          ('3', 'Adjectives, prepositions, conjunctions', 'SI–CI, ratio, partnership, mixtures, average', 'Blood relations, direction, ranking', 'Polity'),
          ('4', 'Voice and narration', 'Time and work, time–speed–distance', 'Syllogism, Venn, statements', 'Geography of India and the world'),
          ('5', 'Synonyms, antonyms, one-word substitution', 'Algebra, linear graphs', 'Figure series, analogy, classification', 'Economy and schemes'),
          ('6', 'Idioms, spelling, confused words', 'Geometry: triangles, circles', 'Mirror images, paper folding, embedded figures', 'Physics and chemistry'),
          ('7', 'Rearrangement, cloze, comprehension', 'Mensuration, trigonometry', 'Cubes, dice, counting figures, puzzles', 'Biology, static GK, culture'),
          ('8', 'Full-length mixed revision', 'Statistics, DI, mixed revision', 'Mixed revision', 'Current affairs revision; computers for Tier 2')],
    strategy=['Negative marking in Tier 1 is {NEG}: attempt a question only if you can eliminate at least two options.',
              'Start with General Awareness (about 8–10 minutes), then English, then Reasoning, and keep the most time for Quantitative Aptitude.',
              'Tier 1 is 100 questions in 60 minutes: about 36 seconds per question. Do not stay on any question for more than a minute in the first round.',
              'In English, read the whole cloze or comprehension passage once before answering; in Mathematics, use option values and substitution for algebra and trigonometry.',
              'Keep the last 5 minutes to review marked questions.'])

COVER['CHSL'] = {
 'Spot the Error': ['Spotting Errors: A Method', 'Subject–Verb Agreement', 'Verbs, Tenses and Their Uses'],
 'Fill in the Blanks': ['Sentence Improvement and Fill in the Blanks', 'Prepositions', 'Articles'],
 'Synonyms and Homonyms': ['Vocabulary: Synonyms and Antonyms'], 'Antonyms': ['Vocabulary: Synonyms and Antonyms'],
 'Spellings and Detecting Mis-spelt Words': ['Spelling'], 'Idioms and Phrases': ['Idioms and Phrases'],
 'One-word Substitution': ['One-Word Substitution'], 'Improvement of Sentences': ['Sentence Improvement and Fill in the Blanks', 'Adjectives and Adverbs'],
 'Active and Passive Voice': ['Active and Passive Voice'], 'Direct and Indirect Narration': ['Direct and Indirect Speech'],
 'Shuffling of Sentence Parts': ['Sentence Rearrangement'], 'Shuffling of Sentences in a Passage': ['Sentence Rearrangement'],
 'Cloze Passage': ['Cloze Passages'], 'Comprehension Passage': ['Reading Comprehension'],
 'Semantic Analogy': ['Analogy'], 'Symbolic and Number Analogy': ['Analogy', 'Symbolic and Numerical Operations'],
 'Figural Analogy': ['Figural Analogy, Classification and Series'], 'Semantic Classification': ['Classification (Odd One Out)'],
 'Symbolic and Number Classification': ['Classification (Odd One Out)', 'Symbolic and Numerical Operations'], 'Figural Classification': ['Figural Analogy, Classification and Series'],
 'Semantic Series': ['Series: Numbers, Letters and Mixed'], 'Number Series': ['Series: Numbers, Letters and Mixed', 'Number Series'],
 'Figural Series': ['Figural Analogy, Classification and Series'], 'Symbolic Operations and Numerical Operations': ['Mathematical Operations', 'Symbolic and Numerical Operations'],
 'Trends': ['Word Building and Trends'], 'Space Orientation': ['Space Orientation and Visualisation', 'Direction Sense'],
 'Venn Diagrams': ['Venn Diagrams (Relationships Between Classes)'], 'Drawing Inferences': ['Critical Thinking and Problem Solving', 'Statement and Conclusion, Assumption and Course of Action'],
 'Punched Hole, Pattern Folding and Unfolding': ['Pattern Folding, Punched Holes and Figure Completion', 'Mirror Images, Water Images, Paper Folding and Embedded Figures'],
 'Figural Pattern Folding and Completion': ['Pattern Folding, Punched Holes and Figure Completion', 'Cubes and Dice'],
 'Embedded Figures': ['Embedded and Hidden Figures'], 'Critical Thinking': ['Critical Thinking and Problem Solving'],
 'Problem Solving': ['Critical Thinking and Problem Solving', 'Puzzles', 'Seating Arrangement'], 'Emotional Intelligence': ['Emotional and Social Intelligence'],
 'Social Intelligence': ['Emotional and Social Intelligence'], 'Word Building': ['Word Building and Trends'], 'Coding and Decoding': ['Coding and Decoding'],
 'Number Systems: whole numbers, decimals, fractions and relationships between numbers': ['Number System', 'Decimals and Fractions', 'HCF and LCM'],
 'Percentage, Ratio and Proportion, Square Roots, Averages': ['Percentage', 'Ratio and Proportion', 'Simplification and Approximation', 'Average'],
 'Simple and Compound Interest, Profit and Loss, Discount': ['Simple and Compound Interest', 'Profit, Loss and Discount'],
 'Partnership Business, Mixture and Alligation': ['Partnership', 'Mixture and Alligation'],
 'Time and Distance, Time and Work': ['Time, Speed and Distance', 'Time and Work'],
 'Algebra: identities, elementary surds, graphs of linear equations': ['Elementary Algebra', 'Algebra: Identities, Surds and Graphs of Linear Equations'],
 'Geometry: triangles and their centres, congruence and similarity, circles, chords, tangents': ['Geometry', 'Triangles: Centres, Congruence and Similarity', 'Circles: Chords, Tangents and Angles'],
 'Mensuration: plane figures, prisms, cones, cylinders, spheres, pyramids': ['Mensuration: Plane Figures', 'Mensuration: Solids', 'More Mensuration: Prisms, Pyramids and Frustums'],
 'Trigonometry: ratios, complementary angles, identities, heights and distances': ['Trigonometry', 'Trigonometry: Identities and Complementary Angles', 'Heights and Distances'],
 'Statistical Charts: tables, histogram, frequency polygon, bar diagram, pie chart': ['Statistical Charts', 'Data Interpretation'],
 'Current Events': ['Current Affairs: A Framework for the Exam'], 'Environment and its Application to Society': ['Environment', 'Ecology and Environment (Life Science)', 'Everyday Chemistry and the Environment'],
 'Everyday Science (Scientific Aspect of Everyday Observation)': ['Motion, Force and Laws of Motion', 'Light: Reflection and Refraction', 'Acids, Bases and Salts', 'Health, Disease and Nutrition'],
 'History of India and Neighbouring Countries': ['Prehistoric India and the Indus Valley Civilisation', 'The Mughal Empire', 'The Gandhian Era, 1915–1947', 'History and Culture of the Neighbours'],
 'Culture of India and Neighbouring Countries': ['Art, Culture and Monuments of India', 'Art and Culture in More Depth', 'History and Culture of the Neighbours'],
 'Geography of India and Neighbouring Countries': ['Indian Geography', 'River Systems', 'Geography of the Neighbours', 'Borders and Boundary Lines'],
 'Economic Scene and General Policy': ['Basic Concepts', 'Money and Banking', 'Government Schemes: Economic and Social', 'Making of the Constitution', 'Parliament'],
 'Scientific Research': ['Science and Technology: Space and Nuclear Programmes', 'Scientists and Discoveries'],
 'Computer Basics: organisation, CPU, input and output devices, memory, keyboard shortcuts': ['Computer Organisation', 'Computer Basics', 'Common Keyboard Shortcuts'],
 'Software: Windows, MS Word, Excel and PowerPoint': ['Software and Operating Systems', 'MS Word in Detail', 'MS Excel in Detail', 'MS PowerPoint and Other Office Programs'],
 'Internet and Email': ['Internet and Email'], 'Networking and Cyber Security': ['Networking and Cyber Security'],
}
TOPIC_MAP.update({
 'Active and passive voice': 'Active and Passive Voice', 'Antonyms': 'Vocabulary: Synonyms and Antonyms', 'Synonyms': 'Vocabulary: Synonyms and Antonyms',
 'Cloze test': 'Cloze Passages', 'Direct and indirect speech': 'Direct and Indirect Speech', 'Error spotting': 'Spotting Errors: A Method',
 'Fill in the blanks': 'Sentence Improvement and Fill in the Blanks', 'Idioms and phrases': 'Idioms and Phrases', 'One-word substitution': 'One-Word Substitution',
 'Reading comprehension': 'Reading Comprehension', 'Sentence improvement': 'Sentence Improvement and Fill in the Blanks', 'Sentence rearrangement': 'Sentence Rearrangement',
 'Spelling': 'Spelling', 'MS Office': 'MS Word in Detail', 'Number system (computer)': 'Computer Organisation', 'Shortcuts': 'Common Keyboard Shortcuts',
})



BOOKS['GD'] = dict(
    chapters=['reasoning', 'reasoning_nv', 'gd_extra', 'maths_a', 'maths_b', 'history', 'polity', 'economy', 'ga1', 'ga5', 'neighbours',
              'science', 'ga3', 'ga6', 'ga2', 'current', 'english', 'hindi'],
    focus=[('General Intelligence & Reasoning', 'Odd one out and number series (3–4 questions each), coding–decoding (2–3), and one or two each of analogy, seating, syllogism, missing term and figure completion; occasionally Venn diagrams, paper folding, mirror images and hidden figures.'),
           ('General Knowledge & Awareness', 'Static GK (5–6), science (4–5), current affairs (4–5), history (3–5), geography (3–4) and polity (2–3).'),
           ('Elementary Mathematics', 'Profit and loss, ratio and proportion and data interpretation (2–3 each), with one or two each from percentage, interest, average, time–speed–distance, time and work, simplification, number system and mensuration.'),
           ('English / Hindi', 'Comprehension and fill in the blanks (4–5 each), error detection and sentence improvement (2–3 each), and one or two each of synonyms, antonyms, idioms, one-word substitution and spelling.')],
    analysis='<p>The SSC GD computer-based exam has 80 questions in four equal sections of 20, at Class 10 level, in 60 minutes. Topic-wise analyses of previous papers show a steady pattern. Reasoning leans on classification (odd one out), number series and coding–decoding, with a mix of verbal and figure-based questions. General Knowledge is mostly static: general knowledge facts, science, history and geography, with a smaller share of current affairs and polity. Mathematics is entirely arithmetic: profit and loss, ratio, percentage, interest, average, time and work, time and distance, mensuration and a small data-interpretation question; there is no algebra, geometry or trigonometry in the syllabus. In the language section, comprehension and fill-in-the-blanks carry the most marks. Because every section has equal weight and the questions are straightforward, accuracy and speed matter more than depth: about 45 seconds per question.</p>',
    plan=[('Week', 'Reasoning', 'Mathematics', 'General Knowledge', 'English / Hindi'),
          ('1', 'Alphabet, analogy, odd one out', 'Number system, simplification, HCF–LCM', 'Ancient and medieval history', 'Parts of speech / संज्ञा–सर्वनाम'),
          ('2', 'Number and letter series, coding', 'Percentage, profit and loss', 'Modern history, freedom struggle', 'Tenses, agreement / लिंग–वचन, कारक'),
          ('3', 'Blood relations, direction, ranking', 'Ratio, average, interest', 'Polity and Constitution', 'Error spotting / संधि'),
          ('4', 'Syllogism, Venn diagrams, missing term', 'Time and work, time–distance', 'Geography of India and neighbours', 'Fill in the blanks / समास'),
          ('5', 'Mirror images, paper folding, hidden figures', 'Mensuration', 'Physics and chemistry', 'Synonyms, antonyms / पर्यायवाची–विलोम'),
          ('6', 'Figure series and completion, visual memory', 'Data interpretation', 'Biology, static GK, sports', 'Idioms, one word / मुहावरे'),
          ('7', 'Seating, puzzles, cubes and dice', 'Mixed revision', 'CAPF and defence, economy, schemes', 'Comprehension, cloze / वर्तनी, वाक्य शुद्धि'),
          ('8', 'Mixed practice sets', 'Mixed practice sets', 'Current affairs revision (last 6 months)', 'Mixed revision')],
    strategy=['Negative marking is {NEG}: attempt a question only if you can eliminate at least two options.',
              '80 questions in 60 minutes is 45 seconds a question. Do General Knowledge first (fast), then English or Hindi, then Reasoning, and keep the most time for Mathematics.',
              'Do not stay on any question for more than a minute in the first round; mark it and return.',
              'Prepare for the race alongside the written exam: the PET (men 5 km in 24 minutes, women 1.6 km in 8 minutes) is qualifying and many candidates fail it.',
              'Keep the last 5 minutes to review marked questions.'])

COVER['GD'] = {
 'Analogies, similarities and differences': ['Analogy', 'Classification (Odd One Out)', 'Figural Analogy, Classification and Series'],
 'Spatial visualisation and orientation': ['Space Orientation and Visualisation', 'Direction Sense', 'Mirror Images, Water Images, Paper Folding and Embedded Figures'],
 'Visual memory, discrimination, observation': ['Visual Memory, Discrimination and Observation', 'Embedded and Hidden Figures', 'Counting Figures'],
 'Relationship concepts, arithmetical reasoning and figural classification': ['Blood Relations', 'Symbolic and Numerical Operations', 'Mathematical Operations', 'Figural Analogy, Classification and Series'],
 'Arithmetic number series, non-verbal series': ['Series: Numbers, Letters and Mixed', 'Number Series', 'Figural Analogy, Classification and Series'],
 'Coding and decoding': ['Coding and Decoding'],
 'Current events': ['Current Affairs: A Framework for the Exam', 'Central Armed Police Forces and Defence'],
 'India and its neighbouring countries: sports, history, culture, geography': ['Games and Sports', 'History and Culture of the Neighbours', 'Geography of the Neighbours', 'Art, Culture and Monuments of India', 'Indian Geography', 'The Gandhian Era, 1915–1947'],
 'Economic scene, general policy': ['Basic Concepts', 'Money and Banking', 'Government Schemes: Economic and Social'],
 'Indian Constitution': ['Making of the Constitution', 'Fundamental Rights (Part III, Articles 12–35)', 'Parliament', 'Important Articles at a Glance'],
 'Scientific research': ['Science and Technology: Space and Nuclear Programmes', 'Scientists and Discoveries'],
 'Number systems, whole numbers, decimals and fractions': ['Number System', 'Decimals and Fractions'],
 'Fundamental arithmetical operations': ['Simplification and Approximation', 'HCF and LCM', 'Calculation Techniques'],
 'Percentages, ratio and proportion, averages': ['Percentage', 'Ratio and Proportion', 'Average'],
 'Interest, profit and loss, discount': ['Simple and Compound Interest', 'Profit, Loss and Discount'],
 'Mensuration': ['Mensuration: Plane Figures', 'Mensuration: Solids'],
 'Time and distance, ratio and time, time and work': ['Time, Speed and Distance', 'Time and Work', 'Pipes and Cisterns'],
 'Basic comprehension and grammar: synonyms, antonyms, fill in the blanks, error detection, sentence improvement, idioms, one-word substitution, spellings': [
     'Reading Comprehension', 'Vocabulary: Synonyms and Antonyms', 'Sentence Improvement and Fill in the Blanks', 'Spotting Errors: A Method', 'Idioms and Phrases', 'One-Word Substitution', 'Spelling',
     'पर्यायवाची शब्द', 'विलोम शब्द', 'मुहावरे और लोकोक्तियाँ', 'वाक्यांश के लिए एक शब्द', 'वर्तनी और वाक्य शुद्धि'],
}


# ---- NDA & CDS: one book in three volumes
_NC_ABOUT = 'This is one of three volumes of the A2Z Prep NDA &amp; CDS book. The two UPSC defence exams share English and General Knowledge, and CDS Elementary Mathematics is the arithmetic, algebra, geometry and trigonometry part of the NDA mathematics course, so one book serves both.'
BOOKS['NDA-A'] = dict(exams=['NDA', 'CDS'], title='NDA & CDS', vol='Volume A: Mathematics', file='nda-cds-study-book-vol-a-mathematics',
    sections={'NDA': ['Paper I: Mathematics'], 'CDS': ['Elementary Mathematics (IMA, INA, AFA only)']},
    subjects=['Quantitative Aptitude', 'Mathematics'], weight_keys=['Mathematics'],
    chapters=['maths_a', 'maths_b', 'maths_c', 'nda_m1', 'nda_m2', 'nda_m3', 'nda_m4', 'nda_m5'],
    about=_NC_ABOUT + ' Volume A covers all the mathematics: CDS Elementary Mathematics (Class 10 level) and NDA Paper I (Class 11–12 level).',
    howto='<ul><li><b>CDS candidates (IMA, INA, AFA):</b> read the arithmetic, algebra, geometry, mensuration, trigonometry and statistics chapters (the first part of Part 2). The NDA chapters are not needed for CDS, though the sets and quadratic-equations sections help with CDS algebra.</li><li><b>NDA candidates:</b> read everything. The Class 10 chapters are the base that NDA Paper I builds on, and NDA also asks a few arithmetic questions.</li><li>NDA Paper I has 120 questions in 150 minutes with negative marking. Probability and statistics, trigonometry, and vectors with 3-D geometry carry the most marks; start there.</li><li>Practise each chapter on www.a2zprep.in (NDA and CDS practice pages) the same day you read it.</li></ul>')
BOOKS['NDA-B'] = dict(exams=['NDA', 'CDS'], title='NDA & CDS', vol='Volume B: English', file='nda-cds-study-book-vol-b-english',
    sections={'NDA': ['Paper II Part A: English'], 'CDS': ['English']},
    subjects=['English'], weight_keys=['English'], chapters=['english'],
    about=_NC_ABOUT + ' Volume B covers English for NDA Paper II (Part A, 200 marks) and the CDS English paper (100 marks).',
    howto='<ul><li>CDS English gives the most weight to vocabulary (about a quarter of the paper), then grammar, comprehension, error spotting, ordering of sentences and cloze tests. NDA English tests the same skills in 50 questions.</li><li>Read the grammar chapters first (parts of speech to conjunctions), then the error-spotting method, then vocabulary. Learn ten new words and two idioms a day.</li><li>For ordering of words and sentences, find the subject and verb first, then attach the rest; for sentence ordering, find the opening sentence (no pronoun or connector) and link by pronouns and time words.</li><li>Practise on www.a2zprep.in (NDA and CDS practice pages).</li></ul>')
BOOKS['NDA-C'] = dict(exams=['NDA', 'CDS'], title='NDA & CDS', vol='Volume C: General Knowledge', file='nda-cds-study-book-vol-c-general-knowledge',
    sections={'NDA': ['Paper II Part B: General Knowledge'], 'CDS': ['General Knowledge']},
    subjects=['General Awareness', 'Physics'], weight_keys=['GK', 'General Knowledge'],
    chapters=['science', 'physics_plus', 'history', 'polity', 'economy', 'ga1', 'ga5', 'neighbours', 'ga3', 'ga6', 'defence', 'current'],
    about=_NC_ABOUT + ' Volume C covers General Knowledge for NDA Paper II (Part B, 400 marks) and the CDS General Knowledge paper (100 marks).',
    howto='<ul><li>In NDA GK, physics carries about 25% of the marks, history and geography about 20% each, chemistry 15%, general science and current events about 10% each. Read the science chapters first.</li><li>In CDS GK, science is the largest share (about 29%), then geography, history, current affairs, polity and economy.</li><li>The Physics for NDA and CDS chapter covers the everyday devices named in the NDA syllabus (siphon, thermos flask, periscope, fuse and others), which are asked almost every year.</li><li>Read the Defence Awareness chapter before the SSB as well; the interviewing officer expects you to know the basics of the service you are joining.</li><li>Follow current affairs for the last 8–10 months from a monthly source, using the framework in the last chapter.</li></ul>')

COVER['NDA'] = {
 'Algebra: sets, relations, complex numbers, quadratic equations, binomial theorem, logarithms': ['Sets, Relations and Functions', 'Complex Numbers', 'Quadratic Equations', 'Sequences and Series', 'Permutations and Combinations', 'Binomial Theorem', 'Logarithms', 'Number Systems: Binary and Decimal'],
 'Matrices and determinants': ['Matrices', 'Determinants'],
 'Trigonometry, inverse trigonometric functions, heights and distances': ['Trigonometric Ratios, Identities and Equations', 'Inverse Trigonometric Functions', 'Properties of Triangles', 'Heights and Distances'],
 'Analytical geometry of two and three dimensions': ['Coordinate Geometry: Points and Straight Lines', 'Circles and Conic Sections', 'Three-Dimensional Geometry'],
 'Differential calculus and integral calculus, differential equations': ['Limits and Continuity', 'Differentiation', 'Applications of Derivatives', 'Integration', 'Definite Integrals and Area', 'Differential Equations'],
 'Vector algebra': ['Vector Algebra'],
 'Statistics and probability': ['Statistics: Measures of Central Tendency', 'Measures of Dispersion, Correlation and Regression', 'Probability', 'Random Variables and the Binomial Distribution'],
 'Grammar and usage, vocabulary, comprehension and cohesion in extended text': ['Parts of Speech', 'Verbs, Tenses and Their Uses', 'Subject–Verb Agreement', 'Spotting Errors: A Method', 'Vocabulary: Synonyms and Antonyms', 'Idioms and Phrases', 'Reading Comprehension', 'Cloze Passages', 'Sentence Rearrangement'],
 'Physics': ['Motion, Force and Laws of Motion', 'Matter, Density and Pressure', 'Forces, Equilibrium and Simple Machines', 'Heat in Everyday Devices', 'Sound, Light and Instruments', 'Magnetism and Electricity in Daily Use', 'Electricity'],
 'Chemistry': ['Matter and Its Nature', 'Structure of the Atom and the Periodic Table', 'Chemical Reactions and Equations', 'Acids, Bases and Salts', 'Metals and Non-metals', 'Carbon and Its Compounds'],
 'General Science': ['The Cell', 'Life Processes', 'Health, Disease and Nutrition', 'The Human Body: Systems in Brief'],
 'History, freedom movement': ['Prehistoric India and the Indus Valley Civilisation', 'The Mughal Empire', 'The Revolt of 1857', 'The National Movement, 1885–1919', 'The Gandhian Era, 1915–1947', 'Making of the Constitution'],
 'Geography': ['Indian Geography', 'World Geography', 'River Systems', 'Physical Geography of the World'],
 'Current events': ['Current Affairs: A Framework for the Exam', 'Gallantry Awards, Wars and Operations', 'Weapons, Platforms and Exercises'],
}
COVER['CDS'] = {
 'Understanding of English and workmanlike use of words: vocabulary, grammar, spotting errors, sentence arrangement, cloze, comprehension': ['Vocabulary: Synonyms and Antonyms', 'Parts of Speech', 'Spotting Errors: A Method', 'Sentence Rearrangement', 'Cloze Passages', 'Reading Comprehension', 'One-Word Substitution', 'Idioms and Phrases'],
 'Current events and everyday scientific observation': ['Current Affairs: A Framework for the Exam', 'Heat in Everyday Devices', 'Everyday Chemistry and the Environment', 'The Armed Forces: Structure, Ranks and Commands'],
 'History of India, geography, polity and economy': ['The Mughal Empire', 'The Gandhian Era, 1915–1947', 'Indian Geography', 'Parliament', 'Fundamental Rights (Part III, Articles 12–35)', 'Basic Concepts', 'Money and Banking'],
 'General science': ['Motion, Force and Laws of Motion', 'Acids, Bases and Salts', 'Life Processes', 'Health, Disease and Nutrition'],
 'Arithmetic: number system, HCF and LCM, ratio and proportion, percentage, interest, profit and loss, time and work, time and distance': ['Number System', 'HCF and LCM', 'Ratio and Proportion', 'Percentage', 'Simple and Compound Interest', 'Profit, Loss and Discount', 'Time and Work', 'Time, Speed and Distance'],
 'Algebra: factorisation, linear equations, quadratic equations, set language': ['Elementary Algebra', 'Algebra: Identities, Surds and Graphs of Linear Equations', 'Quadratic Equations', 'Sets, Relations and Functions'],
 'Trigonometry, heights and distances': ['Trigonometry', 'Trigonometry: Identities and Complementary Angles', 'Heights and Distances'],
 'Geometry: lines, angles, triangles, circles, quadrilaterals': ['Geometry', 'Triangles: Centres, Congruence and Similarity', 'Circles: Chords, Tangents and Angles'],
 'Mensuration': ['Mensuration: Plane Figures', 'Mensuration: Solids', 'More Mensuration: Prisms, Pyramids and Frustums'],
 'Statistics': ['Elementary Statistics', 'Statistical Charts', 'Statistics: Measures of Central Tendency'],
}
TOPIC_MAP.update({
 'Analytical geometry': 'Coordinate Geometry: Points and Straight Lines', 'Binomial theorem': 'Binomial Theorem', 'Complex numbers': 'Complex Numbers',
 'Differential calculus': 'Differentiation', 'Integral calculus': 'Integration', 'Logarithms': 'Logarithms', 'Sets and relations': 'Sets, Relations and Functions',
 'Calculus': 'Differentiation', 'Matrices and determinants': 'Determinants', 'Indices': 'Surds and Indices', 'Simple interest': 'Simple and Compound Interest',
 'Prepositions': 'Prepositions', 'Spotting errors': 'Spotting Errors: A Method', 'Idioms': 'Idioms and Phrases', 'Ordering of words': 'Sentence Rearrangement',
 'Defence': 'The Armed Forces: Structure, Ranks and Commands', 'Economy': 'Basic Concepts', 'General science': 'Health, Disease and Nutrition',
 'Modern Indian history': 'The Gandhian Era, 1915–1947',
})

# ------------------------------------------------------------------ helpers
def md(text):
    return markdown.markdown(text, extensions=['tables', 'admonition', 'sane_lists'])


def opt_html(q):
    L = 'ABCDE'
    return '<ol class="opts">' + ''.join(f'<li><b>({L[i]})</b> {e(o)}</li>' for i, o in enumerate(q['o'])) + '</ol>'


def qtext(q):
    return e(q['q']).replace('\n', '<br>').replace('&lt;u&gt;', '<u>').replace('&lt;/u&gt;', '</u>')


def q_block(q, n):
    return f'<div class="q"><p><b>Q{n}.</b> {qtext(q)}</p>{opt_html(q)}</div>'


def sol_block(q, n):
    L = 'ABCDE'
    extra = ''
    if q.get('sc'):
        extra += f' <span class="sc"><b>Shortcut:</b> {e(q["sc"])}</span>'
    if q.get('tr'):
        extra += f' <span class="tr"><b>Trap:</b> {e(q["tr"])}</span>'
    return f'<div class="sol"><b>Q{n}. ({L[q["a"]]})</b> {e(q["m"])}{extra}</div>'


def pick(code, subj, n, exclude, seed):
    pool = [q for q in Q if code in q['ex'] and q['s'] == subj and q['id'] not in exclude]
    # keep passage sets together and order by topic for practice
    random.Random(seed).shuffle(pool)
    out, seen_sets = [], set()
    for q in pool:
        if len(out) >= n:
            break
        if q.get('set'):
            if q['set'] in seen_sets:
                continue
            grp = [x for x in Q if x.get('set') == q['set'] and code in x['ex']]
            if len(out) + len(grp) > n:
                continue
            seen_sets.add(q['set']); out += grp
        else:
            out.append(q)
    return out


# ------------------------------------------------------------------ exam part (generated from site data)
def exam_part(code, cfg):
    g, s = G[code], S[code]
    name = B.SHORT[code]
    posts = ''.join(f'<tr><td>{e(p[0])}</td><td>{e(p[1])}</td><td>{e(p[2])}</td><td>{e(p[3])}</td></tr>' for p in g['posts'])
    stages = ''
    for st in s['stages']:
        rows = ''.join(f'<tr><td>{e(r[0])}</td><td class="r">{B.num(r[1])}</td><td class="r">{B.num(r[2])}</td></tr>' for r in st['rows'])
        stages += f'<h3>{e(st["name"])}</h3><p class="meta">Time: {e(st["time"])} · Negative marking: {e(st["neg"])}</p><table><thead><tr><th>Section</th><th class="r">Questions</th><th class="r">Marks</th></tr></thead><tbody>{rows}</tbody></table>'
    syl = ''.join(f'<h3>{e(SUBJ_TITLE[sj])}</h3><p>{e(TOP[sj])}</p>' for sj in B.EXSUBJ[code])
    focus = ''.join(f'<li><b>{e(a)}:</b> {e(b)}</li>' for a, b in cfg['focus'])
    weight = ''
    if s.get('weight'):
        for sec, rows in s['weight'].items():
            weight += f'<h3>{e(sec)}: questions per topic in recent papers</h3><table><thead><tr><th>Topic</th><th class="r">Questions</th></tr></thead><tbody>' + ''.join(
                f'<tr><td>{e(r[0])}</td><td class="r">{r[1] if r[1] == r[2] else f"{r[1]}–{r[2]}"}</td></tr>' for r in rows) + '</tbody></table>'
    sel = ''.join(f'<li>{e(x)}</li>' for x in g['select'])
    ph = cfg['plan'][0]
    plan = '<table><thead><tr>' + ''.join(f'<th>{e(h)}</th>' for h in ph) + '</tr></thead><tbody>' + ''.join(
        '<tr>' + ''.join(f'<td>{e(c)}</td>' for c in r) + '</tr>' for r in cfg['plan'][1:]) + '</tbody></table>'
    strat = ''.join(f'<li>{e(x)}</li>' for x in cfg['strategy']).replace('{NEG}', e(s['stages'][0]['neg']))
    return f'''<section class="chap"><h1 id="exam">Part 1 · Know the {e(name)} Exam</h1>
<p class="lead">{e(g['full'])}. {e(g['about'])}</p>
<h2>Who conducts it and how often</h2><p>{e(g['body'])}. {e(g['freq'])}. Official website: {e(g['site'])}. Latest cycle: {e(g['vac'])}.</p>
<h2>Eligibility</h2><table><tbody><tr><th>Education</th><td>{e(g['qual'])}</td></tr><tr><th>Age</th><td>{e(B.agefull(g))} (General). {e(g['ageNote'])}</td></tr>
<tr><th>Relaxation</th><td>{e(g.get('relax') or B.RELAX)}</td></tr></tbody></table>
<h2>Posts and starting pay</h2><table><thead><tr><th>Post</th><th>Level / where</th><th>Pay level</th><th>Starting basic pay</th></tr></thead><tbody>{posts}</tbody></table>
<p class="small">Take-home pay is higher once DA, HRA and other allowances are added.</p>
<h2>Selection process</h2><ol>{sel}</ol>
<h2>Exam pattern</h2>{stages}
<p class="small">{e(s['wsrc'])}</p>
<h2>What recent papers focus on</h2><ul>{focus}</ul>{weight}<h2>What past papers tell us</h2>
{cfg['analysis']}
<p>This book gives the most space to the topics that past papers ask most, and the coverage table below shows where each syllabus point is taught. The question-paper links on the next page let you see the actual papers for yourself.</p>
<h2>Official syllabus and where this book covers it</h2><!--COVER-->
<h2>Past question papers</h2><!--PAPERS-->
<h2>8-week study plan</h2>
{plan}
<p>Every day: read one topic from this book, then practise it on www.a2zprep.in. Keep a notebook of rules you forget and read it every Sunday.</p>
<h2>Exam-day strategy</h2><ul>{strat}</ul>
<h2>How to use this book</h2><p>Part 1 explains the exam and maps every point of the official syllabus to the pages that teach it. Part 2 is the study material itself: the theory of every topic, written to be read from start to finish, covering every topic tested in recent papers and in A2Z Prep's practice questions and mock tests. Read a topic here first, then practise it on www.a2zprep.in, where every question links back to the same ideas.</p>
</section>'''


def practice_part(code, cfg, used):
    out = '<section class="chap"><h1 id="practice">Part 3 · Practice Sets with Solutions</h1><p class="lead">Questions in the style of recent papers. Attempt each set against the clock (about 40 seconds per question), then check the solutions.</p>'
    for subj, n in cfg['practice'].items():
        qs = pick(code, subj, n, used, seed=sum(map(ord, subj)))
        qs.sort(key=lambda q: (q['t'], q.get('set') or '', q['id']))
        used.update(q['id'] for q in qs)
        # split into sets of up to 25
        for si in range(0, len(qs), 25):
            chunk = qs[si:si + 25]
            title = f'{SUBJ_TITLE[subj]}: Set {si // 25 + 1}'
            body = ''.join(q_block(q, i + 1) for i, q in enumerate(chunk))
            sols = ''.join(sol_block(q, i + 1) for i, q in enumerate(chunk))
            out += f'<h2>{e(title)}</h2><div class="qs">{body}</div><h3 class="solh">Answers and solutions: {e(title)}</h3><div class="sols">{sols}</div>'
    return out + '</section>'


def mock_part(code, cfg, used):
    m = cfg['mock']
    total = sum(p[1] for p in m['parts'])
    out = f'<section class="chap"><h1 id="mock">Part 4 · {e(m["name"])}</h1><p class="lead">{total} questions · {e(m["time"])} · Negative marking: {e(m["neg"])}. Sit this paper in one go with a timer, then mark it with the key.</p>'
    n, allq = 0, []
    for subj, k, label in m['parts']:
        qs = pick(code, subj, k, used, seed=7)
        if len(qs) < k:  # top up from questions used in practice if the bank is short
            qs += pick(code, subj, k - len(qs), {q['id'] for q in qs}, seed=11)
        used.update(q['id'] for q in qs)
        out += f'<h2>Section: {e(label)} ({len(qs)} questions)</h2><div class="qs">' + ''.join(q_block(q, n + i + 1) for i, q in enumerate(qs)) + '</div>'
        allq += qs; n += len(qs)
    L = 'ABCDE'
    key = ''.join(f'<span>{i + 1}. {L[q["a"]]}</span>' for i, q in enumerate(allq))
    out += f'<h2>Answer key</h2><div class="key">{key}</div><h2>Explanations</h2><div class="sols">' + ''.join(sol_block(q, i + 1) for i, q in enumerate(allq)) + '</div>'
    out += '<h2>Score yourself</h2><p>Score = correct − (wrong × penalty). Note the topics of every wrong answer and go back to that topic in Part 2.</p></section>'
    return out


def notes_part(cfg):
    html_ = ''
    for ch in cfg['chapters']:
        html_ += md(open(os.path.join(HERE, 'th', ch + '.md'), encoding='utf-8').read())
    # h1 → chapter sections; Part 2 heading first
    html_ = re.sub(r'<h1>(.*?)</h1>', r'</section><section class="chap"><h1>\1</h1>', html_)
    html_ = html_.replace('</section>', '', 1)
    html_ = html_.replace('<h1>', '<p class="partlabel">Part 2 · Study Material</p><h1>', 1)
    return '<section class="chap">' + html_ + '</section>'


def drills_part(code):
    """Speed drills generated with computed answers, plus a topic checklist."""
    rnd = random.Random(42)
    items = []
    pcts = [(12.5, '1/8'), (37.5, '3/8'), (62.5, '5/8'), (87.5, '7/8'), (25, '1/4'), (75, '3/4'), (20, '1/5'), (40, '2/5'), (16.66, '1/6'), (83.33, '5/6')]
    from fractions import Fraction
    for _ in range(12):
        pc, fr = rnd.choice(pcts)
        f = Fraction(fr)
        base = f.denominator * rnd.randint(11, 99)
        items.append((f'{B.num(pc) if pc not in (16.66, 83.33) else ("16⅔" if pc == 16.66 else "83⅓")}% of {base:,}', f'{int(f * base):,}'))
    for _ in range(8):
        n = rnd.choice([rnd.randint(41, 59), rnd.randint(91, 109), rnd.randrange(15, 96, 10)])
        items.append((f'{n}²', f'{n * n:,}'))
    for _ in range(6):
        n = rnd.randint(12, 98)
        items.append((f'{n} × 11', f'{n * 11:,}'))
    for _ in range(6):
        a, b = rnd.randint(5, 30), rnd.randint(5, 30)
        items.append((f'Successive change +{a}% then −{b}%', f'{B.num(round(a - b - a * b / 100, 2))}%'))
    for _ in range(8):
        a, b = rnd.randint(12, 48), rnd.randint(12, 48)
        if a == b: b += 1
        items.append((f'Together: A alone {a} days, B alone {b} days', f'{B.num(round(a * b / (a + b), 2))} days'))
    L = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'
    rs = []
    for _ in range(10):
        c = rnd.choice(L)
        rs.append((f'Opposite letter of {c} (A↔Z)', L[25 - L.index(c)]))
    for _ in range(10):
        kind = rnd.choice(['ap', 'gp', 'sq', 'sqp'])
        if kind == 'ap':
            a, d = rnd.randint(2, 40), rnd.randint(3, 17); seq = [a + i * d for i in range(6)]
        elif kind == 'gp':
            a, r = rnd.randint(2, 5), rnd.choice([2, 3]); seq = [a * r ** i for i in range(6)]
        elif kind == 'sq':
            a = rnd.randint(2, 9); seq = [(a + i) ** 2 for i in range(6)]
        else:
            a, k = rnd.randint(2, 8), rnd.choice([1, -1, 2]); seq = [(a + i) ** 2 + k for i in range(6)]
        rs.append((', '.join(map(str, seq[:5])) + ', ?', str(seq[5])))
    words = ['TRAIN', 'STATION', 'SIGNAL', 'TICKET', 'ENGINE', 'COACH', 'TRACK', 'GUARD', 'PLATFORM', 'RAILWAY']
    for w in words:
        k = rnd.choice([1, 2, -1])
        rs.append((f'Code {w} by shifting each letter {"+" if k > 0 else "−"}{abs(k)}', ''.join(L[(L.index(ch) + k) % 26] for ch in w)))
    def grid(xs, start):
        return '<ol class="drill" start="%d">' % start + ''.join(f'<li>{e(q)} = ____</li>' for q, a in xs) + '</ol>'
    def keyg(xs, start):
        return '<div class="key">' + ''.join(f'<span>{start + i}. {e(a)}</span>' for i, (q, a) in enumerate(xs)) + '</div>'
    checklist = ''
    for sj in B.EXSUBJ[code]:
        rows = ''.join(f'<tr><td>{e(t)}</td><td></td><td></td><td></td></tr>' for t in TOP[sj].split(' · '))
        checklist += f'<h3>{e(SUBJ_TITLE[sj])}</h3><table class="check"><thead><tr><th>Topic</th><th>Notes read</th><th>Practised</th><th>Revised</th></tr></thead><tbody>{rows}</tbody></table>'
    return f"""<section class="chap"><h1 id="drills">Speed Drills and Topic Checklist</h1>
<p class="lead">Five minutes a day on these drills builds the calculation speed the exam needs. Write answers in pencil, check with the key, and repeat until each set takes under three minutes.</p>
<h2>Calculation drills ({len(items)})</h2>{grid(items, 1)}
<h2>Reasoning drills ({len(rs)})</h2>{grid(rs, len(items) + 1)}
<h2>Answer key: drills</h2>{keyg(items, 1)}{keyg(rs, len(items) + 1)}
<h2>Topic checklist</h2><p>Tick each column as you go. Every topic should have all three ticks before the exam.</p>{checklist}</section>"""


CSS = '''@font-face{font-family:'Noto Sans Devanagari';font-weight:400;src:url(file:///home/claude/a2zprep/tools/books/fonts/noto-sans-devanagari-devanagari-400-normal.woff2) format('woff2')}
@font-face{font-family:'Noto Sans Devanagari';font-weight:700;src:url(file:///home/claude/a2zprep/tools/books/fonts/noto-sans-devanagari-devanagari-700-normal.woff2) format('woff2')}
@page{size:A4;margin:18mm 16mm 18mm 16mm}
*{box-sizing:border-box}html{font-family:Inter,"Noto Sans Devanagari","DejaVu Sans",sans-serif;font-size:11pt;line-height:1.5;color:#141b34}
h1,h2,h3{font-family:"Inter Display",Inter,"Noto Sans Devanagari",sans-serif;line-height:1.2;break-after:avoid}
h1{font-size:21pt;margin:0 0 10pt;padding:10pt 12pt;background:#1d2a6b;color:#fff;border-radius:6pt}
h2{font-size:13.5pt;margin:16pt 0 6pt;color:#1d2a6b;border-bottom:1.5pt solid #e0a100;padding-bottom:3pt}
h3{font-size:12pt;margin:11pt 0 4pt}
p{margin:0 0 6pt}ul,ol{margin:0 0 6pt;padding-left:16pt}li{margin:1pt 0}
.chap{break-before:page}.lead{font-size:11pt;color:#3d4566}
table{width:100%;border-collapse:collapse;margin:4pt 0 8pt;font-size:9.8pt;break-inside:auto}
th,td{border:0.6pt solid #c9cde0;padding:3pt 5pt;text-align:left;vertical-align:top}th{background:#eef0f8}
tr{break-inside:avoid}.r{text-align:right}
.admonition{border:0.8pt solid #c9cde0;border-left:3.5pt solid #1d2a6b;border-radius:4pt;padding:5pt 8pt;margin:6pt 0;break-inside:avoid;background:#fafbfe}
.admonition.tip{border-left-color:#e0a100;background:#fffaf0}
.admonition-title{font-weight:700;margin-bottom:2pt;color:#1d2a6b}.admonition.tip .admonition-title{color:#7a4b00}
.admonition p{margin:0 0 3pt}
.q{break-inside:avoid;margin:0 0 7pt}.q p{margin:0 0 2pt}
.opts{list-style:none;padding:0;margin:0 0 0 14pt;display:grid;grid-template-columns:1fr 1fr;gap:0 12pt}
.sols{columns:2;column-gap:14pt;font-size:8.9pt}.sol{break-inside:avoid;margin:0 0 5pt}
.sc,.tr{display:block;color:#3d4566}.solh{margin-top:10pt;color:#7a4b00}
.key{display:grid;grid-template-columns:repeat(10,1fr);gap:2pt 6pt;font-size:9pt}
.partlabel{font-size:9pt;font-weight:700;letter-spacing:.08em;text-transform:uppercase;color:#7a4b00;margin:0 0 4pt}
.drill{columns:2;column-gap:16pt;font-size:9.4pt;padding-left:22pt}.drill li{margin:2.5pt 0;break-inside:avoid}
.check td{height:14pt}.check td:first-child{width:52%}
.cov td:first-child{width:45%}.cov tr.sub th{background:#1d2a6b;color:#fff}
a{color:#1d2a6b}
.mk{font-size:1px;color:rgba(0,0,0,0);letter-spacing:0}
.small{font-size:8.8pt;color:#545c79}.meta{font-size:9pt;color:#545c79;margin-bottom:3pt}
.cover{height:257mm;display:flex;flex-direction:column;justify-content:space-between;background:#1d2a6b;color:#fff;margin:-18mm -16mm 0;padding:28mm 22mm}
.cover .brand{font-weight:800;font-size:14pt;letter-spacing:.04em}.cover .brand b{color:#e0a100}
.cover h1{background:none;padding:0;font-size:38pt;margin:0}.cover .sub{font-size:15pt;color:#cfd4ee}
.cover .tag{font-size:11pt;color:#e0a100;font-weight:700}.cover .fine{font-size:9pt;color:#aab1d6}
.toc{list-style:none;padding:0}.toc li{display:flex;gap:6pt;margin:2.5pt 0}.toc li.l1{font-weight:700;margin-top:8pt}
.toc li.l2{padding-left:14pt;font-size:9.6pt}.toc .dots{flex:1;border-bottom:0.6pt dotted #9aa0bd;transform:translateY(-3pt)}
'''
CSS = CSS.replace('file:///home/claude/a2zprep/tools/books/fonts/', 'file://' + os.path.join(HERE, 'fonts') + '/')


def vol_part(cfg):
    """Opening part of a multi-exam volume: patterns, coverage and papers for each exam it serves."""
    out = f'<section class="chap"><h1 id="exam">Part 1 · About This Volume</h1><p class="lead">{cfg["about"]}</p>'
    for code in cfg['exams']:
        g, s = G[code], S[code]
        stages = ''
        for st in s['stages']:
            rows = ''.join(f'<tr><td>{e(r[0])}</td><td class="r">{B.num(r[1])}</td><td class="r">{B.num(r[2])}</td></tr>' for r in st['rows'])
            stages += f'<h3>{e(st["name"])}</h3><p class="meta">Time: {e(st["time"])} · Negative marking: {e(st["neg"])}</p><table><thead><tr><th>Section</th><th class="r">Questions</th><th class="r">Marks</th></tr></thead><tbody>{rows}</tbody></table>'
        weight = ''
        for sec, rows in (s.get('weight') or {}).items():
            if any(w in sec for w in cfg['weight_keys']):
                weight += f'<h3>{e(sec)}: share in recent papers</h3><table><thead><tr><th>Topic</th><th class="r">Questions / %</th></tr></thead><tbody>' + ''.join(
                    f'<tr><td>{e(r[0])}</td><td class="r">{r[1] if r[1] == r[2] else f"{r[1]}–{r[2]}"}</td></tr>' for r in rows) + '</tbody></table>'
        sel = ''.join(f'<li>{e(x)}</li>' for x in g['select'])
        out += (f'<h2>{e(B.SHORT[code])}: the exam in brief</h2><p>{e(g["full"])}. {e(g["about"])} Eligibility: {e(g["qual"])} Age: {e(B.agefull(g))}.</p>'
                f'<h3>Selection process</h3><ol>{sel}</ol>{stages}{weight}<p class="small">{e(s.get("wsrc", ""))}</p>'
                f'<h2>{e(B.SHORT[code])}: official syllabus and where this volume covers it</h2><!--COVER-{code}-->'
                f'<h2>{e(B.SHORT[code])}: past question papers</h2><!--PAPERS-{code}-->')
    out += f'<h2>How to use this volume</h2>{cfg["howto"]}</section>'
    return out


def build(code):
    cfg = BOOKS[code]
    vol = 'exams' in cfg
    exams = cfg['exams'] if vol else [code]
    name = cfg['title'] if vol else B.SHORT[code]
    used = set()
    body = (vol_part(cfg) if vol else exam_part(code, cfg)) + notes_part(cfg)
    heads = []
    def tag(m):
        lvl, txt = m.group(1), m.group(3)
        hid = f'h{len(heads)}'
        heads.append((lvl, re.sub('<.*?>', '', txt), hid))
        return f'<h{lvl} id="{hid}"{m.group(2)}>{txt}<span class="mk">QQ{hid}QQ</span></h{lvl}>'
    body = re.sub(r'<h([12])((?: [^>]*)?)>(.*?)</h\1>', lambda m: tag(m), body)
    body = re.sub(r'<h([12]) id="(h\d+)" id="[^"]*"', r'<h\1 id="\2"', body)

    texts = {t for l, t, i in heads}
    def secs_of(x):
        off = S[x].get('official', {})
        return {k: v for k, v in off.items() if not vol or k in cfg['sections'][x]}
    for x in exams:
        cov = COVER.get(x, {})
        missing = [(it, h) for it, hs in cov.items() for h in hs if h not in texts and any(it in v for v in secs_of(x).values())]
        assert not missing, missing
        unmapped = [it for its in secs_of(x).values() for it in its if it not in cov]
        assert not unmapped, (x, unmapped)
        subjects = cfg.get('subjects') or B.EXSUBJ[x]
        qtopics = {q['t'] for q in Q if x in q['ex'] and q['s'] in subjects}
        nomap = [t for t in qtopics if TOPIC_MAP.get(t) not in texts]
        assert not nomap, ('question topics not covered', x, nomap)

    plain = re.sub(r'\s+', ' ', html.unescape(re.sub('<[^>]+>', ' ', body)).lower())
    miss = []
    for q in Q:
        if any(x in q['ex'] for x in exams) and q['s'] in ('General Awareness', 'Computer') and (not vol or q['s'] in (cfg.get('subjects') or [])):
            ans = re.sub(r'\s+', ' ', q['o'][q['a']].lower()).strip()
            if ans not in plain:
                miss.append(f"{q['id']}\t{q['t']}\t{q['q'][:90]}\t=> {q['o'][q['a']]}")
    open(os.path.join(HERE, f'gaps-{code}.txt'), 'w').write('\n'.join(miss))
    print(f'GA answers not found verbatim in the notes: {len(miss)}')

    def cov_html(x, pages):
        ptext = {t: pages.get(i, '') for l, t, i in heads}
        rows = ''
        for subj, items in secs_of(x).items():
            rows += f'<tr class="sub"><th colspan="2">{e(subj)}</th></tr>'
            for it in items:
                rows += f'<tr><td>{e(it)}</td><td>' + '; '.join(f'{e(h)} (p. {ptext.get(h, "")})' for h in COVER[x][it]) + '</td></tr>'
        return (f'<p>Every point of the official syllabus{" covered by this volume" if vol else ""} is listed below with the sections that teach it. Source: <a href="{e(S[x]["officialSrc"][1])}">{e(S[x]["officialSrc"][0])}</a>.</p>'
                f'<table class="cov"><thead><tr><th>Official syllabus point</th><th>Covered in (page)</th></tr></thead><tbody>{rows}</tbody></table>')

    def papers_html(x):
        return ('<p>Solve at least 5 full past papers under exam conditions in the last month, and use them to check which topics repeat. These free collections are maintained by other sites (links open in your browser):</p><ul>'
                + ''.join(f'<li><a href="{e(u)}">{e(t)}</a></li>' for t, u in G[x].get('papers', [])) + '</ul>'
                '<p class="small">A2Z Prep does not reproduce past papers. Practise with original questions on www.a2zprep.in.</p>')

    def page_html(pages):
        body_x = body
        if vol:
            for x in exams:
                body_x = body_x.replace(f'<!--COVER-{x}-->', cov_html(x, pages)).replace(f'<!--PAPERS-{x}-->', papers_html(x))
        else:
            body_x = body_x.replace('<!--COVER-->', cov_html(code, pages)).replace('<!--PAPERS-->', papers_html(code))
        toc = ''.join(f'<li class="l{l}"><span>{html.escape(html.unescape(t))}</span><span class="dots"></span><span>{pages.get(i, "")}</span></li>'
                      for l, t, i in heads if l == '1' or not t.startswith(('Answers and', 'Section:')))
        sub = cfg.get('vol') or 'Complete theory for every point of the official syllabus, aligned with recent papers'
        cover = f"""<section class="cover"><div class="brand">A<b>2</b>Z PREP</div>
<div><p class="tag">FREE STUDY MATERIAL · 2026–27</p><h1>{e(name)}</h1><p class="sub">{e(sub)}</p></div>
<div class="fine">www.a2zprep.in · Every exam. Every topic. Expert-checked.<br>Free to read, print and share. Exam details change every cycle; confirm with the official notice.</div></section>"""
        return f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>{cover}<section class="chap"><h1>Contents</h1><ul class="toc">{toc}</ul></section>{body_x}</body></html>'

    os.makedirs(OUT, exist_ok=True)
    pdf = os.path.join(OUT, (cfg['file'] if vol else f'{B.SLUG[code]}-study-book') + '.pdf')
    tmp = os.path.join(OUT, '_tmp.html')
    label = f'{name} · {cfg["vol"]}' if vol else f'{name} Study Book'
    footer = f'<div style="font-size:7pt;color:#7b82a3;width:100%;padding:0 16mm;display:flex;justify-content:space-between;font-family:Inter,sans-serif"><span>A2Z Prep · {e(label)} · www.a2zprep.in</span><span><span class="pageNumber"></span> / <span class="totalPages"></span></span></div>'
    pages = {}
    with sync_playwright() as p:
        br = p.chromium.launch()
        pg = br.new_page()
        for _ in range(2):
            open(tmp, 'w', encoding='utf-8').write(page_html(pages))
            pg.goto('file://' + tmp)
            pg.pdf(path=pdf, format='A4', print_background=True, display_header_footer=True,
                   header_template='<span></span>', footer_template=footer,
                   margin=dict(top='18mm', bottom='18mm', left='16mm', right='16mm'))
            texts_ = [re.sub(r'\s+', ' ', (pg_.extract_text() or '')) for pg_ in PdfReader(pdf).pages]
            pages = {}
            for lvl, t, hid in heads:
                for k in range(len(texts_)):
                    if f'QQ{hid}QQ' in texts_[k].replace(' ', ''):
                        pages[hid] = k + 1
                        break
        br.close()
    os.remove(tmp)
    n = len(PdfReader(pdf).pages)
    print(f'{code}: {pdf} — {n} pages')
    return pdf, n


if __name__ == '__main__':
    for c in sys.argv[1:] or ['NTPC']:
        build(c)
