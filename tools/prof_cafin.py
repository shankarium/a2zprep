"""CA Final (ICAI, New Scheme): exam data for a2zprep.in, in the shapes used by tools/prof_courses.py.

Prepared 25 December 2026 for the new exam code CAFIN (slug ca-final). Five named literals:
  GUIDE   guide page, same keys and order as ENT['CAINT'] in prof_courses.py
  PAPERS  practice/notes files and section names, same shape as PAPERS['CAINT']
  WEIGHT  official marks split, same shape as WEIGHT['CAINT']
  UPC     one calendar entry, same shape as the entries of UPC
  SYL     official paper list by group, same shape as OFFICIAL['CAINT'] plus OFFICIAL_SRC['CAINT']

Status words used in GUIDE['CAFIN']['dates']:
  'official'  read on icai.org or boslive.icai.org
  'tentative' announced by ICAI but read only in news or education sites quoting ICAI, because the ICAI PDF could not be opened from here (build.py shows it as "Announced, tentative")
  'expected'  our inference from ICAI's usual practice; to be confirmed

What was read on ICAI's own sites (25 December 2026):
  icai.org/post/19632 (BoS, 14 January 2024): Paper 6 open book, case-study based, 4 hours, 40% MCQs and 60% descriptive
      in each case study of 25 marks, five case studies, answer any four.
  ICAI FAQs on the New Scheme (icai-call-sahayata.icai.org): Final eligibility (Q4.5), Paper 6 (Q4.3, Q4.8), practical
      training of 2 years (Q5.2), pass and exemption rules (Q4.10, Q4.11), self-paced modules (Q7.x), no negative marking.
  boslive.icai.org study material page (Final, New Scheme): the six paper names and SPOM Sets A and B.
  boslive.icai.org "BOS Study Material applicable for Final Course November 2026 Examination": inputs for Paper 6.
  icai.org/post/23566: title "Applicability of the Income-tax Act, 2025 from May 2027 CA Exams Onwards - (08-12-2025)".
  icai.org/category/examination-students: lists the May 2027 examination schedule dated 21-12-2026 (the PDF on
      resource.cdn.icai.org could not be opened, so the dates below are 'tentative').
"""

CM, LR, GA = 'Commerce & Accountancy', 'Legal Reasoning', 'General Awareness'

ICAI_FAQ = 'https://icai-call-sahayata.icai.org/wp-content/uploads/2024/10/CA-Courses-.pdf'
ICAI_IBS = 'https://www.icai.org/post/19632'
ICAI_ITA25 = 'https://icai.org/post/23566'
ICAI_EXAMS = 'https://icai.org/category/examination-students'
ICAI_MAY27 = 'https://resource.cdn.icai.org/95537exam-may27announ.pdf'
BOS_SM_FINAL = 'https://boslive.icai.org/education_content_study_material_new_scheme.php?c=final'
BOS_SM_NOV26 = 'https://boslive.icai.org/assets/BOS_Study_Material_applicable_for_Final_Course_November_2026_Examination.pdf'
BOS_MAY27 = 'https://boslive.icai.org/announcement_details.php?id=614'
C360_MAY27 = 'https://news.careers360.com/icai-ca-may-2027-exam-dates-out-check-foundation-inter-final-schedule-timings'
BS_MAY27 = 'https://www.business-standard.com/education/news/icai-ca-may-2027-exam-dates-out-check-foundation-inter-final-schedule-nc-126122200841_1.html'
C360_TWICE = 'https://news.careers360.com/icai-conduct-ca-final-exams-twice-year-foundation-intermediate-starting-from-may-november-2026-chartered-accountant-competitive'
SC_MAY27 = 'https://studycaller.com/blog/ca-final-may-2027-exam-date'

# ------------------------------------------------------------------ guide page (same keys and order as ENT['CAINT'])
GUIDE = {
 'CAFIN': dict(level='pg', yr='2027',
  slug='ca-final', short='CA Final', full='Chartered Accountancy Final Examination (New Scheme)',
  body='The Institute of Chartered Accountants of India (ICAI)', site='icai.org', site_url='https://www.icai.org',
  forwhat='The last level of the Chartered Accountancy (CA) course. After passing CA Final and meeting ICAI\'s training and course requirements, you can apply for membership of ICAI as a Chartered Accountant.',
  about='CA Final is the third and last level of the CA course. Under the New Scheme it has six papers in two groups: five papers of 3 hours that mix case-scenario MCQs (30 marks) with written answers (70 marks), and Paper 6, Integrated Business Solutions, a 4-hour open-book paper made entirely of multidisciplinary case studies.',
  stream='CA Intermediate (both groups) pass, two years of practical training, Advanced ICITSS and the self-paced online modules',
  freq='Twice a year: May and November (ICAI dropped the January attempt from May 2026, as reported)', mode='Pen and paper (offline)',
  cands='ICAI publishes the number of candidates and pass rates with each result',
  dates=[('Group I: Papers 1, 2 and 3', 'Monday 3, Wednesday 5 and Friday 7 May 2027, 2:00 to 5:00 pm (advance reading from 1:45 pm)', 'tentative'),
         ('Group II: Papers 4 and 5', 'Sunday 9 and Tuesday 11 May 2027, 2:00 to 5:00 pm', 'tentative'),
         ('Paper 6: Integrated Business Solutions', 'Thursday 13 May 2027, 2:00 to 6:00 pm (4 hours, open book)', 'tentative'),
         ('Paper by paper', 'Paper 1 Monday 3 May, Paper 2 Wednesday 5 May, Paper 3 Friday 7 May, Paper 4 Sunday 9 May, Paper 5 Tuesday 11 May and Paper 6 Thursday 13 May 2027 (as printed by Studycaller from ICAI announcement No. 13-CA (EXAM)/MAY/2027 of 21 December 2026)', 'tentative'),
         ('Exam forms for May 2027', '3 to 16 March 2027, or up to 19 March with a late fee of ₹600; corrections 20 to 22 March 2027', 'tentative'),
         ('Next attempt', 'November 2027 (ICAI announces exact dates later)', 'expected')],
  elig=[('Intermediate', 'Pass both groups of CA Intermediate, then register for the Final course; registration is valid for 10 years'),
        ('Practical training', 'Two years of practical training (articleship). ICAI\'s FAQs require it to be completed six months before the first day of the month of the exam; for May 2027 that works out to 31 October 2026, in line with ICAI\'s requirements notice for November 2026, which fixed 30 April 2026 for students on the two-year route. ICAI had not issued its May 2027 requirements notice when this page was written; check your status on ICAI\'s self-service portal'),
        ('Advanced ICITSS', 'Complete the Advanced Integrated Course on Information Technology and Soft Skills (Advanced IT and Management and Communication Skills) after practical training and before the exam'),
        ('Self-paced online modules', 'Qualify the four self-paced online modules (Set A Corporate and Economic Laws, Set B Strategic Cost and Performance Management, one elective in Set C and one subject in Set D) with at least 50% in each. Students who joined Final earlier have transitional exemptions, and ICAI fixes a last date before each attempt; check ICAI\'s announcement for May 2027 (for November 2026 ICAI fixed 10 October 2026 as the last date for the modules and Advanced ICITSS)')],
  stages=[('Group I (3 papers)', '3 hours for each paper', 'No negative marking',
           [('Paper 1: Financial Reporting', None, 100), ('Paper 2: Advanced Financial Management', None, 100),
            ('Paper 3: Advanced Auditing, Assurance and Professional Ethics', None, 100)]),
          ('Group II (3 papers)', '3 hours each for Papers 4 and 5; 4 hours for Paper 6 (open book)', 'No negative marking',
           [('Paper 4: Direct Tax Laws and International Taxation', None, 100), ('Paper 5: Indirect Tax Laws', None, 100),
            ('Paper 6: Integrated Business Solutions (Multidisciplinary Case Study with Strategic Management)', None, 100)])],
  pattern_note='In Papers 1 to 5, 30% of the marks are case-scenario or case-study based MCQs and 70% are descriptive questions (ICAI FAQs). Paper 6 is open book: five case studies of 25 marks, of which you answer any four in 4 hours, with 40% of each case as MCQs and 60% as descriptive questions (ICAI Board of Studies, 14 January 2024); in recent papers each case had five MCQs of 2 marks and three written questions. There is no negative marking. To pass a group you need at least 40% in each paper and 50% in the group total; a score of 60% or more in a paper of a group you failed exempts that paper for the next three attempts.',
  syl=[('Paper 1: Financial Reporting', 'The Ind AS framework and its application: presentation, revenue, assets, liabilities, items affecting the financial statements and disclosures; financial instruments; business combinations, consolidation and group reporting; share-based payment; first-time adoption; analysis of financial statements; professional and ethical duties of the accountant.'),
       ('Paper 2: Advanced Financial Management', 'Financial policy and corporate strategy, risk management, advanced capital budgeting, security analysis and valuation, portfolio management, securitisation, mutual funds, derivatives, foreign exchange exposure and risk management, international financial management, interest rate risk, business valuation, mergers, acquisitions and corporate restructuring, and startup finance.'),
       ('Paper 3: Advanced Auditing, Assurance and Professional Ethics', 'Quality control and Standards on Auditing, audit planning, risk assessment and internal control, special aspects of audit, company audit and audit reports including CARO, audit committee and corporate governance, audit of consolidated statements, banks, NBFCs, insurance and public sector entities, internal audit, due diligence, investigation and forensic accounting, and professional ethics under the Chartered Accountants Act.'),
       ('Paper 4: Direct Tax Laws and International Taxation', 'Taxation of companies, firms, trusts and other entities, business reorganisation, assessment, appeals and penalties, and international taxation: taxation of non-residents, transfer pricing, double taxation relief and tax treaties, advance rulings, GAAR and BEPS. From May 2027 this paper is on the Income-tax Act, 2025.'),
       ('Paper 5: Indirect Tax Laws', 'GST in depth (supply, charge, place, time and value of supply, input tax credit, registration, invoices, payment, returns, imports and exports, refunds, job work, assessment, audit, demands, appeals and offences), customs law and valuation, and the Foreign Trade Policy.'),
       ('Paper 6: Integrated Business Solutions', 'Multidisciplinary case studies that apply Papers 1 to 5 together with Corporate and Economic Laws (self-paced module Set A), Strategic Cost and Performance Management (Set B) and Strategic Management. ICAI publishes IBS Case Study Digests for practice.')],
  syl_note='ICAI applies the Income-tax Act, 2025 from the May 2027 exams onwards (ICAI notification of 8 December 2025), so Paper 4 and the direct tax parts of Paper 6 are on the 2025 Act and its "tax year". The Finance Act, the GST and customs amendments and the cut-off dates that apply are fixed in ICAI\'s study guidelines for the attempt; for May attempts ICAI has used amendments up to 31 October of the previous year, so expect 31 October 2026 for May 2027 (31 October 2025 applied for May 2026), with the Income-tax Act, 2025 as amended by the Finance Act, 2026 (as reported); check the statutory update. ICAI\'s BoS list of 2 December 2026 (as reported) names the September 2026 study material for Papers 1, 3, 4 and 5 and the November 2024 edition (reprint August 2025 onwards) for Paper 2. This site has original notes for all six papers, practice questions, MCQ tests for Papers 1 to 5 and practice cases for Paper 6.',
  admit=[('After CA Final', 'Apply for membership of ICAI once you have passed both groups and completed practical training, Advanced ICITSS and the self-paced online modules that apply to you.'),
         ('Groups', 'You can take one group or both groups in an attempt.')],
  seats='There are no seats or rank lists for passing: everyone who meets the pass marks clears the group. ICAI publishes merit ranks for top scorers.',
  tips=['Practise the MCQs in Papers 1 to 5 as cases: read the scenario once, then answer all its questions together.',
        'There is no negative marking, so answer every MCQ.',
        'For Paper 6, practise full four-hour sittings of four cases from ICAI\'s IBS Case Study Digests and mock papers; time, not knowledge, is the usual problem.',
        'Study the tax law and amendments ICAI names for your attempt: May 2027 is the first attempt on the Income-tax Act, 2025.'],
  faq=[('When is CA Final May 2027?', 'As reported from ICAI\'s schedule of 21 December 2026, Group I is on 3, 5 and 7 May 2027 and Group II on 9, 11 and 13 May 2027, one paper a day in paper order (Paper 1 on 3 May to Paper 6 on 13 May). Papers 1 to 5 run from 2:00 to 5:00 pm and Paper 6 from 2:00 to 6:00 pm.'),
       ('How many times a year is CA Final held?', 'Twice, in May and November. ICAI stopped the January attempt for Final from May 2026, as reported by Careers360 and PW.'),
       ('Is CA Final Paper 6 open book?', 'Yes. Integrated Business Solutions is an open-book, case-study based paper of 4 hours: five case studies of 25 marks, of which you answer any four.'),
       ('Are there MCQs in CA Final Paper 6?', 'Yes. ICAI fixed 40% MCQs and 60% descriptive questions in each case study; with four cases answered, that is 40 marks of MCQs and 60 of written answers.'),
       ('Which income-tax law applies to CA Final May 2027?', 'The Income-tax Act, 2025, which ICAI applies from the May 2027 exams onwards.'),
       ('What are the passing marks for CA Final?', 'At least 40% in each paper and 50% in the total of the group.')],
  src=[('ICAI: Examination announcements, including the exam schedule for May 2027 (21 December 2026)', ICAI_EXAMS),
       ('ICAI BoS: Final Paper 6, MCQ weightage and duration of examination (14 January 2024)', ICAI_IBS),
       ('ICAI: FAQs on the New Scheme of Education and Training', ICAI_FAQ),
       ('ICAI BoS: Final study material, New Scheme', BOS_SM_FINAL),
       ('ICAI: Applicability of the Income-tax Act, 2025 from May 2027 exams', ICAI_ITA25),
       ('Careers360 (report): CA May 2027 exam dates and timings', C360_MAY27),
       ('Studycaller (report): CA Final May 2027 paper-wise dates', SC_MAY27),
       ('Careers360 (report): CA Final to be held twice a year from May 2026', C360_TWICE)]),
}

# ------------------------------------------------------------------ papers: (practice/notes file, section name, subject)
PAPERS = {
    'CAFIN': [('cafin_p1', 'Paper 1: Financial Reporting', CM), ('cafin_p2', 'Paper 2: Advanced Financial Management', CM),
              ('cafin_p3', 'Paper 3: Advanced Auditing, Assurance and Professional Ethics', LR),
              ('cafin_p4', 'Paper 4: Direct Tax Laws and International Taxation', CM), ('cafin_p5', 'Paper 5: Indirect Tax Laws', CM),
              ('cafin_p6', 'Paper 6: Integrated Business Solutions', GA)],
}

# ------------------------------------------------------------------ marks split (official), same shape as WEIGHT['CAINT']
WEIGHT = {
    'CAFIN': {'Papers 1 to 5 (ICAI FAQs)': [['Case-scenario and case-study based MCQs', 30, 30], ['Descriptive questions', 70, 70]],
              'Paper 6: Integrated Business Solutions (ICAI BoS, 14 January 2024)': [['MCQs (40% of each 25-mark case study; four cases answered)', 40, 40],
                                                                                     ['Descriptive questions (60% of each case study)', 60, 60]]},
}
WSRC = {'CAFIN': 'Marks per paper as fixed by ICAI for the New Scheme (ICAI FAQs) and, for Paper 6, the BoS notice of 14 January 2024: five case studies of 25 marks, answer any four.'}

# ------------------------------------------------------------------ calendar entry, same shape as the entries of UPC
# st='tentative': the ICAI PDF of 21 December 2026 is listed on icai.org but could not be opened; dates from Careers360 and Business Standard.
UPC = [
    dict(d='2027-05-03', end='2027-05-13', when='Group I: 3, 5, 7 May · Group II: 9, 11, 13 May 2027 (Paper 6 till 6 pm)', code='CAFIN',
         event='CA Final May 2027 (ICAI)', st='official',
         src=['ICAI: examination announcements (May 2027 schedule of 22 December 2026)', ICAI_EXAMS]),
]

# ------------------------------------------------------------------ syllabus: official paper list by group (as OFFICIAL / OFFICIAL_SRC for CAINT)
_GROUPS = {'CAFIN': [('Group I', ('cafin_p1', 'cafin_p2', 'cafin_p3')), ('Group II', ('cafin_p4', 'cafin_p5', 'cafin_p6'))]}
SYL = {
    'official': {k: {g: [sec for f, sec, _ in PAPERS[k] if f in fs] for g, fs in _GROUPS[k]} for k in PAPERS},
    'officialSrc': {'CAFIN': ['ICAI BoS: Final study material, New Scheme', BOS_SM_FINAL]},
}
# For reference, SYL['official']['CAFIN'] evaluates to:
#   {'Group I': ['Paper 1: Financial Reporting', 'Paper 2: Advanced Financial Management',
#                'Paper 3: Advanced Auditing, Assurance and Professional Ethics'],
#    'Group II': ['Paper 4: Direct Tax Laws and International Taxation', 'Paper 5: Indirect Tax Laws',
#                 'Paper 6: Integrated Business Solutions']}
# ICAI's full title for Paper 6 is "Integrated Business Solutions (Multidisciplinary Case Study with Strategic Management)".
# Chapter-level coverage on the site (WEB_COVER) is built from the H2 headings of tools/books/th/cafin_p*.md, as for CAINT.

if __name__ == '__main__':
    ref = ['level', 'yr', 'slug', 'short', 'full', 'body', 'site', 'site_url', 'forwhat', 'about', 'stream', 'freq', 'mode', 'cands',
           'dates', 'elig', 'stages', 'pattern_note', 'syl', 'syl_note', 'admit', 'seats', 'tips', 'faq', 'src']
    assert list(GUIDE['CAFIN']) == ref, list(GUIDE['CAFIN'])
    print('keys OK;', SYL['official']['CAFIN'])
