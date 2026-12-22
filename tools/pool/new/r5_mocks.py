"""Round 5: subject papers. CUET UG domain papers, UGC NET Paper II and Kerala SET Paper II practice sets. Writes tools/mocks/r5_*.txt and r5_models.json. Run after r4_mocks.py."""
import os, sys, re, json, glob, collections
HERE = os.path.dirname(os.path.abspath(__file__)); _T = os.path.dirname(os.path.dirname(HERE)); _MK = os.path.join(_T, 'mocks')
for f in glob.glob(os.path.join(_MK, 'r5_*')): os.remove(f)
code = open(os.path.join(HERE, 'r3_build.py')).read(); code = code[:code.index('S = []   # code')].replace("for f in glob.glob(os.path.join(MK, 'r3_*')): os.remove(f)\n", ''); __file__ = os.path.join(HERE, 'r3_build.py'); exec(code)
import r5_new as N
R = random.Random(5)
PU = json.load(open(os.path.join(_T, 'puc', 'onemark.json'))); SE = json.load(open(os.path.join(_T, 'school', 'senior', 'onemark.json')))
CTX = re.compile(r'^(which|what) (is|one is) (larger|bigger|greater)|^(it|they|this|he|she) |Karnataka|2nd PUC', re.I)
def bank(L):
    out = []
    for q in L:
        t = q['q'].strip(); t = t[:-1].rstrip() + ' ________.' if t.endswith('…') else t
        if len(q['w']) < 3 or len(set([q['a']] + q['w'][:3])) < 4 or CTX.search(t) or '<' in t + q['a']: continue
        s = '' if q['s'].startswith('The correct answer is') else ' ' + q['s']
        out.append(dict(q=t, o=[q['a']] + q['w'][:3], m=f'{q["a"]}.{s}', t=q['c']))
    return out
def rows(t): return [dict(q=a[0], o=a[1:5], m=a[5], t=f'new{i % 10}') for i, a in enumerate(r.split('|') for r in t.split('\n'))]
UQ, seen = [], set()
for q in B['Q']:
    k = norm(q['q'])
    if k in seen or q.get('set') or len(q['o']) != 4 or len(set(q['o'])) < 4 or len(q['q']) > 420 or bad.search(q['q']) or re.search('[\u0900-\u0dff]', q['q']): continue
    seen.add(k); UQ.append(dict(q=q['q'], o=[q['o'][q['a']]] + [o for i, o in enumerate(q['o']) if i != q['a']], m=q['m'], t=q['t'], sj=q['s']))
def U(s, rx, no=None): return [q for q in UQ if q['sj'] == s and re.search(rx, q['t']) and not (no and re.search(no, q['q'] + ' ' + q['m'][:80], re.I))]
CA = 'KTET|CTET|H-?TET|REET|SET exam|Kerala|Uttar Pradesh|Bihar\\b|Rajasthan|Tamil Nadu|Karnataka|Maharashtra|helpline|emergency (response )?number|qualifying mark|recent|2025|2026|current|scheme|who among|appointed|JAIIB|CAIIB'
LX = CA + '|₹|units|stock|depreciat|auditor|GST|turnover|inventory|Ind AS|AS \\d|dividend|listed company|commercial borrowing|profit|tax'
ECON = U(GA, '^(Economy and banking|Economy)$', CA + '|bank of|headquarter|tagline|full form|app |card|cheque|NEFT|RTGS|IFSC|UPI|account')
TX = CA + '|teacher|child|classroom|pupil|festival|dance|first woman'
POOL = {
 'commerce': U('Commerce & Accountancy', '.', CA + '|Treasury|SWIFT|LCR|NPA|provision'),
 'economics': bank(PU['economics']) + ECON,
 'law': U('Legal Reasoning', '^(?!Principle|Other)', LX) + U('Legal Reasoning', '^Other$', LX),
 'education': U('Child Development & Pedagogy', '^(?!Language|Gender and language)', CA) + U('Teaching & Research Aptitude', '^(Teaching aptitude|Research aptitude|Higher education|Education|Evaluation|ICT in|Communication)', CA),
 'history': U(GA, '^(Ancient, medieval|History|Ancient|Medieval|Modern|Art and culture)', TX) + rows(N.HIS),
 'political-science': U(GA, '^(Indian polity|Polity|Constitution|Governance)', TX) + rows(N.POL),
 'geography': U(GA, '^(Indian and world geography|Geography|Physical geography)', TX) + rows(N.GEO),
}
taken = collections.defaultdict(set); reg = []; short = {}
def draw(L, n, key):
    by = collections.defaultdict(list)
    for q in L:
        if norm(q['q']) not in taken[key]: by[q['t']].append(q)
    for v in by.values(): R.shuffle(v)
    ks = list(by); R.shuffle(ks); out = []
    while len(out) < n and any(by.values()):
        for k in ks:
            if by[k] and len(out) < n:
                q = by[k].pop(); z = norm(q['q']); t = put(q, 4)
                if t and z not in taken[key]: taken[key].add(z); out.append(t)
    R.shuffle(out); return out
def P(code, slug, title, mins, name, L, n, mk, ng, setting, key, num):
    b = draw(L, n, key)
    if len(b) < n: short[f'{slug}-{num}'] = len(b); return
    sl = f'{slug}-{num}'; fn = 'r5_' + re.sub(r'\W', '_', sl) + '_0'
    open(os.path.join(MK, fn + '.txt'), 'w').write(f'# {title} {num}: {name} ({n})\n\n' + '\n\n'.join(b) + '\n')
    reg.append(dict(slug=sl, code=code, title=f'{title} {num}', mins=mins, sectional=False, marking=None, setting=setting, sections=[[name, fn, mk, ng, None]]))
CU = '50 compulsory questions for 250 marks in 60 minutes, +5 for a correct answer and −1 for a wrong one, as in CUET UG 2026. NTA had not published the CUET UG 2027 bulletin when this paper was written, so check it for changes. '
SCH = 'The questions come from our Class 12 chapter practice.'
for nm, sl, L, k in (('Accountancy', 'accountancy', bank(PU['accountancy']), 3), ('Business Studies', 'business-studies', bank(PU['business-studies']), 3), ('Economics', 'economics', bank(PU['economics']), 3)):
    for j in range(1, k + 1): P('CUET', f'cuet-ug-{sl}-model-paper', f'CUET UG {nm} Model Paper', 60, nm, L, 50, 5, 1, CU + SCH, 'cuet-' + sl, j)
for nm, sl, L in (('Political Science', 'political-science', N.POL), ('Geography', 'geography', N.GEO), ('History', 'history', N.HIS)): P('CUET', f'cuet-ug-{sl}-model-paper', f'CUET UG {nm} Model Paper', 60, nm, rows(L), 50, 5, 1, CU + 'The questions follow the topics of the Class 12 NCERT books.', 'cuet-' + sl, 1)
for nm, sl, L, a in (('Physics', 'physics', SE['12-physics'], 2), ('Chemistry', 'chemistry', SE['12-chemistry'], 2), ('Mathematics', 'mathematics', SE['12-maths'], 3), ('Biology', 'biology', SE['12-biology'], 2)):
    for j in range(a, a + 3): P('CUET', f'cuet-ug-{sl}-model-paper', f'CUET UG {nm} Model Paper', 60, nm, bank(L), 50, 5, 1, CU + SCH, 'cuet-' + sl, j)
NM = {'commerce': 'Commerce', 'economics': 'Economics', 'law': 'Law', 'education': 'Education', 'history': 'History', 'political-science': 'Political Science', 'geography': 'Geography'}
for sl, nm in NM.items():
    for j in (1, 2): P('UGCNET', f'ugc-net-paper-2-{sl}-practice-set', f'UGC NET Paper II {nm} Practice Set', 120, nm, POOL[sl], 100, 2, 0, f'100 questions for 200 marks with no negative marking, as in Paper II. In the exam Paper I and Paper II are taken together in 3 hours; this set gives 2 hours to Paper II. The questions revise the basics of {nm}. The real paper goes deeper into theory and has more match-the-list and assertion–reason questions, so use the official past papers too.', 'net-' + sl, j)
KS = lambda n, m: f'{n} questions for 120 marks in 2 hours with no negative marking, as in Paper II.'
SR = ' The questions are at Class 11 and 12 level, the subject you will teach. The real paper also asks degree and postgraduate topics, so use the LBS syllabus and past papers too.'
RV = ' The questions revise the basics of the subject. The real paper goes deeper, so use the LBS syllabus and past papers too.'
for sl, nm in NM.items():
    if sl in ('law', 'education'): continue
    P('KSET', f'kerala-set-paper-2-{sl}-practice-set', f'Kerala SET Paper II {nm} Practice Set', 120, nm, POOL[sl], 120, 1, 0, KS(120, 1) + RV, 'kset-' + sl, 1)
for sl, nm, n in (('physics', 'Physics', 120), ('chemistry', 'Chemistry', 120), ('maths', 'Mathematics', 80)): P('KSET', f'kerala-set-paper-2-{sl}-practice-set', f'Kerala SET Paper II {nm} Practice Set', 120, nm, bank(SE['12-' + sl]) + bank(SE['11-' + sl]), n, 120 / n, 0, KS(n, 1) + SR, 'kset-' + sl, 1)
json.dump(reg, open(os.path.join(MK, 'r5_models.json'), 'w'), ensure_ascii=False, indent=0); print(len(reg), 'papers', {k: len(v) for k, v in POOL.items()}, 'short', short)
