"""Hindi versions of the visual lessons. tools/vz/hi/<lesson id>.json holds {English text: Hindi text} for one lesson.
The lesson file is run again with every label swapped, so the Hindi picture is drawn, wrapped and measured like the English one.
  python3 tools/vz_hi.py list <id> ...        numbered English text of a lesson, in the order in which the Hindi lines must come
  python3 tools/vz_hi.py add <file.txt>       '## id' then one Hindi line per English line ('=' keeps the English)
If the English of a lesson changes, its Hindi version is left out and named in the build log until it is translated again."""
import os, re, ast, sys, json, glob, copy
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [HERE, os.path.join(HERE, 'vz')]
import kit
DIR = os.path.join(HERE, 'vz', 'hi'); DEV = re.compile('[\u0900-\u097f]')
FIX = {'Remember': 'याद रखें', '⭐ In one look': '⭐ एक नज़र में'}
need = lambda s: bool(re.search('[A-Za-z]{2}', s)) and not DEV.search(s)


def runs(want):
    """Run only the lesson(...) statements we want, each with its own labels. Yields (id, run) pairs."""
    for f in sorted(glob.glob(os.path.join(HERE, 'vz', 'l_*.py'))):
        src = open(f, encoding='utf-8').read(); ns = {'__file__': f, '__name__': 'vzhi'}
        if 'MORE4' in src and os.path.basename(f).startswith('l_99'): continue
        for nd in ast.parse(src).body:
            code = compile(ast.Module([nd], []), f, 'exec')
            c = nd.value if isinstance(nd, ast.Expr) and isinstance(nd.value, ast.Call) and getattr(nd.value.func, 'id', '') == 'lesson' else None
            if c is None:   # imports and helpers; lessons made in a loop here must not be added twice
                keep = list(kit.LESSONS); kit.LESSONS[:] = [dict(id='-', url='-', title='-', scenes=[], also=[])]; exec(code, ns); kit.LESSONS[:] = keep; continue
            u = eval(compile(ast.Expression(c.args[0]), f, 'eval'), ns); i = u.strip('/').replace('/', '--')
            for k in c.keywords:
                if k.arg == 'id': i = eval(compile(ast.Expression(k.value), f, 'eval'), ns) or i
            if i in want: yield i, lambda: exec(code, ns)


def draw(run, tr):
    keep = list(kit.LESSONS); kit.LESSONS.clear(); kit.TR = tr
    try: run(); return kit.LESSONS[0]
    finally: kit.TR = None; kit.LESSONS[:] = keep


def texts(l, labels):
    o = [l['title']]
    for s in l['scenes']: o += [s['t'], *s['say']] if 'svg' in s else [s['q'], *s['o'], s['why']]
    return [x for x in dict.fromkeys(o + labels) if x not in FIX and need(x)]


def english(want):
    out = {}
    for i, run in runs(set(want)):
        lab = []; l = draw(run, lambda s: (lab.append(s), s)[1]); out[i] = texts(l, lab)
    return out


def memory(skip=()):
    """Lines of two or more words already translated in another lesson: they need not be typed again."""
    M = {}
    for f in sorted(glob.glob(os.path.join(DIR, '*.json'))):
        if os.path.basename(f)[:-5] not in skip: M.update({a: b for a, b in json.load(open(f, encoding='utf-8')).items() if len(a.split()) > 1})
    return M


def todo(E, order):
    """Per lesson, the lines that must be typed: not in memory and not in an earlier lesson of the same batch."""
    M = set(memory(E)); out = {}
    for i in order:
        out[i] = [x for x in E[i] if x not in M]; M |= {x for x in E[i] if len(x.split()) > 1}
    return out


def load(LS):
    """{id: Hindi lesson} for every lesson whose translation is complete."""
    H = {os.path.basename(f)[:-5]: json.load(open(f, encoding='utf-8')) for f in glob.glob(os.path.join(DIR, '*.json'))}; out = {}; late = []
    for i, run in runs(set(H)):
        D = {**H[i], **FIX}; miss = []
        def t(s):
            if s in D: return D[s]
            if need(s): miss.append(s)
            return s
        l = copy.copy(draw(run, t)); l['title'] = t(l['title']); sc = []
        for s in l['scenes']:
            s = dict(s); sc.append(s)
            if 'svg' in s: s['t'] = t(s['t']); s['say'] = [t(x) for x in s['say']]
            else: s['q'], s['o'], s['why'] = t(s['q']), [t(x) for x in s['o']], t(s['why']); assert len(set(s['o'])) == len(s['o']), ('two equal options', i)
        l['scenes'] = sc
        if miss: late.append((i, miss[0])); continue
        out[i] = l
    assert not kit.ERRS, kit.ERRS
    if late: print('Hindi lesson left out, English text changed:', late[:5], len(late))
    return out


if __name__ == '__main__':
    if sys.argv[1] == 'list':
        E = english(sys.argv[2:])
        for i, v in todo(E, sys.argv[2:]).items(): print('##', i); print('\n'.join(v))
    else:
        T = {b.split('\n', 1)[0].strip(): [x.strip() for x in b.split('\n')[1:] if x.strip()] for b in open(sys.argv[2], encoding='utf-8').read().split('## ')[1:]}
        E = english(T); os.makedirs(DIR, exist_ok=True); M = memory(T); N = todo(E, list(T)); bad = 0
        for i, h in T.items():
            v = N[i]
            if len(v) != len(h):
                bad += 1; print('OUT OF STEP', i, 'English', len(v), 'Hindi', len(h))
                num = lambda x: sorted(re.findall(r'\d+', x)); k = next((k for k, (a, b) in enumerate(zip(v, h)) if num(a) != num(b)), min(len(v), len(h)) - 1)
                print('\n'.join(f'   {a} = {b}' for a, b in list(zip(v, h))[max(0, k - 5):k + 2])); continue
            for a, b in zip(v, h):   # numbers must be the same in both
                if b != '=' and sorted(re.findall(r'\d+', a)) != sorted(re.findall(r'\d+', b)): print('numbers differ:', i, '|', a, '|', b)
            D = {a: a if b == '=' else b for a, b in zip(v, h)}; M.update({a: b for a, b in D.items() if len(a.split()) > 1})
            json.dump({x: D.get(x) or M[x] for x in E[i]}, open(os.path.join(DIR, i + '.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
        print('saved', len(T) - bad, 'out of step', bad)
