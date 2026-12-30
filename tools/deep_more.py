"""Deep sections added to the exam guides on 30 Dec 2026: what past papers really ask, time plans, physical standards,
official cut-offs and pay facts. The past-paper analysis is our own, taken from tools/books/th/*_pyq.md, where each count names its source.
Facts below were read in the documents named next to them. Advice (PLAN) is A2Z Prep's own.
"""
import html, os, re

e = lambda s: html.escape(str(s), quote=True)
NEW = ['KLSI', 'ESE', 'IAF', 'RJCET', 'RRBJE', 'MPPSC']
MD = {'BPSC': 'bpsc_pyq', 'GD': 'gd_pyq', 'IBPSRRB': 'ibpsrrb_pyq', 'JEEM': 'jeem_pyq', 'KLSI': 'klsi_pyq', 'MPSCC': 'mpscc_pyq', 'NTPC': 'ntpc_pyq', 'RJCET': 'rjcet_pyq', 'TNG4': 'tng4_pyq', 'ESE': 'ese_pyq'}
LAST2 = {'KLSI': '2027-01-22', 'RJCET': '2027-01-17', 'ESE': '2027-01-30'}   # the two-week plan shows until this day, then the 8-week plan comes back

KPSC_N1 = ('Kerala PSC (official): notification 448 to 450/2025, Sub Inspector of Police', 'https://www.keralapsc.gov.in/sites/default/files/2025-11/noti-448-450-25.pdf')
KPSC_N2 = ('Kerala PSC (official): notification 446 and 447/2025, Armed Police Sub Inspector', 'https://www.keralapsc.gov.in/sites/default/files/2025-11/noti-446-447-25.pdf')
KPSC_S1 = ('Kerala PSC (official): short list 572/2023', 'https://www.keralapsc.gov.in/sites/default/files/2024-11/sl_si_open.pdf')
KPSC_S2 = ('Kerala PSC (official): short list 510/2024', 'https://www.keralapsc.gov.in/sites/default/files/2025-11/510_2024_00.pdf')
ESE26 = ('UPSC (official): ESE 2026 cut-off marks', 'https://www.upsc.gov.in/uploads/2026/12/CutOff-ESEM-2026-Engl-221226.pdf')
ESE25 = ('UPSC (official): ESE 2025 cut-off marks', 'https://www.upsc.gov.in/sites/default/files/CutOff-ESEM-25-Engl-191225.pdf')
ESE23 = ('UPSC (official): ESE 2023 cut-off marks', 'https://upsc.gov.in/sites/default/files/CUT-OFF-%20ESE-2023-English-231123.pdf')
IAF_AD = ('Indian Air Force (official): Agniveervayu advertisement 01/2027', 'https://meghalaya.gov.in/sites/default/files/announcement/Advt_Agniveervayu_01_of_27.pdf')
JE_SRC = ('AglaSem: RRB JE 2026 (CEN 04/2026)', 'https://career.aglasem.com/railway/rrb-je')

FEE = {
    'IAF': ([('All candidates', '₹550 plus 18% GST (about ₹649), not refunded')], 'The fee in the 01/2027 advertisement. Check the new advertisement when it is out.', IAF_AD),
    'RRBJE': ([('General, OBC and EWS', '₹500; ₹400 comes back after you appear in the first computer-based test'), ('SC, ST, women, ex-servicemen, PwBD, transgender, minority and economically backward candidates', '₹250; refunded after you appear in the first computer-based test')],
              'Refunds are sent less bank charges. You get no refund if you do not write the first test.', JE_SRC),
}
TREND = {'RRBJE': ([('2026 (CEN 04/2026, raised on 4 November)', '4,487'), ('2025 (CEN 05/2025)', '2,569')], 'The first notice of 2026 had fewer posts; the railways raised the number by corrigendum. Posts are filled board by board, so the figure for your own RRB and branch matters more than the total.', [JE_SRC])}

CUTS = {
    'KLSI': ('Marks of the last candidate on the main short list', ('Category', 'Main exam', 'Marks out of 100'),
             [('510/2024 SI, open market', '30 August 2025', '57'), ('512/2024 SI, constabulary', '30 August 2025', '51.33'), ('572/2023 SI, open market', '26 September 2024', '47')],
             'The open-market mark rose by 10 between the two years, so aim well above the last figure. Being on the short list only takes you to the physical test.', [KPSC_S1, KPSC_S2]),
    'ESE': ('Prelims cut-off by branch (out of 500)', ('Branch and year', 'General', 'EWS', 'OBC', 'SC', 'ST'),
            [('Civil 2026', '189.32', '158.00', '181.32', '143.34', '173.32'), ('Civil 2025', '233', '210', '230', '210', '216'), ('Civil 2023', '218', '204', '213', '167', '189'),
             ('Mechanical 2026', '214.66', '150.00', '205.34', '181.34', '145.34'), ('Mechanical 2025', '238', '208', '236', '197', '211'), ('Mechanical 2023', '173', '173', '173', '153', '138'),
             ('Electrical 2026', '164.66', '121.34', '151.34', '128.68', '135.34'), ('Electrical 2025', '210', '169', '209', '177', '194'), ('Electrical 2023', '173', '173', '173', '151', '168'),
             ('Electronics 2026', '125.32', '75.34', '105.34', '84.66', '84.00'), ('Electronics 2025', '176', '141', '167', '135', '77'), ('Electronics 2023', '124', '77', '118', '77', '77')],
            'UPSC published the 2026 marks on 22 December 2026. The General cut-off fell in every branch from 2025 to 2026, by 23 marks in Mechanical and by about 44 to 51 in the other three. You also need at least 15% in each prelims paper (10% for PwBD candidates). A safe practice target is 20 to 30 marks above the 2025 figure for your branch.', [ESE26, ESE25, ESE23]),
}

PLAN = {
    'KLSI': ['Give the special topics the largest share of your time. Law, the Constitution, IT and psychology carry 45 of the 100 marks, and most candidates prepare them last.',
             'Learn the criminal laws by section and by example. The paper asks which section fits a short story, so read a rule, then write one situation for it.',
             'Study the new laws only: BNS, BNSS and BSA replaced the IPC, CrPC and Evidence Act in the syllabus of January 2025. Old notes can mislead you.',
             'Treat English and the regional language as 20 quick marks. Both blocks are short grammar and vocabulary questions that need little time in the hall.',
             'Start physical training now, not after the result. You need five events out of eight, and rope climbing, shot put and the long jump take months to learn.',
             'Check your height and chest against the notification before you spend a year on this exam. No marks can make up for a missed standard.'],
    'ESE': ['Prelims marks count in the final list. Do not aim only to qualify: every mark of the 500 is added to the mains and the interview.',
            'Paper II, your own branch, carries 300 of the 500 marks. Keep at least 60% of your time for it until December, and use the last month for Paper I.',
            'In Paper I start with engineering mathematics and aptitude. They gave 20 to 30 of the 100 questions in every recent paper.',
            'Prepare mains answers and prelims together. Solve the same topic first as a long numerical and then as ten objective questions.',
            'If you are writing GATE in the same season, use one set of notes for both. The technical part overlaps, but ESE covers more subjects at less depth.',
            'Solve the last five official papers with a clock. UPSC puts its prelims papers on its own website, free.'],
    'IAF': ['Pick your group first. If you had Physics and Maths in Class 12, take both papers in one 85-minute sitting, since it gives you two chances.',
            'The paper follows the CBSE Class 12 syllabus. Revise NCERT Physics and Maths before you open any guide book.',
            'You must clear every subject on its own. A high Physics score cannot rescue a weak English paper, so give English 30 minutes a day from the start.',
            'A wrong answer costs 0.25. That is lighter than in most exams, so answer whenever you can rule out even one option.',
            'Cut-offs are made state by state on normalised marks. Compare your mock score with your own earlier scores, not with a figure from another state.',
            'Run 1.6 km three times a week from the day you apply. Phase II can come within weeks of the online test.'],
    'RJCET': ['Fill bubble E for every question you leave. A row with no bubble costs you a third of the marks for that question, the same as a wrong answer.',
              'Do Hindi and English first. They made up about 30 questions a shift in 2024 and need the least time.',
              'Rajasthan GK stays the largest block. Revise it a little every day instead of one long week, because names and places fade fast.',
              'Your score is used for three years, so 40% is not a real target. Recruitments shortlist from the top scores, and a higher score opens more posts.',
              'Practise statement and match-the-pair questions. They appear in almost every shift, and one known pair is often enough to drop two options.',
              'Read the Rajasthan news of the last twelve months: appointments, awards, schemes and new districts. State news outweighs world news in this paper.'],
    'RRBJE': ['CBT 2 decides your selection, and your branch carries 100 of its 150 marks. Stop revising CBT 1 maths once the screening is over.',
              'CBT 2 gives you 48 seconds a question. Do physics, chemistry, computers, environment and general awareness first in about 25 minutes, and keep 90 minutes or more for your branch.',
              'Revise formulas and standard values daily. Most technical questions are one-step sums or definitions at diploma level.',
              'The 50 non-technical marks are the cheapest in the paper. Computers and environment need only a few days each.',
              'You need at least 40% to qualify if you are General or EWS, 30% for OBC and SC, and 25% for ST. The final merit line is far higher.',
              'Each wrong answer costs a third of a mark. Leave technical questions you cannot start within 15 seconds and return to them.'],
    'MPPSC': ['Read the marks carefully: from 2027 a right answer gives 3 marks and a wrong one takes away 1. Rule out one option before you guess.',
              'Paper 2 only has to be passed, but you need 40% in it (30% for reserved categories). Take three timed tests early to see whether you need to work on it.',
              'Madhya Pradesh runs through every unit of Paper 1. For each national topic, add the state part: its rivers, tribes, forts, budget and freedom fighters.',
              'Read the ten units of the new syllabus and tick them off one by one. ICT and the tribes of the state now have their own units, which old books miss.',
              'Start writing Hindi answers before the prelims. The mains follows about three months later, and the Hindi papers carry 300 marks.',
              'Learn the numbers of the latest state budget and economic survey. They change every year and are easy marks.'],
}

KL_PET_M = [('100 metres run', '14 seconds'), ('High jump', '132.20 cm'), ('Long jump', '457.20 cm'), ('Shot put (7,264 g)', '609.60 cm'), ('Throwing the cricket ball', '6,096 cm'), ('Rope climbing (hands only)', '365.80 cm'), ('Pull-ups or chinning', '8 times'), ('1,500 metres run', '5 minutes 44 seconds')]
KL_PET_W = [('100 metres run', '17 seconds'), ('High jump', '1.06 m'), ('Long jump', '3.05 m'), ('Shot put (4 kg)', '4.88 m'), ('200 metres run', '36 seconds'), ('Throwing the throw ball', '14 m'), ('Shuttle race (4 × 25 m)', '26 seconds'), ('Skipping (one minute)', '80 times')]


def _secs(k, B, cache={}):
    if k not in cache:
        t = open(os.path.join(B['TOOLS'], 'books', 'th', MD[k] + '.md'), encoding='utf-8').read()
        cache[k] = B['_md_split'](t)[2]
    return cache[k]


def _clean(h):
    h = h.replace('<div class="tw">', '<div class="tscroll" style="margin-top:8px">').replace('<ul>', '<ul class="clean" style="margin-top:8px">')
    h = re.sub(r'<h3>', '<h3 style="margin-top:14px">', h)
    h = re.sub(r'<p>Sources?:.*?</p>(\s*<ul.*?</ul>)?', '', h, flags=re.S)
    return re.sub(r'<div class="admonition[^>]*>\s*<p class="admonition-title">(.*?)</p>', r'<div style="margin-top:8px"><p><b>\1</b></p>', h, flags=re.S)


def asked(k, B):
    """What past papers show, in words: the reading behind the topic table."""
    if k not in MD: return ''
    for t, h in _secs(k, B):
        if 'What Past Papers Ask' not in t: continue
        ul = [x for x in re.findall(r'<ul>.*?</ul>', h, re.S) if '<strong>' in x]
        s = re.search(r'<p>Source:?\s*(.*?)</p>', h, re.S)
        if not ul: return ''
        name, yrs = t.split(': What Past Papers Ask')
        yrs = yrs.strip(', ')
        lab = e(name) + ' past papers tell you' + (f' ({e(yrs)})' if yrs else '')
        return (f'<div class="panel" id="asked"><h2>What {lab}</h2>' + ''.join(_clean(x) for x in ul[:2])
                + (f'<p class="small muted" style="margin-top:8px">Source of the counts: {re.sub("<[^>]+>", "", s.group(1))}</p>' if s else '') + '</div>')
    return ''


def timeplan(k, B):
    """The time plan for the hall, and when a guess is worth it."""
    if k not in MD: return ''
    t, h = _secs(k, B)[0]
    parts = re.split(r'<h3>(.*?)</h3>', h, flags=re.S)
    out = ''.join(f'<h3 style="margin-top:14px">{parts[i]}</h3>{_clean(parts[i + 1])}' for i in range(1, len(parts), 2) if re.search(r'time plan|negative marking|guess', re.sub('<[^>]+>', '', parts[i]), re.I) and not re.search('Prelims pattern', parts[i]))
    return f'<div class="panel" id="timeplan"><h2>Your time plan for the {e(B["SHORT"][k])} paper</h2>{out}</div>' if out else ''


def last2(k, B):
    if LAST2.get(k, '') < B['TODAY_ISO']: return ''
    for t, h in _secs(k, B):
        if 'Two-Week' in t:
            h = h.replace('at the top of this chapter', 'given above').replace(' in this chapter', '').replace(' of this chapter', '').replace('this chapter', 'our notes').replace('this book’s practice bank', 'our practice page').replace("this book's practice bank", 'our practice page')
            return f'<div class="panel" id="last2"><h2>{e(B["SHORT"][k])}: the last two weeks, day by day</h2>{_clean(h)}</div>'
    return ''


def standards(k, B, sec, tbl):
    if k == 'KLSI':
        return sec('standards', 'Physical standards and efficiency test',
                   tbl(('Standard', 'Men', 'Women'), [('SI (448 to 450/2025): height', '165.10 cm (SC, ST 160.02)', '160 cm (SC, ST 155)'), ('SI: chest', '81.28 cm, expands by 5.08 cm', 'Not measured'), ('Armed Police SI (446, 447/2025): height', '167 cm (SC, ST 160)', 'Not eligible'), ('Armed Police SI: chest', '81 cm, expands by 5 cm (SC, ST 76)', '–')], num=False)
                   + '<p style="margin-top:8px">Eyesight must be 6/6 in both eyes without glasses. Colour blindness and the other defects listed in the notification disqualify you. Reach the mark in any five of these eight events:</p>'
                   + tbl(('Men', 'Mark to reach'), KL_PET_M) + tbl(('Women', 'Mark to reach'), KL_PET_W), [KPSC_N1, KPSC_N2],
                   'Selected trainees get one year of training at the police training college and ten and a half months of practical training, and are on probation for two years. Read the notification of your own category, because the standards differ.')
    if k == 'IAF':
        return (sec('standards', 'Physical standards and fitness test',
                    tbl(('Test', 'Men', 'Women'), [('Height', '152 cm', '152 cm (North East and hills of Uttarakhand 147; Lakshadweep 150)'), ('Chest', 'At least 77 cm, expands by 5 cm', 'Expands by 5 cm'), ('Run of 1.6 km', 'Within 7 minutes', 'Within 8 minutes'), ('Push-ups', '10 in 1 minute', '–'), ('Sit-ups', '10 in 1 minute', '10 in 1 minute 30 seconds'), ('Squats', '20 in 1 minute', '15 in 1 minute')], num=False)
                    + '<p style="margin-top:8px">Eyesight must be 6/12 in each eye, correctable to 6/6. A history of LASIK or PRK surgery is not accepted. You should hear a forced whisper from 6 metres with each ear. The exercises start ten minutes after the run. A permanent tattoo is allowed only on the inner forearm, the back of the hand or as a tribal custom.</p>', [IAF_AD])
                + sec('pay4', 'Pay for the four years, and what you leave with',
                      tbl(('Year', 'Monthly package', 'In hand (70%)', 'Your share to the fund (30%)', 'Government share'), [('1', '₹30,000', '₹21,000', '₹9,000', '₹9,000'), ('2', '₹33,000', '₹23,100', '₹9,900', '₹9,900'), ('3', '₹36,500', '₹25,550', '₹10,950', '₹10,950'), ('4', '₹40,000', '₹28,000', '₹12,000', '₹12,000')]), [IAF_AD],
                      'After four years you get about ₹10.04 lakh plus interest from the fund, half from you and half from the government. There is no gratuity or pension. You have life cover of ₹48 lakh during service and 30 days of leave a year, and up to 25% of each batch can be taken into the regular cadre.'))
    if k == 'ESE':
        return sec('final', 'ESE final cut-off by branch (out of 1,300)',
                   tbl(('Branch and year', 'General', 'EWS', 'OBC', 'SC', 'ST'),
                       [('Civil 2026', '729.00', '652.32', '684.68', '588.66', '662.00'), ('Civil 2025', '719', '662', '704', '633', '664'), ('Mechanical 2026', '729.32', '543.32', '674.32', '588.34', '569.66'), ('Mechanical 2025', '758', '632', '709', '662', '698'),
                        ('Electrical 2026', '625.34', '518.34', '565.32', '469.34', '556.34'), ('Electrical 2025', '686', '527', '678', '587', '646'), ('Electronics 2026', '552.00', '447.68', '536.00', '418.00', '444.66'), ('Electronics 2025', '661', '602', '605', '506', '512')]),
                   [ESE26, ESE25], 'These are the marks of the last recommended candidate: prelims 500, mains 600 and personality test 200. A General candidate has needed roughly 55 to 58% in Civil and Mechanical, and 42 to 53% in Electrical and Electronics.')
    return ''


def install(D):
    D['TOP30'] += [k for k in NEW if k not in D['TOP30']]
    for a, b in (('FEE', FEE), ('TREND', TREND), ('CUTS', CUTS), ('PLAN', PLAN)): D[a].update(b)
    D['NO_AGE_TABLE'].update({'KLSI', 'IAF', 'RJCET', 'MPPSC'})
    D['MORE'].update({'KLSI': 4, 'ESE': 4, 'MPPSC': 4})
