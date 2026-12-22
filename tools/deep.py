"""Deeper sections for the 30 most-used exam pages, and the 'latest update' box for every exam page.

Facts come from tools/data.json (already sourced) plus the tables below, each with its source.
Advice text (PLAN) is A2Z Prep's own and follows from the exam pattern. Checked 22 Dec 2026.
"""
import html, re

e = lambda s: html.escape(str(s), quote=True)

TOP30 = ['CGL', 'CHSL', 'MTS', 'GD', 'CPO', 'DPC', 'NTPC', 'GRPD', 'ALP', 'IBPSPO', 'IBPSCL', 'SBIPO', 'SBICL', 'IBPSRRB', 'UPSC', 'NDA', 'CDS', 'CTET', 'AGNI', 'UPPC',
         'BPSC', 'KLDC', 'KLDEG', 'TNG4', 'MPSCC', 'WBCS', 'NEET', 'JEEM', 'CUET', 'UGCNET']

CP = lambda slug, name: (f'Career Power: {name}', f'https://www.careerpower.in/{slug}.html')
# ---- vacancies by year: code -> (rows, note, sources)
TREND = {
    'CGL': ([('2026', '10,731'), ('2025', '14,582'), ('2024', '18,174'), ('2023', '8,415'), ('2022', '37,409'), ('2021', '7,621'), ('2020', '7,035'), ('2019', '8,428'), ('2018', '11,271'), ('2017', '9,276')],
            'SSC first announced 12,256 posts for 2026 and later revised the number to 10,731. 2022 was an exception; most years fall between about 7,000 and 18,000.', [CP('ssc-cgl', 'SSC CGL 2026')]),
    'CHSL': ([('2026', '2,536'), ('2025', '3,131'), ('2024', '3,712')], 'Posts have fallen two years in a row. With the same paper, fewer posts usually push the cut-off up.', [CP('ssc-chsl', 'SSC CHSL 2026')]),
    'GD': ([('2026', '25,487'), ('2025', '53,690'), ('2024', '46,617'), ('2022', '50,187'), ('2021', '25,271')], 'The number for the 2027 recruitment has not been announced.', [CP('ssc-gd', 'SSC GD Constable')]),
    'CPO': ([('2026', '1,871'), ('2025', '3,073'), ('2024', '5,308'), ('2023', '1,876'), ('2022', '4,300'), ('2021', '1,564'), ('2019', '2,745')], '2026 includes 234 posts of the new CISF Sub-Inspector (Fire).',
            [('Oliveboard: SSC CPO vacancies by year', 'https://www.oliveboard.in/blog/?p=251560'), ('Oliveboard: SSC CPO 2026 vacancy', 'https://www.oliveboard.in/blog/ssc-cpo-vacancy-2026/')]),
    'NTPC': ([('2026 (CEN 06 and 07/2026)', '5,236'), ('2025 (CEN 06 and 07/2025)', '8,868'), ('2024', '11,558'), ('2019', '35,281')], 'Graduate and 12th-level posts together. In 2026 there are 3,548 graduate posts and 1,688 12th-level posts.', [CP('rrb-ntpc', 'RRB NTPC 2026')]),
    'GRPD': ([('2026–27 (approved, notice awaited)', '35,600'), ('CEN 09/2025', '22,195'), ('CEN 08/2024', '32,438'), ('2019', '1,03,769')], 'The Railway Board approved 35,600 Level-1 posts on 18 December 2026. The detailed notice (CEN) is still awaited, and job portals expect it in January 2027.',
             [CP('rrb-group-d', 'RRB Group D'), ('Careerindia: 35,600 posts approved', 'https://www.careerindia.com/news/rrb-group-d-vacancy-2026-27-35-600-posts-approved-check-details-070365.html')]),
    'ALP': ([('2026 (raised from 11,127)', '14,627'), ('2025', '9,970'), ('2024', '18,799'), ('2018', '27,795')], 'Vacancies were raised by a corrigendum after CBT 1, which has happened in several railway recruitments.',
            [('Career Power: RRB ALP vacancy trend', 'https://www.careerpower.in/blog/rrb-alp-vacancy-2026-27'), ('Shiksha: RRB ALP', 'https://www.shiksha.com/exams/rrb-alp-exam-result')]),
    'IBPSPO': ([('2026', '7,565'), ('2025', '6,189'), ('2024', '5,973'), ('2023', '3,284'), ('2022', '8,432')], 'IBPS often adds posts after the first notice as more banks report theirs.', [CP('ibps-po', 'IBPS PO 2026')]),
    'IBPSCL': ([('2026 (after revision)', '11,663'), ('2026 (first notice)', '11,403')], 'The revision of 29 September 2026 added 260 posts.', [CP('ibps-clerk', 'IBPS Clerk 2026')]),
    'SBIPO': ([('2026', '1,500'), ('2025', '541'), ('2024', '600'), ('2023', '2,000'), ('2022', '1,673'), ('2021', '2,056'), ('2020', '2,000'), ('2019', '2,000'), ('2018', '2,000'), ('2017', '2,313')], 'After two small years, 2026 returned close to the usual 1,500 to 2,000 posts.', [CP('sbi-po', 'SBI PO')]),
    'SBICL': ([('2026: regular posts', '7,680'), ('2026: backlog posts in the same notice', '2,086'), ('2025: total including backlog', '6,589')], 'Many posts in the backlog table are for ex-servicemen, so the open competition is mainly for the 7,680 regular posts. Some reports show 9,124 because they count only part of the backlog.',
              [('Shiksha: SBI Clerk vacancy', 'https://www.shiksha.com/exams/sbi-clerk-exam-vacancies'), ('PracticeMock: SBI Clerk vacancies', 'https://www.practicemock.com/blog/sbi-clerk-vacancies/')]),
}
# ---- where the posts are this year: code -> (title, head, rows, note, sources)
SPLIT = {
    'NTPC': ('Post-wise vacancies 2026', ('Post', 'Vacancies'), [('Goods Train Manager (graduate)', '2,750'), ('Senior Clerk cum Typist (graduate)', '371'), ('Junior Accounts Assistant cum Typist (graduate)', '300'), ('Chief Commercial cum Ticket Supervisor (graduate)', '127'),
              ('Commercial cum Ticket Clerk (12th)', '700'), ('Junior Clerk cum Typist (12th)', '600'), ('Accounts Clerk cum Typist (12th)', '200'), ('Trains Clerk (12th)', '188')], 'More than three in four graduate posts are for Goods Train Manager, a running job with night duty. Set your post preference with that in mind.', [CP('rrb-ntpc', 'RRB NTPC 2026')]),
    'GRPD': ('Post-wise vacancies approved for 2026–27', ('Post', 'Vacancies'), [('Track Maintainer', '14,000'), ('Pointsman', '12,000'), ('Assistant (S&T)', '3,000'), ('Assistant (C&W)', '1,300'), ('Assistant (Workshop)', '1,300'), ('Other assistant and support posts (10 categories)', '4,000')], 'Track Maintainer and Pointsman make up nearly three in four posts. Both are outdoor jobs.', [CP('rrb-group-d', 'RRB Group D')]),
    'IBPSPO': ('Bank-wise vacancies 2026', ('Bank', 'Vacancies'), [('Bank of Baroda', '1,900'), ('Canara Bank', '1,500'), ('Bank of Maharashtra', '1,100'), ('Indian Bank', '650'), ('Indian Overseas Bank', '550'), ('Punjab National Bank', '504'), ('Bank of India', '500'), ('Central Bank of India', '500'), ('UCO Bank', '200'), ('Punjab & Sind Bank', '161')], 'Union Bank of India had not reported its posts when this table was published, so the total can still rise.', [CP('ibps-po', 'IBPS PO 2026')]),
    'IBPSCL': ('States with the most posts in 2026', ('State', 'Vacancies'), [('Uttar Pradesh', '1,752'), ('Karnataka', '1,458'), ('Maharashtra', '1,062'), ('West Bengal', '951'), ('Gujarat', '761'), ('Tamil Nadu', '698'), ('Madhya Pradesh', '576'), ('Bihar', '491'), ('Punjab', '487'), ('Delhi', '421')], 'You can apply for one state only, and the cut-off is state-wise. You must know the local language of the state you choose. Kerala has 121 posts.', [CP('ibps-clerk', 'IBPS Clerk 2026')]),
    'SBIPO': ('Category-wise vacancies 2026', ('Category', 'Vacancies'), [('General (UR)', '588'), ('OBC', '390'), ('SC', '234'), ('EWS', '144'), ('ST', '144')], 'The SC and ST figures include 54 backlog posts.', [CP('sbi-po', 'SBI PO')]),
    'SBICL': ('Category-wise regular vacancies 2026', ('Category', 'Vacancies'), [('General', '3,253'), ('OBC', '1,716'), ('SC', '1,114'), ('ST', '837'), ('EWS', '760')], 'You apply for one state or union territory and must know its local language.', [('HelloBanker: SBI Clerk 2026 vacancies', 'https://hellobanker.in/?p=87230')]),
}
SSC_FEE = [('General, OBC and EWS men', '₹100'), ('Women (all categories)', 'No fee'), ('SC, ST, PwBD and ex-servicemen', 'No fee')]
RRB_FEE = [('General, OBC and EWS', '₹500; ₹400 comes back after you appear in the first computer-based test'), ('SC, ST, women, ex-servicemen, transgender, minority and economically backward candidates', '₹250; refunded after you appear in the first computer-based test')]
RRB_FN = 'Refunds go to the bank account you give in the form, less bank charges. You get no refund if you do not write the first test.'
FEE = {
    'CGL': (SSC_FEE, '', CP('ssc-cgl', 'SSC CGL 2026')), 'CHSL': (SSC_FEE, 'Correcting a submitted form costs ₹200 the first time and ₹500 the second time.', CP('ssc-chsl', 'SSC CHSL 2026')),
    'MTS': (SSC_FEE, '', CP('ssc-mts', 'SSC MTS')), 'GD': ([('General, OBC and EWS men', '₹100'), ('Women (all categories)', 'No fee'), ('SC, ST and ex-servicemen', 'No fee')], '', CP('ssc-gd', 'SSC GD Constable')),
    'CPO': ([('General, OBC and EWS men', '₹100'), ('Women (all categories)', 'No fee'), ('SC, ST and eligible ex-servicemen', 'No fee')], '', ('PW: SSC CPO 2026 notification', 'https://www.pw.live/ssc/exams/ssc-cpo-2026-notification-jaari')),
    'NTPC': (RRB_FEE, RRB_FN, CP('rrb-ntpc', 'RRB NTPC 2026')), 'GRPD': (RRB_FEE, RRB_FN + ' These are the rules of the last recruitment; the new notice will confirm them.', CP('rrb-group-d', 'RRB Group D')),
    'ALP': (RRB_FEE, RRB_FN, ('Adda247: RRB ALP 2026 notification', 'https://www.adda247.com/jobs/rrb-alp-notification-2026-out/')),
    'IBPSPO': ([('General, OBC and EWS', '₹850'), ('SC, ST and PwBD', '₹175')], 'The fee is not refunded.', CP('ibps-po', 'IBPS PO 2026')), 'IBPSCL': ([('General, OBC and EWS', '₹850'), ('SC, ST and PwBD', '₹175')], 'The fee is not refunded.', CP('ibps-clerk', 'IBPS Clerk 2026')),
    'SBIPO': ([('General, OBC and EWS', '₹750'), ('SC, ST and PwBD', 'No fee')], 'The fee is not refunded.', CP('sbi-po', 'SBI PO')),
    'SBICL': ([('General, OBC and EWS', '₹750'), ('SC, ST, PwBD and ex-servicemen', 'No fee')], 'The fee is not refunded.', ('PW: SBI Clerk 2026', 'https://www.pw.live/banking/exams/sbi-clerk-2025')),
    'NDA': ([('General, OBC and EWS men', '₹100'), ('Women, SC, ST and eligible wards of JCOs, NCOs and ORs', 'No fee')], '', ('Careerindia: NDA and CDS 2027 notification', 'https://www.careerindia.com/tips/upsc-nda-cds-2027-notification-application-eligibility-exam-date-011-69651.html')),
    'CDS': ([('General, OBC and EWS men', '₹200'), ('Women, SC and ST', 'No fee')], '', ('Careerindia: NDA and CDS 2027 notification', 'https://www.careerindia.com/tips/upsc-nda-cds-2027-notification-application-eligibility-exam-date-011-69651.html')),
}
# ---- cut-offs over the years: code -> (title, head, rows, note, sources)
CUTS = {
    'UPSC': ('Prelims cut-off over the years (General, GS Paper I, out of 200)', ('Year', 'Cut-off'), [('2025', '92.66'), ('2024', '87.98'), ('2023', '75.41'), ('2020', '92.51')], 'The 2023 cut-off was low because the paper was hard. Aim for 100 or more in practice so that one tough paper does not end your year.',
             [('Vision IAS: past prelims cut-offs', 'https://visionias.in/blog/upsc-news/upsc-prelims-2026-expected-cut-off-and-past-years-official-cut-offs'), ('StudyIQ: UPSC cut-off', 'https://www.studyiq.com/articles/upsc-cut-off')]),
    'NDA': ('NDA cut-offs over the years', ('Exam', 'Written (out of 900)', 'Final (out of 1800)'), [('NDA II 2024', '305', '673'), ('NDA I 2024', '291', '654'), ('NDA II 2023', '292', '656'), ('NDA I 2023', '301', '664'), ('NDA I 2022', '360', '720')], 'You must also reach the minimum in each paper: 25% in most of these exams and 20% in NDA I 2024. The written cut-off only gets you to the SSB; the final list adds 900 SSB marks.',
            [('Careers360: NDA cut-off', 'https://competition.careers360.com/articles/nda-cut-off'), ('Prepp: NDA cut-off trend', 'https://prepp.in/nda-exam/cutoff'), ('UPSC (official): NDA I 2023 cut-off', 'https://upsc.gov.in/sites/default/files/CutOff-NDA-I-23-engl-301023.pdf')]),
    'NEET': ('NEET UG qualifying marks over the years (out of 720)', ('Year', 'General and EWS (50th percentile)', 'OBC, SC, ST (40th percentile)'), [('2026', '213', '177'), ('2025', '144', '113'), ('2024 (before revision)', '162', '127'), ('2023', '137', '107')], 'These are the lowest qualifying marks. Qualifying only makes you eligible for counselling; a government MBBS seat needs a far higher score.',
             [('Careers360: NEET UG 2026 cut-offs', 'https://news.careers360.com/neet-ug-2026-cut-offs-rise-category-wise-cut-offs-general-obc-sc-st-mcc-counselling'), ('Careers360: NEET qualifying marks', 'https://medicine.careers360.com/articles/neet-qualifying-marks')]),
    'JEEM': ('JEE Main cut-off for JEE Advanced over the years (percentile)', ('Year', 'General', 'EWS', 'OBC-NCL', 'SC', 'ST'), [('2026', '93.41', '82.42', '80.92', '63.92', '52.02'), ('2025', '93.10', '80.38', '79.43', '61.15', '47.90'), ('2024', '93.24', '81.33', '79.68', '60.09', '46.70'), ('2023', '90.78', '75.62', '73.61', '51.98', '37.23'), ('2022', '88.41', '63.11', '67.01', '43.08', '26.78')],
             'This is the bar for writing JEE Advanced, not for an NIT seat. Popular branches at NITs close at much higher percentiles.', [('Careers360: JEE Main 2026 category-wise cut-off', 'https://engineering.careers360.com/articles/jee-main-category-wise-cutoff-2026'), ('Shiksha: JEE Main cut-off', 'https://www.shiksha.com/b-tech/jee-main-exam-cutoff')]),
    'GRPD': ('Minimum marks to be shortlisted after the CBT', ('Category', 'Minimum'), [('General and EWS', '40%'), ('OBC, SC and ST', '30%')], 'Actual cut-offs are set region by region and are higher than these minimums, because each RRB shortlists by merit.', [CP('rrb-group-d', 'RRB Group D')]),
    'ALP': ('Minimum qualifying marks in CBT 1', ('Category', 'Minimum'), [('General', '40%'), ('OBC and SC', '30%'), ('ST', '25%')], 'CBT 2 Part B (your trade) needs 35% from every category. Shortlisting itself is by merit, RRB by RRB.', [('Adda247: RRB ALP 2026 notification', 'https://www.adda247.com/jobs/rrb-alp-notification-2026-out/'), ('Careers360: RRB ALP', 'https://competition.careers360.com/exams/rrb-alp')]),
}
REGIONS = [('Central', 'Uttar Pradesh, Bihar'), ('Eastern', 'West Bengal, Jharkhand, Odisha, Sikkim, Andaman and Nicobar'), ('Karnataka–Kerala', 'Karnataka, Kerala, Lakshadweep'), ('Madhya Pradesh', 'Madhya Pradesh, Chhattisgarh'), ('Northern', 'Delhi, Rajasthan, Uttarakhand'),
           ('North Western', 'Punjab, Haryana, Himachal Pradesh, Chandigarh, Jammu & Kashmir'), ('Southern', 'Tamil Nadu, Puducherry, Andhra Pradesh, Telangana'), ('Western', 'Maharashtra, Gujarat, Goa, Dadra & Nagar Haveli, Daman & Diu'), ('North Eastern', 'Assam, Arunachal Pradesh, Manipur, Meghalaya, Mizoram, Nagaland, Tripura')]
# ---- how to apply, by exam body (site-specific steps in our own words)
APPLY = {
    'SSC': ('ssc.gov.in', ['Do the One-Time Registration (OTR) on ssc.gov.in. One registration works for every SSC exam.', 'Open the exam under Apply, and pick your exam centres and post details.', 'Follow the photo and signature instructions exactly. A poor photo is a common reason for rejection.', 'Pay the fee if it applies to you, submit, and save the PDF of the form.', 'Use the correction window if you find a mistake. After it closes, SSC does not change the form.']),
    'RRB': ('rrbapply.gov.in', ['Create one account on the RRB application portal. Candidates who registered for an earlier notice use the same login.', 'Choose one RRB only. Applying to more than one can get you rejected.', 'Set your post preference carefully, because it decides your allotment.', 'Enter your bank details correctly, as the fee refund goes there.', 'Pay, submit, and save the form. Corrections are allowed only in the modification window.']),
    'IBPS': ('ibps.in', ['Register on ibps.in and note the registration number and password.', 'Keep the photograph, signature, left thumb impression and handwritten declaration ready in the sizes given in the notice.', 'Choose the state or the bank preference with care. It cannot be changed later.', 'Check the preview fully before the final submission, because later changes are limited.', 'Pay the fee online and save the receipt and the form.']),
    'SBI': ('sbi.bank.in (Careers)', ['Open the Careers page of SBI and choose the current recruitment.', 'Register, then upload the photograph, signature, thumb impression and handwritten declaration.', 'For the clerk exam, choose the one state whose language you can read, write and speak.', 'Check the preview, pay the fee if it applies, and submit.', 'Save the form and receipt. You need them again at the later stages.']),
    'UPSC': ('upsconline.gov.in', ['Create your Universal Registration Number and fill in the common application form. It works for every UPSC exam.', 'Add the exam-specific part: centre, service or academy preference, and optional subject where needed.', 'Upload the photo, signature and identity document as asked.', 'Apply early. Centres have a limit, and popular ones fill up first.', 'Pay the fee if it applies, submit before 6 pm on the last date, and save the form.']),
    'NTA': ('nta.ac.in', ['Register on the exam website and note the application number.', 'Fill in the form with the name and date of birth exactly as in your Class 10 certificate.', 'Upload the photograph, signature and other documents in the sizes given in the bulletin.', 'Pay the fee online and download the confirmation page.', 'Use the correction window for changes. NTA lists which fields can be edited.']),
    'KPSC': ('thulasi.keralapsc.gov.in', ['Create a one-time registration profile on the Kerala PSC Thulasi portal.', 'Search for the notification by category number and press Apply Now. There is no separate form to fill each time.', 'Keep your qualifications and certificates updated in the profile before you apply.', 'Give the confirmation to write the exam within the dates shown in your profile. Without it you do not get an admission ticket.', 'Kerala PSC does not charge an application fee.']),
}
APPLY_OF = {**{k: 'SSC' for k in ('CGL', 'CHSL', 'MTS', 'GD', 'CPO', 'DPC')}, **{k: 'RRB' for k in ('NTPC', 'GRPD', 'ALP')}, **{k: 'IBPS' for k in ('IBPSPO', 'IBPSCL', 'IBPSRRB')}, **{k: 'SBI' for k in ('SBIPO', 'SBICL')},
            **{k: 'UPSC' for k in ('UPSC', 'NDA', 'CDS')}, **{k: 'NTA' for k in ('NEET', 'JEEM', 'CUET', 'UGCNET')}, 'KLDC': 'KPSC', 'KLDEG': 'KPSC'}
SITE_OF = {'NEET': 'neet.nta.nic.in', 'JEEM': 'jeemain.nta.nic.in', 'CUET': 'cuet.nta.nic.in', 'UGCNET': 'ugcnet.nta.nic.in'}
NO_AGE_TABLE = {'NDA', 'CDS', 'AGNI', 'CTET', 'WBCS', 'MPSCC', 'TNG4', 'BPSC', 'KLDC', 'KLDEG', 'UPPC'}
NO_PWD = {'GD', 'CPO', 'DPC', 'ALP'}

# ---- how to prepare: our own advice, from the pattern of each exam
PLAN = {
    'CGL': ['Tier 1 only qualifies you, and Tier 2 decides your rank. So learn each topic to Tier 2 level the first time instead of studying it twice.',
            'Tier 1 gives you 36 seconds a question. Do General Awareness first in about 8 minutes, then English, and keep the longest time for maths and reasoning.',
            'English carries 135 of the marks in Tier 2 Paper I, the largest share. Twenty minutes of reading and ten error-spotting questions a day pay off more than one long weekly session.',
            'Learn number system, percentage and ratio before anything else in maths. Profit and loss, interest, time and work, and data interpretation are all built on them.',
            'The computer section of Tier 2 is qualifying, so do not skip it. A few hours on MS Office, internet basics and shortcuts is enough for most students.',
            'A wrong answer costs 0.5 in Tier 1 but 1 mark in Tier 2. Get used to leaving questions you cannot narrow down.'],
    'CHSL': ['Tier 1 has a separate 15-minute limit for each section, so you cannot borrow time from English to finish maths. Practise with a section timer from the first week.',
             'With 25 questions in 15 minutes, you have 36 seconds each. Mark long questions and come back only if time is left in that section.',
             'Current affairs and static GK together can bring about a third of the General Awareness section. Read one day of news daily and revise the last six months before the exam.',
             'Simplification, profit and loss, mensuration and data interpretation are the most regular maths topics. Finish these before trigonometry and geometry.',
             'Start typing practice early. The typing test is only qualifying, but failing it ends your chance even after both tiers.'],
    'MTS': ['Session I has no negative marking, so answer every question in it. Never leave a blank in maths or reasoning.',
            'Session II has a penalty of 1 mark against 3 for a correct answer, and it decides the merit. Put most of your study time into General Awareness and English.',
            'General science is the largest GA topic, with about 6 or 7 questions. Class 6 to 10 NCERT science covers nearly all of it.',
            'Profit, loss and discount alone can bring 5 to 7 maths questions. Learn these first, then speed and distance, mensuration and data interpretation.',
            'If you want the Havaldar post, begin walking practice now. The physical test is simple but it is pass or fail.'],
    'GD': ['The paper has 80 questions in 60 minutes, so you get 45 seconds a question. The level is Class 10, and accuracy decides the result.',
           'You can take the language section in English or Hindi. Choose the one in which you make fewer grammar mistakes, not the one you speak more.',
           'Static GK, science and current affairs bring more than half of the General Knowledge section. Revise them every day in small parts.',
           'Train for the run alongside the written exam. Men run 5 km in 24 minutes and women 1.6 km in 8½ minutes, and that takes about three months to build safely.',
           'Check your height and chest before you apply, using the standard for your state and category.'],
    'CPO': ['Paper 1 has a 15-minute limit for each section. Practise four short tests of 25 questions rather than one long paper.',
            'Paper 2 decides the merit, and 200 of its 320 marks are for English. Start vocabulary, grammar and comprehension on the first day, not after Paper 1.',
            'The physical test has five events for men, including a 100 m sprint in 16 seconds and shot put. Sprint and jump practice need separate sessions from distance running.',
            'Maths gives most weight to algebra, geometry and arithmetic. Learn the standard results in triangles and circles by heart.',
            'Read the medical standards before you apply, eyesight above all. A problem found early may be treatable; one found at the medical test ends that year’s chance.'],
    'DPC': ['General Knowledge is 50 of the 100 marks. No other section can make up for a weak GK score.',
            'Computer Fundamentals has 10 easy marks. MS Excel and Word basics alone bring most of them, and one week of practice is enough.',
            'You have 90 minutes for 100 questions, which is comfortable. Use the extra time to recheck reasoning figures and calculations.',
            'Polity brings between 4 and 9 questions. Read fundamental rights, Parliament, the courts and the main amendments well.',
            'Practise the 1,600 m run, long jump and high jump while you prepare. The jumps need technique, so do not leave them for the last month.'],
    'NTPC': ['CBT 1 is a screening test and CBT 2 decides the merit. Both have the same three subjects, so one plan covers both.',
             'General Awareness is the largest section in both papers: 40 questions in CBT 1 and 50 in CBT 2. Current affairs and science should get daily time.',
             'You have 54 seconds a question in CBT 1. Finish General Awareness in 15 to 18 minutes and give the rest to maths and reasoning.',
             'Three wrong answers cancel one right answer. If you can remove two options, attempt; if not, leave it.',
             'Clerk and typist posts also need a typing skill test. Read the post list before you fix your preference, and start typing practice if you choose them.'],
    'GRPD': ['Reasoning has 30 questions, maths and science 25 each, and general awareness 20. Reasoning and maths together are more than half the paper.',
             'Science is Class 10 level and split almost evenly between physics, chemistry and biology. The Class 9 and 10 NCERT books are enough.',
             'You have 100 questions in 90 minutes. Start with science and general awareness, which need no calculation, then move to reasoning and maths.',
             'Train for the physical test early. Men carry 35 kg for 100 m and run 1,000 m in 4 minutes 15 seconds; women carry 20 kg and have 5 minutes 40 seconds.',
             'The physical test only qualifies you. Your CBT score decides the rank, so do not stop studying to train.'],
    'ALP': ['CBT 1 marks are not added to the final merit. Treat it as a filter and prepare for CBT 2 Part A from the start.',
            'CBT 1 gives 75 questions in 60 minutes, or 48 seconds each. Speed in simplification and number system matters most.',
            'Part B is on your ITI trade or diploma subject and needs 35%. It is qualifying, but failing it ends your chance, so revise the trade theory for at least three weeks.',
            'Basic Science and Engineering in Part A covers units, work and energy, heat, electricity, levers and engineering drawing. General-stream students find this new, so begin early.',
            'The computer-based aptitude test has no negative marking, and each battery must be cleared. Practise memory, following directions, depth perception and perceptual speed on a screen.',
            'Check your eyesight against the A-1 medical standard before you apply.'],
    'IBPSPO': ['Puzzles and seating arrangement took 19 to 24 of the 35 reasoning questions in the 2025 prelims. Solve four to five sets every day.',
               'Prelims only shortlists you. Mains marks count, and mains reasoning and data analysis are much harder, so move to mains-level sets as soon as prelims basics are done.',
               'Banking and economy awareness brings 50 marks in mains with almost no calculation. Revise the last six months of financial news.',
               'Write one essay and one comprehension answer each week on a computer. The descriptive paper is typed and carries 25 marks.',
               'Watch the sectional cut-off. A high total does not help if one section is below the limit.'],
    'IBPSCL': ['There is no interview, so your mains score alone decides selection. Put more than half of your time into mains topics.',
               'Prelims has a 20-minute limit for each section. Simplification and approximation can bring 10 to 12 quick marks, so make them automatic.',
               'Puzzles and seating took 18 of the 35 reasoning questions in 2025. Do the easy sets first and leave the longest one for the end.',
               'General and financial awareness gives 50 marks in mains in very little time. It is often the difference between two equal candidates.',
               'Choose your state with care, because cut-offs differ widely and you must pass its local language test.'],
    'SBIPO': ['English has 40 questions in prelims, more than the other two sections. Reading comprehension and grammar should get daily practice.',
              'Mains data analysis carries 60 marks for 30 questions. Practise caselets and mixed graphs, not only simple tables.',
              'Machine input-output, logical reasoning and complex puzzles appear in mains. Prelims-level practice will not prepare you for them.',
              'The descriptive paper carries 50 marks for two pieces of writing. Practise a letter and an essay in 30 minutes on a keyboard.',
              'Phase 3 has a psychometric test, a group exercise and an interview. Read about SBI, its products and current banking issues once mains is over.'],
    'SBICL': ['There is no interview. Your mains score and the local language test decide selection.',
              'Mains reasoning carries 60 marks for 50 questions and is the hardest section. Start mains-level puzzles before the prelims result.',
              'General and financial awareness has 50 questions. Banking terms, RBI news and the last six months of current affairs cover most of them.',
              'Each prelims section has its own 20 minutes. Attempt simplification, number series and quadratic equations first, and data interpretation last.',
              'Practise reading and speaking the official language of your chosen state if you did not study it in school.'],
    'IBPSRRB': ['Prelims has 80 questions in 45 minutes, about 34 seconds each. It has the least time per question of the bank exams on this page, so speed is the main skill.',
                'There is no English section in prelims. Your whole effort goes to reasoning and numerical ability.',
                'Simplification brought about 12 questions in past papers. Squares, cubes, fractions and percentage values should come from memory.',
                'In mains you choose English or Hindi. Pick the one in which you score more in practice.',
                'Computer Knowledge has 40 questions in mains for only 20 marks. Finish it fast and save the time for data interpretation.'],
    'UPSC': ['Prelims GS Paper I decides who goes to mains. CSAT only needs 33%, but it can stop a strong candidate, so solve one CSAT paper every two weeks.',
             'Read the NCERT books for history, geography, polity and economy first, then one standard book for each subject. Revising a few books several times works better than collecting many.',
             'Mains is 1,750 marks of writing. Start with one 150-word answer a day about ten months before mains, and get it checked.',
             'Choose your optional by interest, available material and overlap with general studies. It carries 500 marks, twice the essay.',
             'Read one newspaper daily and make notes under the mains syllabus headings, so that the same notes serve both stages.',
             'In the last 60 days before prelims, stop new books. Solve full papers and revise your mistakes.'],
    'NDA': ['Mathematics has 120 questions in 150 minutes, or 75 seconds each. Class 11 and 12 basics with quick methods matter more than long derivations.',
            'The General Ability Test carries 600 of the 900 marks. Do not let maths take all your time.',
            'In the GK part, physics has the largest share at 25%. School physics concepts with simple numericals cover it.',
            'Check the subject minimum as well as the total. You must reach the minimum in each paper separately.',
            'The SSB interview carries 900 marks, equal to the written exam. Speak in groups, read the news and stay fit throughout the year.'],
    'CDS': ['OTA candidates write only English and General Knowledge. If maths is your weak point, OTA lets you compete without it.',
            'English and GK each have 120 questions in 2 hours, exactly one minute a question. Accuracy matters because one-third of a mark is lost for each wrong answer.',
            'Science was the largest GK area in the paper we studied, with 29 of 120 questions. Revise NCERT science from Class 6 to 10.',
            'In Elementary Mathematics, trigonometry, mensuration and geometry gave about 40 of 100 questions. These are Class 10 topics that need formulas at your fingertips.',
            'Begin SSB preparation right after the written exam. Waiting for the result leaves too little time.'],
    'CTET': ['There is no negative marking, so answer all 150 questions.',
             'About half of the marks in each content subject are for pedagogy. Learn how children learn a topic and which mistakes they make, not only the topic.',
             'Child Development and Pedagogy has 30 questions, and the same ideas return in the pedagogy part of every other subject. Study it first.',
             'For Language II you need comprehension and language teaching, not literature. Practise two passages a day.',
             'A General candidate needs 90 of 150. Plan for 110 in practice, which gives you room for a hard paper.',
             'Take both papers if you are eligible, since teaching jobs for Classes 1 to 5 and 6 to 8 are recruited separately.'],
    'AGNI': ['The paper has 50 questions in 60 minutes and carries 100 marks. Each wrong answer costs 0.5, a quarter of a right answer.',
             'You must reach the minimum in the paper to be called for the rally, but merit decides the order. Aim well above the pass mark.',
             'Current affairs brings about 5 or 6 questions, and Class 10 biology and physics about as many. Ten minutes a day on each is enough.',
             'Run 1.6 km four days a week and add pull-ups on the others. Top marks in the run need about 5 minutes 30 seconds.',
             'Keep your certificates ready before the rally: education, domicile, caste, character and NCC or sports certificates if you have them.'],
    'UPPC': ['The paper has 150 questions in 120 minutes, or 48 seconds each, for 300 marks. Regular full-length practice is the only way to finish it.',
             'General Hindi is about a quarter of the paper. Grammar, synonyms and unseen passages can improve quickly with a month of steady practice.',
             'Reasoning includes decision making, which had 8 to 10 questions in the 2024 paper we studied. Read the police-situation questions carefully and choose the lawful, calm option.',
             'Study Uttar Pradesh GK separately: districts, rivers, festivals, schemes and the 1857 revolt in the state.',
             'Men run 4.8 km in 25 minutes and women 2.4 km in 14 minutes. Start slowly and build distance over 10 to 12 weeks.'],
    'BPSC': ['Prelims has one paper of 150 questions and only screens you. Mains and the interview decide the rank.',
             'History and general science together brought more than 50 questions in the 71st prelims. Modern India and Bihar’s role in the freedom movement need the most care.',
             'Wrong answers cost one-third of a mark. Attempt what you know, then only those where you can remove two options.',
             'Prepare Bihar geography, economy, budget and economic survey as separate notes. They return in the mains.',
             'Start answer writing right after prelims. General Studies and the essay carry 900 marks in the mains.'],
    'KLDC': ['General Knowledge and current affairs carry 70 of the 100 marks. Everything else together is 30.',
             'Kerala topics run through history, geography, economy and governance. Study the renaissance leaders, rivers, districts and local bodies in depth.',
             'The regional language, English, and arithmetic with mental ability carry 10 marks each. These are the easiest sections to score full marks in.',
             'You have 90 minutes for 100 questions with a penalty of one-third. Mark the sure answers first, then return to the rest.',
             'Kerala PSC publishes past papers with answer keys. Solve at least ten of them, because the same facts come back often.',
             'The rank list is district-wise, so compare the past cut-offs of districts before you choose yours.'],
    'KLDEG': ['The common preliminary exam only shortlists you. The main exam for each post decides the rank list, so prepare for its syllabus from the start.',
              'General Knowledge has 11 areas for 55 marks in the main exam. Kerala governance and administration is the largest, with 10 marks.',
              'Current affairs carries 15 marks. Cover the last 12 months, with extra care for Kerala schemes, awards and appointments.',
              'English, the regional language, and arithmetic with reasoning carry 10 marks each. Practise them for 30 minutes a day until you lose no more than one mark in each.',
              'One preliminary exam covers many posts, so apply for every post you are eligible for and give confirmation on time.'],
    'TNG4': ['The Tamil part carries 100 of the 200 questions. You must reach its minimum before the rest of your paper is valued.',
             'Grammar brings 25 of the 100 Tamil questions. The Class 6 to 10 school textbooks are the best source.',
             'There is no negative marking, so mark an answer for all 200 questions.',
             'In General Studies, Tamil Nadu history and culture and the state’s economy and administration bring 20 questions each. Study them before all-India topics.',
             'Aptitude and mental ability has 25 questions of Class 10 level. With practice you can score above 20 here.',
             'You have three hours for 200 questions. Give Tamil about 75 minutes and keep 10 minutes to check the answer sheet.'],
    'MPSCC': ['The prelims has 100 questions in one hour, or 36 seconds each. Practise full papers with an OMR sheet to build speed.',
              'The prelims mixes seven areas in almost equal parts, so you cannot leave out any subject. Science, polity and economics are the steadiest.',
              'Marathi and English come only in the mains, but they form a full paper of 200 marks there. Give them 30 minutes a day from now.',
              'Study Maharashtra separately in history and geography: social reformers, forts, rivers, districts and regions.',
              'Clerk-typist and tax assistant posts need a typing certificate and a skill test. Check that yours is valid before you give your preference.',
              'A wrong answer costs a quarter of a mark. Attempt when you can remove two options.'],
    'WBCS': ['The prelims has 200 questions in 150 minutes, or 45 seconds each. It is only a screening test.',
             'The mains has six compulsory papers of 200 marks each, and four of them are objective. That makes fact revision more useful here than in most state exams.',
             'The Constitution and economy paper and the arithmetic and reasoning paper are the most scoring. Prepare both to a high level.',
             'Practise writing in Bengali (or your chosen language) and English every week. These two papers are descriptive.',
             'Only Groups A and B need optional papers. If you aim for Groups C and D, you can use that time for general studies.',
             'Read the state’s history, rivers, districts, schemes and budget as a separate subject.'],
    'NEET': ['Biology is half the paper: 90 of the 180 questions. Students who know the NCERT text line by line gain the most here.',
             'You have one minute a question. A common order is Biology in 45 to 50 minutes, Chemistry in 50, and the rest for Physics.',
             'Physics usually decides the rank among students with strong Biology. Solve 25 numericals a day by hand.',
             'A wrong answer costs 1 mark and loses the 4 you could have had. Leave a question if two options still look right after a minute.',
             'Keep the last six weeks for full tests on OMR sheets, at the same time of day as the exam.'],
    'JEEM': ['Paper 1 has 25 questions in each subject, with five numerical-answer questions in each. Wrong numerical answers also cost a mark.',
             'You have 180 minutes for 75 questions. Many students begin with Chemistry, which needs less calculation, and use the saved time for Mathematics.',
             'Use the chapter table below to order your revision. A chapter that gives a question in nearly every shift is worth more than a rare hard one.',
             'Treat session 1 as a full attempt. The better of your two scores is used.',
             'If you are aiming for an IIT, keep solving JEE Advanced problems in your strong chapters once a week. Changing level only in April is too late.'],
    'CUET': ['Begin with the university, not the subject. Check which tests your course needs, then register for only those.',
             'Each test has 50 questions in 60 minutes and every question is compulsory. That leaves about 70 seconds a question.',
             'Domain tests follow the Class 12 NCERT books, so your board preparation and CUET preparation are the same work.',
             'The marking is +5 and −1. If you can remove one or two options, an attempt is usually worth it.',
             'Take the General Aptitude Test only if your course asks for it. Quantitative and logical questions there need separate practice.'],
    'UGCNET': ['There is no negative marking, so answer all 150 questions.',
               'Paper I is common to everyone and carries 100 of the 300 marks. Teaching aptitude, research aptitude, reasoning, data interpretation and ICT can all be finished in six weeks.',
               'Paper II carries 200 marks. Study from the official unit list of your subject and make one page of notes for each unit.',
               'Both papers come in one three-hour sitting without a break. Practise them together at least five times.',
               'JRF needs a much higher score than Assistant Professor. Fix your target by looking at the last cut-off for your subject and category.'],
}

NEXT = ('next', 'live', 'wait')


def src(ss):
    ss = ss if isinstance(ss, list) else [ss]
    return ' · '.join(f'<a href="{e(u)}" rel="nofollow noopener" target="_blank">{e(t)}</a>' for t, u in ss)


def tbl(head, rows, num=True):
    c = ' class="r"' if num else ''
    return ('<div class="tscroll" style="margin-top:8px"><table><thead><tr>' + ''.join(f'<th{c if i else ""}>{e(h)}</th>' for i, h in enumerate(head)) + '</tr></thead><tbody>'
            + ''.join('<tr>' + ''.join(f'<td{c if i else ""}>{e(v)}</td>' for i, v in enumerate(r)) + '</tr>' for r in rows) + '</tbody></table></div>')


def sec(id_, h, inner, ss=None, note=None):
    return (f'<div class="panel" id="{id_}"><h2>{e(h)}</h2>{inner}' + (f'<p style="margin-top:8px">{e(note)}</p>' if note else '')
            + (f'<p class="muted small" style="margin-top:6px">Source: {src(ss)}</p>' if ss else '') + '</div>')


def update_box(k, B):
    """The latest verified status, first thing on the page. Data: tools/data.json updates, refreshed by the daily update."""
    u = B['UPD'].get(k)
    if not u or not u.get('intro'):
        return ''
    sh, slug = B['SHORT'].get(k) or B['ENT'][k]['short'], B['SLUG'][k]
    nx = [s for s in u.get('stages', []) if s[2] in ('live', 'next')][:2]
    aw = [a['note'] for a in B['AWAIT'] if a['code'] == k and a['note'] not in u['intro']][:1]
    li = ''.join(f'<li><b>{e(a)}:</b> {e(b)}</li>' for a, b, _ in nx) or ''.join(f'<li>{e(a)}</li>' for a in aw)
    return (f'<section class="latest" aria-label="Latest update"><h2>{e(sh)} latest update</h2><p>{e(u["intro"])}</p>'
            + (f'<ul>{li}</ul>' if li else '')
            + f'<p class="small">Checked {e(u["updated"])}{" · Source: " + src([tuple(x) for x in u["src"][:1]]) if u.get("src") else ""} · <a href="/{slug}/{B["UPD_SLUG"]}/">Every stage: admit card, answer key and result →</a></p></section>')


def salary_rows(k, B):
    out, seen = [], set()
    da = B['SAL']['da'] / 100
    base = {l[0]: l[1] for l in B['SAL']['levels']}
    for p in B['G'][k]['posts']:
        m = re.fullmatch(r'(?:Level )?(\d+)', p[2].strip())
        if not m: continue
        lv = int(m.group(1)); b = int(re.sub(r'\D', '', p[3]) or 0)
        if base.get(lv) != b or lv in seen: continue
        seen.add(lv)
        def pay(hra, big):
            ta = (1350 if big else 900) if lv <= 2 else (3600 if big else 1800) if lv <= 8 else (7200 if big else 3600)
            g = b + b * da + b * hra + ta * (1 + da)
            return g, g - (b + b * da) * .10 - (30 if lv <= 5 else 60 if lv <= 9 else 120)
        f = lambda v: '₹' + B['indian'](int(round(v, -2)))
        gx, nx = pay(.30, True); gz, nz = pay(.10, False)
        names = [q[0].replace(', after a separate recruitment', '') for q in B['G'][k]['posts'] if re.fullmatch(r'(?:Level )?' + str(lv), q[2].strip())]
        out.append((f'Level {lv}: ' + ', '.join(names[:2]) + (' and others' if len(names) > 2 else ''), f(nx), f(nz), '₹' + B['indian'](b), f(gx)))
    return out


def stages_html(k, B):
    h = ''
    for st in B['S'][k]['stages']:
        rows = ''.join(f'<tr><td>{e(r[0])}</td><td class="r">{B["num"](r[1])}</td><td class="r">{B["num"](r[2])}</td></tr>' for r in st['rows'])
        h += (f'<h3 style="margin:14px 0 4px">{e(st["name"])}</h3><p class="small muted">Time: {e(st["time"])} · Negative marking: {e(st["neg"])}</p>'
              f'<div class="tscroll"><table><thead><tr><th>Section</th><th class="r">Questions</th><th class="r">Marks</th></tr></thead><tbody>{rows}</tbody></table></div>')
    return h


def trends_for(k, B):
    return [p for ps in B['PYQ_TRENDS'].values() for p in ps if p['exam'] == k]


def topic_sections(k, B, pattern=True):
    sh, slug, s, h = B['SHORT'][k], B['SLUG'][k], B['S'][k], ''
    if pattern:
        h += sec('pattern', f'{sh} exam pattern', stages_html(k, B) + f'<p class="small" style="margin-top:8px"><a href="/{slug}/syllabus/">Full {e(sh)} syllabus page, topic by topic →</a></p>')
    if s.get('official') and pattern:
        body = ''.join(f'<h3 style="margin:12px 0 2px">{e(a)}</h3><p>{e("; ".join(b))}.</p>' for a, b in s['official'].items())
        h += sec('syllabus', f'{sh} syllabus in short', body, [tuple(s['officialSrc'])] if s.get('officialSrc') else None)
    w = s.get('weight')
    if w and any(len(r) > 1 for r in w.values()):
        body = ''.join(f'<h3 style="margin:12px 0 2px">{e(a)}</h3><p>' + '; '.join(f'{e(r[0])} <b class="num">{r[1] if r[1] == r[2] else f"{r[1]}–{r[2]}"}</b>' for r in sorted(rows, key=lambda r: (-r[2], -r[1]))[:12]) + '.</p>' for a, rows in w.items())
        h += sec('weightage', f'{sh}: topics that carry the most marks', f'<p class="muted" style="margin-top:4px">The number after each topic is how many questions it usually gets. {e(s.get("wsrc") or "")}</p>{body}')
    for p in trends_for(k, B)[:1]:
        rows = sorted(p['rows'], key=lambda r: -sum(v for v in r[1] if v))[:12]
        h += (f'<div class="panel" id="trend"><h2>{e(p["label"])}: most asked topics by year</h2><p class="muted" style="margin-top:4px">Questions per topic in past papers. A dash means the topic was not counted separately that year.</p>{B["_pyq_table"](p["years"], rows)}'
              f'<p class="small muted">Counts by coaching institutes and A2Z Prep, not official. <a href="/previous-year-papers/{slug}/">All topics and past papers →</a></p></div>')
    return h


def cut_html(k, B):
    sh, h = B['SHORT'][k], ''
    c = B['UPD'].get(k, {}).get('cutoff')
    if c:
        h += f'<h3 style="margin-top:10px">{e(c["title"])}</h3>' + tbl(('Category', 'Cut-off'), c['rows']) + f'<p style="margin-top:6px">{e(c["note"])}</p><p class="muted small">Source: {src([tuple(c["src"])])}</p>'
    if k in CUTS:
        t, head, rows, note, ss = CUTS[k]
        h += f'<h3 style="margin-top:14px">{e(t)}</h3>' + tbl(head, rows) + f'<p style="margin-top:6px">{e(note)}</p><p class="muted small">Source: {src(ss)}</p>'
    return f'<div class="panel" id="cutoff"><h2>{e(sh)} cut-off</h2>{h}</div>' if h else ''


def plan_html(k, B):
    sh, slug = B['SHORT'][k], B['SLUG'][k]
    links = []
    if k in B['MOCK_OF']: links.append(f'<a class="btn" href="{B["MOCK_OF"][k]}">Take the free mock test</a>')
    if k in B['BOOKS']: links.append(f'<a class="btn ghost" href="{B["BOOKS"][k]}">Study notes</a>')
    if B['qcount'](k): links.append(f'<a class="btn ghost" href="{B["prac_url"](k)}">Practice questions</a>')
    links.append(f'<a class="btn ghost" href="/previous-year-papers/{slug}/">Previous papers</a>')
    return (f'<div class="panel" id="prepare"><h2>How to prepare for {e(sh)}</h2><ul class="clean" style="margin-top:8px">' + ''.join(f'<li>{e(t)}</li>' for t in PLAN[k])
            + f'</ul><div class="btns" style="margin-top:12px">{"".join(links)}</div></div>')


def apply_html(k, B):
    sh = B['SHORT'][k]; h = ''
    if k in FEE:
        rows, note, s = FEE[k]
        h += sec('fee', f'{sh} application fee', tbl(('Who', 'Fee'), rows, num=False), [s], note or None)
    if k in APPLY_OF:
        site, steps = APPLY[APPLY_OF[k]]
        site = SITE_OF.get(k, site)
        extra = ('<p style="margin-top:8px">Keep these ready: Class 10 certificate (for name and date of birth), qualifying marksheets, a photo identity card, a recent photograph, your signature, and a category, EWS or disability certificate in the format given in the notice. '
                 'Our free <a href="/tools/photo-signature-resizer/">photo and signature resizer</a> sets the file size for you.</p>')
        h += sec('apply', f'How to apply for {sh}', f'<p style="margin-top:6px">Apply only on the official website, <b>{e(site)}</b>.</p><ol class="clean" style="margin-top:8px">' + ''.join(f'<li>{e(t)}</li>' for t in steps) + f'</ol>{extra}')
    return h


def age_html(k, B):
    g, sh = B['G'][k], B['SHORT'][k]
    lo, hi = g['age']
    if k in NO_AGE_TABLE or hi is None:
        return sec('age', f'{sh} age limit by category', f'<p style="margin-top:6px">{e(g["ageNote"])}</p><p style="margin-top:6px"><b>Relaxation:</b> {e(g.get("relax") or B["RELAX"])}</p>')
    f = lambda v: str(int(v)) if v == int(v) else str(v)
    rows = [('General and EWS', f'{f(lo)}–{f(hi)}', '–'), ('OBC (non-creamy layer)', f'{f(lo)}–{f(hi + 3)}', '3 years'), ('SC and ST', f'{f(lo)}–{f(hi + 5)}', '5 years')]
    if k not in NO_PWD:
        rows += [('PwBD, General and EWS', f'{f(lo)}–{f(hi + 10)}', '10 years'), ('PwBD, OBC', f'{f(lo)}–{f(hi + 13)}', '13 years'), ('PwBD, SC and ST', f'{f(lo)}–{f(hi + 15)}', '15 years')]
    return sec('age', f'{sh} age limit by category', tbl(('Category', 'Age in years', 'Relaxation'), rows) + f'<p style="margin-top:8px">{e(g["ageNote"])}</p>',
               None, 'The table uses the highest upper limit for this exam. If a post has a lower limit, add the same relaxation to that limit. Ex-servicemen get separate relaxation, given in the notification.')


def glance(k, B):
    g, sh, s = B['G'][k], B['SHORT'][k], B['S'][k]
    first = s['stages'][0]
    rows = [('Full name', g['full']), ('Conducted by', g['body']), ('Vacancies', g['vac']), ('Qualification', B['ex_qual'](k)), ('Age (General)', B['agefull'](g) if g['age'][1] is not None else 'No upper limit'),
            ('Starting basic pay', B['pay_range'](k)), ('Stages', ' → '.join(st['name'] for st in s['stages'])), ('First stage', f'{first["time"]}; {first["neg"][0].lower() + first["neg"][1:] if first["neg"] != "None" else "no negative marking"}'),
            ('How often', g['freq']), ('Official website', g['site'])]
    if k in FEE: rows.insert(6, ('Fee (General)', FEE[k][0][0][1].split(';')[0]))
    return (f'<div class="panel" id="glance"><h2>{e(sh)} at a glance</h2><div class="tscroll" style="margin-top:8px"><table class="kvt"><tbody>' + ''.join(f'<tr><th scope="row">{e(a)}</th><td>{e(b)}</td></tr>' for a, b in rows) + '</tbody></table></div></div>')


def vac_html(k, B):
    sh, h = B['SHORT'][k], ''
    if k in TREND:
        rows, note, ss = TREND[k]
        h += tbl(('Year', 'Vacancies'), rows) + f'<p style="margin-top:8px">{e(note)}</p><p class="muted small">Source: {src(ss)}</p>'
    if k in SPLIT:
        t, head, rows, note, ss = SPLIT[k]
        h += f'<h3 style="margin-top:14px">{e(t)}</h3>' + tbl(head, rows) + f'<p style="margin-top:8px">{e(note)}</p><p class="muted small">Source: {src(ss)}</p>'
    return f'<div class="panel" id="vacancy"><h2>{e(sh)} vacancies</h2>{h}</div>' if h else ''


def samples(k, B):
    """Original practice questions with solutions, two per main subject (not the ones shown on the past-paper page)."""
    sh = B['SHORT'][k]; by = {}
    for q in sorted((q for q in B['Q'] if k in q['ex'] and q['l'] == 'M' and len(q['o']) >= 4 and not q.get('p') and 40 < len(q['q']) < 330 and len(q['m']) > 60), key=lambda q: q['id']):
        by.setdefault(q['s'], []).append(q)
    subs = [x for x in B['EXSUBJ'][k] if x in by][:4]
    n = 2 if len(subs) > 1 else 5
    pick = [q for x in subs for q in by[x][-n:]]
    if len(pick) < 3: return ''
    h = ''.join(f'<details class="pyqq"><summary><span class="muted small">{e(B["SUBJ_NAME"].get(q["s"], q["s"]))} · {e(q["t"])}</span><br>Q{i + 1}. {e(q["q"])}</summary><ol type="A">'
                + ''.join(f'<li>{"<b>" + e(o) + " ✓</b>" if j == q["a"] else e(o)}</li>' for j, o in enumerate(q['o'])) + f'</ol><p class="small">{e(q["m"])}</p></details>' for i, q in enumerate(pick))
    return (f'<div class="panel" id="samples"><h2>Try {len(pick)} {e(sh)} level questions</h2><p class="muted" style="margin-top:4px">Written by A2Z Prep on the exam pattern. They are not previous-year questions. Tap a question to see the answer and the method.</p>{h}'
            f'<p class="small" style="margin-top:8px"><a href="{B["prac_url"](k)}">All {B["qcount"](k):,} {e(sh)} practice questions →</a></p></div>')


def compare(k, B):
    """Side-by-side with exams that share the same qualification or body, so a student can apply for more than one."""
    G, BD = B['G'], B['BODY']
    rel = [x for x in B['ORDER'] if x != k and x in TOP30 and x in G and G[x].get('posts') and (BD[x] == BD[k] or G[x]['q'] == G[k]['q'])]
    rel = sorted(rel, key=lambda x: (BD[x] != BD[k], G[x]['q'] != G[k]['q']))[:4]
    if len(rel) < 2: return ''
    rows = ''.join(f'<tr><td>{"<b>" + e(B["SHORT"][x]) + "</b>" if x == k else f"""<a href="/{B["SLUG"][x]}/">{e(B["SHORT"][x])}</a>"""}</td><td>{e(B["ex_qual"](x))}</td><td>{e(B["agefull"](G[x]) if G[x]["age"][1] is not None else "No upper limit")}</td><td>{e(B["pay_range"](x))}</td><td>{e(B["S"][x]["stages"][0]["time"])}</td></tr>' for x in [k] + rel)
    return (f'<div class="panel" id="compare"><h2>{e(B["SHORT"][k])} compared with similar exams</h2><div class="tscroll" style="margin-top:8px"><table><thead><tr><th>Exam</th><th>Qualification</th><th>Age (General)</th><th>Starting basic pay</th><th>First paper</th></tr></thead><tbody>{rows}</tbody></table></div>'
            '<p style="margin-top:8px">Much of the syllabus overlaps, so one round of preparation can serve two or three of these. Check the dates before you apply for more than one.</p></div>')


def toc(blocks):
    names = [('glance', 'At a glance'), ('vacancy', 'Vacancies'), ('posts', 'Posts and salary'), ('inhand', 'In-hand pay'), ('age', 'Age limit'), ('fee', 'Fee'), ('apply', 'How to apply'), ('pattern', 'Exam pattern'),
             ('syllabus', 'Syllabus'), ('weightage', 'Topic weightage'), ('cutoff', 'Cut-off'), ('prepare', 'How to prepare'), ('samples', 'Sample questions'), ('compare', 'Compare exams'), ('faq', 'FAQs')]
    return '<nav class="ctoc dtoc" aria-label="On this page">' + ''.join(f'<a href="#{i}">{n}</a>' for i, n in names if f'id="{i}"' in blocks) + '</nav>'


def job(k, B):
    """Returns (before_posts, after_posts, after_selection, extra_faqs) for a job exam page."""
    if k not in TOP30:
        return '', '', '', []
    sh, g, s = B['SHORT'][k], B['G'][k], B['S'][k]
    a = glance(k, B) + vac_html(k, B)
    b = ''
    sr = salary_rows(k, B)
    if sr:
        b = (f'<div class="panel" id="inhand"><h2>{e(sh)} in-hand salary (estimate)</h2>' + tbl(('Pay level and posts', 'In hand, big city', 'In hand, small town', 'Basic', 'Gross, big city'), sr)
             + f'<p style="margin-top:8px">We worked these out with dearness allowance at {B["SAL"]["da"]}% (from {e(B["SAL"]["da_from"])}), house rent allowance at 30% in big (X) cities and 10% in small (Z) places, transport allowance, and a 10% pension deduction. Income tax is not deducted. '
             + ('Uniformed and running posts get extra allowances that are not counted here. ' if k in ('GD', 'CPO', 'DPC', 'ALP', 'NTPC', 'NDA', 'CDS', 'UPSC', 'GRPD') else '')
             + ('State government rules for UP differ slightly. ' if k == 'UPPC' else '') + '<a href="/tools/in-hand-salary-calculator/">Work out your own figure →</a></p></div>')
        if k == 'UPPC': b = ''
    c = age_html(k, B) + apply_html(k, B) + topic_sections(k, B) + cut_html(k, B)
    if k == 'CGL':
        c += sec('centres', 'SSC regions and the states they cover', tbl(('SSC region', 'States and union territories'), REGIONS, num=False) + '<p style="margin-top:8px">SSC uses the same regions for its other exams too. Choose centres you can reach easily on the day before the exam.</p>', [CP('ssc-cgl', 'SSC CGL exam centres')])
    c += plan_html(k, B) + samples(k, B) + compare(k, B)
    f = []
    if k in TREND:
        r = TREND[k][0]
        f.append((f'How many vacancies are there in {sh}?', f'{r[0][1]}, for {r[0][0].replace(" (", ", ").replace(")", "")}. ' + (f'The figure before that was {r[1][1]}, for {r[1][0].replace(" (", ", ").replace(")", "")}. ' if k != 'SBICL' else 'The same notice also lists 2,086 backlog posts. ') + TREND[k][1]))
    if k in FEE:
        f.append((f'What is the application fee for {sh}?', '; '.join(f'{x}: {y[0].lower() + y[1:] if y.startswith("No") else y}' for x, y in FEE[k][0]) + '.'))
    st = s['stages']
    f.append((f'Is there negative marking in {sh}?', ' '.join(f'{x["name"]}: {x["neg"] if x["neg"] != "None" else "no negative marking"}.' for x in st if x['time'] != '—')))
    f.append((f'What is the {sh} exam pattern?', ' '.join(f'{x["name"]}: ' + ', '.join(f'{r[0]} ({r[1]} questions, {B["num"](r[2])} marks)' if r[1] and r[2] else f'{r[0]} ({B["num"](r[2])} marks)' if r[2] else r[0] for r in x['rows']) + f'; time {x["time"]}.' for x in st if x['time'] != '—')))
    if sr and k != 'UPPC':
        f.append((f'What is the in-hand salary in {sh}?', f'For {sr[0][0].split(": ", 1)[1]}, about {sr[0][2]} a month in a small town and {sr[0][1]} in a big city, before income tax. This is our estimate with dearness allowance at {B["SAL"]["da"]}%.'))
    u = B['UPD'].get(k)
    if u: f.append((f'What is the latest news on {sh}?', f'{u["intro"]} (Checked {u["updated"]}.)'))
    return a, b, c, f


def ent(k, B):
    """Sections for the entrance exam pages (these pages already have pattern and syllabus text)."""
    if k not in TOP30:
        return ''
    return apply_html(k, B) + topic_sections(k, B, pattern=False) + cut_html(k, B) + plan_html(k, B) + samples(k, B)


def pyq_extra(k, B):
    """Past-paper pages: shifts held (with difficulty) and questions per topic by year."""
    h = ''
    for x in B['ANA']:
        if x['code'] != k: continue
        rows = ''.join(f'<tr><td>{e(B["_ana_date"](s["date"]))}</td><td>{e(s["shift"])}</td><td>{e(s["overall"])}</td><td class="r">{e("–" if s["attempts"] == "Not published" else s["attempts"])}</td></tr>' for s in x['shifts'])
        h += (f'<div class="panel" id="shifts"><h2>{e(x["title"])}: papers by date and shift</h2><p class="muted" style="margin-top:4px">How each shift went, from candidate reports. A dash means no good-attempt figure has been published. The exam body has not published these papers.</p>'
              f'<div class="tscroll" style="margin-top:8px"><table><thead><tr><th>Date</th><th>Shift</th><th>Difficulty</th><th class="r">Good attempts</th></tr></thead><tbody>{rows}</tbody></table></div>'
              f'<p class="small" style="margin-top:6px"><a href="/exam-analysis/{x["id"]}/">Topics asked in each shift, with sources →</a></p></div>')
    for p in trends_for(k, B):
        ss = '; '.join(e(t) + ': ' + ', '.join(f'<a href="{e(u)}" rel="nofollow noopener" target="_blank">{e(re.sub(r"^https?://(www[.])?", "", u).split("/")[0])}</a>' for u in us) for t, us in p['src'])
        h += (f'<div class="panel" id="trend"><h2>{e(p["label"])}: questions per topic, year by year</h2><p class="muted" style="margin-top:4px">Topics with steady numbers are the safest to revise first. A dash means the topic was not counted separately that year.</p>{B["_pyq_table"](p["years"], p["rows"])}'
              f'<p class="small muted">Sources: {ss}. These are coaching and A2Z Prep counts, not official figures.</p></div>')
    return h


def ca_explainer(B):
    faqs = [('What is current affairs in government exams?', 'It is the general awareness section’s questions about recent events: appointments, awards, sports, government schemes, the economy, science, defence, summits and important days.'),
            ('How many months of current affairs should I read?', 'Six months before the exam is the usual minimum for SSC, railway and bank exams. For UPSC and state PSC exams, read at least twelve months.'),
            ('How many current affairs questions come in SSC and railway exams?', 'It changes by paper. Past-paper counts on this site show about 3 to 5 questions in SSC CGL Tier 1, 5 to 7 in SSC CHSL Tier 1 and 6 to 13 in RRB NTPC CBT 1.'),
            ('Should I read a newspaper or a daily list?', 'For SSC, railway and bank exams, a daily list with a quiz is enough. For UPSC and state PSC mains, also read a newspaper, because you must explain issues and not only recall facts.'),
            ('How do I remember current affairs?', 'Read the day’s items once, take the quiz the same day, and repeat the monthly quiz at the end of the month. Recalling an answer fixes it better than reading it again.'),
            ('Are these current affairs free?', 'Yes. Every day, topic page, monthly round-up and quiz on A2Z Prep is free, and you do not need an account.'),
            ('When is this page updated?', 'It is updated each morning. Every item names its source, and the date is shown above it.')]
    fh, ld = B['faq_block'](faqs)
    rows = [('SSC CGL Tier 1', '3–5 of 25 GA questions', 'Awards, sports, schemes, appointments'), ('SSC CHSL Tier 1', '5–7 of 25 GA questions', 'Awards, sports, books, important days'), ('RRB NTPC CBT 1', '6–13 of 40 GA questions', 'Schemes, sports, science, railways'),
            ('RRB Group D', '6–7 of 20 GA questions', 'Schemes, sports, appointments'), ('Kerala PSC LDC', '20 of 100 marks', 'Kerala, India and the world')]
    h = ('<div class="panel" id="what"><h2>What is current affairs, and how much of it is asked?</h2><p style="margin-top:6px">Current affairs means the recent events that exams test you on. Exam setters pick facts with one clear answer, such as who won, who was appointed, where it was held and which ministry runs the scheme. That is why each item here is short and names its source.</p>'
         + tbl(('Exam', 'Usual share', 'What to focus on'), rows, num=False) + '<p class="muted small" style="margin-top:6px">Shares are from the topic counts on our syllabus pages (past-paper analyses, and the official syllabus for Kerala PSC). They change from paper to paper.</p></div>'
         '<div class="panel" id="how"><h2>How to study current affairs in 20 minutes a day</h2><ol class="clean" style="margin-top:8px"><li><b>10 minutes:</b> read today’s news items on this page.</li><li><b>5 minutes:</b> take the quiz without looking back.</li><li><b>5 minutes:</b> write down the items you got wrong. Keep one page for each month.</li></ol>'
         '<p style="margin-top:8px">At the end of the month, read the monthly round-up and take its revision quiz. In the last week before your exam, revise only the pages of mistakes and the topic pages for awards, sports and schemes.</p>'
         '<p style="margin-top:8px">Link each news item to the static fact behind it. If a country hosts a summit, learn its capital and currency. If a scheme is in the news, learn its ministry and start year. Examiners often ask the static part.</p></div>')
    return h + fh, ld
