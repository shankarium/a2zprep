"""Build up to 3 model papers per exam from the common pool (original A2Z Prep questions), on each exam's official
first-stage pattern. Writes tools/mocks/bm_<code>_<n>_<i>.txt and tools/mocks/bank_models.json. Never called previous-year papers."""
import json, os, re, random, collections
T = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = json.load(open(os.path.join(T, 'data.json'), encoding='utf-8'))
Q = json.load(open(os.path.join(T, 'pool', 'questions.json'), encoding='utf-8'))
STATES = ['Kerala', 'Tamil', 'Karnataka', 'Andhra', 'Telangana', 'Maharashtra', 'Gujarat', 'Rajasthan', 'Punjab', 'Haryana', 'Bihar',
          'Jharkhand', 'Odisha', 'Bengal', 'Assam', 'Uttar Pradesh', 'Uttarakhand', 'Himachal', 'Madhya Pradesh', 'Chhattisgarh', 'Goa', 'Delhi']
RULES = [  # words in a section name -> pool subjects (first match wins)
    (r'child development|pedagogy', ['Child Development & Pedagogy']), (r'teaching|research aptitude', ['Teaching & Research Aptitude']),
    (r'legal', ['Legal Reasoning']), (r'hindi', ['General Hindi']), (r'tamil', ['Tamil']), (r'malayalam', ['Malayalam']),
    (r'physics', ['Physics']), (r'chemistry', ['Chemistry']), (r'biology|botany|zoology', ['Biology']), (r'computer', ['Computer']),
    (r'account|commerce|business|economics|law', ['Commerce & Accountancy']), (r'ethic', ['Ethics']),
    (r'reason|intelligence|mental ability|logical|analytical|dilr|problem solving', ['Reasoning']),
    (r'quant|numerical|arithmetic|data interpretation|data analysis|math|numerical ability', ['Quantitative Aptitude']),
    (r'english|verbal|varc|comprehension|language', ['English']),
    (r'awareness|knowledge|\bgk\b|general studies|general science|current|static|environment|history|geography|polity|science', ['General Awareness']),
]
def subj_for(name, code):
    n = name.lower()
    if code in ('JEEM', 'JEEA') and 'math' in n: return ['Mathematics']
    for pat, s in RULES:
        if re.search(pat, n): return s
    return None
def minutes(t, nq):
    t = t.lower(); h = re.search(r'(\d+(?:\.\d+)?)\s*(?:hr|hour)', t); m = re.search(r'(\d+)\s*min', t)
    v = (float(h.group(1)) * 60 if h else 0) + (int(m.group(1)) if m and not ('per section' in t and not h and t.index('min') > t.index('per section') if 'per section' in t else False) else 0)
    return int(v) if v else max(30, nq)
def negval(s, marks):
    s = s.replace('⅓', '1/3').lower()
    if 'none' in s or 'no negative' in s: return 0
    f = re.search(r'(\d+)\s*/\s*(\d+)', s); x = re.search(r'(\d*\.\d+|\d+)', s)
    v = int(f.group(1)) / int(f.group(2)) if f else (float(x.group(1)) if x else 0)
    return round(marks * v, 4) if 'of the mark' in s or 'of a question' in s or 'of marks' in s else round(v, 4)

GA, QA, RS, EN, HI = 'General Awareness', 'Quantitative Aptitude', 'Reasoning', 'English', 'General Hindi'
# exact splits where the official section mixes subjects; ('paper1', ...) = build only the first (General Studies) paper
OVR = {
 'ALP': [('Mathematics', QA, 25), ('Mental Ability', RS, 25), ('General Science', GA, 25)],
 'AGNI': [('General Knowledge and General Science', GA, 30), ('Mathematics', QA, 10), ('Logical Reasoning', RS, 10)],
 'NAVY': [('English', EN, 25), ('Science', GA, 25), ('Mathematics', QA, 25), ('General Awareness', GA, 25)],
 'KLDEG': [('General Knowledge', GA, 50), ('Current Affairs', GA, 20), ('Arithmetic', QA, 10), ('Reasoning', RS, 10), ('English', EN, 10)],
 'KLSI': [('General Knowledge', GA, 50), ('Current Affairs', GA, 20), ('Arithmetic', QA, 10), ('Reasoning', RS, 10), ('English', EN, 10)],
 'KLDC': [('General Knowledge', GA, 50), ('Current Affairs', GA, 20), ('Simple Arithmetic', QA, 5), ('Mental Ability', RS, 5), ('General English', EN, 10), ('Regional Language (Malayalam)', 'Malayalam', 10)],
 'BPSC': [('General Studies', GA, 130), ('General Mental Ability', RS, 10), ('Arithmetic', QA, 10)],
 'UPPC': [('General Knowledge', GA, 38), ('General Hindi', HI, 37), ('Numerical Ability', QA, 38), ('Mental Aptitude and Reasoning', RS, 37)],
 'MPPC': [('General Knowledge', GA, 20), ('Reasoning', RS, 20), ('Intellectual and Mental Ability', RS, 30), ('Science', GA, 15), ('Simple Arithmetic', QA, 15)],
 'UPPET': [('General Studies', GA, 60), ('Numerical Ability', QA, 10), ('Reasoning', RS, 10), ('General Hindi', HI, 10), ('General English', EN, 10)],
 'MPSCC': [('General Studies', GA, 70), ('Arithmetic', QA, 15), ('Intelligence Test', RS, 15)],
 'GD': [('General Intelligence & Reasoning', RS, 20), ('General Knowledge & Awareness', GA, 20), ('Elementary Mathematics', QA, 20), ('English', EN, 20)],
 'CTET': [('Child Development & Pedagogy', 'Child Development & Pedagogy', 30), ('Language I (English)', EN, 30), ('Language II (Hindi)', HI, 30), ('Mathematics', QA, 30), ('Environmental Studies', GA, 30)],
 'KTET': [('Child Development and Pedagogy', 'Child Development & Pedagogy', 30), ('Mathematics', QA, 30), ('Environmental Studies', GA, 30), ('Language I (Malayalam)', 'Malayalam', 30), ('Language II (English)', EN, 30)],
 'NDA': [('Mathematics', 'Mathematics', 120)],
 'RPAPO': [('Law', 'Legal Reasoning', 70), ('General Hindi', HI, 15), ('General English', EN, 15)],
 'WBCS': [('General Studies', GA, 175), ('Arithmetic', QA, 12), ('Mental Ability', RS, 13)],
 'RAS': [('General Knowledge and General Science', GA, 125), ('Logical Reasoning and Mental Ability', RS, 15), ('Basic Numeracy', QA, 10)],
 'TNG1': [('General Studies', GA, 175), ('Aptitude', QA, 13), ('Mental Ability', RS, 12)],
 'TNG4': [('Part A: Tamil', 'Tamil', 100), ('Part B: General Studies', GA, 75), ('Part B: Aptitude', QA, 13), ('Part B: Mental Ability', RS, 12)],
 'UPSC': 'paper1', 'UPPCS': 'paper1', 'MPSCRS': 'paper1', 'APG1': 'paper1', 'MPPSC': 'paper1', 'KPSCGP': 'paper1',
}
SKIP = {'IAF', 'ESE', 'UPTGT', 'RJCET', 'CAPF', 'KAS'}
by = collections.defaultdict(list)
for q in Q:
    if q.get('passage') or not q.get('o') or len(q['o']) < 2: continue
    by[q['subject']].append(q)
reg, report = [], []
for code, sy in D['syllabus'].items():
    st = (sy.get('stages') or [None])[0]
    if not st or code not in D['guide']: continue
    name = D['guide'][code].get('name', code)
    if code in SKIP: report.append((code, 'skipped: engineering, descriptive or subject-choice paper')); continue
    secs = []
    rows_all = st['rows']
    o = OVR.get(code)
    if o == 'paper1':
        r = rows_all[0]; secs = [(r[0], int(r[1]), float(r[2]), [GA])]
    elif o:
        tq = sum(r[1] for r in rows_all if isinstance(r[1], (int, float))); tm = sum(r[2] for r in rows_all if isinstance(r[2], (int, float)))
        secs = [(n, c, c * tm / tq, [sj]) for n, sj, c in o]
    for row in ([] if o else rows_all):
        sname, nq, mk = row[0], row[1], row[2]
        if not isinstance(nq, (int, float)) or nq <= 0: secs = None; break
        s = subj_for(sname, code)
        if not s: secs = None; break
        secs.append((sname, int(nq), float(mk), s))
    if not secs:
        report.append((code, 'skipped: a section could not be matched to the question bank')); continue
    paper_name = (rows_all[0][0] if o == 'paper1' else st['name'])
    mine = [s for s in STATES if s.lower() in name.lower()]
    rnd = random.Random(code)
    pools = {}
    for sname, nq, mk, s in secs:
        cand = [q for q in by[s[0]] if not any(x in q['topic'] for x in STATES if x not in mine)]
        rnd.shuffle(cand); cand.sort(key=lambda q: 0 if any(u.get('exam') == code for u in q.get('uses', [])) else 1)
        pools[sname] = cand
    used, papers = set(), 0
    nt = lambda q: ' '.join(str(q['q']).lower().split())
    for n in range(1, 4):
        files, ok = [], True
        for i, (sname, nq, mk, s) in enumerate(secs):
            pick, seen_t = [], set()
            for q in pools[sname]:
                if q['id'] in used or nt(q) in used or nt(q) in seen_t: continue
                pick.append(q); seen_t.add(nt(q)); used.add(q['id']); used.add(nt(q))
                if len(pick) == nq: break
            if len(pick) < nq: ok = False; break
            files.append((sname, nq, mk, pick))
        if not ok: break
        for sname, nq, mk, pick in files:
            for q in pick: used.add(q['id']); used.add(nt(q))
        papers += 1
        sec_reg = []
        for i, (sname, nq, mk, pick) in enumerate(files):
            fn = f'bm_{code.lower()}_{n}_{i}'
            with open(os.path.join(T, 'mocks', fn + '.txt'), 'w', encoding='utf-8') as fh:
                fh.write(f'# {code} bank model paper {n}: {sname} ({nq})\n\n')
                for q in pick:
                    fh.write('Q: ' + q['q'].replace('\n', ' ') + '\n' + ''.join(f'{"ABCDE"[j]}) {str(o).strip()}\n' for j, o in enumerate(q['o'][:5]))
                             + f'ANS: {"ABCDE"[int(q["a"])]}\nEXP: {str(q.get("m") or "").replace(chr(10), " ")}\n\n')
            per = round(mk / nq, 4)
            sec_reg.append([sname, fn, per, negval(st.get('neg', ''), per), None])
        reg.append(dict(code=code, n=n, mins=(120 if o == 'paper1' else minutes(st.get('time', ''), sum(x[1] for x in secs))), stage=paper_name, neg=st.get('neg', ''), sections=sec_reg))
    report.append((code, f'{papers} papers' + ('' if papers == 3 else ' (bank too small for more at full size)')))
json.dump(reg, open(os.path.join(T, 'mocks', 'bank_models.json'), 'w'), ensure_ascii=False, indent=0)
for r in report: print(*r)
print('total papers', len(reg))
