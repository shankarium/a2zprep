"""Full tests added in January 2027 for the exams that come next (question files in tools/mocks/).
Every question was written for these tests and answered a second time without the key before it was added."""

_TN = ('As in the real exam: 200 questions for 300 marks (1.5 marks each) in 3 hours, with no negative marking, and you can move freely between parts. '
       'Part A (Tamil, 100 questions) comes first: grammar 25, vocabulary 15, writing skills 15, technical terms 10, comprehension 15, translation 5 and literature 15. '
       'Part B has 75 general studies and 25 aptitude questions. In the real exam Part B is printed in both Tamil and English; this mock gives it in English. '
       'The questions are written by A2Z Prep on the official syllabus and are not from past papers.')
_TNQ = dict(pct=40, sec=0, text='In the real exam you must score at least 40% in Part A (60 of 150 marks); only then is Part B evaluated. Your Part A score counts towards the rank list too.')

MOCKS = [
    dict(slug=f'tnpsc-group-4-mock-test-{n}', code='TNG4', title=f'TNPSC Group 4: Full Mock Test {n}', mins=180, sectional=False,
         sections=[('Part A: Tamil Eligibility-cum-Scoring Test', f'tng4m{n}_tam', 1.5, 0, None), ('Part B: General Studies', f'tng4m{n}_gs', 1.5, 0, None),
                   ('Part B: Aptitude and Mental Ability', f'tng4m{n}_apt', 1.5, 0, None)],
         setting=_TN, qual=_TNQ) for n in (2, 3)
]

# JEE Main Paper 1: full tests 4 to 8
MOCKS += [
    dict(slug=f'jee-main-2027-mock-test-{n}', code='JEEM', title=f'JEE Main 2027: Full Mock Test {n}', mins=180, sectional=False,
         sections=[('Mathematics: Section A (MCQ)', f'jee{n}_mat_a', 4, 1, None), ('Mathematics: Section B (numerical value)', f'jee{n}_mat_b', 4, 1, None),
                   ('Physics: Section A (MCQ)', f'jee{n}_phy_a', 4, 1, None), ('Physics: Section B (numerical value)', f'jee{n}_phy_b', 4, 1, None),
                   ('Chemistry: Section A (MCQ)', f'jee{n}_che_a', 4, 1, None), ('Chemistry: Section B (numerical value)', f'jee{n}_che_b', 4, 1, None)],
         setting='As in JEE Main Paper 1 (B.E./B.Tech.): 75 questions for 300 marks in 3 hours. Each subject has 20 multiple-choice questions in Section A and 5 numerical value questions in Section B, all compulsory. '
                 'Every correct answer earns 4 marks and every wrong answer, including a wrong numerical answer, costs 1 mark. For Section B questions, type a whole number in the answer box. '
                 'The questions are written by A2Z Prep on the JEE Main syllabus and are not from past papers.', qual=None) for n in range(4, 9)
]

# Current affairs: one short test for each month of 2026, January to September
MOCKS += [
    dict(slug=f'current-affairs-{m.lower()}-2026-test', code='CGL', title=f'Current Affairs Test: {m} 2026', mins=15, sectional=False,
         sections=[('Current Affairs', f'ca_2026_{n:02d}', 1, 0, None)],
         setting=f'A short practice test on the news of {m} 2026 and the static facts behind it: 30 questions in 15 minutes, 1 mark each, no negative marking. Useful for SSC, Railway, Bank, Defence and State PSC exams. '
                 'The questions are written by A2Z Prep from official releases and news reports, checked on 31 December 2026.', qual=None)
    for n, m in enumerate('January February March April May June July August September'.split(), 1)
]

# RRB JE second stage (CBT 2): two full tests for each of three branches; the 50 common questions are shared
MOCKS += [
    dict(slug=f'rrb-je-cbt-2-{b.lower()}-mock-test-{n}', code='RRBJE', title=f'RRB JE CBT 2 {b} Engineering: Full Mock Test {n}', mins=120, sectional=False,
         sections=[('General Awareness', f'rjc{n}_ga', 1, 1 / 3, None), ('Physics and Chemistry', f'rjc{n}_pc', 1, 1 / 3, None),
                   ('Basics of Computers and Applications', f'rjc{n}_cs', 1, 1 / 3, None), ('Environment and Pollution Control', f'rjc{n}_en', 1, 1 / 3, None),
                   (f'Technical Abilities: {b} Engineering', f'rj{k}{n}', 1, 1 / 3, None)],
         setting='As in the RRB JE second stage: 150 questions for 150 marks in 120 minutes, with one-third of a mark taken off for a wrong answer. The 50 common questions come first and the 100 branch questions after them. '
                 f'The common part is the same in our Civil, Mechanical and Electrical Mock Test {n}. The questions are written by A2Z Prep on the reported syllabus and are not from past papers.', qual=None)
    for b, k in (('Civil', 'civ'), ('Mechanical', 'mec'), ('Electrical', 'ele')) for n in (1, 2)
]

# Kerala PSC Sub Inspector main exam: full tests 2 to 4
MOCKS += [
    dict(slug=f'kerala-psc-si-mains-mock-test-{n}', code='KLSI', title=f'Kerala PSC SI Mains: Full Mock Test {n}', mins=90, sectional=False,
         sections=[('General Knowledge', f'si{n}_gk', 1, 1 / 3, None), ('Current Affairs', f'si{n}_ca', 1, 1 / 3, None), ('Simple Arithmetic, Mental Ability and Reasoning', f'si{n}_apt', 1, 1 / 3, None),
                   ('Special Topic: BNS, BNSS and BSA', f'si{n}_law', 1, 1 / 3, None), ('Special Topic: Constitution, RTI Act and IT Act', f'si{n}_cri', 1, 1 / 3, None),
                   ('Special Topic: Basics of IT and Cyber Crime', f'si{n}_cyb', 1, 1 / 3, None), ('Special Topic: Human Psychology', f'si{n}_psy', 1, 1 / 3, None),
                   ('General English', f'si{n}_en', 1, 1 / 3, None), ('Malayalam', f'si{n}_mal', 1, 1 / 3, None)],
         setting='As in the real SI main exam: 100 questions for 100 marks in 1 hour 30 minutes, with one-third of a mark deducted for each wrong answer. Sections: general knowledge 20, current affairs 5, arithmetic and reasoning 10, '
                 'the 45-mark special topic (BNS, BNSS and BSA 5 each, Constitution 7, RTI 3, IT Act 3, IT and cyber crime 7, psychology 10), English 10 and Malayalam 10. '
                 'The questions are written by A2Z Prep on the present syllabus and are not from past papers.', qual=None) for n in (2, 3, 4)
]

# UPTET: primary full tests 3 and 4, and the first upper primary full tests (maths-science and social studies)
_UT = 'As in the real exam: 150 questions, 150 marks, 2 hours 30 minutes, no negative marking, and you can move freely between sections. '
_UQ = dict(pct=60, text='UPTET qualifying mark is reported as 60% (90 of 150), and 55% (82 of 150) for reserved categories.')
_UW = 'This mock uses English as Language II. The questions are written by A2Z Prep on the reported syllabus and are not from past papers.'
def _ut(slug, title, k, last):
    return dict(slug=slug, code='UPTET', title=title, mins=150, sectional=False,
                sections=[('Child Development and Pedagogy', f'{k}_cdp', 1, 0, None), ('Language I: Hindi', f'{k}_hin', 1, 0, None), ('Language II: English', f'{k}_eng', 1, 0, None)]
                         + [(t, f'{k}_{f}', 1, 0, None) for t, f in last],
                setting=_UT + _UW, qual=_UQ)
MOCKS += [_ut(f'uptet-primary-mock-test-{n}', f'UPTET Primary Level (Classes 1–5): Full Mock Test {n}', f'utp{n}', [('Mathematics', 'mat'), ('Environmental Studies', 'evs')]) for n in (3, 4)]
MOCKS += [_ut(f'uptet-upper-primary-maths-science-mock-test-{n}', f'UPTET Upper Primary Level (Classes 6–8), Mathematics and Science: Full Mock Test {n}', f'utm{n}', [('Mathematics', 'mat'), ('Science', 'sci')]) for n in (1, 2)]
MOCKS += [_ut(f'uptet-upper-primary-social-studies-mock-test-{n}', f'UPTET Upper Primary Level (Classes 6–8), Social Studies: Full Mock Test {n}', f'uts{n}', [('Social Studies', 'soc')]) for n in (1, 2)]

# NEET UG: full tests 2 to 7
MOCKS += [
    dict(slug=f'neet-ug-mock-test-{n}', code='NEET', title=f'NEET UG: Full Mock Test {n}', mins=180, sectional=False,
         sections=[('Physics', f'neet{n}_phy', 4, 1, None), ('Chemistry', f'neet{n}_che', 4, 1, None), ('Biology: Botany', f'neet{n}_bot', 4, 1, None), ('Biology: Zoology', f'neet{n}_zoo', 4, 1, None)],
         setting='As in NEET UG 2026: 180 compulsory questions for 720 marks in 3 hours, +4 for a correct answer and −1 for a wrong one. Physics and Chemistry have 45 questions each and Biology 90. '
                 'Questions follow the current NCERT Class 11 and 12 books. They are written by A2Z Prep and are not from past papers.', qual=None)
    for n in range(2, 8)
]
