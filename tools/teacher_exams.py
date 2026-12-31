# -*- coding: utf-8 -*-
"""Teacher exams added in the December 2026 gap release: REET, UPTET, HTET, MAHA TET, Bihar STET,
KVS/NVS teacher recruitment and DSSSB teacher posts, plus more UGC NET Paper I practice.

Everything for these exams lives here so that tools/data.json is not touched: build.py merges
GUIDE, SYL, UPD, UPC, AWAIT and the practice questions (tools/teacher_practice.json) at start-up.
Facts were checked on 20 December 2026. Each fact names its source; where the exam body's own site
could not be read, the source is named as a report (see 'src' and 'wsrc').
"""
import json as _json, os as _os

CD, MA, EN, GA, RE, QA, CO, TR = ('Child Development & Pedagogy', 'Mathematics', 'English', 'General Awareness',
                                  'Reasoning', 'Quantitative Aptitude', 'Computer', 'Teaching & Research Aptitude')

# code: (slug, short name, state or None, subjects practised here, search keywords)
NEW = {
    'HTET': ('htet', 'HTET', 'Haryana', [CD, MA, GA, RE, EN],
             'htet haryana tet teacher eligibility test bseh bhiwani prt tgt pgt level 1 2 3'),
    'REET': ('reet', 'REET', 'Rajasthan', [CD, MA, GA, EN],
             'reet rajasthan eligibility assessment for teachers bser ajmer level 1 2 reet mains rssb grade 3 teacher'),
    'UPTET': ('uptet', 'UPTET', 'Uttar Pradesh', [CD, MA, GA, EN],
              'uptet up tet uttar pradesh teacher eligibility test upessc primary upper primary'),
    'MAHATET': ('maha-tet', 'MAHA TET', 'Maharashtra', [CD, MA, GA, EN],
                'maha tet mahatet maharashtra teacher eligibility test msce pune paper 1 2'),
    'BSTET': ('bihar-stet', 'Bihar STET', 'Bihar', [CD, TR],
              'bihar stet bseb secondary teacher eligibility test paper 1 2 higher secondary'),
    'KVSNVS': ('kvs-nvs-teacher', 'KVS NVS Teacher', None, [RE, QA, CO, GA, EN, CD],
               'kvs nvs kendriya vidyalaya navodaya vidyalaya teacher recruitment prt tgt pgt tier 1 tier 2 cbse'),
    'DSSSBT': ('dsssb-teacher', 'DSSSB Teacher', 'Delhi', [CD, GA, RE, QA, EN],
               'dsssb teacher prt tgt pgt assistant teacher primary delhi subordinate services selection board'),
}
ORDER = ['HTET', 'REET', 'UPTET', 'MAHATET', 'BSTET', 'KVSNVS', 'DSSSBT']

# Topic chips on the syllabus page, where the generic subject topics do not fit
EXTOP = {
    ('HTET', 'General Awareness'): 'Haryana GK and awareness · Environmental Studies · EVS pedagogy',
    ('REET', 'General Awareness'): 'Environmental Studies · Rajasthan geography, water and culture · EVS pedagogy',
    ('UPTET', 'General Awareness'): 'Environmental Studies · Uttar Pradesh GK · EVS pedagogy',
    ('MAHATET', 'General Awareness'): 'Environmental Studies · Maharashtra GK · EVS pedagogy',
    ('KVSNVS', 'General Awareness'): 'Static GK · Education in India (NEP 2020, RTE Act, KVS and NVS) · Science basics',
    ('DSSSBT', 'General Awareness'): 'Static GK · Delhi GK · Science basics',
    ('DSSSBT', 'Child Development & Pedagogy'): 'Teaching methodology · NCF and RTE · Inclusive education · Assessment',
    ('BSTET', 'Child Development & Pedagogy'): 'Adolescent psychology · Teaching methods · Assessment · Inclusive education · NEP 2020 and NCF-SE 2023',
    ('BSTET', 'Teaching & Research Aptitude'): 'Teaching aptitude · Classroom management · ICT in teaching',
}

# Career finder rows (build.py FIND): label, qualification level, ages, note
FIND = [
    dict(code='HTET', label='HTET (Haryana teacher eligibility, PRT/TGT/PGT)', q='12', min=0, max=None,
         desc='Eligibility test with no age limit; Level 1 needs 12th with a D.El.Ed, Level 2 a degree with a B.Ed, Level 3 a postgraduate degree with a B.Ed.'),
    dict(code='REET', label='REET (Rajasthan teacher eligibility)', q='12', min=0, max=None,
         desc='Eligibility test with no age limit; Level 1 needs 12th with a D.El.Ed, Level 2 a degree with a B.Ed (as reported).'),
    dict(code='UPTET', label='UPTET (Uttar Pradesh teacher eligibility)', q='grad', min=0, max=None,
         desc='Eligibility test with no age limit; needs a degree with a D.El.Ed/BTC, or a degree with a B.Ed for the upper primary level (as reported).'),
    dict(code='MAHATET', label='MAHA TET (Maharashtra teacher eligibility)', q='12', min=0, max=None,
         desc='Eligibility test with no age limit; Paper I needs 12th with a D.El.Ed, Paper II a degree with a B.Ed or D.El.Ed.'),
    dict(code='BSTET', label='Bihar STET (secondary teacher eligibility)', q='grad', min=21, max=37,
         desc='Paper 1 needs a degree in the subject (50%) and a B.Ed; Paper 2 a master’s degree. Upper age 37 for unreserved men, 40 for unreserved women and BC/EBC, 42 for SC/ST (as reported for 2026).'),
    dict(code='DSSSBT', label='DSSSB Assistant Teacher (Primary), Delhi', q='12', min=18, max=30,
         desc='Needs 12th with a D.El.Ed (or equivalent) and a CTET pass; upper age 30 in Advertisement 05/2025.'),
]

# Career and exam finder (tools/finder_rules.py ROUTES)
NONE = {'obc': 0, 'sc': 0, 'pwd': 0}
ROUTES = [
    dict(code='HTET', label='HTET (Haryana teacher eligibility)', q='12', req=['deled', 'bed'], min=0, max=None, rel=NONE, tags=['teach', 'state'], ok=True, st='Haryana', open=True,
         src=('HTET 2026 Information Bulletin (BSEH)', 'https://htet2026.org/htet2023/Information_Bulletin%20HTET-2026.pdf'),
         note='No age limit. Level 1 (PRT) needs Senior Secondary with a D.El.Ed (or B.El.Ed); Level 2 (TGT) a degree with a B.Ed; Level 3 (PGT) a postgraduate degree in the subject with a B.Ed.'),
    dict(code='REET', label='REET (Rajasthan teacher eligibility)', q='12', req=['deled', 'bed'], min=0, max=None, rel=NONE, tags=['teach', 'state'], ok=False, st='Rajasthan', open=True,
         note='No age limit. Level 1 needs Senior Secondary with a D.El.Ed; Level 2 a degree with a B.Ed. Not yet confirmed from the BSER notification.'),
    dict(code='UPTET', label='UPTET (Uttar Pradesh teacher eligibility)', q='grad', req=['deled', 'bed'], min=0, max=None, rel=NONE, tags=['teach', 'state'], ok=False, st='Uttar Pradesh', open=True,
         note='No age limit. As reported for Advertisement 10/2026: a degree with a D.El.Ed/BTC for the primary level; a degree with a B.Ed (or D.El.Ed) for the upper primary level. Not yet confirmed from the UPESSC advertisement.'),
    dict(code='MAHATET', label='MAHA TET (Maharashtra teacher eligibility)', q='12', req=['deled', 'bed'], min=0, max=None, rel=NONE, tags=['teach', 'state'], ok=False, st='Maharashtra', open=True,
         note='No age limit. Paper I needs HSC with a D.El.Ed; Paper II a degree with a B.Ed or D.El.Ed. Not yet confirmed from the MSCE advertisement.'),
    dict(code='BSTET', label='Bihar STET (secondary teacher eligibility)', q='grad', req=['bed'], min=21, max=37, rel={'obc': 3, 'sc': 5, 'pwd': 0}, tags=['teach', 'state'], ok=False, st='Bihar',
         note='As reported for 2026: Paper 1 needs a degree in the subject with 50% and a B.Ed; Paper 2 a master’s degree with 50% and a B.Ed. Not yet confirmed from the BSEB advertisement.'),
    dict(code='DSSSBT', label='DSSSB Assistant Teacher (Primary), Delhi', q='12', req=['deled'], min=18, max=30, rel=NONE, tags=['teach', 'state'], ok='part', st='Delhi',
         src=('DSSSB Advertisement 05/2025 (Assistant Teacher, Primary)', 'https://dsssb.delhi.gov.in'),
         note='Upper age 30 and the CTET requirement are from Advertisement 05/2025. Age relaxation follows Delhi government rules; check the advertisement for your category.'),
]

# Official past papers (tools/papers_official.py)
PAPERS = {
    'MAHATET': ([('MAHA TET (official, MSCE): previous question papers and answer keys', 'https://mahatet.in/Notices/QuestionPaper/ShowPreviousQuestionPapers')], ''),
}

HTET_SRC = ['BSEH: HTET 2026 Information Bulletin (official)', 'https://htet2026.org/htet2023/Information_Bulletin%20HTET-2026.pdf']
HTET_SCHED = ['BSEH: HTET 2026 examination schedule (official)', 'https://htet2026.org/htet2023/HTET_2026_Schedule_of_Examination.pdf']
KVS_SRC = ['CBSE: KVS and NVS recruitment notification 01/2025 (official)', 'https://www.cbse.gov.in/cbsenew/documents/Detailed_Notification_KVS_NVS_2025_13112025.pdf']
KVS_T1 = ['KVS and NVS public notice, 28 February 2026 (official)', 'https://cdnbbsr.s3waas.gov.in/s32d2ca7eedf739ef4c3800713ec482e1a/uploads/2026/02/2026022897.pdf']
KVS_PN9 = ['CBSE Press Note 9: KVS and NVS Tier 2 results (official)', 'https://www.cbse.gov.in/cbsenew/documents/Press_Note_9_KVS_NVS_2025_01092026.pdf']
DSSSB_HOME = ['DSSSB official website', 'https://dsssb.delhi.gov.in']
MAHA_HOME = ['MAHA TET official website (MSCE, Pune)', 'https://mahatet.in']
UPTET_C360 = ['Careers360: UPTET 2026 dates (UPESSC notice of 18 Nov 2026)', 'https://news.careers360.com/uptet-2026-registration-november-24-upessc-up-gov.in-exam-dates-february-26-27/amp']
REET_C360 = ['Careers360: REET 2027 (no new dates announced)', 'https://competition.careers360.com/articles/reet-2027']
REET_RES = ['Careers360: REET 2024 result and pass percentage', 'https://news.careers360.com/reet-2024-results-declared-at-reet2024-co-in-overall-pass-percentage-stands-at-50-77/amp']
STET_C360 = ['Careers360: Bihar STET 2026 notification, pattern and qualifying marks', 'https://news.careers360.com/bihar-stet-2026-notification-registration-date-exam-pattern-qualifying-percentage-bsebstet-org-thiyagarajan-sm-paper-1-2/amp']
STET_HOME = ['BSEB STET official website', 'https://bsebstet.org']

TET_ROLE = ['Teach your classes and plan lessons around how children learn.', 'Assess children continuously and support those who need extra help.', 'Take part in school activities, parent meetings and record keeping.']
TET_CAREER = [['Pass the TET', 'Eligibility certificate'], ['State recruitment exam', 'Assistant teacher posts'], ['Teacher', 'PRT or TGT'], ['Head teacher', 'Through promotion, as per state rules']]

GUIDE = {
 'HTET': {
  'name': 'HTET', 'full': 'Haryana Teacher Eligibility Test 2026', 'body': 'Board of School Education Haryana (BSEH), Bhiwani',
  'site': 'bseh.org.in', 'freq': 'Usually once a year', 'q': '12', 'qlabel': '12th + D.El.Ed / Grad + B.Ed / PG + B.Ed',
  'age': [18, None], 'noage': True, 'ageNote': 'No age limit for the test itself; the teacher post you apply for later has its own age limit.',
  'vac': 'Eligibility test (no vacancies)',
  'about': 'Haryana’s eligibility test for school teachers, in three levels: Level 1 for primary teachers (PRT, Classes 1–5), Level 2 for trained graduate teachers (TGT, Classes 6–8) and Level 3 for post graduate teachers (PGT). You need it to be appointed as a teacher in Haryana government and other recognised schools. The certificate is valid for life.',
  'who': 'Anyone who wants to teach in Haryana schools and has, or is completing, the teacher-training course for the level. You can take more than one level.',
  'qual': 'Level 1 (PRT): Senior Secondary with at least 50% (45% under the older NCTE route) and a D.El.Ed, or a 4-year B.El.Ed, or a degree with a D.El.Ed. Level 2 (TGT): a degree in the subject and a B.Ed. Level 3 (PGT): a postgraduate degree in the subject with 50% and a B.Ed. Candidates in the final year of the course can appear. The bulletin lists the exact rule for each subject.',
  'posts': [['Primary Teacher (PRT), after a separate recruitment', 'Haryana government schools', 'Level 6', '₹35,400'],
            ['Trained Graduate Teacher (TGT), after a separate recruitment', 'Haryana government schools', 'Level 7', '₹44,900']],
  'role': TET_ROLE, 'career': TET_CAREER,
  'careerNote': 'HTET only makes you eligible. Teacher posts in Haryana are filled through separate recruitments by the state.',
  'select': ['Online application at bseh.org.in (HTET 2026: 18–27 November 2026)', 'One paper per level: 150 questions, 150 marks, 2 hours 30 minutes, no negative marking',
             'Qualify with 60% (90 of 150); 55% (82 of 150) for SC and persons with disabilities of Haryana domicile', 'HTET certificate, valid for life, with no limit on attempts'],
  'relax': 'No age limit. Fee for one level: ₹1,200; ₹700 for SC and persons with disabilities of Haryana domicile (₹2,000/₹1,100 for two levels and ₹2,600/₹1,400 for three).',
  'src': [HTET_SRC, HTET_SCHED],
  'papers': [],
 },
 'REET': {
  'name': 'REET', 'full': 'Rajasthan Eligibility Assessment for Teachers', 'body': 'Board of Secondary Education Rajasthan (BSER), Ajmer',
  'site': 'rajeduboard.rajasthan.gov.in', 'freq': 'When the state announces it (last held 27 February 2025)', 'q': '12', 'qlabel': '12th + D.El.Ed / Grad + B.Ed',
  'age': [18, None], 'noage': True, 'ageNote': 'No age limit for the eligibility test; REET Mains (the recruitment exam) has its own age limit.',
  'vac': 'Eligibility test (no vacancies). REET Mains 2025 filled 7,759 posts (reported).',
  'about': 'Rajasthan’s eligibility test for teachers of Classes 1–5 (Level 1) and Classes 6–8 (Level 2). Passing it lets you sit REET Mains, the recruitment exam for Grade III teachers run by the Rajasthan Staff Selection Board. The certificate is reported to be valid for life.',
  'who': 'Anyone who wants to teach in Rajasthan government schools and has, or is completing, a D.El.Ed (Level 1) or a B.Ed (Level 2).',
  'qual': 'Level 1: Senior Secondary with a D.El.Ed (or equivalent). Level 2: a degree with a B.Ed (or equivalent). Check the BSER notification for the exact rules (as reported; the BSER website could not be read).',
  'posts': [['Level 1 Teacher (Grade III), after REET Mains', 'Rajasthan government schools', 'Level 10 (state)', 'As per state rules'],
            ['Level 2 Teacher (Grade III), after REET Mains', 'Rajasthan government schools', 'Level 10 (state)', 'As per state rules']],
  'role': TET_ROLE, 'career': [['Pass REET', 'Eligibility'], ['REET Mains (RSSB)', 'Recruitment exam'], ['Grade III Teacher', 'Level 1 or Level 2'], ['Senior Teacher (Grade II)', 'Through RPSC exam or promotion']],
  'careerNote': 'REET only makes you eligible. Teacher posts are filled through REET Mains, run by the Rajasthan Staff Selection Board.',
  'select': ['REET (eligibility): Level 1 and/or Level 2, 150 questions each, 150 marks, 2 hours 30 minutes', 'Qualify with 60% (55% for SC, ST, OBC and EWS), as reported',
             'REET Mains (recruitment) by RSSB for those who qualify', 'Document verification'],
  'relax': 'No age limit for the eligibility test. Reserved categories get 5% relaxation in the qualifying mark (as reported).',
  'src': [REET_C360, REET_RES], 'papers': [],
 },
 'UPTET': {
  'name': 'UPTET', 'full': 'Uttar Pradesh Teacher Eligibility Test 2026 (Advertisement 10/2026)', 'body': 'Uttar Pradesh Education Service Selection Commission (UPESSC), Prayagraj',
  'site': 'upessc.up.gov.in', 'freq': 'As announced by UPESSC', 'q': 'grad', 'qlabel': 'Grad + D.El.Ed / Grad + B.Ed',
  'age': [18, None], 'noage': True, 'ageNote': 'No age limit for the eligibility test; teacher recruitment exams have their own age limits.',
  'vac': 'Eligibility test (no vacancies)',
  'about': 'Uttar Pradesh’s eligibility test for teachers of Classes 1–5 (primary level) and Classes 6–8 (upper primary level). You need it for the state’s teacher recruitment exam (the Super TET) and for basic-school teacher posts. The certificate is reported to be valid for life.',
  'who': 'Graduates who have, or are completing, a D.El.Ed/BTC (primary) or a B.Ed (upper primary) and want to teach in Uttar Pradesh.',
  'qual': 'As reported for Advertisement 10/2026: primary level, a degree with a D.El.Ed/BTC (or an equivalent NCTE route such as a B.El.Ed); upper primary level, a degree with a D.El.Ed/BTC, or a degree (50%) with a B.Ed. Check the UPESSC advertisement for the exact rules.',
  'posts': [['Assistant Teacher (primary), after the Super TET', 'Basic schools, Uttar Pradesh', 'As per state rules', 'As per state rules']],
  'role': TET_ROLE, 'career': [['Pass UPTET', 'Eligibility'], ['Super TET', 'Assistant Teacher recruitment exam'], ['Assistant Teacher', 'Primary schools'], ['Head teacher', 'Through promotion']],
  'careerNote': 'UPTET only makes you eligible. Assistant Teacher posts are filled through the Super TET, which UPESSC also runs.',
  'select': ['Online registration from 24 November 2026; last date extended to 30 December 2026 (as reported)', 'Exam on 26 and 27 February 2027: 150 questions per level, 150 marks, 2 hours 30 minutes, no negative marking (as reported)',
             'Qualify with 60% (90 of 150); 55% (82 of 150) for reserved categories (as reported)', 'UPTET certificate'],
  'relax': 'No age limit. Fee per level: ₹1,000 (General, OBC, EWS), ₹500 (SC, ST), ₹300 (persons with disabilities), as reported.',
  'src': [UPTET_C360], 'papers': [],
 },
 'MAHATET': {
  'name': 'MAHA TET', 'full': 'Maharashtra Teacher Eligibility Test', 'body': 'Maharashtra State Council of Examination (MSCE), Pune',
  'site': 'mahatet.in', 'freq': 'Usually once a year', 'q': '12', 'qlabel': 'HSC + D.El.Ed / Grad + B.Ed',
  'age': [18, None], 'noage': True, 'ageNote': 'No age limit for the eligibility test.',
  'vac': 'Eligibility test (no vacancies)',
  'about': 'Maharashtra’s eligibility test for teachers: Paper I for Classes 1–5 and Paper II for Classes 6–8. The June 2026 exam was postponed on 27 June 2026, and the council has not yet announced a new date.',
  'who': 'Anyone who wants to teach in Maharashtra schools and has, or is completing, a D.El.Ed (Paper I) or a B.Ed (Paper II).',
  'qual': 'Paper I: HSC (12th) with a D.El.Ed or equivalent. Paper II: a degree with a B.Ed or D.El.Ed. Check the MSCE advertisement for the exact rules.',
  'posts': [['Primary teacher (Shikshak), after the state recruitment', 'Zilla parishad and other schools', 'As per state rules', 'As per state rules']],
  'role': TET_ROLE, 'career': TET_CAREER,
  'careerNote': 'MAHA TET only makes you eligible. Teacher posts in Maharashtra are filled through a separate state recruitment.',
  'select': ['Online application at mahatet.in (the 2026 window ran from 27 March to 24 April 2026)', 'Paper I and/or Paper II: 150 questions each, 150 marks, 2 hours 30 minutes, no negative marking (as reported)',
             'Qualify with 60% (55% for reserved categories and persons with disabilities), as reported', 'MAHA TET certificate'],
  'relax': 'No age limit. Fee: ₹1,000 for one paper and ₹1,200 for both; ₹700 and ₹900 for SC, ST and persons with disabilities (official fee page).',
  'src': [MAHA_HOME, ['MSCE: MAHA TET exam fee (official)', 'https://mahatet.in/Notices/ExamFee']],
  'papers': [['MAHA TET (official): previous question papers and answer keys', 'https://mahatet.in/Notices/QuestionPaper/ShowPreviousQuestionPapers']],
 },
 'BSTET': {
  'name': 'Bihar STET', 'full': 'Bihar Secondary Teacher Eligibility Test 2026', 'body': 'Bihar School Examination Board (BSEB), Patna',
  'site': 'bsebstet.org', 'freq': 'Usually once a year', 'q': 'grad', 'qlabel': 'Grad + B.Ed / PG + B.Ed',
  'age': [21, 37], 'ageNote': 'As reported for 2026: 21 to 37 for unreserved men, up to 40 for unreserved women and BC/EBC, and up to 42 for SC and ST, as on 1 August 2026.',
  'vac': 'Eligibility test (no vacancies)',
  'about': 'Bihar’s eligibility test for teachers of secondary (Classes 9–10, Paper 1) and higher secondary (Classes 11–12, Paper 2) schools, in one subject. The 2026 computer-based test was held from 25 October to 21 November 2026 (as reported); the result is awaited.',
  'who': 'Graduates (Paper 1) or postgraduates (Paper 2) with a B.Ed who want to teach their subject in Bihar’s secondary and higher secondary schools.',
  'qual': 'As reported for 2026: Paper 1, a bachelor’s degree in the subject with 50% and a B.Ed (or a 4-year integrated B.A./B.Sc. B.Ed); Paper 2, a master’s degree in the subject with 50% and a B.Ed.',
  'posts': [['Secondary or higher secondary teacher, after the state recruitment', 'Bihar government schools', 'As per state rules', 'As per state rules']],
  'role': ['Teach your subject to Classes 9–12 and prepare students for board exams.', 'Plan lessons and assess students through the year.', 'Take part in school activities and examination duties.'],
  'career': [['Pass STET', 'Eligibility'], ['Teacher recruitment (BPSC)', 'School teacher posts'], ['Secondary teacher', 'Classes 9–12'], ['Head master', 'Through promotion']],
  'careerNote': 'STET only makes you eligible. Teacher posts are filled through separate recruitments.',
  'select': ['Computer-based test: 150 questions in 150 minutes, no negative marking (as reported)', '100 questions on your subject and 50 on teaching aptitude and other competencies (as reported)',
             'Qualify with 50% (General), 45.5% (BC), 42.5% (EBC), 40% (SC, ST, persons with disabilities and women), as reported'],
  'relax': 'Fee for one paper: ₹960 (General, BC, EBC, EWS) and ₹760 (SC, ST, persons with disabilities), as reported. Relaxations apply only to Bihar domicile.',
  'src': [STET_C360, STET_HOME], 'papers': [],
 },
 'KVSNVS': {
  'name': 'KVS NVS Teacher', 'full': 'KVS and NVS Teacher Recruitment (PRT, TGT, PGT), Notification 01/2025', 'body': 'Kendriya Vidyalaya Sangathan and Navodaya Vidyalaya Samiti (exam by CBSE)',
  'site': 'kvsangathan.nic.in', 'freq': 'When vacancies are notified', 'q': 'grad', 'qlabel': '12th + D.El.Ed + CTET / Grad + B.Ed + CTET / PG + B.Ed',
  'age': [18, None], 'noage': True, 'ageNote': 'The upper age limit differs by post (PRT, TGT, PGT); check the notification for your post.',
  'vac': '14,967 in the notification (KVS 9,126; NVS 5,841); a later corrigendum raised the KVS figures (reported total 15,762)',
  'about': 'The combined recruitment of teachers and other staff for Kendriya Vidyalayas and Jawahar Navodaya Vidyalayas. The 2025 drive had Tier 1 on 10–11 January 2026 and Tier 2 from 27 to 31 March 2026; results came out in phases from August 2026. No new drive has been announced yet.',
  'who': 'Trained teachers who want central government school jobs: PRT (Classes 1–5), TGT (Classes 6–10) and PGT (Classes 11–12).',
  'qual': 'PRT: Senior Secondary with a D.El.Ed (or equivalent) and CTET Paper I. TGT: a degree in the subject with a B.Ed and CTET Paper II. PGT: a master’s degree in the subject with a B.Ed. See the notification for each subject’s rule.',
  'posts': [['Primary Teacher (PRT)', 'Kendriya Vidyalayas', 'Level 6', '₹35,400'], ['Trained Graduate Teacher (TGT)', 'KVs and JNVs', 'Level 7', '₹44,900'], ['Post Graduate Teacher (PGT)', 'KVs and JNVs', 'Level 8', '₹47,600']],
  'role': ['Teach your subject or classes in a Kendriya or Navodaya Vidyalaya.', 'In Navodaya Vidyalayas, which are residential, take part in hostel and house duties.', 'Assess students and take part in co-curricular work.'],
  'career': [['PRT / TGT / PGT', 'Entry'], ['Head Master / Vice-Principal', 'Through promotion'], ['Principal', 'Through promotion or direct recruitment']],
  'careerNote': 'Postings can be anywhere in India, and NVS posts are in residential schools.',
  'select': ['Tier 1 (screening): 100 questions, 300 marks, 2 hours, −1 per wrong answer', 'Tier 2 (subject knowledge): 60 objective (60 marks, −0.25) + 10 descriptive (40 marks), 2 hours 30 minutes',
             'Interview (100 marks); final merit is 85% Tier 2 and 15% interview', 'Document verification'],
  'relax': 'Fee for PRT, TGT and PGT: ₹1,500 exam fee + ₹500 processing fee; SC, ST, persons with disabilities and ex-servicemen pay only the processing fee. Age relaxation as per Government of India rules.',
  'src': [KVS_SRC, KVS_T1, KVS_PN9], 'papers': [],
 },
 'DSSSBT': {
  'name': 'DSSSB Teacher', 'full': 'DSSSB Teacher Recruitment: Assistant Teacher (Primary), TGT and PGT', 'body': 'Delhi Subordinate Services Selection Board (DSSSB)',
  'site': 'dsssb.delhi.gov.in', 'freq': 'Post-wise advertisements through the year', 'q': '12', 'qlabel': '12th + D.El.Ed + CTET / Grad + B.Ed + CTET',
  'age': [18, 30], 'ageNote': 'Assistant Teacher (Primary): up to 30 years in Advertisement 05/2025. TGT and PGT have their own limits; check each advertisement.',
  'vac': 'Varies by advertisement (Assistant Teacher (Primary), Advertisement 05/2025: 1,180)',
  'about': 'DSSSB recruits teachers for Delhi government schools (Directorate of Education), the NDMC and other Delhi bodies. Each post code is advertised and examined separately. Assistant Teacher (Primary) and TGT have one computer-based exam of 200 questions.',
  'who': 'Trained teachers who want Delhi government school jobs.',
  'qual': 'Assistant Teacher (Primary): Senior Secondary with a D.El.Ed (or equivalent) and a CTET pass. TGT: a degree with the subject, a B.Ed and CTET Paper II. PGT: a master’s degree in the subject with a B.Ed.',
  'posts': [['Assistant Teacher (Primary)', 'Directorate of Education and NDMC, Delhi', 'Level 6', '₹35,400'], ['Trained Graduate Teacher (TGT)', 'Directorate of Education, Delhi', 'Level 7', '₹44,900']],
  'role': TET_ROLE, 'career': [['Assistant Teacher (Primary) / TGT', 'Entry'], ['PGT', 'Through promotion or the PGT exam'], ['Vice-Principal / Principal', 'Through promotion']],
  'careerNote': 'Each DSSSB post code is a separate recruitment, so watch for the advertisement of your subject.',
  'select': ['One computer-based exam: 200 questions, 200 marks, 2 hours, −0.25 per wrong answer', 'Section A (100): General Awareness, Reasoning, Numerical Ability, Hindi and English, 20 each',
             'Section B (100): your subject; for Assistant Teacher (Primary) the NCTE curriculum including teaching methodology', 'Minimum in Section B: 40% (General, EWS), 35% (OBC), 30% (SC, ST, persons with disabilities)'],
  'relax': 'Fee ₹100; women, SC, ST, persons with disabilities and ex-servicemen are exempt (Advertisement 05/2025).',
  'src': [DSSSB_HOME], 'papers': [],
 },
}


def _st(name, time, neg, rows):
    return {'name': name, 'time': time, 'neg': neg, 'rows': rows}


SYL = {
 'HTET': {
  'name': 'HTET', 'level': '12th + D.El.Ed (Level 1) / Graduate + B.Ed (Level 2) / PG + B.Ed (Level 3)',
  'weight': {'Level 1 (PRT)': [['Child Development and Pedagogy', 30, 30], ['Languages (Hindi 15, English 15)', 30, 30], ['General Studies (Quantitative Aptitude 10, Reasoning 10, Haryana GK and Awareness 10)', 30, 30], ['Mathematics', 30, 30], ['Environmental Studies', 30, 30]]},
  'stages': [_st('Level 1: PRT (Classes 1–5)', '2 hr 30 min', 'None', [['Child Development & Pedagogy', 30, 30], ['Languages (Hindi + English)', 30, 30], ['General Studies', 30, 30], ['Mathematics', 30, 30], ['Environmental Studies', 30, 30]]),
             _st('Level 2: TGT (Classes 6–8)', '2 hr 30 min', 'None', [['Child Development & Pedagogy', 30, 30], ['Languages (Hindi + English)', 30, 30], ['General Studies', 30, 30], ['Subject (as opted)', 60, 60]]),
             _st('Level 3: PGT', '2 hr 30 min', 'None', [['Child Development & Pedagogy', 30, 30], ['Languages (Hindi + English)', 30, 30], ['General Studies', 30, 30], ['Subject (as opted)', 60, 60]])],
  'wsrc': 'Scheme from the HTET 2026 Information Bulletin of BSEH (official): one mark per question, four options, no negative marking.',
  'note': 'This site covers Level 1 fully, and the common sections (Child Development and Pedagogy, Languages and General Studies) of Levels 2 and 3. Subject papers for Levels 2 and 3 are not covered here yet.',
  'official': {'Child Development and Pedagogy': ['Child development for the age group of the level (6–11 years for Level 1, 11–16 for Level 2, 14–17 for Level 3)', 'Concept of inclusive education and children with special needs', 'Learning and pedagogy'],
               'Languages': ['Hindi (15 questions): comprehension, grammar and pedagogy', 'English (15 questions): comprehension, grammar and pedagogy'],
               'General Studies': ['Quantitative aptitude (10)', 'Reasoning ability (10)', 'Haryana general knowledge and general awareness (10)'],
               'Mathematics and Environmental Studies (Level 1)': ['Content of NCERT/Haryana Board Classes 1–5, difficulty up to secondary level', 'Pedagogical issues'],
               'Subject (Levels 2 and 3)': ['Level 2: content of Classes 6–10, difficulty up to senior secondary', 'Level 3: content of Classes 9–12, difficulty up to postgraduate level']},
  'officialSrc': HTET_SRC,
 },
 'REET': {
  'name': 'REET', 'level': '12th + D.El.Ed (Level 1) / Graduate + B.Ed (Level 2)',
  'weight': {'Level 1 (Classes 1–5)': [['Child Development and Pedagogy', 30, 30], ['Language I', 30, 30], ['Language II', 30, 30], ['Mathematics', 30, 30], ['Environmental Studies', 30, 30]]},
  'stages': [_st('Level 1 (Classes 1–5)', '2 hr 30 min', 'None (as reported)', [['Child Development & Pedagogy', 30, 30], ['Language I', 30, 30], ['Language II', 30, 30], ['Mathematics', 30, 30], ['Environmental Studies', 30, 30]]),
             _st('Level 2 (Classes 6–8)', '2 hr 30 min', 'None (as reported)', [['Child Development & Pedagogy', 30, 30], ['Language I', 30, 30], ['Language II', 30, 30], ['Mathematics & Science, or Social Studies', 60, 60]])],
  'wsrc': 'Pattern as reported by Careers360 and Adda247 for the last REET; the BSER website could not be read on 20 December 2026.',
  'note': 'This site covers Level 1 in full (Hindi as Language I, English as Language II) and the common sections of Level 2. Rajasthan topics appear in EVS.',
  'official': {'Child Development and Pedagogy': ['Child development, learning and pedagogy, inclusive education'], 'Language I and Language II': ['Comprehension (prose and poem)', 'Grammar', 'Pedagogy of language development'],
               'Mathematics': ['Content of Classes 1–5', 'Pedagogical issues'], 'Environmental Studies': ['Content of Classes 1–5, including Rajasthan’s geography, water, crops and culture', 'Pedagogical issues']},
  'officialSrc': REET_C360,
 },
 'UPTET': {
  'name': 'UPTET', 'level': 'Graduate + D.El.Ed (primary) / Graduate + B.Ed (upper primary)',
  'weight': {'Primary level (Classes 1–5)': [['Child Development and Pedagogy', 30, 30], ['Language I: Hindi', 30, 30], ['Language II: English, Urdu or Sanskrit', 30, 30], ['Mathematics', 30, 30], ['Environmental Studies', 30, 30]]},
  'stages': [_st('Primary level (Classes 1–5)', '2 hr 30 min', 'None (as reported)', [['Child Development & Pedagogy', 30, 30], ['Language I: Hindi', 30, 30], ['Language II (English, Urdu or Sanskrit)', 30, 30], ['Mathematics', 30, 30], ['Environmental Studies', 30, 30]]),
             _st('Upper primary level (Classes 6–8)', '2 hr 30 min', 'None (as reported)', [['Child Development & Pedagogy', 30, 30], ['Language I: Hindi', 30, 30], ['Language II', 30, 30], ['Mathematics & Science, or Social Studies', 60, 60]])],
  'wsrc': 'Pattern as reported for Advertisement 10/2026 (Careers360 and a copy of the advertisement); the UPESSC website could not be read on 20 December 2026. Questions are in Hindi and English, except the language sections.',
  'note': 'This site covers the primary level in full (English as Language II). For the upper primary level it has the common sections and full mock tests for both choices: Mathematics and Science, and Social Studies.',
  'official': {'Child Development and Pedagogy': ['Child development, learning and pedagogy, inclusive education'], 'Language I (Hindi) and Language II': ['Comprehension', 'Grammar', 'Language pedagogy'],
               'Mathematics': ['Content of Classes 1–5', 'Pedagogy'], 'Environmental Studies': ['Family, food, health, water, shelter, plants and animals, environment, our country and state', 'Pedagogy']},
  'officialSrc': UPTET_C360,
 },
 'MAHATET': {
  'name': 'MAHA TET', 'level': 'HSC + D.El.Ed (Paper I) / Graduate + B.Ed (Paper II)',
  'weight': {'Paper I (Classes 1–5)': [['Child Development and Pedagogy', 30, 30], ['Language I', 30, 30], ['Language II', 30, 30], ['Mathematics', 30, 30], ['Environmental Studies', 30, 30]]},
  'stages': [_st('Paper I (Classes 1–5)', '2 hr 30 min', 'None (as reported)', [['Child Development & Pedagogy', 30, 30], ['Language I', 30, 30], ['Language II', 30, 30], ['Mathematics', 30, 30], ['Environmental Studies', 30, 30]]),
             _st('Paper II (Classes 6–8)', '2 hr 30 min', 'None (as reported)', [['Child Development & Pedagogy', 30, 30], ['Language I', 30, 30], ['Language II', 30, 30], ['Mathematics & Science, or Social Studies', 60, 60]])],
  'wsrc': 'Section split as reported by Careers360. The MSCE advertisement (official) confirms Paper I for Classes 1–5 and Paper II for Classes 6–8, and that papers are set in nine languages.',
  'note': 'This site covers Paper I in English: Child Development and Pedagogy, English, Mathematics and EVS. The Marathi language section is not covered here.',
  'official': {'Child Development and Pedagogy': ['Child development, learning and pedagogy, inclusive education'], 'Language I and Language II': ['Comprehension, grammar and language pedagogy'],
               'Mathematics': ['Content of Classes 1–5', 'Pedagogy'], 'Environmental Studies': ['Content of Classes 1–5, including Maharashtra', 'Pedagogy']},
  'officialSrc': ['MSCE: MAHA TET syllabus (official PDF)', 'https://mahatet.in/Main/DownloadMedia?folderName=ImportantDocuments&fileName=MAHATET_Syllabus.pdf'],
 },
 'BSTET': {
  'name': 'Bihar STET', 'level': 'Graduate + B.Ed (Paper 1) / PG + B.Ed (Paper 2)',
  'weight': {'Paper 1 or Paper 2 (one subject)': [['Subject content', 100, 100], ['Teaching aptitude and other competencies', 50, 50]]},
  'stages': [_st('Paper 1 (secondary) or Paper 2 (higher secondary)', '2 hr 30 min', 'None (as reported)', [['Your subject', 100, 100], ['Teaching aptitude and other competencies', 50, 50]])],
  'wsrc': 'Pattern as reported for STET 2026 by Careers360 and Adda247 (from the BSEB advertisement); the BSEB STET website listed only STET 2025 items when checked on 20 December 2026.',
  'note': 'This site covers the 50-question teaching part (child and adolescent psychology, teaching methods, assessment, inclusive education and education policy). Subject papers are not covered here.',
  'official': {'Subject (100 questions)': ['Your chosen subject at graduate level (Paper 1) or postgraduate level (Paper 2)'], 'Teaching aptitude (50 questions)': ['Teaching aptitude, educational psychology, methods, assessment and other competencies']},
  'officialSrc': STET_C360,
 },
 'KVSNVS': {
  'name': 'KVS NVS Teacher', 'level': '12th + D.El.Ed / Graduate + B.Ed / PG + B.Ed, with CTET for PRT and TGT',
  'weight': {'Tier 1 (common to PRT, TGT and PGT)': [['General Reasoning', 20, 60], ['Numeric Ability', 20, 60], ['Basic Computer Literacy', 20, 60], ['General Knowledge', 20, 60], ['Language Competency: English', 10, 30], ['Language Competency: another Indian language', 10, 30]]},
  'stages': [_st('Tier 1 (screening, OMR)', '2 hours', '−1 mark per wrong answer (+3 for a correct one)', [['General Reasoning', 20, 60], ['Numeric Ability', 20, 60], ['Basic Computer Literacy', 20, 60], ['General Knowledge', 20, 60], ['English', 10, 30], ['Another Indian language', 10, 30]]),
             _st('Tier 2 (subject knowledge)', '2 hr 30 min', '−0.25 per wrong objective answer', [['Objective questions on the subject', 60, 60], ['Descriptive questions', 10, 40]])],
  'wsrc': 'Scheme from the KVS and NVS recruitment notification 01/2025 published by CBSE (official). Tier 1 is for screening (1:10 of vacancies); Tier 2 and the interview decide merit.',
  'note': 'This site covers Tier 1 in full, with Hindi as the other Indian language. Tier 2 subject papers are not covered here.',
  'official': {'Tier 1 (100 questions)': ['General Reasoning', 'Numeric Ability', 'Basic Computer Literacy', 'General Knowledge', 'Language Competency Test: English', 'Language Competency Test: one other modern Indian language'],
               'Tier 2': ['Subject knowledge of the post (detailed syllabus on the KVS and NVS websites)']},
  'officialSrc': KVS_SRC,
 },
 'DSSSBT': {
  'name': 'DSSSB Teacher', 'level': '12th + D.El.Ed + CTET (Primary) / Graduate + B.Ed + CTET (TGT)',
  'weight': {'Section A (common)': [['General Awareness', 20, 20], ['General Intelligence and Reasoning', 20, 20], ['Arithmetical and Numerical Ability', 20, 20], ['Hindi Language and Comprehension', 20, 20], ['English Language and Comprehension', 20, 20]],
             'Section B': [['Subject (Primary: NCTE curriculum including teaching methodology)', 100, 100]]},
  'stages': [_st('One-tier exam (Assistant Teacher Primary and TGT)', '2 hours', '−0.25 per wrong answer', [['Section A: General Awareness', 20, 20], ['Section A: Reasoning', 20, 20], ['Section A: Numerical Ability', 20, 20], ['Section A: Hindi', 20, 20], ['Section A: English', 20, 20], ['Section B: Subject', 100, 100]])],
  'wsrc': 'Scheme from DSSSB’s examination scheme (Annexure A) and Advertisement 05/2025 for Assistant Teacher (Primary), both official.',
  'note': 'This site covers Section A in full and teaching methodology for Section B. Subject papers for TGT are not covered here.',
  'official': {'Section A (100 questions)': ['General Awareness', 'General Intelligence and Reasoning Ability', 'Arithmetical and Numerical Ability', 'Hindi Language and Comprehension', 'English Language and Comprehension'],
               'Section B (100 questions)': ['Subject concerned; for Assistant Teacher (Primary), the NCTE curriculum including teaching methodology']},
  'officialSrc': DSSSB_HOME,
 },
}

UPD = {
 'HTET': {'updated': '20 December 2026', 'official': ['HTET 2026 portal (BSEH)', 'https://htet2026.org/'],
          'intro': 'HTET 2026 is on 26 and 27 December 2026. Admit cards are on the BSEH website from 19 December. Reach the centre at least 2 hours 10 minutes before the exam starts.',
          'stages': [['Applications', '18–27 November 2026 (closed); corrections 28–29 November', 'done'], ['Admit card', 'From 19 December 2026 at bseh.org.in', 'done'],
                     ['Exam', 'Level 3 (PGT): Saturday 26 December, 3:00–5:30 pm. Level 2 (TGT): Sunday 27 December, 10:00 am–12:30 pm. Level 1 (PRT): Sunday 27 December, 3:00–5:30 pm', 'next'],
                     ['Answer key and result', 'After the exam; not announced yet', 'wait']],
          'src': [HTET_SCHED, ['BSEH circular 29 of 18 December 2026: admit cards and exam instructions (official)', 'https://bseh.org.in/uploads/files/b15973f37f27f95289237266da1a1898.pdf']]},
 'REET': {'updated': '20 December 2026', 'official': ['BSER official website', 'https://rajeduboard.rajasthan.gov.in'],
          'intro': 'No new REET has been announced. The last REET was held on 27 February 2025 and its result came on 8 May 2025. REET Mains 2025 (7,759 posts) was held in January 2026, with results from 27 May 2026 (as reported).',
          'stages': [['Notification', 'Not announced yet', 'wait'], ['Exam', 'Not announced yet', 'wait']],
          'src': [REET_C360, REET_RES]},
 'UPTET': {'updated': '23 December 2026', 'official': ['UPESSC official website', 'https://upessc.up.gov.in'],
           'intro': 'UPTET 2026 (Advertisement 10/2026) is on 26 and 27 February 2027. By its notice of 23 December 2026, UPESSC extended the last date to apply and pay the fee to 30 December 2026; corrections close on 3 January 2027 (as reported).',
           'stages': [['Registration', 'From 24 November to 30 December 2026 (extended; after one-time registration)', 'live'], ['Fee payment', 'Last date 30 December 2026', 'next'], ['Corrections', 'Until 3 January 2027', 'next'],
                      ['Admit card', 'Before the exam; not announced yet', 'wait'], ['Exam', '26 and 27 February 2027', 'wait']],
           'src': [['Adda247: UPTET 2026 last date extended to 30 December', 'https://www.adda247.com/teaching-jobs-exam/uptet-notification-2026-out/'], UPTET_C360]},
 'MAHATET': {'updated': '20 December 2026', 'official': MAHA_HOME,
             'intro': 'The June 2026 MAHA TET was postponed on 27 June 2026 and no new date has been announced. The council has warned that a letter giving 6 July 2026 as the new date is fake. Registered candidates are reported not to need to apply again.',
             'stages': [['Applications', '27 March to 24 April 2026 (closed)', 'done'], ['Exam', 'Postponed on 27 June 2026; new date not announced', 'wait']],
             'src': [MAHA_HOME, ['MSCE Pune official website', 'https://mscepune.in']]},
 'BSTET': {'updated': '20 December 2026', 'official': STET_HOME,
           'intro': 'The STET 2026 computer-based test was held from 25 October to 21 November 2026. The provisional answer key came on 8 December with objections until 12 December. The result is awaited (as reported).',
           'stages': [['Applications', '17 August to 22 September 2026 (closed)', 'done'], ['Exam', '25 October to 21 November 2026', 'done'], ['Provisional answer key', '8 December 2026; objections until 12 December', 'done'], ['Result', 'Not announced yet', 'wait']],
           'src': [STET_C360, ['Careers360: Bihar STET 2026 answer key', 'https://competition.careers360.com/articles/bihar-stet']]},
 'KVSNVS': {'updated': '20 December 2026', 'official': ['CBSE recruitment page', 'https://www.cbse.gov.in/cbsenew/recruitment.html'],
            'intro': 'The 2025 KVS and NVS drive is in its last stage: Tier 2 results came out in phases from August 2026, with interviews for some posts. No new drive has been announced.',
            'stages': [['Applications', '14 November to 4 December 2025', 'done'], ['Tier 1', '10–11 January 2026', 'done'], ['Tier 2', '27–31 March 2026', 'done'], ['Results and interviews', 'In phases from August 2026', 'done'], ['Next drive', 'Not announced yet', 'wait']],
            'src': [KVS_SRC, KVS_T1, KVS_PN9]},
 'DSSSBT': {'updated': '20 December 2026', 'official': DSSSB_HOME,
            'intro': 'DSSSB examines each teacher post code separately. The Assistant Teacher (Primary) exam under Advertisement 05/2025 was held in February and March 2026. No TGT or PRT exam for 2027 is on DSSSB’s exam notices yet.',
            'stages': [['Assistant Teacher (Primary), Advertisement 05/2025', 'Applications 17 September to 16 October 2025; exam February–March 2026', 'done'], ['Physical Education Teacher (post code 41/22)', 'Exam 14–15 December 2026', 'done'], ['Next TGT or PRT exam', 'Not announced yet', 'wait']],
            'src': [DSSSB_HOME]},
}

UPC = [
    dict(d='2026-12-26', end='2026-12-27', when='26–27 Dec 2026', code='HTET', event='HTET 2026 (Level 3 on 26 Dec; Levels 2 and 1 on 27 Dec)', st='official', src=HTET_SCHED),
    dict(d='2026-12-30', when='Apply by 30 Dec 2026 (extended; corrections till 3 Jan 2027)', code='UPTET', event='UPTET 2026 applications and fee payment close', st='tentative', src=['Adda247: UPTET 2026 (UPESSC notice of 23 Dec 2026)', 'https://www.adda247.com/teaching-jobs-exam/uptet-notification-2026-out/']),
    dict(d='2027-02-26', end='2027-02-27', when='26–27 Feb 2027', code='UPTET', event='UPTET 2026 (Advertisement 10/2026), primary and upper primary', st='tentative', src=UPTET_C360),
]
AWAIT = [
    dict(code='MAHATET', note='MAHA TET 2026: the June exam was postponed on 27 June 2026; no new date yet.', src=MAHA_HOME),
    dict(code='BSTET', note='Bihar STET 2026: exam held 25 Oct–21 Nov 2026; result awaited.', src=STET_C360),
    dict(code='REET', note='REET: no new eligibility exam announced since February 2025.', src=REET_C360),
    dict(code='KVSNVS', note='KVS and NVS teachers: the 2025 drive is finishing; no new drive announced yet.', src=['CBSE recruitment page (official)', 'https://www.cbse.gov.in/cbsenew/recruitment.html']),
    dict(code='DSSSBT', note='DSSSB teachers: no TGT or Assistant Teacher (Primary) exam for 2027 announced yet.', src=DSSSB_HOME),
]
# Exam facts checked on the official site or the named report (shown as "Facts last checked")
CHECKED = {k: '2026-12-20' for k in ORDER}
_NOPAP = 'We could not find a public archive of past question papers on {b} website when we checked on 20 December 2026.'
_PNOTE = {'HTET': _NOPAP.format(b='the BSEH'), 'REET': 'The BSER website could not be opened when we checked on 20 December 2026, so no official past papers are linked here.',
          'UPTET': 'The UPESSC website could not be opened when we checked on 20 December 2026, so no official past papers are linked here.',
          'BSTET': _NOPAP.format(b='the BSEB STET'), 'KVSNVS': _NOPAP.format(b='the CBSE, KVS or NVS'), 'DSSSBT': _NOPAP.format(b='the DSSSB')}
for _k, _n in _PNOTE.items():
    GUIDE[_k]['papersNote'] = _n

_PJ = _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), 'teacher_practice.json')
QUESTIONS = _json.load(open(_PJ, encoding='utf-8')) if _os.path.exists(_PJ) else []

_C = 'As in the real exam: 150 questions, 150 marks, 2 hours 30 minutes, no negative marking, and you can move freely between sections.'
MOCKS = [
    dict(slug='htet-level-1-mock-test-1', code='HTET', title='HTET Level 1 (PRT, Classes 1–5): Full Mock Test 1', mins=150, sectional=False,
         sections=[('Child Development and Pedagogy', 'htet1_cdp', 1, 0, None), ('Languages: Hindi and English', 'htet1_lang', 1, 0, None), ('General Studies: Quantitative Aptitude, Reasoning and Haryana GK', 'htet1_gs', 1, 0, None),
                   ('Mathematics', 'htet1_mat', 1, 0, None), ('Environmental Studies', 'htet1_evs', 1, 0, None)],
         setting=_C + ' The Languages section has 15 Hindi and 15 English questions, and General Studies has 10 each on quantitative aptitude, reasoning and Haryana GK, as in the HTET 2026 bulletin.',
         qual=dict(pct=60, text='HTET qualifying mark is 60% (90 of 150); 55% (82 of 150) for SC and persons with disabilities of Haryana domicile.')),
    dict(slug='htet-level-1-mock-test-2', code='HTET', title='HTET Level 1 (PRT, Classes 1–5): Full Mock Test 2', mins=150, sectional=False,
         sections=[('Child Development and Pedagogy', 'htet2_cdp', 1, 0, None), ('Languages: Hindi and English', 'htet2_lang', 1, 0, None), ('General Studies: Quantitative Aptitude, Reasoning and Haryana GK', 'htet2_gs', 1, 0, None),
                   ('Mathematics', 'htet2_mat', 1, 0, None), ('Environmental Studies', 'htet2_evs', 1, 0, None)],
         setting=_C + ' The Languages section has 15 Hindi and 15 English questions, and General Studies has 10 each on quantitative aptitude, reasoning and Haryana GK, as in the HTET 2026 bulletin.',
         qual=dict(pct=60, text='HTET qualifying mark is 60% (90 of 150); 55% (82 of 150) for SC and persons with disabilities of Haryana domicile.')),
    dict(slug='reet-level-1-mock-test-1', code='REET', title='REET Level 1 (Classes 1–5): Full Mock Test 1', mins=150, sectional=False,
         sections=[('Child Development and Pedagogy', 'reet1_cdp', 1, 0, None), ('Language I: Hindi', 'reet1_hin', 1, 0, None), ('Language II: English', 'reet1_eng', 1, 0, None),
                   ('Mathematics', 'reet1_mat', 1, 0, None), ('Environmental Studies', 'reet1_evs', 1, 0, None)],
         setting=_C + ' This mock uses Hindi as Language I and English as Language II, and the EVS section includes Rajasthan topics.',
         qual=dict(pct=60, text='REET qualifying mark is reported as 60% (90 of 150), and 55% for SC, ST, OBC and EWS candidates.')),
    dict(slug='uptet-primary-mock-test-1', code='UPTET', title='UPTET Primary Level (Classes 1–5): Full Mock Test 1', mins=150, sectional=False,
         sections=[('Child Development and Pedagogy', 'uptet1_cdp', 1, 0, None), ('Language I: Hindi', 'uptet1_hin', 1, 0, None), ('Language II: English', 'uptet1_eng', 1, 0, None),
                   ('Mathematics', 'uptet1_mat', 1, 0, None), ('Environmental Studies', 'uptet1_evs', 1, 0, None)],
         setting=_C + ' This mock uses English as Language II, and the EVS section includes Uttar Pradesh topics.',
         qual=dict(pct=60, text='UPTET qualifying mark is reported as 60% (90 of 150), and 55% (82 of 150) for reserved categories.')),
    dict(slug='uptet-primary-mock-test-2', code='UPTET', title='UPTET Primary Level (Classes 1–5): Full Mock Test 2', mins=150, sectional=False,
         sections=[('Child Development and Pedagogy', 'uptet2_cdp', 1, 0, None), ('Language I: Hindi', 'uptet2_hin', 1, 0, None), ('Language II: English', 'uptet2_eng', 1, 0, None),
                   ('Mathematics', 'uptet2_mat', 1, 0, None), ('Environmental Studies', 'uptet2_evs', 1, 0, None)],
         setting=_C + ' This mock uses English as Language II, and the EVS section includes Uttar Pradesh topics.',
         qual=dict(pct=60, text='UPTET qualifying mark is reported as 60% (90 of 150), and 55% (82 of 150) for reserved categories.')),
    dict(slug='maha-tet-paper-1-mock-test-1', code='MAHATET', title='MAHA TET Paper I (Classes 1–5), English Medium: Mock Test 1', mins=120, sectional=False,
         sections=[('Child Development and Pedagogy', 'mtet1_cdp', 1, 0, None), ('English', 'mtet1_eng', 1, 0, None), ('Mathematics', 'mtet1_mat', 1, 0, None), ('Environmental Studies', 'mtet1_evs', 1, 0, None)],
         setting='The real Paper I has 150 questions in 2 hours 30 minutes (one mark each, no negative marking). This mock has four of its five sections, 120 questions in 120 minutes; the Marathi language section is not included.',
         qual=dict(pct=60, text='MAHA TET qualifying mark is reported as 60%, and 55% for reserved categories and persons with disabilities.')),
    dict(slug='kvs-nvs-teacher-tier-1-mock-test-1', code='KVSNVS', title='KVS and NVS Teacher (PRT, TGT, PGT) Tier 1: Full Mock Test 1', mins=120, sectional=False,
         sections=[('General Reasoning', 'kvs_rsn', 3, 1, None), ('Numeric Ability', 'kvs_num', 3, 1, None), ('Basic Computer Literacy', 'kvs_comp', 3, 1, None),
                   ('General Knowledge', 'kvs_gk', 3, 1, None), ('Language Competency: English', 'kvs_eng', 3, 1, None), ('Language Competency: Hindi', 'kvs_hin', 3, 1, None)],
         setting='As in the real Tier 1: 100 questions, 300 marks (3 each), 2 hours, 1 mark deducted for every wrong answer, and you can move freely between parts. Hindi is used as the other Indian language. Tier 1 is a screening test: candidates are shortlisted for Tier 2 in the ratio 1:10 of vacancies, so there is no fixed pass mark.',
         qual=None),
    dict(slug='dsssb-teacher-section-a-mock-test-1', code='DSSSBT', title='DSSSB Teacher (Assistant Teacher Primary and TGT) Section A: Mock Test 1', mins=60, sectional=False,
         sections=[('General Awareness', 'dsssb_ga', 1, 0.25, None), ('General Intelligence and Reasoning', 'dsssb_rsn', 1, 0.25, None), ('Arithmetical and Numerical Ability', 'dsssb_num', 1, 0.25, None),
                   ('Hindi Language and Comprehension', 'dsssb_hin', 1, 0.25, None), ('English Language and Comprehension', 'dsssb_eng', 1, 0.25, None)],
         setting='The real exam has 200 questions in 2 hours: Section A (these 100 questions) and Section B (100 on your subject). This mock is Section A, timed at 60 minutes, with the real marking: one mark each and a quarter mark deducted for a wrong answer. The minimum qualifying mark applies to Section B (40% for General and EWS, 35% for OBC, 30% for SC, ST and persons with disabilities); Section A counts towards merit.',
         qual=None),
    dict(slug='ugc-net-paper-1-mock-test-3', code='UGCNET', title='UGC NET Paper I: Full Mock Test 3', mins=60, sectional=False,
         sections=[('Paper I: Teaching and Research Aptitude', 'ugc_p1_3', 2, 0, None)],
         setting='In the real exam, Paper I (50 questions) and Paper II (100 questions) are taken together in one 3-hour session with no break. This mock is Paper I alone, timed at 60 minutes, the time most candidates give it.',
         qual=None),
]

# Study books (WEBBOOKS / WEB_PARTS in build.py): reuse the CTET chapters for pedagogy and add the state chapters
CDP = ('Child Development and Pedagogy', ['ctet_cdp1', 'ctet_cdp2'])
WEBBOOKS = [
    ('htet', 'HTET Level 1 and Common Sections', ['HTET'], None),
    ('reet', 'REET Level 1 and Level 2', ['REET'], None),
    ('uptet', 'UPTET Primary and Upper Primary', ['UPTET'], None),
    ('maha-tet', 'MAHA TET Paper I and Paper II', ['MAHATET'], None),
    ('bihar-stet', 'Bihar STET: Teaching Aptitude and Bihar GK', ['BSTET'], None),
    ('kvs-nvs-teacher', 'KVS and NVS Teacher Recruitment: Tier 1', ['KVSNVS'], None),
    ('dsssb-teacher', 'DSSSB Teacher: Section A and Teaching Methodology', ['DSSSBT'], None),
]
WEB_PARTS = {
    'htet': [('Part 1: ' + CDP[0], CDP[1]), ('Part 2: Languages (Hindi and English)', ['ctet_lang', 'hindi', 'english']),
             ('Part 3: General Studies: Haryana GK, Quantitative Aptitude and Reasoning', ['haryana', 'maths_a', 'reasoning']),
             ('Part 4: Mathematics', ['ctet_math', 'maths_b']), ('Part 5: Environmental Studies', ['ctet_evs'])],
    'reet': [('Part 1: ' + CDP[0], CDP[1]), ('Part 2: Language I and II (Hindi and English)', ['ctet_lang', 'hindi', 'english']),
             ('Part 3: Mathematics', ['ctet_math', 'maths_a', 'maths_b']), ('Part 4: Environmental Studies and Rajasthan', ['ctet_evs', 'raj']),
             ('Part 5: Science and Social Studies (Level 2)', ['ctet_scisst'])],
    'uptet': [('Part 1: ' + CDP[0], CDP[1]), ('Part 2: Language I Hindi and Language II English', ['ctet_lang', 'hindi', 'english']),
              ('Part 3: Mathematics', ['ctet_math', 'maths_a', 'maths_b']), ('Part 4: Environmental Studies and Uttar Pradesh', ['ctet_evs', 'up']),
              ('Part 5: Science and Social Studies (upper primary)', ['ctet_scisst'])],
    'maha-tet': [('Part 1: ' + CDP[0], CDP[1]), ('Part 2: English', ['ctet_lang', 'english']), ('Part 3: Mathematics', ['ctet_math', 'maths_a', 'maths_b']),
                 ('Part 4: Environmental Studies and Maharashtra', ['ctet_evs', 'maha']), ('Part 5: Science and Social Studies (Paper II)', ['ctet_scisst'])],
    'bihar-stet': [('Part 1: ' + CDP[0], CDP[1]), ('Part 2: Teaching Aptitude and Higher Education Basics', ['ugc_p1a']), ('Part 3: Bihar General Knowledge', ['bihar'])],
    'kvs-nvs-teacher': [('Part 1: General Reasoning', ['reasoning']), ('Part 2: Numeric Ability', ['maths_a', 'maths_b']), ('Part 3: Basic Computer Literacy', ['computer']),
                        ('Part 4: General Knowledge', ['history', 'polity', 'ga1', 'ga5', 'science']), ('Part 5: English and Hindi', ['english', 'hindi'])],
    'dsssb-teacher': [('Part 1: General Awareness and Delhi', ['delhi_gk', 'history', 'polity', 'ga1', 'science']), ('Part 2: Reasoning', ['reasoning']), ('Part 3: Numerical Ability', ['maths_a', 'maths_b']),
                      ('Part 4: Hindi and English', ['hindi', 'english']), ('Part 5: Teaching Methodology (Section B)', ['ctet_cdp1', 'ctet_cdp2', 'ctet_math', 'ctet_evs', 'ctet_lang'])],
}
WEB_SCOPE = {'htet': 'HTET Level 1 and the common sections of Levels 2 and 3', 'reet': 'REET Level 1 and the common sections of Level 2',
             'uptet': 'UPTET primary level and the common sections of the upper primary level', 'maha-tet': 'MAHA TET Paper I in English and the common sections of Paper II',
             'bihar-stet': 'the teaching aptitude part of Bihar STET (50 questions)', 'kvs-nvs-teacher': 'KVS and NVS Tier 1', 'dsssb-teacher': 'DSSSB Section A and Section B teaching methodology'}
# Library chapter for the new Haryana notes (build.py READER)
READER = [('haryana-gk', 'Haryana: History, Geography, Polity and Culture', 'Haryana (HTET, HSSC, HPSC)', ['haryana'])]
WHATSNEW = 'Teacher exams: HTET, REET, UPTET, MAHA TET, Bihar STET, KVS/NVS and DSSSB pages with practice and mocks'

# Which study headings cover each official syllabus point (build.py WEB_COVER); every heading must exist in tools/books/th
_CDP = ['Concept and Principles of Development', "Piaget's Theory of Cognitive Development", "Vygotsky's Socio-cultural Theory", "Kohlberg's Theory of Moral Development"]
_INC = ['Inclusive Education: Concept, Laws and Classroom Practice', 'Children with Learning Difficulties, Impairments and Special Abilities']
_LRN = ['How Children Think and Learn; Why Children Fail', 'Basic Processes of Teaching and Learning; Children\'s Learning Strategies', 'Cognition, Emotions, Motivation and Factors in Learning']
_LANG = ['Language Comprehension in CTET: Unseen Prose, Poems and Discourse', 'Language Acquisition and Language Learning', 'Teaching Grammar, Methods and Approaches', 'Teaching–Learning Materials, Diverse Classrooms, Evaluation and Remedial Teaching']
_MATH = ['CTET Maths Content: Paper I and Paper II Checklists', 'Number System', 'Decimals and Fractions', 'HCF and LCM']
_MPED = ['Nature of Mathematics and Mathematical Thinking', 'Community Mathematics, Teaching Methods and Learning Materials', 'Evaluation, Diagnostic and Remedial Teaching in Mathematics']
_EVS = ['EVS Content: Family and Friends (Relationships, Work and Play, Animals, Plants)', 'EVS Content: Food, Shelter, Water, Travel and Things We Make and Do']
_EPED = ['EVS Pedagogy: Concept, Scope and Approaches', 'EVS Pedagogy: Activities, Experimentation, CCE, Materials and Problems']
_SCISST = ['CTET Science and Social Studies: Content Checklists (Classes 6–8)', 'Science Pedagogy: Nature of Science, Aims and Approaches', 'Social Studies Pedagogy: Concept, Nature and Approaches']
_TET_LANG = {'Comprehension (prose and poem)': ['Language Comprehension in CTET: Unseen Prose, Poems and Discourse'], 'Grammar': ['संधि', 'Parts of Speech', 'Subject–Verb Agreement'],
             'Pedagogy of language development': ['Language Acquisition and Language Learning', 'Listening, Speaking, Reading and Writing (LSRW)', 'Teaching Grammar, Methods and Approaches']}
WEB_COVER = {
 'HTET': {'Child development for the age group of the level (6–11 years for Level 1, 11–16 for Level 2, 14–17 for Level 3)': _CDP,
          'Concept of inclusive education and children with special needs': _INC, 'Learning and pedagogy': _LRN,
          'Hindi (15 questions): comprehension, grammar and pedagogy': ['संधि', 'हिंदी भाषा शिक्षणशास्त्र: मुख्य बातें (Hindi Language Pedagogy)'],
          'English (15 questions): comprehension, grammar and pedagogy': ['Reading Comprehension', 'Parts of Speech', 'Listening, Speaking, Reading and Writing (LSRW)'],
          'Quantitative aptitude (10)': ['Percentage', 'Ratio and Proportion', 'Average', 'Simple and Compound Interest', 'Time and Work'],
          'Reasoning ability (10)': ['Series: Numbers, Letters and Mixed', 'Coding and Decoding', 'Blood Relations', 'Direction Sense', 'Analogy'],
          'Haryana general knowledge and general awareness (10)': ['Haryana at a Glance', 'History of Haryana', 'Geography of Haryana', 'Polity and Administration of Haryana', 'Art, Culture and Heritage of Haryana', 'Economy and Schemes of Haryana'],
          'Content of NCERT/Haryana Board Classes 1–5, difficulty up to secondary level': _MATH + _EVS, 'Pedagogical issues': _MPED + _EPED,
          'Level 2: content of Classes 6–10, difficulty up to senior secondary': [], 'Level 3: content of Classes 9–12, difficulty up to postgraduate level': []},
 'REET': {'Child development, learning and pedagogy, inclusive education': _CDP + _INC + _LRN, **_TET_LANG,
          'Content of Classes 1–5': _MATH, 'Pedagogical issues': _MPED + _EPED,
          'Content of Classes 1–5, including Rajasthan’s geography, water, crops and culture': _EVS + ['Rajasthan at a Glance', 'Geography of Rajasthan', 'Art, Culture and Heritage of Rajasthan']},
 'UPTET': {'Child development, learning and pedagogy, inclusive education': _CDP + _INC + _LRN, 'Comprehension': ['Language Comprehension in CTET: Unseen Prose, Poems and Discourse'],
           'Grammar': ['संधि', 'समास', 'Parts of Speech'], 'Language pedagogy': ['Language Acquisition and Language Learning', 'हिंदी भाषा शिक्षणशास्त्र: मुख्य बातें (Hindi Language Pedagogy)'],
           'Content of Classes 1–5': _MATH, 'Pedagogy': _MPED + _EPED,
           'Family, food, health, water, shelter, plants and animals, environment, our country and state': _EVS + ['Uttar Pradesh at a Glance', 'Geography of Uttar Pradesh']},
 'MAHATET': {'Child development, learning and pedagogy, inclusive education': _CDP + _INC + _LRN, 'Comprehension, grammar and language pedagogy': _LANG,
             'Content of Classes 1–5': _MATH, 'Pedagogy': _MPED + _EPED, 'Content of Classes 1–5, including Maharashtra': _EVS + ['Maharashtra at a Glance', 'Geography of Maharashtra']},
 'BSTET': {'Your chosen subject at graduate level (Paper 1) or postgraduate level (Paper 2)': [],
           'Teaching aptitude, educational psychology, methods, assessment and other competencies': _CDP + _INC + _LRN + ['Assessment for Learning: CCE and School-Based Assessment', 'Teaching: Concept, Objectives and Levels', 'Learner Characteristics and Factors Affecting Teaching']},
 'KVSNVS': {'General Reasoning': ['Analogy', 'Classification (Odd One Out)', 'Series: Numbers, Letters and Mixed', 'Coding and Decoding', 'Blood Relations', 'Syllogism'],
            'Numeric Ability': ['Number System', 'Percentage', 'Profit, Loss and Discount', 'Simple and Compound Interest', 'Time and Work', 'Data Interpretation'],
            'Basic Computer Literacy': ['Computer Organisation', 'Software and Operating Systems', 'MS Word in Detail', 'MS Excel in Detail', 'Internet and Email', 'Networking and Cyber Security'],
            'General Knowledge': ['Prehistoric India and the Indus Valley Civilisation', 'Making of the Constitution', 'Indian Geography', 'Motion, Force and Laws of Motion'],
            'Language Competency Test: English': ['Parts of Speech', 'Subject–Verb Agreement', 'Reading Comprehension'],
            'Language Competency Test: one other modern Indian language': ['संधि', 'कारक'],
            'Subject knowledge of the post (detailed syllabus on the KVS and NVS websites)': []},
 'DSSSBT': {'General Awareness': ['Delhi GK: History, Geography and Administration', 'Prehistoric India and the Indus Valley Civilisation', 'Making of the Constitution', 'Indian Geography'],
            'General Intelligence and Reasoning Ability': ['Analogy', 'Series: Numbers, Letters and Mixed', 'Coding and Decoding', 'Blood Relations', 'Calendar', 'Clock'],
            'Arithmetical and Numerical Ability': ['Number System', 'Percentage', 'Average', 'Time and Work', 'Mensuration: Plane Figures'],
            'Hindi Language and Comprehension': ['संधि', 'कारक'], 'English Language and Comprehension': ['Spotting Errors: A Method', 'Idioms and Phrases', 'Reading Comprehension'],
            'Subject concerned; for Assistant Teacher (Primary), the NCTE curriculum including teaching methodology': _CDP + _INC + _LANG[1:2] + _MPED + _EPED},
}
