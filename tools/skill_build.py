"""Questions and exam list for the 'Not sure? Help me choose' check on /my-report/ (27 December 2026).

Writes assets/skill/<pool>.json, one small file for each level or stream, so a student only ever gets questions
from exams at their own level: a Class 12 student never sees CAT cases or engineering calculus.
And assets/skill/exams.json: the exams the check can suggest, with who can take each and the next date.
Pool file: {"t": [[topic, notes link, practice link, practice label]], "a": {area: [[id, question, options, answer, why, topic no]]}}
"""
import hashlib
import json
import os
import re

M, R, E_, GA = 'Maths', 'Reasoning', 'English', 'General Awareness'
SKIP_T = re.compile(r'current|award|sport|book|author|person|kerala|tamil|karnataka|andhra|telangana|maharashtra|gujarat|rajasthan|punjab|haryana|bihar|jharkhand|odisha|bengal|assam|uttar|himachal|madhya|chhattisgarh|delhi|'
                    r'malayalam|hindi|ethic|people|decision|pedagog|other|mixed|literature|précis|computer|scheme|police|defence|calculus|vector|trigonometric eq|binomial|definite', re.I)
SKIP_Q = re.compile(r'\[\[|passage|figure|diagram|recently|currently|202[4-9]|as of |\n.*\n.*\n.*\n|<table', re.I)
SCI = re.compile(r'physics|chemistry|biology|science', re.I)
# pool: [(area shown, subjects, exams it draws from, topic must match)]
POOLS = {
 's': [(M, ('Mathematics',), None, r'^Class (5–6|6|7–8|9)\b'), ('Science', ('Physics', 'Chemistry', 'Biology'), None, r'^Class (5–6|6|7–8|9)\b'), (R, ('Reasoning',), None, r'^Class (5–6|6|7–8|9)\b')],
 '10': [(M, ('Quantitative Aptitude',), ('MTS', 'GD', 'GRPD'), None), (R, ('Reasoning',), ('MTS', 'GD', 'GRPD'), None), (E_, ('English',), ('MTS', 'GD'), None), (GA, ('General Awareness',), ('MTS', 'GD', 'GRPD'), None), ('Science', ('General Awareness',), ('MTS', 'GD', 'GRPD', 'NTPC'), SCI)],
 '12': [(M, ('Quantitative Aptitude',), ('CHSL', 'NTPC'), None), (R, ('Reasoning',), ('CHSL', 'NTPC'), None), (E_, ('English',), ('CHSL',), None), (GA, ('General Awareness',), ('CHSL', 'NTPC'), None)],
 'g': [(M, ('Quantitative Aptitude',), ('CGL', 'IBPSCL', 'SBICL'), None), (R, ('Reasoning',), ('CGL', 'IBPSCL', 'SBICL'), None), (E_, ('English',), ('CGL', 'IBPSCL', 'IBPSPO'), None), (GA, ('General Awareness',), ('CGL', 'CDS'), None)],
 'med': [('Biology', ('Biology',), ('NEET',), None), ('Chemistry', ('Chemistry',), ('NEET',), None), ('Physics', ('Physics',), ('NEET',), None)],
 'eng': [('Mathematics', ('Mathematics',), ('JEEM',), 'any'), ('Physics', ('Physics',), ('JEEM',), None), ('Chemistry', ('Chemistry',), ('JEEM',), None)],
 'law': [('Legal Reasoning', ('Legal Reasoning',), ('CLAT',), r'principle|contract|tort')],
 'com': [('Accounts', ('Commerce & Accountancy',), ('CAF',), None), ('Economics', ('General Awareness',), ('CAF',), r'demand|production|cost|market|business cycle|business economics|price|trade')],
 'teach': [('Child Development', ('Child Development & Pedagogy',), ('CTET',), r'piaget|learning|assessment|inclusive|growth|motivation|intelligence')],
 'mba': [(M, ('Quantitative Aptitude',), ('MAT', 'CMAT'), None), (R, ('Reasoning',), ('MAT', 'CMAT'), None), (E_, ('English',), ('MAT', 'CMAT'), None)],
}
CAP = 60   # questions kept for an area: enough for the 50-question test and a second try
# exams the check can match: code, lowest level, interest, share of marks by subject in the first stage (from each exam's pattern)
EXAMS = [
 ('NTPC', '12', 'rail', [(GA, 40), (M, 30), (R, 30)]), ('GRPD', '10', 'rail', [(GA, 45), (R, 30), (M, 25)]),
 ('CGL', 'g', 'ssc', [(R, 25), (GA, 25), (M, 25), (E_, 25)]), ('CHSL', '12', 'ssc', [(E_, 25), (R, 25), (M, 25), (GA, 25)]),
 ('GD', '10', 'def', [(R, 25), (GA, 25), (M, 25), (E_, 25)]),
 ('IBPSPO', 'g', 'bank', [(R, 40), (M, 30), (E_, 30)]), ('IBPSCL', 'g', 'bank', [(M, 35), (R, 35), (E_, 30)]),
 ('CDS', 'g', 'def', [(E_, 33), (GA, 33), (M, 33)]), ('UPSC', 'g', 'psc', [(GA, 100)]),
 ('CTET', '12', 'teach', [('Child Development', 20), (E_, 40), (M, 20), (GA, 20)]),
 ('CLAT', '12', 'law', [(GA, 25), ('Legal Reasoning', 25), (E_, 20), (R, 20), (M, 10)]),
 ('CAT', 'g', 'mba', [(E_, 35), (R, 32), (M, 32)]),
 ('NEET', '12', 'med', [('Biology', 50), ('Chemistry', 25), ('Physics', 25)]), ('JEEM', '12', 'eng', [('Mathematics', 34), ('Physics', 33), ('Chemistry', 33)]),
]
# exams only named as options for an interest, never scored
ALSO = ['MTS', 'AGNI', 'NDA', 'SBIPO', 'SBICL', 'BPSC', 'KTET', 'CAF', 'CUET', 'CAINT', 'CSEXE', 'CMAINT', 'CLATPG', 'NEETPG', 'NORCET', 'GATE', 'ESE', 'SSCJE', 'XAT', 'CMAT', 'AISSEE', 'IMO', 'ISO', 'KVSNVS', 'UPTET']
NEEDS = {'NTPC': 'Class 12 for some posts, a degree for the rest', 'CTET': 'Class 12 with a D.El.Ed, or a degree with a B.Ed', 'NEET': 'Class 12 with Biology', 'JEEM': 'Class 12 with Maths, this year or the last two',
         'CLAT': 'Class 12', 'CAT': 'A degree', 'CDS': 'A degree; unmarried, age 19 to 25', 'NDA': 'Class 12; age 16½ to 19½, unmarried', 'CAF': 'Class 12, any stream', 'CUET': 'Class 12', 'CAINT': 'CA Foundation, or a degree with 55 to 60%',
         'CSEXE': 'CSEET, or an exemption', 'CMAINT': 'CMA Foundation, or direct entry', 'CLATPG': 'An LLB', 'NEETPG': 'An MBBS', 'NORCET': 'B.Sc Nursing or GNM', 'GATE': 'Third year of a degree or later', 'ESE': 'An engineering degree',
         'SSCJE': 'An engineering diploma or degree', 'XAT': 'A degree', 'CMAT': 'A degree', 'AISSEE': 'For entry to Class 6 or 9', 'IMO': 'Classes 1 to 12', 'ISO': 'Classes 1 to 12', 'KVSNVS': 'A degree with a B.Ed, or a D.El.Ed for primary', 'UPTET': 'A degree with a D.El.Ed or B.Ed',
         'KTET': 'A teaching course such as D.El.Ed or B.Ed'}


def build(G, qmap, tp, uniq_key):
    """qmap: question id -> topic number; tp: topic table of report.json ([name, subject, link, notes link])."""
    Q, ROOT, SHORT, SLUG = G['Q'], G['ROOT'], G['SHORT'], G['SLUG']
    d = os.path.join(ROOT, 'assets', 'skill'); os.makedirs(d, exist_ok=True)
    shared = G['TOPIC_OF_Q']
    low = {}
    for pool, areas in POOLS.items():
        topics, tno, out = [], {}, {}
        for area, subs, codes, rx in areas:
            anyt = rx == 'any'; rx_ = None if anyt or rx is None else re.compile(rx, re.I) if isinstance(rx, str) else rx
            pick, seen = {}, set()
            for q in Q:
                if q['s'] not in subs or q['l'] == 'H' or q.get('set') or (codes and q['x'] not in codes): continue
                i = qmap.get(q['id'].lower())
                if i is None: continue
                name = tp[i][0]
                if rx_ and not (rx_.search(name) or rx_.search(q['t'])): continue
                if codes is not None and not anyt and (SKIP_T.search(name) or SKIP_T.search(q['t'])): continue
                if area == GA and SCI.search(name) and pool == '10': continue
                if len(q['q']) > 330 or SKIP_Q.search(q['q']) or not 3 <= len(q['o']) <= 5 or any('[[' in str(o) for o in q['o']): continue
                k = uniq_key(q['q'])
                if k in seen: continue
                seen.add(k); pick.setdefault(i, []).append(q)
            order = sorted(pick, key=lambda i: hashlib.md5(f'{pool}{area}{i}'.encode()).hexdigest())
            for i in order: pick[i].sort(key=lambda q: ('EM'.index(q['l']), hashlib.md5(q['id'].encode()).hexdigest()))
            rows, r = [], 0
            while len(rows) < CAP and any(len(pick[i]) > r for i in order):   # one question a topic at a time, easy ones first
                for i in order:
                    if len(pick[i]) > r and len(rows) < CAP:
                        q = pick[i][r]
                        if i not in tno:
                            n = tp[i]; own = q['id'] in shared
                            tno[i] = len(topics); topics.append([re.sub(r'^Class [\d–]+: (.)', lambda m: m.group(1).upper(), n[0]), n[3], n[2] if own else G['prac_url'](q['x']), '' if own else SHORT.get(q['x'], '')])
                        rows.append([q['id'].lower(), q['q'], [str(o) for o in q['o']], q['a'], q.get('m', ''), tno[i]])
                r += 1
            out[area] = rows
            if len(rows) < 20: low[f'{pool}/{area}'] = len(rows)
        open(os.path.join(d, pool + '.json'), 'w', encoding='utf-8').write(json.dumps({'t': topics, 'a': out}, ensure_ascii=False, separators=(',', ':')))
    def needs(k):
        if k in NEEDS: return NEEDS[k]
        g = G['G'][k]; lab = {'10': 'Class 10', '12': 'Class 12', 'grad': 'A degree'}[g['q']]
        return lab + (f'; age {G["agestr"](g)}' if g['age'][1] else '')
    ex = [dict(k=k, n=SHORT[k], u=f'/{SLUG[k]}/', l=l, i=i, w=[list(x) for x in w], q=needs(k), d=G['when_lines'](k)) for k, l, i, w in EXAMS]
    al = {k: dict(n=SHORT[k], u=f'/{SLUG[k]}/', q=needs(k), d=G['when_lines'](k)) for k in ALSO}
    open(os.path.join(d, 'exams.json'), 'w', encoding='utf-8').write(json.dumps({'ex': ex, 'al': al}, ensure_ascii=False, separators=(',', ':')))
    print('skill check pools:', {p: sum(1 for _ in a) for p, a in POOLS.items()}, 'small areas:', low)
