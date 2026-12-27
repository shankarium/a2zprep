# -*- coding: utf-8 -*-
"""Career & Exam Finder rules (11 December 2026).

Each job route says who can apply: minimum qualification, required courses, age band, category
relaxation, state and gender rules, the interests it fits, and whether the rule was checked
against the exam body's own notification ('ok': True), only partly ('part') or not yet (False).
'src' is the official document that was read. Values for routes marked False are the site's
earlier figures (from coaching and news sites) and are shown with a warning on the page.

Qualification levels: '10', '12', 'grad', 'pg'. Course tags a student can tick:
  pcm   12th with Physics and Maths      pcb  12th with Biology (PCB)
  iti   ITI or Act Apprenticeship        dip  3-year engineering diploma
  eng   engineering degree (BE/B.Tech)   bsc  B.Sc   bcom B.Com   llb LLB
  bed   B.Ed   deled D.El.Ed / TTC        mbbs MBBS   comp computer course (O Level etc.)
  bds   BDS    nurs  B.Sc Nursing or GNM  fmg  foreign medical degree   bankjob  already works in a bank
  caf   CA Foundation   cai CA Intermediate   cseet CSEET   cmaf CMA Foundation (passed)
'req' is a list of alternatives: any one tag is enough. Empty means no special course.
'rel' gives upper-age relaxation in years: obc, sc (SC/ST), pwd (PwBD, General). None for pwd
means persons with disabilities are not eligible for the post; 0 means no relaxation stated.
'dom': reason shown to a student from another state, when the notice asks for that state's domicile or language.
'fy': True if final-year students may apply, False if the result must be out by the closing date.
"""

STD = {'obc': 3, 'sc': 5, 'pwd': 10}
NONE = {'obc': 0, 'sc': 0, 'pwd': 0}

SSC = ('SSC', 'https://ssc.gov.in')
UPSCS = ('UPSC', 'https://upsc.gov.in')

_KVS = ('KVS and NVS recruitment notification 01/2025', 'https://www.cbse.gov.in/cbsenew/documents/Detailed_Notification_KVS_NVS_2025_13112025.pdf')

ROUTES = [
    # ---------------- SSC
    dict(code='CGL', label='SSC CGL', q='grad', min=18, max=32, rel=STD, tags=['ssc'], ok=True, fy=True,
         on='1 August 2026', src=('SSC CGL 2026 notice', 'https://ssc.gov.in/api/attachment/uploads/masterData/NoticeBoards/Notice_of_adv_cgl_2025.pdf'),
         note='Age limit depends on the post: 18–27 for many Group C posts, 18–30 for most Group B posts, 20–30 for Assistant Section Officer and CBI Sub-Inspector, up to 32 only for Junior Statistical Officer. JSO needs 60% in Maths in Class 12 or Statistics in the degree.'),
    dict(code='CHSL', label='SSC CHSL', q='12', min=18, max=27, rel=STD, tags=['ssc'], ok=True,
         on='1 August 2026', src=('SSC CHSL 2026 notice', 'https://ssc.gov.in/api/attachment/uploads/masterData/NoticeBoards/Notice_of_adv_chsl_2026.pdf'),
         note='Data Entry Operator posts in three offices need 12th in science with Maths.'),
    dict(code='MTS', label='SSC MTS', q='10', min=18, max=25, rel=STD, tags=['ssc'], ok=True,
         on='1 August 2025', src=('SSC MTS and Havaldar 2025 notice', 'https://ssc.gov.in/api/attachment/uploads/masterData/NoticeBoards/Notice_of_adv_mts_2025.pdf'),
         note='A few MTS posts allow up to 27. The 2026 notice was not out when we checked, so these are the 2025 rules.'),
    dict(code='MTS', label='SSC Havaldar (CBIC, CBN)', q='10', min=18, max=27, rel=STD, tags=['ssc', 'police'], ok=True,
         on='1 August 2025', src=('SSC MTS and Havaldar 2025 notice', 'https://ssc.gov.in/api/attachment/uploads/masterData/NoticeBoards/Notice_of_adv_mts_2025.pdf'),
         note='Needs a physical test: men walk 1,600 m in 15 minutes, women 1 km in 20 minutes, with height standards.'),
    dict(code='GD', label='SSC GD Constable (BSF, CRPF, CISF, ITBP, SSB, Assam Rifles)', q='10', min=18, max=23, rel={'obc': 3, 'sc': 5, 'pwd': None},
         tags=['ssc', 'police'], ok=True, on='1 January 2026', src=('SSC GD Constable 2026 notice', 'https://ssc.gov.in/api/attachment/uploads/masterData/NoticeBoards/Notice_of_CTGD_2026.pdf'),
         note='Vacancies are shared out state by state: you need a domicile certificate of the state you claim. Physical and medical tests apply. Not open to persons with disabilities.'),
    dict(code='CPO', label='SSC CPO Sub-Inspector (Delhi Police, CAPFs)', q='grad', min=20, max=25, rel={'obc': 3, 'sc': 5, 'pwd': None},
         tags=['ssc', 'police'], ok=True, fy=True, on='1 August 2026', src=('SSC CPO 2026 notice', 'https://ssc.gov.in/api/attachment/uploads/masterData/NoticeBoards/Notice_of_adv_capf_2026.pdf'),
         note='Men applying for Delhi Police need a motorcycle and car driving licence. CISF Sub-Inspector (Fire) is for men only, age 18–30, and needs a B.Sc with Physics, Chemistry and Maths or an engineering diploma. No relaxation for persons with disabilities is given.'),
    dict(code='SELPOST', label='SSC Selection Post', q='10', min=18, max=35, rel=STD, tags=['ssc'], ok=True,
         on='1 January 2026', src=('SSC Selection Posts Phase XIV 2026 notice', 'https://ssc.gov.in/api/attachment/uploads/masterData/NoticeBoards/Notice_of_RHQ_2026_phase_xiv.pdf'),
         note='Each post has its own age band, from 18–25 up to 18–35, and its own qualification at 10th, 12th or graduate level.'),
    dict(code='DPC', label='Delhi Police Constable (SSC)', q='12', min=18, max=25, rel={'obc': 3, 'sc': 5, 'pwd': None}, tags=['ssc', 'police'], ok=True,
         on='1 July 2025', src=('SSC Delhi Police Constable 2025 notice', 'https://delhipolice.gov.in/RecruitmentFile/63193_NoticeConstable2025.pdf'),
         note='Open to candidates from every state. Men need a valid motorcycle or car driving licence (a learner\'s licence is not accepted). The post is not open to persons with disabilities.'),
    # ---------------- UPSC and defence officers
    dict(code='UPSC', label='UPSC Civil Services (IAS, IPS, IFS)', q='grad', min=21, max=32, rel=STD, tags=['upsc'], ok=True, fy=True,
         on='1 August 2026', src=('UPSC Civil Services 2026 notice', 'https://www.upsc.gov.in/uploads/2026/05/Civil-Services-Preliminary-Examination-2026-Notice-E.pdf'),
         note='Attempts: General and EWS 6, OBC 9, SC and ST unlimited.'),
    dict(code='CAPF', label='UPSC CAPF Assistant Commandant', q='grad', min=20, max=25, rel={'obc': 3, 'sc': 5, 'pwd': 0}, tags=['upsc', 'police'], ok=True,
         on='1 August 2026', src=('UPSC CAPF (ACs) 2026 notice', 'https://upsc.gov.in/uploads/2026/05/Central-Armed-Police-Forces-ACs-Examination-2026-Notice-E.pdf'),
         note='Physical standards and physical efficiency tests apply.'),
    dict(code='ESE', label='UPSC Engineering Services (ESE)', q='grad', req=['eng'], min=21, max=30, rel=STD, tags=['upsc', 'engg'], ok=True, fy=True,
         on='1 January 2027', src=('UPSC ESE 2027 notice', 'https://www.upsc.gov.in/uploads/2026/09/Notif-ESEP-2027-Engl-160926.pdf'),
         note='Needs an engineering degree (or AMIE Sections A and B). Some services also accept an M.Sc in electronics or radio physics.'),
    dict(code='NDA', label='NDA (Army, Navy, Air Force officer)', q='12', min=16.5, max=19.5, rel=NONE, tags=['defence'], ok=True, fy=True,
         on='birth window in the notice', src=('UPSC NDA and NA (I) 2027 notice', 'https://www.upsc.gov.in/uploads/2026/09/Notif-NDANA-I-27-Engl-02122027.pdf'),
         note='Unmarried men and women only. Army wing: any 12th. Air Force and Navy wings: 12th with Physics, Chemistry and Maths. For NDA I 2027 you must be born between 1 July 2008 and 1 July 2011.'),
    dict(code='CDS', label='CDS (officer via IMA, INA, AFA, OTA)', q='grad', min=19, max=25, rel=NONE, tags=['defence'], ok=True, fy=True,
         on='birth window in the notice', src=('UPSC CDS (I) 2027 notice', 'https://upsc.gov.in/uploads/2026/09/Notif-CDSE-I-27-Engl-02122027.pdf'),
         note='IMA, Naval Academy and Air Force Academy are for men (IMA and INA 19–24, AFA 20–24). Women can apply only for OTA (19–25). Naval Academy needs an engineering degree or B.Sc with Physics; AFA needs Physics and Maths in 12th or a B.E.'),
    dict(code='AGNI', label='Agniveer (Army)', q='10', min=17.5, max=22, rel=NONE, tags=['defence'], ok=False,
         note='The Army\'s own recruitment site could not be read, so this age band is not yet confirmed from the official notice.'),
    dict(code='NAVY', label='Navy Agniveer SSR', q='12', req=['pcm'], min=17.5, max=21, rel=NONE, tags=['defence'], ok=False,
         note='Needs 12th with Physics and Maths. Not yet confirmed from the Navy\'s official notice.'),
    dict(code='NAVY', label='Navy Agniveer MR', q='10', min=17.5, max=21, rel=NONE, tags=['defence'], ok=False,
         note='Chef, steward and hygienist sailors. Not yet confirmed from the Navy\'s official notice.'),
    dict(code='IAF', label='Air Force Agniveer (Agniveervayu)', q='12', min=17.5, max=21, rel=NONE, tags=['defence'], ok='part',
         src=('Indian Air Force Agniveervayu eligibility page', 'https://agnipathvayu.cdac.in/AV/eligibilityCriteria'),
         note='12th with 50% marks and 50% in English (science stream: Maths and Physics), or an engineering diploma. The official page we could read was for an earlier intake (17½–21); the current intake\'s dates are not confirmed.'),
    # ---------------- Railways
    dict(code='NTPC', label='RRB NTPC – 12th-level posts', q='12', min=18, max=30, rel=STD, tags=['rail'], ok=False, posts='12th pass',
         note='Clerks and trains clerks. The official notice (CEN 07/2026) could not be read, so these limits are not yet confirmed.'),
    dict(code='NTPC', label='RRB NTPC – graduate posts', q='grad', min=18, max=33, rel=STD, tags=['rail'], ok=False, posts='Graduate',
         note='Station masters, goods train managers and senior clerks. The official notice (CEN 06/2026) could not be read, so these limits are not yet confirmed.'),
    dict(code='GRPD', label='RRB Group D (Level 1)', q='10', min=18, max=33, rel=STD, tags=['rail'], ok='part', fy=False,
         on='1 January 2026', src=('RRB CEN 09/2025 (Level 1)', 'https://www.rrbcdg.gov.in/uploads/2025/09-LVL1/092025-CEN.pdf'),
         note='Age rules confirmed from the notice. The qualification (10th, ITI or National Apprenticeship Certificate) is in an annexure we could not read. Candidates still waiting for results cannot apply.'),
    dict(code='ALP', label='RRB Assistant Loco Pilot', q='10', req=['iti', 'dip', 'eng'], min=18, max=30, rel={'obc': 3, 'sc': 5, 'pwd': None}, tags=['rail', 'engg'], ok=True, fy=False,
         on='1 July 2026', src=('RRB CEN 01/2026 (ALP)', 'https://www.rrbcdg.gov.in/uploads/2026/01-ALP/012026ALP-CEN.pdf'),
         note='Needs 10th plus an ITI or apprenticeship in a listed trade (Fitter, Electrician, Mechanic and others), or a diploma or degree in mechanical, electrical, electronics or automobile engineering. Strict eyesight standard; not open to persons with disabilities.'),
    dict(code='TECH', label='RRB Technician Grade III', q='10', req=['iti'], min=18, max=30, rel=STD, tags=['rail'], ok=False, posts='Technician Grade III',
         note='Needs 10th plus an ITI or apprenticeship in the trade. The official notice (CEN 02/2026) could not be read, so this is not yet confirmed.'),
    dict(code='TECH', label='RRB Technician Grade I (Signal)', q='12', req=['bsc', 'dip', 'eng'], min=18, max=33, rel=STD, tags=['rail', 'engg'], ok=False, posts='Technician Grade I',
         note='Needs a B.Sc (Physics, Electronics, CS, IT) or an engineering diploma or degree. Not yet confirmed from the official notice.'),
    dict(code='RRBJE', label='RRB Junior Engineer', q='12', req=['dip', 'eng'], min=18, max=33, rel=STD, tags=['rail', 'engg'], ok=False,
         note='Needs an engineering diploma or degree. The official notice (CEN 04/2026) could not be read, so this is not yet confirmed.'),
    # ---------------- Banks
    dict(code='IBPSPO', label='IBPS PO', q='grad', min=20, max=30, rel=STD, tags=['bank'], ok=True, fy=False,
         on='1 July 2026', src=('IBPS CRP PO/MT-XVI notification', 'https://www.ibps.in/wp-content/uploads/Detailed-Notification_CRP-PO-XVI_Final_V1_30.06.2026.pdf'),
         note='Your degree result must be out by the last date of registration.'),
    dict(code='IBPSCL', label='IBPS Clerk', q='grad', min=20, max=28, rel=STD, tags=['bank'], ok=True, fy=False, lang=True,
         on='1 August 2026', src=('IBPS CRP CSA-XVI notification', 'https://www.ibps.in/wp-content/uploads/Notification_CRP_CSA_XVI-Final.pdf'),
         note='You apply for one state and must know its official language: there is a language test, unless your 10th or higher marksheet shows the language. Computer literacy is required.'),
    dict(code='IBPSRRB', label='IBPS RRB Office Assistant', q='grad', min=18, max=28, rel=STD, tags=['bank'], ok=True, fy=False, posts='Office Assistant', lang=True,
         on='1 September 2026', src=('IBPS CRP RRBs-XV notification', 'https://www.ibps.in/wp-content/uploads/CRP-RRBs-XV-notification_Revised.pdf'),
         note='You should know the language of the state you apply for (studied in Class 8 or above); if not, you get 6 months after joining to learn it.'),
    dict(code='IBPSRRB', label='IBPS RRB Officer Scale I', q='grad', min=18, max=30, rel=STD, tags=['bank'], ok=True, fy=False, posts='Officer Scale I (', lang=True,
         on='1 September 2026', src=('IBPS CRP RRBs-XV notification', 'https://www.ibps.in/wp-content/uploads/CRP-RRBs-XV-notification_Revised.pdf'),
         note='Assistant Manager in a Regional Rural Bank. Degrees in agriculture, IT, management, law, economics or accountancy get preference. Same state-language rule as Office Assistant.'),
    dict(code='SBIPO', label='SBI PO', q='grad', min=21, max=30, rel=STD, tags=['bank'], ok='part', fy=True,
         src=('SBI PO 2025 advertisement', 'https://sbi.bank.in/documents/77530/52947104/1_Detailed_Adv.2025_23.06.2025.pdf'),
         note='Checked against the 2025 advertisement; the 2026 advertisement could not be opened.'),
    dict(code='SBICL', label='SBI Clerk (Junior Associate)', q='grad', min=20, max=28, rel=STD, tags=['bank'], ok=True, fy=True, lang=True,
         on='1 April 2026', src=('SBI Junior Associates 2026 advertisement', 'https://sbi.bank.in/webfiles/uploads/files_2627/08/JA_2026_Detailed_Advt_Eng.pdf'),
         note='You apply for one state, are posted there, and must know its language: a 10th or 12th marksheet showing the language exempts you from the language test.'),
    # ---------------- Teaching
    dict(code='CTET', label='CTET (central teacher eligibility)', q='12', req=['deled', 'bed'], min=0, max=None, rel=NONE, tags=['teach'], ok=True, fy=True,
         src=('CTET September 2026 information bulletin', 'https://ctet.nic.in/document/ctet-sept-2026-information-bulletin/'),
         note='No age limit. Paper I (Classes 1–5) needs a D.El.Ed or B.El.Ed; Paper II (Classes 6–8) needs a degree and a B.Ed, as per NCTE rules.'),
    dict(code='KTET', label='KTET (Kerala teacher eligibility)', q='12', req=['deled', 'bed'], min=0, max=None, rel=NONE, tags=['teach', 'state'], ok=True, st='Kerala', open=True,
         src=('K-TET official qualification pages', 'https://ktet.kerala.gov.in/ktet_qualification_cat1.php'),
         note='No age limit. Category I needs 12th (45%) with a TTC or D.El.Ed; Categories II and III need a degree with a TTC or B.Ed.'),
    dict(code='KSET', label='Kerala SET (higher secondary teacher)', q='pg', req=['bed'], min=0, max=None, rel=NONE, tags=['teach', 'state'], ok=False, st='Kerala',
         note='Needs a master\'s degree with 50% and a B.Ed. Not yet confirmed from the LBS Centre prospectus.'),
    dict(code='UPTGT', label='UPESSC TGT Assistant Teacher (Uttar Pradesh)', q='grad', req=['bed'], min=21, max=62, rel=NONE, tags=['teach', 'state'], ok=False, st='Uttar Pradesh',
         note='Needs a degree with the subject and a B.Ed. Not yet confirmed from the UPESSC advertisement.'),
    # ---------------- State government
    dict(code='KLDC', label='Kerala PSC LDC (Kerala)', q='10', min=18, max=40, rel={'obc': 3, 'sc': 5, 'pwd': 0}, tags=['state'], ok='part', st='Kerala', open=True,
         on='1 January of the notification year', src=('Kerala PSC notification, Category 182/2026', 'https://www.keralapsc.gov.in/sites/default/files/2026-11/noti-182-26.pdf'),
         note='Age 18–40 and the OBC and SC/ST relaxation are confirmed from 2026 Kerala PSC notices. No nativity rule was found: any Indian citizen can apply, but reservation is only for Kerala communities. The SSLC qualification for the departmental LDC post is not yet confirmed.'),
    dict(code='KLDEG', label='Kerala PSC Degree Level Assistant (Kerala)', q='grad', min=18, max=40, rel={'obc': 3, 'sc': 5, 'pwd': 0}, tags=['state'], ok=True, st='Kerala', open=True,
         src=('Kerala PSC notification, Category 382/2025', 'https://www.keralapsc.gov.in/sites/default/files/2025-10/noti-382-25.pdf'),
         note='Needs a B.A., B.Sc or B.Com. The 2025 notifications set 18–36; notifications after February 2026 allow up to 40. Reservation is only for Kerala communities.'),
    dict(code='KLSI', label='Kerala PSC Sub Inspector (Kerala)', q='grad', min=20, max=31, rel={'obc': 3, 'sc': 5, 'pwd': None}, tags=['state', 'police'], ok=True, st='Kerala', open=True,
         on='1 January 2025', src=('Kerala PSC notification, Categories 448–450/2025', 'https://www.keralapsc.gov.in/sites/default/files/2025-11/noti-448-450-25.pdf'),
         note='Open to men and women. Height, chest and physical efficiency standards apply; not open to persons with disabilities.'),
    dict(code='TNG4', label='TNPSC Group 4 (Tamil Nadu)', q='10', min=18, max=37, rel={'obc': 0, 'sc': 3, 'pwd': 0}, tags=['state'], ok='part', st='Tamil Nadu', lang=True,
         on='1 July 2026', src=('TNPSC Group IV notification 11/2026 and amendment', 'https://www.tnpsc.gov.in/Document/english/group_english.pdf'),
         note='You must know Tamil: the exam has a Tamil eligibility test, and you need SSLC with Tamil or must pass a Tamil test within 2 years of joining. The upper age for each post differs and rose by 5 years in October 2026; check your post in the notification.'),
    dict(code='BPSC', label='BPSC CCE (Bihar)', q='grad', min=20, max=37, rel={'obc': 3, 'sc': 5, 'pwd': 0}, tags=['state', 'upsc'], ok=False, st='Bihar',
         note='Not yet confirmed: the official advertisement is a scanned image. Unreserved women are reported to get up to 40.'),
    dict(code='UPPC', label='UP Police Constable (Uttar Pradesh)', q='12', min=18, max=25, rel={'obc': 5, 'sc': 5, 'pwd': None}, tags=['state', 'police'], ok=False, st='Uttar Pradesh',
         note='A new 2026 recruitment notice came out on 10 December 2026 as a scanned image we could not read, so age limits are not yet confirmed (earlier rules: men 18–22, women 18–25).'),
    dict(code='UPPET', label='UPSSSC PET (Uttar Pradesh)', q='10', min=18, max=40, rel={'obc': 5, 'sc': 5, 'pwd': 15}, tags=['state'], ok=False, st='Uttar Pradesh',
         note='A qualifying test for UP Group C jobs. Not yet confirmed from the UPSSSC advertisement.'),
    dict(code='UPAUD', label='UPSSSC Auditor and Assistant Accountant (Uttar Pradesh)', q='grad', req=['bcom'], min=18, max=40, rel={'obc': 5, 'sc': 5, 'pwd': 15}, tags=['state'], ok=False, st='Uttar Pradesh',
         note='Needs a B.Com, an O Level computer certificate and a UPSSSC PET score. Not yet confirmed from the UPSSSC advertisement.'),
    dict(code='RPAPO', label='RPSC Assistant Prosecution Officer (Rajasthan)', q='grad', req=['llb'], min=21, max=40, rel={'obc': 5, 'sc': 5, 'pwd': 0}, tags=['state', 'law'], ok=False, st='Rajasthan',
         note='Needs an LLB. Not yet confirmed from the RPSC advertisement.'),
    dict(code='RJCET', label='Rajasthan CET Graduation Level (Rajasthan)', q='grad', min=18, max=40, rel={'obc': 5, 'sc': 5, 'pwd': 0}, tags=['state'], ok=False, st='Rajasthan',
         note='A qualifying test for Rajasthan Group C jobs. Not yet confirmed from the RSSB advertisement.'),
    dict(code='MPSCC', label='MPSC Group C Prelims (Maharashtra)', q='grad', min=18, max=38, rel={'obc': 5, 'sc': 5, 'pwd': 0}, tags=['state'], ok=False, st='Maharashtra',
         note='Not yet confirmed: the MPSC website could not be read.'),
    dict(code='MPPSC', label='MPPSC State Service (Madhya Pradesh)', q='grad', min=21, max=40, rel={'obc': 5, 'sc': 5, 'pwd': 5}, tags=['state', 'upsc'], ok=False, st='Madhya Pradesh', fy=True,
         note='Not yet confirmed from the MPPSC notification: figures are from the State Service Exam 2026 notice as reported by coaching sites. Age is counted on 1 January of the exam year; uniformed posts such as DSP have an upper limit of 33. MP-domicile women and government employees also get 5 more years. Candidates from other states are treated as unreserved.'),
    dict(code='MPPC', label='MP Police Constable (Madhya Pradesh)', q='10', min=18, max=33, rel={'obc': 5, 'sc': 5, 'pwd': None}, tags=['state', 'police'], ok=False, st='Madhya Pradesh',
         note='Not yet confirmed from the ESB rule book.'),
    # ---------------- Added 27 December 2026: exams that had a guide but were missing here
    dict(code='SSCJE', label='SSC Junior Engineer (JE)', q='10', req=['dip', 'eng'], min=18, max=32, rel=STD, tags=['ssc', 'engg'], ok=False,
         on='1 August 2026', note='Needs an engineering diploma or degree in civil, mechanical or electrical. The limit is 30 for most posts and 32 for some, as reported. SSC\'s site could not be opened, so this is not yet confirmed from the official notice.'),
    dict(code='KVSNVS', label='KVS Primary Teacher (PRT)', q='12', req=['deled'], min=18, max=30, rel=STD, tags=['teach'], ok=True, fy=False,
         on='4 December 2025', src=_KVS, note='Needs Class 12 with 50% and CTET Paper I, with the D.El.Ed or B.El.Ed already passed. Women get 10 more years. These are the rules of the 2025 recruitment.'),
    dict(code='KVSNVS', label='KVS and NVS Trained Graduate Teacher (TGT)', q='grad', req=['bed'], min=18, max=35, rel=STD, tags=['teach'], ok=True, fy=False,
         on='4 December 2025', src=_KVS, note='Needs a degree with 50% in the subject and, for most posts, CTET Paper II. Women get 10 more years. These are the rules of the 2025 recruitment.'),
    dict(code='KVSNVS', label='KVS and NVS Post Graduate Teacher (PGT)', q='pg', req=['bed'], min=18, max=40, rel=STD, tags=['teach'], ok=True, fy=False,
         on='4 December 2025', src=_KVS, note='Needs a master\'s degree with 50% in the subject and a B.Ed. Women get 10 more years. These are the rules of the 2025 recruitment.'),
]

# State civil services exams from the December 2026 content release: not yet checked against each notification.
from state_psc import NEW as _PSC, REL as _PSC_REL
ROUTES += [dict(code=_k, label=_v[4].split(':')[0].rsplit(' (' + _v[2] + ')', 1)[0] + ' (' + _v[2] + ')', q='grad', min=_v[5], max=_v[6], rel=_PSC_REL[_k],
                tags=['state', 'upsc'], ok=False, st=_v[2], note=_v[7]) for _k, _v in _PSC.items()]

# Further-study routes (entrance exams): qualification and courses only. Ages where the exam sets one.
STUDY = [
    dict(code='NEET', q='12', req=['pcb'], tags=['medical'], min=17, note='Class 12 (or appearing) with Physics, Chemistry and Biology, 50% in PCB for General. At least 17 by 31 December of the admission year.'),
    dict(code='JEEM', q='12', qx='12', qw='JEE Main 2027 is only for students who passed Class 12 in 2025 or 2026, or take it in 2027', req=['pcm'], tags=['engg'], note='Passed Class 12 in 2025 or 2026, or taking it in 2027, with Physics and Maths for B.E./B.Tech.'),
    dict(code='JEEA', q='12', qx='12', qw='JEE Advanced 2027 is only for students who first took Class 12 in 2026 or 2027', req=['pcm'], tags=['engg'], note='Only for the top 2,50,000 in JEE Main Paper 1, who first took Class 12 in 2026 or 2027.'),
    dict(code='CUET', q='12', tags=['univ'], note='Class 12 (or appearing) in any stream; each university sets its own rules.'),
    dict(code='CLAT', q='12', tags=['law'], note='Class 12 with 45% (40% for SC and ST), or appearing.'),
    dict(code='CAF', q='10', tags=['commerce'], note='Register after Class 10; you must pass Class 12 before the exam.'),
    dict(code='AISSEE', q='5', qx='5', tags=['school'], min=10, max=15, note='For Class 6 (age 10–12) or Class 9 (age 13–15) admission to Sainik Schools.'),
    dict(code='CAT', q='grad', tags=['mba'], note='A degree with 50% (45% for SC, ST and PwD); final-year students can apply.'),
    dict(code='XAT', q='grad', tags=['mba'], note='A three-year degree, or in the final year.'),
    dict(code='SNAP', q='grad', tags=['mba'], note='A degree with 50% (45% for SC and ST), or in the final year.'),
    dict(code='CMAT', q='grad', tags=['mba'], note='A degree in any subject, or in the final year.'),
    dict(code='CUETPG', q='grad', tags=['univ'], note='A degree, or in the final year; each university sets its own rules.'),
    dict(code='GATE', q='grad', tags=['engg', 'research'], note='In the third year or higher of a degree, or already graduated.'),
    dict(code='JAM', q='grad', req=['bsc'], tags=['research'], note='A B.Sc or equivalent, or in the final year.'),
    dict(code='CLATPG', q='grad', req=['llb'], tags=['law'], note='An LLB with 50% (45% for SC, ST and PwD), or in the final year.'),
    dict(code='NEETPG', q='grad', req=['mbbs'], tags=['medical'], note='An MBBS with internship completed by the cut-off date.'),
    dict(code='UGCNET', q='pg', tags=['teach', 'research'], note='A master\'s degree with 55% (50% for reserved categories). JRF has an upper age limit.'),
    dict(code='CSIRNET', q='pg', tags=['research'], note='An M.Sc or equivalent with 55% (50% for reserved categories); a four-year bachelor\'s with 75% qualifies for JRF and PhD only. JRF age limit is 30 (with relaxation).'),
    dict(code='MAT', q='grad', tags=['mba'], note='A degree in any subject, or in the final year. No age limit.'),
    dict(code='INICET', q='grad', req=['mbbs', 'bds'], tags=['medical'], fy=False, note='An MBBS (for MD and MS) or a BDS (for MDS), with the internship completed by the date in the prospectus.'),
    dict(code='NEETMDS', q='grad', req=['bds'], tags=['medical'], fy=False, note='A BDS with the internship completed by the cut-off date, and dental council registration.'),
    dict(code='FMGE', q='grad', req=['fmg'], tags=['medical'], fy=False, note='For Indian citizens and OCI holders with a medical degree from another country.'),
    dict(code='NORCET', label='AIIMS NORCET (Nursing Officer)', q='12', req=['nurs'], tags=['medical'], min=18, max=30, fy=False, note='A job exam for registered nurses: B.Sc Nursing, or GNM with two years\' experience in a hospital of 50 beds or more. The age limit was 18 to 30 in NORCET-11, with relaxation as per AIIMS rules.'),
    dict(code='CAINT', label='CA Intermediate (after CA Foundation)', q='12', req=['caf'], tags=['commerce'], fy=False, note='Pass CA Foundation, register for Intermediate, then complete eight months of study before the exam.'),
    dict(code='CAINT', label='CA Intermediate (direct entry for graduates)', q='grad', tags=['commerce'], note='A commerce degree with 55%, or any other degree with 60%. Final-year students can register provisionally. Eight months of study before the exam.'),
    dict(code='CAFIN', q='12', req=['cai'], tags=['commerce'], fy=False, note='Both groups of CA Intermediate, two years of practical training, and ICAI\'s Advanced ICITSS and online modules.'),
    dict(code='CSEXE', q='12', req=['cseet'], tags=['commerce'], fy=False, note='Pass the CS Executive Entrance Test (CSEET). ICSI exempts some candidates from it, so check the list on icsi.edu.'),
    dict(code='CMAINT', q='12', req=['cmaf'], tags=['commerce'], fy=False, note='Pass CMA Foundation. ICMAI also has direct entry routes, for example for graduates: check the conditions on icmai.in.'),
    dict(code='JAIIB', q='12', req=['bankjob'], tags=['bank'], fy=False, note='For people already working in a bank or financial institution, who are ordinary members of IIBF. It is not a way to get a bank job.'),
    dict(code='CAIIB', q='12', req=['bankjob'], tags=['bank'], fy=False, note='For bank staff who have passed JAIIB. It is not a way to get a bank job.'),
    dict(code='IMO', q='5', qx='10', tags=['school'], note='For Classes 1 to 12, through a school that has registered with SOF. It is a competition, not an admission test.'),
    dict(code='ISO', q='5', qx='10', tags=['school'], note='For Classes 1 to 12, through a school that has registered with SOF. It is a competition, not an admission test.'),
]

INTERESTS = [('bank', 'Banking'), ('ssc', 'Central govt offices (SSC)'), ('rail', 'Railways'), ('police', 'Police and armed police'),
             ('defence', 'Army, Navy, Air Force'), ('state', 'My state government'), ('teach', 'Teaching'), ('upsc', 'Civil services (IAS, IPS)'),
             ('engg', 'Engineering'), ('medical', 'Medicine'), ('law', 'Law'), ('mba', 'Management (MBA)'), ('univ', 'College admission'),
             ('research', 'Research and lecturer'), ('commerce', 'CA, CS and CMA'), ('school', 'Sainik School and olympiads')]

COURSES = [('pcm', '12th with Physics and Maths', '12'), ('pcb', '12th with Biology (PCB)', '12'), ('iti', 'ITI or apprenticeship', '10'),
           ('dip', 'Engineering diploma', '10'), ('eng', 'Engineering degree (B.E./B.Tech)', 'grad'), ('bsc', 'B.Sc', 'grad'),
           ('bcom', 'B.Com', 'grad'), ('llb', 'LLB (law degree)', 'grad'), ('mbbs', 'MBBS', 'grad'), ('bed', 'B.Ed', 'grad'),
           ('deled', 'D.El.Ed, TTC or B.El.Ed', '12'), ('comp', 'Computer course (O Level or similar)', '10'),
           ('caf', 'CA Foundation passed', '12'), ('cai', 'CA Intermediate passed (both groups)', '12'), ('cseet', 'CSEET passed', '12'), ('cmaf', 'CMA Foundation passed', '12'),
           ('nurs', 'B.Sc Nursing or GNM', '12'), ('bds', 'BDS', 'grad'), ('fmg', 'Medical degree from another country', 'grad'), ('bankjob', 'I already work in a bank', '12')]

# Teacher exams from the December 2026 gap release (rows kept in tools/teacher_exams.py)
from teacher_exams import ROUTES as _TCH_ROUTES
ROUTES += _TCH_ROUTES

from state_psu import ROUTES as _PSU_ROUTES
ROUTES += _PSU_ROUTES

from psc_more import ROUTES as _PS2_ROUTES
ROUTES += _PS2_ROUTES
