"""RBI, NABARD, SEBI and LIC officer/assistant exams plus JAIIB and CAIIB (December 2026 content release).

Everything for these exams lives here so build.py only needs a few small hooks:
  apply_early(globals())  right after build.py imports entrance_data
  FIND                    added to the eligibility finder list
  apply_books(globals())  after WEBBOOKS / WEB_PARTS are defined
  MOCKS                   added to the mock list
New questions: mock pools in tools/mocks/{rbia,rbiam,rbigb,rbigb2,licaao,licaaom,nab}_*.txt and
practice pools in tools/finance/finp_*.txt (same Q/ANS/EXP/REF format). Notes: tools/books/th/fin_*.md,
jaiib_p*.md, caiib_p*.md. Reused practice questions are copied from the IBPS and SBI sets (see REUSE).
Exam facts come from the exam bodies' own sites where they could be read (checked 20 December 2026);
where an official page would not load, the guide says "reported by" and names the source.
"""
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
CHECKED_ON = '2026-12-20'

# code: (slug, short name)
JOBS = {
    'RBIA': ('rbi-assistant', 'RBI Assistant'),
    'RBIGB': ('rbi-grade-b', 'RBI Grade B'),
    'NABARD': ('nabard-grade-a', 'NABARD Grade A'),
    'SEBIA': ('sebi-grade-a', 'SEBI Grade A'),
    'LICAAO': ('lic-aao', 'LIC AAO'),
}
CERTS = ['JAIIB', 'CAIIB']

RBI_A_AD = 'https://www.rbi.org.in/scripts/bs_viewcontent.aspx?Id=4912'
RBI_A_LPT = 'https://rbi.org.in/scripts/Bs_viewcontent.aspx?Id=5264'
RBI_B_AD = 'https://www.rbi.org.in/scripts/bs_viewcontent.aspx?Id=4997'
RBI_B_RES = 'https://rbi.org.in/Scripts/bs_viewcontent.aspx?Id=5190'
SEBI_AD = 'https://www.sebi.gov.in/sebi_data/careerfiles/oct-2025/1761782417659.pdf'
SEBI_P2 = 'https://www.sebi.gov.in/sebi_data/careerfiles/feb-2026/1770879184074.pdf'
LIC_PAGE = 'https://www.licindia.in/recruitment-of-aao-generalists/-specialists/-assistant-engineers-2025'
LIC_AD = 'https://www.licindia.in/documents/d/guest/aao-generalist-notification-2025-final'
IIBF_JAIIB = 'https://www.iibf.org.in/jaiib-junior-associate-IIBF'
IIBF_JAIIB_RULES = 'https://www.iibf.org.in/documents/RulesSyllabus/2026/FlagshipCourses/21%20-%20JAIIB-Final_Exam_24.07.25_Final_23.02.2026.pdf'
IIBF_CAIIB_RULES = 'https://www.iibf.org.in/documents/RulesSyllabus/2026/FlagshipCourses/60%20-%20CAIIB_24.07.25_Change_Final%20Website_23.02.2026.PDF'
IIBF_HOME = 'https://www.iibf.org.in/'
CAREERS360_RBIB = 'https://competition.careers360.com/articles/rbi-officer-grade-b-syllabus-exam-pattern'
OLIVE_NABARD = 'https://www.oliveboard.in/blog/nabard-grade-a-notification-2025'
INDIATV_NABARD = 'https://www.indiatvnews.com/jobs/news/nabard-grade-a-recruitment-notification-2025-out-at-nabard-org-check-eligibility-selection-process-2025-11-04-1015751'
ADDA_NABARD = 'https://www.adda247.com/exams/bank/nabard-grade-a-result-2025/'

GUIDE = {
    'RBIA': dict(
        name='RBI Assistant', full='Reserve Bank of India – Recruitment for the Post of Assistant',
        body='Reserve Bank of India (RBI Services Board)', site='rbi.org.in (Opportunities@RBI)', freq='Not every year: the 2025 panel was notified in February 2026',
        q='grad', age=[20, 28],
        ageNote='20 to 28 years as on 1 February 2026 in the Panel Year 2025 advertisement (born 2 February 1998 to 1 February 2006). Check the next advertisement for its own reference date.',
        vac='650 in Panel Year 2025 (including backlog), spread over RBI offices',
        about='The RBI recruits Assistants for its regional offices across India through an online prelims, an online mains and a test of the local language. It is a clerical post in the central bank, with a higher starting pay than most bank clerk jobs.',
        who='Graduates who want a clerical job in the central bank rather than a commercial bank, and who read, write and speak the official language of the state they apply in.',
        qual='A bachelor’s degree in any discipline with at least 50% marks in aggregate (pass class for SC, ST and PwBD), and knowledge of word processing on a PC. You must apply for one office and be proficient in its state language.',
        posts=[['Assistant', 'RBI regional offices', 'RBI scale ₹29,000–78,640', '₹29,000']],
        role=['Front-office and back-office work at an RBI office: currency management, banking for the government and banks, public grievances and record keeping.',
              'Data entry and processing on the RBI’s computer systems.'],
        career=[['Assistant', 'Starting post'], ['Officer posts', 'Through the RBI’s internal promotion process']],
        careerNote='RBI staff can move to officer posts through the Bank’s own promotion process. The rules are set by the RBI and are not part of this recruitment.',
        select=['Preliminary exam (online): English 30, Numerical Ability 35, Reasoning 35 questions; 100 marks in 60 minutes, 20 minutes per section',
                'Main exam (online): Reasoning, English, Numerical Ability, General Awareness and Computer Knowledge, 40 questions each; 200 marks in 135 minutes',
                'Language Proficiency Test (qualifying) in the state’s official or local language',
                'Medical fitness and document verification'],
        relax='SC/ST 5 years, OBC 3 years, PwBD 10 to 15 years depending on category; other relaxations as listed in the advertisement.',
        src=[['RBI: Recruitment for the Post of Assistant – Panel Year 2025 (advertisement, 16 February 2026)', RBI_A_AD],
             ['RBI: Panel Year 2025 roll numbers shortlisted for the Language Proficiency Test', RBI_A_LPT]],
    ),
    'RBIGB': dict(
        name='RBI Grade B', full='Reserve Bank of India – Officers in Grade ‘B’ (Direct Recruit) – General, DEPR and DSIM',
        body='Reserve Bank of India (RBI Services Board)', site='rbi.org.in (Opportunities@RBI)', freq='About once a year (Panel Year 2026 advertised on 29 April 2026)',
        q='grad', age=[21, 30],
        ageNote='21 to under 30 as on 1 April 2026 in the Panel Year 2026 advertisement (born 2 April 1996 to 1 April 2005). Candidates with an M.Phil or Ph.D. get a few more years, as the advertisement explains.',
        vac='60 in Panel Year 2026: General 40, DEPR 10, DSIM 10',
        about='The RBI’s main officer recruitment. Grade B officers work in policy, regulation, supervision and research departments of the central bank. The General cadre has an online Phase I, an online Phase II of three papers, and an interview.',
        who='Graduates with strong marks who want an officer career in the central bank, and who enjoy economics, finance and current affairs.',
        qual='General: graduation with at least 60% (50% for SC/ST/PwBD) or post-graduation with at least 55% (pass marks for SC/ST/PwBD). DEPR needs a master’s in Economics or Finance; DSIM a master’s in Statistics, Mathematics or a related subject, or a four-year bachelor’s with 60%.',
        posts=[['Officer in Grade B (General)', 'RBI departments and offices', 'RBI officer scale', '₹78,450'],
               ['Officer in Grade B (DEPR)', 'Department of Economic and Policy Research', 'RBI officer scale', '₹78,450'],
               ['Officer in Grade B (DSIM)', 'Department of Statistics and Information Management', 'RBI officer scale', '₹78,450']],
        role=['Regulation and supervision of banks and NBFCs, monetary policy support, foreign exchange, currency management and payment systems.',
              'Research and statistics work in DEPR and DSIM.'],
        career=[['Grade B officer (Manager)', 'Starting post'], ['Grade C, D and above', 'Promotion through the RBI’s officer grades']],
        careerNote='Initial gross pay was about ₹1,54,936 a month without house rent allowance in the Panel Year 2026 advertisement.',
        select=['Phase I (online, objective): General Awareness, English, Quantitative Aptitude and Reasoning; 200 marks',
                'Phase II (online): Paper I Economic and Social Issues, Paper II English (writing skills), Paper III Finance and Management',
                'Interview',
                'Final merit on Phase II and interview marks'],
        relax='SC/ST up to 5 years, OBC up to 3 years, PwBD and others as listed in the advertisement.',
        src=[['RBI: Officers in Grade B (DR) General, DEPR and DSIM – Panel Year 2026 (advertisement)', RBI_B_AD],
             ['RBI: final result, Grade B (DR) General – Panel Year 2026', RBI_B_RES],
             ['Careers360 (reported): RBI Grade B exam pattern, used because the RBI’s scheme appendix would not open for us', CAREERS360_RBIB]],
    ),
    'NABARD': dict(
        name='NABARD Grade A', full='National Bank for Agriculture and Rural Development – Assistant Manager (Grade A)',
        body='National Bank for Agriculture and Rural Development (NABARD)', site='nabard.org', freq='About once a year',
        q='grad', age=[21, 30],
        ageNote='21 to 30 in the 2024 cycle, as reported by Oliveboard. We could not open NABARD’s own website to confirm the latest notice, so check the age limit and its reference date on nabard.org.',
        vac='Not confirmed from NABARD’s site. The 2025 cycle (registration 8 to 30 November 2025) was reported by India TV News; check nabard.org for the number of posts.',
        about='NABARD, the apex development bank for agriculture and rural India, recruits Assistant Managers in Grade A for rural development banking (generalist) and specialist streams. Selection is in two phases and an interview.',
        who='Graduates who want an officer job in rural and agricultural finance, and who can study agriculture, rural development and economics in depth.',
        qual='Reported for the generalist stream: graduation with 60% (55% for SC/ST/PwBD) or post-graduation with 55% (50% for SC/ST/PwBD), or CA/CS/ICWA or Ph.D. Specialist streams need their own degrees. Confirm in NABARD’s notice.',
        posts=[['Assistant Manager (Grade A), Rural Development Banking Services', 'NABARD offices', 'NABARD officer scale', 'See notification']],
        role=['Appraising and monitoring rural and agricultural projects, refinance to banks, and development schemes such as watershed and self-help group programmes.'],
        career=[['Assistant Manager (Grade A)', 'Starting post'], ['Manager (Grade B) and above', 'Promotion']],
        careerNote='Pay and promotion follow NABARD’s officer scales. We have not printed a pay figure because we could not check it on NABARD’s site.',
        select=['Phase I (online, objective; reported): Reasoning, English, Computer Knowledge, Quantitative Aptitude, Decision Making, General Awareness, Economic and Social Issues and Agriculture and Rural Development; 200 marks',
                'Phase II (reported): Paper I General English (descriptive) and Paper II on economic and social issues and agriculture and rural development (objective and descriptive)',
                'Interview'],
        relax='As in NABARD’s notification (SC/ST 5 years, OBC 3 years and PwBD 10 years were reported for the 2024 cycle).',
        src=[['NABARD (official website; it would not open from our checking computer on 20 December 2026)', 'https://www.nabard.org'],
             ['Oliveboard (reported): NABARD Grade A pattern and eligibility (2024 cycle)', OLIVE_NABARD],
             ['India TV News (reported): NABARD Grade A 2025 registration dates', INDIATV_NABARD],
             ['Adda247 (reported): NABARD Grade A 2025-26 final result on 6 May 2026', ADDA_NABARD]],
    ),
    'SEBIA': dict(
        name='SEBI Grade A', full='Securities and Exchange Board of India – Officer Grade A (Assistant Manager), General Stream',
        body='Securities and Exchange Board of India (SEBI)', site='sebi.gov.in (Careers)', freq='About once a year (2025 recruitment advertised in October 2025)',
        q='grad', qlabel='Postgraduate, law, engineering or CA/CS/CMA/CFA', age=[None, 30],
        ageNote='Not more than 30 years as on 30 September 2025 (born on or after 1 October 1995) in the 2025 advertisement.',
        vac='56 in the General stream in 2025 (other streams: Legal, IT, Research, Official Language and Engineering)',
        about='SEBI, the securities market regulator, recruits Assistant Managers in Grade A through two online phases and an interview. The General stream tests commerce, accountancy, management, finance, costing, the Companies Act and economics.',
        who='Postgraduates, law and engineering graduates and professionals (CA, CS, cost accountants, CFA) who want to work as a market regulator.',
        qual='General stream: a master’s degree or a two-year post-graduate diploma in any discipline, or a bachelor’s degree in law or engineering, or CA, CFA, CS or Cost Accountant.',
        posts=[['Officer Grade A (Assistant Manager), General', 'SEBI offices', 'SEBI scale ₹62,500–1,26,100', '₹62,500']],
        role=['Supervision of market intermediaries, investigation and enforcement, policy work on securities markets, and investor protection.'],
        career=[['Assistant Manager (Grade A)', 'Starting post'], ['Manager (Grade B) and above', 'Promotion']],
        careerNote='The 2025 advertisement put gross pay at Mumbai at about ₹1,84,000 a month without accommodation.',
        select=['Phase I (online screening): Paper 1 General Awareness, English, Quantitative Aptitude and Reasoning (100 marks, 60 minutes); Paper 2 commerce, accountancy, management, finance, costing, Companies Act and economics (100 marks, 40 minutes)',
                'Phase II (online): Paper 1 English descriptive (100 marks, 60 minutes, one-third weight) and Paper 2 objective on the Phase I Paper 2 subjects (100 marks, 90 minutes, two-thirds weight)',
                'Interview (final merit: Phase II 85%, interview 15%)'],
        relax='SC/ST 5 years, OBC (non-creamy layer) 3 years, and others as listed in the advertisement.',
        src=[['SEBI: Recruitment of Officer Grade A (Assistant Manager) 2025, advertisement', SEBI_AD],
             ['SEBI: information handout for the 2025 Phase II exam', SEBI_P2]],
    ),
    'LICAAO': dict(
        name='LIC AAO', full='Life Insurance Corporation of India – Assistant Administrative Officer (Generalist)',
        body='Life Insurance Corporation of India (LIC)', site='licindia.in (Careers)', freq='Every one or two years (32nd batch notified in August 2025)',
        q='grad', age=[21, 30],
        ageNote='21 to 30 years as on 1 August 2025 in the 2025 notification (born 2 August 1995 to 1 August 2004).',
        vac='350 Generalist posts in 2025 (provisional)',
        about='LIC recruits Assistant Administrative Officers (Generalists) as officers in its offices across India through an online prelims, an online mains with a descriptive English paper, an interview and a medical test.',
        who='Graduates who want an officer job in India’s largest insurer, with a high starting pay.',
        qual='A bachelor’s degree in any discipline from a recognised university, with the result declared by the cut-off date in the notification.',
        posts=[['Assistant Administrative Officer (Generalist)', 'LIC offices', 'LIC scale ₹88,635–1,69,025', '₹88,635']],
        role=['Administration of LIC branch and divisional offices: policy servicing, claims, new business, accounts and staff work.'],
        career=[['Assistant Administrative Officer', 'Starting post'], ['Administrative Officer and above', 'Promotion']],
        careerNote='The 2025 notification put total emoluments at about ₹1,26,000 a month at the start of the scale in an ‘A’ class city.',
        select=['Preliminary exam (online): Reasoning 35, Quantitative Aptitude 35 and English 30 (qualifying) questions in 60 minutes; no negative marking',
                'Main exam (online): Reasoning 90 marks, General Knowledge and Current Affairs 60, Data Analysis and Interpretation 90, Insurance and Financial Market Awareness 60 (300 marks), plus a qualifying English descriptive paper (25 marks)',
                'Interview (60 marks)', 'Pre-recruitment medical examination'],
        relax='As in the LIC notification for SC, ST, OBC, PwBD, ex-servicemen and LIC employees.',
        src=[['LIC: AAO (Generalist) recruitment notification 2025', LIC_AD], ['LIC: AAO recruitment 2025 page (notices and results)', LIC_PAGE]],
    ),
}

SYL = {
    'RBIA': dict(name='RBI Assistant', level='Graduate (50%)', weight=None,
                 stages=[dict(name='Preliminary exam (online)', time='60 minutes (20 per section)', neg='−¼ of the marks of a wrong answer',
                              rows=[['English Language', 30, 30], ['Numerical Ability', 35, 35], ['Reasoning Ability', 35, 35]]),
                         dict(name='Main exam (online)', time='135 minutes (sectional)', neg='−¼ of the marks of a wrong answer',
                              rows=[['Test of Reasoning (30 min)', 40, 40], ['Test of English Language (30 min)', 40, 40], ['Test of Numerical Ability (30 min)', 40, 40],
                                    ['Test of General Awareness (25 min)', 40, 40], ['Test of Computer Knowledge (20 min)', 40, 40]]),
                         dict(name='Language Proficiency Test', time='—', neg='None', rows=[['Official or local language of the state (qualifying)', None, None]])],
                 wsrc='Section sizes and times from the RBI Panel Year 2025 advertisement. The RBI does not publish a topic-wise syllabus.',
                 note='Practice here covers all five mains subjects. General awareness questions lean towards banking, the RBI and the economy.'),
    'RBIGB': dict(name='RBI Grade B (General)', level='Graduate (60%) or postgraduate (55%)', weight=None,
                  stages=[dict(name='Phase I (online, objective) – as reported', time='120 minutes in all', neg='Check the advertisement',
                               rows=[['General Awareness', 80, 80], ['Reasoning', 60, 60], ['English Language', 30, 30], ['Quantitative Aptitude', 30, 30]]),
                          dict(name='Phase II (online) – as reported', time='Papers I and III: 30 + 90 minutes; Paper II: 90 minutes', neg='Check the advertisement',
                               rows=[['Paper I: Economic and Social Issues (50 objective + 50 descriptive)', None, 100], ['Paper II: English (writing skills, descriptive)', None, 100],
                                     ['Paper III: Finance and Management (50 objective + 50 descriptive)', None, 100]]),
                          dict(name='Interview – as reported', time='—', neg='None', rows=[['Interview', None, 75]])],
                  wsrc='Pattern as reported by Careers360. The RBI’s own scheme appendix (Appendix II of the advertisement) would not open for us on 20 December 2026; check it before the exam.',
                  note='Phase II objective parts have 30 questions for 50 marks each. Practise them with our Phase II objective test and the Economic and Social Issues and Finance and Management notes.'),
    'NABARD': dict(name='NABARD Grade A', level='Graduate (60%) or postgraduate (55%) – as reported', weight=None,
                   stages=[dict(name='Phase I (online, objective) – as reported', time='120 minutes in all', neg='Check NABARD’s notification',
                                rows=[['Test of Reasoning', 20, 20], ['English Language', 30, 30], ['Computer Knowledge', None, 20], ['Quantitative Aptitude', 20, 20],
                                      ['Decision Making', 10, 10], ['General Awareness', 20, 20], ['Economic and Social Issues (rural focus)', 40, 40], ['Agriculture and Rural Development (rural focus)', 40, 40]]),
                           dict(name='Phase II – as reported', time='90 + 30 + 90 minutes', neg='Check NABARD’s notification',
                                rows=[['Paper I: General English (descriptive)', 3, 100], ['Paper II: ESI and ARD (objective)', 30, 50], ['Paper II: ESI and ARD (descriptive)', None, 50]]),
                           dict(name='Interview', time='—', neg='None', rows=[['Interview', None, None]])],
                   wsrc='Pattern as reported by Oliveboard for the 2024 cycle. NABARD’s website would not open from our checking computer on 20 December 2026, so check the latest notice.',
                   note='Practice here covers the rural economy, agriculture and rural development, and the general sections of Phase I.'),
    'SEBIA': dict(name='SEBI Grade A (General)', level='Master’s, law, engineering or professional qualification', weight=None,
                  stages=[dict(name='Phase I (online screening)', time='Paper 1: 60 minutes; Paper 2: 40 minutes', neg='−¼ of the marks of a wrong answer',
                               rows=[['Paper 1: General Awareness, English, Quantitative Aptitude, Reasoning (cut-off 30%)', None, 100],
                                     ['Paper 2: Commerce, Accountancy, Management, Finance, Costing, Companies Act, Economics (cut-off 40%)', None, 100]]),
                          dict(name='Phase II (online)', time='Paper 1: 60 minutes; Paper 2: 90 minutes', neg='−¼ of the marks of a wrong answer (Paper 2)',
                               rows=[['Paper 1: English descriptive – essay, précis, comprehension (cut-off 30%, one-third weight)', 3, 100],
                                     ['Paper 2: Phase I Paper 2 subjects, objective (cut-off 40%, two-thirds weight)', 100, 100]]),
                          dict(name='Interview', time='—', neg='None', rows=[['Interview (15% of final merit)', None, None]])],
                  wsrc='From the SEBI 2025 advertisement and the Phase II information handout.',
                  note='Phase I marks are used only for shortlisting. Final merit is 85% Phase II and 15% interview.',
                  official={'Phase I and II Paper 2 (General stream)': ['Commerce and Accountancy', 'Management', 'Finance', 'Costing', 'Companies Act', 'Economics'],
                            'Phase I Paper 1 (all streams)': ['General Awareness (including the financial sector)', 'English Language', 'Quantitative Aptitude', 'Test of Reasoning']},
                  officialSrc=['SEBI: Officer Grade A 2025 advertisement', SEBI_AD]),
    'LICAAO': dict(name='LIC AAO (Generalist)', level='Graduate', weight=None,
                   stages=[dict(name='Preliminary exam (online)', time='60 minutes (20 per section)', neg='None',
                                rows=[['Reasoning Ability', 35, 35], ['Quantitative Aptitude', 35, 35], ['English Language (qualifying)', 30, 30]]),
                           dict(name='Main exam (online, objective)', time='About 2 hours', neg='None',
                                rows=[['Reasoning Ability (40 min)', 30, 90], ['General Knowledge and Current Affairs (20 min)', 30, 60],
                                      ['Data Analysis and Interpretation (40 min)', 30, 90], ['Insurance and Financial Market Awareness (20 min)', 30, 60]]),
                           dict(name='Main exam (descriptive)', time='30 minutes', neg='None',
                                rows=[['English Language: letter or email, report, situation analysis, précis (qualifying)', 2, 25]]),
                           dict(name='Interview', time='—', neg='None', rows=[['Interview', None, 60]])],
                   wsrc='From the LIC AAO (Generalist) 2025 notification. The notification lists the objective mains as 2 hours in its table and 2 hours 30 minutes in its guidelines.',
                   note='Prelims marks do not count in the final merit; mains and interview marks do. Every section has its own cut-off.'),
}

# Exam-specific topic chips on syllabus pages
EXTOP = {
    ('RBIA', 'General Awareness'): 'RBI and banking · Monetary policy · Payment systems · Government schemes · Economy · Current affairs',
    ('RBIGB', 'General Awareness'): 'RBI and financial regulators · Monetary and fiscal policy · Banking terms · Reports and indices · Economic and Social Issues · Finance and Management',
    ('NABARD', 'General Awareness'): 'Agriculture and rural development · Economic and social issues (rural focus) · NABARD and rural credit · Government schemes · Current affairs',
    ('SEBIA', 'Commerce & Accountancy'): 'Accounting · Ratio analysis · Costing · Companies Act, 2013 · SEBI and securities law · Economics · Finance and management',
    ('SEBIA', 'General Awareness'): 'Financial sector · Economy · Current affairs',
    ('LICAAO', 'General Awareness'): 'Insurance basics · Life insurance products · LIC and IRDAI · Financial markets · Pension and social security · Current affairs',
}
EXSUBJ = {'RBIA': ['Reasoning', 'English', 'Quantitative Aptitude', 'General Awareness', 'Computer'],
          'RBIGB': ['General Awareness', 'Reasoning', 'English', 'Quantitative Aptitude'],
          'NABARD': ['Reasoning', 'English', 'Computer', 'Quantitative Aptitude', 'General Awareness'],
          'SEBIA': ['General Awareness', 'English', 'Quantitative Aptitude', 'Reasoning', 'Commerce & Accountancy'],
          'LICAAO': ['Reasoning', 'Quantitative Aptitude', 'English', 'General Awareness']}

# Eligibility finder rows
FIND = [dict(code='RBIA', label='RBI Assistant', q='grad', min=20, max=28, desc='Graduate with 50%; you must know the language of the state you apply in.'),
        dict(code='RBIGB', label='RBI Grade B Officer (General)', q='grad', min=21, max=30, desc='Graduation with 60% or post-graduation with 55% (lower for SC/ST/PwBD).'),
        dict(code='NABARD', label='NABARD Grade A (Assistant Manager)', q='grad', min=21, max=30, desc='Reported: graduation with 60% or post-graduation with 55%. Check NABARD’s notice.'),
        dict(code='SEBIA', label='SEBI Grade A (Assistant Manager), General', q='grad', min=0, max=30, desc='Needs a master’s or two-year PG diploma, a law or engineering degree, or CA/CS/CMA/CFA.'),
        dict(code='LICAAO', label='LIC AAO (Generalist)', q='grad', min=21, max=30)]

# Career & Exam Finder routes (same fields as tools/finder_rules.py ROUTES)
_STD = {'obc': 3, 'sc': 5, 'pwd': 10}
ROUTES = [
    dict(code='RBIA', label='RBI Assistant', q='grad', min=20, max=28, rel=_STD, tags=['bank'], ok=True, fy=False, lang=True,
         on='1 February 2026', src=('RBI Assistant Panel Year 2025 advertisement', RBI_A_AD),
         note='You need at least 50% in your degree (pass class for SC, ST and PwBD) and must know the official language of the state you apply for; there is a language test.'),
    dict(code='RBIGB', label='RBI Grade B Officer (General)', q='grad', min=21, max=29, rel=_STD, tags=['bank'], ok='part', fy=False,
         on='1 April 2026', src=('RBI Grade B Panel Year 2026 advertisement', RBI_B_AD),
         note='You must be under 30. You need 60% in graduation or 55% in post-graduation (50% or pass marks for SC, ST and PwBD). PwBD relaxation was not checked by us.'),
    dict(code='NABARD', label='NABARD Grade A (Assistant Manager)', q='grad', min=21, max=30, rel=_STD, tags=['bank'], ok=False, fy=False,
         on='', src=('NABARD (official website)', 'https://www.nabard.org'),
         note='Reported, not checked on NABARD’s site: 60% in graduation or 55% in post-graduation (lower for SC, ST and PwBD).'),
    dict(code='SEBIA', label='SEBI Grade A (Assistant Manager), General', q='pg', min=0, max=30, rel=_STD, tags=['bank'], ok=True, fy=False,
         on='30 September 2025', src=('SEBI Officer Grade A 2025 advertisement', SEBI_AD),
         note='A master’s degree or two-year PG diploma in any subject. A law or engineering degree, or CA, CS, CMA or CFA, also qualifies.'),
    dict(code='LICAAO', label='LIC AAO (Generalist)', q='grad', min=21, max=30, rel=_STD, tags=['bank'], ok='part', fy=False,
         on='1 August 2025', src=('LIC AAO (Generalist) 2025 notification', LIC_AD),
         note='Any degree. Age relaxation follows LIC’s notification; we have not checked the relaxation years.'),
]

SEARCH = {'RBIA': 'rbi assistant reserve bank of india clerk lpt language proficiency',
          'RBIGB': 'rbi grade b officer reserve bank manager dr general depr dsim esi finance management',
          'NABARD': 'nabard grade a assistant manager rdbs rural development banking agriculture',
          'SEBIA': 'sebi grade a assistant manager securities exchange board general stream',
          'LICAAO': 'lic aao assistant administrative officer life insurance generalist',
          'JAIIB': 'jaiib iibf junior associate bank employees', 'CAIIB': 'caiib iibf certified associate bank employees'}

ENT = {
    'JAIIB': dict(
        level='pg', slug='jaiib', short='JAIIB', full='Junior Associate of the Indian Institute of Bankers',
        body='Indian Institute of Banking & Finance (IIBF)', site='iibf.org.in', site_url=IIBF_HOME,
        forwhat='A professional qualification for people already working in banks and financial institutions. Banks count it for increments and promotions under their own rules.',
        about='JAIIB is IIBF’s first-level banking qualification for bank staff. It has four objective papers of 100 marks each, taken online, and is held twice a year.',
        stream='For ordinary members of IIBF working in banking or finance, whose employer is an institutional member of IIBF',
        freq='Twice a year (May and November sittings in 2026)', mode='Online (computer-based), objective', cands='Bank staff across India',
        dates=[['May 2026 sitting', '3, 9, 10 and 17 May 2026', 'official'], ['November 2026 sitting', '1, 22, 28 and 29 November 2026', 'official'],
               ['Next sitting', 'Around May 2027, going by the twice-a-year pattern; IIBF has not announced dates yet', 'expected']],
        elig=[['Who can take it', 'Ordinary members of IIBF working in a bank or financial institution that is an institutional member of IIBF'],
              ['Education', '12th standard pass in any discipline, or equivalent (IIBF may admit some staff without it on their employer’s recommendation)'],
              ['Time limit', '5 attempts within 3 years of first registration, whichever ends first']],
        stages=[['Each of the four papers (online)', '2 hours per paper', 'No negative marking',
                 [['Paper 1: Indian Economy and Indian Financial System', 100, 100], ['Paper 2: Principles and Practices of Banking', 100, 100],
                  ['Paper 3: Accounting and Financial Management for Bankers', 100, 100], ['Paper 4: Retail Banking and Wealth Management', 100, 100]]]],
        pattern_note='About 100 objective questions for 100 marks per paper (the number of questions can vary). To pass: 50 out of 100 in each paper, or at least 45 in each paper with 50% in aggregate in a single attempt. Passed papers are carried forward within the time limit.',
        syl=[['Paper 1: Indian Economy and Indian Financial System', 'Indian economic architecture; economic concepts related to banking; Indian financial architecture; financial products and services.'],
             ['Paper 2: Principles and Practices of Banking', 'General banking operations; functions of banks; banking technology; ethics in banks and financial institutions.'],
             ['Paper 3: Accounting and Financial Management for Bankers', 'Accounting principles and processes; financial statements and core banking systems; financial management; taxation and fundamentals of costing.'],
             ['Paper 4: Retail Banking and Wealth Management', 'Retail banking; retail products and recovery; support services and marketing of banking services; wealth management.']],
        syl_note='This site has revision notes for every module of all four papers and 40 original practice questions per paper with worked answers. IIBF’s own courseware remains the main study material.',
        admit=[['After JAIIB', 'CAIIB, IIBF’s advanced qualification, is open to those who have passed JAIIB.']],
        seats='There are no seats or ranks: everyone who meets the pass marks clears JAIIB.',
        tips=['Paper 3 is the most numerical: practise annuity, depreciation, ratio and costing sums until they are quick.',
              'There is no negative marking, so answer every question.',
              'Credit for a passed paper lasts only within the attempt and time limit, so plan to clear all four in one or two sittings.'],
        faq=[['Is there negative marking in JAIIB?', 'No. IIBF’s rules say there is no negative marking.'],
             ['What are the JAIIB pass marks?', '50 out of 100 in each paper, or at least 45 in each paper with a 50% aggregate in one attempt.'],
             ['Can a student who is not working in a bank take JAIIB?', 'No. It is for IIBF members working in banks or financial institutions that are institutional members of IIBF.']],
        src=[['IIBF: JAIIB rules and syllabus 2026', IIBF_JAIIB_RULES], ['IIBF: JAIIB page (exam dates and registration)', IIBF_JAIIB]],
    ),
    'CAIIB': dict(
        level='pg', slug='caiib', short='CAIIB', full='Certified Associate of the Indian Institute of Bankers',
        body='Indian Institute of Banking & Finance (IIBF)', site='iibf.org.in', site_url=IIBF_HOME,
        forwhat='IIBF’s advanced professional qualification for bank staff who have passed JAIIB. Banks count it for increments and promotions under their own rules.',
        about='CAIIB has four compulsory papers and one elective, each of 100 marks, taken online. It is held twice a year; the December 2026 sitting was the latest on IIBF’s site when we checked.',
        stream='For IIBF members who have completed JAIIB (or Part 1 of the old Associate Examination)',
        freq='Twice a year', mode='Online (computer-based), objective with case-based and numerical questions', cands='Bank staff across India',
        dates=[['May/June 2026 sitting', 'Result declared (IIBF)', 'official'], ['December 2026 sitting', 'Admit letters issued from 29 November 2026; dates and venues on IIBF’s site', 'official'],
               ['Next sitting', 'Around mid-2027, going by the twice-a-year pattern; IIBF has not announced dates yet', 'expected']],
        elig=[['Who can take it', 'IIBF members who have passed JAIIB or Part 1 of the Associate Examination, with membership dues paid'],
              ['Time limit', '5 attempts within 3 years of registration, whichever ends first']],
        stages=[['Each paper (online)', '2 hours per paper', 'No negative marking',
                 [['Paper 1: Advanced Bank Management', 100, 100], ['Paper 2: Bank Financial Management', 100, 100],
                  ['Paper 3: Advanced Business and Financial Management', 100, 100], ['Paper 4: Banking Regulations and Business Laws', 100, 100],
                  ['Elective (one of: Rural Banking, HRM, IT and Digital Banking, Risk Management, Central Banking)', 100, 100]]]],
        pattern_note='100 objective questions for 100 marks per paper, including case-based questions and some numerical questions where you key in the answer. To pass: 50 in each paper, or at least 45 in each with a 50% aggregate in a single attempt.',
        syl=[['Paper 1: Advanced Bank Management', 'Statistics; human resource management; credit management; compliance and corporate governance.'],
             ['Paper 2: Bank Financial Management', 'International banking; risk management; treasury management; balance sheet management.'],
             ['Paper 3: Advanced Business and Financial Management', 'The management process; advanced financial management; valuation, mergers and acquisitions; emerging business solutions.'],
             ['Paper 4: Banking Regulations and Business Laws', 'Regulations and compliance; important Acts (PMLA, NI Act, FEMA, Payment and Settlement Systems Act, SARFAESI, IBC and others); commercial laws.'],
             ['Elective paper', 'One of Rural Banking, Human Resources Management, Information Technology and Digital Banking, Risk Management or Central Banking.']],
        syl_note='This site has revision notes for every module of the four compulsory papers and 40 original practice questions per paper with worked answers. Electives are not covered yet.',
        admit=[['After CAIIB', 'IIBF offers further certificate and diploma courses; banks give CAIIB-qualified staff benefits under their own rules.']],
        seats='There are no seats or ranks: everyone who meets the pass marks clears CAIIB.',
        tips=['Papers 1 and 2 have many numerical questions (statistics, forex, duration, capital adequacy): keep a formula sheet.',
              'Paper 4 is about Acts and their sections: revise the time limits and thresholds in each Act.',
              'There is no negative marking, so answer every question.'],
        faq=[['Who can write CAIIB?', 'IIBF members who have passed JAIIB (or Part 1 of the Associate Examination).'],
             ['Is there negative marking in CAIIB?', 'No. IIBF’s rules say there is no negative marking.'],
             ['How many papers are there in CAIIB?', 'Four compulsory papers and one elective, each of 100 marks.']],
        src=[['IIBF: CAIIB rules and syllabus 2026', IIBF_CAIIB_RULES], ['IIBF home page (exam notices)', IIBF_HOME]],
    ),
}

# Practice questions reused from the IBPS and SBI sets: (source exams, {subject: how many})
REUSE = {
    'RBIA': (['IBPSCL', 'SBICL', 'IBPSRRB'], {'Quantitative Aptitude': 40, 'Reasoning': 40, 'English': 40, 'General Awareness': 40, 'Computer': 20}),
    'RBIGB': (['IBPSPO', 'SBIPO'], {'Quantitative Aptitude': 30, 'Reasoning': 40, 'English': 25, 'General Awareness': 40}),
    'NABARD': (['IBPSPO', 'SBIPO', 'IBPSRRB'], {'Quantitative Aptitude': 25, 'Reasoning': 25, 'English': 25, 'General Awareness': 25, 'Computer': 15}),
    'SEBIA': (['IBPSPO', 'SBIPO'], {'Quantitative Aptitude': 25, 'Reasoning': 25, 'English': 25, 'General Awareness': 25}),
    'LICAAO': (['IBPSPO', 'SBIPO', 'IBPSCL'], {'Quantitative Aptitude': 40, 'Reasoning': 40, 'English': 30, 'General Awareness': 20}),
}
# New practice pools: pool -> (subject, [exams], section label)
NEWPRAC = {
    'finp_ins': ('General Awareness', ['LICAAO'], 'Insurance and Financial Market Awareness'),
    'finp_esi': ('General Awareness', ['RBIGB', 'NABARD', 'SEBIA'], 'Economic and Social Issues'),
    'finp_fm': ('Commerce & Accountancy', ['RBIGB', 'SEBIA'], 'Finance and Management'),
    'finp_ard': ('General Awareness', ['NABARD'], 'Agriculture and Rural Development'),
    'finp_comm': ('Commerce & Accountancy', ['SEBIA'], 'Commerce, Accountancy, Costing and Company Law'),
    'finp_jaiib1': ('General Awareness', ['JAIIB'], 'Paper 1: Indian Economy and Indian Financial System'),
    'finp_jaiib2': ('General Awareness', ['JAIIB'], 'Paper 2: Principles and Practices of Banking'),
    'finp_jaiib3': ('Commerce & Accountancy', ['JAIIB'], 'Paper 3: Accounting and Financial Management for Bankers'),
    'finp_jaiib4': ('General Awareness', ['JAIIB'], 'Paper 4: Retail Banking and Wealth Management'),
    'finp_caiib1': ('Commerce & Accountancy', ['CAIIB'], 'Paper 1: Advanced Bank Management'),
    'finp_caiib2': ('Commerce & Accountancy', ['CAIIB'], 'Paper 2: Bank Financial Management'),
    'finp_caiib3': ('Commerce & Accountancy', ['CAIIB'], 'Paper 3: Advanced Business and Financial Management'),
    'finp_caiib4': ('General Awareness', ['CAIIB'], 'Paper 4: Banking Regulations and Business Laws'),
}
CERT_SUBJ = {'JAIIB': ['General Awareness', 'Commerce & Accountancy'], 'CAIIB': ['Commerce & Accountancy', 'General Awareness']}


def _parse(path):
    txt = open(path, encoding='utf-8').read().replace('\r', '')
    out = []
    for b in [b.strip() for b in re.split(r'\n\s*\n', txt) if b.strip()]:
        if b.startswith('#'):
            continue
        assert b.startswith('Q:'), (path, b[:60])
        q = {'q': [], 'o': [], 'a': None, 'e': '', 'r': ''}
        mode = 'q'
        for ln in b.split('\n'):
            m = re.match(r'^(Q:|[A-E]\)|ANS:|EXP:|REF:)\s?(.*)$', ln)
            if m:
                tag, rest = m.groups()
                if tag == 'Q:': q['q'].append(rest); mode = 'q'
                elif tag.endswith(')'): q['o'].append(rest); mode = 'o'
                elif tag == 'ANS:': q['a'] = 'ABCDE'.index(rest.strip()); mode = 'x'
                elif tag == 'EXP:': q['e'] = rest; mode = 'e'
                elif tag == 'REF:': q['r'] = rest.strip(); mode = 'x'
            elif mode == 'q': q['q'].append(ln)
            elif mode == 'o': q['o'][-1] += ' ' + ln.strip()
            elif mode == 'e': q['e'] += ' ' + ln.strip()
        out.append(q)
    return out


def _topic(ref):
    """Short topic label for a practice question from its notes heading."""
    t = re.sub(r'^(JAIIB|CAIIB) Paper \d Module [A-D]: ', '', ref)
    return t


COUNTS = {}  # code -> {'new': n, 'reused': n}


def questions(Q):
    """New practice questions from tools/finance plus reused bank questions, as data.json-style dicts."""
    out = []
    for pool, (subj, exams, sec) in NEWPRAC.items():
        qs = _parse(os.path.join(HERE, 'finance', pool + '.txt'))
        for k in exams:
            for i, q in enumerate(qs, 1):
                out.append(dict(id=f'F{k}-{pool[5:]}-{i:02d}', s=subj, t=_topic(q['r']), ex=[k], l='M', q='\n'.join(q['q']).strip(),
                                o=q['o'], a=q['a'], m=q['e'], x=k, sec=sec))
            COUNTS.setdefault(k, {'new': 0, 'reused': 0})['new'] += len(qs)
    for k, (src, want) in REUSE.items():
        seen = set()
        for subj, n in want.items():
            got = 0
            for q in Q:
                if got >= n:
                    break
                if q.get('x') not in src or q['s'] != subj or q.get('set') or '\n\n' in q['q']:
                    continue
                key = q['q'].strip().lower()
                if key in seen:
                    continue
                seen.add(key)
                c = {f: v for f, v in q.items() if f not in ('sec',)}
                c.update(id=f'R{k}-{q["id"]}', ex=[k], x=k)
                if subj == 'General Awareness':
                    c['sec'] = 'General and Banking Awareness'
                out.append(c)
                got += 1
            COUNTS.setdefault(k, {'new': 0, 'reused': 0})['reused'] += got
    return out


def apply_early(g):
    """Add the job exams and the two IIBF exams to build.py's tables (called right after entrance_data is imported)."""
    for k, (slug, short) in JOBS.items():
        g['ORDER'].append(k)
        g['SLUG'][k], g['SHORT'][k], g['BODY'][k] = slug, short, 'Banking'
        g['EXSUBJ'][k] = list(EXSUBJ[k])
        g['G'][k] = GUIDE[k]
        g['S'][k] = SYL[k]
        if k in OFFICIAL:
            g['S'][k]['official'], g['S'][k]['officialSrc'] = OFFICIAL[k][0], OFFICIAL[k][1]
    g['EXTOP'].update(EXTOP)
    for k in CERTS:
        g['ENT'][k] = ENT[k]
        g['PG_ORDER'].append(k)
        g['EXSUBJ'][k] = list(CERT_SUBJ[k])
        g['S'][k] = {'official': OFFICIAL[k][0], 'officialSrc': OFFICIAL[k][1]}
    g['Q'].extend(questions(g['Q']))



# Official syllabus points (as the exam body lists them) and the notes headings that cover each one
RSN = ['How to Solve Any Puzzle: The Five-Step Method', 'Linear Seating Arrangement', 'Circular, Square and Rectangular Seating', 'Floor and Flat Puzzles',
       'Inequality: Direct and Coded', 'Syllogism: Venn Method, "Only a Few" and Possibilities', 'Coding–Decoding: New Pattern', 'Blood Relations: Direct and Coded']
QNT = ['Simplification and Approximation: Bank Speed Methods', 'Number Series: Missing and Wrong Number', 'Quadratic Equations and Quantity Comparison',
       'Data Interpretation: Tables and Bar Graphs', 'Arithmetic Data Interpretation and Bank-Level Word Problems']
ENG = ['Reading Comprehension for Bank Exams', 'Cloze Test and Fillers', 'Error Spotting and Phrase Replacement', 'Para Jumbles and Sentence Rearrangement',
       'Vocabulary: Word Usage, Word Swap and Column Matching']
GAB = ['Indian Banking: History and Structure', 'The Reserve Bank of India: Functions and Monetary Policy', 'Banking Terms and Concepts', 'Payment Systems and Digital Banking',
       'Financial Inclusion and Government Schemes', 'Budget, Economic Survey and Key Economic Terms', 'Current Affairs Digest: December 2026']
CMP = ['Computer Aptitude for Bank Exams', 'Computer Organisation', 'Software and Operating Systems', 'Internet and Email', 'Networking and Cyber Security']
_H = {}
for _f in ('fin_ins', 'fin_esi', 'fin_fm', 'fin_ard', 'fin_comm', 'jaiib_p1', 'jaiib_p2', 'jaiib_p3', 'jaiib_p4', 'caiib_p1', 'caiib_p2', 'caiib_p3', 'caiib_p4'):
    _H[_f] = [l[3:].strip() for l in open(os.path.join(HERE, 'books', 'th', _f + '.md'), encoding='utf-8') if l.startswith('## ')]
OFFICIAL = {
    'RBIA': ({'Main exam tests (RBI advertisement)': ['Test of Reasoning', 'Test of English Language', 'Test of Numerical Ability', 'Test of General Awareness', 'Test of Computer Knowledge']},
             ['RBI: Assistant Panel Year 2025 advertisement (test names; no topic list is published)', RBI_A_AD],
             {'Test of Reasoning': RSN, 'Test of English Language': ENG, 'Test of Numerical Ability': QNT, 'Test of General Awareness': GAB, 'Test of Computer Knowledge': CMP}),
    'RBIGB': ({'Phase I and Phase II subjects (as reported)': ['General Awareness', 'Reasoning', 'English Language', 'Quantitative Aptitude', 'Economic and Social Issues', 'Finance and Management']},
              ['Careers360 (reported): RBI Grade B pattern', CAREERS360_RBIB],
              {'General Awareness': GAB, 'Reasoning': RSN, 'English Language': ENG, 'Quantitative Aptitude': QNT, 'Economic and Social Issues': _H['fin_esi'], 'Finance and Management': _H['fin_fm']}),
    'NABARD': ({'Phase I sections (as reported)': ['Test of Reasoning', 'English Language', 'Computer Knowledge', 'Quantitative Aptitude', 'Decision Making', 'General Awareness',
                                                   'Economic and Social Issues (rural focus)', 'Agriculture and Rural Development (rural focus)']},
               ['Oliveboard (reported): NABARD Grade A pattern', OLIVE_NABARD],
               {'Test of Reasoning': RSN[:6], 'English Language': ENG, 'Computer Knowledge': CMP, 'Quantitative Aptitude': QNT, 'Decision Making': ['Critical and Analytical Reasoning'],
                'General Awareness': GAB, 'Economic and Social Issues (rural focus)': _H['fin_esi'], 'Agriculture and Rural Development (rural focus)': _H['fin_ard']}),
    'LICAAO': ({'Main exam (LIC notification)': ['Reasoning Ability', 'General Knowledge and Current Affairs', 'Data Analysis and Interpretation', 'Insurance and Financial Market Awareness',
                                                 'English Language (descriptive)']},
               ['LIC: AAO (Generalist) 2025 notification', LIC_AD],
               {'Reasoning Ability': RSN, 'General Knowledge and Current Affairs': ['Static GK and Bank Taglines', 'Current Affairs Digest: December 2026', 'Current Affairs Digest: November 2026'],
                'Data Analysis and Interpretation': ['Data Interpretation: Tables and Bar Graphs', 'Data Interpretation: Line Graphs, Pie Charts and Mixed Graphs', 'Data Sufficiency in Quantitative Aptitude'],
                'Insurance and Financial Market Awareness': _H['fin_ins'], 'English Language (descriptive)': ['Descriptive Writing for Bank PO']}),
    'JAIIB': ({'Paper 1: Indian Economy and Indian Financial System': ['Module A: Indian Economic Architecture', 'Module B: Economic Concepts Related to Banking', 'Module C: Indian Financial Architecture', 'Module D: Financial Products and Services'],
               'Paper 2: Principles and Practices of Banking': ['Module A: General Banking Operations', 'Module B: Functions of Banks', 'Module C: Banking Technology', 'Module D: Ethics in Banks and Financial Institutions'],
               'Paper 3: Accounting and Financial Management for Bankers': ['Module A: Accounting Principles and Processes', 'Module B: Financial Statements and Core Banking Systems', 'Module C: Financial Management', 'Module D: Taxation and Fundamentals of Costing'],
               'Paper 4: Retail Banking and Wealth Management': ['Module A: Retail Banking', 'Module B: Retail Products and Recovery', 'Module C: Support Services – Marketing of Banking Services/Products', 'Module D: Wealth Management']},
              ['IIBF: JAIIB rules and syllabus 2026', IIBF_JAIIB_RULES], None),
    'CAIIB': ({'Paper 1: Advanced Bank Management': ['Module A: Statistics', 'Module B: Human Resource Management', 'Module C: Credit Management', 'Module D: Compliance and Corporate Governance'],
               'Paper 2: Bank Financial Management': ['Module A: International Banking', 'Module B: Risk Management', 'Module C: Treasury Management', 'Module D: Balance Sheet Management'],
               'Paper 3: Advanced Business and Financial Management': ['Module A: The Management Process', 'Module B: Advanced Financial Management', 'Module C: Valuation, Mergers and Acquisitions', 'Module D: Emerging Business Solutions'],
               'Paper 4: Banking Regulations and Business Laws': ['Module A: Regulations and Compliance', 'Module B: Important Acts (Part A)', 'Module C: Important Acts (Part B)', 'Module D: Commercial and Other Laws']},
              ['IIBF: CAIIB rules and syllabus 2026', IIBF_CAIIB_RULES], None),
}
for _k, _f in (('JAIIB', 'jaiib_p'), ('CAIIB', 'caiib_p')):
    _cov = {}
    for _n, (_paper, _items) in enumerate(OFFICIAL[_k][0].items(), 1):
        for _it, _h in zip(_items, _H[f'{_f}{_n}']):
            _cov[_it] = [_h]
    OFFICIAL[_k] = OFFICIAL[_k][:2] + (_cov,)
SEBI_COVER = {'Commerce and Accountancy': _H['fin_comm'][:2], 'Management': _H['fin_fm'][4:7], 'Finance': _H['fin_fm'][:4], 'Costing': [_H['fin_comm'][2]],
              'Companies Act': _H['fin_comm'][3:5], 'Economics': [_H['fin_comm'][5]] + _H['fin_esi'][:3],
              'General Awareness (including the financial sector)': GAB, 'English Language': ENG, 'Quantitative Aptitude': QNT, 'Test of Reasoning': RSN}
WEB_COVER = {k: v[2] for k, v in OFFICIAL.items()}
WEB_COVER['SEBIA'] = SEBI_COVER


# ------------------------------------------------------------------ study material
READER = [
    ('insurance-and-financial-market-awareness', 'Insurance and Financial Market Awareness for LIC Exams', 'Bank Exams', ['fin_ins']),
    ('economic-and-social-issues', 'Economic and Social Issues for RBI Grade B, NABARD and SEBI', 'Bank Exams', ['fin_esi']),
    ('finance-and-management', 'Finance and Management for RBI Grade B and SEBI Grade A', 'Bank Exams', ['fin_fm']),
    ('agriculture-and-rural-development', 'Agriculture and Rural Development for NABARD Grade A', 'Bank Exams', ['fin_ard']),
    ('commerce-accountancy-costing-company-law', 'Commerce, Accountancy, Costing and Company Law for SEBI Grade A', 'Bank Exams', ['fin_comm']),
    ('jaiib-paper-1-indian-economy-financial-system', 'JAIIB Paper 1: Indian Economy and Indian Financial System', 'Bank Exams', ['jaiib_p1']),
    ('jaiib-paper-2-principles-practices-of-banking', 'JAIIB Paper 2: Principles and Practices of Banking', 'Bank Exams', ['jaiib_p2']),
    ('jaiib-paper-3-accounting-financial-management', 'JAIIB Paper 3: Accounting and Financial Management for Bankers', 'Bank Exams', ['jaiib_p3']),
    ('jaiib-paper-4-retail-banking-wealth-management', 'JAIIB Paper 4: Retail Banking and Wealth Management', 'Bank Exams', ['jaiib_p4']),
    ('caiib-paper-1-advanced-bank-management', 'CAIIB Paper 1: Advanced Bank Management', 'Bank Exams', ['caiib_p1']),
    ('caiib-paper-2-bank-financial-management', 'CAIIB Paper 2: Bank Financial Management', 'Bank Exams', ['caiib_p2']),
    ('caiib-paper-3-advanced-business-financial-management', 'CAIIB Paper 3: Advanced Business and Financial Management', 'Bank Exams', ['caiib_p3']),
    ('caiib-paper-4-banking-regulations-business-laws', 'CAIIB Paper 4: Banking Regulations and Business Laws', 'Bank Exams', ['caiib_p4']),
]
WEBBOOKS = [('rbi-nabard-sebi-lic', 'RBI, NABARD, SEBI and LIC Exams: Assistant and Officer', ['RBIA', 'RBIGB', 'NABARD', 'SEBIA', 'LICAAO'], None),
            ('jaiib-caiib', 'JAIIB and CAIIB (IIBF)', ['JAIIB', 'CAIIB'], None)]
WEB_PARTS = {
    'rbi-nabard-sebi-lic': [('Part 1: Reasoning Ability', ['bank_rsn1', 'bank_rsn2']),
                            ('Part 2: Quantitative Aptitude and Data Interpretation', ['bank_qnt', 'maths_a', 'maths_b']),
                            ('Part 3: English Language', ['bank_eng', 'english']),
                            ('Part 4: Banking, the RBI and Financial Awareness', ['bank_ga1', 'bank_ga2']),
                            ('Part 5: Insurance and Financial Market Awareness (LIC)', ['fin_ins']),
                            ('Part 6: Economic and Social Issues (RBI Grade B, NABARD, SEBI)', ['fin_esi']),
                            ('Part 7: Finance and Management (RBI Grade B, SEBI)', ['fin_fm']),
                            ('Part 8: Agriculture and Rural Development (NABARD)', ['fin_ard']),
                            ('Part 9: Commerce, Accountancy, Costing and Company Law (SEBI)', ['fin_comm']),
                            ('Part 10: Computer Knowledge, Static GK and Interview', ['computer', 'bank_misc'])],
    'jaiib-caiib': [('JAIIB Paper 1: Indian Economy and Indian Financial System', ['jaiib_p1']),
                    ('JAIIB Paper 2: Principles and Practices of Banking', ['jaiib_p2']),
                    ('JAIIB Paper 3: Accounting and Financial Management for Bankers', ['jaiib_p3']),
                    ('JAIIB Paper 4: Retail Banking and Wealth Management', ['jaiib_p4']),
                    ('CAIIB Paper 1: Advanced Bank Management', ['caiib_p1']),
                    ('CAIIB Paper 2: Bank Financial Management', ['caiib_p2']),
                    ('CAIIB Paper 3: Advanced Business and Financial Management', ['caiib_p3']),
                    ('CAIIB Paper 4: Banking Regulations and Business Laws', ['caiib_p4'])],
}
WEBBOOK_OF = {'RBIA': 'rbi-nabard-sebi-lic', 'RBIGB': 'rbi-nabard-sebi-lic', 'NABARD': 'rbi-nabard-sebi-lic', 'SEBIA': 'rbi-nabard-sebi-lic',
              'LICAAO': 'rbi-nabard-sebi-lic', 'JAIIB': 'jaiib-caiib', 'CAIIB': 'jaiib-caiib'}
WEB_SCOPE = {'rbi-nabard-sebi-lic': 'RBI Assistant, RBI Grade B, NABARD Grade A, SEBI Grade A and LIC AAO',
             'jaiib-caiib': 'JAIIB (all four papers) and CAIIB (the four compulsory papers)'}


def apply_books(g):
    g['WEBBOOKS'].extend(WEBBOOKS)
    g['WEB_PARTS'].update(WEB_PARTS)
    g['WEBBOOK_OF'].update(WEBBOOK_OF)
    g['BOOKS'].update({k: f'/study-material/{v}/' for k, v in WEBBOOK_OF.items()})
    g['WEB_SCOPE'].update(WEB_SCOPE)
    g['READER'].extend(READER)
    g['WEB_COVER'].update(WEB_COVER)
    g['CHECKED'].update({k: CHECKED_ON for k in list(JOBS) + CERTS})


# ------------------------------------------------------------------ mock tests
_RBIA_P = ('As in the RBI Assistant prelims (Panel Year 2025 advertisement): 100 questions for 100 marks in 60 minutes, with a separate 20-minute timer for English (30), '
           'Numerical Ability (35) and Reasoning (35). A quarter of a mark is deducted for each wrong answer. All questions are new and original.')
_RBIA_M = ('As in the RBI Assistant mains (Panel Year 2025 advertisement): 200 questions for 200 marks in 135 minutes, in five separately timed tests: Reasoning 30 minutes, '
           'English 30, Numerical Ability 30, General Awareness 25 and Computer Knowledge 20. A quarter of a mark is deducted for each wrong answer. '
           'The General Awareness and Computer Knowledge tests are new. The Reasoning, English and Numerical Ability tests reuse the question sets of our IBPS Clerk Mains Mock Test 1, '
           'so skip this test if you have already taken that one.')
_LIC_P = ('As in the LIC AAO (Generalist) prelims of 2025: 100 questions in 60 minutes, with 20 minutes each for Reasoning (35), Quantitative Aptitude (35) and English (30). '
          'There is no negative marking. English is qualifying only in the real exam. All questions are new and original.')
_LIC_M = ('As in the LIC AAO (Generalist) objective mains of 2025: 120 questions for 300 marks: Reasoning 30 questions for 90 marks in 40 minutes, General Knowledge and '
          'Current Affairs 30 for 60 in 20 minutes, Data Analysis and Interpretation 30 for 90 in 40 minutes, and Insurance and Financial Market Awareness 30 for 60 in 20 minutes. '
          'There is no negative marking. The real mains also has a 25-mark descriptive English paper, which is not part of this test.')
_RBIB_1 = ('Set to the RBI Grade B (General) Phase I pattern as reported by Careers360: 200 questions for 200 marks in 120 minutes (General Awareness 80, Reasoning 60, '
           'English 30, Quantitative Aptitude 30). We could not open the RBI’s own scheme of selection, so check it for sectional timing and negative marking; '
           'this mock deducts a quarter of a mark for each wrong answer, as in RBI’s Assistant exam. All questions are new and original.')
_RBIB_2 = ('Practice for the objective parts of RBI Grade B Phase II, as reported by Careers360: Paper I Economic and Social Issues and Paper III Finance and Management each '
           'have 30 objective questions for 50 marks in 30 minutes, alongside a descriptive part that this test does not cover. This test has no negative marking; '
           'check the RBI’s scheme for the real rule. All questions are new and original.')
_NAB_1 = ('Set to the NABARD Grade A Phase I pattern as reported by Oliveboard for the 2024 cycle: 200 marks in 120 minutes across eight sections. Computer Knowledge here has '
          '10 questions of 2 marks each to match its reported 20 marks. NABARD’s own website would not open for us, so check its notice for the latest pattern and negative '
          'marking; this mock does not deduct marks. All questions are new and original.')
MOCKS = [
    dict(slug='rbi-assistant-prelims-mock-test-1', code='RBIA', title='RBI Assistant Prelims: Full Mock Test 1', mins=60, sectional=True,
         sections=[('English Language', 'rbia_en', 1, 0.25, 20), ('Numerical Ability', 'rbia_qa', 1, 0.25, 20), ('Reasoning Ability', 'rbia_rsn', 1, 0.25, 20)],
         setting=_RBIA_P, qual=None),
    dict(slug='rbi-assistant-mains-mock-test-1', code='RBIA', title='RBI Assistant Mains: Full Mock Test 1', mins=135, sectional=True,
         sections=[('Test of Reasoning', 'bank_mains_rsn', 1, 0.25, 30), ('Test of English Language', 'bank_mains_eng', 1, 0.25, 30),
                   ('Test of Numerical Ability', 'bank_mains_qa', 1, 0.25, 30), ('Test of General Awareness', 'rbiam_ga', 1, 0.25, 25),
                   ('Test of Computer Knowledge', 'rbiam_comp', 1, 0.25, 20)],
         setting=_RBIA_M, qual=None),
    dict(slug='lic-aao-prelims-mock-test-1', code='LICAAO', title='LIC AAO Prelims: Full Mock Test 1', mins=60, sectional=True,
         sections=[('Reasoning Ability', 'licaao_rsn', 1, 0, 20), ('Quantitative Aptitude', 'licaao_qa', 1, 0, 20), ('English Language (qualifying)', 'licaao_en', 1, 0, 20)],
         setting=_LIC_P, qual=None),
    dict(slug='lic-aao-mains-mock-test-1', code='LICAAO', title='LIC AAO Mains: Full Mock Test 1', mins=120, sectional=True,
         sections=[('Reasoning Ability', 'licaaom_rsn', 3, 0, 40), ('General Knowledge and Current Affairs', 'licaaom_gk', 2, 0, 20),
                   ('Data Analysis and Interpretation', 'licaaom_di', 3, 0, 40), ('Insurance and Financial Market Awareness', 'licaaom_ifma', 2, 0, 20)],
         setting=_LIC_M, qual=None),
    dict(slug='rbi-grade-b-phase-1-mock-test-1', code='RBIGB', title='RBI Grade B Phase I: Full Mock Test 1', mins=120, sectional=False,
         sections=[('General Awareness', 'rbigb_ga', 1, 0.25, None), ('Reasoning', 'rbigb_rsn', 1, 0.25, None),
                   ('English Language', 'rbigb_en', 1, 0.25, None), ('Quantitative Aptitude', 'rbigb_qa', 1, 0.25, None)],
         setting=_RBIB_1, qual=None),
    dict(slug='rbi-grade-b-phase-2-objective-practice-test-1', code='RBIGB', title='RBI Grade B Phase II: Objective Practice Test 1 (ESI and Finance and Management)', mins=60, sectional=True,
         sections=[('Paper I: Economic and Social Issues (objective)', 'rbigb2_esi', 50 / 30, 0, 30), ('Paper III: Finance and Management (objective)', 'rbigb2_fm', 50 / 30, 0, 30)],
         setting=_RBIB_2, qual=None),
    dict(slug='nabard-grade-a-phase-1-mock-test-1', code='NABARD', title='NABARD Grade A Phase I: Full Mock Test 1', mins=120, sectional=False,
         sections=[('Test of Reasoning', 'nab_rsn', 1, 0, None), ('English Language', 'nab_en', 1, 0, None), ('Computer Knowledge', 'nab_comp', 2, 0, None),
                   ('Quantitative Aptitude', 'nab_qa', 1, 0, None), ('Decision Making', 'nab_dm', 1, 0, None), ('General Awareness', 'nab_ga', 1, 0, None),
                   ('Economic and Social Issues', 'nab_esi', 1, 0, None), ('Agriculture and Rural Development', 'nab_ard', 1, 0, None)],
         setting=_NAB_1, qual=None),
]


# ------------------------------------------------------------------ audit fill-ins (21 Dec 2026): papers note, weightage, awaited dates, update pages
_NOP = ('No official previous-year papers are linked here: we only link papers that the exam body itself publishes, and on {site} we found {what} but no question '
        'papers when we checked on 21 December 2026. Copies on coaching sites are memory-based. Use the original A2Z Prep practice questions and mocks instead.')
PAPERS_NOTE = {'RBIA': _NOP.format(site='rbi.org.in', what='advertisements, shortlists and results'),
               'RBIGB': _NOP.format(site='rbi.org.in', what='advertisements, shortlists and results'),
               'NABARD': ('No official previous-year papers are linked here: we only link papers that the exam body itself publishes, and nabard.org did not load from our '
                          'server on 20 and 21 December 2026. Use the original A2Z Prep practice questions and mocks instead.'),
               'SEBIA': _NOP.format(site='sebi.gov.in', what='the advertisement and an information handout with sample questions'),
               'LICAAO': _NOP.format(site='licindia.in', what='the notification, call letters and results'),
               'JAIIB': _NOP.format(site='iibf.org.in', what='the rules and syllabus'),
               'CAIIB': _NOP.format(site='iibf.org.in', what='the rules and syllabus')}
AUDIT_WEIGHT = {
    'RBIA': ({'Main exam (RBI Panel Year 2025 advertisement)': [['Test of Reasoning', 40, 40], ['Test of English Language', 40, 40], ['Test of Numerical Ability', 40, 40],
                                                               ['Test of General Awareness', 40, 40], ['Test of Computer Knowledge', 40, 40]]},
             'Questions per test in the RBI Assistant mains, as in the RBI advertisement of 16 February 2026: 200 questions for 200 marks. RBI publishes no topic split within each test.'),
    'RBIGB': ({'Phase I (General), as reported': [['General Awareness', 80, 80], ['Reasoning', 60, 60], ['English Language', 30, 30], ['Quantitative Aptitude', 30, 30]]},
              'Phase I questions per section as reported by Careers360; we could not open the RBI’s own scheme of selection.'),
    'NABARD': ({'Phase I, as reported (2024 cycle)': [['Test of Reasoning', 20, 20], ['English Language', 30, 30], ['Computer Knowledge', 20, 20], ['Quantitative Aptitude', 20, 20],
                                                      ['Decision Making', 10, 10], ['General Awareness', 20, 20], ['Economic and Social Issues (rural focus)', 40, 40],
                                                      ['Agriculture and Rural Development (rural focus)', 40, 40]]},
               'Phase I questions per section as reported by Oliveboard for the 2024 cycle; nabard.org did not load from our server, so check the latest notice.'),
    'SEBIA': ({'Phase I and Phase II papers (SEBI 2025 advertisement and Phase II handout)': [['Phase I Paper 1: General Awareness, English, Quantitative Aptitude and Reasoning', 100, 100],
                                                                                               ['Phase I Paper 2: General stream subjects', 100, 100],
                                                                                               ['Phase II Paper 1: English descriptive (3 questions)', 3, 100],
                                                                                               ['Phase II Paper 2: General stream subjects (objective)', 100, 100]]},
              'Paper-level questions and marks from SEBI’s 2025 advertisement and its Phase II information handout. SEBI gives no topic split within a paper.'),
    'LICAAO': ({'Main exam (LIC AAO Generalist notification 2025)': [['Reasoning Ability', 30, 90], ['General Knowledge and Current Affairs', 30, 60],
                                                                   ['Data Analysis and Interpretation', 30, 90], ['Insurance and Financial Market Awareness', 30, 60]]},
               'Questions and marks per test in the LIC AAO (Generalist) 2025 mains, from LIC’s notification: 120 questions for 300 marks, plus a 25-mark qualifying English descriptive paper.'),
    'JAIIB': ({'Four compulsory papers (IIBF rules and syllabus 2026)': [['Paper 1: Indian Economy and Indian Financial System', 100, 100], ['Paper 2: Principles and Practices of Banking', 100, 100],
                                                                       ['Paper 3: Accounting and Financial Management for Bankers', 100, 100], ['Paper 4: Retail Banking and Wealth Management', 100, 100]]},
              'IIBF sets about 100 objective questions for 100 marks in each paper (the number of questions can vary), with four modules per paper.'),
    'CAIIB': ({'Four compulsory papers (IIBF rules and syllabus 2026)': [['Paper 1: Advanced Bank Management', 100, 100], ['Paper 2: Bank Financial Management', 100, 100],
                                                                       ['Paper 3: Advanced Business and Financial Management', 100, 100], ['Paper 4: Banking Regulations and Business Laws', 100, 100]]},
              'IIBF sets about 100 objective questions for 100 marks in each compulsory paper (the number can vary); CAIIB also has one elective paper.'),
}
AUDIT_AWAIT = [
    {'code': 'RBIA', 'note': 'RBI Assistant Panel Year 2025: the Language Proficiency Test shortlist is out (corrigendum updated 18 December 2026); the final result is awaited.', 'src': ['RBI: Panel Year 2025 LPT shortlist', RBI_A_LPT]},
    {'code': 'RBIGB', 'note': 'RBI Grade B Panel Year 2027: the advertisement is awaited; RBI’s recruitment calendar (as reported) puts it in February 2027, with Phase I in April and Phase II in May–June 2027.', 'src': ['Bankersadda (reported): RBI calendar 2027', 'https://www.bankersadda.com/rbi-calendar-2027/']},
    {'code': 'NABARD', 'note': 'NABARD Grade A 2026 (158 Assistant Manager posts): notification out on 22 December 2026; apply by 11 January 2027; Phase I on 1 February and Phase II on 14 March 2027 (as reported).', 'src': ['Daily Jagran (reported): NABARD Grade A notification 2026', 'https://www.thedailyjagran.com/education/news/nabard-grade-a-notification-2026-out-registration-begins-for-assistant-manager-158-posts-at-wwwnabardorg-direct-link-here-10340976']},
    {'code': 'SEBIA', 'note': 'SEBI Grade A 2026: advance notice for 184 Officer Grade A posts is out; the detailed advertisement and online applications are expected from about 29 January 2027 (as reported). Exam dates not announced.', 'src': ['PW (reported): SEBI Grade A notification 2026', 'https://www.pw.live/news/sebi-grade-a-notification-2026']},
    {'code': 'LICAAO', 'note': 'LIC AAO: the next notification is awaited. For the 2025 batch, LIC’s page lists the mains (8 November 2025) results and medical examination shortlists (April 2026).', 'src': ['LIC: AAO recruitment 2025 page', LIC_PAGE]},
    {'code': 'JAIIB', 'note': 'JAIIB next sitting: IIBF says registration will reopen soon. The November 2026 papers were on 1, 22, 28 and 29 November 2026.', 'src': ['IIBF: JAIIB', IIBF_JAIIB]},
    {'code': 'CAIIB', 'note': 'CAIIB December 2026 sitting: dates and venues are on the admit letters IIBF issued from 29 November 2026; the result is awaited.', 'src': ['IIBF (official website)', IIBF_HOME]},
]
_U = '21 December 2026'
AUDIT_UPD = {
    'RBIA': {'updated': _U, 'yr': '2025', 'official': ['RBI: Opportunities@RBI', RBI_A_AD],
             'intro': 'RBI Assistant Panel Year 2025 was advertised on 16 February 2026. After the online prelims and mains, the RBI has published the roll numbers shortlisted for the Language Proficiency Test (with a corrigendum updated on 18 December 2026). Mains marksheets and cut-offs are to follow, and then the final result.',
             'stages': [['Advertisement and online registration', 'Advertised 16 February 2026', 'done'], ['Prelims and mains (online)', 'Held; mains shortlist for the LPT published', 'done'],
                        ['Language Proficiency Test', 'For shortlisted candidates; RBI sends the details to them', 'next'], ['Marksheets, cut-offs and final result', 'Awaited on rbi.org.in', 'wait']],
             'src': [['RBI: Panel Year 2025 LPT shortlist and corrigendum', RBI_A_LPT]]},
    'RBIGB': {'updated': '29 December 2026', 'yr': '2026', 'official': ['RBI: Opportunities@RBI', RBI_B_AD],
              'intro': 'The RBI has declared the final (provisional) result of Officers in Grade B (General), Panel Year 2026, advertised on 29 April 2026. The Panel Year 2027 advertisement has not come out yet; RBI’s recruitment calendar, as reported, puts it in February 2027, with Phase I in April and Phase II in May–June 2027.',
              'stages': [['Panel Year 2026: Phase I, Phase II and interview', 'Done', 'done'], ['Panel Year 2026 final result', 'Declared (provisional) on rbi.org.in', 'done'],
                         ['Panel Year 2027 advertisement', 'Expected in February 2027 (RBI calendar, as reported); Phase I April 2027, Phase II May–June 2027', 'next']],
              'src': [['RBI: Grade B (General) Panel Year 2026 final result', RBI_B_RES], ['Bankersadda (reported): RBI calendar 2027', 'https://www.bankersadda.com/rbi-calendar-2027/']]},
    'NABARD': {'updated': '29 December 2026', 'official': ['NABARD (official website)', 'https://www.nabard.org'],
               'intro': 'NABARD issued the 2026 Grade A (Assistant Manager) notification for 158 posts on 22 December 2026. Online registration runs from 23 December 2026 to 11 January 2027; Phase I is on 1 February 2027 and Phase II on 14 March 2027. nabard.org did not load from our server, so these dates are as reported by news and coaching sites.',
               'stages': [['2025 cycle: registration', '8 to 30 November 2025 (as reported)', 'done'], ['2025 cycle: final result', '6 May 2026 (as reported)', 'done'],
                          ['2026 notification (158 posts)', 'Released 22 December 2026; apply 23 December 2026 – 11 January 2027 at nabard.org (as reported)', 'live'], ['Phase I (online)', '1 February 2027 (as reported)', 'next'], ['Phase II (online)', '14 March 2027 (as reported)', 'wait']],
               'src': [['Daily Jagran (reported): NABARD Grade A notification 2026', 'https://www.thedailyjagran.com/education/news/nabard-grade-a-notification-2026-out-registration-begins-for-assistant-manager-158-posts-at-wwwnabardorg-direct-link-here-10340976'], ['EduTap (reported): NABARD Grade A exam date', 'https://edutap.in/nabard-grade-a/exam-date/'], ['India TV News (reported): NABARD Grade A 2025 registration', INDIATV_NABARD], ['Adda247 (reported): NABARD Grade A final result', ADDA_NABARD]]},
    'SEBIA': {'updated': '29 December 2026', 'official': ['SEBI: Careers', SEBI_AD],
              'intro': 'SEBI advertised Officer Grade A (Assistant Manager) posts in October 2025 and published an information handout for the Phase II online exam. Candidates who clear Phase II with the cut-offs are shortlisted for the interview, at three times the number of vacancies. SEBI has now issued an advance notice for 184 Officer Grade A posts; the detailed advertisement and online applications are expected from about 29 January 2027 (as reported).',
              'stages': [['2025 advertisement', 'October 2025', 'done'], ['Phase I and Phase II (online)', 'Phase II information handout published by SEBI', 'done'],
                         ['Interview and final result', 'Shortlists and results are posted on sebi.gov.in', 'wait'], ['2026 recruitment (184 posts)', 'Advance notice out; detailed advertisement and applications expected from about 29 January 2027 (as reported). Exam dates not announced', 'next']],
              'src': [['PW (reported): SEBI Grade A notification 2026', 'https://www.pw.live/news/sebi-grade-a-notification-2026'], ['CareerIndia (reported): SEBI Grade A 184 vacancies', 'https://www.careerindia.com/news/sebi-grade-a-recruitment-2026-184-assistant-manager-vacancies-070605.html'], ['SEBI: Phase II information handout', SEBI_P2]]},
    'LICAAO': {'updated': _U, 'official': ['LIC: Careers', LIC_PAGE],
               'intro': 'For the 2025 AAO (Generalist) batch, LIC held the prelims on 3 and 7 October 2025 and the mains on 8 November 2025, and its recruitment page lists the results and the medical examination shortlists of April 2026. The next notification is awaited.',
               'stages': [['Prelims', '3 and 7 October 2025; result published', 'done'], ['Mains', '8 November 2025; result published', 'done'],
                          ['Interview and medical examination', 'Medical examination shortlists published (April 2026)', 'done'], ['Next notification', 'Awaited on licindia.in', 'wait']],
               'src': [['LIC: AAO recruitment 2025 page', LIC_PAGE]]},
    'JAIIB': {'updated': _U, 'official': ['IIBF: JAIIB', IIBF_JAIIB],
              'intro': 'IIBF holds JAIIB twice a year. The November 2026 papers were on 1, 22, 28 and 29 November 2026, and IIBF’s JAIIB page says registration will reopen soon for the next sitting.',
              'stages': [['November 2026 sitting', '1, 22, 28 and 29 November 2026', 'done'], ['November 2026 result', 'Published by IIBF on iibf.org.in', 'wait'],
                         ['Next sitting: registration', 'Will reopen soon, according to IIBF', 'wait']],
              'src': [['IIBF: JAIIB page', IIBF_JAIIB]]},
    'CAIIB': {'updated': _U, 'official': ['IIBF (official website)', IIBF_HOME],
              'intro': 'IIBF holds CAIIB twice a year. Admit letters for the December 2026 sitting were issued from 29 November 2026, with the dates and venues on each letter. The result follows on iibf.org.in.',
              'stages': [['December 2026 sitting: admit letters', 'Issued from 29 November 2026', 'done'], ['December 2026 exams', 'On the dates in your admit letter', 'next'],
                         ['Result', 'Published by IIBF on iibf.org.in', 'wait']],
              'src': [['IIBF (official website)', IIBF_HOME]]},
}


def apply_audit(g):
    """Fill the audit's papers note, weightage, awaited date and update page for each finance exam."""
    for k, n in PAPERS_NOTE.items():
        g['G'].setdefault(k, {}).setdefault('papersNote', n); g['G'][k].setdefault('papers', [])
    for k, (w, ws) in AUDIT_WEIGHT.items():
        g['S'].setdefault(k, {})['weight'], g['S'][k]['wsrc'] = w, ws
    have = {a['code'] for a in g['AWAIT']}
    g['AWAIT'].extend(a for a in AUDIT_AWAIT if a['code'] not in have)
    for k, u in AUDIT_UPD.items():
        g['UPD'].setdefault(k, u)
