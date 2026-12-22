"""State public sector companies (December 2026): five live power-company recruitments as full exams, and the hub /state-psu-exams/.
Facts were read on 22 December 2026. The companies' own sites were not read, so every fact names its report in 'src'; candidates are told to check the notice."""
import os as _os
_TH = _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), 'books', 'th')
def HEADS(f): return [l[3:].strip() for l in open(_os.path.join(_TH, f + '.md'), encoding='utf-8') if l.startswith('## ')]
QA, RE, EN, GA, CO = 'Quantitative Aptitude', 'Reasoning', 'English', 'General Awareness', 'Computer'
CK = '22 December 2026'
NEW = {
    'CSPC': ('cg-power-company', 'CG Power Company', 'Chhattisgarh', [RE, QA, EN, GA], 'chhattisgarh cspdcl csptcl cspgcl cseb power company junior engineer assistant engineer attendant plant data entry operator bijli vibhag'),
    'RVUNL': ('rvunl', 'RVUNL (Rajasthan)', 'Rajasthan', [RE, QA, EN, GA], 'rvunl rrvunl rseb rajasthan vidyut jen je junior assistant commercial assistant junior accountant jvvnl avvnl jdvvnl rvpn bijli'),
    'PSPCL': ('pspcl-assistant-lineman', 'PSPCL Lineman', 'Punjab', [RE, QA, GA], 'pspcl pstcl punjab state power assistant lineman alm cra 317 318 apprentice lineman electrician wireman'),
    'WBSETCL': ('wbsetcl', 'WBSETCL', 'West Bengal', [RE, QA, EN, GA], 'wbsetcl west bengal electricity transmission junior engineer electrical linesman office executive special technical assistant'),
    'MSETCL': ('mahatransco', 'MAHATRANSCO', 'Maharashtra', [RE, QA], 'mahatransco msetcl maharashtra transmission assistant engineer executive engineer advt 04 05 06 07 08 2026'),
}
ORDER = list(NEW)
A = {'cs1': ['Adda247: CG power companies recruitment 2026 (as reported)', 'https://www.adda247.com/engineering-jobs/cs-power-transmission-recruitment-2026/'],
     'cs2': ['FreeJobAlert: CSPDCL post-wise CBT timetable (as reported)', 'https://www.freejobalert.com/articles/cspdcl-various-post-exam-date-2026-27-3092806'],
     'cs3': ['Testbook: CSPDCL recruitment 2026 (as reported)', 'https://testbook.com/news/cspdcl-ae-je-recruitment-2026/'],
     'cso': ['Chhattisgarh State Power Companies (official)', 'https://www.cspc.co.in'],
     'rv1': ['Careerpower: RVUNL Junior Assistant dates and pattern (as reported)', 'https://www.careerpower.in/blog/rvunl-admit-card-2026'],
     'rv2': ['Testbook: RVUNL JE 2026 (as reported)', 'https://testbook.com/rvunl-jen'],
     'rv3': ['Testbook: RVUNL Junior Assistant 2026 (as reported)', 'https://testbook.com/rvunl-junior-assistant'],
     'rvo': ['Rajasthan energy department (official)', 'https://energy.rajasthan.gov.in/'],
     'ps1': ['Testbook: PSPCL Assistant Lineman 2026 (as reported)', 'https://testbook.com/news/pspcl-alm-notification-2026-out/'],
     'ps2': ['FreeJobAlert: PSPCL Lineman Apprentice 2026 (as reported)', 'https://www.freejobalert.com/articles/pspcl-lineman-apprentice-recruitment-2026-3085749'],
     'pso': ['PSPCL (official)', 'https://www.pspcl.in'],
     'wb1': ['Engineers Academy: WBSETCL recruitment 2026 (as reported)', 'https://www.engineersacademy.org/blog/wbsetcl-recruitment-2026/'],
     'wbo': ['WBSETCL (official)', 'https://www.wbsetcl.in'],
     'ms1': ['All Exam Review: MAHATRANSCO recruitment 2026 (as reported)', 'https://allexamreview.com/mahatransco-recruitment-2026/'],
     'mso': ['MAHATRANSCO (official)', 'https://www.mahatransco.in/']}
NOP = 'We have not found official past papers of this recruitment to link. Practise with our sets, and check the company’s website.'
JOBS = ['Look after lines, substations or plant equipment and attend to faults.', 'Follow safety rules, permits and shutdown procedures.', 'Keep records of readings, repairs and materials.']
def g(**k): return dict(dict(freq='When posts are notified; not every year', role=JOBS, papers=[], papersNote=NOP), **k)
GUIDE = {
 'CSPC': g(name='CG Power Company', full='Chhattisgarh State Power Companies (CSPDCL, CSPTCL and CSPGCL) Recruitment 2026', body='Chhattisgarh State Power Transmission Company, for all three companies', site='cspc.co.in', q='10', qlabel='10th + ITI / Diploma / Engineering degree, by post',
   age=[18, 40], ageNote='As reported, counted on 1 January 2026: 18 to 40 for Junior Engineer and Attendant (unreserved men), and from 21 for most other posts. The limit is 45 for women and for SC, ST and OBC.', vac='1,501 (195 Class II and 1,306 Class III and IV posts, as reported)',
   about='The three Chhattisgarh power companies are filling 1,501 posts together: Assistant and Junior Engineers, Data Entry Operators, Plant Attendants, nurses, pharmacists and others. Each post has its own computer-based test.', who='ITI, diploma and engineering candidates who want a power sector job in Chhattisgarh.',
   qual='Assistant Engineer: engineering degree in the branch. Junior Engineer: three-year diploma or a degree in the branch. Attendant (Plant): Class 10 with second division and a two-year ITI. Data Entry Operator: a degree with a computer qualification.',
   posts=[['Assistant Engineer', '152 posts', 'Class II', '₹56,100'], ['Junior Engineer', '216 posts', 'Class III', '₹35,400'], ['Data Entry Operator', '609 posts', 'Class III', '₹19,800'], ['Attendant (Plant) Grade III', '300 posts', 'Class IV', '₹15,600']],
   career=[['Junior Engineer', 'Entry with a diploma'], ['Assistant Engineer', 'By promotion or direct entry'], ['Executive Engineer', 'By promotion']], careerNote='Pay figures are the first basic pay in the scale, as reported; allowances are extra.',
   select=['Computer-based test: 100 questions, 100 marks, 2 hours, −0.25 per wrong answer', '80 questions on your subject or trade and 20 general questions', 'Minimum marks 40% for unreserved and OBC and 30% for SC and ST, as reported', 'Then documents, and an interview for Assistant Engineer; a typing test for Data Entry Operator'], src=[A['cso'], A['cs1'], A['cs2'], A['cs3']]),
 'RVUNL': g(name='RVUNL (Rajasthan)', full='Rajasthan State Power Companies Recruitment 2026 (RVUNL and four other companies)', body='Rajasthan Rajya Vidyut Utpadan Nigam Limited (RVUNL)', site='energy.rajasthan.gov.in', q='12', qlabel='12th / Degree / Engineering degree, by post',
   age=[18, 40], ageNote='As reported for Junior Engineer: 21 to 40, and 21 to 43 for the transmission company posts. Check the notice for Junior Assistant and Junior Accountant.', vac='1,634+ (Junior Engineer 869 and Junior Assistant group 765, as reported; Junior Accountant extra)',
   about='RVUNL recruits for the five state power companies of Rajasthan together. The 2026 drive has Junior Engineer-I, Junior Accountant and Junior Assistant / Commercial Assistant-II.', who='Class 12 candidates with typing skill, commerce graduates and engineers who want a job in Rajasthan.',
   qual='Junior Engineer-I: full-time engineering degree or AMIE in Electrical, Mechanical or Civil (as reported). Junior Assistant: Class 12 level with the computer qualification in the notice. Junior Accountant: see the notice.',
   posts=[['Junior Engineer-I (Electrical, Mechanical, Civil)', '869 posts', 'Pay Level L-10', '₹33,800'], ['Junior Assistant / Commercial Assistant-II', 'Five power companies', 'See the notice', 'See the notice'], ['Junior Accountant', 'Five power companies', 'See the notice', 'See the notice']],
   career=[['Junior Assistant / Junior Engineer', 'Entry; fixed pay during two years of training'], ['Senior posts', 'By promotion']], careerNote='A Junior Engineer gets fixed pay of ₹23,700 a month during the two-year training, as reported.',
   select=['Junior Assistant pre-exam: 70 questions, 100 marks, 60 minutes, no negative marking; for screening only', 'Junior Assistant main exam (40% of the final merit) and typing test (60%)', 'Junior Engineer: technical part and a general part, 200 marks in 2 hours, as reported'], src=[A['rvo'], A['rv1'], A['rv2'], A['rv3']]),
 'PSPCL': g(name='PSPCL Lineman', full='Punjab State Power Corporation: Assistant Lineman Recruitment (CRA 317/26 and 318/26)', body='Punjab State Power Corporation Limited (PSPCL)', site='pspcl.in', q='10', qlabel='10th with Punjabi + ITI or lineman apprenticeship',
   age=[18, 37], ageNote='The usual limit for Punjab posts is 18 to 37, with relaxation. We have not read the age rule in the notice, so check it there.', vac='6,289 (3,289 for apprentices with NAC and 3,000 for ITI holders, as reported)',
   about='PSPCL recruits Assistant Linemen to look after distribution lines in Punjab. The paper has a Punjabi test that you must pass and a main test in which half the questions are on the electrician and wireman trade.', who='ITI electricians, wiremen and trained lineman apprentices who passed Punjabi in Class 10.',
   qual='Class 10 with Punjabi, and either a National Apprenticeship Certificate in the lineman trade (CRA 317/26) or an ITI in the electrician or wireman trade (CRA 318/26).',
   posts=[['Assistant Lineman (NAC)', '3,289 posts, CRA 317/26', 'See the notice', 'See the notice'], ['Assistant Lineman (ITI)', '3,000 posts, CRA 318/26', 'See the notice', 'See the notice']],
   career=[['Assistant Lineman', 'Entry'], ['Lineman', 'By promotion'], ['Junior Engineer', 'By promotion, as per rules']], careerNote='PSPCL also takes lineman apprentices each year. The apprenticeship certificate helps in later Assistant Lineman recruitment.',
   select=['Part I: Punjabi, 50 questions; at least 50% needed', 'Part II: 100 questions (trade 50, Punjabi 20, general knowledge 10, reasoning 10, arithmetic 10)', 'Three hours for both parts; no negative marking', 'Minimum in Part II: 25% (general), 20% (reserved)', 'Documents and medical test'], src=[A['pso'], A['ps1'], A['ps2']]),
 'WBSETCL': g(name='WBSETCL', full='West Bengal State Electricity Transmission Company Recruitment 2026 (REC/2026/04)', body='West Bengal State Electricity Transmission Company Limited (WBSETCL)', site='wbsetcl.in', q='10', qlabel='Madhyamik + ITI / Diploma / Degree, by post',
   age=[18, 37], ageNote='18 to 37 on 1 January 2026, with relaxation as per rules (as reported).', vac='202 (as reported)',
   about='WBSETCL runs the high-voltage lines and substations of West Bengal. The 2026 notice has five posts, half of them Junior Engineer (Electrical) Grade II.', who='Residents of West Bengal who can read, write and speak Bengali or Nepali.',
   qual='Junior Engineer: three-year diploma in electrical engineering. Special Technical Assistant: diploma in electronics or a related branch. Office Executive: degree with 50% and a computer qualification. Linesman: Madhyamik with a two-year ITI (wireman or electrician).',
   posts=[['Junior Engineer (Electrical) Grade II', '100 posts', 'State scale', '₹36,800'], ['Special Technical Assistant', '40 posts', 'State scale', '₹36,800'], ['Linesman', '40 posts', 'State scale', '₹23,400'], ['Office Executive', '20 posts', 'State scale', '₹29,000']],
   career=[['Junior Engineer Grade II', 'Entry'], ['Junior Engineer Grade I and Assistant Engineer', 'By promotion']], careerNote='There are also two posts of Junior Surveyor.',
   select=['Computer-based test: 100 questions, 100 marks, 90 minutes', 'Technical subject 60, general aptitude 20, English 15, Bengali or Nepali 5', 'Interview, medical test and document check'], src=[A['wbo'], A['wb1']]),
 'MSETCL': g(name='MAHATRANSCO', full='Maharashtra State Electricity Transmission Company: Assistant Engineer and Other Posts (Advt 04 to 08/2026)', body='Maharashtra State Electricity Transmission Company Limited (MAHATRANSCO)', site='mahatransco.in', q='grad', qlabel='B.E./B.Tech (Electrical or E&TC) for Assistant Engineer',
   age=[18, 38], ageNote='Up to 38 (open) and 43 (reserved) on 29 January 2027 for Assistant Engineer, as reported.', vac='355 (307 of them Assistant Engineer, as reported)',
   about='MAHATRANSCO runs the transmission network of Maharashtra. The December 2026 notices are for Assistant Engineers, Executive Engineers, and HR and security posts.', who='Electrical and telecom engineers with Maharashtra domicile.',
   qual='Assistant Engineer (Transmission): B.E. or B.Tech in Electrical, no experience. Assistant Engineer (Telecom): B.E. or B.Tech in E&TC. 76 of the 300 Transmission posts are for employees of the company.',
   posts=[['Assistant Engineer (Transmission)', '224 direct posts', 'See the notice', 'See the notice'], ['Assistant Engineer (Telecom)', '7 posts', 'See the notice', 'See the notice'], ['Deputy Manager (HR)', '10 posts', 'See the notice', 'See the notice']],
   career=[['Assistant Engineer', 'Entry'], ['Deputy Executive Engineer', 'By promotion'], ['Executive Engineer', 'By promotion or direct entry']], careerNote='The application link was not open on 22 December 2026, as reported.',
   select=['Online test, 2 hours: professional knowledge, reasoning, quantitative aptitude and Marathi', 'One-fourth of the marks of a question are cut for a wrong answer', 'You must score above zero in each part', 'Document check and merit list'], relax='Fee ₹1,000 (open) and ₹900 (reserved), as reported.', src=[A['mso'], A['ms1']]),
}
TECH = 'Your subject: '
def syl(name, level, stages, weight, note, wsrc, official, src): return dict(name=name, level=level, weight=weight, stages=stages, wsrc=wsrc, note=note, official=official, officialSrc=src)
ELS = ['Circuits, power and energy', 'Transformers', 'DC and AC machines', 'Generation of power', 'Transmission, distribution and substations', 'Protection and switchgear', 'Measurements, wiring and earthing', 'Safety']
SYL = {
 'CSPC': syl('CG Power Company', 'ITI / Diploma / Engineering degree', [dict(name='Computer-based test (each post has its own paper)', time='2 hours', neg='−0.25 per wrong answer', rows=[['Section I: subject or trade of the post', 80, 80], ['Section II: general knowledge, English, Hindi, reasoning and quantitative aptitude', 20, 20]])],
   {'Section I': [['Subject or trade of the post', 80, 80]], 'Section II': [['General knowledge, English, Hindi, reasoning and quantitative aptitude together', 20, 20]]},
   'We cover the general section in full, and Electrical, Civil and Mechanical for Junior Engineer. The Attendant (Electrician) set is at ITI level. Medical, law and computer posts are not covered.', 'Pattern as reported by Adda247 and Testbook on 22 December 2026. The split inside the 20 general questions is not given.',
   {'Section I (80 questions)': ['Syllabus of the post: engineering branch, trade or profession'], 'Section II (20 questions)': ['General knowledge: current affairs, history, geography, polity, economy, everyday science', 'English: grammar, vocabulary, comprehension', 'Hindi: grammar, vocabulary, comprehension', 'Reasoning and quantitative aptitude']}, ['FreeJobs247: CSPDCL syllabus 2026 (as reported)', 'https://freejobs247.com/cspdcl-syllabus/']),
 'RVUNL': syl('RVUNL (Rajasthan)', '12th / Degree / Engineering degree', [dict(name='Junior Assistant: pre-exam (screening)', time='60 minutes', neg='None', rows=[['Reasoning and mental ability', 10, 10], ['General knowledge of Rajasthan', 23, 46], ['General knowledge of India and the world, everyday science', 7, 14], ['Hindi', 10, 10], ['English', 10, 10], ['Mathematics', 10, 10]])],
   {'Junior Assistant pre-exam': [['General knowledge of Rajasthan', 23, 23], ['India, world and everyday science', 7, 7], ['Reasoning', 10, 10], ['Hindi', 10, 10], ['English', 10, 10], ['Mathematics', 10, 10]]},
   'Our three model papers follow the Junior Assistant pre-exam. For Junior Engineer there are technical practice questions in Electrical, Mechanical and Civil. The Junior Accountant subject paper is not covered.', 'Pre-exam pattern as reported by Careerpower on 21 December 2026.',
   {'Junior Assistant pre-exam (70 questions)': ['Reasoning and mental ability', 'General knowledge related to Rajasthan', 'General knowledge related to India and the world, and everyday science', 'Hindi', 'English', 'Mathematics'], 'Junior Engineer': ['Technical knowledge of Electrical, Mechanical or Civil engineering', 'Reasoning, mathematics, general knowledge, Hindi and English']}, A['rv1']),
 'PSPCL': syl('PSPCL Lineman', '10th + ITI or apprenticeship', [dict(name='Part I: Punjabi (qualifying)', time='3 hours for both parts', neg='None', rows=[['Punjabi language', 50, 50]]), dict(name='Part II: main test (merit)', time='3 hours for both parts', neg='None', rows=[['Electrician and wireman trade', 50, 50], ['Punjabi language', 20, 20], ['General knowledge', 10, 10], ['Reasoning', 10, 10], ['Arithmetic', 10, 10]])],
   {'Part I': [['Punjabi language', 50, 50]], 'Part II': [['Electrician and wireman trade', 50, 50], ['Punjabi language', 20, 20], ['General knowledge', 10, 10], ['Reasoning', 10, 10], ['Arithmetic', 10, 10]]},
   'We cover all parts. Our Punjabi bank is small: use a Class 10 Punjabi grammar book as well.', 'Pattern as reported by Testbook and Adda247. One website reported negative marking and two hours; most reports and the earlier notice say none and three hours.',
   {'Part I (50 questions)': ['Punjabi language'], 'Part II (100 questions)': ['Technical questions of the electrician and wireman trade', 'Punjabi language', 'General knowledge', 'Reasoning', 'Arithmetic']}, A['ps1']),
 'WBSETCL': syl('WBSETCL', 'ITI / Diploma / Degree', [dict(name='Computer-based test', time='90 minutes', neg='Not stated in the report; check the notice', rows=[['Technical subject', 60, 60], ['General aptitude', 20, 20], ['English', 15, 15], ['Bengali or Nepali', 5, 5]])],
   {'Computer-based test': [['Technical subject', 60, 60], ['General aptitude', 20, 20], ['English', 15, 15], ['Bengali or Nepali', 5, 5]]},
   'We cover Electrical for Junior Engineer and Linesman, aptitude, English and Bengali. Nepali, electronics and survey are not covered.', 'Pattern as reported by Engineers Academy from the November 2026 notice.',
   {'Computer-based test (100 questions)': ['Technical subject of the post', 'General aptitude', 'English', 'Bengali or Nepali']}, A['wb1']),
 'MSETCL': syl('MAHATRANSCO', 'B.E./B.Tech', [dict(name='Assistant Engineer: online test', time='2 hours', neg='One-fourth of the marks of the question', rows=[['Professional knowledge', 50, 110], ['Reasoning', 40, 20], ['Quantitative aptitude', 20, 10], ['Marathi', 20, 10]])],
   {'Assistant Engineer online test': [['Professional knowledge', 50, 50], ['Reasoning', 40, 40], ['Quantitative aptitude', 20, 20], ['Marathi', 20, 20]]},
   'We cover Electrical, reasoning, aptitude and Marathi. Telecom, HR and security posts are not covered.', 'The total of 130 questions and 150 marks is as reported. The report lists only 20 questions for reasoning; we use 40, which is the number that fits both totals. Check the notice.',
   {'Assistant Engineer (Transmission)': ['Professional knowledge: electrical engineering', 'Reasoning', 'Quantitative aptitude', 'Marathi language']}, A['ms1']),
}
def u(off, intro, stages, *src): return dict(updated=CK, official=A[off], intro=intro + ' These dates come from news reports, not from the official notice.', stages=stages, src=[A[x] for x in src])
UPD = {
 'CSPC': u('cso', 'The first set of tests runs from 28 December 2026 to 15 January 2027 (tentative, as reported). The Data Entry Operator test will be held later.', [['Applications', 'Closed on 26 November 2026, as reported', 'done'], ['Junior Engineer: Civil 28 and 29 December, Mechanical 31 December, Electrical 15 January', 'Tentative timetable', 'next'], ['Assistant Engineer: Civil 30 December, Electrical 31 December, Mechanical 1 January', 'Tentative timetable', 'next'], ['Attendant (Plant): Fitter and Instrument Mechanic 3 January, Electrician 14 January', 'Tentative timetable', 'next'], ['Admit card', 'Expected around 23 December 2026 by email and on the website', 'wait'], ['Data Entry Operator test', 'Date not announced', 'wait']], 'cs2', 'cs1', 'cso'),
 'RVUNL': u('rvo', 'The Junior Assistant pre-exam ends on 1 January 2027. Junior Accountant tests are on 13 and 15 January 2027 (as reported).', [['Junior Engineer test', '29 and 30 November 2026; result awaited', 'done'], ['Junior Assistant pre-exam', '4, 5, 8, 19, 20 and 22 December 2026 and 1 January 2027', 'live'], ['Admit card for 1 January', 'From 28 December 2026', 'wait'], ['Junior Accountant test', '13 and 15 January 2027', 'next']], 'rv1', 'rv2', 'rvo'),
 'PSPCL': u('pso', 'Applications for 6,289 Assistant Lineman posts closed in July 2026. We did not find an exam date on 22 December 2026. A separate notice for 2,500 lineman apprentices is open until 29 December 2026.', [['Assistant Lineman applications (CRA 317 and 318)', 'Closed in July 2026', 'done'], ['Assistant Lineman exam', 'Date not found; check pspcl.in', 'wait'], ['Lineman apprentice applications', '1 to 29 December 2026; fee until 31 December', 'live']], 'ps1', 'ps2', 'pso'),
 'WBSETCL': u('wbo', 'Applications closed on 15 December 2026. The date of the computer-based test is not announced yet.', [['Applications', '25 November to 15 December 2026', 'done'], ['Computer-based test', 'Date awaited', 'wait'], ['Interview and medical test', 'After the test', 'wait']], 'wb1', 'wbo'),
 'MSETCL': u('mso', 'The detailed notices came out on 21 December 2026. The last date to apply is 29 January 2027, and the Assistant Engineer test is planned for March or April 2027 (as reported).', [['Short notice', '15 December 2026', 'done'], ['Detailed notices (Advt 04 to 08/2026)', '21 December 2026', 'done'], ['Online application', 'Link awaited; last date 29 January 2027', 'next'], ['Assistant Engineer test', 'Tentative: March or April 2027', 'wait']], 'ms1', 'mso'),
}
UPC = [
 dict(d='2026-12-28', end='2027-01-15', when='28 Dec 2026 – 15 Jan 2027', code='CSPC', event='CG power companies: Assistant Engineer, Junior Engineer, Attendant and other posts (computer-based test)', st='tentative', src=A['cs2']),
 dict(d='2027-01-01', when='1 Jan 2027', code='RVUNL', event='RVUNL Junior Assistant pre-exam (last day)', st='tentative', src=A['rv1']),
 dict(d='2027-01-13', end='2027-01-15', when='13 and 15 Jan 2027', code='RVUNL', event='RVUNL Junior Accountant test', st='tentative', src=A['rv1']),
 dict(d='2027-01-29', when='Apply by 29 Jan 2027', code='MSETCL', event='MAHATRANSCO Assistant Engineer and other posts: applications close', st='tentative', src=A['ms1']),
]
AWAIT = [dict(code='PSPCL', note='PSPCL Assistant Lineman (6,289 posts): exam date awaited.', src=A['ps1']), dict(code='WBSETCL', note='WBSETCL (202 posts): date of the computer-based test awaited.', src=A['wb1'])]
CHECKED = {k: '2026-12-22' for k in ORDER}
FIND = [dict(code='CSPC', label='Chhattisgarh power companies (JE, AE, Attendant)', q='10', min=18, max=40, desc='ITI, diploma and engineering posts in CSPDCL, CSPTCL and CSPGCL. As reported; check the notice for your post.'),
        dict(code='RVUNL', label='Rajasthan power companies (JE, Junior Assistant)', q='12', min=18, max=40, desc='Junior Assistant at Class 12 level and Junior Engineer with an engineering degree, as reported.'),
        dict(code='PSPCL', label='PSPCL Assistant Lineman (Punjab)', q='10', min=18, max=37, desc='Class 10 with Punjabi, and an ITI in the electrician or wireman trade or a lineman apprenticeship certificate.'),
        dict(code='WBSETCL', label='WBSETCL (JE, Linesman, Office Executive)', q='10', min=18, max=37, desc='For West Bengal residents: ITI, diploma and degree posts, as reported.'),
        dict(code='MSETCL', label='MAHATRANSCO Assistant Engineer', q='grad', min=18, max=38, desc='Electrical or E&TC engineering degree and Maharashtra domicile, as reported.')]
_N = {'obc': 0, 'sc': 0, 'pwd': 0}
ROUTES = [dict(code=f['code'], label=f['label'], q=f['q'], min=f['min'], max=f['max'], rel=dict(_N, **({'obc': 5, 'sc': 5} if f['code'] in ('CSPC', 'MSETCL') else {})), tags=['state'], ok=False, st=NEW[f['code']][2], note=f['desc'] + ' Not yet confirmed from the official notice.') for f in FIND]
EXTOP = {}
_EL, _CE, _ME = ['power_elec', 'gate_ee'], ['gate_ce'], ['gate_me']
WEBBOOKS = [('cg-power-company', 'Chhattisgarh Power Companies: JE, AE and Attendant', ['CSPC'], None), ('rvunl', 'Rajasthan Power Companies (RVUNL): JE and Junior Assistant', ['RVUNL'], None), ('pspcl-assistant-lineman', 'PSPCL Assistant Lineman', ['PSPCL'], None),
            ('wbsetcl', 'WBSETCL: Junior Engineer, Linesman and Office Executive', ['WBSETCL'], None), ('mahatransco', 'MAHATRANSCO Assistant Engineer', ['MSETCL'], None)]
_GK = ['history', 'polity', 'ga1', 'ga5', 'economy', 'science', 'current']
WEB_PARTS = {
 'cg-power-company': [('Part 1: Electrical', _EL), ('Part 2: Civil', _CE), ('Part 3: Mechanical and Workshop Basics', _ME + ['rly_eng']), ('Part 4: General Knowledge', _GK), ('Part 5: Reasoning', ['reasoning']), ('Part 6: Quantitative Aptitude', ['maths_a', 'maths_b']), ('Part 7: English and Hindi', ['english', 'hindi'])],
 'rvunl': [('Part 1: Rajasthan General Knowledge', ['raj']), ('Part 2: India, World and Everyday Science', _GK), ('Part 3: Reasoning', ['reasoning']), ('Part 4: Mathematics', ['maths_a', 'maths_b']), ('Part 5: Hindi and English', ['hindi', 'english']), ('Part 6: Junior Engineer: Electrical, Mechanical and Civil', _EL + _ME + _CE)],
 'pspcl-assistant-lineman': [('Part 1: Electrician and Wireman Trade', ['power_elec', 'rly_eng']), ('Part 2: Punjabi', ['punjabi']), ('Part 3: General Knowledge', _GK), ('Part 4: Reasoning', ['reasoning']), ('Part 5: Arithmetic', ['maths_a', 'maths_b'])],
 'wbsetcl': [('Part 1: Electrical', _EL), ('Part 2: Reasoning and Aptitude', ['reasoning', 'maths_a', 'maths_b']), ('Part 3: English', ['english']), ('Part 4: Bengali', ['bengali']), ('Part 5: West Bengal and General Knowledge', ['west_bengal'] + _GK)],
 'mahatransco': [('Part 1: Professional Knowledge: Electrical', _EL + ['gate_em']), ('Part 2: Reasoning', ['reasoning']), ('Part 3: Quantitative Aptitude', ['maths_a', 'maths_b']), ('Part 4: Marathi', ['marathi'])],
}
WEB_SCOPE = {'cg-power-company': 'Electrical, Civil and Mechanical for engineers and attendants, and the general section', 'rvunl': 'the Junior Assistant pre-exam and the technical part of Junior Engineer', 'pspcl-assistant-lineman': 'both parts of the Assistant Lineman test', 'wbsetcl': 'Electrical, aptitude, English and general knowledge', 'mahatransco': 'the Assistant Engineer (Transmission) test'}
READER = [('electrical-basics-power-company-exams', 'Electrical Basics for State Power Company Exams', 'State Power Companies', ['power_elec']), ('punjabi-grammar', 'ਪੰਜਾਬੀ ਵਿਆਕਰਣ: Punjabi Grammar Notes', 'State Power Companies', ['punjabi']), ('bengali-grammar', 'বাংলা ব্যাকরণ: Bengali Grammar Notes', 'State Power Companies', ['bengali'])]
_PB = 'Power Company Basics: '
_PW = [_PB + x for x in ('Circuits, Power and Energy', 'Transformers', 'Motors and Generators', 'Transmission and Distribution', 'Wiring, Meters and Earthing', 'Safety and First Aid')]
_GKH = ['Prehistoric India and the Indus Valley Civilisation', 'Making of the Constitution', 'Indian Geography', 'Motion, Force and Laws of Motion']
_RSH = ['Analogy', 'Series: Numbers, Letters and Mixed', 'Coding and Decoding', 'Blood Relations', 'Syllogism']
_QAH = ['Number System', 'Percentage', 'Profit, Loss and Discount', 'Simple and Compound Interest', 'Time and Work']
_ENH = ['Parts of Speech', 'Subject–Verb Agreement', 'Spotting Errors: A Method', 'Reading Comprehension']
_HIH = ['संधि', 'समास', 'कारक']
_RJH = ['Rajasthan at a Glance', 'Geography of Rajasthan', 'Art, Culture and Heritage of Rajasthan']
_MRH, _PJH, _WBH = HEADS('marathi'), HEADS('punjabi'), HEADS('west_bengal')
WEB_COVER = {
 'CSPC': {'Syllabus of the post: engineering branch, trade or profession': _PW + HEADS('gate_ce')[:3] + HEADS('gate_me')[:3], 'General knowledge: current affairs, history, geography, polity, economy, everyday science': _GKH, 'English: grammar, vocabulary, comprehension': _ENH, 'Hindi: grammar, vocabulary, comprehension': _HIH, 'Reasoning and quantitative aptitude': _RSH[:3] + _QAH[:3]},
 'RVUNL': {'Reasoning and mental ability': _RSH, 'General knowledge related to Rajasthan': _RJH, 'General knowledge related to India and the world, and everyday science': _GKH, 'Hindi': _HIH, 'English': _ENH, 'Mathematics': _QAH,
           'Technical knowledge of Electrical, Mechanical or Civil engineering': _PW + HEADS('gate_ce')[:3] + HEADS('gate_me')[:3], 'Reasoning, mathematics, general knowledge, Hindi and English': _RSH[:2] + _QAH[:2] + _GKH[:2] + _HIH[:1] + _ENH[:1]},
 'PSPCL': {'Punjabi language': _PJH, 'Technical questions of the electrician and wireman trade': _PW, 'General knowledge': _GKH, 'Reasoning': _RSH, 'Arithmetic': _QAH},
 'WBSETCL': {'Technical subject of the post': _PW + HEADS('gate_ee')[:3], 'General aptitude': _RSH[:3] + _QAH[:3], 'English': _ENH, 'Bengali or Nepali': HEADS('bengali')},
 'MSETCL': {'Professional knowledge: electrical engineering': HEADS('gate_ee') + _PW, 'Reasoning': _RSH, 'Quantitative aptitude': _QAH, 'Marathi language': _MRH},
}
# Hub: other state companies. (state, company, posts, status on 22 Dec 2026, qualification, official site, our page or None, report)
OTHERS = [
 ('Kerala', 'Company / Board / Corporation Assistant (KSEB, KSFE, KSRTC, KELTRON and others)', 'Through Kerala PSC, categories 382/2025 and 383/2025. The main exams were planned for 5 and 19 December 2026; the results are awaited.', 'Degree', 'https://www.keralapsc.gov.in', ('/kerala-psc-degree-level-assistant/', 'Kerala PSC degree-level preparation'), ('Supernotes', 'https://thesupernotes.com/kerala-psc-company-board-assistant-syllabus-2025-2026/')),
 ('Kerala', 'Co-operative banks and societies (CSEB)', 'Categories 15 to 21/2026: applications closed on 30 July 2026; the exam date is not announced.', 'Class 10 to degree, by post', 'https://keralacseb.kerala.gov.in', ('/kerala-psc-degree-level-assistant/', 'Kerala PSC general subjects'), ('Entri', 'https://entri.app/blog/kerala-cseb-apply-online/')),
 ('Gujarat', 'GSRTC: Driver, Conductor and Helper', 'About 11,400 posts in the 2026 drive. The Conductor and Helper exams were held on 20 September 2026; see the website for results.', 'Class 10 or 12, by post', 'https://www.gsrtc.in', None, ('IgnouBank', 'https://www.ignoubank.com/gsrtc-recruitment-2026/')),
 ('Uttar Pradesh', 'UPSRTC: contract drivers', 'Selection at job fairs (Rojgar Mela) in the regions until 30 December 2026. There is no written paper.', 'Class 8 and a heavy vehicle licence', 'https://upsrtc.up.gov.in', None, ('Quick Sarkari', 'https://quicksarkari.com/upsrtc-driver-recruitment/')),
 ('Uttar Pradesh', 'UPPCL: Assistant Engineer, Junior Engineer, Technician', 'No notice yet. Websites that give a number of posts are guessing.', 'ITI, diploma or degree', 'https://www.uppcl.org', None, ('Testbook', 'https://testbook.com/uppcl-assistant-engineer')),
 ('Karnataka', 'KPTCL: Assistant Engineer, Junior Engineer, Junior Assistant', 'A notice is expected but had not been released in the reports we read.', 'Class 12, diploma or degree', 'https://kptcl.karnataka.gov.in', ('/kpsc-kas/', 'Karnataka general knowledge'), ('Karnataka Educareers', 'https://karnatakaeducareers.in/kptcl-recruitment-2026-ae-je-junior-assistant-notification-vacancy-details-apply-online/')),
 ('Madhya Pradesh', 'MP power distribution company (MPPKVVCL): 4,009 posts', 'Notice of December 2025. Websites give different exam dates, so check the company website for the present status.', 'ITI, diploma or degree', 'https://www.mpwz.co.in', ('/mp-police-constable/', 'Madhya Pradesh general knowledge'), ('Testbook', 'https://testbook.com/news/mppkvcl-recruitment-2026/')),
 ('West Bengal', 'WBSEDCL: security posts', '37 posts through walk-in interviews on 15 and 16 December 2026.', 'As in the notice', 'https://www.wbsedcl.in', None, ('FreeJobAlert', 'https://www.freejobalert.com/articles/wbsedcl-recruitment-2026-security-supervisor-security-officer-3086747')),
]
WHATSNEW = 'State power companies: Chhattisgarh, RVUNL, PSPCL, WBSETCL and MAHATRANSCO pages with practice and model papers'
