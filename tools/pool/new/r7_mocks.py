"""Round 7: subject and CSAT practice sets that several exams share ('also' = other exams whose pages list the set). Writes tools/mocks/r7_*.txt and r7_models.json. Run after r4_share.py and r5_mocks.py."""
import sys, os
__file__ = os.path.abspath(__file__); H7 = os.path.dirname(__file__); sys.path.insert(0, H7)
s_ = open(os.path.join(H7, 'r5_mocks.py')).read()
s_ = s_[:s_.index("taken = coll")].replace("for f in glob.glob(os.path.join(_MK, 'r5_*')): os.remove(f)", "for f in glob.glob(os.path.join(_MK, 'r7_*')): os.remove(f)"); exec(s_)
import r7_cuet as CT, r7_lang as L, r7_new as NN, r7_nurse as NU
S10 = json.load(open(os.path.join(_T, 'school', 'p10', 'bank.json')))
taken = collections.defaultdict(set); reg = []; short = {}
def draw(P_, n, key):
    by = collections.defaultdict(list)
    for q in P_:
        if norm(q['q']) not in taken[key]: by[q['t']].append(q)
    for v in by.values(): R.shuffle(v)
    ks = sorted(by, key=lambda k: -len(by[k])); out = []
    while len(out) < n and any(by.values()):
        for k in ks:
            if by[k] and len(out) < n:
                q = by[k].pop(); z = norm(q['q']); t = put(q, 4)
                if t and z not in taken[key]: taken[key].add(z); out.append(t)
    R.shuffle(out); return out
def P(code, also, slug, title, mins, secs, setting, key, num, mk=1, ng=0):
    """secs: [(name, pool or ready list of blocks, n)]"""
    out = []
    for i, (nm, pl, n) in enumerate(secs):
        b = pl if pl and isinstance(pl[0], str) else draw(pl, n, key)
        if len([x for x in b if 'Q: ' in x]) < n: short[f'{slug}-{num}:{nm}'] = f'{len(b)}/{n}'; return
        fn = 'r7_' + re.sub(r'\W', '_', f'{slug}-{num}') + f'_{i}'; out.append((nm, fn, b, n))
    for nm, fn, b, n in out: open(os.path.join(MK, fn + '.txt'), 'w').write(f'# {title} {num}: {nm} ({n})\n\n' + '\n\n'.join(b) + '\n')
    reg.append(dict(slug=f'{slug}-{num}', code=code, also=also, title=f'{title} {num}', mins=mins, sectional=False, marking=None, setting=setting, sections=[[nm, fn, mk[i] if isinstance(mk, list) else mk, ng[i] if isinstance(ng, list) else ng, None] for i, (nm, fn, b, n) in enumerate(out)]))
def cap(L_, k): return [dict(q, t=k + q['t']) for q in L_]
SEN = lambda *ks: [q for k in ks for q in cap(bank(SE[k]), k)]
POOL['political-science'] += rows(CT.POL2); POOL['geography'] += rows(CT.GEO2)
# ---- CUET UG
CU7 = '50 compulsory questions for 250 marks in 60 minutes, +5 for a correct answer and −1 for a wrong one, as in CUET UG 2026. NTA had not published the CUET UG 2027 bulletin when this paper was written, so check it for changes. '
for nm, sl, L_, a, b_, nt in (('Political Science', 'political-science', rows(N.POL + '\n' + CT.POL2), 2, 3, 'The questions follow the topics of the Class 12 NCERT books.'), ('Geography', 'geography', rows(N.GEO + '\n' + CT.GEO2), 2, 3, 'The questions follow the topics of the Class 12 NCERT books.'), ('History', 'history', POOL['history'], 2, 3, 'The questions cover the history of India from the Harappans to the Constitution. A few go beyond the Class 12 NCERT books.'), ('Psychology', 'psychology', rows(CT.PSY), 1, 2, 'The questions follow the topics of the Class 12 NCERT book.'), ('Sociology', 'sociology', rows(CT.SOC), 1, 2, 'The questions follow the topics of the Class 12 NCERT books.')):
    if a == 2:
        for f in glob.glob(os.path.join(MK, f'r5_cuet_ug_{sl.replace("-", "_")}_*.txt')): taken['cu-' + sl] |= {norm(q['q']) for q in B['_parse_pool'](os.path.basename(f)[:-4])[0]}
    for j in range(a, b_ + 1): P('CUET', [], f'cuet-ug-{sl}-model-paper', f'CUET UG {nm} Model Paper', 60, [(nm, L_, 50)], CU7 + nt, 'cu-' + sl, j, 5, 1)
# ---- TGT and other teacher subject papers
ALSO = ['DSSSBT', 'KVSNVS', 'HTET', 'BSTET', 'KTET']
TS = 'It is for subject papers of teacher exams such as UP TGT, DSSSB TGT, KVS and NVS, HTET, Bihar STET and KTET. The number of questions, marks and time differ from exam to exam, so see the pattern on your exam\'s page. '
MB = SEN('11-maths', '12-maths') + [q for q in UQ if q['sj'] in ('Mathematics', 'Quantitative Aptitude') and re.search('Geometry|Trigonometry|Mensuration|Algebra|Statistics|Probability|Coordinate|Quadratic|Sequences|Permutation|Binomial|Matrices|Complex|Limits|Number system', q['t']) and not re.search('school', q['t'])]
SB = SEN('11-physics', '12-physics', '11-chemistry', '12-chemistry', '11-biology', '12-biology') + cap(bank(S10['s'] + S10['ks']), 'x')
SS = cap(POOL['history'], 'h') + cap(POOL['geography'], 'g') + cap(U(GA, '^(Indian polity|Polity|Constitution|Governance)', TX) + rows(N.POL), 'p') + cap(POOL['economics'], 'e')
EB = [q for q in UQ if q['sj'] == 'English' and not re.search('Critical reasoning|Air Force|Verbal aptitude|Inference|jumbles|Ordering|inference|Analogy', q['t'])]
hq = [dict(q=q['q'], o=[q['o'][q['a']]] + [o for i, o in enumerate(q['o']) if i != q['a']], m=q['m'], t=q['t']) for q in B['Q'] if q['s'] == 'General Hindi' and len(q['o']) == 4 and len(set(q['o'])) == 4 and q['t'] not in ('Hindi literature', 'Hindi pedagogy') and not re.search('गद्यांश|काव्यांश|शिक्षण|कविता|पंक्ति', q['q'])]
hq += [dict(q=q['q'], o=[q['o'][q['a']]] + [o for i, o in enumerate(q['o']) if i != q['a']], m=q['m'], t=q['topic']) for q in json.load(open(os.path.join(TOOLS, 'pool', 'questions.json'))) if q['subject'] == 'General Hindi' and q.get('o') and not q.get('passage') and len(q['o']) == 4 and len(set(q['o'])) == 4 and q.get('m') and len(q['q']) < 220 and not re.search('गद्यांश|काव्यांश|शिक्षण|कविता|पंक्ति|कक्षा|बच्च|शिक्षक|भाषा सीख', q['q'])]
sn = set(); HQ = [q for q in hq if not (norm(q['q']) in sn or sn.add(norm(q['q'])))]
def lit(t, k): return [dict(q, t=k + str(i % 5)) for i, q in enumerate(rows(t))]
HP_ = [dict(q=q['q'], o=[q['o'][q['a']]] + [o for i, o in enumerate(q['o']) if i != q['a']], m=q['m'], t='pool') for q in json.load(open(os.path.join(TOOLS, 'pool', 'questions.json'))) if q['subject'] == 'General Hindi' and len(q.get('o') or []) == 4 and len(set(q['o'])) == 4 and q.get('m') and re.search('शिक्षण|भाषा सीख|बहुभाषी|भाषा अर्जन', q['q'])]
print('hindi pool', len(HQ), len(HP_)); HN = 82
EP_ = lit(L.EPED, 'p') + [q for q in UQ if q['t'] in ('English pedagogy', 'Language pedagogy')]
for j in (1, 2, 3):
    P('UPTGT', ALSO, 'tgt-mathematics-practice-set', 'TGT Mathematics Practice Set', 120, [('Mathematics', MB, 100)], TS + 'The 100 questions run from Class 9 to Class 12 level. Degree-level topics are not covered.', 'tgtm', j)
    P('UPTGT', ALSO, 'tgt-science-practice-set', 'TGT Science Practice Set', 120, [('Physics, Chemistry and Biology', SB, 100)], TS + 'The 100 questions cover Physics, Chemistry and Biology of Classes 10 to 12.', 'tgts', j)
    P('UPTGT', ALSO, 'tgt-social-science-practice-set', 'TGT Social Science Practice Set', 120, [('History, Geography, Polity and Economics', SS, 100)], TS + 'The 100 questions cover History, Geography, Polity and Economics.', 'tgtss', j)
    P('UPTGT', ALSO, 'tgt-english-practice-set', 'TGT English Practice Set', 120, [('English language and teaching', EB, 90), ('Teaching of English', EP_, 10)], TS + 'The 100 questions cover grammar, vocabulary and the teaching of English. English literature is not covered.', 'tgte', j)
    P('UPTGT', [a for a in ALSO if a != 'KTET'], 'tgt-hindi-practice-set', 'TGT Hindi Practice Set', 120, [('हिंदी व्याकरण', HQ, HN), ('हिंदी साहित्य', lit(L.HILIT, 'l'), 10), ('हिंदी शिक्षण', lit(L.HIPED, 'p') + HP_, 8)], TS + 'The 100 questions cover Hindi grammar, literature and teaching.', 'tgth', j)
# ---- CSAT
RS_ = [q for q in UQ if q['sj'] == 'Reasoning' and re.search('Coding|Syllogism|Blood|Direction|series|ranking|Analogy|Classification|Clock|operations|conclusion|Venn|Seating|Calendar|Cube', q['t'])]
QA_ = [q for q in UQ if q['sj'] == 'Quantitative Aptitude' and re.search('^(Percentage|Time, speed|Time and work|Number system|HCF|Simplification|Profit|Simple|Average|Ratio|Mensuration|Ages|Partnership|Mixture|Probability)', q['t'])]
rcs = [r for r in RCS if len(r['qs']) >= 4 and len(r['p'].split()) >= 80 and not re.search('poem|rhym|stanza|verse|poet', r['p'] + ' '.join(q['q'] for q in r['qs']), re.I)]; R.shuffle(rcs); rcs.sort(key=lambda r: r['code'] in ('UPPCS', 'MPSCRS', 'MPPSC', 'UPSC'))
def rc(j, k=5):
    b = []
    for r in rcs[(j - 1) * k:j * k]:
        qs = [put(q, 4) for q in r['qs'][:4]]; b.append('P: ' + re.sub(r'\n\s*\n+', '\n', r['p'].strip())); b += [q for q in qs if q]
    return b + ['P: -']
SO = lit(NN.SOFT, 's') + [q for q in UQ if q['t'] in ('Decision making', 'Ethical dilemma')]
CS = 'It is for the qualifying aptitude paper of state services prelims, such as UPPSC Paper II, MPSC Rajyaseva Paper II, MPPSC Paper 2 and UPSC CSAT, and the aptitude papers of Odisha, Punjab, Haryana, Chhattisgarh, Uttarakhand, Himachal Pradesh and Assam. It has 100 questions for 200 marks in 2 hours. Negative marks differ by exam, and this set takes off one-third of the marks for a wrong answer. '
for j in (1, 2, 3): P('UPPCS', ['MPSCRS', 'MPPSC', 'UPSC', 'OCS', 'PPCS', 'HCS', 'CGPSC', 'UKPSC', 'HPAS', 'APSC'], 'csat-practice-set', 'CSAT Practice Set', 120, [('Comprehension', rc(j), 20), ('Interpersonal skills and decision making', SO, 10), ('Reasoning and mental ability', RS_, 40), ('Basic numeracy', QA_, 30)], CS, 'csat', j, 2, .6667)
# ---- KPSC KAS Paper II
own = lambda c, rx=None: [dict(q=q['q'], o=[q['o'][q['a']]] + [o for i, o in enumerate(q['o']) if i != q['a']], m=q['m'], t=q['t']) for q in B['Q'] if c in q['ex'] and len(q['o']) == 4 and len(set(q['o'])) == 4 and (rx is None or re.search(rx, f"{q.get('sec') or ''}|{q['t']}|{q['s']}"))]
SCQ = [q for q in UQ if q['sj'] == GA and re.search('^(Physics|Chemistry|Biology|Environment|Science|Technology|General science)', q['t']) and not re.search(CA, q['q'] + q['m'][:80])]
KG = own('KPSCGP', 'Karnataka')
for j in (1, 2): P('KPSCGP', [], 'kpsc-kas-prelims-paper-2-practice-set', 'KPSC KAS Prelims Paper II Practice Set', 120, [('Karnataka', KG, 35), ('Science, technology, environment and ecology', SCQ, 35), ('General mental ability', RS_ + QA_, 30)], 'It has 100 questions for 200 marks in 2 hours on the Paper II syllabus: Karnataka, science and technology, environment and mental ability. The split between the parts is ours. The Karnataka questions also appear in our KPSC practice questions.', 'kas2', j, 2, .5)
# ---- MPSC Group C mains Paper 1
MQ = lit(L.MR, 'm') + [dict(q=q['q'], o=[q['o'][q['a']]] + [o for i, o in enumerate(q['o']) if i != q['a']], m=q['m'], t='b' + str(i % 5)) for i, q in enumerate(q for q in B['Q'] if q['s'] == 'Marathi' and len(q['o']) == 4 and len(set(q['o'])) == 4)]
for j in (1, 2, 3): P('MPSCC', ['MAHATET'] if j == 1 else [], 'mpsc-group-c-mains-paper-1-practice-set', 'MPSC Group C Mains Paper 1 Practice Set', 60, [('Marathi', MQ, 50), ('English', EB, 50)], 'It has 50 Marathi and 50 English questions for 200 marks in 1 hour. The questions cover grammar and vocabulary; the real paper also has comprehension passages.', 'mpscc1', j, 2, .5)
# ---- ALP trade tests, NORCET mains, JEE Main planning
def tech(c, rx): return own(c, rx)
EL = own('RRBJE', 'Electrical Engineering') + own('SSCJE', 'Electrical Engineering') + [q for q in UQ if re.search('^(Electrical machines|AC fundamentals|Circuit laws|Power systems|Basic concepts|Utilization|Measurements)', q['t'])]
MEQ = own('RRBJE', 'Mechanical Engineering') + own('SSCJE', 'Mechanical Engineering') + [q for q in UQ if re.search('^(Thermal|Strength|Machine design|Theory of machines|Production|Fluid)', q['t'])]
TR = 'It has 75 questions in 60 minutes, as in Part B of CBT-2. Part B is only qualifying (35%) and is set on your trade syllabus. These questions revise the common basics of the {} trades, so study your ITI trade theory book too.'
HARD = re.compile(r'Laplace|eigen|∫|differential equation|transfer function|root locus|Nyquist|unity feedback|Fourier|per unit|\bpu\b|Carnot|Rankine|Brayton|principal stress|analytic|velocity field|duty ratio|dielectric|section modulus|matrix|probability|stress tensor|Mohr|Bode|chopper|inverter|pole pitch|differential|binary|logic gate|octal|counter|Froude|boundary layer|Q=|integral', re.I)
for j in (1, 2, 3):
    P('ALP', [], 'rrb-alp-cbt-2-part-b-electrical-trades-practice-set', 'RRB ALP CBT-2 Part B Electrical Trades Practice Set', 60, [('Trade: Electrical', [q for q in EL if not HARD.search(q['q']) and norm(q['q']) not in used['GATE'] and norm(q['q']) not in used['ESE']], 75)], TR.format('electrician, wireman and other electrical'), 'alpe', j, 1, .3333)
    P('ALP', [], 'rrb-alp-cbt-2-part-b-mechanical-trades-practice-set', 'RRB ALP CBT-2 Part B Mechanical Trades Practice Set', 60, [('Trade: Mechanical', [q for q in MEQ if not HARD.search(q['q']) and norm(q['q']) not in used['GATE'] and norm(q['q']) not in used['ESE']], 75)], TR.format('fitter, machinist, mechanic and other mechanical'), 'alpm', j, 1, .3333)
    P('JEEM', [], 'jee-main-paper-2b-planning-practice-set', 'JEE Main Paper 2B Planning Practice Set', 30, [('Planning', lit(NN.PLAN, 'p'), 25)], 'It has 25 questions for 100 marks: 4 marks for a correct answer and 1 taken off for a wrong one, as in the planning part of Paper 2B (B.Planning).', 'plan', j, 4, 1)
NQ = lit(NU.CASE, 'c') + own('NORCET', 'nursing|Nursing')
P('NORCET', [], 'norcet-mains-practice-set', 'NORCET Mains Practice Set', 180, [('Case-based and clinical nursing', NQ, 160)], 'It has 160 questions in 3 hours on the nursing syllabus, most of them short cases, with one-third of a mark taken off for a wrong answer. Many of them are also in our NORCET practice questions.', 'nor', 1, 1, .3333)
# ---- UGC NET Paper II set 3
NM = {'commerce': 'Commerce', 'economics': 'Economics', 'law': 'Law', 'education': 'Education', 'history': 'History', 'political-science': 'Political Science', 'geography': 'Geography'}
def seen_in(pre):
    z = set()
    for f in glob.glob(os.path.join(MK, pre)): z |= {norm(q['q']) for q in B['_parse_pool'](os.path.basename(f)[:-4])[0]}
    return z
for sl, nm in NM.items():
    taken['net-' + sl] |= seen_in(f'r5_ugc_net_paper_2_{sl.replace("-", "_")}_*.txt')
    P('UGCNET', ['KSET'] if sl not in ('law', 'education') else [], f'ugc-net-paper-2-{sl}-practice-set', f'UGC NET Paper II {nm} Practice Set', 120, [(nm, POOL[sl], 100)], f'100 questions for 200 marks with no negative marking, as in Paper II. In the exam Paper I and Paper II are taken together in 3 hours; this set gives 2 hours to Paper II. The questions revise the basics of {nm}. The real paper goes deeper into theory and has more match-the-list and assertion–reason questions, so use the official past papers too.', 'net-' + sl, 3, 2, 0)
for sl, nm, n in (('physics', 'Physics', 120), ('chemistry', 'Chemistry', 120), ('maths', 'Mathematics', 80)):
    taken['kset-' + sl] |= seen_in(f'r5_kerala_set_paper_2_{sl}_*.txt')
    pl = SEN('12-' + sl, '11-' + sl) + ([q for q in UQ if q['sj'] == {'physics': 'Physics', 'chemistry': 'Chemistry', 'maths': 'Mathematics'}[sl]])
    for j in (2, 3): P('KSET', [], f'kerala-set-paper-2-{sl}-practice-set', f'Kerala SET Paper II {nm} Practice Set', 120, [(nm, pl, n)], f'{n} questions for 120 marks in 2 hours with no negative marking, as in Paper II. The questions are at Class 11 and 12 level, the subject you will teach. The real paper also asks degree and postgraduate topics, so use the LBS syllabus and past papers too.', 'kset-' + sl, j, 120 / n, 0)
# ---- Language papers of teacher exams: passages first, then teaching of the language and grammar
import r8_ml as ML8, r8_sa as SA8, r8_ta as TA8
def psg(p, t):
    b = ['P: ' + p.strip().replace('\n', '<br>')]
    for q in rows(t):
        o = q['o'][:]; R.shuffle(o); b.append('Q: ' + q['q'] + '\n' + '\n'.join(f'{"ABCD"[i]}) {x}' for i, x in enumerate(o)) + '\nANS: ' + 'ABCD'[o.index(q['o'][0])] + '\nEXP: ' + q['m'])
    return b + ['P: -']
ownl = lambda c, rx: [q for q in own(c) if re.search(rx, q['q'])]
MLG = lit(L.ML, 'm') + lit(ML8.LANG, 'n')
TAG = [q for q in own('TNG4') if re.search('[\u0b80-\u0bff]', q['q']) and re.search('[\u0b80-\u0bff]', q['o'][0]) and not re.search('பொது அறிவு|கலைச்சொ|புரிதல்', q['t'])]
print('language pools', len(MLG), len(TAG))
for j in (1, 2, 3):
    P('KTET', [], 'ktet-malayalam-practice-set', 'KTET Malayalam (Language I) Practice Set', 30, [('ഗദ്യഭാഗം', psg(*ML8.PROSE[j - 1]), 5), ('കവിത', psg(*ML8.POEM[j - 1]), 5), ('ഭാഷാബോധനം', lit(ML8.PED, 'p'), 10), ('ഭാഷ, സാഹിത്യം, സംസ്കാരം', MLG, 10)], 'It has 30 questions in four parts of 5, 5, 10 and 10, like the Malayalam section of KTET Category I and II. The passages and poems are our own. The 30 minutes are our choice; in the exam all sections share 2 hours 30 minutes.', 'ktml', j)
    P('KTET', [], 'ktet-tamil-practice-set', 'KTET Tamil (Language I) Practice Set', 30, [('தமிழ் கற்பித்தல்', lit(TA8.PED, 'p'), 10), ('இலக்கணம், சொல்வளம், இலக்கியம்', TAG, 20)], 'It has 30 questions: 10 on the teaching of Tamil and 20 on grammar, vocabulary and literature. The KTET section also has a prose passage and a poem, which are not in this set. The grammar questions also appear in our TNPSC Tamil practice questions.', 'ktta', j)
    P('CTET', ['UPTET', 'REET'], 'tet-sanskrit-practice-set', 'TET Sanskrit Practice Set', 30, [('गद्यांशः', psg(*SA8.PROSE[j - 1]), 5), ('पद्यांशः', psg(*SA8.VERSE[j - 1]), 5), ('व्याकरणं साहित्यं च', lit(SA8.GR, 'g'), 5), ('संस्कृतशिक्षणम्', lit(SA8.PED, 'p'), 15)], 'It has 30 questions: 15 on comprehension and language, and 15 on the teaching of Sanskrit. It is for candidates who choose Sanskrit in CTET, UPTET or REET. The prose passages are our own and the verses are old subhashitas. The 30 minutes are our choice.', 'tetsa', j)
# ---- State power companies
import r8_psu as PU8
JEQ = lambda q: not re.search(r'Laplace|eigen|∫|transfer function|root locus|Nyquist|Bode|matrix|probability|differential eq|integral|velocity field|f\(z\)', q['q'])
LN = lit(PU8.LINE, 'l'); CEQ = [q for q in own('RRBJE', 'Civil') + own('SSCJE', 'Civil') if JEQ(q)]; ELJ = [q for q in EL if JEQ(q)]; MEJ = [q for q in MEQ if JEQ(q)]
ELE = LN + [q for q in EL if not HARD.search(q['q']) and norm(q['q']) not in used['GATE'] and norm(q['q']) not in used['ESE']]
ELA = [q for q in EL if q.get('m') and len(q['m']) > 40] + [q for q in own('GATE', 'Electrical') if not re.search(r'dice|probab|matrix|eigen|differential eq|integral|∫|vector|random|f\(', q['q'], re.I)]
ELA = [q for q in ELA if not re.search(r'dice|probab|random variable|eigen', q['q'], re.I)]
GKP = [q for q in UQ if q['sj'] == GA and re.search('^(Current affairs|Ancient|History|Indian polity|Polity|Indian and world geography|Geography|Economy|Sports|Art and culture|Physics|Chemistry|Biology)', q['t']) and not re.search('Rajasthan|Kerala|Tamil Nadu|Karnataka|Uttar Pradesh|Bihar|KTET|CTET', q['q'])]
GKN = GKP; RJ = own('RVUNL', 'Rajasthan'); EQ = [q for q in UQ if q['sj'] == 'English' and not re.search('Critical reasoning|Air Force|Verbal aptitude|Inference|jumbles|Ordering|inference|Analogy|pedagogy', q['t'])]
print('power pools', dict(LN=len(LN), ELJ=len(ELJ), ELE=len(ELE), ELA=len(ELA), CE=len(CEQ), ME=len(MEJ), GK=len(GKP), RJ=len(RJ), EN=len(EQ)))
G20 = lambda: [('General knowledge', GKP, 6), ('English', EQ, 4), ('Hindi', HQ, 4), ('Reasoning', RS_, 3), ('Quantitative aptitude', QA_, 3)]
CT = 'It has 100 questions for 100 marks in 2 hours, with 0.25 taken off for a wrong answer: 80 on the subject and 20 general, as reported for the 2026 test. The split of the 20 general questions is ours. '
for j in (1, 2, 3):
    P('CSPC', [], 'cg-power-company-je-electrical-model-paper', 'CG Power Company JE Electrical Model Paper', 120, [('Electrical engineering', ELJ, 80)] + G20(), CT, 'cspe', j, 1, .25)
for nm, sl, pl in (('Civil', 'civil', CEQ), ('Mechanical', 'mechanical', MEJ)):
    for j in (1, 2): P('CSPC', [], f'cg-power-company-je-{sl}-model-paper', f'CG Power Company JE {nm} Model Paper', 120, [(f'{nm} engineering', pl, 80)] + G20(), CT, 'csp' + sl, j, 1, .25)
P('CSPC', [], 'cg-power-company-attendant-electrician-model-paper', 'CG Power Company Attendant (Electrician) Model Paper', 120, [('Electrician trade', ELE, 80)] + G20(), CT + 'The trade questions revise the common basics of the electrician trade, so study your ITI trade theory book too. ', 'cspa', 1, 1, .25)
for j in (1, 2, 3):
    P('RVUNL', [], 'rvunl-junior-assistant-pre-exam-model-paper', 'RVUNL Junior Assistant Pre-Exam Model Paper', 60, [('Reasoning and mental ability', RS_, 10), ('Rajasthan general knowledge', RJ, 23), ('India, world and everyday science', GKN, 7), ('Hindi', HQ, 10), ('English', EQ, 10), ('Mathematics', QA_, 10)], 'It has 70 questions for 100 marks in 60 minutes with no negative marking, as reported for the 2026 pre-exam. General knowledge questions carry 2 marks each and the others 1. ', 'rvja', j, [1, 2, 2, 1, 1, 1], 0)
    P('PSPCL', [], 'pspcl-assistant-lineman-part-2-model-paper', 'PSPCL Assistant Lineman Part II Model Paper', 120, [('Electrician and wireman trade', ELE, 50), ('ਪੰਜਾਬੀ', lit(PU8.PUNJ, 'p'), 20), ('General knowledge', GKP, 10), ('Reasoning', RS_, 10), ('Arithmetic', QA_, 10)], 'It has the 100 questions of Part II with no negative marking, as reported for the 2026 test. In the exam Part I (Punjabi, 50 questions) and Part II share 3 hours; we give 2 hours for this part. ', 'psalm', j, 1, 0)
    P('WBSETCL', [], 'wbsetcl-junior-engineer-electrical-model-paper', 'WBSETCL Junior Engineer (Electrical) Model Paper', 90, [('Electrical engineering', ELJ, 60), ('General aptitude: reasoning', RS_, 10), ('General aptitude: arithmetic', QA_, 10), ('English', EQ, 15), ('Bengali', lit(PU8.BENG, 'b'), 5)], 'It has 100 questions for 100 marks in 90 minutes, as reported for the 2026 test. The report does not mention negative marking, so this paper has none; check the notice. ', 'wbje', j, 1, 0)
    P('MSETCL', [], 'mahatransco-assistant-engineer-model-paper', 'MAHATRANSCO Assistant Engineer (Transmission) Model Paper', 120, [('Professional knowledge: electrical', ELA, 50), ('Reasoning', RS_, 40), ('Quantitative aptitude', QA_, 20), ('Marathi', MQ, 20)], 'It has 130 questions for 150 marks in 2 hours, the totals reported for the 2026 notice. Professional knowledge questions carry 2.2 marks and the others half a mark; one-fourth of the marks are cut for a wrong answer. Check the notice for the number of reasoning questions. ', 'msae', j, [2.2, .5, .5, .5], [.55, .125, .125, .125])
# ---- State civil services of ten more states, APPSC Group 1 Paper II, APPSC Group 2 and the CG Data Entry Operator paper
import r9_gk1 as GA9, r9_gk2 as GB9, r9_gk3 as GC9, r9_gk4 as GD9, r9_uk as GE9, r9_tgod as GF9, r9_pbhr as GG9, r9_gjhp as GH9
import r9_ajc as GI9
SG = {'AS': GB9.AS + '\n' + GD9.AS2 + '\n' + GI9.AS3, 'JH': GB9.JH + '\n' + GC9.JH2 + '\n' + GI9.JH3, 'CG': GB9.CG + '\n' + GD9.CG2 + '\n' + GI9.CG3, 'TG': GA9.TG + '\n' + GF9.TG2, 'OD': GA9.OD + '\n' + GF9.OD2, 'PB': GA9.PB + '\n' + GG9.PB2, 'HR': GA9.HR + '\n' + GG9.HR2, 'GJ': GB9.GJ + '\n' + GH9.GJ2, 'UK': GA9.UK + '\n' + GE9.UK2, 'HP': GB9.HP + '\n' + GH9.HP2}
import r9_comp as CP9
CPQ = lit(CP9.DEO, 'dz') + own('CSPC', 'Computer knowledge'); _cs = {norm(q['q']) for q in CPQ}; CPQ += [q for q in UQ if q['sj'] == 'Computer' and len(q['q']) < 260 and norm(q['q']) not in _cs]
for j in (1, 2, 3): P('CSPC', [], 'cg-power-company-data-entry-operator-model-paper', 'CG Power Company Data Entry Operator Model Paper', 120, [('Computer knowledge', CPQ, 80)] + G20(), CT + 'The reports do not give a topic list for the computer part, so ours covers fundamentals, Windows, MS Office, the internet, networking, databases and security. ', 'cspd', j, 1, .25)
STX = r'Rajasthan|Kerala|Tamil Nadu|Karnataka|Uttar Pradesh|Bihar|Telangana|Odisha|Punjab Vidhan|Gujarat Vidhan|Jharkhand|Chhattisgarh|Uttarakhand|Himachal|Assam|Maharashtra|Andhra|West Bengal|Madhya Pradesh|\b20(18|19|20|21|22|23)\b'
GSP = [q for q in GKP if not re.search(STX, q['q'])]; hx = lambda rx: [q for q in GSP if re.search(rx, q['t'])]
HIQ, GEQ, POQ, ECQ, SIQ, CUQ = hx('^(Ancient|History|Art and)'), hx('^(Indian and world geo|Geography)'), hx('^(Indian polity|Polity)'), hx('^Economy'), hx('^(Physics|Chemistry|Biology)'), hx('^Current')
print('psc pools', dict(gs=len(GSP), hist=len(HIQ), geo=len(GEQ), pol=len(POQ), eco=len(ECQ), sci=len(SIQ), cur=len(CUQ), comp=len(CPQ)))
def GSS(n):   # one general studies section: history, geography, polity, economy, science and current affairs in fixed shares
    a = [round(n * x) for x in (.24, .17, .19, .12, .16)]; a.append(n - sum(a)); return list(zip((HIQ, GEQ, POQ, ECQ, SIQ, CUQ), a))
def gsec(n, key): b = [x for pl, k in GSS(n) for x in draw(pl, k, key)]; R.shuffle(b); return b
SP = 'The number of state questions is ours; the notice does not fix it. '
for c, st, tx, k, sl, nm, ns, ng_, mk_, neg_, note in (
    ('OCS', 'Odisha', SG['OD'], 'ocs', 'opsc-ocs-prelims-paper-1-model-paper', 'OPSC OCS Prelims Paper I Model Paper', 25, 75, 2, .6667, 'It has 100 questions for 200 marks in 2 hours, with one-third of the marks of a question cut for a wrong answer. Reports differ on the number of questions in the real paper. '),
    ('PPCS', 'Punjab', SG['PB'], 'ppcs', 'punjab-pcs-prelims-paper-1-model-paper', 'Punjab PCS Prelims Paper I Model Paper', 25, 75, 2, 0, 'It has 100 questions for 200 marks in 2 hours with no negative marking, as reported for the last cycle. '),
    ('HCS', 'Haryana', SG['HR'], 'hcs', 'hpsc-hcs-prelims-paper-1-model-paper', 'HPSC HCS Prelims Paper I Model Paper', 25, 75, 1, .25, 'It has 100 questions for 100 marks in 2 hours, with 0.25 cut for a wrong answer, as reported for 2026. In the real paper you must darken a fifth option, E, when you skip a question. '),
    ('HPAS', 'Himachal Pradesh', SG['HP'], 'hpas', 'hppsc-hpas-prelims-paper-1-model-paper', 'HPPSC HPAS Prelims Paper I Model Paper', 25, 75, 2, .6667, 'It has 100 questions for 200 marks in 2 hours, with one-third of the marks of a question cut for a wrong answer, as reported for 2026. ')):
    for j in (1, 2, 3): P(c, [], sl, nm, 120, [(f'{st}', lit(tx, 's'), ns), ('General studies', gsec(ng_, k), ng_)], note + SP, k, j, mk_, neg_)
for j in (1, 2, 3):
    P('TGG1', [], 'tgpsc-group-1-prelims-model-paper', 'TGPSC Group 1 Prelims Model Paper', 150, [('Telangana', lit(SG['TG'], 's'), 25), ('General studies', gsec(85, 'tgg'), 85), ('Mental ability', RS_ + QA_, 40)], 'It has 150 questions for 150 marks in 2 hours 30 minutes with no negative marking, as most reports give for the last cycle. ' + SP, 'tgg', j)
    P('UKPSC', [], 'ukpsc-lower-pcs-prelims-model-paper', 'UKPSC Lower PCS Prelims Model Paper', 120, [('Uttarakhand', lit(SG['UK'], 's'), 25), ('General studies', gsec(75, 'uk'), 75), ('General aptitude', RS_ + QA_, 50)], 'It has 150 questions for 150 marks in 2 hours, with one-fourth cut for a wrong answer, as reported from the 2026 notice: 100 on general studies and 50 on general aptitude. ' + SP, 'uk', j, 1, .25)
    P('JPSC', [], 'jpsc-prelims-paper-1-model-paper', 'JPSC Prelims Paper I Model Paper', 120, [('History of India', HIQ, 20), ('Geography', GEQ, 15), ('Polity', POQ, 15), ('Economy', ECQ, 10), ('Science and technology', SIQ, 20), ('Jharkhand', lit(SG['JH'], 's'), 10), ('Current events', CUQ, 10)], 'It has 100 questions for 200 marks in 2 hours with no negative marking, split by subject as reported for the 2026 exam. ', 'jp1', j, 2)
    P('APG1', [], 'appsc-group-1-prelims-paper-2-practice-set', 'APPSC Group 1 Prelims Paper II Practice Set', 120, [('General mental ability', RS_ + QA_, 60), ('Science and technology', SCQ, 30), ('Current events', CUQ, 30)], 'It has 120 questions for 120 marks in 2 hours, with one-third of a mark cut for a wrong answer. The split between the three parts is ours. ', 'apg1b', j, 1, .3333)
for c, also_, st, sl, k in (('UKPSC', [], 'Uttarakhand', 'uttarakhand', 'UK'), ('TGG1', [], 'Telangana', 'telangana', 'TG'), ('OCS', [], 'Odisha', 'odisha', 'OD'), ('PPCS', ['PSPCL'], 'Punjab', 'punjab', 'PB'), ('HCS', ['HTET'], 'Haryana', 'haryana', 'HR'), ('GPSC', [], 'Gujarat', 'gujarat', 'GJ'), ('HPAS', [], 'Himachal Pradesh', 'himachal-pradesh', 'HP'), ('APSC', [], 'Assam', 'assam', 'AS'), ('CGPSC', ['CSPC'], 'Chhattisgarh', 'chhattisgarh', 'CG')):
    for j in (1, 2): P(c, also_, f'{sl}-gk-practice-set', f'{st} GK Practice Set', 60, [(f'{st} general knowledge', lit(SG[k], 's'), 100)], f'It has 100 questions on the history, geography, polity, economy and culture of {st}, in 60 minutes with no negative marking. It is topic practice for the state part of the exam, not a full paper. Sets 1 and 2 have different questions; some are also in our model papers. ', 'gkset' + k, j)
import r9_old1 as GJ1, r9_old2 as GJ2_, r9_old3 as GJ3
def olds(c, st, txt):
    new = lit(txt, 's'); seen = {q['q'] for q in new}
    return new + [q for q in own(c) if (st in q['q'] or st in q['t']) and q['q'] not in seen and len(q['q']) < 220 and not re.search('Consider the|passage|current affairs', q['q'] + q['t'])]
for c, also_, st, sl, k, txt in (('MPPSC', ['MPPC'], 'Madhya Pradesh', 'madhya-pradesh', 'MP', GJ1.MP), ('BPSC', [], 'Bihar', 'bihar', 'BR', GJ1.BR), ('APG1', ['APG2'], 'Andhra Pradesh', 'andhra-pradesh', 'AP', GJ1.AP), ('UPPCS', ['UPPC', 'UPAUD', 'UPTET'], 'Uttar Pradesh', 'uttar-pradesh', 'UP', GJ2_.UP), ('RAS', ['RJCET'], 'Rajasthan', 'rajasthan', 'RJ', GJ2_.RJ), ('MPSCRS', ['MPSCC'], 'Maharashtra', 'maharashtra', 'MH', GJ2_.MH), ('TNG1', ['TNG4'], 'Tamil Nadu', 'tamil-nadu', 'TN', GJ3.TN), ('KAS', ['KLDC', 'KLDEG'], 'Kerala', 'kerala', 'KL', GJ3.KL), ('KPSCGP', [], 'Karnataka', 'karnataka', 'KA', GJ3.KA), ('WBCS', [], 'West Bengal', 'west-bengal', 'WB', GJ3.WB)):
    pool_ = olds(c, st, txt); print(st, 'GK pool', len(pool_))
    for j in (1, 2): P(c, also_, f'{sl}-gk-practice-set', f'{st} GK Practice Set', 60, [(f'{st} general knowledge', pool_, 100)], f'It has 100 questions on the history, geography, polity, economy and culture of {st}, in 60 minutes with no negative marking. It is topic practice for the state part of the exam, not a full paper. Sets 1 and 2 have different questions. ', 'gkset' + k, j)
for j in (1, 2): P('JPSC', [], 'jpsc-prelims-paper-2-jharkhand-model-paper', 'JPSC Prelims Paper II (Jharkhand) Model Paper', 120, [('Jharkhand', lit(SG['JH'], 's'), 100)], 'It has 100 questions on Jharkhand for 200 marks in 2 hours with no negative marking. Papers 1 and 2 have different questions; some are also in our Paper I papers. ', 'jp2', j, 2)
for j in (1, 2):
    P('GPSC', [], 'gpsc-class-1-2-prelims-model-paper', 'GPSC Class 1-2 Prelims Model Paper', 180, [('Gujarat', lit(SG['GJ'], 's'), 40), ('General studies', gsec(110, 'gp'), 110), ('Reasoning and quantitative aptitude', RS_ + QA_, 50)], 'It has 200 questions for 200 marks in 3 hours. The number of questions and the penalty of 0.3 are worked out from the marking scheme in a report, so check the notice. The split between topics is ours. ', 'gp', j, 1, .3)
    P('APG2', [], 'appsc-group-2-screening-test-model-paper', 'APPSC Group 2 Screening Test Model Paper', 150, [('Indian history', HIQ, 30), ('Geography', GEQ, 30), ('Indian society', lit(GC9.SOC, 's'), 30), ('Current affairs', CUQ, 30), ('Mental ability', RS_ + QA_, 30)], 'It has 150 questions for 150 marks in 150 minutes, with one-third of a mark cut for a wrong answer, as reported from Notification 37/2026. ', 'ag2', j, 1, .3333)
for j in (1, 2, 3):
    P('CGPSC', [], 'cgpsc-prelims-paper-1-model-paper', 'CGPSC Prelims Paper I Model Paper', 120, [('General studies', gsec(50, 'cg'), 50), ('Chhattisgarh', lit(SG['CG'], 's'), 50)], 'It has 100 questions for 200 marks in 2 hours, with one-third of the marks of a question cut for a wrong answer, as reported. Half the questions are on India and half on Chhattisgarh; that split is ours. ', 'cg', j, 2, .6667)
    P('APSC', [], 'apsc-cce-prelims-paper-1-model-paper', 'APSC CCE Prelims Paper I Model Paper', 120, [('Assam', lit(SG['AS'], 's'), 33), ('General studies', gsec(67, 'as'), 67)], 'It has 100 questions for 200 marks in 2 hours, with 0.25 marks cut for a wrong answer, as most reports say. About a third of the questions are on Assam, as reported for recent papers. ', 'as', j, 2, .25)
import r9_mat
for j in (1, 2): P('MAT', [], 'mat-economic-and-business-environment-practice-set', 'MAT Economic and Business Environment Practice Set', 24, [('Economic and Business Environment', lit(r9_mat.EBE, 's'), 30)], 'It has 30 questions, as many as this section of MAT, in 24 minutes, with one-fourth of a mark cut for a wrong answer. In MAT the score of this section is not counted in the percentile. Sets 1 and 2 have different questions. ', 'matebe', j, 1, .25)
# ---- RVUNL Junior Accountant (tests on 13 and 15 January 2027) and CGPSC prelims Paper II
JAC = [q for q in POOL['commerce'] if re.search('ccount|Cost|cost|tax|Tax|GST|Audit|Depreciation|Inventor|Bank reconciliation|Bills of exchange|Incomplete|Final accounts|Forfeit|Reissue|Reconciliation|Labour turnover|Pricing of issues|Margin of safety|supply|Reverse charge|Residential|Leverage|Cash flow|variance|Stock levels|NPV|Not-for-profit|Capital budgeting|Ratio|Trial', q['t']) and not re.search('Core Banking|Government accounting', q['t'])]
print('junior accountant pool', len(JAC))
RJ2 = olds('RAS', 'Rajasthan', GJ2_.RJ) + RJ
for j in (1, 2, 3):
    P('RVUNL', [], 'rvunl-junior-accountant-model-paper', 'RVUNL Junior Accountant Model Paper', 120, [('Part A: accountancy, costing, tax and audit', JAC, 60), ('Part B: reasoning and mental ability', RS_, 6), ('Part B: Rajasthan general knowledge', RJ2, 44), ('Part B: India, world and everyday science', GKN, 12), ('Part B: Hindi', HQ, 6), ('Part B: English', EQ, 6), ('Part B: Mathematics', QA_, 6)],
      'It has 140 questions for 200 marks in 120 minutes, as reported from the scheme of 6 November 2026. Part A has 60 questions of 2 marks and Part B has 80 of 1 mark, and one-fourth of the marks are cut for a wrong answer. In the real test each part has its own 60 minutes and each question has five options; here you get one timer of 120 minutes and four options, so stop Part A after 60 minutes yourself. ', 'rvjac', j, [2, 1, 1, 1, 1, 1, 1], [.5, .25, .25, .25, .25, .25, .25])
for j in (1, 2):
    P('CGPSC', [], 'cgpsc-prelims-paper-2-aptitude-test-model-paper', 'CGPSC Prelims Paper II Aptitude Test Model Paper', 120, [('Interpersonal skills and decision making', SO, 10), ('Reasoning and mental ability', RS_, 40), ('Basic numeracy', QA_, 30), ('हिंदी भाषा', HQ, 20)], 'It has 100 questions for 200 marks in 2 hours, with one-third of the marks of a question cut for a wrong answer, as reported. The split between topics is ours. The real paper also tests Chhattisgarhi, which this paper does not have. ', 'cgp2', j, 2, .6667)
# ---- WBCS mains: the four objective papers
WBQ = olds('WBCS', 'West Bengal', GJ3.WB); ENVQ = [q for q in SCQ if re.search('pollut|ecolog|ecosystem|biodivers|greenhouse|ozone|global warming|climate change|acid rain|food chain|conservation|carbon dioxide|protocol|smog|Ramsar', q['q'], re.I)]; print('env', len(ENVQ))
WM = 'It has 100 questions of 2 marks each, for 200 marks. The paper carries 200 marks in 3 hours; we did not find an official number of questions, so the 100 questions and the 90 minutes are ours. Reports differ on the penalty in the mains; we cut one-fourth of the marks of a question for a wrong answer. '
for j in (1, 2, 3):
    P('WBCS', [], 'wbcs-mains-paper-3-practice-set', 'WBCS Mains Paper III Practice Set', 90, [('Indian history and the national movement', HIQ, 50), ('Geography of India', GEQ, 25), ('West Bengal', WBQ, 25)], WM + 'It covers Indian history, geography and West Bengal.', 'wbm3', j, 2, .5)
    P('WBCS', [], 'wbcs-mains-paper-4-practice-set', 'WBCS Mains Paper IV Practice Set', 90, [('Science and technology', SIQ, 55), ('Environment', ENVQ, 10), ('General knowledge and current affairs', CUQ, 35)], WM + 'It covers science and technology, environment, general knowledge and current affairs.', 'wbm4', j, 2, .5)
    P('WBCS', [], 'wbcs-mains-paper-5-practice-set', 'WBCS Mains Paper V Practice Set', 90, [('Constitution of India', POQ, 50), ('Indian economy and the RBI', ECQ, 50)], WM + 'It covers the Constitution and the Indian economy, including the RBI.', 'wbm5', j, 2, .5)
    P('WBCS', [], 'wbcs-mains-paper-6-practice-set', 'WBCS Mains Paper VI Practice Set', 90, [('Arithmetic', QA_, 50), ('Test of reasoning', RS_, 50)], WM + 'It covers Class 10 level arithmetic and reasoning.', 'wbm6', j, 2, .5)
json.dump(reg, open(os.path.join(MK, 'r7_models.json'), 'w'), ensure_ascii=False, indent=0)
print(len(reg), 'sets; pools', dict(maths=len(MB), sci=len(SB), sst=len(SS), eng=len(EB), hin=len(HQ), rs=len(RS_), qa=len(QA_), rc=len(rcs), karn=len(KG), scq=len(SCQ), mar=len(MQ), el=len(EL), me=len(MEQ), nor=len(NQ))); print('short', short)
