"""Writes the round-3 model papers: tools/mocks/r3_*.txt and tools/mocks/r3_models.json.
Each section is filled topic by topic from (1) new questions (r3_gen.py, r3_hand.py), (2) recent current affairs quiz items and
(3) the site's own original question bank, never repeating a question the exam already has. Run once: python3 tools/pool/new/r3_build.py"""
import json, os, re, sys, random, collections, glob, hashlib
HERE = os.path.dirname(os.path.abspath(__file__)); TOOLS = os.path.dirname(os.path.dirname(HERE)); ROOT = os.path.dirname(TOOLS)
sys.path[:0] = [HERE, TOOLS]
import r3_gen as G, r3_hand as H
MK = os.path.join(TOOLS, 'mocks'); R = random.Random(3)
norm = lambda t: re.sub(r'\W+', ' ', str(t).lower()).strip()
for f in glob.glob(os.path.join(MK, 'r3_*')): os.remove(f)
src = open(os.path.join(TOOLS, 'build.py')).read().split("if __name__ == '__main__':")[0]
B = {'__name__': 'x', '__file__': os.path.join(TOOLS, 'build.py')}; exec(compile(src, 'b', 'exec'), B)
code_of, used = {}, collections.defaultdict(set)
RCS = []
for m in B['MOCKS']:
    for x in m['sections']:
        if not os.path.exists(os.path.join(MK, x[1] + '.txt')): continue
        code_of.setdefault(x[1], m['code']); qs, ps = B['_parse_pool'](x[1])
        used[m['code']] |= {norm(q['q']) for q in qs}
        for i, p in enumerate(ps):
            z = [q for q in qs if q.get('p') == i and 'n' not in q]
            if len(z) >= 5 and '<table' not in p and '[[' not in p and re.search('en|varc|lang', x[1]) and not re.search('[\u0900-\u0dff]', p) and 60 < len(p.split()) < 420 and len(p) > 350 and '(1)' not in p and '___' not in p:
                RCS.append(dict(p=p, qs=[dict(q=q['q'], o=[q['o'][q['a']]] + [o for j, o in enumerate(q['o']) if j != q['a']], m=q['e']) for q in z[:5]], code=m['code']))
for q in B['Q']:
    for c in q['ex']: used[c].add(norm(q['q']))
RCS = [dict(p=p, qs=[dict(q=r['q'], o=r['o'], m=r['m']) for r in H.rows(b)], code='') for p, b in H.RC] + RCS
cnt = collections.Counter()
BANK = collections.defaultdict(list)   # (subject, topic) -> questions
for (s, t), v in G.OUT.items():
    for q in v: BANK[(s, t)].append(dict(q, new=1))
for t, v in H.GA.items():
    for q in H.rows(v): BANK[('General Awareness', t)].append(dict(q, new=1))
for t, v in H.EN.items():
    for q in H.rows(v): BANK[('English', t)].append(dict(q, new=1))
for q in H.rows(H.ENG): BANK[('Engineering', 'Basic science and engineering')].append(dict(q, new=1))
for q in H.rows(H.HIN): BANK[('General Hindi', 'Hindi grammar')].append(dict(q, new=1))
for q in H.rows(H.BIO): BANK[('Biology12', 'Biology')].append(dict(q, new=1))
for d in json.load(open(os.path.join(TOOLS, 'current_affairs.json')))['days']:
    for q in d['quiz']: BANK[('General Awareness', 'Current affairs')].append(dict(q=q['q'], o=[q['o'][q['a']]] + [o for i, o in enumerate(q['o']) if i != q['a']], m=q['x'], lv='M', new=1))
FAM = {'CGL', 'CHSL', 'MTS', 'GD', 'CPO', 'DPC', 'SELPOST', 'NTPC', 'GRPD', 'ALP', 'TECH', 'RRBJE', 'IBPSPO', 'IBPSCL', 'SBIPO', 'SBICL', 'IBPSRRB', 'AGNI', 'NAVY', 'UPPC', 'UPPET', 'MPPC', 'RBIA', 'LICAAO', 'CUET', 'UPAUD', 'KLDC', 'CDS', 'NDA', 'IAF'}
S12 = {'NEET', 'JEEM', 'CUET', 'NDA', 'IAF'}
bad = re.compile(r'passage|following (table|graph|chart|arrangement)|given (table|arrangement|figure)|the figure|poem|in the (table|chart)|above|direction\(?s?\)?:|paragraph|study the', re.I)
for q in json.load(open(os.path.join(TOOLS, 'pool', 'questions.json'))):
    if q['topic'] == 'Unsorted' and q['subject'] != 'General Hindi' or not q.get('o') or q.get('passage') or len(q['o']) < 4 or len(q['q']) > 420 or bad.search(q['q']) or not q.get('m') or len(q['m']) < 15: continue
    ex = {u.get('exam') or code_of.get(u.get('file')) for u in q['uses']}
    if q['subject'] in ('Physics', 'Chemistry', 'Biology', 'Mathematics'):
        if not ex & S12: continue
    elif not ex & FAM and q['subject'] != 'General Hindi': continue
    if q['subject'] != 'General Hindi' and re.search('[\u0900-\u0dff]', q['q']): continue
    if q['subject'] == 'General Hindi' and re.search('गद्यांश|कविता|काव्यांश|शिक्षण|कौशल|मीरा|दादी', q['q'] + q['m']): continue
    k = (q['subject'], q['topic'])
    if q['topic'] == 'State GK': k = ('State GK', 'UP' if ex & {'UPPC', 'UPPET', 'UPPCS'} and re.search('Uttar Pradesh|\\bUP\\b|Lucknow|Varanasi|Agra|Prayagraj|Kanpur|Awadh', q['q'] + q['m']) else 'MP' if ex & {'MPPC'} and re.search('Madhya Pradesh|\\bMP\\b|Bhopal|Indore|Gwalior', q['q'] + q['m']) else 'x')
    if q['topic'] == 'Current affairs' and not re.search('2026', q['q'] + q['m']): continue
    BANK[k].append(dict(q=q['q'], o=[q['o'][q['a']]] + [o for i, o in enumerate(q['o']) if i != q['a']], m=q['m'], lv=q.get('level')))
GA, QA, RS, EN = 'General Awareness', 'Quantitative Aptitude', 'Reasoning', 'English'
Hi, Po, Ge, Ec = 'Ancient, medieval and modern history', 'Indian polity and Constitution', 'Indian and world geography', 'Economy and banking'
g = lambda d: {(GA, k): v for k, v in d.items()}
MIX = {
 'QA_SSC': {(QA, k): v for k, v in {'Number system': 2, 'HCF and LCM': 1, 'Simplification and approximation': 1, 'Percentage': 2, 'Profit, loss and discount': 2, 'Simple and compound interest': 1.5, 'Ratio, proportion and partnership': 1.5, 'Average and ages': 1.5, 'Time and work': 1.5, 'Time, speed and distance': 1.5, 'Mixture and alligation': .7, 'Algebra': 2, 'Geometry': 2.2, 'Mensuration': 2.2, 'Trigonometry': 2, 'Heights and distances': .7, 'Statistics': .7}.items()},
 'QA_EASY': {(QA, k): v for k, v in {'Number system': 2, 'HCF and LCM': 1.5, 'Simplification and approximation': 2.5, 'Percentage': 2, 'Profit, loss and discount': 2, 'Simple and compound interest': 2, 'Ratio, proportion and partnership': 2, 'Average and ages': 2, 'Time and work': 2, 'Time, speed and distance': 2, 'Mensuration': 2, 'Statistics': .6, 'Number series': .6}.items()},
 'QA_RRB': {(QA, k): v for k, v in {'Number system': 2, 'HCF and LCM': 1.5, 'Simplification and approximation': 2, 'Percentage': 2, 'Profit, loss and discount': 2, 'Simple and compound interest': 2, 'Ratio, proportion and partnership': 2, 'Average and ages': 1.2, 'Time and work': 1.6, 'Pipes and cisterns': .6, 'Time, speed and distance': 2, 'Algebra': 1.6, 'Geometry': 1.4, 'Mensuration': 2, 'Trigonometry': 1.4, 'Statistics': 1}.items()},
 'QA_BANK': {(QA, k): v for k, v in {'Simplification and approximation': 6, 'Number series': 5, 'Quadratic equations': 4, 'Percentage': 1, 'Profit, loss and discount': 1.5, 'Simple and compound interest': 1.5, 'Ratio, proportion and partnership': 1.3, 'Average and ages': 1.5, 'Time and work': 1.5, 'Time, speed and distance': 1.3, 'Boats and streams': 1, 'Mixture and alligation': 1, 'Mensuration': .6, 'Probability': .6}.items()},
 'RS_SSC': {(RS, k): v for k, v in {'Analogy': 2, 'Classification': 2, 'Number and alphabet series': 3, 'Coding-decoding': 3, 'Mathematical operations': 1.6, 'Missing number': 1.4, 'Blood relations': 1.4, 'Direction sense': 1.4, 'Order and ranking': 1, 'Syllogism': 2, 'Dictionary order': 1, 'Venn diagram': 1, 'Clock and calendar': 1, 'Cube and dice': 1, 'Statement and conclusion': 1.2}.items()},
 'RS_BANK': {(RS, k): v for k, v in {'Syllogism': 4, 'Inequality': 4, 'Coding-decoding': 3, 'Blood relations': 1.6, 'Direction sense': 1.6, 'Order and ranking': 1.2, 'Number and alphabet series': 1}.items()},
 'EN_SSC': {(EN, k): v for k, v in {'Synonyms and antonyms': 4, 'One-word substitution': 2, 'Idioms and phrases': 2, 'Error spotting': 3, 'Fill in the blanks': 3, 'Spelling': 1, 'Active and passive voice': 1.5, 'Direct and indirect speech': 1.3, 'Sentence improvement': 1.6, 'Sentence rearrangement': 1.6}.items()},
 'EN_BANK': {(EN, k): v for k, v in {'Error spotting': 5, 'Fill in the blanks': 5, 'Sentence rearrangement': 4, 'Sentence improvement': 3, 'Synonyms and antonyms': 2, 'Word swap and phrase replacement': 1.5}.items()},
 'GA_SSC': g({Hi: 3, Po: 3, Ge: 3, Ec: 2, 'Art and culture': 2, 'Biology': 2, 'Physics': 1.6, 'Chemistry': 1.6, 'Current affairs': 4, 'Sports': 1, 'Books and authors': .8, 'Important days': .8, 'Government schemes': .8}),
 'GA_RRB': g({'Current affairs': 8, Hi: 3, Po: 3, Ge: 3, Ec: 1.6, 'Physics': 1.4, 'Chemistry': 1.4, 'Biology': 1.6, 'Art and culture': 1, 'Sports': 1, 'Books and authors': .7, 'Important days': .7, 'Government schemes': .7}),
 'GA_LITE': g({'Current affairs': 7, Hi: 3.4, Po: 4, Ge: 2.4, Ec: 1.4, 'Sports': .8, 'Government schemes': .6, 'Art and culture': .6}),
 'GA_BANK': g({'Current affairs': 16, Ec: 13, 'Government schemes': 2.4, Po: 1.2, 'Important days': 1, 'Books and authors': .6, 'Sports': .8}),
 'SCI': g({'Physics': 9, 'Chemistry': 8, 'Biology': 8}),
 'GA_UP': {**g({Hi: 4, Po: 4, Ge: 4, Ec: 3, 'Current affairs': 7, 'Biology': 2, 'Physics': 1.5, 'Chemistry': 1.5, 'Sports': 1, 'Important days': 1, 'Government schemes': 1}), ('State GK', 'UP'): 6},
 'GA_MP': {**g({Hi: 3, Po: 3, Ge: 3, 'Current affairs': 5, Ec: 1.5}), ('State GK', 'MP'): 4},
 'GA_AGNI': g({'Current affairs': 6, Hi: 3, Po: 2, Ge: 3, 'Sports': 1, 'Physics': 5, 'Chemistry': 4, 'Biology': 6}),
 'HI': {('General Hindi', 'Hindi grammar'): 24, ('General Hindi', 'Unsorted'): 10}, 'COMP': {('Computer', k): v for k, v in {'Computer basics and history': 1, 'Input/output devices': 1, 'Memory and storage': 2, 'Operating system and shortcuts': 2, 'MS Word, Excel, PowerPoint': 2.6, 'Internet and email': 2, 'Networking': 1, 'Cyber security': 1}.items()},
 'ENGG': {('Engineering', 'Basic science and engineering'): 1},
 'PHY12': {('Physics', k): v for k, v in {'Electrostatics': 7, 'Current electricity': 9, 'Magnetism': 6, 'Electromagnetic induction': 3, 'Optics': 9, 'Modern physics': 12, 'Semiconductors': 3, 'Oscillations and waves': 1}.items()},
 'PHY_IAF': {('Physics', k): v for k, v in {'Units and measurement': 2, 'Kinematics': 2, 'Laws of motion': 3, 'Work, energy and power': 3, 'Rotational motion': 2, 'Gravitation': 1, 'Thermodynamics': 2, 'Oscillations and waves': 2, 'Electrostatics': 2, 'Current electricity': 2, 'Magnetism': 1, 'Optics': 2, 'Modern physics': 2}.items()},
 'CHE12': {('Chemistry', k): v for k, v in {'Solutions': 8, 'Electrochemistry': 14, 'Chemical kinetics': 9, 'p-, d- and f-block elements': 6, 'Coordination compounds': 9, 'Functional groups': 3, 'Biomolecules': 2}.items()},
 'BIO12': {('Biology12', 'Biology'): 34, ('Biology', 'Genetics'): 7, ('Biology', 'Human health and disease'): 4, ('Biology', 'Biotechnology'): 3, ('Biology', 'Ecology'): 2},
}
MIX['MATH12'] = {**{k: len(v) for k, v in BANK.items() if k[0] == 'Maths12'}, ('Mathematics', 'Sets, relations and functions'): 6, ('Mathematics', 'Differential equations'): 10, ('Mathematics', 'Limits and continuity'): 6}
MIX['MATH'] = {('Mathematics', k): v for k, v in {'Sets, relations and functions': 2, 'Complex numbers': 2, 'Quadratic equations': 2, 'Permutations and combinations': 2, 'Sequences and series': 2, 'Limits and continuity': 1.5, 'Coordinate geometry': 2, 'Statistics': 1.5, 'Binomial theorem': 1.5, 'Trigonometry': 2}.items()}
MIX['MATH'].update({('Maths12', k): v for k, v in {'Matrices and determinants': 2, 'Differentiation': 1.5, 'Integration': 1.5, 'Vectors and 3D geometry': 1.5, 'Probability': 1}.items()})
mt = {}
CAN = [['Only I follows', 'Only II follows', 'Both I and II follow', 'Neither I nor II follows', 'Either I or II follows'], ['Only I is true', 'Only II is true', 'Both I and II are true', 'Neither I nor II is true', 'Either I or II is true'], ['x > y', 'x < y', 'x ≥ y', 'x ≤ y', 'x = y or no relation can be found'], ['A', 'B', 'C', 'D', 'E']]
def numv(o):
    m = re.fullmatch(r'[₹−-]?\s?([\d,]+(?:\.\d+)?)\s?(?:%|°|[a-z/²³]+|years|days|hours|seconds|litres)?', o.strip()); return float(m.group(1).replace(',', '')) * (-1 if o.strip()[0] in '−-' else 1) if m else None
def put(q, no):
    o = q['o'][:no]; right = o[0]
    if len(o) < 4: return None
    can = next((c for c in CAN if set(o) <= set(c)), None); v = [numv(x) for x in o]
    if can: z = sorted(o, key=can.index)
    elif all(x is not None for x in v): z = [x for _, x in sorted(zip(v, o))]
    elif any(re.search(r'^(all|none|both|neither|no (improvement|change|error)|either)\b', x.lower()) for x in o): last = [x for x in o if re.search(r'^(all|none|both|neither|no |either)', x.lower())]; z = [x for x in o if x not in last]; R.shuffle(z); z += last
    else: z = o[:]; R.shuffle(z)
    return 'Q: ' + re.sub(r'\n\s*\n+', '\n', q['q'].strip()) + '\n' + '\n'.join(f'{"ABCDE"[i]}) {str(x).strip()}' for i, x in enumerate(z)) + f'\nANS: {"ABCDE"[z.index(right)]}\nEXP: {q["m"].strip()}'.replace('\n\n', '\n')
setuse = collections.Counter(); short = collections.Counter(); newc = [0, 0]
def sets(kind, code, k, no):
    P = {'DI': [dict(p=p, qs=q) for p, q in G.DI], 'PZ': [dict(p=p, qs=q) for p, q in G.PZ], 'RC': RCS}[kind]; out = []
    idx = sorted((i for i in range(len(P)) if norm(P[i]['qs'][0]['q'] + P[i]['p'][:80]) not in used[code] and P[i].get('code') != code and all(norm(q['q']) not in used[code] or kind != 'RC' for q in P[i]['qs'])), key=lambda i: (setuse[(kind, i)], i if kind == 'RC' else R.random()))
    for i in idx[:k]:
        setuse[(kind, i)] += 1; used[code].add(norm(P[i]['qs'][0]['q'] + P[i]['p'][:80])); out.append('P: ' + P[i]['p'].replace('\n\n', '\n'))
        for q in P[i]['qs']:
            if kind == 'RC': used[code].add(norm(q['q']))
            out.append(put(q, no))
    if len(idx) < k: raise SystemExit(f'sets short {kind} {code}')
    return out + (['P: -'] if out else [])
sigs = collections.Counter()
sig = lambda q: ' '.join(w for w in re.sub(r'\d[\d,.]*', '#', q['q'].split(': ')[0] if len(q['q'].split(': ')[0]) > 25 else q['q']).split() if w not in G.NAMES)[:70]
def fill(mix, code, n, no, hard=None):
    T = sum(mix.values()); al = {k: n * v / T for k, v in mix.items()}; c = {k: int(v) for k, v in al.items()}
    for k in sorted(al, key=lambda k: c[k] - al[k]):
        if sum(c.values()) == n: break
        c[k] += 1
    out = []
    def take(k, m):
        L = [q for q in BANK[k] if norm(q['q']) not in used[code] and len(q['o']) >= 4]; L.sort(key=lambda q: (min(sigs[sig(q)], 3), cnt[norm(q['q'])], not q.get('new'), R.random())); r = []
        loc = collections.Counter()
        for q in L:
            if len(r) == m: break
            z = norm(q['q'])
            if z in used[code] or (loc[sig(q)] >= 1 and len({sig(x) for x in L}) > 2 * m): continue
            t = put(q, no)
            if not t: continue
            used[code].add(z); cnt[z] += 1; sigs[sig(q)] += 1; loc[sig(q)] += 1; newc[0 if q.get('new') else 1] += 1; r.append(t)
        return r
    for k, m in c.items():
        r = take(k, m); out += r
        if len(r) < m: short[k] += m - len(r)
    ks = sorted(mix, key=lambda k: -len(BANK[k])); i = 0
    while len(out) < n and i < 300: out += take(ks[i % len(ks)], 1); i += 1
    if len(out) < n: raise SystemExit(f'short {code} {len(out)}/{n} {ks[:3]}')
    R.shuffle(out); return out
def section(kind, code, n, no):
    if kind == 'QA_BANK': d = 2 if n >= 30 else 1; return fill(MIX[kind], code, n - 5 * d, no) + sets('DI', code, d, no)
    if kind == 'QA_MAIN': return fill(MIX['QA_BANK'], code, n - 20, no) + sets('DI', code, 4, no)
    if kind == 'QA_SSC5': return fill(MIX['QA_SSC'], code, n - 5, no) + sets('DI', code, 1, no)
    if kind == 'RS_BANK': d = 4 if n >= 35 else 3; return fill(MIX[kind], code, n - 5 * d, no) + sets('PZ', code, d, no)
    if kind in ('EN_SSC', 'EN_BANK'): d = 0 if n < 20 else 1 if n <= 35 else 2 if n < 60 else 4; return fill(MIX[kind], code, n - 5 * d, no) + sets('RC', code, d, no)
    if kind == 'GEN': return [x for a, b in [('GA_SSC', 15), ('QA_EASY', 17), ('RS_SSC', 18)] for x in fill(MIX[a], code, b, no)]
    if kind == 'ALPA': return [x for a, b in [('QA_RRB', 25), ('RS_SSC', 25), ('ENGG', 0)] if b for x in fill(MIX[a], code, b, no)]
    if kind == 'ENGG40': return fill(MIX['ENGG'], code, 14, no) + fill(MIX['SCI'], code, 26, no)
    if kind == 'RAGA': return fill(MIX['RS_SSC'], code, 12, no) + fill(MIX['GA_SSC'], code, 18, no)
    return fill(MIX[kind], code, n, no)
t13, q4 = 1 / 3, .25
S = []   # code, slug, title, minutes, sectional, sections, first number, how many, setting, options
def P(code, slug, title, mins, sec, first, k, setting, no=4, sectional=False, marking=None): S.append(locals().copy())
P('CGL', 'ssc-cgl-tier-1-model-paper', 'SSC CGL Tier 1 Model Paper', 60, [('General Intelligence and Reasoning', 'RS_SSC', 25, 2, .5, 15), ('General Awareness', 'GA_SSC', 25, 2, .5, 15), ('Quantitative Aptitude', 'QA_SSC5', 25, 2, .5, 15), ('English Comprehension', 'EN_SSC', 25, 2, .5, 15)], 2, 3, '100 questions for 200 marks in 60 minutes, 25 in each section, with 0.50 deducted for a wrong answer.', sectional=True)
P('CGL', 'ssc-cgl-tier-2-paper-1-model-paper', 'SSC CGL Tier 2 Paper I Model Paper', 135, [('Mathematical Abilities', 'QA_SSC5', 30, 3, 1, 30), ('Reasoning and General Intelligence', 'RS_SSC', 30, 3, 1, 30), ('English Language and Comprehension', 'EN_SSC', 45, 3, 1, 40), ('General Awareness', 'GA_SSC', 25, 3, 1, 20), ('Computer Proficiency', 'COMP', 20, 3, .5, 15)], 1, 2, '150 questions for 450 marks: Mathematical Abilities (30), Reasoning (30), English (45), General Awareness (25) and Computer Proficiency (20, qualifying). Each correct answer carries 3 marks. The data entry test is not part of this paper.', sectional=True)
P('CHSL', 'ssc-chsl-tier-1-model-paper', 'SSC CHSL Tier 1 Model Paper', 60, [('English Language', 'EN_SSC', 25, 2, .5, 15), ('General Intelligence', 'RS_SSC', 25, 2, .5, 15), ('Quantitative Aptitude', 'QA_SSC5', 25, 2, .5, 15), ('General Awareness', 'GA_SSC', 25, 2, .5, 15)], 2, 3, '100 questions for 200 marks in 60 minutes, 25 in each section, with 0.50 deducted for a wrong answer.', sectional=True)
P('CHSL', 'ssc-chsl-tier-2-model-paper', 'SSC CHSL Tier 2 Model Paper', 135, [('Mathematical Abilities', 'QA_SSC5', 30, 3, 1, 30), ('Reasoning and General Intelligence', 'RS_SSC', 30, 3, 1, 30), ('English Language and Comprehension', 'EN_SSC', 40, 3, 1, 40), ('General Awareness', 'GA_SSC', 20, 3, 1, 20), ('Computer Knowledge', 'COMP', 15, 3, 1, 15)], 1, 1, '135 questions for 405 marks: Mathematical Abilities (30), Reasoning (30), English (40), General Awareness (20) and Computer Knowledge (15, qualifying). Each correct answer carries 3 marks and 1 mark is deducted for a wrong one. The skill or typing test is separate.', sectional=True)
P('MTS', 'ssc-mts-model-paper', 'SSC MTS and Havaldar Model Paper', 90, [('Numerical and Mathematical Ability', 'QA_EASY', 20, 3, 0, None), ('Reasoning Ability and Problem Solving', 'RS_SSC', 20, 3, 0, None), ('General Awareness', 'GA_SSC', 25, 3, 1, None), ('English Language and Comprehension', 'EN_SSC', 25, 3, 1, None)], 2, 4, '90 questions for 270 marks. Session I (Numerical Ability and Reasoning) has no negative marking. In Session II (General Awareness and English) 1 mark is deducted for a wrong answer. Here you get 90 minutes for both sessions together.', marking='+3 for a correct answer. No negative marking in Session I; in Session II 1 mark is deducted for each wrong answer. 0 for a question left unanswered.')
P('GD', 'ssc-gd-constable-model-paper', 'SSC GD Constable CBT Model Paper', 60, [('Part A: General Intelligence and Reasoning', 'RS_SSC', 20, 2, .25, None), ('Part B: General Knowledge and General Awareness', 'GA_SSC', 20, 2, .25, None), ('Part C: Elementary Mathematics', 'QA_EASY', 20, 2, .25, None), ('Part D: English', 'EN_SSC', 20, 2, .25, None)], 2, 3, '80 questions for 160 marks in 60 minutes, 20 in each part, with 0.25 deducted for a wrong answer.')
P('CPO', 'ssc-cpo-paper-1-model-paper', 'SSC CPO Paper 1 Model Paper', 60, [('General Intelligence and Reasoning', 'RS_SSC', 25, 1, .25, 15), ('General Knowledge and General Awareness', 'GA_SSC', 25, 1, .25, 15), ('Quantitative Aptitude', 'QA_SSC', 25, 1, .25, 15), ('English Comprehension', 'EN_SSC', 25, 1, .25, 15)], 1, 2, '100 questions for 100 marks in 60 minutes, 15 minutes for each section, with 0.25 deducted for a wrong answer.', sectional=True)
P('CPO', 'ssc-cpo-paper-2-model-paper', 'SSC CPO Paper 2 Model Paper', 160, [('Reasoning', 'RS_SSC', 20, 2, .5, None), ('General Knowledge and Awareness', 'GA_SSC', 20, 2, .5, None), ('Quantitative Aptitude', 'QA_SSC', 20, 2, .5, None), ('English Comprehension', 'EN_SSC', 100, 2, .5, None)], 1, 1, '160 questions for 320 marks, 100 of them in English, with 0.50 deducted for a wrong answer. The real paper has a timer for each section; here you get 160 minutes for the whole paper, one minute a question.')
P('DPC', 'delhi-police-constable-model-paper', 'Delhi Police Constable Model Paper', 90, [('General Knowledge and Current Affairs', 'GA_SSC', 50, 1, .25, None), ('Reasoning', 'RS_SSC', 25, 1, .25, None), ('Numerical Ability', 'QA_EASY', 15, 1, .25, None), ('Computer Fundamentals', 'COMP', 10, 1, .25, None)], 1, 3, '100 questions for 100 marks in 90 minutes, with 0.25 deducted for a wrong answer.')
P('SELPOST', 'ssc-selection-post-model-paper', 'SSC Selection Post Model Paper', 60, [('General Intelligence', 'RS_SSC', 25, 2, .5, None), ('General Awareness', 'GA_SSC', 25, 2, .5, None), ('Quantitative Aptitude', 'QA_SSC', 25, 2, .5, None), ('English Language', 'EN_SSC', 25, 2, .5, None)], 1, 1, '100 questions for 200 marks in 60 minutes, with 0.50 deducted for a wrong answer.')
P('NTPC', 'rrb-ntpc-graduate-cbt-1-model-paper', 'RRB NTPC CBT 1 Model Paper', 90, [('General Awareness', 'GA_RRB', 40, 1, t13, None), ('Mathematics', 'QA_RRB', 30, 1, t13, None), ('General Intelligence and Reasoning', 'RS_SSC', 30, 1, t13, None)], 2, 2, '100 questions in 90 minutes, one mark each, with one-third of a mark deducted for a wrong answer.')
P('NTPC', 'rrb-ntpc-cbt-2-model-paper', 'RRB NTPC CBT 2 Model Paper', 90, [('General Awareness', 'GA_RRB', 50, 1, t13, None), ('Mathematics', 'QA_RRB', 35, 1, t13, None), ('General Intelligence and Reasoning', 'RS_SSC', 35, 1, t13, None)], 1, 2, '120 questions in 90 minutes, one mark each, with one-third of a mark deducted for a wrong answer.')
P('GRPD', 'rrb-group-d-cbt-model-paper', 'RRB Group D CBT Model Paper', 90, [('Mathematics', 'QA_RRB', 25, 1, t13, None), ('General Intelligence and Reasoning', 'RS_SSC', 30, 1, t13, None), ('General Science', 'SCI', 25, 1, t13, None), ('General Awareness and Current Affairs', 'GA_LITE', 20, 1, t13, None)], 2, 4, '100 questions in 90 minutes, one mark each, with one-third of a mark deducted for a wrong answer.')
P('ALP', 'rrb-alp-cbt-1-model-paper', 'RRB ALP CBT 1 Model Paper', 60, [('Mathematics', 'QA_RRB', 20, 1, t13, None), ('Mental Ability', 'RS_SSC', 25, 1, t13, None), ('General Science', 'SCI', 20, 1, t13, None), ('General Awareness', 'GA_LITE', 10, 1, t13, None)], 1, 2, '75 questions in 60 minutes, one mark each, with one-third of a mark deducted for a wrong answer.')
P('ALP', 'rrb-alp-cbt-2-part-a-model-paper', 'RRB ALP CBT 2 Part A Model Paper', 90, [('Mathematics', 'QA_RRB', 35, 1, t13, None), ('General Intelligence and Reasoning', 'RS_SSC', 25, 1, t13, None), ('Basic Science and Engineering', 'ENGG40', 40, 1, t13, None)], 1, 2, '100 questions in 90 minutes, one mark each, with one-third of a mark deducted for a wrong answer. Part B is on your own trade and is not included.')
P('TECH', 'rrb-technician-model-paper', 'RRB Technician Grade III Model Paper', 90, [('Mathematics', 'QA_RRB', 25, 1, t13, None), ('General Intelligence and Reasoning', 'RS_SSC', 25, 1, t13, None), ('General Science', 'SCI', 40, 1, t13, None), ('General Awareness', 'GA_LITE', 10, 1, t13, None)], 1, 2, '100 questions in 90 minutes, one mark each, with one-third of a mark deducted for a wrong answer.')
P('RRBJE', 'rrb-je-cbt-1-model-paper', 'RRB JE CBT 1 Model Paper', 90, [('Mathematics', 'QA_RRB', 30, 1, t13, None), ('General Intelligence and Reasoning', 'RS_SSC', 25, 1, t13, None), ('General Awareness', 'GA_LITE', 15, 1, t13, None), ('General Science', 'SCI', 30, 1, t13, None)], 1, 2, '100 questions in 90 minutes, one mark each, with one-third of a mark deducted for a wrong answer.')
BM = 'a quarter of a question\'s marks is deducted for a wrong answer.'
P('IBPSPO', 'ibps-po-prelims-model-paper', 'IBPS PO Prelims Model Paper', 60, [('English Language', 'EN_BANK', 30, 1, q4, 20), ('Quantitative Aptitude', 'QA_BANK', 35, 30 / 35, 7.5 / 35, 20), ('Reasoning Ability', 'RS_BANK', 35, 40 / 35, 10 / 35, 20)], 2, 3, '100 questions for 100 marks in 60 minutes, 20 minutes for each section; ' + BM, 5, True, 'English: +1 for a correct answer, −0.25 for a wrong one. Quantitative Aptitude: 30 marks over 35 questions (+0.86, −0.21). Reasoning: 40 marks over 35 questions (+1.14, −0.29). 0 for a question left unanswered.')
P('IBPSCL', 'ibps-clerk-prelims-model-paper', 'IBPS Clerk Prelims Model Paper', 60, [('English Language', 'EN_BANK', 30, 1, q4, 20), ('Numerical Ability', 'QA_BANK', 35, 1, q4, 20), ('Reasoning Ability', 'RS_BANK', 35, 1, q4, 20)], 2, 3, '100 questions for 100 marks in 60 minutes, 20 minutes for each section; ' + BM, 5, True)
P('SBIPO', 'sbi-po-prelims-model-paper', 'SBI PO Prelims Model Paper', 60, [('English Language', 'EN_BANK', 40, 1, q4, 20), ('Quantitative Aptitude', 'QA_BANK', 30, 1, q4, 20), ('Reasoning Ability', 'RS_BANK', 30, 1, q4, 20)], 2, 3, '100 questions for 100 marks in 60 minutes, 20 minutes for each section; ' + BM, 5, True)
P('SBICL', 'sbi-clerk-prelims-model-paper', 'SBI Clerk Prelims Model Paper', 60, [('English Language', 'EN_BANK', 30, 1, q4, 20), ('Numerical Ability', 'QA_BANK', 35, 1, q4, 20), ('Reasoning Ability', 'RS_BANK', 35, 1, q4, 20)], 2, 3, '100 questions for 100 marks in 60 minutes, 20 minutes for each section; ' + BM, 5, True)
P('IBPSRRB', 'ibps-rrb-prelims-model-paper', 'IBPS RRB Prelims Model Paper', 45, [('Reasoning', 'RS_BANK', 40, 1, q4, None), ('Numerical Ability', 'QA_BANK', 40, 1, q4, None)], 1, 3, '80 questions for 80 marks in 45 minutes; ' + BM, 5)
P('RBIA', 'rbi-assistant-prelims-model-paper', 'RBI Assistant Prelims Model Paper', 60, [('English Language', 'EN_BANK', 30, 1, q4, 20), ('Numerical Ability', 'QA_BANK', 35, 1, q4, 20), ('Reasoning Ability', 'RS_BANK', 35, 1, q4, 20)], 1, 1, '100 questions for 100 marks in 60 minutes, 20 minutes for each section; ' + BM, 5, True)
P('AGNI', 'army-agniveer-gd-model-paper', 'Army Agniveer GD Model Paper', 60, [('General Knowledge and General Science', 'GA_AGNI', 30, 2, .5, None), ('Mathematics', 'QA_EASY', 15, 2, .5, None), ('Logical Reasoning', 'RS_SSC', 5, 2, .5, None)], 1, 3, '50 questions for 100 marks in 60 minutes, with 0.5 deducted for a wrong answer.')
P('IAF', 'air-force-agniveer-science-model-paper', 'Air Force Agniveer (Science) Model Paper', 60, [('English', 'EN_SSC', 20, 1, q4, None), ('Physics', 'PHY_IAF', 25, 1, q4, None), ('Mathematics', 'MATH', 25, 1, q4, None)], 1, 2, '70 questions in 60 minutes, one mark each, with 0.25 deducted for a wrong answer.')
P('IAF', 'air-force-agniveer-other-than-science-model-paper', 'Air Force Agniveer (Other than Science) Model Paper', 45, [('English', 'EN_SSC', 20, 1, q4, None), ('Reasoning and General Awareness', 'RAGA', 30, 1, q4, None)], 1, 2, '50 questions in 45 minutes, one mark each, with 0.25 deducted for a wrong answer.')
P('UPPC', 'up-police-constable-model-paper', 'UP Police Constable Model Paper', 120, [('General Knowledge', 'GA_UP', 38, 2, 0, None), ('General Hindi', 'HI', 37, 2, 0, None), ('Numerical Ability', 'QA_EASY', 38, 2, 0, None), ('Mental Aptitude and Reasoning', 'RS_SSC', 37, 2, 0, None)], 1, 3, '150 questions for 300 marks in 2 hours, 2 marks for each correct answer. Follow the admit card and the notice for the rule on negative marking.', marking='+2 for a correct answer. Follow the current notice for negative marking; none is applied here.')
P('UPPET', 'upsssc-pet-model-paper', 'UPSSSC PET Model Paper', 120, [('General Studies and Current Affairs', 'GA_UP', 60, 1, q4, None), ('Numerical Ability', 'QA_EASY', 10, 1, q4, None), ('Reasoning', 'RS_SSC', 10, 1, q4, None), ('General Hindi', 'HI', 10, 1, q4, None), ('General English', 'EN_SSC', 10, 1, q4, None)], 1, 2, '100 questions for 100 marks in 2 hours, with a quarter mark deducted for a wrong answer.')
P('MPPC', 'mp-police-constable-model-paper', 'MP Police Constable Model Paper', 120, [('General Knowledge', 'GA_MP', 20, 1, 0, None), ('Reasoning', 'RS_SSC', 20, 1, 0, None), ('Intellectual and Mental Ability', 'RS_SSC', 30, 1, 0, None), ('Science', 'SCI', 15, 1, 0, None), ('Simple Arithmetic', 'QA_EASY', 15, 1, 0, None)], 1, 1, '100 questions for 100 marks in 2 hours, with no negative marking.')
CU = '50 compulsory questions for 250 marks in 60 minutes, +5 for a correct answer and −1 for a wrong one, as in CUET UG 2026. NTA had not published the CUET UG 2027 bulletin when this paper was written, so check it for changes.'
P('CUET', 'cuet-ug-general-test-model-paper', 'CUET UG General Test Model Paper', 60, [('General Aptitude Test', 'GEN', 50, 5, 1, None)], 1, 4, CU)
P('CUET', 'cuet-ug-english-model-paper', 'CUET UG English Model Paper', 60, [('English', 'EN_SSC', 50, 5, 1, None)], 1, 2, CU)
P('CUET', 'cuet-ug-physics-model-paper', 'CUET UG Physics Model Paper', 60, [('Physics', 'PHY12', 50, 5, 1, None)], 1, 1, CU)
P('CUET', 'cuet-ug-chemistry-model-paper', 'CUET UG Chemistry Model Paper', 60, [('Chemistry', 'CHE12', 50, 5, 1, None)], 1, 1, CU)
P('CUET', 'cuet-ug-biology-model-paper', 'CUET UG Biology Model Paper', 60, [('Biology', 'BIO12', 50, 5, 1, None)], 1, 1, CU)
P('CUET', 'cuet-ug-mathematics-model-paper', 'CUET UG Mathematics Model Paper', 60, [('Mathematics', 'MATH12', 50, 5, 1, None)], 1, 2, CU)
if __name__ == '__main__':
    print('bank', {k: len(v) for k, v in BANK.items() if k[0] in ('State GK', 'Computer', 'General Hindi', 'Biology12') or k[0] in ('Physics', 'Chemistry', 'Biology')}, 'RC', len(RCS), 'math', dict(mt))
    reg, tot = [], 0
    if len(sys.argv) > 1: raise SystemExit
    for p in S:
        for j in range(p['k']):
            nn = p['first'] + j; secs = []; sigs.clear(); slug = f'{p["slug"]}-{nn}'; no = p['no']
            for i, (name, kind, n, mk, ng, mi) in enumerate(p['sec']):
                b = section(kind, p['code'], n, no); fn = 'r3_' + re.sub(r'\W', '_', slug) + f'_{i}'
                assert sum(x.startswith('Q:') for x in b) == n, (slug, name, sum(x.startswith('Q:') for x in b), n)
                open(os.path.join(MK, fn + '.txt'), 'w').write(f'# {p["title"]} {nn}: {name} ({n})\n\n' + '\n\n'.join(b) + '\n'); tot += n
                secs.append([name, fn, mk, ng, mi])
            year = '2026 Pattern'
            reg.append(dict(slug=slug, code=p['code'], title=f'{p["title"]} {nn} ({year})', mins=p['mins'], sectional=p['sectional'], marking=p['marking'], setting=p['setting'], sections=secs))
    json.dump(reg, open(os.path.join(MK, 'r3_models.json'), 'w'), ensure_ascii=False, indent=0)
    print(len(reg), 'papers', tot, 'questions; new/bank', newc, 'topic shortfalls', dict(short)); print(collections.Counter(cnt.values()), setuse.most_common(3))
