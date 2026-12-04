"""Give every practice question exactly one exam (no shared questions)."""
import json, os, re, collections
P = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'data.json')
d = json.load(open(P)); Q = d['questions']; G = d['guide']
GOV = ['CGL','CHSL','MTS','GD','SELPOST','CPO','DPC','NTPC','GRPD','ALP','TECH','RRBJE','IBPSPO','IBPSCL','SBIPO','SBICL','IBPSRRB','UPSC','CTET','NDA','CDS','AGNI','NAVY','IAF','KLDC','TNG4','UPPC']
SECT = {  # which subjects each govt exam tests
 'CGL': 'QRE GA', 'CHSL': 'QRE GA CO', 'MTS': 'QRE GA', 'GD': 'QRE GA', 'SELPOST': 'QRE GA', 'CPO': 'QRE GA', 'DPC': 'QR GA CO',
 'NTPC': 'QR GA', 'GRPD': 'QR GA', 'ALP': 'QR GA', 'TECH': 'QR GA', 'RRBJE': 'QR GA', 'IBPSPO': 'QRE GA CO', 'IBPSCL': 'QRE GA CO', 'SBIPO': 'QRE GA CO', 'SBICL': 'QRE GA CO', 'IBPSRRB': 'QRE GA CO',
 'UPSC': 'GA QR', 'CTET': 'CD', 'NDA': 'GA E Q', 'CDS': 'GA E Q', 'AGNI': 'GA Q R', 'NAVY': 'GA E Q', 'IAF': 'E GA R', 'KLDC': 'GA Q E', 'TNG4': 'GA Q R', 'UPPC': 'GA Q R'}
CODE = {'Quantitative Aptitude': 'Q', 'Reasoning': 'R', 'English': 'E', 'General Awareness': 'GA', 'Computer': 'CO', 'Child Development & Pedagogy': 'CD'}
def fits(k, s): return CODE[s] in SECT[k].replace('QRE', 'Q R E').replace('QR', 'Q R').split()
LVPREF = {'10': 'E', '12': 'M', 'grad': 'H'}
cnt = collections.Counter()
def pick(q, cands):
    cands = [k for k in cands if fits(k, q['s'])]
    if not cands: return None
    def key(k):  # prefer level match, then the exam with fewest questions in this subject
        lv = LVPREF.get(G[k]['q'], 'M')
        gap = abs('EMH'.index(q['l']) - 'EMH'.index(lv))
        return cnt[(k, q['s'])] + 3 * gap
    return min(cands, key=key)
FIXED = {'MS': 'NEETPG', 'TR': 'UGCNET', 'BI': 'NEET', 'MA': 'JEEM'}
for q in Q:
    i = q['id']; pre = re.match(r'[A-Z]+', i).group(0); s = q['s']
    if pre in FIXED: x = FIXED[pre]
    elif pre == 'LR': x = 'CLAT' if 'Principle:' in q['q'] else 'CLATPG'
    elif pre in ('PH', 'CH'): x = 'JEEM' if any(ch.isdigit() for ch in q['q']) and q['l'] != 'E' else 'NEET'
    elif pre == 'CD': x = 'CTET'
    elif pre == 'KL': x = 'KLDC'
    elif pre == 'TN': x = 'TNG4'
    elif pre == 'NM': x = 'NDA'
    elif pre in ('NQ', 'NR', 'NG'): x = pick(q, ['NTPC', 'GRPD', 'ALP', 'TECH', 'RRBJE'])
    elif pre == 'B': x = pick(q, ['IBPSPO', 'IBPSCL', 'SBIPO', 'SBICL', 'IBPSRRB'])
    elif pre in ('PL', 'HS') or q['ex'][0] == 'UPSC': x = 'UPSC'
    else: x = pick(q, ['CGL', 'CHSL', 'MTS', 'GD', 'SELPOST', 'CPO', 'DPC', 'NTPC', 'GRPD', 'ALP', 'TECH', 'RRBJE'])
    if not x: x = pick(q, ['CGL', 'CHSL', 'MTS', 'GD', 'SELPOST', 'CPO', 'DPC'])
    q['x'] = x; q['ex'] = [x]; cnt[(x, s)] += 1
json.dump(d, open(P, 'w'), ensure_ascii=False, separators=(',', ':'))
tot = collections.Counter(q['x'] for q in Q)
print(sorted(tot.items(), key=lambda t: t[1]))
