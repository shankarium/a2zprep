# The plan: practice target per section = 3 x the questions that section has in the real paper
g = lambda d: {(GA, k): v for k, v in d.items()}
SST = g({Hi: 5, Po: 4, Ge: 5, Ec: 1}); GK = g({'Current affairs': 5, Hi: 3, Po: 4, Ge: 3, Ec: 2, 'Art and culture': 1.5, 'Sports': 1, 'Important days': .5, 'Government schemes': .7, 'Books and authors': .4})
SCI = MIX['SCI']; SM = {(MA, k): v for k, v in {'Number system': 4, 'Mensuration': 3, 'Geometry': 2, 'Percentage': 2, 'HCF and LCM': 1.5, 'Algebra': 1, 'Ratio, proportion and partnership': .6, 'Profit, loss and discount': 1, 'Simplification and approximation': 1, 'Time, speed and distance': 1, 'Statistics': 1}.items()}; SM.update({(QA, 'Number system'): 1, (QA, 'Mensuration'): 1, (QA, 'HCF and LCM'): 1, (QA, 'Simplification and approximation'): 1})
PH, CH, BI = allof('Physics', '^(?!Other|Unsorted)'), allof('Chemistry', '^(?!Other|Unsorted)'), allof('Biology', '^(?!Other|Unsorted)')
bank = [('IBPSPO', 120, 105, 105, 105), ('SBIPO', 120, 90, 120, 150), ('IBPSCL', 120, 140, 120, 120), ('SBICL', 150, 150, 120, 150), ('IBPSRRB', 120, 163, 120, 120), ('RBIA', 120, 120, 120, 120), ('LICAAO', 105, 105, 90, 90), ('RBIGB', 180, 90, 90, 240), ('NABARD', 60, 60, 90, 60), ('SEBIA', 75, 75, 75, 75)]
for c, r_, q_, e_, a_ in bank:
    share(c, RS, r_, MIX['RS_BANK']); share(c, QA, q_, MIX['QA_BANK']); share(c, EN, e_, MIX['EN_BANK']); share(c, GA, a_, MIX['GA_BANK'])
for c, n in dict(IBPSRRB=120, RBIA=120, NABARD=45, CGL=60, CHSL=45, DPC=30, TECH=60, RRBJE=30, KVSNVS=60).items(): share(c, COMP, n, MIX['COMP'])
for c, r_, q_, e_, a_ in [('CGL', 90, 146, 135, 80), ('CHSL', 97, 159, 120, 80), ('CPO', 75, 90, 300, 90), ('SELPOST', 75, 141, 84, 150), ('DPC', 75, 123, 0, 150)]:
    share(c, RS, r_, MIX['RS_SSC']); share(c, QA, q_, MIX['QA_SSC']); share(c, EN, e_, MIX['EN_SSC']); share(c, GA, a_, GK)
for c, n in dict(GRPD=75, ALP=100, TECH=120, RRBJE=90, NTPC=60, SSCJE=45, MPPC=60).items(): share(c, 'SCI', n, SCI)
share('TECH', RS, 75, MIX['RS_SSC']); share('RRBJE', 'ENV', 0, {})
share('SSCJE', RS, 150, MIX['RS_SSC']); share('SSCJE', GA, 150, GK)
share('CDS', EN, 360, MIX['EN_SSC']); share('CDS', GA, 260, GK); share('CDS', 'SCI', 100, SCI); share('CDS', QA, 300, MIX['QA_SSC'])
share('NDA', EN, 150, MIX['EN_SSC']); share('NDA', GA, 170, GK); share('NDA', 'SCI', 130, SCI); share('NDA', MA, 326, MIX['MATH'])
share('NAVY', GA, 75, GK); share('IAF', GA, 45, GK)
share('UPPC', HI, 111, {(HI, 'Hindi grammar'): 1}); share('UPPC', GA, 114, MIX['GA_UP']); share('UPPET', HI, 45, {(HI, 'Hindi grammar'): 1}); share('RPAPO', HI, 45, {(HI, 'Hindi grammar'): 1})
share('KLDEG', GA, 180, GK); share('KLDEG', EN, 45, MIX['EN_SSC']); share('KLDC', GA, 170, GK); share('KAS', GA, 460, GK); share('CAPF', EN, 45, MIX['EN_SSC'])
# teaching exams
CD = allof(CDP, '^(?!Other|Unsorted)'); EV = {('EVS', 'Environmental studies'): 1, (GA, 'Biology'): .25}; HG = {(HI, 'Hindi grammar'): 1}
for c, lang in [('CTET', 'HI'), ('KTET', 'MAL'), ('REET', 'HI'), ('MAHATET', 'MR'), ('HTET', 'HI'), ('UPTET', 'HI')]:
    share(c, CDP, 90, CD, sec='Child Development and Pedagogy' if c not in ('CTET', 'HTET', 'UPTET') else None); share(c, MA, 90, SM, no=r'parabola|integral|derivative|\bsin\b|\bcos\b|matrix|vector|eigen|ellipse|region bounded'); share(c, 'EVS', 90, EV, sec='Environmental Studies', s=GA, tag='Environmental studies'); share(c, EN, 90, MIX['EN_SSC'])
    if lang == 'HI': share(c, HI, 90, HG)
    share(c, 'SCI', 90, SCI, sec='Science (upper primary level)'); share(c, GA, 90, SST, sec='Social Studies (upper primary level)')
for c, n in (('DSSSBT', 60), ('KVSNVS', 60)):
    share(c, RS, n, MIX['RS_SSC']); share(c, QA, n, MIX['QA_EASY']); share(c, GA, n, GK); share(c, EN, 60 if c == 'DSSSBT' else 30, MIX['EN_SSC']); share(c, HI, 60 if c == 'DSSSBT' else 30, HG); share(c, CDP, 60, CD)
for c in ('DSSSBT', 'KVSNVS', 'BSTET'):   # subject papers: maths, science, social science teachers
    share(c, MA, 60, MIX['MATH'], sec='Subject paper: Mathematics'); share(c, 'Physics', 60, PH, sec='Subject paper: Physics'); share(c, 'Chemistry', 60, CH, sec='Subject paper: Chemistry'); share(c, 'Biology', 60, BI, sec='Subject paper: Biology')
    have[c]['SSTs'] = 0; share(c, 'SSTs', 90, SST, sec='Subject paper: Social Science')
share('BSTET', CDP, 100, CD, sec='Art of teaching and other skills'); share('BSTET', TRA, 50, allof(TRA, 'Teaching|Communication|ICT|Research'), sec='Art of teaching and other skills')
# science entrances
E12 = {'JEEM', 'JEEA', 'NEET', 'CUET', 'NDA', 'IAF', 'JAM'}
share('NEET', 'Physics', 135, PH, pref=E12); share('NEET', 'Chemistry', 135, CH, pref=E12); share('NEET', 'Biology', 270, BI, pref=E12 | {'CSIRNET'})
JM = {(MA, k): 1 for k in ('Complex numbers', 'Quadratic equations', 'Permutations and combinations', 'Sequences and series', 'Limits and continuity', 'Coordinate geometry', 'Binomial theorem', 'Trigonometry', 'Differential equations', 'Differentiation', 'Integration', 'Matrices and determinants', 'Vectors and 3D geometry', 'Probability', 'Sets, relations and functions')}
share('JEEA', 'Physics', 105, PH, pref={'JEEM', 'JAM', 'GATE'}, minlv=True); share('JEEA', 'Chemistry', 105, CH, pref={'JEEM', 'JAM', 'CSIRNET'}, minlv=True); share('JEEA', MA, 105, JM, pref={'JEEM', 'JAM'}, minlv=True)
share('CSIRNET', 'Physics', 75, PH, pref={'JAM', 'JEEM', 'GATE', 'JEEA'}, sec='Subject basics: Physical Sciences'); share('CSIRNET', 'Chemistry', 90, CH, pref={'JAM', 'JEEM', 'JEEA'}, sec='Subject basics: Chemical Sciences'); share('CSIRNET', 'Biology', 90, BI, sec='Subject basics: Life Sciences'); share('CSIRNET', MA, 90, {(MA, 'Linear algebra'): 1, (MA, 'Calculus (engineering)'): 1, (MA, 'Differential equations'): .5, (MA, 'Probability'): .5}, sec='Subject basics: Mathematical Sciences')
share('JAM', 'Physics', 90, PH, pref={'JEEM', 'JEEA', 'GATE', 'CSIRNET'}); share('JAM', 'Chemistry', 90, CH, pref={'JEEM', 'JEEA', 'CSIRNET'})
# medical
MD = {k: len(v) for k, v in BANK.items() if k[0] == MED and k[1] not in ('Dental', 'Nursing', 'Basic and medical sciences') and not re.search('nursing|dent|orthodon|perio|oral', str(k[1]), re.I)}
for k in MD: BANK[k] = [q for q in BANK[k] if not re.search(r'\bnurse|midwi', q['q'], re.I)]
share('NEETPG', MED, 340, MD, tag='Mixed revision: all MBBS subjects'); share('INICET', MED, 400, MD, tag='Mixed revision: all MBBS subjects'); share('FMGE', MED, 600, MD, tag='Mixed revision: all MBBS subjects')
# law
LW = allof(LAW, '^(?!Unsorted|Principle)')
share('CLATPG', LAW, 300, LW); share('CLAT', LAW, 70, {(LAW, k): 1 for k in ('Law of contract', 'Law of torts', 'Criminal law', 'Constitutional law', 'Family law')}); share('RPAPO', LAW, 170, {(LAW, 'Criminal law'): 1, (LAW, 'Mixed law'): 1}, pref={'RPAPO', 'KLSI'})
share('CLAT', GA, 96, GK); share('CLAT', RS, 78, {(RS, 'Statement and conclusion'): 2, (RS, 'Syllogism'): 1, (RS, 'Blood relations'): .5, (RS, 'Order and ranking'): .5}); share('CLAT', EN, 60, MIX['EN_SSC'])
# banking and finance certificates
COM = allof(CO, '^(?!Unsorted)')
share('SEBIA', CO, 300, COM); share('RBIGB', CO, 110, {(CO, 'Finance and management'): 1, (CO, 'Management'): 1})
have['NABARD']['ESI'] = 0; share('NABARD', 'ESI', 80, {(GA, 'Economic and social issues'): 1, (GA, Ec): .6}, sec='Economic and Social Issues')
have['RBIGB']['ESI'] = 0; share('RBIGB', 'ESI', 60, {(GA, 'Economic and social issues'): 1, (GA, Ec): .6}, sec='Paper I: Economic and Social Issues')
have['LICAAO']['INS'] = 0; share('LICAAO', 'INS', 30, {(GA, Ec): 1}, sec='Insurance and Financial Market Awareness')
J = {'JAIIB': ('Paper 1: Indian Economy and Indian Financial System', 'Paper 2: Principles and Practices of Banking', 'Paper 3: Accounting and Financial Management for Bankers')}
have['JAIIB']['p1'] = 40; share('JAIIB', 'p1', 230, {(GA, Ec): 3, (GA, 'Economic and social issues'): 1}, sec=J['JAIIB'][0])
have['JAIIB']['p3'] = 40; share('JAIIB', 'p3', 230, {k: v for k, v in COM().items() if re.search('Account|account|Bank rec|Deprec|Journal|Cost', k[1])}, sec=J['JAIIB'][2])

FM = r'CSEXE: Paper 4|CAINT: Paper 6A|CMAINT: Paper 11|CMAINT: Paper 10|CAIIB: Paper 3|CMAINT: Paper 12'
P_ = lambda rx: (lambda **k: {x: len(v) for x, v in BANK.items() if x[0] == 'P' and re.search(rx, x[1])})
have['JAIIB']['p3'] = min(have['JAIIB']['p3'], 230); share('JAIIB', 'p3', 300, P_(r'CMAINT: Paper 6|CMAINT: Paper 8|CAINT: Paper 6A|CSEXE: Paper 4|CAINT: Paper 3B'), sec=J['JAIIB'][2])
have['JAIIB']['p2'] = 79; share('JAIIB', 'p2', 230, {**P_(r'CAIIB: Paper 4')(), (GA, 'Regulations and Compliance'): 11, (GA, 'Important Acts (Part A)'): 14, (GA, 'Important Acts (Part B)'): 12, (GA, 'Commercial and Other Laws'): 12, (CO, 'Credit Management'): 38}, sec=J['JAIIB'][1])
CA = ['Paper 1: Advanced Bank Management', 'Paper 2: Bank Financial Management', 'Paper 3: Advanced Business and Financial Management', 'Paper 4: Banking Regulations and Business Laws']
have['CAIIB']['p1'] = 140; share('CAIIB', 'p1', 260, {(CO, 'Management'): 2, **{(GA, k): 1 for k in ('Economic Concepts Related to Banking', 'Indian Economic Architecture', 'Functions of Banks')}, (QA, 'Statistics'): 1, (QA, 'Probability'): 1, **P_(r'JAIIB: Paper 2|CAINT: Paper 6B')()}, sec=CA[0])
have['CAIIB']['p2'] = 148; share('CAIIB', 'p2', 260, {(CO, 'Finance and management'): 1, **P_(r'JAIIB: Paper 1|CMAINT: Paper 11')(), (GA, 'Financial Products and Services'): 8, (GA, 'Indian Financial Architecture'): 10}, sec=CA[1])
have['CAIIB']['p3'] = 130; share('CAIIB', 'p3', 300, P_(r'CSEXE: Paper 4|CAINT: Paper 6|CMAINT: Paper 11|CMAINT: Paper 9|CMAINT: Paper 12'), sec=CA[2])
have['CAIIB']['p4'] = 89; share('CAIIB', 'p4', 300, {**P_(r'CSEXE: Paper [126]|CAINT: Paper 2|CMAINT: Paper 5')(), (LAW, 'Law of contract'): 30, (LAW, 'Mixed law'): 20}, sec=CA[3])
for c, own in (('SSCJE', {'GATE'}), ('RRBJE', None)):
    for b in ('Civil', 'Electrical', 'Mechanical'):
        k = b + ' engineering'; sec = {'Civil': 'Civil and Structural Engineering', 'Electrical': 'Electrical Engineering', 'Mechanical': 'Mechanical Engineering'}[b]
        have[c][k] = 0; share(c, k, 150, {('Tech', k): 1}, sec=sec, s='Engineering', pref=own, tag='Mixed questions', no=r'matrix|eigen|probability|derivative|integral|differential eq|divergence of|Laplace|∫|residue|Z-transform|analytic function|region of convergence|is sampled|f\(z\)|velocity field')
rep[:] = [r_ for r_ in rep if r_[0] not in ('SSCJE', 'RRBJE')]
share('ALP', 'Engineering', 60, {('Engineering', 'Basic science and engineering'): 1}); share('TECH', 'Engineering', 60, {('Engineering', 'Basic science and engineering'): 1})
share('MPPC', RS, 114, MIX['RS_SSC'])
# second pass: exams still below 3x
PRE = {(MED, 'All MBBS basics'): 1}
BANK[(MED, 'All MBBS basics')] = [q for k in list(BANK) if k[0] == MED and k[1] not in ('Dental', 'Nursing') for q in BANK[k] if re.search(r'nerve|artery|vein|muscle|embryo|hormone|enzyme|vitamin|drug|antibiotic|bacteri|virus|toxin|antigen|antibod|receptor|cell|tumou?r|anaemia|inflamm|reflex|cardiac|renal|metabol', q['q'], re.I)]
have['NEETMDS']['A'] = 0; share('NEETMDS', 'A', 190, PRE, sec='Part A: Basic and medical sciences', tag='Mixed revision: basic sciences')
BANK[(MED, 'Nursing basics')] = [q for q in BANK[(MED, 'All MBBS basics')] if not re.search(r'tooth|teeth|dent|enamel|cement|oral mucosa|List I|histolog|biopsy', q['q'], re.I) and len(q['q']) < 170]
have['NORCET']['A'] = 0; share('NORCET', 'A', 135, {(MED, 'Nursing basics'): 1}, sec='Applied anatomy, physiology, microbiology and pharmacology', tag='Mixed revision: basic sciences'); share('NORCET', GA, 45, GK); share('NORCET', QA, 20, MIX['QA_EASY'])
have['CLATPG']['C'] = 0; share('CLATPG', 'C', 80, {(GA, Po): 1}, sec='Constitution: quick revision', s=LAW, tag='Constitution of India')
share('JAIIB', 'p1', 300, {(GA, Ec): 1}, sec=J['JAIIB'][0]); share('JAIIB', 'p2', 300, {(GA, Ec): 1}, sec=J['JAIIB'][1])
have['JAIIB']['p4'] = 111; share('JAIIB', 'p4', 200, {(GA, 'Insurance awareness'): 25, (GA, 'Insurance and financial markets'): 20, (GA, 'Financial Products and Services'): 5, (CO, 'Management'): 15, **P_(r'CSEXE: Paper 5')()}, sec='Paper 4: Retail Banking and Wealth Management')
have['CAIIB']['p2'] = min(have['CAIIB']['p2'], 260); share('CAIIB', 'p2', 300, {(GA, Ec): 1}, sec=CA[1]); share('CAIIB', 'p1', 300, {(GA, Ec): 1, (GA, 'Economic and social issues'): .5}, sec=CA[0])
share('CAIIB', 'p3', 300, {(CO, 'Finance and management'): 1, (CO, 'Cost, tax and corporate accounting'): 1, (CO, 'Management'): 1, (CO, 'Cost accounting'): 1}, sec=CA[2])
for g_, mx in (('Physics', PH), ('Chemistry', CH), (MA, JM)): share('JEEA', g_, 105, mx, no=r'^what is the (unit|formula)|how many moles are there', pref={'JEEM', 'JAM', 'CSIRNET', 'NEET', 'CUET', 'IAF', 'NDA', 'JEEA', 'GATE'}, sec=f'Basics check before JEE Advanced: {g_}')
have['AISSEE']['S9'] = 17; share('AISSEE', 'S9', 90, SCI, sec='Class 9 entrance: General Science'); have['AISSEE']['E9'] = 0; share('AISSEE', 'E9', 40, MIX['EN_SSC'], sec='Class 9 entrance: English'); have['AISSEE']['T9'] = 0; share('AISSEE', 'T9', 90, SST, sec='Class 9 entrance: Social Science')
have['MPPSC']['cs'] = 0; share('MPPSC', 'cs', 80, {**MIX['RS_SSC'], **MIX['QA_EASY']}, sec='Paper 2: General Aptitude')
share('MAT', 'EB', 60, {(GA, Ec): 1, (GA, 'Current affairs'): .4}, sec='Economic and Business Environment'); share('CMAT', 'IE', 0, {})
share('KPSCGP', RS, 90, MIX['RS_SSC']); have['KPSCGP']['SCI'] = 0; share('KPSCGP', 'SCI', 90, SCI, sec='Paper II: Science, technology and environment')
share('KLSI', GA, 0, {}); have['KLSI']['CN'] = 0; share('KLSI', 'CN', 60, {(GA, Po): 1}, sec='Special topic: Indian Constitution')
have['AISSEE']['L6'] = 26; share('AISSEE', 'L6', 90, {(EN, k): v for k, v in {'Synonyms and antonyms': 2, 'Fill in the blanks': 2, 'Grammar': 1, 'Synonyms': 1, 'Antonyms': 1}.items()}, sec='Class 6 entrance: Language (English)')
for c in ('UPPCS', 'MPSCRS'): have[c]['CS'] = 0; share(c, 'CS', 160, {**MIX['RS_SSC'], **MIX['QA_EASY']}, sec='Paper II: CSAT (reasoning and basic numeracy)')
share('MPPSC', 'cs', 200, {**MIX['RS_SSC'], **MIX['QA_EASY']}, sec='Paper 2: General Aptitude')
for c in ('REET', 'MAHATET', 'KTET'): share(c, CDP, 110, CD, sec='Child Development and Pedagogy'); share(c, MA, 115, SM, no=r'parabola|integral|derivative|\bsin\b|\bcos\b|matrix|vector|eigen|ellipse|region bounded'); share(c, 'SCI', 110, SCI, sec='Science (upper primary level)'); share(c, GA, 110, SST, sec='Social Studies (upper primary level)'); share(c, EN, 110, MIX['EN_SSC'])
# state power companies
HRD = r'matrix|eigen|probability|derivative|integral|differential eq|divergence of|Laplace|∫|residue|Z-transform|analytic function|region of convergence|is sampled|f\(z\)|velocity field'
for c, el, ce, me in (('CSPC', 240, 160, 160), ('RVUNL', 180, 120, 120), ('WBSETCL', 180, 0, 0), ('MSETCL', 180, 0, 0), ('PSPCL', 60, 0, 0)):
    for b, n in (('Electrical', el), ('Civil', ce), ('Mechanical', me)):
        if n: have[c][b] = 0; share(c, b, n, {('Tech', b + ' engineering'): 1}, sec={'Civil': 'Civil Engineering', 'Electrical': 'Electrical Engineering', 'Mechanical': 'Mechanical Engineering'}[b], s='Engineering', tag='Mixed questions', minlv=(c == 'MSETCL'), no=HRD + ('|transfer function|root locus|Nyquist|Bode|chopper|inverter|per unit' if c == 'PSPCL' else ''))
for c, r_, q_, e_, h_, a_ in (('CSPC', 45, 45, 30, 30, 60), ('RVUNL', 30, 30, 30, 30, 30), ('PSPCL', 45, 45, 0, 0, 45), ('WBSETCL', 45, 45, 60, 0, 0), ('MSETCL', 120, 60, 0, 0, 0)):
    share(c, RS, r_, MIX['RS_SSC']); share(c, QA, q_, MIX['QA_EASY'] if c != 'MSETCL' else MIX['QA_BANK'])
    if e_: share(c, EN, e_, MIX['EN_SSC'])
    if h_: share(c, HI, h_, HG)
    if a_: have[c]['GK'] = 0; share(c, 'GK', a_, GK, sec='General knowledge')
for c in ('CSPC', 'RVUNL', 'PSPCL'): share(c, 'SCI', 30, SCI, sec='Everyday science')
have['CSPC']['DEO'] = 0; share('CSPC', 'DEO', 150, MIX['COMP'], sec='Data Entry Operator: Computer knowledge')
# state civil services of ten more states, and APPSC Group 2 (state questions come from r4_new11.py)
for c, g_, sc_, r_, q_ in (('TGG1', 260, 60, 60, 40), ('OCS', 210, 50, 110, 130), ('PPCS', 210, 50, 110, 130), ('HCS', 220, 50, 140, 160), ('GPSC', 420, 80, 60, 60), ('JPSC', 230, 60, 0, 0), ('CGPSC', 150, 40, 140, 160), ('UKPSC', 210, 50, 80, 80), ('HPAS', 210, 50, 140, 160), ('APSC', 190, 45, 110, 130)):
    have[c]['GK'] = 0; share(c, 'GK', g_, GK, sec='General Studies'); have[c]['SCI'] = 0; share(c, 'SCI', sc_, SCI, sec='General Studies')
    if r_:
        nm = 'Mental ability' if c in ('TGG1', 'GPSC') else 'General aptitude' if c == 'UKPSC' else 'Paper II: Aptitude (reasoning and basic numeracy)'
        have[c]['CS'] = 0; share(c, 'CS', r_, MIX['RS_SSC'], sec=nm); have[c]['CQ'] = 0; share(c, 'CQ', q_, MIX['QA_EASY'], sec=nm)
for g_, mx, n, nm in (('H', Hi, 90, 'Indian history'), ('G', Ge, 90, 'Geography'), ('C', 'Current affairs', 90, 'Current affairs'), ('E', Ec, 45, 'Mains: economy and polity'), ('P', Po, 45, 'Mains: economy and polity')): have['APG2'][g_] = 0; share('APG2', g_, n, {(GA, mx): 1}, sec=nm)
have['APG2']['M'] = 0; share('APG2', 'M', 50, MIX['RS_SSC'], sec='Mental ability'); have['APG2']['Q'] = 0; share('APG2', 'Q', 50, MIX['QA_EASY'], sec='Mental ability')
