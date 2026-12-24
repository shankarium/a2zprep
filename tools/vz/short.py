"""Short forms used by the state GK lessons: K = cards, T = timeline, Z = zoomed state map."""
from kit import *
import json as _j, os as _o
_G = _j.load(open(_o.path.join(_o.path.dirname(__file__), '..', 'states-geo.json'), encoding='utf-8'))
def _s(*p):
    t = '. '.join(x.strip().replace(' · ', ', ').replace('→', 'to').replace('–', ' to ').replace(' c.', ' century').replace('BCE', 'B C E') for x in p if x.strip())
    return t + ('' if t[-1] in '.?!' else '.')
def K(t, rows, cols=2):
    """cards from lines 'emoji | head | sub'"""
    r = [[a.strip() for a in x.split('|')] for x in rows.strip().splitlines()]
    return cards(t, [(e, h, s, _s(h + (': ' + s if s else ''))) for e, h, s in (a + [''] * (3 - len(a)) for a in r)], cols=cols)
def T(t, rows):
    r = [[a.strip() for a in x.split('|')] for x in rows.strip().splitlines()]
    return timeline(t, [(y, h, s, _s(y + ': ' + h, s)) for y, h, s in (a + [''] * (3 - len(a)) for a in r)])
def Z(t, st, say, pts, pad=.5):
    """zoomed map of one state; pts 'name lon lat step side'"""
    v = [_G[a] for a in ([st] if isinstance(st, str) else st)]
    xs = [r[i] for a in v for r in a for i in range(0, len(r), 2)]; ys = [r[i] for a in v for r in a for i in range(1, len(r), 2)]
    x0, x1, y0, y1 = min(xs) - pad, max(xs) + pad, min(ys) - pad, max(ys) + pad
    k = .9
    if (x1 - x0) * k < (y1 - y0) * .95: d = ((y1 - y0) * .95 / k - (x1 - x0)) / 2; x0 -= d; x1 += d   # keep the picture from being too tall
    P_ = []
    for l in pts.strip().splitlines():
        n_, a, b, s, *sd = [q.strip() for q in l.split('|')]; P_.append((float(a), float(b), n_, int(s), *(sd or [])))
    return india(t, say, states=[(a, mix(YE, .55), 0) for a in ([st] if isinstance(st, str) else st)], pts=P_, box=(x0, x1, y0, y1))
