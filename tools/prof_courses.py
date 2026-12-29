"""CA Intermediate (ICAI), CS Executive (ICSI) and CMA Intermediate (ICMAI): guide data, practice, notes and MCQ tests.

Added 20 December 2026. Everything for these three exams lives here so build.py only needs small hooks:
  hook(globals())  right after entrance_data is imported (guides, practice questions, syllabus, calendar)
  READER, WEBBOOKS, WEB_PARTS, WEB_SCOPE, WEB_COVER, MOCKS, LABELS  added where build.py defines its own.

Sources (checked 20 December 2026):
  ICAI FAQs on the New Scheme (icai-call-sahayata.icai.org): papers, 30% case-scenario MCQs, no negative marking, pass rules, attempts.
  ICAI Important Announcement of 23 September 2026: Intermediate January 2027 dates.
  ICAI BoS, 8 December 2025: Income-tax Act, 2025 from the May 2027 exams onwards.
  ICMAI Intermediate curriculum (Syllabus 2022), June 2026 question papers (Q1: 15 MCQs x 2 marks), December 2026 time table.
  ICSI Syllabus 2022 document and December 2026 CS main exam time table.
Practice questions: tools/prof/practice/*.json. Notes: tools/books/th/{cai,cmai,csx}_*.md. MCQ tests: tools/mocks/{cai,cmai}_*.txt.
All questions and notes are original A2Z Prep material, not institute questions or study material.
"""
import json, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
CM, LR, GA = 'Commerce & Accountancy', 'Legal Reasoning', 'General Awareness'

ICAI_FAQ = 'https://icai-call-sahayata.icai.org/wp-content/uploads/2024/10/CA-Courses-.pdf'
ICAI_JAN27 = 'https://resource.cdn.icai.org/94359exam-aps6372-stu-iff-jan2027.pdf'
ICAI_DATES = 'https://resource.cdn.icai.org/94423exam290926.pdf'
ICAI_ITA25 = 'https://icai.org/post/23566'
ICAI_SYL = 'https://www.icai.org/post/syllabus-nset-intermediate'
ICMAI_CURR = 'https://icmai.in/ClntStudents/Intermediate_Course_Curriculum'
ICMAI_DEC26 = 'https://cdn.icmai.in/upload/students/December_2026_Inter_Final_20260813143653.pdf'
ICMAI_QP = 'https://icmai.in/ClntStudents/ClntQuestionPaperList?menuId=6'
ICSI_SYL = 'https://www.icsi.edu/media/webmodules/Syllabus2022.pdf'
ICSI_DEC26 = 'https://www.icsi.edu/media/webmodules/Examination/CS_Main_Exam_Time_Table_Dec_26.pdf'

# ------------------------------------------------------------------ papers: (practice/notes file, section name, subject)
PAPERS = {
    'CAINT': [('cai_p1', 'Paper 1: Advanced Accounting', CM), ('cai_p2', 'Paper 2: Corporate and Other Laws', LR),
              ('cai_p3a', 'Paper 3A: Income-tax Law', CM), ('cai_p3b', 'Paper 3B: Goods and Services Tax', CM),
              ('cai_p4', 'Paper 4: Cost and Management Accounting', CM), ('cai_p5', 'Paper 5: Auditing and Ethics', LR),
              ('cai_p6a', 'Paper 6A: Financial Management', CM), ('cai_p6b', 'Paper 6B: Strategic Management', GA)],
    'CSEXE': [('csx_p1', 'Paper 1: Jurisprudence, Interpretation and General Laws', LR), ('csx_p2', 'Paper 2: Company Law and Practice', LR),
              ('csx_p3', 'Paper 3: Setting up of Business, Industrial and Labour Laws', LR), ('csx_p4', 'Paper 4: Corporate Accounting and Financial Management', CM),
              ('csx_p5', 'Paper 5: Capital Market and Securities Laws', LR), ('csx_p6', 'Paper 6: Economic, Commercial and Intellectual Property Laws', LR),
              ('csx_p7', 'Paper 7: Tax Laws and Practice', CM)],
    'CMAINT': [('cmai_p5', 'Paper 5: Business Laws and Ethics', LR), ('cmai_p6', 'Paper 6: Financial Accounting', CM),
               ('cmai_p7', 'Paper 7: Direct and Indirect Taxation', CM), ('cmai_p8', 'Paper 8: Cost Accounting', CM),
               ('cmai_p9', 'Paper 9: Operations Management and Strategic Management', GA), ('cmai_p10', 'Paper 10: Corporate Accounting and Auditing', CM),
               ('cmai_p11', 'Paper 11: Financial Management and Business Data Analytics', CM), ('cmai_p12', 'Paper 12: Management Accounting', CM)],
}
ORDER = ['CAINT', 'CSEXE', 'CMAINT']
SHORTS = {'CAINT': 'CA Intermediate', 'CSEXE': 'CS Executive', 'CMAINT': 'CMA Intermediate'}
BOOK = {'CAINT': 'ca-intermediate', 'CSEXE': 'cs-executive', 'CMAINT': 'cma-intermediate'}
import prof_cafin as _CF   # CA Final (added 25 December 2026): data in tools/prof_cafin.py
PAPERS.update(_CF.PAPERS)
ORDER.append('CAFIN')
SHORTS['CAFIN'] = 'CA Final'
BOOK['CAFIN'] = 'ca-final'

# section headings on the syllabus page, by subject
LABELS = {
    'CAFIN': {CM: 'Papers 1, 2, 4 and 5: Financial Reporting, AFM, Direct Tax and Indirect Tax', LR: 'Paper 3: Advanced Auditing, Assurance and Professional Ethics',
              GA: 'Paper 6: Integrated Business Solutions'},
    'CAINT': {CM: 'Papers 1, 3, 4 and 6A: Accounting, Taxation, Costing and Financial Management', LR: 'Papers 2 and 5: Corporate and Other Laws, Auditing and Ethics',
              GA: 'Paper 6B: Strategic Management'},
    'CSEXE': {LR: 'Papers 1, 2, 3, 5 and 6: Law papers', CM: 'Papers 4 and 7: Accounting, Financial Management and Tax'},
    'CMAINT': {CM: 'Papers 6, 7, 8, 10, 11 and 12: Accounting, Tax, Costing and Finance', LR: 'Paper 5: Business Laws and Ethics',
               GA: 'Paper 9: Operations Management and Strategic Management'},
}
EXSUBJ = {k: list(dict.fromkeys(p[2] for p in v)) for k, v in PAPERS.items()}


def _heads(f):
    return re.findall(r'^## (.+)$', open(os.path.join(HERE, 'books', 'th', f + '.md'), encoding='utf-8').read(), re.M)


def _title(f):
    return re.match(r'# (.+)', open(os.path.join(HERE, 'books', 'th', f + '.md'), encoding='utf-8').readline()).group(1).strip()


EXTOP = {}
for _k, _ps in PAPERS.items():
    for _f, _sec, _s in _ps:
        EXTOP.setdefault((_k, _s), [])
        EXTOP[(_k, _s)].append(_sec)
EXTOP = {k: ' · '.join(v) for k, v in EXTOP.items()}


def questions():
    out = []
    for k, ps in PAPERS.items():
        for f, sec, s in ps:
            for i, q in enumerate(json.load(open(os.path.join(HERE, 'prof', 'practice', f + '.json'), encoding='utf-8')), 1):
                r = dict(id=f'{k}-{f.split("_")[1].upper()}-{i:02d}', x=k, ex=[k], s=s, sec=sec, t=q['t'], l=q['l'], q=q['q'], o=q['o'], a=q['a'], m=q['m'])
                for opt in ('sc', 'tr'):
                    if q.get(opt):
                        r[opt] = q[opt]
                out.append(r)
    return out


# ------------------------------------------------------------------ guide pages (entrance_data format, level 'pg')
ENT = {
 'CAINT': dict(level='pg', yr='2027',
  slug='ca-intermediate', short='CA Intermediate', full='Chartered Accountancy Intermediate Examination (New Scheme)',
  body='The Institute of Chartered Accountants of India (ICAI)', site='icai.org', site_url='https://www.icai.org',
  forwhat='The second level of the Chartered Accountancy (CA) course. After CA Intermediate come practical training (articleship) and CA Final.',
  about='CA Intermediate is the second level of the CA course, conducted by ICAI three times a year (January, May and September). It has six papers in two groups, and every paper mixes case-scenario MCQs (30 marks) with written questions (70 marks).',
  stream='CA Foundation pass, or a graduate entering directly', freq='Three times a year: January, May and September', mode='Pen and paper (offline)',
  cands='ICAI publishes the number of candidates and pass rates with each result',
  dates=[('Group I: Papers 1, 2 and 3', '2, 4 and 6 January 2027', 'official'),
         ('Group II: Papers 4, 5 and 6', '8, 10 and 12 January 2027', 'official'),
         ('Exam forms for January 2027', '3 to 16 November 2026, or 19 November with a late fee (closed)', 'official'),
         ('May 2027 attempt', 'Group I: 4, 6 and 8 May 2027 · Group II: 10, 12 and 14 May 2027; exam forms 3–16 March 2027 (till 19 March with a ₹600 late fee)', 'official'),
         ('Next attempt after that', 'September 2027 (ICAI announces exact dates later)', 'expected')],
  elig=[('Foundation route', 'Pass CA Foundation, then register for Intermediate'),
        ('Direct entry', 'Commerce graduates or postgraduates with at least 55% marks; graduates or postgraduates in other subjects with at least 60%; or those who have passed the Intermediate level of ICSI or ICMAI'),
        ('Final-year students', 'Can register provisionally, subject to getting the required marks and completing the study period ICAI sets'),
        ('Study period', 'ICAI requires a study period of eight months from registration before you can sit the exam; check the exact cut-off date for your attempt on icai.org')],
  stages=[('Group I (3 papers)', '3 hours for each paper', 'No negative marking',
           [('Paper 1: Advanced Accounting', None, 100), ('Paper 2: Corporate and Other Laws', None, 100),
            ('Paper 3: Taxation (Section A Income-tax Law 50, Section B Goods and Services Tax 50)', None, 100)]),
          ('Group II (3 papers)', '3 hours for each paper', 'No negative marking',
           [('Paper 4: Cost and Management Accounting', None, 100), ('Paper 5: Auditing and Ethics', None, 100),
            ('Paper 6: Financial Management and Strategic Management (Section A 50, Section B 50)', None, 100)])],
  pattern_note='In all six papers, 30% of the marks are case-scenario or case-study based MCQs and 70% are descriptive questions, and there is no negative marking for the MCQs (ICAI FAQs). To pass a group you need at least 40% in each paper and 50% in the group total. A score of 60% or more in a paper of a group you failed exempts that paper for the next three attempts.',
  syl=[('Paper 1: Advanced Accounting', 'Accounting Standards (framework and applicability, presentation, asset, liability, revenue and other standards), Schedule III financial statements, buy-back, amalgamation and internal reconstruction, consolidated statements, branch accounts.'),
       ('Paper 2: Corporate and Other Laws', 'Companies Act, 2013 (incorporation, prospectus, share capital, deposits, charges, meetings, dividend, accounts, audit, foreign companies), LLP Act, 2008, General Clauses Act, 1897, interpretation of statutes and FEMA, 1999.'),
       ('Paper 3: Taxation', 'Section A Income-tax Law: residential status, the five heads of income, clubbing, losses, deductions, TDS, advance tax and returns. Section B GST: supply, charge, exemptions, place, time and value of supply, input tax credit, registration, invoices, e-way bill, payment and returns.'),
       ('Paper 4: Cost and Management Accounting', 'Material, employee and overhead costs, activity based costing, cost sheet, cost accounting systems, unit, job, batch, process, joint product and service costing, standard costing, marginal costing and budgets.'),
       ('Paper 5: Auditing and Ethics', 'Nature and scope of audit, planning, risk assessment and internal control, audit evidence, audit of items of financial statements, documentation, completion and review, audit report, audit of different entities and banks, ethics and terms of engagement.'),
       ('Paper 6: Financial Management and Strategic Management', 'Section A FM: financing, ratio analysis, cost of capital, capital structure and leverage, capital budgeting, dividend decisions and working capital. Section B SM: strategic analysis, strategic choices, implementation and control.')],
  syl_note='ICAI has announced that the Income-tax Act, 2025 applies from the May 2027 exams onwards, so the January 2027 attempt is on the Income-tax Act, 1961. Check ICAI\'s study guidelines for the amendments and Finance Act that apply to your attempt. This site has original notes for all six papers, practice questions and a 30-mark MCQ test for each paper; the written 70 marks need practice with ICAI\'s study material, mock test papers and revision test papers.',
  admit=[('After CA Intermediate', 'Practical training (articleship) and ICAI\'s skills courses, then CA Final. Check icai.org for when each must be completed.'),
         ('Groups', 'You can take one group or both groups in an attempt.')],
  seats='There are no seats or rank lists for passing: everyone who meets the pass marks clears the group. ICAI publishes merit ranks for top scorers.',
  tips=['Practise the MCQs as cases: read the whole scenario first, then answer its questions together.',
        'There is no negative marking in the MCQs, so answer every one.',
        'Write full answers to ICAI\'s mock and revision test papers under a 3-hour clock: 70 marks of each paper are written.',
        'For taxation, study the law and Finance Act ICAI names for your attempt; old notes can carry repealed rules.'],
  faq=[('When is CA Intermediate January 2027?', 'Group I on 2, 4 and 6 January 2027 and Group II on 8, 10 and 12 January 2027. Each paper is 3 hours.'),
       ('Is there negative marking in CA Intermediate?', 'No. ICAI says there is no negative marking for the MCQs in the Intermediate exam.'),
       ('How many MCQs are there in CA Inter papers?', 'Case-scenario and case-study based MCQs carry 30% of the marks in every paper; the other 70% are descriptive questions.'),
       ('What are the passing marks for CA Intermediate?', 'At least 40% in each paper and 50% in the total of the group.'),
       ('Which income-tax law applies to CA Inter January 2027?', 'ICAI applies the Income-tax Act, 2025 from the May 2027 exams onwards, so January 2027 is on the Income-tax Act, 1961.')],
  src=[('ICAI: Important Announcement on the January 2027 Foundation and Intermediate exams (23 September 2026)', ICAI_JAN27),
       ('ICAI: Important dates for January 2027 exam forms', ICAI_DATES),
       ('ICAI: FAQs on the New Scheme of Education and Training', ICAI_FAQ),
       ('ICAI: Intermediate syllabus (New Scheme)', ICAI_SYL),
       ('ICAI: Applicability of the Income-tax Act, 2025 from May 2027 exams', ICAI_ITA25)]),

 'CSEXE': dict(level='pg', yr='2026–27',
  slug='cs-executive', short='CS Executive', full='Company Secretary Executive Programme Examination (Syllabus 2022)',
  body='The Institute of Company Secretaries of India (ICSI)', site='icsi.edu', site_url='https://www.icsi.edu',
  forwhat='The second level of the Company Secretary (CS) course. After the Executive Programme come the Professional Programme and practical training, and then ICSI membership.',
  about='CS Executive is the middle level of the Company Secretary course, conducted by ICSI in June and December. Under Syllabus 2022 it has seven papers in two groups, mostly on company, securities, commercial and tax law, with one accounting and finance paper.',
  stream='CSEET pass (or an ICSI exemption)', freq='Twice a year: June and December', mode='Pen and paper (offline)',
  cands='ICSI publishes pass rates with each result',
  dates=[('December 2026 papers', '21, 22, 23, 24, 26, 27 and 28 December 2026 (no exam on 25 December), 2:00 pm to 5:15 pm', 'official'),
         ('E-admit card', 'Released by ICSI on 10 December 2026', 'official'),
         ('June 2027 session', '1 to 7 June 2027, 9:00 am to 12:15 pm (as reported from ICSI\'s time table of 28 December 2026)', 'expected')],
  elig=[('Entry', 'Pass the CS Executive Entrance Test (CSEET), or qualify for one of ICSI\'s exemptions from it (check the categories on icsi.edu)'),
        ('Before the exam', 'Complete ICSI\'s online pre-examination test and the orientation programme ICSI requires for your session'),
        ('Groups', 'Group 1 has Papers 1 to 4 and Group 2 has Papers 5 to 7; you can take one group or both in a session')],
  stages=[('Group 1 (4 papers)', '3 hours for each paper, plus 15 minutes of reading time', 'See the note below',
           [('Paper 1: Jurisprudence, Interpretation and General Laws', None, 100),
            ('Paper 2: Company Law and Practice (Part I 60, Part II 40)', None, 100),
            ('Paper 3: Setting up of Business, Industrial and Labour Laws (Part I 60, Part II 40)', None, 100),
            ('Paper 4: Corporate Accounting and Financial Management (Part I 60, Part II 40)', None, 100)]),
          ('Group 2 (3 papers)', '3 hours for each paper, plus 15 minutes of reading time', 'See the note below',
           [('Paper 5: Capital Market and Securities Laws (Part I 40, Part II 60)', None, 100),
            ('Paper 6: Economic, Commercial and Intellectual Property Laws (Part I 60, Part II 40)', None, 100),
            ('Paper 7: Tax Laws and Practice (Direct Tax 60, Indirect Tax 40)', None, 100)])],
  pattern_note='ICSI\'s December 2026 time table runs every Executive paper from 2:00 pm to 5:15 pm, including 15 minutes of reading time. ICSI\'s own pages that we could open on 20 December 2026 do not state a share of objective questions. Careers360 reports that Papers 1, 2, 3, 5, 6 and 7 have about 20% objective, case-based questions with a quarter mark deducted for a wrong answer, Paper 4 is fully descriptive, and you need 40% in each paper and 50% in the group total; check the instructions on your admit card and question paper.',
  syl=[('Paper 1: Jurisprudence, Interpretation and General Laws', 'Sources of law, the Constitution, interpretation of statutes, administrative law, torts, civil and criminal procedure, limitation, evidence, arbitration and mediation, stamp duty and registration, RTI and IT law, contract, sale of goods and negotiable instruments.'),
       ('Paper 2: Company Law and Practice', 'Part I company law principles: corporate personality, memorandum and articles, share capital, membership, debentures, deposits and charges, dividends, accounts and auditors. Part II administration and meetings: directors, board and general meetings, secretarial standards, CSR and annual filings.'),
       ('Paper 3: Setting up of Business, Industrial and Labour Laws', 'Part I choosing and setting up a business entity, startups and MSMEs, registrations and licences. Part II labour law: factories, contract labour, industrial disputes, wages, bonus, social security and the Labour Codes.'),
       ('Paper 4: Corporate Accounting and Financial Management', 'Part I company accounts, shares and debentures, consolidation, financial statement analysis and cash flows. Part II time value of money, capital budgeting, cost of capital, capital structure, dividends and working capital.'),
       ('Paper 5: Capital Market and Securities Laws', 'Part I capital market structure, instruments, trading, depositories and intermediaries. Part II SEBI law: ICDR, LODR, takeovers, insider trading, delisting, buy-back and mutual funds.'),
       ('Paper 6: Economic, Commercial and Intellectual Property Laws', 'Part I FEMA, FDI, foreign trade, FCRA, money laundering and benami laws, competition, consumer protection and real estate regulation. Part II patents, trade marks, copyright, geographical indications and designs.'),
       ('Paper 7: Tax Laws and Practice', 'Part I direct tax: residential status, heads of income, clubbing, losses, deductions, taxation of entities, TDS and returns. Part II indirect tax: GST levy, supply, input tax credit and procedures, and customs.')],
  syl_note='Laws in these papers change often, including the Labour Codes brought into force on 21 November 2025 and the Income-tax Act, 2025. ICSI announces the amendments that apply to each session: check them on icsi.edu. This site has original notes and 140 practice questions for all seven papers. There is no timed MCQ test, because the papers are mainly written and ICSI\'s own pages we could read do not state an MCQ share.',
  admit=[('After CS Executive', 'The Professional Programme, practical training and ICSI\'s training programmes, then membership of ICSI.'),
         ('Groups', 'Each group is passed separately, so you can clear one group in one session and the other later.')],
  seats='There are no seats or rank lists for passing: everyone who meets the pass marks clears the group.',
  tips=['Practise writing answers that quote the right law and apply it to the facts; most marks are for written answers.',
        'Read the ICSI notice on amendments applicable to your session before revising.',
        'In Paper 4, practise numerical questions on accounts and financial management to time.',
        'Use the reading time to plan the order in which you answer the questions.'],
  faq=[('When are the CS Executive December 2026 exams?', 'On 21, 22, 23, 24, 26, 27 and 28 December 2026, from 2:00 pm to 5:15 pm, as per ICSI\'s time table.'),
       ('How many papers are in CS Executive?', 'Seven papers of 100 marks under Syllabus 2022: four in Group 1 and three in Group 2.'),
       ('Is there an MCQ part in CS Executive?', 'ICSI\'s own pages that we could open do not state one. Careers360 reports about 20% objective, case-based questions in six papers, with Paper 4 fully descriptive.'),
       ('What must I do before the CS Executive exam?', 'Complete ICSI\'s online pre-examination test and the required orientation programme before enrolling for the exam.')],
  src=[('ICSI: CS main examinations time table, December 2026', ICSI_DEC26),
       ('ICSI: Syllabus 2022 document', ICSI_SYL),
       ('Careers360 (report): CS Executive exam pattern', 'https://www.careers360.com/commerce/articles/cs-executive-exam-pattern')]),

 'CMAINT': dict(level='pg', yr='2027',
  slug='cma-intermediate', short='CMA Intermediate', full='Cost and Management Accountancy Intermediate Examination (Syllabus 2022)',
  body='The Institute of Cost Accountants of India (ICMAI)', site='icmai.in', site_url='https://icmai.in',
  forwhat='The second level of the Cost and Management Accountancy (CMA) course. After CMA Intermediate come CMA Final and practical training.',
  about='CMA Intermediate is the second level of the CMA course, conducted by ICMAI in June and December. Under Syllabus 2022 it has eight papers in two groups. In each paper, Question 1 is 15 compulsory MCQs worth 30 marks and the other 70 marks are written answers.',
  stream='CMA Foundation pass, or direct entry', freq='Twice a year: June and December', mode='Pen and paper (offline)',
  cands='ICMAI publishes pass rates with each result',
  dates=[('December 2026 exams', '10 to 17 December 2026, 2:00 pm to 5:00 pm (over)', 'official'),
         ('June 2027 exams', 'Not announced yet; ICMAI holds Intermediate exams every June and December', 'expected')],
  elig=[('Entry', 'Pass CMA Foundation, or join through one of ICMAI\'s direct entry routes (for example, as a graduate); check the conditions on icmai.in'),
        ('Groups', 'Group I has Papers 5 to 8 and Group II has Papers 9 to 12; you can take one group or both in a term')],
  stages=[('Group I (4 papers)', '3 hours for each paper', 'Question 1: 15 MCQs of 2 marks each (30 marks), then five written questions for 70 marks',
           [('Paper 5: Business Laws and Ethics', None, 100), ('Paper 6: Financial Accounting', None, 100),
            ('Paper 7: Direct and Indirect Taxation', None, 100), ('Paper 8: Cost Accounting', None, 100)]),
          ('Group II (4 papers)', '3 hours for each paper', 'Question 1: 15 MCQs of 2 marks each (30 marks), then five written questions for 70 marks',
           [('Paper 9: Operations Management and Strategic Management', None, 100), ('Paper 10: Corporate Accounting and Auditing', None, 100),
            ('Paper 11: Financial Management and Business Data Analytics', None, 100), ('Paper 12: Management Accounting', None, 100)])],
  pattern_note='This pattern is from ICMAI\'s June 2026 Intermediate question papers: 3 hours, 100 marks, Question 1 compulsory with 15 multiple-choice questions of 2 marks each, and any five of Questions 2 to 8. ICMAI\'s papers do not mention negative marking. Check ICMAI\'s pass rules and instructions for your term on icmai.in.',
  syl=[('Paper 5: Business Laws and Ethics', 'Commercial laws (Contract, Sale of Goods, Negotiable Instruments, Partnership and LLP), industrial laws, the Companies Act, 2013 and business ethics.'),
       ('Paper 6: Financial Accounting', 'Accounting fundamentals, special transactions, financial statements including incomplete records and not-for-profit organisations, partnership accounts, lease, branch and departmental accounts, insurance claims and accounting standards.'),
       ('Paper 7: Direct and Indirect Taxation', 'Income tax: basics, heads of income, total income and tax liability of individuals and HUFs. Indirect tax: GST law and the Customs Act.'),
       ('Paper 8: Cost Accounting', 'Cost sheet, materials, employee cost, overheads, Cost Accounting Standards, cost book keeping and reconciliation, job, batch, contract, process and operating costing, marginal and standard costing, budgets.'),
       ('Paper 9: Operations Management and Strategic Management', 'Operations planning, design, production planning and control, operations research tools, productivity, quality, project management, maintenance; strategy analysis, formulation, implementation and digital strategy.'),
       ('Paper 10: Corporate Accounting and Auditing', 'Shares and debentures, Schedule III, cash flow statements, bank, insurance and electricity company accounts, Ind AS basics; auditing concepts, company audit under the Companies Act, 2013 and audit of different undertakings.'),
       ('Paper 11: Financial Management and Business Data Analytics', 'Financial management (markets and instruments, analysis, sources and cost of capital, capital budgeting, working capital, financing decisions) and business data analytics.'),
       ('Paper 12: Management Accounting', 'Activity based costing, marginal costing and decisions, transfer pricing, standard costing, budgeting, divisional performance, responsibility accounting and decision theory.')],
  syl_note='ICMAI announces the law and Finance Act that apply to each term, which matters for Paper 7 now that the Income-tax Act, 2025 has replaced the 1961 Act from 1 April 2026. This site has original notes for all eight papers, practice questions and a 30-mark MCQ test that matches Question 1 of each paper.',
  admit=[('After CMA Intermediate', 'CMA Final and the practical training ICMAI requires, then membership of ICMAI.'),
         ('Groups', 'You can take one group or both groups in a term.')],
  seats='There are no seats or rank lists for passing: everyone who meets the pass marks clears the group.',
  tips=['Question 1 is compulsory: 15 MCQs for 30 marks. Practise them until you can finish in about 40 minutes.',
        'The other 70 marks are written; practise ICMAI\'s model and past question papers under a 3-hour clock.',
        'Costing and management accounting papers are mostly numerical: write working notes clearly.',
        'For Paper 7, use study material for the law and Finance Act ICMAI names for your term.'],
  faq=[('What is the CMA Intermediate exam pattern?', 'Each paper is 3 hours and 100 marks. Question 1 has 15 MCQs of 2 marks each (30 marks), and you answer five more written questions for 70 marks.'),
       ('When were the CMA Intermediate December 2026 exams?', 'From 10 to 17 December 2026, 2:00 pm to 5:00 pm, as per ICMAI\'s time table.'),
       ('How many papers are there in CMA Intermediate?', 'Eight papers in two groups under Syllabus 2022: Papers 5 to 8 in Group I and Papers 9 to 12 in Group II.'),
       ('When is the next CMA Intermediate exam?', 'ICMAI holds the exams in June and December. The June 2027 time table had not been announced on 20 December 2026.')],
  src=[('ICMAI: Intermediate and Final time table, December 2026', ICMAI_DEC26),
       ('ICMAI: Intermediate course curriculum (Syllabus 2022)', ICMAI_CURR),
       ('ICMAI: question papers, June 2026 term', ICMAI_QP)]),
}

ENT.update(_CF.GUIDE)

UPC = [
    dict(d='2026-12-21', end='2026-12-28', when='21–28 Dec 2026 (not 25 Dec), 2:00–5:15 pm', code='CSEXE', event='CS Executive December 2026 (ICSI)', st='official',
         src=['ICSI: CS main examinations time table, December 2026', ICSI_DEC26]),
    dict(d='2027-01-02', end='2027-01-12', when='Group I: 2, 4, 6 Jan · Group II: 8, 10, 12 Jan 2027', code='CAINT', event='CA Intermediate January 2027 (ICAI)', st='official',
         src=['ICAI: Important Announcement, 23 September 2026', ICAI_JAN27]),
]

UPC.extend(_CF.UPC)

COURSE_MAP = [('Chartered Accountancy (CA), second level', 'CA Intermediate', '/ca-intermediate/'),
              ('Company Secretary (CS), second level', 'CS Executive', '/cs-executive/'),
              ('Cost and Management Accountancy (CMA), second level', 'CMA Intermediate', '/cma-intermediate/'),
              ('Chartered Accountancy (CA), final level', 'CA Final', '/ca-final/')]

PAPER_LINKS = {
    'CAFIN': ([('ICAI (official): Final question papers, New Scheme', 'https://boslive.icai.org/education_content.php?p=Question+Papers+New+Scheme&c=final')],
              'ICAI\'s Board of Studies posts the question papers of each Final attempt, with suggested answers.'),
    'CAINT': ([('ICAI (official): Intermediate question papers, New Scheme', 'https://boslive.icai.org/education_content.php?p=Question+Papers+New+Scheme&c=intermediate')],
              'ICAI\'s Board of Studies posts the question papers of each Intermediate attempt, with suggested answers.'),
    'CMAINT': ([('ICMAI (official): question papers by term, Syllabus 2022', ICMAI_QP)],
               'Choose the term, then Syllabus 2022: Intermediate papers are Papers 5 to 12.'),
    'CSEXE': ([], 'ICSI posts past question papers on icsi.edu, but its question paper pages were being moved when we checked on 20 December 2026. Search icsi.edu for "question papers".'),
}

# ------------------------------------------------------------------ study notes (library chapters and books)
READER = [(f'{BOOK[k]}-{f.split("_")[1]}', _title(f), SHORTS[k], [f]) for k in ORDER for f, _, _ in PAPERS[k]]
_CAI_EXTRA = [('cai_p1_detail', 'Paper 1, Detailed Chapter Notes'), ('cai_p2_detail', 'Paper 2, Detailed Chapter Notes'), ('cai_p3a_detail', 'Paper 3A, Detailed Chapter Notes'),
              ('cai_p3b_detail', 'Paper 3B, Detailed Chapter Notes'), ('cai_p4_detail', 'Paper 4, Detailed Chapter Notes'), ('cai_p5_detail', 'Paper 5, Detailed Chapter Notes'),
              ('cai_p6a_detail', 'Paper 6A, Detailed Chapter Notes'), ('cai_p6b_detail', 'Paper 6B, Detailed Chapter Notes')]
_CAI_MODELS = ['cai_p1_model', 'cai_p2_model', 'cai_p3_model', 'cai_p4_model', 'cai_p5_model', 'cai_p6_model']
READER += [(f'ca-intermediate-{f.split("_")[1]}-detailed-notes', _title(f), SHORTS['CAINT'], [f]) for f, _ in _CAI_EXTRA]
READER += [(f'ca-intermediate-{f.split("_")[1]}-model-paper-1', _title(f), SHORTS['CAINT'], [f]) for f in _CAI_MODELS]
_CF_MODELS = ['cafin_p1_model', 'cafin_p2_model', 'cafin_p3_model', 'cafin_p4_model', 'cafin_p5_model']
_CAI_MODELS2 = [f'cai_p{n}_model2' for n in range(1, 7)]
_CF_MODELS2 = [f'cafin_p{n}_model2' for n in range(1, 6)]
READER += [(f'ca-intermediate-{f.split("_")[1]}-model-paper-2', _title(f), SHORTS['CAINT'], [f]) for f in _CAI_MODELS2]
READER += [(f'ca-final-{f.split("_")[1]}-model-paper-2', _title(f), SHORTS['CAFIN'], [f]) for f in _CF_MODELS2]
READER += [('ca-final-p6-practice-cases-4-5', _title('cafin_p6_cases2'), SHORTS['CAFIN'], ['cafin_p6_cases2'])]
READER += [(f'ca-final-{f.split("_")[1]}-model-paper-1', _title(f), SHORTS['CAFIN'], [f]) for f in _CF_MODELS]
WEBBOOKS = [('ca-intermediate', 'CA Intermediate (All Six Papers)', ['CAINT'], None),
            ('cs-executive', 'CS Executive (All Seven Papers)', ['CSEXE'], None),
            ('cma-intermediate', 'CMA Intermediate (All Eight Papers)', ['CMAINT'], None),
            ('ca-final', 'CA Final (All Six Papers)', ['CAFIN'], None)]
WEB_PARTS = {BOOK[k]: [(f'Part {i}: {sec.replace(": ", ", ", 1)}', [f]) for i, (f, sec, _) in enumerate(PAPERS[k], 1)] for k in ORDER}
WEB_PARTS['ca-intermediate'] += [(f'Part {i}: {t}', [f]) for i, (f, t) in enumerate(_CAI_EXTRA, len(PAPERS['CAINT']) + 1)]
WEB_PARTS['ca-intermediate'].append((f'Part {len(WEB_PARTS["ca-intermediate"]) + 1}: Model Papers with Suggested Answers (written part, all six papers)', _CAI_MODELS))
WEB_PARTS['ca-final'].append((f'Part {len(WEB_PARTS["ca-final"]) + 1}: Model Papers with Suggested Answers (written part, Papers 1 to 5)', _CF_MODELS))
WEB_PARTS['ca-intermediate'].append((f'Part {len(WEB_PARTS["ca-intermediate"]) + 1}: Model Paper 2 for all six papers (written part, with suggested answers)', _CAI_MODELS2))
WEB_PARTS['ca-final'].append((f'Part {len(WEB_PARTS["ca-final"]) + 1}: Model Paper 2 for Papers 1 to 5 and IBS Practice Cases 4 and 5', _CF_MODELS2 + ['cafin_p6_cases2']))
WEB_SCOPE = {'ca-final': 'CA Final (New Scheme), all six papers', 'ca-intermediate': 'CA Intermediate (New Scheme), all six papers', 'cs-executive': 'CS Executive (Syllabus 2022), all seven papers',
             'cma-intermediate': 'CMA Intermediate (Syllabus 2022), all eight papers'}
_GROUPS = {'CAFIN': _CF._GROUPS['CAFIN'], 'CAINT': [('Group I', ('cai_p1', 'cai_p2', 'cai_p3a', 'cai_p3b')), ('Group II', ('cai_p4', 'cai_p5', 'cai_p6a', 'cai_p6b'))],
           'CSEXE': [('Group 1', ('csx_p1', 'csx_p2', 'csx_p3', 'csx_p4')), ('Group 2', ('csx_p5', 'csx_p6', 'csx_p7'))],
           'CMAINT': [('Group I', ('cmai_p5', 'cmai_p6', 'cmai_p7', 'cmai_p8')), ('Group II', ('cmai_p9', 'cmai_p10', 'cmai_p11', 'cmai_p12'))]}
OFFICIAL = {k: {g: [sec for f, sec, _ in PAPERS[k] if f in fs] for g, fs in _GROUPS[k]} for k in ORDER}
OFFICIAL_SRC = {'CAFIN': _CF.SYL['officialSrc']['CAFIN'], 'CAINT': ['ICAI: Intermediate syllabus (New Scheme)', ICAI_SYL], 'CSEXE': ['ICSI: Syllabus 2022 document', ICSI_SYL],
                'CMAINT': ['ICMAI: Intermediate course curriculum (Syllabus 2022)', ICMAI_CURR]}
WEB_COVER = {k: {sec: _heads(f) for f, sec, _ in PAPERS[k]} for k in ORDER}

# ------------------------------------------------------------------ 30-mark MCQ tests (CA Inter and CMA Inter only)
_CA_SET = ('ICAI gives 30 marks in every Intermediate paper to case-scenario and case-study based MCQs, with no negative marking; the other 70 marks are written answers. '
           'This test is that MCQ part only: 15 original questions of 2 marks each, built around case scenarios. ICAI does not fix the time for the MCQ part inside the 3-hour paper, '
           'so the 45 minutes here are a suggested pace. It is not a full mock of the 100-mark paper.')
_CMA_SET = ('As in Question 1 of ICMAI\'s Intermediate papers (June 2026): 15 compulsory multiple-choice questions of 2 marks each, 30 marks in all. The other 70 marks of the paper '
            'are written answers, so this is not a full mock of the 100-mark paper. ICMAI does not fix a time for Question 1 inside the 3-hour paper; 40 minutes here is a suggested pace. '
            'ICMAI\'s papers do not mention negative marking, so there is none here.')
_CA_TESTS = [('1', 'Advanced Accounting'), ('2', 'Corporate and Other Laws'), ('3', 'Taxation'), ('4', 'Cost and Management Accounting'), ('5', 'Auditing and Ethics'),
             ('6', 'Financial Management and Strategic Management')]
_CMA_TESTS = [('5', 'Business Laws and Ethics'), ('6', 'Financial Accounting'), ('7', 'Direct and Indirect Taxation'), ('8', 'Cost Accounting'),
              ('9', 'Operations Management and Strategic Management'), ('10', 'Corporate Accounting and Auditing'), ('11', 'Financial Management and Business Data Analytics'),
              ('12', 'Management Accounting')]
MOCKS = ([dict(slug=f'ca-intermediate-paper-{n}-mcq-test-1', code='CAINT', title=f'CA Intermediate Paper {n} ({t}): MCQ Section Test 1', mins=45, sectional=False,
               sections=[('Case-scenario MCQs', f'cai_p{n}', 2, 0, None)],
               marking='+2 for a correct answer, 0 for a wrong or skipped answer: ICAI has no negative marking in Intermediate MCQs.', setting=_CA_SET, qual=None)
          for n, t in _CA_TESTS]
         + [dict(slug=f'ca-intermediate-paper-{n}-mcq-test-2', code='CAINT', title=f'CA Intermediate Paper {n} ({t}): MCQ Section Test 2', mins=45, sectional=False,
                 sections=[('Case-scenario MCQs', f'cai_p{n}_2', 2, 0, None)],
                 marking='+2 for a correct answer, 0 for a wrong or skipped answer: ICAI has no negative marking in Intermediate MCQs.', setting=_CA_SET, qual=None)
            for n, t in _CA_TESTS]
         + [dict(slug=f'cma-intermediate-paper-{n}-mcq-test-1', code='CMAINT', title=f'CMA Intermediate Paper {n} ({t}): Question 1 MCQ Test 1', mins=40, sectional=False,
                 sections=[('Question 1: multiple-choice questions', f'cmai_p{n}', 2, 0, None)],
                 marking='+2 for a correct answer, 0 for a wrong or skipped answer.', setting=_CMA_SET, qual=None)
            for n, t in _CMA_TESTS])


# ------------------------------------------------------------------ marks split (official) and exam tracker
WEIGHT = {
    'CAINT': {'Every paper (ICAI FAQs)': [['Case-scenario and case-study based MCQs', 30, 30], ['Descriptive questions', 70, 70]],
              'Paper 3: Taxation': [['Section A: Income-tax Law', 50, 50], ['Section B: Goods and Services Tax', 50, 50]],
              'Paper 6: Financial Management and Strategic Management': [['Section A: Financial Management', 50, 50], ['Section B: Strategic Management', 50, 50]]},
    'CSEXE': {'Paper 2: Company Law and Practice': [['Part I: Company Law, Principles and Concepts', 60, 60], ['Part II: Company Administration and Meetings', 40, 40]],
              'Paper 3: Setting up of Business, Industrial and Labour Laws': [['Part I: Setting up of Business', 60, 60], ['Part II: Industrial and Labour Laws', 40, 40]],
              'Paper 4: Corporate Accounting and Financial Management': [['Part I: Corporate Accounting', 60, 60], ['Part II: Financial Management', 40, 40]],
              'Paper 5: Capital Market and Securities Laws': [['Part I: Capital Market', 40, 40], ['Part II: Securities Laws', 60, 60]],
              'Paper 6: Economic, Commercial and Intellectual Property Laws': [['Part I: Economic and Commercial Laws', 60, 60], ['Part II: Intellectual Property Laws', 40, 40]],
              'Paper 7: Tax Laws and Practice': [['Part I: Direct Tax', 60, 60], ['Part II: Indirect Tax', 40, 40]]},
    'CMAINT': {'Every paper (June 2026 papers)': [['Question 1: 15 MCQs of 2 marks', 30, 30], ['Five written questions', 70, 70]],
               'Paper 5: Business Laws and Ethics': [['A: Commercial Laws', 30, 30], ['B: Industrial Laws', 15, 15], ['C: Corporate Laws', 40, 40], ['D: Business Ethics', 15, 15]],
               'Paper 6: Financial Accounting': [['A: Accounting Fundamentals', 15, 15], ['B: Accounting for Special Transactions', 10, 10], ['C: Preparation of Financial Statements', 20, 20],
                                                 ['D: Partnership Accounts', 20, 20], ['E: Lease, Branch and Departmental Accounts and others', 15, 15], ['F: Accounting Standards', 20, 20]],
               'Paper 7: Direct and Indirect Taxation': [['A: Direct Taxation', 50, 50], ['B: Indirect Taxation', 50, 50]],
               'Paper 8: Cost Accounting': [['A: Introduction to Cost Accounting', 40, 40], ['B: Methods of Costing', 30, 30], ['C: Cost Accounting Techniques', 30, 30]],
               'Paper 9: Operations Management and Strategic Management': [['A: Operations Management', 60, 60], ['B: Strategic Management', 40, 40]],
               'Paper 10: Corporate Accounting and Auditing': [['A: Corporate Accounting', 50, 50], ['B: Auditing', 50, 50]],
               'Paper 11: Financial Management and Business Data Analytics': [['A: Financial Management', 80, 80], ['B: Business Data Analytics', 20, 20]],
               'Paper 12: Management Accounting': [['A: Introduction', 5, 5], ['B: Activity Based Costing', 10, 10], ['C: Decision Making Tools', 30, 30], ['D: Standard Costing and Variance Analysis', 15, 15],
                                                   ['E: Forecasting, Budgeting and Budgetary Control', 15, 15], ['F: Divisional Performance Measurement', 10, 10], ['G: Responsibility Accounting', 5, 5], ['H: Decision Theory', 10, 10]]},
}
WSRC = {'CAINT': 'Marks per paper and per section as fixed by ICAI for the New Scheme (ICAI FAQs and syllabus).',
        'CSEXE': 'Part-wise marks as printed in ICSI\'s Syllabus 2022 document. ICSI gives no topic-wise split inside each part.',
        'CMAINT': 'Section weightages (per cent) from ICMAI\'s Syllabus 2022 Intermediate curriculum; Question 1 split from ICMAI\'s June 2026 question papers.'}
UPD = {
    'CAINT': dict(updated='20 December 2026', yr='2027', official=['ICAI official website', 'https://www.icai.org'],
                  intro='CA Intermediate January 2027: Group I papers on 2, 4 and 6 January and Group II papers on 8, 10 and 12 January 2027, 3 hours each. Exam forms closed in November 2026. ICAI issues admit cards before the exam on its self-service portal.',
                  stages=[['Exam form', '3 to 16 November 2026, or 19 November with a late fee (closed)', 'done'],
                          ['Admit card', 'Expected before the exam, at eservices.icai.org', 'next'],
                          ['Group I papers', '2, 4 and 6 January 2027', 'next'],
                          ['Group II papers', '8, 10 and 12 January 2027', 'next'],
                          ['Result', 'ICAI announces the result date later', 'wait']],
                  src=[['ICAI: Important Announcement, 23 September 2026', ICAI_JAN27], ['ICAI: Important dates for January 2027 exam forms', ICAI_DATES]]),
    'CSEXE': dict(updated='29 December 2026', yr='2026', official=['ICSI official website', 'https://www.icsi.edu'],
                  intro='CS Executive December 2026 papers were held on 21, 22, 23, 24, 26, 27 and 28 December 2026, from 2:00 pm to 5:15 pm, as per ICSI\'s time table. ICSI will announce the result date later on icsi.edu.',
                  stages=[['E-admit card', 'Released on 10 December 2026', 'done'],
                          ['Papers', '21 to 28 December 2026 (no exam on 25 December; over)', 'done'],
                          ['Result', 'ICSI announces the result date later', 'wait']],
                  src=[['ICSI: CS main examinations time table, December 2026', ICSI_DEC26], ['ICSI official website (latest updates)', 'https://www.icsi.edu']]),
    'CMAINT': dict(updated='20 December 2026', yr='2026', official=['ICMAI official website', 'https://icmai.in'],
                   intro='CMA Intermediate December 2026 exams were held from 10 to 17 December 2026. ICMAI announces the result and the June 2027 time table on icmai.in.',
                   stages=[['Papers', '10 to 17 December 2026, 2:00 pm to 5:00 pm (over)', 'done'],
                           ['Result', 'ICMAI announces the result date later', 'wait'],
                           ['June 2027 exams', 'Time table not announced yet', 'wait']],
                   src=[['ICMAI: Intermediate and Final time table, December 2026', ICMAI_DEC26]]),
}
AWAIT = [dict(code='CSEXE', note='CS Executive December 2026: papers ended on 28 December 2026 as per ICSI\'s time table; the result date has not been announced yet.',
              src=['ICSI: CS main examinations time table, December 2026', ICSI_DEC26]),
         dict(code='CMAINT', note='CMA Intermediate June 2027: ICMAI has not announced the time table yet. The December 2026 exams ended on 17 December.',
              src=['ICMAI: Intermediate and Final time table, December 2026', ICMAI_DEC26])]


CHECKED = {'CAINT': '2026-12-20', 'CSEXE': '2026-12-20', 'CMAINT': '2026-12-20', 'CAFIN': '2026-12-25'}
WEIGHT.update(_CF.WEIGHT)
WSRC.update(_CF.WSRC)
UPD['CAFIN'] = dict(updated='29 December 2026', yr='2027', official=['ICAI official website', 'https://www.icai.org'],
                    intro='CA Final is now held twice a year, in May and November. The next attempt is May 2027: Group I papers on 3, 5 and 7 May and Group II papers on 9, 11 and 13 May 2027, as announced by ICAI in December 2026. Exam forms can be filled from 3 to 16 March 2027, or till 19 March with a ₹600 late fee.',
                    stages=[['Exam form', '3 to 16 March 2027, or till 19 March 2027 with a ₹600 late fee', 'next'],
                            ['Group I papers', '3, 5 and 7 May 2027', 'next'],
                            ['Group II papers', '9, 11 and 13 May 2027', 'next'],
                            ['Result', 'ICAI announces the result date later', 'wait']],
                    src=[['Deccan Herald: ICAI announces CA May 2027 exam dates', 'https://www.deccanherald.com/education/ca-may-2027-exams-icai-announces-dates-for-foundation-intermediate-and-final-exams-4263601'], ['Careers360 (report): CA May 2027 exam dates and timings', _CF.C360_MAY27], ['ICAI: examination announcements', _CF.ICAI_EXAMS]])
_CF_SET = ('ICAI gives 30 marks in Final Papers 1 to 5 to case-scenario and case-study based MCQs, with no negative marking; the other 70 marks are written answers. '
           'This test is that MCQ part only: 15 original questions of 2 marks each, built around case scenarios. Reports of the November 2026 papers mention a different split (23 MCQs of 1 or 2 marks); follow ICAI\'s announcement for your attempt. '
           'The 45 minutes here are a suggested pace, not ICAI\'s timing.')
_CF6_SET = ('Paper 6 (Integrated Business Solutions) is a 4-hour open-book paper of five case studies of 25 marks, of which you answer four; 40% of each case is MCQs (ICAI BoS, 14 January 2024). '
            'This test practises the MCQ part only: 15 original questions of 2 marks each on three short cases.')
MOCKS += [dict(slug=f'ca-final-paper-{n}-mcq-test-1', code='CAFIN', title=f'CA Final Paper {n} ({t}): MCQ Section Test 1', mins=45, sectional=False,
               sections=[('Case-scenario MCQs', f'cafin_p{n}', 2, 0, None)],
               marking='+2 for a correct answer, 0 for a wrong or skipped answer: ICAI has no negative marking in Final MCQs.', setting=(_CF6_SET if n == '6' else _CF_SET), qual=None)
          for n, t in [('1', 'Financial Reporting'), ('2', 'Advanced Financial Management'), ('3', 'Advanced Auditing'), ('4', 'Direct Tax Laws and International Taxation'),
                       ('5', 'Indirect Tax Laws'), ('6', 'Integrated Business Solutions')]]
MOCKS += [dict(m, slug=m['slug'].replace('-test-1', '-test-2'), title=m['title'].replace('Test 1', 'Test 2'),
               sections=[(m['sections'][0][0], m['sections'][0][1] + '_2') + tuple(m['sections'][0][2:])])
          for m in list(MOCKS) if m['code'] == 'CAFIN' and m['slug'].endswith('-test-1')]


def hook(g):
    """Called from build.py right after entrance_data is imported."""
    g['ENT'].update(ENT)
    g['PG_ORDER'].extend(ORDER)
    g['ENT_UPC'].extend(UPC)
    g['PG_COURSE_MAP'].extend(COURSE_MAP)
    g['PG_OTHERS'][:] = [o for o in g['PG_OTHERS'] if not o[0].startswith('CA, CS and CMA')]
    g['Q'].extend(questions())
    g['EXSUBJ'].update(EXSUBJ)
    g['EXTOP'].update(EXTOP)
    g['AWAIT'].extend(AWAIT)
    for k in ORDER:
        g['S'].setdefault(k, {}).update(official=OFFICIAL[k], officialSrc=OFFICIAL_SRC[k], weight=WEIGHT[k], wsrc=WSRC[k])
        g['UPD'][k] = UPD[k]
        g['G'].setdefault(k, {}).update(papers=list(PAPER_LINKS[k][0]), papersNote=PAPER_LINKS[k][1])
        g['WEBBOOK_OF'][k] = BOOK[k]
        g['BOOKS'][k] = f'/study-material/{BOOK[k]}/'
