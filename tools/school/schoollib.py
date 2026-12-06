"""Shared helpers for writing School lessons (Class 6–9)."""
from lessons10 import L, key, fb, ex, warn, ul
from more10m import fig, sec, p, axes, para, lines, OR, BL, GR, PK, PU
from more10x import plot
from more10s import ball, arrow, flow
import math

def T(rows, head=None):
    h = ('<tr>' + ''.join(f'<th>{c}</th>' for c in head) + '</tr>') if head else ''
    return '<table>' + h + ''.join('<tr>' + ''.join(f'<td>{c}</td>' for c in r) + '</tr>' for r in rows) + '</table>'

def lesson(one, steps, ideas, box=None, example=None, mistakes=None):
    """one-line summary, step-by-step section (html), key ideas list, formula box lines, worked example (q, steps...), mistakes list"""
    parts = [key(one), sec('Understand it step by step', *steps), '<h2>Key ideas</h2>', ul(*ideas)]
    if box: parts.append(fb(*box))
    if example: parts.append(ex(*example))
    if mistakes: parts.append(warn(*mistakes))
    return L(*parts)

def numline(a, b, marks=(), W=340):
    n = b - a; sx = lambda v: 20 + (v - a) / n * (W - 40)
    out = f'<path d="M10 40H{W - 10}" stroke="currentColor" stroke-width="2"/>' + ''.join(f'<path d="M{sx(v)} 34v12" stroke="currentColor"/><text x="{sx(v)}" y="62" text-anchor="middle" font-size="12">{v}</text>' for v in range(a, b + 1))
    for v, t, c in marks:
        out += f'<circle cx="{sx(v)}" cy="40" r="6" fill="{c}"/><text x="{sx(v)}" y="24" text-anchor="middle" font-weight="700" fill="{c}" font-size="12">{t}</text>'
    return out

def flowfig(items, cols, label, cap, bw=74):
    """flow chart that sizes itself: items use '|' for line breaks"""
    n = len(items); w = n * bw + (n - 1) * 22
    return fig(w, 80, f'<g font-size="11">{flow(items, cols, w=w, bw=bw)}</g>', label, cap)
