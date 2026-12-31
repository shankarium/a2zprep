"""Engineering and medical exams added in the December 2026 gap release (branch gaps-engg-medical).

Kept in one file so build.py only needs a few hook lines:
  - NEET MDS, INI-CET, FMGE and AIIMS NORCET as 'pg' exams (ENT_NEW), next to NEET PG
  - SSC JE as a job exam (JOB_NEW: guide, syllabus, updates) in the SSC group
  - practice questions (tools/engg_medical_questions.json), mocks (MOCKS_NEW, pools in tools/mocks),
    study chapters (READER_NEW) and study books (WEBBOOKS_NEW)

Sources: AIIMS facts are from aiimsexams.ac.in (read 20 December 2026). natboard.edu.in (NBEMS) and ssc.gov.in
refused or timed out for our cloud browser on 20 December 2026, so NBEMS and SSC facts are marked "as reported" with
the reporting source named.
"""
import json
import os

_HERE = os.path.dirname(os.path.abspath(__file__))
QUESTIONS = json.load(open(os.path.join(_HERE, 'engg_medical_questions.json'), encoding='utf-8'))

NBEMS = ('NBEMS official website', 'https://natboard.edu.in')
AIIMS = ('AIIMS Examination Section: notices', 'https://www.aiimsexams.ac.in/landingpage/notice')
NEETMDS_SRC = ('Careers360: NEET MDS exam pattern (as reported)', 'https://medicine.careers360.com/articles/neet-mds-exam-pattern')
FMGE_PAT_SRC = ('Careers360: FMGE exam pattern (as reported)', 'https://medicine.careers360.com/articles/fmge-exam-pattern')
FMGE_DATE_SRC = ('Free Press Journal: NBEMS notice of 28 August 2026 on FMGE three times a year (as reported)', 'https://www.freepressjournal.in/education/fmge-to-be-held-thrice-a-year-nbems-announces-additional-exam-on-october-31-january-2027-test-rescheduled')
INICET_PAT_SRC = ('Medical Dialogues: INI-CET January 2027 exam scheme from the AIIMS prospectus (as reported)', 'https://medicaldialogues.in/news/education/medical-admissions/aiims-ini-cet-january-2027-session-to-held-on-november-1-heres-the-exam-scheme-tie-breaker-criteria-182409')

ENT_NEW = {
 'NEETMDS': dict(level='pg', badge='Dental PG',
  slug='neet-mds', short='NEET MDS', full='National Eligibility cum Entrance Test for Master of Dental Surgery',
  body='National Board of Examinations in Medical Sciences (NBEMS)', site='natboard.edu.in', site_url='https://natboard.edu.in',
  forwhat='MDS seats in government, private and deemed dental colleges across India (AIIMS and other institutes of national importance admit MDS students through INI-CET).',
  about='NEET MDS is the single entrance test for postgraduate dental (MDS) courses in India. BDS graduates take it after their internship, and their rank decides the specialty and college they get.',
  stream='BDS dentists', freq='Once a year', mode='Computer-based test (CBT)',
  cands='Tens of thousands of BDS graduates appear each year',
  dates=[('NEET MDS 2026 exam', 'Held on 2 May 2026 (as reported by Careers360)', 'official'),
         ('NEET MDS 2027 notification and registration', 'Expected in early 2027; NBEMS has not announced it yet', 'expected'),
         ('NEET MDS 2027 exam', 'Expected around April–May 2027, going by past years', 'expected')],
  elig=[('Qualification', 'BDS degree or provisional BDS pass certificate from a college recognised by the Dental Council of India'),
        ('Internship', 'One-year compulsory rotatory internship completed by the cut-off date in the information bulletin'),
        ('Registration', 'Provisional or permanent registration with the Dental Council of India or a State Dental Council')],
  stages=[('NEET MDS', '3 hours (Part A 75 minutes, then Part B 105 minutes)', '+4 for a correct answer, −1 for a wrong answer',
           [('Part A: general anatomy, physiology and biochemistry, pathology and microbiology, pharmacology, dental anatomy and oral histology, general medicine, general surgery', 100, 400),
            ('Part B: ten dental subjects, 14 questions each', 140, 560)])],
  pattern_note='240 single-correct multiple-choice questions in English, as reported by Careers360 from the NBEMS bulletin. Part A has its own 75-minute timer; once it ends you cannot go back to Part A. NBEMS could not be read from our server on 20 December 2026, so check the 2027 information bulletin for any change.',
  syl=[('Part A (100 questions)', 'General anatomy including embryology and histology (14), general human physiology and biochemistry (14), general pathology and microbiology (14), general and dental pharmacology (14), dental anatomy, embryology and oral histology (14), general medicine (15) and general surgery (15).'),
       ('Part B (140 questions)', 'Dental materials, oral pathology and oral microbiology, oral medicine and radiology, paediatric and preventive dentistry, orthodontics, periodontology, prosthodontics, conservative dentistry and endodontics, oral and maxillofacial surgery, and public health dentistry, 14 questions each.')],
  syl_note='The syllabus is the BDS course prescribed by the Dental Council of India.',
  admit=[('50% All India Quota and central institutions', 'Medical Counselling Committee (MCC) at mcc.nic.in'),
         ('State quota and private colleges', 'State counselling authorities'),
         ('Deemed universities', 'MCC counselling')],
  seats='India has several thousand MDS seats; clinical branches such as orthodontics, conservative dentistry and prosthodontics close at the best ranks.',
  tips=['Part B carries 560 of the 960 marks, so give the ten dental subjects most of your time, but do not skip Part A: its 100 questions come first and are timed separately.',
        'Learn classifications, instruments and eponyms subject by subject; they are asked every year.',
        'Practise full 240-question papers against the clock so the Part A timer does not surprise you.'],
  faq=[('Who conducts NEET MDS?', 'The National Board of Examinations in Medical Sciences (NBEMS).'),
       ('Is there negative marking in NEET MDS?', 'Yes. A correct answer earns 4 marks and a wrong answer loses 1 mark, as reported from the bulletin.'),
       ('Do AIIMS MDS seats use NEET MDS?', 'No. AIIMS and other institutes of national importance admit MDS students through INI-CET.')],
  src=[NBEMS, NEETMDS_SRC]),

 'INICET': dict(level='pg', badge='Medical PG',
  slug='ini-cet', short='INI-CET', full='Institute of National Importance Combined Entrance Test',
  body='All India Institute of Medical Sciences (AIIMS), New Delhi', site='aiimsexams.ac.in', site_url='https://www.aiimsexams.ac.in',
  forwhat='MD, MS, MDS, M.Ch (6 years) and DM (6 years) seats at AIIMS New Delhi and other AIIMS, JIPMER Puducherry, NIMHANS Bengaluru, PGIMER Chandigarh and SCTIMST Thiruvananthapuram.',
  about='INI-CET is the separate PG entrance for the institutes of national importance, held twice a year for the January and July sessions. MBBS and BDS graduates take it alongside NEET PG or NEET MDS because these institutes do not use NEET scores.',
  stream='MBBS or BDS doctors', freq='Twice a year: January and July sessions', mode='Computer-based test (CBT)',
  cands='Over 80,000 doctors register each session',
  dates=[('January 2027 session: registration', '16 September – 13 October 2026 (AIIMS Admission Notice 148/2026)', 'official'),
         ('January 2027 session: exam', 'Held on Sunday 1 November 2026 (AIIMS Admission Notice 148/2026)', 'official'),
         ('July 2027 session: registration', 'Expected around March 2027; registration for the July 2026 session opened on 29 March 2026', 'expected')],
  elig=[('Qualification', 'MBBS (for MD/MS and 6-year DM/M.Ch) or BDS (for MDS) from a recognised college'),
        ('Internship', 'Compulsory rotatory internship completed by the date given in the prospectus'),
        ('Registration', 'Registration with the National Medical Commission, a State Medical Council or the Dental Council, as applicable')],
  stages=[('INI-CET', '3 hours: four sections of 45 minutes, 50 questions each', '+1 for a correct answer, −⅓ for a wrong answer',
           [('Questions from all MBBS subjects (or BDS subjects for MDS)', 200, 200)])],
  pattern_note='As reported by Medical Dialogues from the AIIMS prospectus for January 2027: each 45-minute section unlocks in turn and locks when its time is over, and questions are single-correct or multiple-correct objective questions. Ties are broken by fewer negative marks first. Read the prospectus Part A and B on aiimsexams.ac.in for the full rules.',
  syl=[('Pre-clinical', 'Anatomy, Physiology, Biochemistry.'),
       ('Para-clinical', 'Pathology, Pharmacology, Microbiology, Forensic Medicine, Community Medicine.'),
       ('Clinical', 'Medicine with Dermatology and Psychiatry, Surgery with Orthopaedics, Anaesthesia and Radiology, Obstetrics and Gynaecology, Paediatrics, ENT and Ophthalmology.')],
  syl_note='The syllabus is the MBBS course (BDS course for MDS). INI-CET questions are known for clinical reasoning and recent concepts.',
  admit=[('All participating institutes', 'Online seat allocation by AIIMS New Delhi on aiimsexams.ac.in')],
  seats='About 1,500 to 2,000 seats each session across the participating institutes, depending on the session.',
  tips=['Practise sectional timing: you cannot return to a section once its 45 minutes end.',
        'A wrong answer costs a third of a mark, and ties are broken by fewer negative marks, so guess only when you can rule out two options.',
        'Revise the same MBBS syllabus as NEET PG, with more stress on mechanisms and the next step in management.'],
  faq=[('Who conducts INI-CET?', 'AIIMS New Delhi, for AIIMS, JIPMER, PGIMER, NIMHANS and SCTIMST.'),
       ('When was the January 2027 INI-CET?', 'On Sunday 1 November 2026, according to AIIMS Admission Notice 148/2026.'),
       ('Is INI-CET harder than NEET PG?', 'It has fewer seats and more concept-heavy questions, so the cut-offs are steeper, though both test the same MBBS syllabus.')],
  src=[AIIMS, INICET_PAT_SRC]),

 'FMGE': dict(level='pg', badge='Medical licence',
  slug='fmge', short='FMGE', full='Foreign Medical Graduate Examination',
  body='National Board of Examinations in Medical Sciences (NBEMS)', site='natboard.edu.in', site_url='https://natboard.edu.in',
  forwhat='The screening test that Indian citizens and OCI holders with a foreign medical degree must pass to register with the National Medical Commission or a State Medical Council and practise in India.',
  about='FMGE is a qualifying screening test, not a ranking exam: score at least 150 out of 300 and you can apply for registration and internship in India. From 2026 NBEMS holds it three times a year.',
  stream='Foreign MBBS graduates', freq='Three times a year from 2026', mode='Computer-based test (CBT)',
  cands='Tens of thousands of foreign medical graduates appear each session',
  dates=[('Additional FMGE', 'Held on 31 October 2026 (NBEMS notice of 28 August 2026, as reported by Free Press Journal)', 'official'),
         ('January 2027 session', 'Moved from 9 January 2027 to a later date in January or February 2027; the new date had not been announced when NBEMS was last reported (as reported by Free Press Journal)', 'tentative')],
  elig=[('Citizenship', 'Indian citizen or Overseas Citizen of India'),
        ('Qualification', 'A primary medical qualification from a foreign institution recognised in that country'),
        ('Eligibility certificate', 'Check the current bulletin for the eligibility certificate and document rules for your year of admission')],
  stages=[('FMGE', 'Two parts of 2 hours 30 minutes each, with a break between them', '1 mark for a correct answer, no negative marking',
           [('Part A', 150, 150), ('Part B', 150, 150)])],
  pattern_note='300 multiple-choice questions, pass mark 150 out of 300 for every category, as reported by Careers360. NBEMS could not be read from our server on 20 December 2026, so check the latest information bulletin.',
  syl=[('Pre-clinical and para-clinical (100 marks)', 'Anatomy 17, Physiology 17, Biochemistry 17, Pathology 13, Microbiology 13, Pharmacology 13, Forensic Medicine 10.'),
       ('Clinical (200 marks)', 'Medicine 33, General Surgery 32, Obstetrics and Gynaecology 30, Community Medicine 30, Paediatrics 15, Ophthalmology 15, ENT 15, and 5 each for Psychiatry, Dermatology, Radiotherapy, Anaesthesiology, Orthopaedics and Radiodiagnosis.')],
  syl_note='Subject marks as reported by Careers360 from the bulletin. The syllabus is the Indian MBBS course.',
  admit=[('After you pass', 'Apply to the National Medical Commission or a State Medical Council for provisional registration and complete the internship rules that apply to you')],
  seats='Not a seat-allotment exam: everyone who scores 150 or more passes.',
  tips=['Because there is no negative marking, answer every question.',
        'Community Medicine, Medicine, Surgery and Obstetrics carry 125 of the 300 marks; build them first.',
        'Practise two 150-question papers in one day to get used to the length of the real exam.'],
  faq=[('What is the FMGE pass mark?', '150 out of 300 (50%), the same for all categories, as reported from the bulletin.'),
       ('Is there negative marking in FMGE?', 'No. A wrong answer simply earns nothing.'),
       ('How many times a year is FMGE held?', 'NBEMS announced on 28 August 2026 that it will hold FMGE three times a year, as reported by Free Press Journal.')],
  src=[NBEMS, FMGE_PAT_SRC, FMGE_DATE_SRC]),

 'NORCET': dict(level='pg', badge='Nursing job',
  slug='aiims-norcet', short='AIIMS NORCET', full='Nursing Officer Recruitment Common Eligibility Test',
  body='All India Institute of Medical Sciences (AIIMS), New Delhi', site='aiimsexams.ac.in', site_url='https://www.aiimsexams.ac.in',
  forwhat='Nursing Officer posts (Group B, Pay Level 7) at AIIMS New Delhi and other AIIMS, and at other central institutions that join a given round, such as JIPMER, ESIC and central government hospitals in Delhi.',
  about='NORCET is the common recruitment test for Nursing Officers at the AIIMS. It has a qualifying prelims and a mains whose marks decide your rank, and institute allocation follows the rank and your choices.',
  stream='B.Sc Nursing or GNM nurses', freq='About twice a year (NORCET-10 and NORCET-11 were both in 2026)', mode='Computer-based test (CBT), two stages',
  cands='Over a lakh nurses apply in a round',
  dates=[('NORCET-11 registration', '24 July – 13 August 2026 (AIIMS Notice 103/2026)', 'official'),
         ('NORCET-11 Stage I and Stage II', 'Stage I on 12 September 2026 and Stage II on 30 September 2026; seat allocation notices followed on 30 October 2026', 'official'),
         ('NORCET-12', 'Expected in 2027; AIIMS has not announced it yet (NORCET-10 registration opened on 24 February 2026)', 'expected')],
  elig=[('Qualification', 'B.Sc (Hons) Nursing or B.Sc Nursing, or Post-Basic B.Sc Nursing, from an INC or State Nursing Council recognised institute; OR a GNM diploma plus two years of experience in a hospital of at least 50 beds after qualifying'),
        ('Registration', 'Registered as a Nurse and Midwife with a State or Indian Nursing Council'),
        ('Age', '18 to 30 years on the closing date of registration for the AIIMS, with relaxation as per rules (NORCET-11)')],
  stages=[('Stage I: NORCET Preliminary (qualifying)', '90 minutes: five sections of 18 minutes, 20 questions each', '+1 for a correct answer, −⅓ for a wrong answer',
           [('Nursing', 80, 80), ('General knowledge and aptitude', 20, 20)]),
          ('Stage II: NORCET Main (decides rank)', '180 minutes: four sections of 45 minutes, 40 questions each', '+1 for a correct answer, −⅓ for a wrong answer',
           [('Case-scenario nursing questions on the whole nursing syllabus', 160, 160)])],
  pattern_note='From the official NORCET-11 notice (AIIMS Notice 103/2026). Sections open one after another and lock when their time ends. Stage I needs the 50th percentile (45th for OBC, 40th for SC/ST, 5 less for PwBD) and only shortlists about five times the seats for Stage II. Stage II needs 50% (45% OBC, 40% SC/ST). Ties in Stage II are broken by fewer wrong answers first.',
  syl=[('Nursing', 'The syllabus of the nursing course you qualified in: nursing foundations, medical-surgical, paediatric, obstetric and gynaecological, community health and mental health nursing, pharmacology, anatomy, physiology and microbiology, and nursing management and research.'),
       ('General knowledge and aptitude (Stage I only)', '20 questions on general knowledge and reasoning or numerical aptitude.')],
  syl_note='AIIMS says the syllabus follows the educational qualification and experience asked for in the advertisement.',
  admit=[('Institute allocation', 'Online seat allocation by AIIMS by rank and your choice of institute')],
  seats='Several thousand Nursing Officer vacancies are offered across the participating institutes in a round.',
  tips=['Stage I only qualifies you, but you must beat the percentile and the 5x shortlist: aim for accuracy because of the −⅓ penalty.',
        'Stage II is all case scenarios: practise "what should the nurse do first" questions, not just facts.',
        'You cannot go back to a section, so spend your 18 or 45 minutes fully in each one.'],
  faq=[('Who conducts AIIMS NORCET?', 'The Examination Section of AIIMS New Delhi.'),
       ('Is NORCET Stage I counted in the final merit?', 'No. Stage I is qualifying; rank comes from Stage II (NORCET-11 notice).'),
       ('What is the pay of an AIIMS Nursing Officer?', 'Level 7 of the pay matrix (pre-revised pay band 9,300–34,800 with grade pay 4,600), Group B, per the NORCET-11 notice.')],
  src=[('AIIMS: NORCET-11 advertisement, Notice 103/2026 (24 July 2026)', 'https://www.aiimsexams.ac.in/advertisement/6a6350f7e5a81c4267f4ff04'), AIIMS]),
}
PG_AFTER = 'NEETPG'
PG_ADD = ['INICET', 'NEETMDS', 'FMGE', 'NORCET']
PG_OTHERS_DROP = {'INI-CET', 'NEET MDS', 'FMGE'}
PG_COURSE_ADD = [('MD or MS at AIIMS, PGIMER, JIPMER or NIMHANS', 'INI-CET', '/ini-cet/'),
                 ('MDS after BDS', 'NEET MDS (AIIMS etc.: INI-CET)', '/neet-mds/'),
                 ('Licence to practise in India with a foreign MBBS', 'FMGE', '/fmge/'),
                 ('Nursing Officer job at AIIMS', 'AIIMS NORCET', '/aiims-norcet/')]
EXSUBJ_ENT = ['NEETMDS', 'INICET', 'FMGE', 'NORCET']   # all use the 'Medical Sciences' practice subject

# ---------------------------------------------------------------- SSC JE (job exam, SSC group)
SSC_SRC = ('Staff Selection Commission (official site; it did not load from our server on 20 December 2026)', 'https://ssc.gov.in')
SSCJE_PW = ('Physics Wallah: SSC JE 2026 notification and major changes (as reported)', 'https://www.pw.live/ae-je/exams/ssc-je-notification-2026-major-changes')
SSCJE_ADDA = ('Adda247: SSC JE 2026 major changes and paper pattern (as reported)', 'https://www.adda247.com/engineering-jobs/ssc-je-2026-major-changes/')
JOB_NEW = {'SSCJE': dict(
    slug='ssc-je', short='SSC JE', order_after='CPO', exsubj=['Reasoning', 'General Awareness'],
    find=dict(code='SSCJE', label='SSC JE (Junior Engineer: Civil, Electrical, Mechanical and more)', q='12', min=18, max=32, posts='Engineering diploma or degree',
              desc='Junior Engineers in CPWD, MES, BRO, CWC and other central departments. Most posts take candidates up to 30 years; some up to 32.'),
    guide={"name": "SSC JE", "full": "Staff Selection Commission – Junior Engineer (Civil, Mechanical, Electrical and other branches) Examination",
           "body": "Staff Selection Commission (SSC)", "site": "ssc.gov.in", "freq": "Once a year", "q": "12", "qlabel": "Engineering diploma or degree",
           "age": [18, 32], "ageNote": "Up to 30 years for most posts and 32 for some, counted on 1 August 2026 for the 2026 cycle (as reported).",
           "vac": "About 1,748 (2026, tentative, as reported)",
           "about": "Recruits Junior Engineers for central government departments such as CPWD, MES, BRO, Central Water Commission and the Department of Posts. From 2026 the exam also covers new posts such as JE Telecom and Scientific Assistant in IMD.",
           "who": "Diploma or B.E./B.Tech holders in civil, electrical or mechanical engineering (and, for the new posts, telecom, electronics, computer science or physics) who want a central government technical job.",
           "qual": "Diploma or degree in the relevant branch of engineering; some posts accept a diploma only with experience. Check the post-wise table in the notice.",
           "posts": [["Junior Engineer (Civil, Electrical, Mechanical)", "CPWD, MES, BRO, CWC, Farakka Barrage, Department of Posts and others", "Level 6", "₹35,400"],
                     ["JE Telecom and Scientific Assistant (IMD)", "New in 2026 (as reported)", "Level 6", "₹35,400"]],
           "role": ["Supervising construction and maintenance of buildings, roads, water and electrical works for your department.",
                    "Preparing estimates, measurements and bills, and checking that contractors follow specifications.",
                    "Inspecting work sites for quality and safety."],
           "career": [["Junior Engineer", "Level 6"], ["Assistant Engineer", "Level 7–8 (by promotion)"], ["Executive Engineer", "Later in career"]],
           "careerNote": "Many JEs also prepare for UPSC ESE or GATE while working.",
           "select": ["Paper 1 (computer-based, qualifying from 2026)", "Paper 2 (computer-based, decides merit)", "Document verification", "Medical examination"],
           "phys": "No physical test; medical standards depend on the department.",
           "src": [list(SSC_SRC), list(SSCJE_PW), list(SSCJE_ADDA)]},
    syllabus={"name": "SSC JE", "level": "Engineering diploma or degree",
              "stages": [{"name": "Paper 1 (computer-based, qualifying from 2026)", "time": "2 hours", "neg": "−0.25 per wrong answer",
                          "rows": [["General Intelligence and Reasoning", 50, 50], ["General Awareness", 50, 50], ["Technical part of your branch (Civil, Electrical, Mechanical and others)", 100, 100]]},
                         {"name": "Paper 2 (computer-based, decides merit)", "time": "2 hours", "neg": "−1 per wrong answer",
                          "rows": [["Technical paper of your branch", 100, 300]]}],
              "note": "From 2026 Paper 1 only qualifies you for Paper 2, and Paper 2 alone decides merit (as reported). This site has full Paper 2 mocks for Civil, Electrical and Mechanical, practice questions for Paper 1 reasoning and general awareness, and technical notes for the three branches.",
              "wsrc": "Paper 1 and Paper 2 totals and the 2026 changes as reported by Adda247 and Physics Wallah; the Paper 1 section split follows recent SSC JE notices. SSC's website did not load from our server on 20 December 2026, so check the 2026 notice on ssc.gov.in."},
    updates={"updated": "20 December 2026", "official": ["Staff Selection Commission", "https://ssc.gov.in"],
             "intro": "SSC JE 2026 applications ran from 2 to 22 September 2026 for about 1,748 posts, and SSC planned Paper 1 for October–November 2026 and Paper 2 for December 2026 (as reported by Physics Wallah). SSC's website did not load from our server on 20 December 2026, so check ssc.gov.in for the latest admit card and result notices.",
             "stages": [["Notification and applications", "2 – 22 September 2026 (as reported)", "done"],
                        ["Paper 1", "Planned for October–November 2026 (as reported); check ssc.gov.in", "wait"],
                        ["Paper 2", "Planned for December 2026 (as reported); check ssc.gov.in", "wait"]],
             "src": [list(SSCJE_PW), list(SSCJE_ADDA)]}),
}

# ---------------------------------------------------------------- study chapters and books
READER_NEW = [
    ('neet-mds-part-a', 'NEET MDS Part A: Basic and Medical Sciences for Dental Students', 'NEET MDS', ['mds_parta']),
    ('neet-mds-part-b', 'NEET MDS Part B: Dental Subjects Revision', 'NEET MDS', ['mds_partb']),
    ('neet-pg-preclinical-paraclinical', 'NEET PG, INI-CET and FMGE: Pre-clinical and Para-clinical Revision', 'NEET PG, INI-CET and FMGE', ['pgmed_basic']),
    ('neet-pg-clinical-subjects', 'NEET PG, INI-CET and FMGE: Clinical Subjects Revision', 'NEET PG, INI-CET and FMGE', ['pgmed_clin']),
    ('aiims-norcet-nursing', 'AIIMS NORCET: Nursing Officer Revision Notes', 'AIIMS NORCET', ['norcet_nursing']),
]
WEBBOOKS_NEW = [
    ('neet-mds', 'NEET MDS: Part A and Part B', ['NEETMDS'], None),
    ('neet-pg', 'NEET PG, INI-CET and FMGE: All 19 MBBS Subjects', ['NEETPG', 'INICET', 'FMGE'], None),
    ('aiims-norcet', 'AIIMS NORCET: Nursing Officer', ['NORCET'], None),
]
WEB_PARTS_NEW = {
    'neet-mds': [('Part 1: Basic and Medical Sciences (Part A)', ['mds_parta']), ('Part 2: Dental Subjects (Part B)', ['mds_partb'])],
    'neet-pg': [('Part 1: Pre-clinical and Para-clinical Subjects', ['pgmed_basic']), ('Part 2: Clinical Subjects', ['pgmed_clin'])],
    'aiims-norcet': [('Part 1: Nursing Subjects, General Knowledge and Aptitude', ['norcet_nursing'])],
}
WEB_SCOPE_NEW = {'neet-mds': 'NEET MDS Part A (basic and medical sciences) and Part B (all ten dental subjects)',
                 'neet-pg': 'the MBBS syllabus for NEET PG, INI-CET and FMGE: pre-clinical, para-clinical and clinical subjects',
                 'aiims-norcet': 'AIIMS NORCET Stage I and Stage II: the nursing subjects, plus general knowledge and aptitude for Stage I'}
WEBBOOK_OF_NEW = {'NEETMDS': 'neet-mds', 'NEETPG': 'neet-pg', 'INICET': 'neet-pg', 'FMGE': 'neet-pg', 'NORCET': 'aiims-norcet', 'SSCJE': 'rrb-je'}

# ---------------------------------------------------------------- mocks
_SJE = ('As reported for SSC JE 2026, Paper 2 has 100 objective technical questions for 300 marks in 2 hours: 3 marks for a correct answer and 1 mark deducted for a wrong one. '
        'From 2026 Paper 2 alone decides merit; Paper 1 only qualifies you for it. SSC\'s site did not load from our server on 20 December 2026, so check the notice on ssc.gov.in for any change.')
MOCKS_NEW = [
    dict(slug='neet-mds-mock-test-1', code='NEETMDS', title='NEET MDS: Full Mock Test 1', mins=180, sectional=True,
         sections=[('Part A: Basic and Medical Sciences', 'mds1_a', 4, 1, 75), ('Part B: Dental Subjects', 'mds1_b', 4, 1, 105)],
         setting='As in NEET MDS (as reported from the NBEMS bulletin): 240 questions for 960 marks in 3 hours. Part A has 100 questions with its own 75-minute timer, and Part B has 140 questions in 105 minutes; you cannot go back to Part A once its time ends. +4 for a correct answer and −1 for a wrong one.', qual=None),
    dict(slug='neet-pg-mock-test-1', code='NEETPG', title='NEET PG: Full Mock Test 1', mins=210, sectional=True,
         sections=[('Section A', 'pgm1_s1', 4, 1, 42), ('Section B', 'pgm1_s2', 4, 1, 42), ('Section C', 'pgm1_s3', 4, 1, 42), ('Section D', 'pgm1_s4', 4, 1, 42), ('Section E', 'pgm1_s5', 4, 1, 42)],
         setting='As in NEET PG 2026 (as reported from the NBEMS bulletin): 180 single-correct questions for 720 marks in 3 hours 30 minutes, in five sections of 36 questions with 42 minutes each. A section locks when its time ends. +4 for a correct answer and −1 for a wrong one. The subject mix follows the past weightage of all 19 MBBS subjects, spread over the sections. Check the NBEMS bulletin for the 2027 exam.', qual=None),
    dict(slug='ini-cet-mock-test-1', code='INICET', title='INI-CET: Full Mock Test 1', mins=180, sectional=True,
         sections=[('Section 1', 'ini1_1', 1, 1 / 3, 45), ('Section 2', 'ini1_2', 1, 1 / 3, 45), ('Section 3', 'ini1_3', 1, 1 / 3, 45), ('Section 4', 'ini1_4', 1, 1 / 3, 45)],
         setting='As in INI-CET (as reported from the AIIMS prospectus for January 2027): 200 questions in four sections of 50, each with its own 45-minute timer that locks when it ends. +1 for a correct answer and −⅓ for a wrong one. The real exam also has some multiple-correct questions; this mock has single-correct questions only.', qual=None),
    dict(slug='fmge-mock-test-1', code='FMGE', title='FMGE: Full Mock Test 1', mins=300, sectional=True,
         sections=[('Part A', 'fmge1_a', 1, 0, 150), ('Part B', 'fmge1_b', 1, 0, 150)],
         setting='As in FMGE (as reported): 300 questions in two parts of 150, each part 2 hours 30 minutes, 1 mark for each correct answer and no negative marking. The real exam has a break between the parts. Which subjects fall in which part is our arrangement; the subject marks follow the bulletin.',
         qual=dict(pct=50, text='You pass FMGE with 150 out of 300 (50%), the same for every category.')),
    dict(slug='aiims-norcet-stage-1-mock-test-1', code='NORCET', title='AIIMS NORCET Stage I (Prelims): Full Mock Test 1', mins=90, sectional=True,
         sections=[('Section 1', 'nor1_1', 1, 1 / 3, 18), ('Section 2', 'nor1_2', 1, 1 / 3, 18), ('Section 3', 'nor1_3', 1, 1 / 3, 18), ('Section 4', 'nor1_4', 1, 1 / 3, 18), ('Section 5', 'nor1_5', 1, 1 / 3, 18)],
         setting='As in NORCET-11 Stage I (official AIIMS notice): 100 questions in 90 minutes, 80 on nursing and 20 on general knowledge and aptitude, in five sections of 20 questions with 18 minutes each. Sections open one after another and lock when time is up. +1 for a correct answer and −⅓ for a wrong one. Stage I only qualifies you for Stage II; the cut-off is a percentile, so this mock cannot tell you whether you would qualify.', qual=None),
    dict(slug='ssc-je-paper-2-civil-mock-test-1', code='SSCJE', title='SSC JE Paper 2 (Civil and Structural): Full Mock Test 1', mins=120, sectional=False,
         sections=[('Civil and Structural Engineering', 'sje2_civ', 3, 1, None)], setting=_SJE, qual=None),
    dict(slug='ssc-je-paper-2-electrical-mock-test-1', code='SSCJE', title='SSC JE Paper 2 (Electrical): Full Mock Test 1', mins=120, sectional=False,
         sections=[('Electrical Engineering', 'sje2_ele', 3, 1, None)], setting=_SJE, qual=None),
    dict(slug='ssc-je-paper-2-mechanical-mock-test-1', code='SSCJE', title='SSC JE Paper 2 (Mechanical): Full Mock Test 1', mins=120, sectional=False,
         sections=[('Mechanical Engineering', 'sje2_mec', 3, 1, None)], setting=_SJE, qual=None),
]
SEARCH_NEW = {'NEETMDS': 'mds dental pg bds neet mds', 'INICET': 'aiims pg jipmer pgimer nimhans ini cet md ms', 'FMGE': 'fmge foreign medical graduate screening test mci nmc licence',
              'NORCET': 'aiims norcet nursing officer staff nurse recruitment', 'SSCJE': 'ssc je junior engineer civil electrical mechanical cpwd mes'}

# official syllabus lists for the study-book and syllabus pages (S[code]['official'])
OFFICIAL = {
    'NEETMDS': ({'Part A (100 questions)': ['General anatomy including embryology and histology', 'General human physiology and biochemistry', 'General pathology and microbiology', 'General and dental pharmacology and therapeutics', 'Dental anatomy, embryology and oral histology', 'General medicine', 'General surgery'],
                 'Part B (140 questions)': ['Dental materials', 'Oral pathology and oral microbiology', 'Oral medicine and radiology', 'Paediatric and preventive dentistry', 'Orthodontics and dentofacial orthopaedics', 'Periodontology', 'Prosthodontics and crown and bridge', 'Conservative dentistry and endodontics', 'Oral and maxillofacial surgery', 'Public health dentistry']},
                list(NEETMDS_SRC)),
    'INICET': ({'Pre-clinical': ['Anatomy', 'Physiology', 'Biochemistry'], 'Para-clinical': ['Pathology', 'Pharmacology', 'Microbiology', 'Forensic Medicine', 'Community Medicine'],
                'Clinical': ['Medicine, Dermatology and Psychiatry', 'Surgery, Orthopaedics, Anaesthesia and Radiology', 'Obstetrics and Gynaecology', 'Paediatrics', 'ENT', 'Ophthalmology']},
               list(INICET_PAT_SRC)),
    'FMGE': ({'Pre-clinical and para-clinical (100 marks)': ['Anatomy (17)', 'Physiology (17)', 'Biochemistry (17)', 'Pathology (13)', 'Microbiology (13)', 'Pharmacology (13)', 'Forensic Medicine (10)'],
              'Clinical (200 marks)': ['Medicine (33)', 'General Surgery (32)', 'Obstetrics and Gynaecology (30)', 'Community Medicine (30)', 'Paediatrics (15)', 'Ophthalmology (15)', 'ENT (15)', 'Psychiatry, Dermatology, Radiotherapy, Anaesthesiology, Orthopaedics and Radiodiagnosis (5 each)']},
             list(FMGE_PAT_SRC)),
    'NORCET': ({'Nursing (Stage I: 80 questions; Stage II: 160 case-scenario questions)': ['Nursing foundations and procedures', 'Medical-surgical nursing', 'Paediatric nursing', 'Obstetric and gynaecological nursing', 'Community health nursing', 'Mental health nursing', 'Pharmacology', 'Anatomy, physiology and microbiology', 'Nursing management and research'],
                'General knowledge and aptitude (Stage I: 20 questions)': ['General knowledge', 'Reasoning and numerical aptitude']},
               ['AIIMS: NORCET-11 notice 103/2026 (the syllabus follows the qualifying nursing course)', 'https://www.aiimsexams.ac.in/advertisement/6a6350f7e5a81c4267f4ff04']),
}

# syllabus point -> note headings (WEB_COVER) for the study-book coverage tables and the study planner
_PG = {'Anatomy': ['PG Anatomy'], 'Physiology': ['PG Physiology'], 'Biochemistry': ['PG Biochemistry'], 'Pathology': ['PG Pathology'],
       'Pharmacology': ['PG Pharmacology'], 'Microbiology': ['PG Microbiology'], 'Forensic Medicine': ['PG Forensic Medicine and Toxicology'],
       'Community Medicine': ['PG Community Medicine'], 'Social and Preventive Medicine': ['PG Community Medicine'],
       'Medicine, Dermatology and Psychiatry': ['PG Medicine', 'PG Dermatology and Psychiatry'],
       'Medicine, Dermatology and Venereology, Psychiatry': ['PG Medicine', 'PG Dermatology and Psychiatry'],
       'Surgery, Orthopaedics, Anaesthesia and Radiology': ['PG Surgery and Orthopaedics', 'PG Anaesthesia and Radiology'],
       'Surgery, ENT, Orthopaedics, Anaesthesia': ['PG Surgery and Orthopaedics', 'PG ENT', 'PG Anaesthesia and Radiology'],
       'Radiodiagnosis and Radiotherapy': ['PG Anaesthesia and Radiology'], 'Obstetrics and Gynaecology': ['PG Obstetrics and Gynaecology'],
       'Paediatrics': ['PG Paediatrics'], 'ENT': ['PG ENT'], 'Ophthalmology': ['PG Ophthalmology']}
_FM = {'Anatomy (17)': 'Anatomy', 'Physiology (17)': 'Physiology', 'Biochemistry (17)': 'Biochemistry', 'Pathology (13)': 'Pathology', 'Microbiology (13)': 'Microbiology',
       'Pharmacology (13)': 'Pharmacology', 'Forensic Medicine (10)': 'Forensic Medicine', 'Medicine (33)': 'Medicine, Dermatology and Psychiatry',
       'General Surgery (32)': 'Surgery, Orthopaedics, Anaesthesia and Radiology', 'Obstetrics and Gynaecology (30)': 'Obstetrics and Gynaecology',
       'Community Medicine (30)': 'Community Medicine', 'Paediatrics (15)': 'Paediatrics', 'Ophthalmology (15)': 'Ophthalmology', 'ENT (15)': 'ENT'}
_MDS = dict(zip(OFFICIAL['NEETMDS'][0]['Part A (100 questions)'], [['MDS Anatomy, Embryology and Histology'], ['MDS Physiology and Biochemistry'], ['MDS General Pathology and Microbiology'], ['MDS Pharmacology and Therapeutics'], ['MDS Dental Anatomy, Embryology and Oral Histology'], ['MDS General Medicine'], ['MDS General Surgery']]))
_MDS.update(zip(OFFICIAL['NEETMDS'][0]['Part B (140 questions)'], [['MDS Dental Materials'], ['MDS Oral Pathology and Oral Microbiology'], ['MDS Oral Medicine and Radiology'], ['MDS Paediatric and Preventive Dentistry'], ['MDS Orthodontics and Dentofacial Orthopaedics'], ['MDS Periodontology'], ['MDS Prosthodontics'], ['MDS Conservative Dentistry and Endodontics'], ['MDS Oral and Maxillofacial Surgery'], ['MDS Public Health Dentistry']]))
_NOR = dict(zip(OFFICIAL['NORCET'][0]['Nursing (Stage I: 80 questions; Stage II: 160 case-scenario questions)'],
                [['NORCET Nursing Foundations and Procedures'], ['NORCET Medical-Surgical Nursing'], ['NORCET Paediatric Nursing'], ['NORCET Obstetric and Gynaecological Nursing'], ['NORCET Community Health Nursing'], ['NORCET Mental Health Nursing'], ['NORCET Pharmacology and Drug Calculations'], ['NORCET Anatomy, Physiology and Microbiology'], ['NORCET Nursing Management, Education and Research']]))
_NOR.update({'General knowledge': ['NORCET General Knowledge and Aptitude'], 'Reasoning and numerical aptitude': ['NORCET General Knowledge and Aptitude']})
WEB_COVER_NEW = {'NEETPG': dict(_PG), 'INICET': dict(_PG), 'FMGE': {k: _PG[v] for k, v in _FM.items()}, 'NEETMDS': _MDS, 'NORCET': _NOR}
WEB_COVER_NEW['FMGE']['Psychiatry, Dermatology, Radiotherapy, Anaesthesiology, Orthopaedics and Radiodiagnosis (5 each)'] = ['PG Dermatology and Psychiatry', 'PG Anaesthesia and Radiology', 'PG Surgery and Orthopaedics']

# ---------------------------------------------------------------- audit fill-ins: papers note, weightage, awaited dates, update pages
_NOPAPER = 'No official previous-year papers are linked here: we only link papers that the exam body itself publishes, and {site} {why}. Use the original A2Z Prep mock and practice questions instead.'
PAPERS_NOTE = {'NEETMDS': _NOPAPER.format(site='natboard.edu.in', why='could not be checked from our server on 20 December 2026'),
               'FMGE': _NOPAPER.format(site='natboard.edu.in', why='could not be checked from our server on 20 December 2026'),
               'INICET': _NOPAPER.format(site='aiimsexams.ac.in', why='lists notices, prospectus and results but no question papers that we could find on 20 December 2026'),
               'NORCET': _NOPAPER.format(site='aiimsexams.ac.in', why='lists notices and results but no question papers that we could find on 20 December 2026'),
               'SSCJE': _NOPAPER.format(site='ssc.gov.in', why='did not load from our server on 20 December 2026')}
WEIGHT = {
    'INICET': ({'Questions per section (INI-CET January 2027, as reported)': [['Section 1 (MBBS subjects; BDS subjects for MDS)', 50, 50], ['Section 2', 50, 50], ['Section 3', 50, 50], ['Section 4', 50, 50]]},
               'Four timed sections of 50 questions each (200 in all, 45 minutes per section), as reported by Medical Dialogues from the AIIMS prospectus for January 2027. AIIMS publishes no subject-wise split.'),
    'NEETMDS': ({'Questions per subject (NEET MDS, as reported)': [['General anatomy, embryology and histology', 14, 14], ['Physiology and biochemistry', 14, 14], ['Pathology and microbiology', 14, 14], ['Pharmacology', 14, 14], ['Dental anatomy and oral histology', 14, 14], ['General medicine', 15, 15], ['General surgery', 15, 15], ['Each of the ten Part B dental subjects', 14, 14]]},
                'Questions per subject from the NEET MDS pattern as reported by Careers360 from the NBEMS bulletin: 100 in Part A and 140 in Part B.'),
    'FMGE': ({'Marks per subject (FMGE, as reported)': [['Medicine', 33, 33], ['General Surgery', 32, 32], ['Obstetrics and Gynaecology', 30, 30], ['Community Medicine', 30, 30], ['Anatomy', 17, 17], ['Physiology', 17, 17], ['Biochemistry', 17, 17], ['Paediatrics', 15, 15], ['Ophthalmology', 15, 15], ['ENT', 15, 15], ['Pathology', 13, 13], ['Microbiology', 13, 13], ['Pharmacology', 13, 13], ['Forensic Medicine', 10, 10], ['Psychiatry, Dermatology, Radiotherapy, Anaesthesiology, Orthopaedics, Radiodiagnosis (each)', 5, 5]]},
             'Subject marks out of 300 as reported by Careers360 from the NBEMS bulletin (1 mark per question).'),
    'NORCET': ({'Stage I questions (NORCET-11 notice)': [['Nursing subjects', 80, 80], ['General knowledge and aptitude', 20, 20]]},
               'From the official NORCET-11 notice (AIIMS Notice 103/2026). AIIMS does not publish a topic split within nursing.'),
    'SSCJE': ({'Paper 1 questions (as reported)': [['Technical part of your branch', 100, 100], ['General Intelligence and Reasoning', 50, 50], ['General Awareness', 50, 50]]},
              'Paper 1 section split as in recent SSC JE notices, reported by Adda247 and Physics Wallah; Paper 2 is entirely technical.'),
}
SSCJE_OFFICIAL = ({'Paper 1': ['General Intelligence and Reasoning', 'General Awareness', 'Part A: Civil and Structural Engineering, or Part B: Electrical Engineering, or Part C: Mechanical Engineering (new branches added in 2026, as reported)'],
                   'Paper 2': ['Technical paper of the branch you chose']},
                  ['Staff Selection Commission: SSC JE 2026 notice (ssc.gov.in did not load from our server on 20 December 2026; parts as reported by Adda247)', 'https://ssc.gov.in'])
AWAIT_NEW = [
    {'code': 'NEETMDS', 'note': 'NEET MDS 2027: NBEMS has not announced the date yet. NEET MDS 2026 was held on 2 May 2026 (as reported by Careers360).', 'src': list(NEETMDS_SRC)},
    {'code': 'INICET', 'note': 'INI-CET July 2027 session: exam tentatively on 22 May 2027 as per the AIIMS calendar (reported 10 December 2026); registration not open yet. For the July 2026 session it opened on 29 March 2026.', 'src': ['Medical Dialogues (reported): INI-CET July 2027 exam date', 'https://medicaldialogues.in/news/education/medical-admissions/aiims-announces-exam-date-for-ini-cet-july-2027-185052']},
    {'code': 'FMGE', 'note': 'FMGE January 2027 session: moved from 9 January 2027 to a later date in January or February 2027; the new date is awaited (NBEMS notice of 28 August 2026, as reported).', 'src': list(FMGE_DATE_SRC)},
    {'code': 'NORCET', 'note': 'AIIMS NORCET-12: notification not out yet. The AIIMS calendar, as reported, puts Stage I on 10 April 2027 and Stage II on 30 April 2027 (tentative). NORCET-11 Stage II was held on 30 September 2026.', 'src': ['PW (reported): AIIMS NORCET-12 2027', 'https://www.pw.live/nursing/exams/aiims-norcet-12-2027']},
    {'code': 'SSCJE', 'note': 'SSC JE 2026: Paper 1 was held on 2–6 November 2026 and tentative answer keys followed (as reported). The Paper 2 date has not been announced; check ssc.gov.in.', 'src': ['Testbook (reported): SSC exam calendar 2026-27', 'https://testbook.com/news/ssc-new-exam-calendar-2026-27-out/']},
]
UPD_NEW = {
    'NEETMDS': {'updated': '20 December 2026', 'yr': '2027', 'official': ['NBEMS website', 'https://natboard.edu.in'],
                'intro': 'NBEMS has not announced NEET MDS 2027 yet. NEET MDS 2026 was held on 2 May 2026 (as reported by Careers360). natboard.edu.in did not load from our server on 20 December 2026.',
                'stages': [['NEET MDS 2027 notification', 'Expected in early 2027 at natboard.edu.in', 'wait'], ['Admit card', 'About a week before the exam, going by past years', 'wait'], ['Exam and result', 'Expected around April–May 2027; result usually within a month', 'wait']],
                'src': [list(NEETMDS_SRC)]},
    'INICET': {'updated': '20 December 2026', 'yr': '2027', 'official': ['AIIMS Examination Section', 'https://www.aiimsexams.ac.in'],
               'intro': 'The INI-CET for the January 2027 session was held on 1 November 2026 (AIIMS Admission Notice 148/2026), and seat allocation is handled on aiimsexams.ac.in. The July 2027 session is next.',
               'stages': [['January 2027 session exam', 'Held on 1 November 2026', 'done'], ['January 2027 session result and seat allocation', 'Published on aiimsexams.ac.in under INI-CET', 'live'], ['July 2027 session registration', 'Expected around March 2027', 'wait']],
               'src': [['AIIMS: INI-CET January 2027 session (Admission Notice 148/2026)', 'https://www.aiimsexams.ac.in/advertisement/6aaab710c7a01ed08da4242d']]},
    'FMGE': {'updated': '20 December 2026', 'official': ['NBEMS website', 'https://natboard.edu.in'],
             'intro': 'From 2026 NBEMS holds FMGE three times a year. An additional FMGE was held on 31 October 2026, and the January 2027 exam was moved from 9 January to a later date in January or February 2027 that had not been announced when this was reported.',
             'stages': [['FMGE (additional session)', 'Held on 31 October 2026', 'done'], ['January 2027 session', 'New date awaited (January or February 2027)', 'wait'], ['Result', 'Usually within a month of the exam at natboard.edu.in', 'wait']],
             'src': [list(FMGE_DATE_SRC)]},
    'NORCET': {'updated': '20 December 2026', 'official': ['AIIMS Examination Section', 'https://www.aiimsexams.ac.in'],
               'intro': 'NORCET-11 is over: Stage I was on 12 September 2026, Stage II on 30 September 2026, and AIIMS published the institute allocation brochure and seat allocation notice on 30 October 2026. NORCET-12 has not been announced.',
               'stages': [['NORCET-11 Stage I and Stage II', '12 and 30 September 2026', 'done'], ['NORCET-11 institute allocation', 'Notice 167/2026 and brochure, 30 October 2026', 'done'], ['NORCET-12 notification', 'Not announced yet', 'wait']],
               'src': [['AIIMS: NORCET-11 advertisement, Notice 103/2026', 'https://www.aiimsexams.ac.in/advertisement/6a6350f7e5a81c4267f4ff04']]},
}
