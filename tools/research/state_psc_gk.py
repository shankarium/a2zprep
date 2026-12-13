"""Add checked state GK questions to the eight state civil services practice sets (13 Dec 2026).

Source: tools/research/state_psc_gk.json, 64 original questions per state, each answer key checked
against the sources in its `src` field (kept here for checking; not shown on the site) and re-solved
blind by a second checker. Also retags a few general questions in those sets that carried a state tag.

Run from the repo root:  python3 tools/research/state_psc_gk.py   (idempotent)
                         python3 tools/research/state_psc_gk.py --remove   (undo)
"""
import json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
P = os.path.join(HERE, '..', 'data.json')
SRC = os.path.join(HERE, 'state_psc_gk.json')
REL = 'state-gk-2026-12-13'
# Questions from the package that carry a state tag but are about all-India polity or history.
RETAG = {'UT-GS-007', 'UT-GS-008', 'UT-GS-009', 'MH-GS-007', 'TA-GS-010', 'KA-GS-010',
         'WE-GS-009', 'WE-GS-010', 'AN-GS-010'}
RETAG_FROM = {}  # id -> original tag, filled from the state labels

d = json.load(open(P))
Q = d['questions']
remove = '--remove' in sys.argv
sys.path.insert(0, os.path.join(HERE, '..'))
from state_psc import NEW  # noqa: E402

Q[:] = [q for q in Q if q.get('rel') != REL]
lab_of = {c: v[3] for c, v in NEW.items()}
for q in Q:
    if q['id'] in RETAG:
        if remove and q.get('t0'):
            q['t'] = q.pop('t0')
        elif not remove and q['t'] != 'General studies':
            q['t0'] = q['t']
            q['t'] = 'General studies'
if not remove:
    src = json.load(open(SRC))
    for code, items in src.items():
        new = [dict(id=x['id'], s='General Awareness', t=x['t'], ex=[code], x=code, l=x['l'], q=x['q'], o=x['o'], a=x['a'], m=x['m'], rel=REL)
               for x in items]
        last = max(i for i, q in enumerate(Q) if q.get('x') == code)
        Q[last + 1:last + 1] = new
ids = [q['id'] for q in Q]
assert len(ids) == len(set(ids)), 'duplicate ids'
with open(P, 'w') as f:
    json.dump(d, f, ensure_ascii=False, separators=(',', ':'))
    f.write('\n')
print('questions:', len(Q), '(removed)' if remove else '')
