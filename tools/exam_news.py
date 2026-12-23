# Exam news: notification, admit card, answer key, result and cut-off status for each exam.
# Every event here was read on the exam body's own website (or its own notice PDF) on CHECKED.
# Rules: no date from a coaching site; if the official site does not show a stage, it is 'none'
# ("not announced"). Update this file the day a new official notice appears, then rebuild.
#
# stage status: 'out'  = released (with the official notice date)
#               'soon' = the official body has announced a future date
#               'none' = nothing official yet
# event: (iso date, what the notice says, source name, source url)

CHECKED = '2026-12-15'
# per-exam check dates: an exam moves to a newer date only when its official site was actually read that day
# (SSC's site could not be reached from the cloud on 20 December 2026, so the six SSC exams stay at 15 December).
CHECKED_AT = {k: '2026-12-20' for k in ('UPSC', 'ESE', 'JEEM', 'NEET', 'UGCNET', 'CTET', 'CLAT', 'GATE')}
CHECKED_AT.update({k: '2026-12-24' for k in ('NDA', 'CDS')})


def checked(k):
    return CHECKED_AT.get(k, CHECKED)

STAGES = [('notification', 'Notification'), ('admit-card', 'Admit Card'), ('answer-key', 'Answer Key'),
          ('result', 'Result'), ('cut-off', 'Cut Off')]

SSC_NB = ('SSC notice board (ssc.gov.in)', 'https://ssc.gov.in/home/notice-board')
UPSC_CSM = ('UPSC: Civil Services (Main) 2026 page', 'https://www.upsc.gov.in/active-examinations/civil-services-main-examination-2026/')
UPSC_CAL = ('UPSC examination calendar', 'https://www.upsc.gov.in/examination-calendar/')
UPSC_ACT = ('UPSC active examinations', 'https://www.upsc.gov.in/active-examinations/')
UPSC_NDA = ('UPSC: NDA & NA (I) 2027 page', 'https://www.upsc.gov.in/active-examinations/national-defence-academy-and-naval-academy-examination-i-2027/')
UPSC_CDS = ('UPSC: CDS (I) 2027 page', 'https://www.upsc.gov.in/active-examinations/combined-defence-services-examination-i-2027/')
JEE_N = ('NTA notice of 24 October 2026 (JEE Main 2027 Session 1)', 'https://cdnbbsr.s3waas.gov.in/s3f8e59f4b2fe7c5705bf878bbd494ccdf/uploads/2026/10/20261024390682350.pdf')
JEE_S = ('JEE Main official website (NTA)', 'https://jeemain.nta.nic.in/')
NEET_S = ('NEET UG official website (NTA)', 'https://neet.nta.nic.in/')
NEET_R = ('NTA press release: NEET (UG) 2026 results', 'https://cdnbbsr.s3waas.gov.in/s37bc1ec1d9c3426357e69acd5bf320061/uploads/2026/07/20260716477215762.pdf')
NEET_K = ('NTA: final answer keys, NEET (UG) 2026', 'https://cdnbbsr.s3waas.gov.in/s37bc1ec1d9c3426357e69acd5bf320061/uploads/2026/07/20260716131467523.pdf')
NEET_P = ('NTA: provisional answer keys, NEET (UG) 2026', 'https://cdnbbsr.s3waas.gov.in/s37bc1ec1d9c3426357e69acd5bf320061/uploads/2026/06/20260625208933797.pdf')
NEET_A = ('NTA: NEET (UG) 2026 admit cards', 'https://cdnbbsr.s3waas.gov.in/s37bc1ec1d9c3426357e69acd5bf320061/uploads/2026/06/20260620280669824.pdf')
NET_S = ('UGC NET official website (NTA)', 'https://ugcnet.nta.nic.in/')
NET_A = ('NTA: UGC-NET December 2026 admit card released', 'https://ugcnet.nta.nic.in/ugc-net-december-2026-admit-card-released/')
CTET_S = ('CTET official website (CBSE)', 'https://ctet.nic.in/')
CTET_D = ('CBSE notice of 14 September 2026: CTET exam dates', 'https://cdnbbsr.s3waas.gov.in/s3443dec3062d0286986e21dc0631734c9/uploads/2026/09/20260914325514446.pdf')
CLAT_S = ('Consortium of NLUs (consortiumofnlus.ac.in)', 'https://consortiumofnlus.ac.in/')
CLAT_P = ('Consortium of NLUs press release, 22 July 2026', 'https://consortiumofnlus.ac.in/clat-2027/notifications/Press_Release_CLAT_2027.pdf')
GATE_S = ('GATE 2027 important dates (IIT Madras)', 'https://gate2027.iitm.ac.in/important_dates')

NEWS = {
    'CGL': dict(cycle='2026', portal=SSC_NB, body='ssc', stages={
        'notification': ('out', 'SSC CGL 2026 applications have closed.', [
            ('2026-06-23', 'SSC notice: reopening of the CGL 2026 application window', *SSC_NB),
            ('2026-09-24', 'SSC notice: tentative vacancies for CGL 2026', *SSC_NB)]),
        'admit-card': ('out', 'SSC\'s notice on Tier 1 exam cities and admission certificates came out on 21 September 2026.', [
            ('2026-09-12', 'SSC notice: CGL 2026 Tier 1 exam schedule', *SSC_NB),
            ('2026-09-21', 'SSC notice: exam city and admission certificates for Tier 1', *SSC_NB)]),
        'answer-key': ('out', 'The Tier 1 tentative answer key came out on 4 November 2026.', [
            ('2026-11-04', 'SSC notice: Tier 1 response sheets with tentative answer keys, and challenges invited', *SSC_NB)]),
        'result': ('none', 'The Tier 1 result is not announced yet.', []),
        'cut-off': ('none', 'Tier 1 cut-off marks come with the Tier 1 result, which is not out yet.', []),
    }),
    'CHSL': dict(cycle='2026', portal=SSC_NB, body='ssc', stages={
        'notification': ('out', 'SSC CHSL 2026 was notified on 7 September 2026.', [
            ('2026-09-07', 'SSC notice of examination: CHSL 2026', *SSC_NB)]),
        'admit-card': ('out', 'Admission certificates come out 2 or 3 days before each exam date, during the Tier 1 exam (3 to 31 December 2026).', [
            ('2026-11-23', 'SSC notice: Tier 1 computer-based exam from 3 to 31 December 2026; admission certificates about 2 or 3 days before each exam date, through your login on ssc.gov.in', 'SSC notice of 23 November 2026 (PDF)', 'https://ssc.gov.in/api/attachment/uploads/masterData/NoticeBoards/notice_23112026.pdf'),
            ('2026-12-03', 'Tier 1 exam begins (runs to 31 December 2026)', 'SSC notice of 23 November 2026 (PDF)', 'https://ssc.gov.in/api/attachment/uploads/masterData/NoticeBoards/notice_23112026.pdf')]),
        'answer-key': ('none', 'The Tier 1 answer key is not announced yet. The exam itself runs until 31 December 2026.', []),
        'result': ('none', 'The Tier 1 result is not announced yet. The last cycle (CHSL 2025) had its final result on 7 October 2026.', [
            ('2026-10-07', 'SSC notice: final result of CHSL 2025 (previous cycle)', *SSC_NB)]),
        'cut-off': ('none', 'CHSL 2026 cut-off marks will come with the Tier 1 result.', []),
    }),
    'GD': dict(cycle='2026', portal=SSC_NB, body='ssc', next_note='The SSC GD 2027 notification was not on the SSC notice board on 15 December 2026.', stages={
        'notification': ('none', 'The SSC GD 2027 notification is not out yet. The page below covers the 2026 cycle that is under way.', []),
        'admit-card': ('out', 'SSC\'s notice on exam cities and admission certificates for GD 2026 came out on 19 April 2026.', [
            ('2026-04-19', 'SSC notice: exam city and admission certificates, GD Constable 2026', *SSC_NB)]),
        'answer-key': ('out', 'Final answer keys and marks came out on 3 November 2026.', [
            ('2026-11-03', 'SSC notice: final answer keys and marks, GD Constable 2026', *SSC_NB)]),
        'result': ('out', 'The computer-based exam result (shortlisting for PET/PST) came out on 12 October 2026.', [
            ('2026-10-12', 'SSC notice: result of the computer-based exam, candidates shortlisted for PET/PST', *SSC_NB),
            ('2026-11-17', 'SSC notice: rescheduling of PET/PST', *SSC_NB),
            ('2026-11-25', 'SSC notice: change of PET/PST centre', *SSC_NB)]),
        'cut-off': ('ref', 'Look for the cut-off marks in SSC\'s result notice of 12 October 2026. SSC result notices normally give category-wise cut-offs.', [
            ('2026-10-12', 'SSC notice: result of the computer-based exam', *SSC_NB)]),
    }),
    'MTS': dict(cycle='2025', portal=SSC_NB, body='ssc', next_note='The SSC MTS 2026 notification was not on the SSC notice board on 15 December 2026.', stages={
        'notification': ('none', 'The SSC MTS 2026 notification is not out yet. The page below covers the 2025 cycle.', []),
        'admit-card': ('out', 'The 2025 exam is over; Havaldar PET/PST was scheduled in August 2026.', [
            ('2026-08-20', 'SSC notice: PET/PST schedule for Havaldar, MTS & Havaldar 2025', *SSC_NB)]),
        'answer-key': ('out', 'Tentative answer keys for MTS & Havaldar 2025 came out on 3 March 2026.', [
            ('2026-03-03', 'SSC notice: tentative answer keys, MTS & Havaldar 2025', *SSC_NB)]),
        'result': ('out', 'The exam result for Havaldar PET/PST came out on 3 August 2026; final vacancies were published on 27 November 2026.', [
            ('2026-08-03', 'SSC notice: result of the computer-based exam, candidates for Havaldar PET/PST', *SSC_NB),
            ('2026-11-27', 'SSC notice: final vacancies, MTS & Havaldar 2025', *SSC_NB)]),
        'cut-off': ('ref', 'Look for the cut-off marks in SSC\'s result notice of 3 August 2026. SSC result notices normally give category-wise cut-offs.', [
            ('2026-08-03', 'SSC notice: result of the computer-based exam', *SSC_NB)]),
    }),
    'CPO': dict(cycle='2026', portal=SSC_NB, body='ssc', stages={
        'notification': ('out', 'SSC CPO (Sub-Inspector in Delhi Police and CAPFs) 2026 was notified on 10 September 2026.', [
            ('2026-09-10', 'SSC notice of examination: SI in Delhi Police and CAPFs 2026', *SSC_NB)]),
        'admit-card': ('out', 'SSC\'s notice on Paper 1 exam cities and admission certificates came out on 13 November 2026.', [
            ('2026-11-13', 'SSC notice: exam city and admission certificates, Paper 1', *SSC_NB),
            ('2026-11-27', 'SSC notice: re-exam for Paper 1', *SSC_NB)]),
        'answer-key': ('none', 'The Paper 1 answer key for CPO 2026 is not announced yet. For the 2025 cycle, the Paper 2 tentative key came out on 4 December 2026.', [
            ('2026-12-04', 'SSC notice: Paper 2 tentative answer keys, SI in Delhi Police and CAPFs 2025 (previous cycle)', *SSC_NB)]),
        'result': ('none', 'The Paper 1 result for CPO 2026 is not announced yet. For the 2025 cycle, the PET/PST result came out on 29 October 2026.', [
            ('2026-10-29', 'SSC notice: PET/PST result, SI in Delhi Police and CAPFs 2025 (previous cycle)', *SSC_NB),
            ('2026-11-18', 'SSC notice: Paper 2 exam city and admission certificates, 2025 cycle', *SSC_NB)]),
        'cut-off': ('none', 'CPO 2026 Paper 1 cut-off marks will come with the Paper 1 result.', []),
    }),
    'DPC': dict(cycle='2025', portal=SSC_NB, body='ssc', stages={
        'notification': ('out', 'Delhi Police Constable (Executive) 2025 was notified on 22 September 2025. The next notification is not out yet.', [
            ('2025-09-22', 'SSC notice of examination: Constable (Executive) Male and Female in Delhi Police 2025', *SSC_NB)]),
        'admit-card': ('out', 'The computer-based exam is over. SSC published a corrigendum on PE&MT on 3 September 2026.', [
            ('2026-09-03', 'SSC notice: corrigendum on PE&MT', *SSC_NB)]),
        'answer-key': ('out', 'Tentative answer keys came out on 13 January 2026.', [
            ('2026-01-13', 'SSC notice: tentative answer keys, Delhi Police Constable 2025', *SSC_NB)]),
        'result': ('out', 'The computer-based exam result (candidates for PE&MT and document verification) came out on 19 June 2026.', [
            ('2026-06-19', 'SSC notice: result of the computer-based exam, candidates for PE&MT and DV', *SSC_NB)]),
        'cut-off': ('ref', 'Look for the cut-off marks in SSC\'s result notice of 19 June 2026. SSC result notices normally give category-wise cut-offs.', [
            ('2026-06-19', 'SSC notice: result of the computer-based exam', *SSC_NB)]),
    }),
    'UPSC': dict(cycle='2027', portal=UPSC_CAL, body='upsc', stages={
        'notification': ('soon', 'UPSC will notify Civil Services (Prelims) 2027 on 13 January 2027. The prelims is on 23 May 2027.', [
            ('2027-01-13', 'Notification of Civil Services (Preliminary) Examination 2027 (also for Indian Forest Service prelims)', *UPSC_CAL),
            ('2027-05-23', 'Civil Services (Preliminary) Examination 2027', *UPSC_CAL)]),
        'admit-card': ('none', 'The prelims 2027 e-admit card is not announced yet. For CSE 2026, the Mains e-admit card came out on 14 August 2026.', [
            ('2026-08-14', 'e-Admit card, Civil Services (Main) 2026', *UPSC_CSM)]),
        'answer-key': ('none', 'UPSC does not publish a prelims answer key right after the exam; it releases the keys only after the whole cycle ends with the final result.', []),
        'result': ('out', 'The CSE 2026 Mains (written) result came out on 5 November 2026. The interviews are on; the final result is not announced yet.', [
            ('2026-11-05', 'Written result, Civil Services (Main) 2026', *UPSC_CSM),
            ('2026-11-17', 'Interview schedule, Civil Services (Main) 2026', *UPSC_CSM),
            ('2026-12-01', 'e-Summon letters for the interview', *UPSC_CSM)]),
        'cut-off': ('none', 'UPSC publishes cut-off marks for CSE 2026 only after the final result, which is not out yet.', []),
    }),
    'NDA': dict(cycle='2027', portal=UPSC_NDA, body='upsc', stages={
        'notification': ('out', 'NDA & NA (I) 2027 is notified (notice 03/2027). UPSC extended the last date to apply to 24 December 2026, 6 pm.', [
            ('2026-12-24', 'Extended last date to apply, NDA & NA (I) 2027 (6:00 pm, upsconline.gov.in)', *UPSC_NDA)]),
        'admit-card': ('none', 'The e-admit card is not out yet. The exam is on 11 April 2027.', [
            ('2027-04-11', 'NDA & NA (I) 2027 written exam', *UPSC_NDA)]),
        'answer-key': ('none', 'UPSC does not publish the answer key right after the exam; it releases it after the final result of the cycle.', []),
        'result': ('none', 'The written result is not announced yet. The exam is on 11 April 2027.', []),
        'cut-off': ('none', 'UPSC publishes NDA cut-off marks after the final result of the cycle.', []),
    }),
    'CDS': dict(cycle='2027', portal=UPSC_CDS, body='upsc', stages={
        'notification': ('out', 'CDS (I) 2027 is notified (notice 04/2027). UPSC extended the last date to apply to 24 December 2026, 6 pm.', [
            ('2026-12-24', 'Extended last date to apply, CDS (I) 2027 (6:00 pm, upsconline.gov.in)', *UPSC_CDS)]),
        'admit-card': ('none', 'The e-admit card is not out yet. The exam is on 11 April 2027.', [
            ('2027-04-11', 'CDS (I) 2027 written exam', *UPSC_CDS)]),
        'answer-key': ('none', 'UPSC does not publish the answer key right after the exam; it releases it after the final result of the cycle.', []),
        'result': ('none', 'The written result is not announced yet. The exam is on 11 April 2027.', []),
        'cut-off': ('none', 'UPSC publishes CDS cut-off marks after the final result of the cycle.', []),
    }),
    'ESE': dict(cycle='2027', portal=UPSC_ACT, body='upsc', stages={
        'notification': ('out', 'ESE 2027 is notified (notice 02/2027-ENGG); applications have closed.', []),
        'admit-card': ('none', 'The prelims e-admit card is not out yet. The prelims is on 31 January 2027.', [
            ('2027-01-31', 'Engineering Services (Preliminary) Examination 2027', *UPSC_ACT)]),
        'answer-key': ('none', 'UPSC does not publish the answer key right after the exam; it releases it after the final result of the cycle.', []),
        'result': ('none', 'The prelims result is not announced yet.', []),
        'cut-off': ('none', 'UPSC publishes ESE cut-off marks after the final result of the cycle.', []),
    }),
    'JEEM': dict(cycle='2027', portal=JEE_S, body='nta', stages={
        'notification': ('out', 'JEE Main 2027 Session 1 is notified; applications and corrections have closed. Session 2 dates are not announced yet.', [
            ('2026-10-24', 'NTA notice: applications for JEE Main 2027 Session 1 (24 October to 22 November 2026)', *JEE_N),
            ('2026-11-26', 'Last date of late application with a late fee of Rs 500', *JEE_N),
            ('2026-11-29', 'Correction window closes (opened 27 November)', *JEE_N)]),
        'admit-card': ('soon', 'NTA will announce exam cities on 30 December 2026 and release admit cards on 13 January 2027.', [
            ('2026-12-30', 'Announcement of the city of examination (city intimation slip)', *JEE_N),
            ('2027-01-13', 'Admit cards on the NTA website', *JEE_N),
            ('2027-01-20', 'Session 1 exam: 20, 21, 22, 23, 24 and 28 January 2027', *JEE_N)]),
        'answer-key': ('none', 'The Session 1 provisional answer key is not announced yet. NTA releases it after the exam, with a window to challenge it.', []),
        'result': ('none', 'The Session 1 result date is not given in NTA\'s notice.', []),
        'cut-off': ('none', 'JEE Main has no cut-off for the Main itself; the qualifying cut-off for JEE Advanced comes with the final (Session 2) result.', []),
    }),
    'NEET': dict(cycle='2027', portal=NEET_S, body='nta', stages={
        'notification': ('none', 'The NEET UG 2027 information bulletin is not out yet. On 15 December 2026, neet.nta.nic.in still showed only the 2026 bulletin.', []),
        'admit-card': ('none', 'Not announced for 2027. For NEET UG 2026, admit cards came out on 20 June 2026 for the exam on 21 June 2026.', [
            ('2026-06-20', 'NTA notice: download of admit cards for the NEET (UG) 2026 exam on 21 June 2026', *NEET_A)]),
        'answer-key': ('none', 'Not announced for 2027. For NEET UG 2026, provisional keys came out on 25 June and final keys on 16 July 2026.', [
            ('2026-06-25', 'NTA: provisional answer keys, NEET (UG) 2026', *NEET_P),
            ('2026-07-16', 'NTA: final answer keys, NEET (UG) 2026', *NEET_K)]),
        'result': ('none', 'Not announced for 2027. The NEET UG 2026 result came out on 16 July 2026.', [
            ('2026-07-16', 'NTA press release: NEET (UG) 2026 results', *NEET_R)]),
        'cut-off': ('none', 'Not announced for 2027. NTA gives the qualifying percentiles with the result; for 2026 the result press release came out on 16 July 2026.', [
            ('2026-07-16', 'NTA press release: NEET (UG) 2026 results', *NEET_R)]),
    }),
    'UGCNET': dict(cycle='December 2026', portal=NET_S, body='nta', stages={
        'notification': ('out', 'UGC NET December 2026 applications and corrections have closed.', []),
        'admit-card': ('out', 'NTA released UGC NET December 2026 admit cards on 8 December 2026. The last exam day is 21 December 2026, which also has a re-exam in Rajasthani.', [
            ('2026-12-08', 'NTA: UGC-NET December 2026 admit card released', *NET_A),
            ('2026-12-18', 'NTA notice: subjects for the last exam day, 21 December 2026, including a re-exam in Rajasthani because of a display problem in the Hindi version of Paper 1 on 16 December (candidates bring their old admit card)', 'NTA notice of 18 December 2026 (ugcnet.nta.nic.in)', 'https://cdnbbsr.s3waas.gov.in/s301eee509ee2f68dc6014898c309e86bf/uploads/2026/12/202612191979988806.pdf'),
            ('2026-12-21', 'UGC NET December 2026: last exam day', 'NTA notice of 18 December 2026 (ugcnet.nta.nic.in)', 'https://cdnbbsr.s3waas.gov.in/s301eee509ee2f68dc6014898c309e86bf/uploads/2026/12/202612191979988806.pdf')]),
        'answer-key': ('none', 'The provisional answer key for December 2026 is not announced yet.', []),
        'result': ('none', 'The December 2026 result is not announced yet.', []),
        'cut-off': ('none', 'Subject-wise cut-offs for JRF and Assistant Professor come with the result.', []),
    }),
    'CTET': dict(cycle='December 2026', portal=CTET_S, body='cbse', stages={
        'notification': ('out', 'The December 2026 CTET (22nd edition) was held on 12 and 13 December 2026.', [
            ('2026-09-14', 'CBSE notice: exam dates for the 22nd edition of CTET (12 and 13 December 2026)', *CTET_D)]),
        'admit-card': ('out', 'CBSE released CTET December 2026 admit cards on ctet.nic.in before the exam.', [
            ('2026-12-06', 'CBSE press release: do\'s and don\'ts for CTET December 2026 candidates', 'CBSE press release (ctet.nic.in)', 'https://ctet.nic.in/press-release-dos-and-donts-for-candidates-for-ctet-dec-2026/'),
            ('2026-12-12', 'CTET December 2026 exam (12 and 13 December)', *CTET_D)]),
        'answer-key': ('none', 'The CTET December 2026 answer key is not announced yet.', []),
        'result': ('none', 'The CTET December 2026 result is not announced yet.', []),
        'cut-off': ('none', 'CTET has a fixed pass mark: 60% (90 of 150). State and reserved-category relaxations follow government rules.', []),
    }),
    'CLAT': dict(cycle='2027', portal=CLAT_S, body='clat', stages={
        'notification': ('out', 'CLAT 2027 was held on Sunday 6 December 2026, 2 pm to 4 pm.', [
            ('2026-07-22', 'Consortium press release: CLAT 2027 on 6 December 2026, 2 pm to 4 pm', *CLAT_P)]),
        'admit-card': ('out', 'The exam was held on 6 December 2026.', [
            ('2026-12-06', 'CLAT 2027 exam, 2 pm to 4 pm', *CLAT_P)]),
        'answer-key': ('out', 'The final answer key came out on 18 December 2026. It changes four UG answers (one in General Knowledge, three in Quantitative Techniques) and three PG answers.', [
            ('2026-12-09', 'Notice on the CLAT 2027 page: provisional answer keys and objections', 'Consortium of NLUs: CLAT 2027', 'https://consortiumofnlus.ac.in/clat-2027/'),
            ('2026-12-18', 'Notice on the CLAT 2027 page: final answer keys for UG and PG', 'Consortium of NLUs: CLAT 2027', 'https://consortiumofnlus.ac.in/clat-2027/')]),
        'result': ('out', 'CLAT 2027 results were declared on 18 December 2026. Candidates download their scorecards by logging in on the CLAT 2027 portal.', [
            ('2026-12-18', 'Notice on the CLAT 2027 page: CLAT 2027 results declared; scorecards in candidate login', 'Consortium of NLUs: CLAT 2027', 'https://consortiumofnlus.ac.in/clat-2027/'),
            ('2026-12-18', 'Counselling registration opens at 6 pm (fee Rs 30,000 general, Rs 20,000 SC/ST/OBC/BC/EWS/PwD)', 'Consortium of NLUs: CLAT 2027', 'https://consortiumofnlus.ac.in/clat-2027/'),
            ('2026-12-28', 'Counselling registration closes at 10 pm', 'Consortium of NLUs: CLAT 2027', 'https://consortiumofnlus.ac.in/clat-2027/')]),
        'cut-off': ('soon', 'NLU-wise closing ranks come with the counselling allotment lists. The first list is due on 7 January 2027 at 10 am.', [
            ('2027-01-07', 'First allotment list, 10 am (confirm by 15 January, 1 pm)', 'Consortium of NLUs: CLAT 2027', 'https://consortiumofnlus.ac.in/clat-2027/'),
            ('2027-01-22', 'Second allotment list, 10 am', 'Consortium of NLUs: CLAT 2027', 'https://consortiumofnlus.ac.in/clat-2027/'),
            ('2027-02-05', 'Third allotment list, 10 am', 'Consortium of NLUs: CLAT 2027', 'https://consortiumofnlus.ac.in/clat-2027/'),
            ('2027-03-15', 'Fourth allotment list, 10 am', 'Consortium of NLUs: CLAT 2027', 'https://consortiumofnlus.ac.in/clat-2027/'),
            ('2027-03-29', 'Fifth and final allotment list, 10 am', 'Consortium of NLUs: CLAT 2027', 'https://consortiumofnlus.ac.in/clat-2027/')]),
    }),
    'GATE': dict(cycle='2027', portal=GATE_S, body='gate', stages={
        'notification': ('out', 'GATE 2027 (organised by IIT Madras) registration has closed.', [
            ('2026-09-02', 'GOAPS registration opened', *GATE_S),
            ('2026-10-16', 'Special registration window closed (with late fee)', *GATE_S),
            ('2026-11-30', 'Rectification window for application defects closes', *GATE_S)]),
        'admit-card': ('soon', 'Exam cities will be allotted on 4 January 2027. The admit card date is listed as "to be announced".', [
            ('2027-01-04', 'Exam city allotment', *GATE_S),
            ('2027-02-06', 'GATE 2027 exam: 6, 7, 13, 14, 20 and 21 February 2027', *GATE_S)]),
        'answer-key': ('none', 'The answer key date is not given on the GATE 2027 important dates page.', []),
        'result': ('soon', 'GATE 2027 results will be announced on 19 March 2027.', [
            ('2027-03-19', 'Announcement of GATE 2027 results', *GATE_S)]),
        'cut-off': ('none', 'Paper-wise qualifying marks come with the result on 19 March 2027.', []),
    }),
}

# How to get each document, by exam body (steps that hold for every exam of that body).
HOW = {
    'ssc': {'admit-card': ['Open ssc.gov.in (the official website only) and log in with your registration number and password.',
                           'Find the admission certificate for your exam under your candidate dashboard.',
                           'Download and print it; check your name, photo, exam centre, date, shift and reporting time.',
                           'Carry the printed certificate and an original photo ID to the centre.'],
            'answer-key': ['Open the SSC notice for the answer key on ssc.gov.in.',
                           'Log in with your registration number and password to see your response sheet against the key.',
                           'Challenge a question only within the window in the notice; SSC charges a fee per challenge.'],
            'result': ['Open the result notice on ssc.gov.in (Result section or notice board).',
                       'Download the PDF lists of qualified candidates and search for your roll number (Ctrl+F).',
                       'The notice also explains the next stage and how marks will be shown.']},
    'upsc': {'admit-card': ['Open upsconline.gov.in when UPSC announces the e-admit card.',
                            'Log in with your registration ID or roll number and date of birth.',
                            'Print the e-admit card and carry it with the photo ID card named in it.'],
             'answer-key': ['UPSC answer keys are published on upsc.gov.in only after the final result of the cycle.'],
             'result': ['Open the exam page on upsc.gov.in and open the result PDF.',
                        'Search for your roll number; UPSC lists roll numbers of qualified candidates.']},
    'nta': {'admit-card': ['Open the NTA website of your exam (for example jeemain.nta.nic.in).',
                           'Use the admit card link and log in with your application number and date of birth or password.',
                           'Print it; read the instructions on the last pages and carry a photo ID.'],
            'answer-key': ['Open the NTA website of your exam and log in with your application number.',
                           'View your recorded responses and the provisional key.',
                           'Challenge an answer within the dates NTA gives, by paying the fee per question.'],
            'result': ['Open the NTA website of your exam and use the score card link.',
                       'Log in with your application number and date of birth or password.',
                       'Download the score card; NTA does not post score cards by mail.']},
    'cbse': {'admit-card': ['Open ctet.nic.in and use the admit card link for the current CTET edition.',
                            'Log in with your application number and date of birth.',
                            'Print it and carry it with a photo ID.'],
             'answer-key': ['When CBSE releases it, open ctet.nic.in and use the answer key link.',
                            'Log in to see your OMR sheet and the provisional key, and challenge within the dates given.'],
             'result': ['Open ctet.nic.in when CBSE announces the result.',
                        'Log in with your roll number to see your marks and download the mark sheet.']},
    'clat': {'admit-card': ['Log in to your CLAT account on consortiumofnlus.ac.in.',
                            'Download the admit card and carry it with a photo ID.'],
             'answer-key': ['Log in to your CLAT account on consortiumofnlus.ac.in.',
                            'Download the provisional answer key and raise objections within the window given, paying the fee per objection.'],
             'result': ['Log in to your CLAT account on consortiumofnlus.ac.in to see your score and rank.',
                        'Register for counselling within the dates the Consortium gives.']},
    'gate': {'admit-card': ['Log in to the GOAPS portal of the organising IIT with your enrolment ID or email and password.',
                            'Download the admit card when it is released and carry it with the photo ID you gave in your application.'],
             'answer-key': ['Log in to GOAPS to see your response sheet, then the provisional key, and contest answers within the window.'],
             'result': ['Log in to GOAPS on the result date to see your marks; the score card can be downloaded later from the same portal.']},
}
