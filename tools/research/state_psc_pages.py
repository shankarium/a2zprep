#!/usr/bin/env python3
"""Write the exam facts for the eight state civil services exams added from the
December 2026 content release into tools/data.json (guide, syllabus, updates,
dates). Idempotent: running it again replaces the same entries.
Usage: python3 tools/research/state_psc_pages.py [--remove]

Facts were read on 13 December 2026 from the sources listed in each entry.
Cycle-specific facts (vacancies, dates, age as on a date) are always tied to a
named notification or cycle, never stated as permanent.
"""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, '..', 'data.json')
CHK = os.path.join(HERE, '..', 'checked.json')
TODAY = '2026-12-13'
UPD_DAY = '13 December 2026'

def stage(name, time, neg, rows):
    return {'name': name, 'time': time, 'neg': neg, 'rows': rows}

GUIDE, SYL, UPD, AWAIT, UPC = {}, {}, {}, [], []

# ---------------------------------------------------------------- UPPSC PCS
GUIDE['UPPCS'] = dict(
    name='UPPSC PCS', full='Uttar Pradesh Public Service Commission – Combined State/Upper Subordinate Services Examination (PCS)',
    body='Uttar Pradesh Public Service Commission (UPPSC)', site='uppsc.up.nic.in', freq='About once a year', q='grad', age=[21, 40],
    ageNote='In the 2026 notification the age limit was 21 to 40 as on 1 July 2026. Reserved categories of Uttar Pradesh get relaxation as per state rules. Check the notification for your post.',
    vac='About 500 in the 2026 cycle (provisional, as reported when the notification came out in June 2026)',
    about="Uttar Pradesh's main civil services exam. One prelims, mains and interview process fills Deputy Collector, Deputy Superintendent of Police, Block Development Officer, Commercial Tax Officer and many other Group A and B posts.",
    who='Graduates who want an officer-level job in Uttar Pradesh. The exam is close to the UPSC pattern, with General Hindi and two papers on Uttar Pradesh in the mains.',
    qual='A bachelor’s degree from a recognised university. A few posts ask for a specific degree, such as science for Food Safety Officer.',
    posts=[['Deputy Collector (SDM)', 'Revenue', 'Level 10', '₹56,100'], ['Deputy Superintendent of Police', 'Home (Police)', 'Level 10', '₹56,100'],
           ['Block Development Officer', 'Rural Development', 'Level 10', '₹56,100'], ['Commercial Tax Officer and other posts', 'Various departments', 'As notified', 'See notification']],
    role=['Deputy Collector: revenue administration, magistrate duties, elections and disaster relief at sub-division level.',
          'DSP: supervises police stations, investigation and law and order in a circle.',
          'BDO: runs rural development schemes in a block.'],
    career=[['Deputy Collector / DSP / BDO', 'Starting post'], ['Additional District Magistrate / Additional SP', 'Promotion'], ['IAS / IPS (state quota)', 'Promotion of senior state officers']],
    careerNote='Senior PCS and PPS officers can be promoted into the IAS and IPS against the state promotion quota.',
    select=['Prelims: General Studies Paper I (150 questions, 200 marks) and CSAT Paper II (100 questions, 200 marks, qualifying at 33%)',
            'Mains (descriptive): General Hindi, Essay and six General Studies papers, two of them on Uttar Pradesh',
            'Interview (100 marks)', 'Final merit on mains and interview marks'],
    relax='Reserved categories domiciled in Uttar Pradesh get upper age relaxation (5 years for SC, ST and OBC; more for persons with disabilities) as per state rules.',
    src=[['PW: UPPSC PCS 2026 notification, pattern and dates', 'https://www.pw.live/state-psc/exams/uppsc-pcs-2026'],
         ['UPPSC (official website)', 'https://uppsc.up.nic.in']],
    papers=[['UPPSC (official website): question papers and answer keys are posted after each exam', 'https://uppsc.up.nic.in']])
SYL['UPPCS'] = dict(
    name='UPPSC PCS', level='Graduate',
    weight={'Prelims Paper I: General Studies': [['General studies (all topics below)', 150, 150]],
            'Prelims Paper II: CSAT (qualifying)': [['Comprehension, reasoning, decision making, basic maths, English and Hindi', 100, 100]]},
    stages=[stage('Prelims (objective)', '2 hours per paper', '−⅓ of the question’s marks per wrong answer',
                  [['Paper I: General Studies', 150, 200], ['Paper II: CSAT (qualifying, 33%)', 100, 200]]),
            stage('Mains (written, descriptive)', '3 hours per paper', 'None',
                  [['General Hindi', None, 150], ['Essay', None, 150], ['General Studies Papers I to IV', None, 800], ['General Studies Papers V and VI (Uttar Pradesh)', None, 400]]),
            stage('Interview', '—', 'None', [['Personality test', None, 100]])],
    wsrc='Paper sizes from the official exam pattern. A topic-wise count of recent papers has not been added yet.',
    note='Practice here covers prelims general studies with Uttar Pradesh GK, plus basic maths and reasoning for CSAT. The mains is descriptive.',
    official={'Prelims Paper I: General Studies': ['Current events of national and international importance', 'History of India and the Indian National Movement',
                                                    'Indian and world geography', 'Indian polity and governance', 'Economic and social development',
                                                    'General issues on environmental ecology, biodiversity and climate change', 'General science'],
              'Prelims Paper II: CSAT': ['Comprehension', 'Interpersonal skills and communication', 'Logical reasoning and analytical ability',
                                          'Decision making and problem solving', 'General mental ability', 'Elementary mathematics up to Class 10',
                                          'General English up to Class 10', 'General Hindi up to Class 10']},
    officialSrc=['UPPSC (official website): syllabus in the notification', 'https://uppsc.up.nic.in'])
UPD['UPPCS'] = dict(updated=UPD_DAY, official=['Uttar Pradesh Public Service Commission', 'https://uppsc.up.nic.in'],
    intro='The 2026 prelims was held on 6 December 2026. UPPSC publishes the answer key and the prelims result on uppsc.up.nic.in.',
    stages=[['Applications', 'June to early August 2026 (closed)', 'done'], ['Prelims', '6 December 2026', 'done'],
            ['Answer key and prelims result', 'Published by UPPSC after the exam', 'next'], ['Mains and interview', 'Dates to be announced', 'wait']],
    src=[['PW: UPPSC PCS 2026', 'https://www.pw.live/state-psc/exams/uppsc-pcs-2026']])
AWAIT.append(dict(code='UPPCS', note='UPPSC PCS 2026: prelims held on 6 December 2026. The answer key, result and mains dates are awaited.',
                  src=['PW: UPPSC PCS 2026', 'https://www.pw.live/state-psc/exams/uppsc-pcs-2026']))

# ---------------------------------------------------------------- RPSC RAS
GUIDE['RAS'] = dict(
    name='RPSC RAS', full='Rajasthan Public Service Commission – Rajasthan State and Subordinate Services Combined Competitive Examination (RAS/RTS)',
    body='Rajasthan Public Service Commission (RPSC)', site='rpsc.rajasthan.gov.in', freq='About once a year', q='grad', age=[21, 40],
    ageNote='Age 21 to 40 in the 2026 notification. Women and reserved categories of Rajasthan get relaxation as per state rules. Check the notification for the date age is counted on.',
    vac='About 605 in the 2026 cycle (192 State Services and about 413 Subordinate Services, as reported when the notification came out)',
    about="Rajasthan's main civil services exam. It fills Rajasthan Administrative Service, Rajasthan Police Service, Rajasthan Accounts Service and many subordinate services.",
    who='Graduates who want an officer-level job in Rajasthan. Rajasthan history, culture, geography and economy carry a large share of the prelims.',
    qual='A bachelor’s degree in any subject from a recognised university. Final-year students can apply but must pass before the mains.',
    posts=[['RAS officer (Sub Divisional Officer)', 'State Services', 'As notified', 'See notification'], ['RPS officer (Deputy Superintendent of Police)', 'State Services', 'As notified', 'See notification'],
           ['Tehsildar and other subordinate posts', 'Subordinate Services', 'As notified', 'See notification']],
    role=['RAS: sub-division administration, revenue courts, elections and government schemes.', 'RPS: police supervision of a circle or sub-division.',
          'Subordinate services: tehsil, cooperative, commercial tax and other departmental work.'],
    career=[['SDO / DSP', 'Starting post'], ['Additional Collector / Additional SP', 'Promotion'], ['IAS / IPS (state quota)', 'Promotion of senior state officers']],
    careerNote='Senior RAS and RPS officers can be promoted into the IAS and IPS against the state promotion quota.',
    select=['Prelims: one objective General Knowledge and General Science paper (150 questions, 200 marks); screening only',
            'Mains (descriptive): General Studies Papers I, II and III and General Hindi and General English (200 marks each, 800 total)',
            'Interview (100 marks)', 'Final merit on mains and interview marks'],
    relax='Women, SC, ST, OBC, MBC and EWS candidates of Rajasthan get upper age relaxation as per state rules.',
    src=[['Careers360: RPSC RAS 2026 notification', 'https://competition.careers360.com/articles/rpsc-ras-2026-notification-out-605-vacancies-announced'],
         ['PW: RAS exam pattern', 'https://www.pw.live/state-psc/exams/ras-exam-pattern'], ['RPSC (official website)', 'https://rpsc.rajasthan.gov.in']],
    papers=[['RPSC (official website): question papers and answer keys are posted after each exam', 'https://rpsc.rajasthan.gov.in']])
SYL['RAS'] = dict(
    name='RPSC RAS', level='Graduate',
    weight={'General Knowledge and General Science': [['Rajasthan history, art, culture, geography, polity and economy', 63, 63], ['Logical reasoning and mental ability', 20, 20],
                                                     ['Current affairs', 14, 14], ['Indian polity and governance', 11, 11], ['Indian history (ancient, medieval, modern)', 9, 9],
                                                     ['World and Indian geography', 9, 9], ['Economy', 7, 7], ['Science and technology', 12, 12], ['Environment and ecology', 5, 5]]},
    stages=[stage('Prelims (objective)', '3 hours', '−⅓ mark per wrong answer. Each question has a fifth bubble to mark it as not attempted; filling no bubble at all also loses ⅓',
                  [['General Knowledge and General Science', 150, 200]]),
            stage('Mains (written, descriptive)', '3 hours per paper', 'None',
                  [['General Studies I', None, 200], ['General Studies II', None, 200], ['General Studies III', None, 200], ['General Hindi and General English', None, 200]]),
            stage('Interview', '—', 'None', [['Personality test', None, 100]])],
    wsrc='Question counts in the RAS prelims of 6 December 2026, as analysed by Drishti IAS (drishtiias.com/state-pcs/ras-prelims-2026-paper-analysis), grouped here.',
    note='Practice here covers Rajasthan GK and the general studies base for the prelims, plus reasoning and basic maths. The mains is descriptive.',
    official={'Prelims: General Knowledge and General Science': ['History, art, culture, literature, tradition and heritage of Rajasthan', 'Indian history', 'History of the modern world',
                                                                 'Geography of the world and India', 'Geography of Rajasthan', 'Indian Constitution, political system and governance',
                                                                 'Political and administrative system of Rajasthan', 'Economic concepts and the Indian economy', 'Economy of Rajasthan',
                                                                 'Science and technology', 'Reasoning and mental ability', 'Current affairs']},
    officialSrc=['RPSC (official website): syllabus in the notification', 'https://rpsc.rajasthan.gov.in'])
UPD['RAS'] = dict(updated=UPD_DAY, official=['Rajasthan Public Service Commission', 'https://rpsc.rajasthan.gov.in'],
    intro='The 2026 RAS prelims was held on 6 December 2026. RPSC publishes the model answer key, invites objections, and then declares the prelims result.',
    stages=[['Applications', 'June to July 2026 (closed)', 'done'], ['Prelims', '6 December 2026', 'done'],
            ['Model answer key and objections', 'Published by RPSC after the exam', 'next'], ['Prelims result, mains and interview', 'Dates to be announced', 'wait']],
    src=[['Drishti IAS: RAS prelims 2026 analysis', 'https://www.drishtiias.com/state-pcs/ras-prelims-2026-paper-analysis']])
AWAIT.append(dict(code='RAS', note='RPSC RAS 2026: prelims held on 6 December 2026. The answer key, result and mains dates are awaited.',
                  src=['Drishti IAS: RAS prelims 2026 analysis', 'https://www.drishtiias.com/state-pcs/ras-prelims-2026-paper-analysis']))

# ---------------------------------------------------------------- MPSC Rajyaseva
GUIDE['MPSCRS'] = dict(
    name='MPSC Rajyaseva', full='Maharashtra Public Service Commission – State Services Examination (Rajyaseva)',
    body='Maharashtra Public Service Commission (MPSC)', site='mpsc.gov.in', freq='About once a year', q='grad', age=[19, 38],
    ageNote='Open category up to 38 in recent notifications; reserved categories get more. The minimum age depends on the post. Check the notification you apply under.',
    vac='238 State Services posts in the 2026 cycle (Advt. 132/2025, after corrigenda raised it from 87)',
    about="Maharashtra's main civil services exam. A common prelims leads to a descriptive mains and an interview for Deputy Collector, Deputy Superintendent of Police, Assistant Commissioner of Sales Tax and other gazetted posts.",
    who='Graduates who want an officer-level job in Maharashtra and can work in Marathi. Since 2025 the mains is descriptive, like the UPSC mains.',
    qual='A bachelor’s degree from a recognised university for most posts; some posts need a specific degree. Adequate knowledge of Marathi is required.',
    posts=[['Deputy Collector', 'Revenue', 'As notified', 'See notification'], ['Deputy Superintendent of Police', 'Home (Police)', 'As notified', 'See notification'],
           ['Assistant Commissioner of Sales Tax and other posts', 'Various departments', 'As notified', 'See notification']],
    role=['Deputy Collector: revenue administration, magistrate duties and government schemes.', 'DSP: police supervision of a sub-division.',
          'Other posts run departmental work such as taxes, cooperation and rural development.'],
    career=[['Deputy Collector / DSP', 'Starting post'], ['Additional Collector / Additional SP', 'Promotion'], ['IAS / IPS (state quota)', 'Promotion of senior state officers']],
    careerNote='Senior Maharashtra state officers can be promoted into the IAS and IPS against the state promotion quota.',
    select=['Prelims: General Studies Paper I (100 questions, 200 marks) and CSAT Paper II (80 questions, 200 marks, qualifying at 33%); screening',
            'Mains (descriptive): Marathi and English (qualifying), Essay, General Studies papers and an optional subject (1,750 marks for State Services)',
            'Interview', 'Final merit on mains and interview marks'],
    relax='Reserved categories, persons with disabilities, ex-servicemen, sportspersons and orphans get relaxation as per Maharashtra government rules.',
    src=[['PW: MPSC Rajyaseva prelims 2026 analysis', 'https://www.pw.live/state-psc/exams/mpsc-rajyaseva-prelims-2026-exam-analysis'], ['MPSC (official website)', 'https://mpsc.gov.in']],
    papers=[['MPSC (official website): question papers and answer keys are posted after each exam', 'https://mpsc.gov.in']])
SYL['MPSCRS'] = dict(
    name='MPSC Rajyaseva', level='Graduate',
    weight={'Prelims Paper I: General Studies': [['General studies (all topics below)', 100, 100]],
            'Prelims Paper II: CSAT (qualifying)': [['Comprehension, reasoning, decision making and basic numeracy', 80, 80]]},
    stages=[stage('Prelims (objective)', '2 hours per paper', '−¼ of the question’s marks per wrong answer',
                  [['Paper I: General Studies', 100, 200], ['Paper II: CSAT (qualifying, 33%)', 80, 200]]),
            stage('Mains (written, descriptive)', '3 hours per paper', 'None',
                  [['Marathi and English (qualifying)', None, None], ['Essay, General Studies papers and optional subject (merit)', None, 1750]]),
            stage('Interview', '—', 'None', [['Personality test', None, None]])],
    wsrc='Paper sizes from the 2026 prelims as reported by PW (pw.live). A topic-wise count of recent papers has not been added yet.',
    note='Practice here covers prelims general studies with Maharashtra GK, plus basic maths and reasoning for CSAT. The mains is descriptive.',
    official={'Prelims Paper I: General Studies': ['Current events of state, national and international importance', 'History of India (with special reference to Maharashtra) and the Indian National Movement',
                                                    'Maharashtra, India and world geography', 'Maharashtra and India: polity and governance', 'Economic and social development',
                                                    'General issues on environmental ecology, biodiversity and climate change', 'General science'],
              'Prelims Paper II: CSAT': ['Comprehension', 'Interpersonal skills including communication skills', 'Logical reasoning and analytical ability',
                                          'Decision making and problem solving', 'General mental ability', 'Basic numeracy and data interpretation',
                                          'Marathi and English language comprehension (Class 10 level)']},
    officialSrc=['MPSC (official website): syllabus in the notification', 'https://mpsc.gov.in'])
UPD['MPSCRS'] = dict(updated=UPD_DAY, official=['Maharashtra Public Service Commission', 'https://mpsc.gov.in'],
    intro='The 2026 State Services prelims (Advt. 132/2025) was held on 31 May 2026. The mains, first set for 3 October 2026, was postponed; MPSC has not announced the new date.',
    stages=[['Applications', '31 December 2025 to 20 January 2026 (closed)', 'done'], ['Prelims', '31 May 2026', 'done'],
            ['Mains', 'Postponed; new date to be announced', 'next'], ['Interview', 'After the mains result', 'wait']],
    src=[['PW: MPSC State Services mains 2026 postponed', 'https://www.pw.live/news/mpsc-exam-2026-postponed-state-services-civil-engineering-group-b-mains']])
AWAIT.append(dict(code='MPSCRS', note='MPSC State Services 2026 mains: postponed from 3 October 2026; the new date has not been announced.',
                  src=['PW: MPSC State Services mains 2026 postponed', 'https://www.pw.live/news/mpsc-exam-2026-postponed-state-services-civil-engineering-group-b-mains']))

# ---------------------------------------------------------------- TNPSC Group 1
GUIDE['TNG1'] = dict(
    name='TNPSC Group 1', full='Tamil Nadu Public Service Commission – Combined Civil Services Examination I (Group 1)',
    body='Tamil Nadu Public Service Commission (TNPSC)', site='tnpsc.gov.in', freq='About once a year', q='grad', age=[21, 34],
    ageNote='In the 2026 notification: minimum 21; maximum 34 for general candidates (35 for Assistant Commissioner, Commercial Taxes with a law degree) and 39 for reserved categories.',
    vac='Small: a few dozen posts a year (the 2026 notification was reported with 26 to 46 posts; check the official notification)',
    about="Tamil Nadu's top civil services exam. It fills Deputy Collector, Deputy Superintendent of Police, Assistant Commissioner (Commercial Taxes), Deputy Registrar of Co-operative Societies and other Group 1 posts.",
    who='Graduates who want an officer-level job in Tamil Nadu. Tamil Nadu history, culture and development administration carry weight, and the mains has a Tamil eligibility test.',
    qual='A bachelor’s degree from a recognised university. Some posts give preference to specific degrees or experience.',
    posts=[['Deputy Collector', 'Revenue', 'Level 22', '₹56,100'], ['Deputy Superintendent of Police', 'Home (Police)', 'Level 22', '₹56,100'],
           ['Assistant Commissioner (Commercial Taxes) and other posts', 'Various departments', 'As notified', 'See notification']],
    role=['Deputy Collector: revenue divisional work, magistrate duties and welfare schemes.', 'DSP: police supervision of a sub-division.',
          'Other posts run tax, cooperative, labour and rural development work.'],
    career=[['Deputy Collector / DSP', 'Starting post'], ['District Revenue Officer / Additional SP', 'Promotion'], ['IAS / IPS (state quota)', 'Promotion of senior state officers']],
    careerNote='Senior Tamil Nadu state officers can be promoted into the IAS and IPS against the state promotion quota.',
    select=['Prelims: one objective paper of 200 questions (175 general studies, 25 aptitude and mental ability), 300 marks; screening only',
            'Mains (descriptive): Tamil eligibility test (qualifying) and General Studies Papers I, II and III (250 marks each)',
            'Interview (100 marks)', 'Final merit on mains and interview marks'],
    relax='Reserved categories (BC, MBC, SC, ST and others) get an upper age limit of 39 in the 2026 notification.',
    src=[['Testbook: TNPSC Group 1 notification 2026', 'https://testbook.com/news/tnpsc-group-1-notification-2026/'], ['TNPSC (official website)', 'https://www.tnpsc.gov.in']],
    papers=[['TNPSC (official website): question papers and answer keys are posted after each exam', 'https://www.tnpsc.gov.in']])
SYL['TNG1'] = dict(
    name='TNPSC Group 1', level='Graduate',
    weight={'Prelims': [['General studies (degree standard)', 175, 175], ['Aptitude and mental ability (SSLC standard)', 25, 25]]},
    stages=[stage('Prelims (objective)', '3 hours', 'None', [['General Studies', 175, 250], ['Aptitude and Mental Ability', 25, 50]]),
            stage('Mains (written, descriptive)', '3 hours per paper', 'None',
                  [['Tamil eligibility test (qualifying)', None, 100], ['General Studies Paper I', None, 250], ['General Studies Paper II', None, 250], ['General Studies Paper III', None, 250]]),
            stage('Interview', '—', 'None', [['Personality test', None, 100]])],
    wsrc='Section sizes from the official prelims pattern. A topic-wise count of recent papers has not been added yet.',
    note='Practice here covers Tamil Nadu GK and the general studies base for the prelims, plus aptitude and mental ability. The mains is descriptive.',
    official={'Prelims: General Studies (degree standard)': ['General science', 'Current events', 'Geography of India', 'History and culture of India',
                                                             'Indian polity', 'Indian economy', 'Indian national movement',
                                                             'History, culture, heritage and socio-political movements in Tamil Nadu', 'Development administration in Tamil Nadu'],
              'Prelims: Aptitude and Mental Ability (SSLC standard)': ['Simplification, percentage, HCF and LCM', 'Ratio and proportion', 'Simple and compound interest, area, volume, time and work',
                                                                       'Logical reasoning, puzzles, dice, visual reasoning, number series']},
    officialSrc=['TNPSC (official website): syllabus', 'https://www.tnpsc.gov.in'])
UPD['TNG1'] = dict(updated=UPD_DAY, official=['Tamil Nadu Public Service Commission', 'https://www.tnpsc.gov.in'],
    intro='The 2026 Group 1 prelims was moved to 27 September 2026. TNPSC publishes the answer key and the prelims result on tnpsc.gov.in.',
    stages=[['Applications', '30 June to 29 July 2026 (closed)', 'done'], ['Prelims', '27 September 2026', 'done'],
            ['Prelims result', 'Published by TNPSC', 'next'], ['Mains and interview', 'Dates to be announced', 'wait']],
    src=[['Testbook: TNPSC Group 1 notification 2026', 'https://testbook.com/news/tnpsc-group-1-notification-2026/']])
AWAIT.append(dict(code='TNG1', note='TNPSC Group 1 2026: prelims was set for 27 September 2026. The result and mains dates are awaited.',
                  src=['Testbook: TNPSC Group 1 notification 2026', 'https://testbook.com/news/tnpsc-group-1-notification-2026/']))

# ---------------------------------------------------------------- Kerala KAS
GUIDE['KAS'] = dict(
    name='Kerala KAS', full='Kerala Public Service Commission – Kerala Administrative Service (KAS) Officer (Junior Time Scale) Trainee',
    body='Kerala Public Service Commission (Kerala PSC)', site='keralapsc.gov.in', freq='Not every year (the KAS rules provide for regular cycles)', q='grad', age=[21, 32],
    ageNote='Stream 1 (open): completed 21 and not completed 32 as on 1 January of the year applications are invited. Streams 2 and 3 are for serving government employees (up to 40 and 50).',
    vac='Announced in each KAS notification; Kerala PSC has not published a new KAS notification yet',
    about="Kerala's own administrative service, filled through three streams: direct recruitment (Stream 1) and two streams for serving government employees. Officers work at the level between the state secretariat and the IAS.",
    who='Graduates who want a senior administrative career in Kerala. The exam follows the UPSC civil services style, with Kerala history, culture and Malayalam (or Tamil or Kannada) included.',
    qual='A bachelor’s degree from a recognised university.',
    posts=[['KAS Officer (Junior Time Scale) Trainee', 'Kerala Administrative Service', 'As per KAS rules', 'See notification']],
    role=['KAS officers handle administration, planning and scheme delivery in government departments and districts.'],
    career=[['KAS Junior Time Scale', 'Starting level'], ['Senior Time Scale and Selection Grade', 'Promotion'], ['Super Time Scale', 'Senior level']],
    careerNote='The KAS has four levels: Junior Time Scale, Senior Time Scale, Selection Grade and Super Time Scale.',
    select=['Prelims (qualifying): Paper I General Studies (100 marks) and Paper II with General Studies (50), regional language (30) and English (20)',
            'Mains (descriptive): three papers of 100 marks each', 'Interview (50 marks)', 'Final merit on mains and interview marks'],
    relax='Age relaxation as per the Kerala State and Subordinate Services Rules, but no one may be older than 50 in any stream.',
    src=[['ExamDetail: Kerala KAS 2026 status and age limits', 'https://www.examdetail.in/exams/kerala-kas-2026'],
         ['Testbook: Kerala PSC KAS pattern', 'https://testbook.com/kerala-psc-kas'], ['Kerala PSC (official website)', 'https://www.keralapsc.gov.in']],
    papers=[['Kerala PSC (official): previous question papers', 'https://www.keralapsc.gov.in/previous-question-papers?tid=all']])
SYL['KAS'] = dict(
    name='Kerala KAS', level='Graduate',
    stages=[stage('Prelims (objective, qualifying)', '90 minutes per paper', 'As notified by Kerala PSC',
                  [['Paper I: General Studies', None, 100], ['Paper II: General Studies, language and English', None, 100]]),
            stage('Mains (written, descriptive)', '2 hours per paper', 'None', [['Paper I', None, 100], ['Paper II', None, 100], ['Paper III', None, 100]]),
            stage('Interview', '—', 'None', [['Interview', None, 50]])],
    wsrc='Kerala PSC does not publish topic-wise question counts, and a count from past papers has not been added yet. Paper I is all general studies; Paper II has 50 marks of general studies, 30 of Malayalam, Tamil or Kannada and 20 of English (pattern as reported by Testbook).',
    note='Practice here covers Kerala GK and the general studies base for the prelims. Malayalam, Tamil or Kannada and the descriptive mains are not covered yet.',
    official={'Prelims Paper I: General Studies': ['History (India and Kerala)', 'World history', 'Cultural heritage of Kerala', 'Indian polity and governance', 'Reasoning and mental ability', 'Geography'],
              'Prelims Paper II': ['Economy and planning', 'Science and technology', 'Current events', 'Language proficiency: Malayalam, Tamil or Kannada', 'English']},
    officialSrc=['Kerala PSC (official website): KAS syllabus', 'https://www.keralapsc.gov.in'])
UPD['KAS'] = dict(updated=UPD_DAY, official=['Kerala Public Service Commission', 'https://www.keralapsc.gov.in'],
    intro='The last KAS cycle held its mains in October 2025. Kerala PSC has not published a new KAS notification yet. Notifications appear on keralapsc.gov.in and applications are made through the Thulasi profile.',
    stages=[['Notification', 'Not yet published', 'wait'], ['Prelims', 'After the notification', 'wait'], ['Mains and interview', 'To be announced', 'wait']],
    src=[['ExamDetail: Kerala KAS 2026', 'https://www.examdetail.in/exams/kerala-kas-2026']])
AWAIT.append(dict(code='KAS', note='Kerala KAS: no new notification yet. Watch keralapsc.gov.in for the next KAS cycle.',
                  src=['ExamDetail: Kerala KAS 2026', 'https://www.examdetail.in/exams/kerala-kas-2026']))

# ---------------------------------------------------------------- KPSC Gazetted Probationers
GUIDE['KPSCGP'] = dict(
    name='KPSC KAS', full='Karnataka Public Service Commission – Gazetted Probationers (Group A and B) Examination (KAS)',
    body='Karnataka Public Service Commission (KPSC)', site='kpsc.kar.nic.in', freq='Irregular (every two to three years)', q='grad', age=[21, 38],
    ageNote='General merit up to 38; OBC (2A, 2B, 3A, 3B) up to 41; SC, ST and Category 1 up to 43; persons with disabilities 10 more years. Check the notification.',
    vac='319 in the 2026 cycle (117 Group A and 202 Group B, as reported)',
    about="Karnataka's main civil services exam. It fills Karnataka Administrative Service (Assistant Commissioner), Deputy Superintendent of Police, Tahsildar and other Group A and B gazetted posts.",
    who='Graduates who want an officer-level job in Karnataka. Karnataka GK is a separate part of the prelims and the mains has qualifying Kannada and English papers.',
    qual='A bachelor’s degree from a recognised university.',
    posts=[['Assistant Commissioner (KAS)', 'Revenue', 'Group A', 'See notification'], ['Deputy Superintendent of Police', 'Home (Police)', 'Group A', 'See notification'],
           ['Tahsildar and other Group B posts', 'Various departments', 'Group B', 'See notification']],
    role=['Assistant Commissioner: sub-division administration and revenue courts.', 'DSP: police supervision of a sub-division.', 'Tahsildar: revenue administration of a taluk.'],
    career=[['Assistant Commissioner / DSP', 'Starting post'], ['Deputy Commissioner level posts', 'Promotion'], ['IAS / IPS (state quota)', 'Promotion of senior state officers']],
    careerNote='Senior KAS officers can be promoted into the IAS against the state promotion quota.',
    select=['Prelims: Paper I and Paper II, each 100 questions for 200 marks; screening only',
            'Mains (descriptive): Kannada and English (qualifying, 150 marks each), Essay (250) and General Studies Papers I to IV (250 each)',
            'Personality test', 'Final merit on mains and personality test marks'],
    relax='OBC up to 41, SC, ST and Category 1 up to 43, persons with disabilities 10 more years. General merit candidates get 5 attempts and OBC 7.',
    src=[['Drishti IAS: KPSC KAS exam pattern', 'https://www.drishtiias.com/state-pcs/kpsc-exam-pattern'], ['PW: KPSC KAS 2026 prelims date', 'https://www.pw.live/news/kpsc-kas-prelims-exam-date-2026-november-15'],
         ['KPSC (official website)', 'https://kpsc.kar.nic.in']],
    papers=[['KPSC (official website): question papers and answer keys are posted after each exam', 'https://kpsc.kar.nic.in']])
SYL['KPSCGP'] = dict(
    name='KPSC KAS', level='Graduate',
    weight={'Prelims Paper I': [['General studies: national and international issues', 40, 40], ['Humanities', 60, 60]],
            'Prelims Paper II': [['General studies: Karnataka (state) issues', 40, 40], ['General science and technology, environment and ecology', 30, 30], ['General mental ability', 30, 30]]},
    stages=[stage('Prelims (objective)', '2 hours per paper', '−0.25 of the question’s marks per wrong answer',
                  [['Paper I', 100, 200], ['Paper II', 100, 200]]),
            stage('Mains (written, descriptive)', '3 hours per paper (2 hours for language papers)', 'None',
                  [['Kannada (qualifying, 35%)', None, 150], ['English (qualifying, 35%)', None, 150], ['Essay', None, 250], ['General Studies Papers I to IV', None, 1000]]),
            stage('Personality test', '—', 'None', [['Personality test (marks as notified)', None, None]])],
    wsrc='Section sizes from the official prelims pattern (as summarised by Drishti IAS, drishtiias.com). A topic-wise count of recent papers has not been added yet.',
    note='Practice here covers Karnataka GK and the general studies base for the prelims, plus mental ability. The mains is descriptive.',
    official={'Prelims Paper I': ['General studies of national and international importance', 'Humanities: history, geography, polity and economy'],
              'Prelims Paper II': ['General studies of state (Karnataka) importance', 'General science and technology', 'Environment and ecology', 'General mental ability']},
    officialSrc=['KPSC (official website): syllabus in the notification', 'https://kpsc.kar.nic.in'])
UPD['KPSCGP'] = dict(updated=UPD_DAY, official=['Karnataka Public Service Commission', 'https://kpsc.kar.nic.in'],
    intro='The 2026 Gazetted Probationers prelims was held on 15 November 2026 and KPSC released the provisional prelims result on 21 November 2026. The mains date has not been announced.',
    stages=[['Prelims', '15 November 2026', 'done'], ['Provisional prelims result', '21 November 2026', 'done'], ['Mains', 'Date to be announced', 'next'], ['Personality test', 'After the mains', 'wait']],
    src=[['FreeJobAlert: KPSC KAS prelims result 2026', 'https://www.freejobalert.com/articles/kpsc-kas-prelims-result-2026-3083656']])
AWAIT.append(dict(code='KPSCGP', note='KPSC Gazetted Probationers 2026: provisional prelims result out on 21 November 2026; the mains date has not been announced.',
                  src=['FreeJobAlert: KPSC KAS prelims result 2026', 'https://www.freejobalert.com/articles/kpsc-kas-prelims-result-2026-3083656']))

# ---------------------------------------------------------------- WBCS
GUIDE['WBCS'] = dict(
    name='WBCS', full='West Bengal Public Service Commission – West Bengal Civil Service (Executive) and Other Services Examination',
    body='West Bengal Public Service Commission (WBPSC)', site='wbpsc.gov.in', freq='About once a year', q='grad', age=[21, 36],
    ageNote='Age limits differ by group: about 21 to 36 for Groups A and C, 20 to 36 for Group B (police) and 21 to 39 for Group D, with relaxation for reserved categories. Check the notification.',
    vac='Announced group-wise in each notification',
    about="West Bengal's main civil services exam. One prelims leads to group-wise mains and interviews for WBCS (Executive), West Bengal Police Service, revenue, cooperative, labour and other services in Groups A to D.",
    who='Graduates who want an officer-level job in West Bengal and can read, write and speak Bengali (or Nepali for some hill areas).',
    qual='A bachelor’s degree from a recognised university.',
    posts=[['WBCS (Executive) officer', 'Group A', 'As notified', 'See notification'], ['West Bengal Police Service (DSP)', 'Group B', 'As notified', 'See notification'],
           ['Joint BDO, Revenue Officer and other posts', 'Groups C and D', 'As notified', 'See notification']],
    role=['WBCS (Executive): sub-division and block administration, magistrate duties and schemes.', 'WBPS: police supervision of a sub-division.',
          'Group C and D posts: block, revenue, cooperative and welfare administration.'],
    career=[['Deputy Magistrate and Deputy Collector / DSP', 'Starting post'], ['SDO / Additional District Magistrate', 'Promotion'], ['IAS / IPS (state quota)', 'Promotion of senior state officers']],
    careerNote='Senior WBCS (Executive) officers can be promoted into the IAS against the state promotion quota.',
    select=['Prelims: one objective General Studies paper (200 questions, 200 marks); screening only',
            'Mains: six compulsory papers (200 marks each; language and English descriptive, the rest objective), plus two optional papers for Groups A and B',
            'Personality test: 200 marks (Groups A and B), 150 (Group C), 100 (Group D)', 'Final merit on mains and personality test marks'],
    relax='Reserved categories of West Bengal get upper age relaxation as per state rules.',
    src=[['PW: WBCS', 'https://www.pw.live/state-psc/exams/wbcs'],
         ['WBPSC (official website)', 'https://wbpsc.gov.in']],
    papers=[['WBPSC (official website): question papers and answer keys are posted after each exam', 'https://wbpsc.gov.in']])
SYL['WBCS'] = dict(
    name='WBCS', level='Graduate',
    weight={'Prelims: General Studies': [['General studies (all topics below)', 200, 200]]},
    stages=[stage('Prelims (objective)', '2.5 hours', '−¼ mark per wrong answer', [['General Studies', 200, 200]]),
            stage('Mains', '3 hours per paper', '−¼ mark per wrong answer in the objective papers',
                  [['Bengali, Hindi, Urdu, Nepali or Santali (descriptive)', None, 200], ['English (descriptive)', None, 200], ['General Studies I (objective)', None, 200],
                   ['General Studies II (objective)', None, 200], ['Indian Constitution and Economy (objective)', None, 200], ['Arithmetic and Test of Reasoning (objective)', None, 200],
                   ['Two optional papers (Groups A and B only)', None, 400]]),
            stage('Personality test', '—', 'None', [['Groups A and B', None, 200], ['Group C', None, 150], ['Group D', None, 100]])],
    wsrc='Paper size from the official pattern. A topic-wise count of recent papers has not been added yet.',
    note='Practice here covers West Bengal GK and the general studies base for the prelims, plus arithmetic and reasoning.',
    official={'Prelims: General Studies': ['English composition', 'General science', 'Current events of national and international importance', 'History of India',
                                           'Geography of India with special reference to West Bengal', 'Indian polity and economy', 'Indian national movement', 'General mental ability']},
    officialSrc=['WBPSC (official website): syllabus in the notification', 'https://wbpsc.gov.in'])
UPD['WBCS'] = dict(updated=UPD_DAY, official=['West Bengal Public Service Commission', 'https://wbpsc.gov.in'],
    intro='For the exam under Advt. 08/2024, the prelims was held on 14 June 2026 and the result came out on 5 November 2026. A newer notification (November 2025) is also in progress; check wbpsc.gov.in for its dates.',
    stages=[['Prelims (Advt. 08/2024)', '14 June 2026', 'done'], ['Prelims result', '5 November 2026', 'done'], ['Mains', 'Date to be announced', 'next']],
    src=[['Testbook: WBCS prelims result 2026', 'https://testbook.com/news/wbcs-prelims-result-2026-out/']])
AWAIT.append(dict(code='WBCS', note='WBCS (Advt. 08/2024): prelims result out on 5 November 2026; the mains date has not been announced.',
                  src=['Testbook: WBCS prelims result 2026', 'https://testbook.com/news/wbcs-prelims-result-2026-out/']))

# ---------------------------------------------------------------- APPSC Group 1
GUIDE['APG1'] = dict(
    name='APPSC Group 1', full='Andhra Pradesh Public Service Commission – Group I Services Examination',
    body='Andhra Pradesh Public Service Commission (APPSC)', site='psc.ap.gov.in', freq='Irregular', q='grad', age=[18, 42],
    ageNote='Notification 07/2026: minimum 18 (21 for DSP); maximum 42, raised to 44 for non-uniform posts under a temporary state order. SC, ST and BC get 5 more years and persons with disabilities 10.',
    vac='About 163 in Notification 07/2026 (as reported; check the official notification)',
    about="Andhra Pradesh's top civil services exam. It fills Deputy Collector, Deputy Superintendent of Police, Assistant Commissioner of State Tax, Divisional Development Officer and other Group I posts.",
    who='Graduates who want an officer-level job in Andhra Pradesh. The mains has qualifying Telugu and English papers.',
    qual='A bachelor’s degree from a recognised university. Some posts need a specific degree, such as commerce, economics or mathematics for Assistant Treasury Officer.',
    posts=[['Deputy Collector', 'Revenue', 'RPS 2022', '₹61,960 – ₹1,51,370'], ['Deputy Superintendent of Police (Civil)', 'Home (Police)', 'RPS 2022', '₹61,960 – ₹1,51,370'],
           ['Assistant Commissioner of State Tax', 'Commercial Taxes', 'RPS 2022', '₹61,960 – ₹1,51,370'], ['Divisional Development Officer and other posts', 'Various departments', 'As notified', 'See notification']],
    role=['Deputy Collector: revenue division administration and magistrate duties.', 'DSP: police supervision of a sub-division.',
          'Other posts run tax, rural development, cooperative and municipal work.'],
    career=[['Deputy Collector / DSP', 'Starting post'], ['Joint Collector level posts', 'Promotion'], ['IAS / IPS (state quota)', 'Promotion of senior state officers']],
    careerNote='Senior Andhra Pradesh state officers can be promoted into the IAS and IPS against the state promotion quota.',
    select=['Prelims (screening): Paper I General Studies and Paper II General Aptitude, each 120 questions for 120 marks',
            'Mains (descriptive): Telugu and English (qualifying) and five merit papers of 150 marks each', 'Interview (75 marks)', 'Final merit on mains and interview marks'],
    relax='SC, ST and BC get 5 years and persons with disabilities 10 years of upper age relaxation, as per Andhra Pradesh rules.',
    src=[['Adda247: APPSC Group 1 notification 2026', 'https://www.adda247.com/exams/andhra-pradesh/appsc-group-1-notification-2026/'],
         ['Adda247: APPSC Group 1 syllabus and pattern', 'https://www.adda247.com/exams/andhra-pradesh/appsc-group-1-syllabus/'], ['APPSC (official website)', 'https://psc.ap.gov.in']],
    papers=[['APPSC (official website): question papers and answer keys are posted after each exam', 'https://psc.ap.gov.in']])
SYL['APG1'] = dict(
    name='APPSC Group 1', level='Graduate',
    weight={'Prelims Paper I: General Studies': [['History, polity, economy and geography', 120, 120]],
            'Prelims Paper II: General Aptitude': [['Mental ability, science and technology, and current events', 120, 120]]},
    stages=[stage('Prelims (objective)', '2 hours per paper', '−⅓ mark per wrong answer',
                  [['Paper I: General Studies', 120, 120], ['Paper II: General Aptitude', 120, 120]]),
            stage('Mains (written, descriptive)', '3 hours per paper', 'None',
                  [['Telugu (qualifying)', None, 150], ['English (qualifying)', None, 150], ['General Essay', None, 150],
                   ['History, culture and geography of India and Andhra Pradesh', None, 150], ['Polity, constitution, governance, law and ethics', None, 150],
                   ['Economy and development of India and Andhra Pradesh', None, 150], ['Science, technology and environmental issues', None, 150]]),
            stage('Interview', '—', 'None', [['Interview', None, 75]])],
    wsrc='Paper sizes from the exam pattern (as summarised by Adda247). A topic-wise count of recent papers has not been added yet.',
    note='Practice here covers Andhra Pradesh GK and the general studies base for the prelims, plus mental ability. The mains is descriptive.',
    official={'Prelims Paper I: General Studies': ['History and culture', 'Constitution, polity, social justice and international relations', 'Indian and Andhra Pradesh economy and planning', 'Geography'],
              'Prelims Paper II: General Aptitude': ['General mental ability and psychological abilities', 'Science and technology', 'Current events of regional, national and international importance']},
    officialSrc=['APPSC (official website): syllabus in the notification', 'https://psc.ap.gov.in'])
UPD['APG1'] = dict(updated=UPD_DAY, official=['Andhra Pradesh Public Service Commission', 'https://psc.ap.gov.in'],
    intro='APPSC Notification 07/2026: applications closed on 9 November 2026 and the prelims (screening test) is set for 24 January 2027. Hall tickets are released on psc.ap.gov.in before the exam.',
    stages=[['Applications', '6 October to 9 November 2026 (closed)', 'done'], ['Hall ticket', 'Before the exam at psc.ap.gov.in', 'next'],
            ['Prelims (screening test)', '24 January 2027', 'next'], ['Mains and interview', 'Dates to be announced', 'wait']],
    src=[['Adda247: APPSC Group 1 notification 2026', 'https://www.adda247.com/exams/andhra-pradesh/appsc-group-1-notification-2026/']])
UPC.append(dict(d='2027-01-24', when='24 Jan 2027', code='APG1', event='APPSC Group 1 prelims (screening test, Notification 07/2026)', st='tentative',
                src=['Adda247: APPSC Group 1 notification 2026', 'https://www.adda247.com/exams/andhra-pradesh/appsc-group-1-notification-2026/']))

CODES = list(GUIDE)
INDENT = None

def main():
    d = json.load(open(DATA, encoding='utf-8'))
    raw = open(CHK, encoding='utf-8').read(); chk = json.loads(raw)
    global INDENT; INDENT = 1 if raw.startswith('{\n') else None
    for k in CODES:
        d['guide'].pop(k, None); d['syllabus'].pop(k, None); d['updates'].pop(k, None); chk.pop(k, None)
    d['awaited'] = [a for a in d['awaited'] if a['code'] not in CODES]
    d['upcoming'] = [u for u in d['upcoming'] if u['code'] not in CODES]
    if '--remove' not in sys.argv:
        d['guide'].update(GUIDE); d['syllabus'].update(SYL); d['updates'].update(UPD)
        d['awaited'] += AWAIT; d['upcoming'] += UPC
        chk.update({k: TODAY for k in CODES})
    with open(DATA, 'w', encoding='utf-8') as f:
        json.dump(d, f, ensure_ascii=False, separators=(',', ':'))
    with open(CHK, 'w', encoding='utf-8') as f:
        json.dump(chk, f, ensure_ascii=False, indent=INDENT); f.write('\n')
    print(('removed' if '--remove' in sys.argv else 'wrote'), len(CODES), 'exams')

if __name__ == '__main__':
    main()
