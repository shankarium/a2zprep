"""Class 10 model papers 2 and 3: CBSE Maths and Science, Kerala SSLC Maths, Physics, Chemistry and Biology. Questions in tools/school/p10/*.txt
(marks | question | [options, right one first |] answer; // = line break). Some one-mark science questions come from our chapter practice sets (tools/school/p10/bank.json)."""
import os, json, random, re
import papers10 as P1
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'p10')
BANK = json.load(open(os.path.join(D, 'bank.json'), encoding='utf-8'))
AR = P1.AR
W = {'a': 0, 'b': 1, 'c': 2, 'd': 3}


def parse(f):
    out, sec = {}, None
    for ln in open(os.path.join(D, f), encoding='utf-8'):
        ln = ln.strip()
        if not ln: continue
        if ln.startswith('# '): no = int(ln[2:]); out[no] = {}; continue
        if ln.startswith('@'): sec = out[no].setdefault(ln[1:], []); continue
        p = [x.strip().replace('//', '<br>') for x in ln.split(' | ')]
        m = int(p[0]); R = random.Random(ln)
        if m == 1 and p[1].startswith('AR '):
            a, r = p[1][3:].split(' && ')
            assert p[2] in W and len(p) == 4, ln
            sec.append((1, f'<b>Assertion (A):</b> {a}<br><b>Reason (R):</b> {r}', AR, f'<b>({p[2]}).</b> {p[3]}'))
        elif m == 1:
            o = [x.strip() for x in p[2].split(' ; ')]; assert len(o) == 4 and len(set(o)) == 4 and len(p) == 4, ln
            ans = o[0]; R.shuffle(o); sec.append((1, p[1], o, f'<b>{ans}.</b> {p[3]}'))
        else:
            assert len(p) == 3, (len(p), ln); sec.append((m, p[1], None, p[2]))
    return out


def bank(key, chapters, no, n, used=[]):
    """n one-mark questions from our chapter practice, spread over the chapters; a question is used once."""
    R = random.Random(f'{key}{no}'); L = []; i = 0; pool = {c: [q for q in BANK[key] if q['c'] == c] for c in chapters}
    for v in pool.values(): R.shuffle(v)
    ch = chapters[:]; R.shuffle(ch)
    while len(L) < n:
        v = pool[ch[i % len(ch)]]; i += 1
        q = next((q for q in v if (key, q['q']) not in used), None)
        if not q: continue
        used.append((key, q['q'])); o = [q['a']] + q['w'][:3]; R.shuffle(o); t = q['q'].strip()
        t = t[:-1].rstrip() + ' ________.' if t.endswith('…') else t
        L.append((1, t, o, f'<b>{q["a"]}.</b> {q["s"]}'))
    return L


def _like(P, no, qs, extra=''):
    assert [len(s['qs']) for s in P['sections']] == [len(q) for q in qs], (P['slug'], no, [len(q) for q in qs])
    return dict(P, slug=P['slug'][:-1] + str(no), title=P['title'][:-1] + str(no), sections=[dict(s, qs=q) for s, q in zip(P['sections'], qs)], no=no, extra=extra)


FROM = ' Some one-mark questions are from our chapter practice sets.'
PAPERS = []
CB = {'physics': ['sound-waves', 'lenses', 'world-of-colours-and-vision', 'magnetic-effect-of-electric-current', 'electric-energy', 'electromagnetic-induction', 'mechanical-advantage'],
      'chemistry': ['nomenclature-and-isomerism', 'reactions-of-organic-compounds', 'periodic-table-and-electron-configuration', 'gas-laws-and-mole-concept', 'electrochemistry', 'metals', 'compounds-of-industrial-importance'],
      'biology': ['genetics-of-life', 'paths-of-evolution', 'behind-sensations', 'chemoreception-in-organisms', 'immunity-and-healthcare', 'biology-and-technology']}
for P, f in ((P1.CBSE_MATHS, 'cbse_maths.txt'), (P1.KER_MATHS, 'ker_maths.txt')):
    for no, S in parse(f).items(): PAPERS.append(_like(P, no, list(S.values())))
for no, S in parse('cbse_science.txt').items():
    v = list(S.values()); PAPERS.append(_like(P1.CBSE_SCI, no, [bank('s', sorted({q['c'] for q in BANK['s']}), no, 18) + v[0]] + v[1:], FROM))
for P, k in ((P1.KER_PHY, 'physics'), (P1.KER_CHE, 'chemistry'), (P1.KER_BIO, 'biology')):
    for no, S in parse(f'ker_{k}.txt').items(): PAPERS.append(_like(P, no, [bank('ks', CB[k], no, 5)] + list(S.values()), FROM))
