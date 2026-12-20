"""CAT/MBA and SOF olympiad additions (Dec 2026): study chapters, mock tests and syllabus coverage.

Pools live in tools/mocks/ (cat1_*, cmat1_*, mat1_*, imoN_*, isoN_*); notes in tools/books/th/cat.md, mat.md, olympiad.md.
build.py imports this module and adds READER, MOCKS and the coverage below to its own tables.
"""
import re

MBA = 'MBA Entrance (CAT, XAT, SNAP, CMAT)'
OLY = 'School Olympiads (SOF IMO and ISO)'

READER = [
    ('cat-quant-dilr-varc-topic-notes', 'CAT 2027: Topic Notes for Quant, DILR and VARC', MBA, ['cat']),
    ('mat-economic-business-environment', 'MAT: Economic and Business Environment', MBA, ['mat']),
    ('olympiad-reasoning-achievers-section', 'Olympiad Reasoning and Achievers Section: SOF IMO and ISO', OLY, ['olympiad']),
]

CAT_HEADS = {
    'Reading comprehension passages': 'CAT VARC: Reading Comprehension Question Types and Verbal Ability',
    'Para summary, para completion, para jumbles, odd sentence out': 'CAT VARC: Reading Comprehension Question Types and Verbal Ability',
    'Data interpretation sets (tables, graphs, caselets)': 'CAT DILR: Choosing Sets, Arrangements, Games and Tournaments',
    'Logical reasoning sets (arrangements, games and tournaments, networks, Venn diagrams)': 'CAT DILR: Choosing Sets, Arrangements, Games and Tournaments',
    'Arithmetic': 'CAT Arithmetic: Ratios, Mixtures, Averages, Interest and Work',
    'Algebra': 'CAT Algebra: Equations, Inequalities, Functions and Logarithms',
    'Geometry and mensuration': 'CAT Geometry and Mensuration',
    'Number system': 'CAT Number System: Divisibility, Remainders, Factors and Units Digits',
    'Modern maths: permutations, probability, progressions, logarithms': 'CAT Modern Maths: Permutations, Combinations, Probability, Progressions and Sets',
}

MAT_COVER = {
    'Language Comprehension': ['Reading Comprehension for MBA Tests', 'Para Jumbles and Sentence Rearrangement', 'Vocabulary: Synonyms and Antonyms', 'Idioms and Phrases'],
    'Intelligence and Critical Reasoning': ['Logical Reasoning Sets for MBA Tests', 'Critical Reasoning: Assumptions, Strengthen and Weaken', 'Series: Numbers, Letters and Mixed',
                                            'Coding and Decoding', 'Blood Relations', 'Syllogism'],
    'Mathematical Skills': ['CAT Arithmetic: Ratios, Mixtures, Averages, Interest and Work', 'Percentage', 'Profit, Loss and Discount', 'Time and Work', 'Time, Speed and Distance',
                            'CAT Geometry and Mensuration'],
    'Data Analysis and Sufficiency': ['Data Interpretation Sets for MBA Tests', 'Data Interpretation: Tables and Bar Graphs', 'Data Sufficiency'],
    'Economic and Business Environment': ['MAT: Economic and Business Environment', 'Money and Banking', 'Basic Concepts'],
}


def web(web_parts, web_cover):
    """Add the CAT and MAT chapters to the MBA study material and its syllabus-coverage table."""
    parts = list(web_parts['mba-entrance'])
    parts.insert(1, ('Part 2: CAT Topic Notes and MAT Business Environment', ['cat', 'mat']))
    web_parts['mba-entrance'] = [(re.sub(r'^Part \d+', f'Part {i + 1}', t), f) for i, (t, f) in enumerate(parts)]
    for item, head in CAT_HEADS.items():
        hs = web_cover.get('CAT', {}).get(item)
        if hs is not None and head not in hs:
            hs.insert(0, head)
    web_cover['MAT'] = MAT_COVER


_CAT_SET = ('As in recent CAT papers (as reported for CAT 2025 and CAT 2026; the IIMs announce the pattern each year at iimcat.ac.in): 68 questions in three sections '
            'taken in a fixed order, 40 minutes each, and you cannot go back to a section once its time ends. VARC has 24 questions, DILR 22 and QA 22. '
            'A correct answer earns 3 marks and a wrong multiple-choice answer costs 1 mark. Type-in-the-answer (TITA) questions, where you type a number, '
            'carry no negative marking; this mock has 17 of them.')
_CMAT_SET = ('As in the NTA CMAT 2027 Information Bulletin: 100 questions for 400 marks in 180 minutes, in five sections of 20 questions each: Quantitative '
             'Techniques and Data Interpretation, Logical Reasoning, Language Comprehension, General Awareness, and Innovation and Entrepreneurship. Each correct '
             'answer earns 4 marks and each wrong answer costs 1 mark. You can move between sections freely. The General Awareness section here uses only '
             'settled static facts, so add current affairs from your daily reading.')
_MAT_SET = ('As in AIMA\'s MAT pattern: 150 questions in 120 minutes in one sitting, five sections of 30 questions each (Language Comprehension, Intelligence and '
            'Critical Reasoning, Mathematical Skills, Data Analysis and Sufficiency, and Economic and Business Environment), with 0.25 marks deducted for each '
            'wrong answer. Each question is shown as 1 mark. That is under a minute per question, so skip what you cannot crack quickly.')


def _oly(code, n):
    small = n <= 4
    ach = 2 if small else 3
    if code == 'IMO':
        secs = [('Logical Reasoning', f'imo{n}_lr', 1, 0, None), ('Mathematical Reasoning', f'imo{n}_mr', 1, 0, None),
                ('Everyday Mathematics', f'imo{n}_em', 1, 0, None), ('Achievers Section', f'imo{n}_ach', ach, 0, None)]
        name, slug = 'SOF IMO', 'sof-imo'
        split = ('10 Logical Reasoning, 10 Mathematical Reasoning, 10 Everyday Mathematics and 5 Achievers Section questions' if small else
                 '15 Logical Reasoning, 20 Mathematical Reasoning, 10 Everyday Mathematics and 5 Achievers Section questions')
    else:
        secs = [('Logical Reasoning', f'iso{n}_lr', 1, 0, None), ('Science', f'iso{n}_sci', 1, 0, None), ('Achievers Section', f'iso{n}_ach', ach, 0, None)]
        name, slug = 'SOF ISO (NSO)', 'sof-iso-nso'
        split = ('5 Logical Reasoning, 25 Science and 5 Achievers Section questions' if small else
                 '10 Logical Reasoning, 35 Science and 5 Achievers Section questions')
    tot, marks = (35, 40) if small else (50, 60)
    setting = (f'As in SOF\'s Level 1 pattern for Class {n}: {tot} questions for {marks} marks in 1 hour ({split}). Achievers Section questions carry {ach} marks each '
               'and the rest 1 mark each, and there is no negative marking, so answer every question. The real paper has some picture-based questions; this '
               'practice test is text only. The questions are original and follow SOF\'s Class ' + str(n) + ' syllabus.')
    marking = f'1 mark for each correct answer ({ach} marks in the Achievers Section); no negative marking; 0 for a question left unanswered.'
    return dict(slug=f'{slug}-class-{n}-practice-test-1', code=code, title=f'{name} Class {n}: Practice Test 1', mins=60, sectional=False, sections=secs,
                setting=setting, marking=marking)


MOCKS = [
    dict(slug='cat-2027-mock-test-1', code='CAT', title='CAT 2027: Full Mock Test 1', mins=120, sectional=True, tita_free=True,
         sections=[('Verbal Ability and Reading Comprehension (VARC)', 'cat1_varc', 3, 1, 40), ('Data Interpretation and Logical Reasoning (DILR)', 'cat1_dilr', 3, 1, 40),
                   ('Quantitative Ability (QA)', 'cat1_qa', 3, 1, 40)],
         marking='+3 for a correct answer; −1 for a wrong multiple-choice answer; no negative marking for type-in-the-answer (TITA) questions; 0 for a question left unanswered.',
         setting=_CAT_SET),
    dict(slug='cmat-2027-mock-test-1', code='CMAT', title='CMAT 2027: Full Mock Test 1', mins=180, sectional=False,
         sections=[('Quantitative Techniques and Data Interpretation', 'cmat1_qt', 4, 1, None), ('Logical Reasoning', 'cmat1_lr', 4, 1, None),
                   ('Language Comprehension', 'cmat1_lc', 4, 1, None), ('General Awareness', 'cmat1_ga', 4, 1, None),
                   ('Innovation and Entrepreneurship', 'cmat1_ie', 4, 1, None)],
         setting=_CMAT_SET),
    dict(slug='mat-mock-test-1', code='MAT', title='MAT: Full Mock Test 1', mins=120, sectional=False,
         sections=[('Language Comprehension', 'mat1_lc', 1, 0.25, None), ('Intelligence and Critical Reasoning', 'mat1_icr', 1, 0.25, None),
                   ('Mathematical Skills', 'mat1_ms', 1, 0.25, None), ('Data Analysis and Sufficiency', 'mat1_das', 1, 0.25, None),
                   ('Economic and Business Environment', 'mat1_ebe', 1, 0.25, None)],
         setting=_MAT_SET),
] + [_oly('IMO', n) for n in range(1, 11)] + [_oly('ISO', n) for n in range(1, 11)]
