"""State civil services exams added from the December 2026 content release.

Build tables only (codes, slugs, names, state, subjects). The exam facts
(guide, syllabus, updates, dates) live in tools/data.json and are written by
tools/research/state_psc_pages.py. Fill both before adding a code here.
"""
# code: (slug, short name, state, state GK label, finder label, min age, max age, finder note)
NEW = {
    'UPPCS': ('uppsc-pcs', 'UPPSC PCS', 'Uttar Pradesh', 'Uttar Pradesh GK',
              'UPPSC PCS: Deputy Collector, DSP, BDO and other posts (Uttar Pradesh)', 21, 40,
              'Upper age 40 (21–40 as on 1 July in the 2026 notification); reserved categories of UP get relaxation.'),
    'RAS': ('rpsc-ras', 'RPSC RAS', 'Rajasthan', 'Rajasthan GK',
            'RPSC RAS/RTS: Rajasthan Administrative, Police and other services (Rajasthan)', 21, 40,
            'Age 21–40 in the 2026 notification; women and reserved categories of Rajasthan get relaxation.'),
    'MPSCRS': ('mpsc-rajyaseva', 'MPSC Rajyaseva', 'Maharashtra', 'Maharashtra GK',
               'MPSC Rajyaseva (State Services): Deputy Collector, DSP and other posts (Maharashtra)', 19, 38,
               'Open category up to 38 in recent notifications; the minimum age depends on the post. You need adequate knowledge of Marathi.'),
    'TNG1': ('tnpsc-group-1', 'TNPSC Group 1', 'Tamil Nadu', 'Tamil Nadu GK',
             'TNPSC Group 1: Deputy Collector, DSP and other posts (Tamil Nadu)', 21, 34,
             'Upper age 34 for general candidates and 39 for reserved categories in the 2026 notification. Mains has a Tamil eligibility test.'),
    'KAS': ('kerala-kas', 'Kerala KAS', 'Kerala', 'Kerala GK',
            'Kerala Administrative Service (KAS) Stream 1 (Kerala)', 21, 32,
            'Stream 1 (open): 21 to under 32. Streams 2 and 3 are for serving government employees.'),
    'KPSCGP': ('kpsc-kas', 'KPSC KAS', 'Karnataka', 'Karnataka GK',
               'KPSC Gazetted Probationers (KAS) Group A and B (Karnataka)', 21, 38,
               'General merit up to 38; OBC up to 41; SC, ST and Category 1 up to 43. Mains has a qualifying Kannada paper.'),
    'WBCS': ('wbcs', 'WBCS', 'West Bengal', 'West Bengal GK',
             'WBCS (Executive) and other services (West Bengal)', 21, 36,
             'Age limits differ by group (Group D allows up to 39). You should be able to read, write and speak Bengali (Nepali for some hill areas).'),
    'APG1': ('appsc-group-1', 'APPSC Group 1', 'Andhra Pradesh', 'Andhra Pradesh GK',
             'APPSC Group 1: Deputy Collector, DSP and other posts (Andhra Pradesh)', 18, 42,
             'General upper age 42 (44 for non-uniform posts under a temporary state order); SC, ST and BC get 5 more years.'),
}
# Site-wide relaxation (OBC/SC/PwBD years) where the notification is clear; None = see notification.
REL = {'UPPCS': {'obc': 5, 'sc': 5, 'pwd': 15}, 'RAS': {'obc': 5, 'sc': 5, 'pwd': None},
       'MPSCRS': {'obc': 5, 'sc': 5, 'pwd': None}, 'TNG1': {'obc': 5, 'sc': 5, 'pwd': None},
       'KAS': {'obc': 3, 'sc': 5, 'pwd': None}, 'KPSCGP': {'obc': 3, 'sc': 5, 'pwd': 10},
       'WBCS': {'obc': 3, 'sc': 5, 'pwd': None}, 'APG1': {'obc': 5, 'sc': 5, 'pwd': 10}}
SEARCH = {'UPPCS': 'uppsc up pcs combined state upper subordinate services deputy collector sdm dsp bdo uttar pradesh',
          'RAS': 'rpsc ras rts rajasthan administrative service combined competitive rps',
          'MPSCRS': 'mpsc rajyaseva state services maharashtra deputy collector dysp',
          'TNG1': 'tnpsc group 1 group i combined civil services tamil nadu deputy collector dsp',
          'KAS': 'kerala administrative service kas kerala psc stream 1 officer trainee',
          'KPSCGP': 'kpsc kas karnataka gazetted probationers group a b karnataka administrative service',
          'WBCS': 'wbcs wbpsc west bengal civil service executive wbps',
          'APG1': 'appsc group 1 group i andhra pradesh deputy collector dsp services'}
