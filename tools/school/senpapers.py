"""Full practice papers for Class 11 and 12 Physics, Chemistry, Biology and Maths, put together from A2Z Prep's own chapter questions.
Section plan: Physics, Chemistry, Biology 70 marks (16 x 1, 5 x 2, 7 x 3, 2 x 4, 3 x 5); Maths 80 marks (20 x 1, 5 x 2, 6 x 3, 4 x 5, 3 x 4)."""
import json, os, random, re, html
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'senior')
ONE = json.load(open(os.path.join(D, 'onemark.json'), encoding='utf-8'))
PLAN = {'maths': (80, [('A', 1, 20), ('B', 2, 5), ('C', 3, 6), ('D', 5, 4), ('E', 4, 3)])}
SCI = (70, [('A', 1, 16), ('B', 2, 5), ('C', 3, 7), ('D', 4, 2), ('E', 5, 3)])
_h = lambda s: re.sub(r'<(?![a-zA-Z/])', '&lt;', s)


def papers(DATA, SN, count=2):
    out = []; fmt = SN.fmt
    for cls in (12, 11):
        for x in DATA[cls]:
            sub = x['sl']; key = f'{cls}-{sub}'
            if key not in ONE: continue
            SN._SUB = sub
            R = random.Random(key); marks, plan = PLAN.get(sub, SCI); mc = ONE[key][:]; R.shuffle(mc); used = set()
            pool = {m: [] for m in (1, 2, 3, 4, 5)}
            for ch in x['chs']:
                for q in ch['qs']:
                    if q.get('m') in pool and len(q['a']) > 3 and not re.search(r'figure|diagram given|shown (below|above)', q['q'], re.I): pool[q['m']].append((ch['n'], ch['t'], fmt(q['q']), fmt(q['a'])))
            for v in pool.values(): R.shuffle(v)
            def take(m, cc, chapter=None):
                L = [q for q in pool[m] if q[2] not in used and (chapter is None or q[0] == chapter)]
                if not L: return None
                L.sort(key=lambda q: cc.get(q[0], 0)); q = L[0]; used.add(q[2]); cc[q[0]] = cc.get(q[0], 0) + 1; return q
            def joint(ms, cc):
                """One longer question from one chapter: parts (a), (b) with their own marks."""
                chs = sorted({q[0] for q in pool[ms[0]] if q[2] not in used}, key=lambda n: (cc.get(n, 0), R.random()))
                for n in chs:
                    if all(sum(1 for q in pool[m] if q[0] == n and q[2] not in used) >= ms.count(m) for m in ms):
                        qs = [take(m, cc, n) for m in ms]
                        return (n, qs[0][1], ''.join(f'<p><b>Part {i + 1}.</b> {q[2]} <span class="muted">({m} mark{"s" if m > 1 else ""})</span></p>' for i, (q, m) in enumerate(zip(qs, ms))), ''.join(f'<p><b>Part {i + 1}.</b> {q[3]}</p>' for i, q in enumerate(qs)))
                return None
            for no in range(1, count + 1):
                secs, cc, ok = [], {}, True
                for nm, m, k in plan:
                    qs = []
                    if m == 1:
                        cm = {}
                        while len(qs) < k:
                            mc.sort(key=lambda q: cm.get(q['c'], 0)); q = next((q for q in mc if q['q'] not in used and len(q['w']) >= 3), None)
                            if not q: ok = False; break
                            used.add(q['q']); cm[q['c']] = cm.get(q['c'], 0) + 1; o = [q['a']] + q['w'][:3]; R.shuffle(o); s = '' if q['s'].startswith('The correct answer is') else ' ' + _h(q['s'])
                            t = q['q'].strip(); t = t[:-1].rstrip() + ' ________.' if t.endswith('…') else t; qs.append((1, _h(t), [_h(z) for z in o], f'<b>{_h(q["a"])}</b>.{s}'))
                    else:
                        for _ in range(k):
                            q = None
                            if m == 5: q = take(5, cc) or joint([3, 2], cc) or joint([4, 1], cc) or joint([2, 3], cc)
                            elif m == 4: q = take(4, cc) or joint([2, 2], cc) or joint([3, 1], cc)
                            else: q = take(m, cc)
                            if not q: ok = False; break
                            qs.append((m, q[2], None, q[3]))
                    secs.append(dict(name=f'Section {nm}', note=f'{k} questions of {m} mark{"s" if m > 1 else ""} each', qs=qs))
                if not ok: break
                out.append(dict(cls=cls, sub=sub, name=x['name'], no=no, marks=marks, secs=secs, slug=f'{sub}-model-paper-{no}'))
    return out
