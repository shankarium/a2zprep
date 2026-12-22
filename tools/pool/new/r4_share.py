"""Round 4: brings thin practice sections up to 3x the real paper.
1. shares questions of the site's own bank with exams that have the same syllabus topic (never one the exam already has in practice or mocks)
2. adds the new specialist questions of r4_new*.py
Writes tools/pool/new/r4.json, which build.py adds to the practice questions. Run: python3 tools/pool/new/r4_share.py"""
import json, os, re, sys, random, collections, glob, importlib
HERE = os.path.dirname(os.path.abspath(__file__)); TOOLS = os.path.dirname(os.path.dirname(HERE))
sys.path[:0] = [HERE, TOOLS]; MK = os.path.join(TOOLS, 'mocks'); R = random.Random(4); OUTF = os.path.join(HERE, 'r4.json')
if os.path.exists(OUTF): os.remove(OUTF)
norm = lambda t: re.sub(r'\W+', ' ', str(t).lower()).strip()
src = open(os.path.join(TOOLS, 'build.py')).read().split("if __name__ == '__main__':")[0]
B = {'__name__': 'x', '__file__': os.path.join(TOOLS, 'build.py')}; exec(compile(src, 'b', 'exec'), B)
import r3_gen as G, r3_hand as H
GA, QA, RS, EN, HI, MA, CO = 'General Awareness', 'Quantitative Aptitude', 'Reasoning', 'English', 'General Hindi', 'Mathematics', 'Commerce & Accountancy'
LAW, MED, CDP, TRA, COMP = 'Legal Reasoning', 'Medical Sciences', 'Child Development & Pedagogy', 'Teaching & Research Aptitude', 'Computer'
# ---- topics of the round-3 questions, which the bank files under "Other"
T3 = {}
for k, v in G.OUT.items():
    for q in v: T3[norm(q['q'])] = (MA, k[1]) if k[0] == 'Maths12' else k
for d_, s_ in ((H.GA, GA), (H.EN, EN)):
    for t, v in d_.items():
        for q in H.rows(v): T3[norm(q['q'])] = (s_, t)
for q in H.rows(H.ENG): T3[norm(q['q'])] = ('Engineering', 'Basic science and engineering')
for q in H.rows(H.HIN): T3[norm(q['q'])] = (HI, 'Hindi grammar')
for q in H.rows(H.BIO): T3[norm(q['q'])] = ('Biology', 'Class 12 biology')
for d in json.load(open(os.path.join(TOOLS, 'current_affairs.json')))['days']:
    for q in d['quiz']: T3[norm(q['q'])] = (GA, 'Current affairs')
# ---- specialist mock files -> (subject, topic)
FILES = [(r'ini\d?_|fmge1_|pgm1_|ini', (MED, None)), (r'mds1_a', (MED, 'Basic and medical sciences')), (r'mds1_b', (MED, 'Dental')), (r'nor', (MED, 'Nursing')), (r'sje2_civ', ('Tech', 'Civil engineering')), (r'sje2_ele', ('Tech', 'Electrical engineering')), (r'sje2_mec', ('Tech', 'Mechanical engineering')),
         (r'gate_ce_s\dm', ('Tech', 'Civil engineering')), (r'gate_ee_s\dm', ('Tech', 'Electrical engineering')), (r'gate_me_s\dm', ('Tech', 'Mechanical engineering')), (r'nab_ard', (GA, 'Agriculture and rural development')), (r'nab_esi|rbigb2_esi', (GA, 'Economic and social issues')), (r'rbigb2_fm', (CO, 'Finance and management')),
         (r'licaaom_ifma', (GA, 'Insurance and financial markets')), (r'nab_dm|xat\d?_dm|mppsc_dm', (RS, 'Decision making')), (r'.*_evs', ('EVS', 'Environmental studies')), (r'cuetpg_mgt', (CO, 'Management')), (r'mat1_ebe', (GA, 'Economic and business environment')), (r'cmai_p|cai_p', (CO, 'prof'))]
cls = [(MA, r'math'), (EN, r'english|verbal|language compre'), (RS, r'reason|intelligen|logic'), (QA, r'numer|quant|arithmetic'), (HI, r'hindi'), (CDP, r'pedagog|child dev')]
secname, code_of, used = {}, {}, collections.defaultdict(set)
for m in B['MOCKS']:
    for x in m['sections']:
        if x[1].startswith('r4_') or '_gk_practice_set_' in x[1] or (x[1].startswith('r7_') and m['code'] in ('CSPC', 'RVUNL', 'PSPCL', 'WBSETCL', 'MSETCL', 'TGG1', 'OCS', 'PPCS', 'HCS', 'GPSC', 'JPSC', 'CGPSC', 'UKPSC', 'HPAS', 'APSC', 'APG2')) or not os.path.exists(os.path.join(MK, x[1] + '.txt')): continue
        code_of.setdefault(x[1], m['code']); secname.setdefault(x[1], x[0])
        used[m['code']] |= {norm(q['q']) for q in B['_parse_pool'](x[1])[0]}
have = collections.defaultdict(collections.Counter)
def grp(s, t):
    if s == GA and t in ('Physics', 'Chemistry', 'Biology', 'General science'): return 'SCI'
    if s == GA and t == 'EVS': return 'EVS'
    return s
for q in B['Q']:
    for c in q['ex']: used[c].add(norm(q['q'])); have[c][grp(q['s'], q['t'])] += 1
bad = re.compile(r'passage|following (table|graph|chart|arrangement|figure|data)|given (table|arrangement|figure)|the figure|poem|गद्यांश|काव्यांश|कविता|in the (table|chart)|\babove\b|direction\(?s?\)?:|paragraph|study the|the author|caselet', re.I)
ref = re.compile(r'^(who|which of the (five|seven|eight|six)|how many) (lives?|sits?|likes?|persons?|people|floors|are|of the five)\b', re.I)
BANK = collections.defaultdict(list); seen = set()
def addb(k, q): 
    z = norm(q['q'])
    BANK[k].append(q)
NOSCI = re.compile(r'headquarter|\bUPI\b|NPCI|\bWTO\b|\bICJ\b|International Court|Shanghai Coop|Research Organisation was est|current (?:asset|account|ratio|liabilit)|present value|Lotus Ltd|dividend|labour hours|population pyramid|first electric|Dandi March|JAM trinity|Professional codes|Curriculum Framework|Nobel Peace|matrix organisation|Anthony|Hall owner|Fixed costs|relevant cash flow|iron ore mining company|fertiliser plant stores|Human Development Index|Puli Thevar|QR code|CPU is|Maslow|conditioning|Erikson|Kohlberg|Gestalt|George Miller|frustration-aggression|Bobo doll|help a victim|hostile towards|Organisation : Headquarters', re.I)
for q in json.load(open(os.path.join(TOOLS, 'pool', 'questions.json'))):
    q['uses'] = [u for u in q['uses'] if not str(u.get('id', '')).startswith('R4') and not str(u.get('file', '')).startswith('r4_')]   # so that a rerun gives the same result
    if not q['uses']: continue
    if not q.get('o') or q.get('passage') or len(q['o']) < 4 or len(q['q']) > 520 or bad.search(q['q']) or len(q.get('m') or '') < 12: continue
    fs = [u['file'] for u in q['uses'] if u['kind'] == 'mock']; ex = {u.get('exam') or code_of.get(u.get('file')) for u in q['uses']}
    prac = any(u['kind'] == 'practice' for u in q['uses']); s, t = q['subject'], q['topic']; z = norm(q['q'])
    if t in ('Physics', 'Chemistry', 'Biology') and NOSCI.search(q['q']): continue   # filed under science only because of words like "organisation", "current" or "base"
    if s == 'Other':
        if z in T3: s, t = T3[z]
        else:
            hit = next((v for rx, v in FILES for f in fs if re.match(rx, f)), None)
            if not hit: continue
            s, t = hit
    elif t == 'Unsorted' and s in (GA, QA, RS, EN, COMP): 
        if z in T3: s, t = T3[z]
        else: continue
    if s != 'Tech' and s in (QA, RS) and ref.search(q['q']): continue
    if s not in (HI, 'Tamil', 'Malayalam') and re.search('[\u0900-\u0dff]', q['q']): continue
    if t == 'Current affairs' and not re.search('2026|2025', q['q'] + q['m']): continue
    x_ = q['q'] + ' ' + q['m']; clean = lambda y: re.sub(r'(?<![\d.,−-])1(?=[xyi]\b)', '', str(y)) if s == MA else y
    if s == 'Physics':
        t = next((n_ for rx, n_ in [(r'\blens|mirror|focal|refract|prism|wavelength of light|double.slit', 'Optics'), (r'photoelectric|half-life|nucle|de Broglie|hydrogen atom|work function', 'Modern physics'), (r'ohm|Ω|resist|battery|\bcell\b', 'Current electricity'), (r'projectile', 'Kinematics')] if re.search(rx, q['q'], re.I)), t)
    if s == 'Chemistry' and re.search(r'benzene|alk[aey]n|phenol|aldehyde|ketone|organic|hybridi[sz]ation of carbon', q['q'], re.I): t = 'Organic basics'
    if s == GA and t in ('Physics', 'Chemistry') and re.search(r'food chain|trophic|ecosystem|photosynth|vitamin|blood', x_, re.I): t = 'Biology'
    if s == GA and t in ('Economy and banking', 'Economic and social issues') and not re.search(r'bank|rbi|inflation|gdp|gnp|deficit|budget|tax|gst|sebi|nabard|sidbi|irdai|money|currency|repo|fiscal|monetary|finance|trade|econom|poverty|employ|insur|loan|credit|interest|market|share|bond|upi|payment|npci|imf|wto|world bank|niti|planning|subsid|income|price|demand|supply|fdi|foreign|export|industr|msme|disinvest|pension|deposit|cheque|neft|rtgs|wage|producti|goods|cost|agricult|scheme', x_, re.I): continue
    if s == GA and t in ('Indian and world geography', 'Ancient, medieval and modern history', 'Indian polity and Constitution', 'Art and culture') and re.search(r'\bpH\b|tooth|blood|enzyme|vitamin|disease|Olympic|cricket|hockey|trophy|medal|\bfire\b.*call', q['q'], re.I): continue
    ST = r'West Bengal|Andhra|Telangana|Rajasthan|Kerala|Tamil Nadu|Karnataka|Maharashtra|Bihar|Haryana|Odisha|Uttar Pradesh|Madhya Pradesh|Chhattisgarh|Jharkhand|Punjab|Gujarat|Mewar|Chola|Travancore|Vijayanagar'
    local = s == GA and t in ('Ancient, medieval and modern history', 'Indian polity and Constitution', 'Indian and world geography', 'Art and culture', 'Economy and banking') and ex and ex <= {'UPPCS', 'RAS', 'MPSCRS', 'TNG1', 'KAS', 'KPSCGP', 'WBCS', 'APG1', 'BPSC', 'MPPSC', 'RJCET', 'TNG4', 'KLDC', 'KLDEG', 'KLSI', 'MPSCC', 'MPPC', 'UPPC', 'UPPET', 'HTET', 'KSET'} and re.search(ST, x_)
    if local: continue
    if t == 'prof': t = 'Cost, tax and corporate accounting'
    if t == 'Other' and s in (LAW, CO): t = 'Mixed law' if s == LAW else 'Mixed commerce'
    q = dict(q, q=clean(q['q']), o=[clean(o) for o in q['o']], m=clean(q['m']))
    BANK[(s, t)].append(dict(q=q['q'], o=[q['o'][q['a']]] + [o for i, o in enumerate(q['o']) if i != q['a']], m=q['m'], lv=q.get('level') or 'M', ex=ex, prac=prac, sc=q.get('sc')))
seg = open(os.path.join(HERE, 'r3_build.py')).read(); seg = seg[seg.index("Hi, Po, Ge, Ec ="):seg.index("mt = {}")]
_ns = dict(QA=QA, RS=RS, EN=EN, GA=GA, BANK=BANK); exec(seg, _ns); MIX = _ns['MIX']; Hi, Po, Ge, Ec = (_ns[x] for x in ('Hi', 'Po', 'Ge', 'Ec'))
allof = lambda s, only=None: (lambda **k: {x: len(v) for x, v in BANK.items() if x[0] == s and (only is None or re.search(only, x[1]))})
NEW = []
for f in sorted(glob.glob(os.path.join(HERE, 'r4_new*.py'))): NEW += importlib.import_module(os.path.basename(f)[:-3]).ITEMS   # dict(ex=[..], s, t, q, o, m, sec?, lv?)
for it in NEW: 
    for c in it['ex']: have[c][grp(it['s'], it['t'])] += 1; used[c].add(norm(it['q']))
for it in NEW:
    BANK[(it['s'], it['t'])].append(dict(q=it['q'], o=it['o'], m=it['m'], lv='M', ex=set(it['ex']), prac=True))
# the certificate and professional course banks, by paper
for q in B['Q']:
    if q['ex'][0] in ('CSEXE', 'CAINT', 'CMAINT', 'JAIIB', 'CAIIB') and q.get('sec') and not q.get('set') and len(q['o']) >= 4:
        BANK[('P', q['ex'][0] + ': ' + q['sec'])].append(dict(q=q['q'], o=[q['o'][q['a']]] + [o for i, o in enumerate(q['o']) if i != q['a']], m=q['m'], lv=q['l'], ex=set(q['ex']), prac=True, s=q['s'], t=q['t']))
OUTQ, cnt, rep = [], collections.Counter(), []
def emit(code, s, t, q, sec=None):
    o = q['o'][:]; right = o[0]; v = [re.fullmatch(r'[₹]?\s?([−-]?[\d,]+(?:\.\d+)?)\s?.{0,12}', str(x)) for x in o]
    if all(v) and len({x.group(0).lstrip('₹ −-0123456789,.') for x in v}) == 1: o = [x for _, x in sorted(((float(m.group(1).replace(',', '').replace('−', '-')), x) for m, x in zip(v, o)))]
    else:
        last = [x for x in o if re.match(r'(all|none|both|neither|no |either|only|statement)', str(x).lower())]
        if last: o = sorted(o, key=lambda x: (x in last, R.random() if x not in last else ['Only', 'State', 'Both', 'Neith', 'Eithe', 'All o', 'None ', 'No er'].index(str(x)[:5]) if str(x)[:5] in ['Only', 'State', 'Both', 'Neith', 'Eithe', 'All o', 'None ', 'No er'] else 9, str(x)))
        elif not re.match(r'^[A-E1-5]$|^\([a-e]\)', str(o[0])): R.shuffle(o)
        else: o.sort()
    d = dict(id=f'R4{len(OUTQ):05d}', t=t, ex=[code], x=code, l=q.get('lv') or 'M', q=q['q'], o=o, a=o.index(right), m=q['m'], s=s)
    if q.get('sc'): d['sc'] = q['sc']
    if sec: d['sec'] = sec
    OUTQ.append(d)
def share(code, group, target, mix, sec=None, s=None, pref=None, tag=None, minlv=False, no=None):
    """Bring the practice questions of one group up to target with bank questions of the given topic mix."""
    if callable(mix): mix = mix()
    n = target - have[code][group]
    if n <= 0: return
    mix = {k: v for k, v in mix.items() if BANK.get(k)}; T = sum(mix.values()) or 1; got = 0; ord_ = sorted(mix, key=lambda k: -mix[k]); want = {k: round(n * mix[k] / T) for k in ord_}
    for rnd in (0, 1):
        for k in ord_:
            m = want[k] if rnd == 0 else n - got
            if got >= n or m <= 0: continue
            L = [q for q in BANK[k] if norm(q['q']) not in used[code]]; R.shuffle(L)
            if pref: L = [q for q in L if q['ex'] & pref]
            if minlv: L = [q for q in L if q['lv'] != 'E' and len(q['m']) > 70]
            if no: L = [q for q in L if not re.search(no, q['q'], re.I)]
            L.sort(key=lambda q: (cnt[norm(q['q'])], q['prac']))
            for q in L[:min(m, n - got)]:
                z = norm(q['q'])
                if z in used[code]: continue
                used[code].add(z); cnt[z] += 1; got += 1; emit(code, s or q.get('s') or k[0], tag or q.get('t') or k[1], q, sec)
    have[code][group] += got
    if got < n: rep.append((code, group, sec, f'{have[code][group]}/{target}'))
exec(open(os.path.join(HERE, 'r4_plan.py')).read())
# Class 11 and 12 chapter practice (tools/school/senior/onemark.json) for exams on the same syllabus
SEN = json.load(open(os.path.join(os.path.dirname(os.path.dirname(HERE)), 'school', 'senior', 'onemark.json')))
def senior(code, group, n, s, keys):
    L = [dict(x, k=k) for k in keys for x in SEN[k] if len(set([x['a']] + x['w'][:3])) == 4 and x['l'] > 0 and '<' not in x['q'] + x['a'] and norm(x['q']) not in used[code]]; R.shuffle(L)
    by = collections.defaultdict(list)
    for x in L: by[x['k'] + x['c']].append(x)
    got = 0
    while got < n and any(by.values()):
        for k in list(by):
            if by[k] and got < n:
                x = by[k].pop(); t = x['q'].strip(); t = t[:-1].rstrip() + ' ________.' if t.endswith('…') else t; z = norm(t)
                if z in used[code]: continue
                used[code].add(z); got += 1; why = '' if x['s'].startswith('The correct answer is') else ' ' + x['s']
                emit(code, s, x['c'].replace('-', ' ').capitalize(), dict(q=t, o=[x['a']] + x['w'][:3], m=f"{x['a']}.{why}", lv='EMH'[x['l']]))
    have[code][group] += got; print('senior', code, group, got)
senior('NEET', 'Biology', 110, 'Biology', ['11-biology', '12-biology']); senior('NEET', 'Chemistry', 60, 'Chemistry', ['11-chemistry', '12-chemistry']); senior('NEET', 'Physics', 40, 'Physics', ['11-physics', '12-physics'])
senior('NDA', 'Mathematics', 130, 'Mathematics', ['11-maths', '12-maths']); senior('NDA', 'Science', 40, 'Physics', ['11-physics']); senior('CUET', 'Domain', 200, 'Physics', ['12-physics']) if 0 else None
for it in NEW:
    for c in it['ex']: emit(c, it['s'], it['t'], it, it.get('sec') if not isinstance(it.get('sec'), dict) else it['sec'].get(c))
json.dump(OUTQ, open(OUTF, 'w'), ensure_ascii=False, separators=(',', ':'))
print(len(OUTQ), 'added;', len(NEW), 'new specialist; reuse', collections.Counter(cnt.values()).most_common(6)); print('SHORT', rep)
