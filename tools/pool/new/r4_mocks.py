"""Round 4 full papers: exams that had no mock, and bank mains. Writes tools/mocks/r4_*.txt and r4_models.json. Run after r4_share.py."""
import os, sys, re, json, glob, collections
HERE = os.path.dirname(os.path.abspath(__file__)); _MK = os.path.join(os.path.dirname(os.path.dirname(HERE)), 'mocks')
for f in glob.glob(os.path.join(_MK, 'r4_*')): os.remove(f)
code = open(os.path.join(HERE, 'r3_build.py')).read(); code = code[:code.index('S = []   # code')].replace("for f in glob.glob(os.path.join(MK, 'r3_*')): os.remove(f)\n", ''); __file__ = os.path.join(HERE, 'r3_build.py'); exec(code)
OWN = collections.defaultdict(list)
for q in B['Q']:
    if q.get('set') or len(q['o']) < 4: continue
    d = dict(q=q['q'], o=[q['o'][q['a']]] + [o for i, o in enumerate(q['o']) if i != q['a']], m=q['m'], s=q['s'], t=q['t'], sec=q.get('sec') or '')
    for c in q['ex']: OWN[c].append(d)
taken = collections.defaultdict(set)
def own(code, n, no, rx, field='sec', excl=None):
    """Questions from the exam's own practice set, spread over its topics; no question twice in the papers of one exam."""
    by = collections.defaultdict(list)
    for q in OWN[code]:
        if re.search(rx, q[field]) and not (excl and re.search(excl, q['q'], re.I)) and norm(q['q']) not in taken[code]: by[q['t']].append(q)
    for v in by.values(): R.shuffle(v)
    out = []; ks = sorted(by, key=lambda k: -len(by[k]))
    while len(out) < n and any(by.values()):
        for k in ks:
            if by[k] and len(out) < n:
                q = by[k].pop(); t = put(q, no)
                if t and norm(q['q']) not in taken[code]: taken[code].add(norm(q['q'])); out.append(t)
    if len(out) < n: raise SystemExit(f'own short {code} {rx} {len(out)}/{n}')
    R.shuffle(out); return out
t13, q4 = 1 / 3, .25; reg = []
def P(code, slug, title, mins, sec, setting, no=4, sectional=False, marking=None, num=1):
    sl = f'{slug}-{num}'; secs = []; sigs.clear()
    for i, (name, kind, n, mk, ng, mi) in enumerate(sec):
        b = []
        for kd, m in (kind if isinstance(kind, list) else [(kind, n)]): b += kd(m) if callable(kd) else section(kd, code, m, no)
        assert sum(x.startswith('Q:') for x in b) == n, (slug, name, sum(x.startswith('Q:') for x in b))
        fn = 'r4_' + re.sub(r'\W', '_', sl) + f'_{i}'; open(os.path.join(MK, fn + '.txt'), 'w').write(f'# {title} {num}: {name} ({n})\n\n' + '\n\n'.join(b) + '\n'); secs.append([name, fn, mk, ng, mi])
    reg.append(dict(slug=sl, code=code, title=f'{title} {num} (2026 Pattern)', mins=mins, sectional=sectional, marking=marking, setting=setting, sections=secs))
O = lambda c, rx, **k: (lambda n, no=4: own(c, n, no, rx, **k))
OWNNOTE = ' The questions come from our practice set for this exam.'
for i, (n_, k_) in enumerate([('Indian Economy and Indian Financial System', 'paper-1-ie-ifs'), ('Principles and Practices of Banking', 'paper-2-ppb'), ('Accounting and Financial Management for Bankers', 'paper-3-afm'), ('Retail Banking and Wealth Management', 'paper-4-rbwm')]):
    for j in ((1, 2) if i < 3 else (1,)): P('JAIIB', f'jaiib-{k_}-model-paper', f'JAIIB Paper {i + 1} ({n_}) Model Paper', 120, [(n_, O('JAIIB', f'^Paper {i + 1}'), 100, 1, 0, None)], '100 questions for 100 marks in 2 hours, with no negative marking.' + OWNNOTE, num=j)
for i, (n_, k_) in enumerate([('Advanced Bank Management', 'paper-1-abm'), ('Bank Financial Management', 'paper-2-bfm'), ('Advanced Business and Financial Management', 'paper-3-abfm'), ('Banking Regulations and Business Laws', 'paper-4-brbl')]):
    for j in (1, 2): P('CAIIB', f'caiib-{k_}-model-paper', f'CAIIB Paper {i + 1} ({n_}) Model Paper', 120, [(n_, O('CAIIB', f'^Paper {i + 1}'), 100, 1, 0, None)], '100 questions for 100 marks in 2 hours, with no negative marking.' + OWNNOTE, num=j)
BS = '150 questions for 150 marks in 2 hours 30 minutes: 100 on the subject and 50 on teaching aptitude and other competencies. No negative marking has been reported.' + OWNNOTE
A_ = ('Art of Teaching and Other Skills', O('BSTET', '^Art of teaching|^$'), 50, 1, 0, None)
P('BSTET', 'bihar-stet-science-model-paper', 'Bihar STET Science Model Paper', 150, [('Subject: Science', [(O('BSTET', 'Physics'), 34), (O('BSTET', 'Chemistry'), 33), (O('BSTET', 'Biology'), 33)], 100, 1, 0, None), A_], BS)
P('BSTET', 'bihar-stet-social-science-model-paper', 'Bihar STET Social Science Model Paper', 150, [('Subject: Social Science', [(O('BSTET', 'Social'), 85), ('GA_LITE', 15)], 100, 1, 0, None), A_], BS)
P('CLATPG', 'clat-pg-model-paper', 'CLAT PG Model Paper', 120, [('Constitutional Law', O('CLATPG', 'Constitution', field='t'), 60, 1, q4, None), ('Other Law Subjects', O('CLATPG', '^(?!.*Constitution)', field='t'), 60, 1, q4, None)], '120 questions for 120 marks in 2 hours, with 0.25 deducted for a wrong answer. The real paper sets its questions on passages; this one uses single questions to test the same subjects.' + OWNNOTE)
LGL = O('CLAT', 'Principle', field='t'); LG2 = O('CLAT', 'Legal Reasoning', field='s', excl='^Principle')
MIX['GA_CLAT'] = MIX['GA_LITE']; MIX['LOGIC'] = {(RS, 'Statement and conclusion'): 5, (RS, 'Syllogism'): 6, (RS, 'Blood relations'): 3, (RS, 'Order and ranking'): 2, (RS, 'Direction sense'): 2, (RS, 'Number and alphabet series'): 1}
P('CLAT', 'clat-ug-model-paper', 'CLAT UG Model Paper', 120, [('English Language', [(lambda n: sets('RC', 'CLAT', 5, 4), 25)], 25, 1, q4, None), ('Current Affairs and General Knowledge', 'GA_CLAT', 30, 1, q4, None), ('Legal Reasoning', [(LGL, 24), (LG2, 6)], 30, 1, q4, None), ('Logical Reasoning', 'LOGIC', 25, 1, q4, None), ('Quantitative Techniques', [(lambda n: sets('DI', 'CLAT', 2, 4), 10)], 10, 1, q4, None)], '120 questions for 120 marks in 2 hours, with 0.25 deducted for a wrong answer. In the real paper every section is based on passages. Here English and Quantitative Techniques use passages and data sets, and the other sections use short questions.')
for j in (1, 2): P('SEBIA', 'sebi-grade-a-phase-2-paper-2-model-paper', 'SEBI Grade A Phase II Paper 2 (General Stream) Model Paper', 90, [('Commerce, Accountancy, Management, Finance, Costing, Companies Act and Economics', O('SEBIA', 'Commerce', field='s'), 100, 1, q4, None)], '100 objective questions for 100 marks in 90 minutes, with a quarter mark deducted for a wrong answer.' + OWNNOTE, num=j)
P('SEBIA', 'sebi-grade-a-phase-1-paper-1-model-paper', 'SEBI Grade A Phase I Paper 1 Model Paper', 60, [('General Awareness', 'GA_BANK', 25, 1, q4, None), ('English Language', 'EN_BANK', 25, 1, q4, None), ('Quantitative Aptitude', 'QA_BANK', 25, 1, q4, None), ('Reasoning', 'RS_BANK', 25, 1, q4, None)], '100 marks in 60 minutes with a quarter of the marks deducted for a wrong answer. SEBI fixes the number of questions in its notice; this paper uses 100 questions of one mark, 25 in each area.', 5)
KE = re.compile('Kerala|Travancore|Cochin|Malabar|Kochi|Thiruvananthapuram|Kozhikode|Malayalam')
def pick(code, rx, n, s=GA):
    c_ = []
    for k, v in BANK.items():
        if k[0] in (s, 'State GK'): c_ += [q for q in v if rx.search(q['q']) and norm(q['q']) not in used[code]]
    c_ += [q for q in OWN[code] if rx.search(q['q']) and norm(q['q']) not in taken[code]]; R.shuffle(c_); out = []
    for q in c_:
        if len(out) == n: break
        z = norm(q['q']); t = put(q, 4)
        if t and z not in taken[code]: taken[code].add(z); used[code].add(z); out.append(t)
    if len(out) < n: raise SystemExit(f'pick short {code} {rx.pattern[:30]} {len(out)}/{n}')
    return out
W = re.compile('French Revolution|World War|Russian Revolution|Industrial Revolution|Renaissance|Napoleon|American (War|Revolution|Independence)|Lenin|Hitler|Mussolini|League of Nations|Treaty of Versailles|Bastille|Magna Carta|Ottoman|Cold War|Berlin Wall|Chinese Revolution', re.I)
KP = '100 questions for 100 marks in 90 minutes, following the weightage of Paper I: history of India and Kerala, Constitution and governance, reasoning and arithmetic, geography, world history and the cultural heritage of Kerala. Follow the notice for negative marking.'
try:
    P('KAS', 'kerala-kas-prelims-paper-1-model-paper', 'Kerala KAS Prelims Paper I Model Paper', 90, [('History of India and Kerala, and World History', [(lambda n: fill({(GA, Hi): 1}, 'KAS', n, 4), 14), (lambda n: pick('KAS', re.compile('(?=.*(Travancore|Kerala|Malabar))(?=.*(king|rul|histor|revolt|movement|satyagraha|founded|century|dynasty|treaty))', re.I), n), 8), (lambda n: pick('KAS', W, n), 8)], 30, 1, t13, None), ('Constitution, Governance and International Relations', [(lambda n: fill({(GA, Po): 1}, 'KAS', n, 4), 30)], 30, 1, t13, None), ('Reasoning, Mental Ability and Arithmetic', [('RS_SSC', 9), ('QA_EASY', 6)], 15, 1, t13, None), ('Geography', [(lambda n: fill({(GA, Ge): 1}, 'KAS', n, 4), 15)], 15, 1, t13, None), ('Cultural Heritage of Kerala', [(lambda n: pick('KAS', re.compile('(?=.*(Kerala|Malayal|Kathakali|Theyyam|Mohiniyattam|Koodiyattam))(?=.*(art|dance|festival|temple|music|poet|novel|wrote|author|painting|form|language|heritage|literature))', re.I), n), 10)], 10, 1, t13, None)], KP)
except SystemExit as x: print('KAS skipped:', x)
P('AISSEE', 'aissee-class-9-model-paper', 'Sainik School (AISSEE) Class 9 Model Paper', 180, [('Mathematics', [('QA_EASY', 50)], 50, 4, 0, None), ('Intelligence', 'RS_SSC', 25, 2, 0, None), ('English', 'EN_SSC', 25, 2, 0, None), ('General Science', 'SCI', 25, 2, 0, None), ('Social Science', 'GA_SOC', 25, 2, 0, None)], '150 questions for 400 marks in 3 hours: Mathematics has 50 questions of 4 marks and the other four sections have 25 questions of 2 marks each. No negative marking.') if MIX.setdefault('GA_SOC', g({Hi: 5, Po: 4, Ge: 5, Ec: 1})) else 0
# ---- bank mains
BMN = 'a quarter of a question\'s marks is deducted for a wrong answer. The descriptive test is separate.'
mk = lambda m, n: m / n
EN2 = [('EN_BANK', 30)]
for j in (1, 2):
    P('IBPSPO', 'ibps-po-mains-model-paper', 'IBPS PO Mains Model Paper', 160, [('Reasoning', 'RS_BANK', 40, 1.5, .375, 50), ('General, Economy and Banking Awareness', 'GA_BANK', 35, 50 / 35, 12.5 / 35, 25), ('English Language', 'EN_BANK', 35, 40 / 35, 10 / 35, 40), ('Data Analysis and Interpretation', [(lambda n: sets('DI', 'IBPSPO', 4, 5), 20), (lambda n: fill(MIX['QA_BANK'], 'IBPSPO', n, 5), 15)], 35, 50 / 35, 12.5 / 35, 45)], '145 objective questions for 200 marks in 160 minutes; ' + BMN, 5, True, 'Reasoning 40 questions for 60 marks, awareness 35 for 50, English 35 for 40 and data analysis 35 for 50. A quarter of the marks of a question is deducted for a wrong answer. 0 for a question left unanswered.', j)
    P('SBIPO', 'sbi-po-mains-model-paper', 'SBI PO Mains Model Paper', 180, [('Reasoning and Computer Aptitude', [('RS_BANK', 35), ('COMP', 5)], 40, 1.5, .375, 50), ('Data Analysis and Interpretation', [(lambda n: sets('DI', 'SBIPO', 4, 5), 20), (lambda n: fill(MIX['QA_BANK'], 'SBIPO', n, 5), 10)], 30, 2, .5, 45), ('General, Economy and Banking Awareness', 'GA_BANK', 50, 1.2, .3, 45), ('English Language', 'EN_BANK', 35, 40 / 35, 10 / 35, 40)], '155 objective questions for 220 marks in 3 hours; ' + BMN, 5, True, 'Reasoning 40 questions for 60 marks, data analysis 30 for 60, awareness 50 for 60 and English 35 for 40. A quarter of the marks of a question is deducted for a wrong answer. 0 for a question left unanswered.', j)
    P('SBICL', 'sbi-clerk-mains-model-paper', 'SBI Clerk Mains Model Paper', 160, [('General and Financial Awareness', 'GA_BANK', 50, 1, q4, 35), ('General English', 'EN_BANK', 40, 1, q4, 35), ('Quantitative Aptitude', 'QA_MAIN', 50, 1, q4, 45), ('Reasoning and Computer Aptitude', [('RS_BANK', 40), ('COMP', 10)], 50, 1.2, .3, 45)], '190 questions for 200 marks in 2 hours 40 minutes; a quarter of a question\'s marks is deducted for a wrong answer.', 5, True, 'Awareness, English and Quantitative Aptitude: 1 mark a question. Reasoning and Computer Aptitude: 50 questions for 60 marks. A quarter of the marks of a question is deducted for a wrong answer. 0 for a question left unanswered.', j)
NE = O('NEET', 'Physics', field='s'); 
P('NEET', 'neet-ug-model-paper', 'NEET UG Model Paper', 180, [('Physics', NE, 45, 4, 1, None), ('Chemistry', O('NEET', 'Chemistry', field='s'), 45, 4, 1, None), ('Biology', O('NEET', 'Biology', field='s'), 90, 4, 1, None)], '180 questions for 720 marks in 3 hours, with 1 mark deducted for a wrong answer.' + OWNNOTE)
json.dump(reg, open(os.path.join(MK, 'r4_models.json'), 'w'), ensure_ascii=False, indent=0); print(len(reg), 'papers', dict(short))
