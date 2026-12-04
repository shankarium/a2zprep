"""Merge exam-specific questions from qx/ into data.json (idempotent)."""
import json, os, sys, importlib, pkgutil
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
P = os.path.join(os.path.dirname(HERE), 'data.json'); d = json.load(open(P))
import qx
for m in sorted(pkgutil.iter_modules(qx.__path__), key=lambda m: m.name):
    importlib.import_module('qx.' + m.name)
new = qx.QS
ids = {q['id'] for q in new}
assert len(ids) == len(new)
texts = set()
for q in new:
    k = q['q'].split('\n\n')[-1].strip().lower()
    key = (q['x'], q['q'].strip().lower())
    assert key not in texts, ('dup', q['id']); texts.add(key)
# older questions removed because the same question existed under another exam
DROP = {'G04', 'G39', 'NG5', 'G63', 'NG15', 'S42', 'BI24', 'HS5', 'NR1', 'G01', 'NG2', 'NG9', 'NG11', 'G54', 'G55', 'CH08', 'TR03', 'LR15', 'NR18', 'NQ10'}
keep = [q for q in d['questions'] if '-' not in q['id'] and q['id'] not in DROP]
d['questions'] = keep + new
json.dump(d, open(P, 'w'), ensure_ascii=False, separators=(',', ':'))
from collections import Counter
c = Counter(q['x'] for q in d['questions'])
print(len(new), 'new;', len(d['questions']), 'total')
print(sorted(c.items(), key=lambda x: x[1]))
