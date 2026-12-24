"""Drawing kit for the visual lessons ("See it in pictures"). Every scene is an SVG 360 wide; parts carry data-k and
appear when sentence k is spoken. Text is measured, so nothing can spill out of its box: a build error is raised instead."""
import math, json, os, html
_WT = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'widths.json'), encoding='utf-8'))   # letter widths, so a build needs no fonts
def width(s, size, bold=True):
    t = _WT['1' if bold else '0']; return sum(t.get(c, 0 if c in '\u200d\ufe0f' else 118 if ord(c) > 0x2FFF else 62) for c in s) * size / 100
W = 360
INK, MU, WH, LINE = '#16213e', '#5a6484', '#ffffff', '#d5dbea'
BL, OR, GR, PK, PU, TE, RD, YE, BR = '#3b6fe0', '#e8780c', '#2b9348', '#d6336c', '#7048e8', '#0c8599', '#d92d20', '#f5b301', '#8d5524'
CYC = [BL, OR, GR, PK, PU, TE, RD, BR]
class Err(Exception): pass
ERRS = []
def mix(c, w=.86, to='#ffffff'):
    a = [int(c[i:i+2], 16) for i in (1, 3, 5)]; b = [int(to[i:i+2], 16) for i in (1, 3, 5)]
    return '#' + ''.join(f'{round(x + (y - x) * w):02x}' for x, y in zip(a, b))
def n(v): return f'{v:.1f}'.rstrip('0').rstrip('.')
def esc(s): return html.escape(str(s), quote=False)
def wrap(s, size, mw, bold=True):
    out, cur = [], ''
    for part in str(s).split('¶'):
        cur = ''
        for w in part.split(' '):
            t = (cur + ' ' + w).strip()
            if cur and width(t, size, bold) > mw: out.append(cur); cur = w
            else: cur = t
        out.append(cur)
    return out
def fit(s, size, mw, lines=1, bold=True, mn=10):
    z = size
    while z >= mn:
        L = wrap(s, z, mw, bold)
        if len(L) <= lines and all(width(x, z, bold) <= mw for x in L): return L, z
        z -= .5
    ERRS.append(f'text does not fit: "{s}" in {mw:.0f}px x {lines} line(s)')   # stops the build (vz_build.load)
    return wrap(s, mn, mw, bold), mn
TR = None   # set by vz_hi.py while a lesson is drawn in Hindi: English label -> Hindi label
class Done(str): pass   # already translated and wrapped
def tr(s): return TR(str(s)) if TR and s not in ('', None) and not isinstance(s, Done) else s
def tx(x, y, s, size=14, c=INK, b=True, a='middle', mw=None, lines=1, lh=1.2, mid=True, op=None):
    """Text block; y is the centre of the block (mid) or the first baseline."""
    if s == '' or s is None: return ''
    s = tr(s)
    L, z = fit(s, size, mw, lines, b) if mw else ([str(s)], size)
    y0 = y - (len(L) - 1) * z * lh / 2 + z * .35 if mid else y
    return ''.join(f'<text x="{n(x)}" y="{n(y0 + i * z * lh)}" font-size="{n(z)}" font-weight="{700 if b else 500}" text-anchor="{a}" fill="{c}"{f" opacity=\"{op}\"" if op else ""}>{esc(l)}</text>' for i, l in enumerate(L))
def em(x, y, e, size=24): return f'<text x="{n(x)}" y="{n(y + size * .36)}" font-size="{size}" text-anchor="middle">{e}</text>'
def R(x, y, w, h, f=WH, r=10, s=None, sw=1.5, op=None, d=None): return f'<rect x="{n(x)}" y="{n(y)}" width="{n(max(0,w))}" height="{n(max(0,h))}" rx="{r}" fill="{f}"' + (f' stroke="{s}" stroke-width="{sw}"' if s else '') + (f' opacity="{op}"' if op else '') + (f' stroke-dasharray="{d}"' if d else '') + '/>'
def C(x, y, r, f=WH, s=None, sw=2, op=None): return f'<circle cx="{n(x)}" cy="{n(y)}" r="{n(r)}" fill="{f}"' + (f' stroke="{s}" stroke-width="{sw}"' if s else '') + (f' opacity="{op}"' if op else '') + '/>'
def L(x1, y1, x2, y2, c=INK, w=2, d=None, draw=False): return f'<line x1="{n(x1)}" y1="{n(y1)}" x2="{n(x2)}" y2="{n(y2)}" stroke="{c}" stroke-width="{w}" stroke-linecap="round"' + (f' stroke-dasharray="{d}"' if d else ' pathLength="1" class="dr"' if draw else '') + '/>'
def P(d, c=INK, w=2.5, f='none', draw=True, dash=None, op=None): return f'<path d="{d}" fill="{f}" stroke="{c}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round"' + (f' stroke-dasharray="{dash}"' if dash else ' pathLength="1" class="dr"' if draw else '') + (f' opacity="{op}"' if op else '') + '/>'
def poly(pts, f=WH, s=INK, w=2, op=None): return f'<polygon points="{" ".join(n(a) + "," + n(b) for a, b in pts)}" fill="{f}" stroke="{s}" stroke-width="{w}" stroke-linejoin="round"' + (f' opacity="{op}"' if op else '') + '/>'
def arr(x1, y1, x2, y2, c=INK, w=2.5, h=8, draw=True):
    a = math.atan2(y2 - y1, x2 - x1); bx, by = x2 - h * .7 * math.cos(a), y2 - h * .7 * math.sin(a)
    q = lambda o: f'{n(x2 - h * math.cos(a + o))} {n(y2 - h * math.sin(a + o))}'
    return L(x1, y1, bx, by, c, w, draw=draw) + f'<path d="M{n(x2)} {n(y2)}L{q(.5)}L{q(-.5)}Z" fill="{c}"/>'
def arc(cx, cy, r, a0, a1):
    """Path of an arc, angles in degrees, 0 = right, counter-clockwise."""
    p = lambda a: (cx + r * math.cos(math.radians(a)), cy - r * math.sin(math.radians(a)))
    (x0, y0), (x1, y1) = p(a0), p(a1)
    return f'M{n(x0)} {n(y0)}A{n(r)} {n(r)} 0 {1 if abs(a1 - a0) > 180 else 0} {0 if a1 > a0 else 1} {n(x1)} {n(y1)}'
def move(path, dur=3, r=5, c=OR, begin=0): return f'<circle r="{r}" fill="{c}"><animateMotion dur="{dur}s" begin="{begin}s" repeatCount="indefinite" path="{path}"/></circle>'
def g(k, s, an='pop'): return f'<g data-k="{k}" class="{an}">{s}</g>' if s else ''
def scene(t, say, svg, h=240): return dict(t=t, say=[s for s in say], svg=svg, h=round(h))

# ---------- ready-made picture types. Items are tuples; the last value is the spoken sentence.
def _node(x, y, w, h, c, e, head, sub):
    s = R(x, y, w, h, WH, 12, mix(c, .45), 1.5) + R(x, y, 5, h, c, 2.5)
    tw = w - (58 if e else 24); x0 = x + (50 if e else 15)
    if e: s += C(x + 28, y + h / 2, 17, mix(c, .82)) + em(x + 28, y + h / 2, e, 18)
    if sub: s += tx(x0, y + h * .29, head, 14, INK, True, 'start', tw) + tx(x0, y + h * .67, sub, 11.5, MU, False, 'start', tw, 2, 1.15)
    else: s += tx(x0, y + h / 2, head, 14, INK, True, 'start', tw, 2)
    return s
def flow(t, items, intro=None, arrows=True, colors=None):
    """Chain from top to bottom: (emoji, head, sub, say)."""
    o = 1 if intro else 0; nh = 50 if len(items) <= 5 else 42; gap = 16 if arrows and len(items) <= 5 else 9; y = 10; s = ''
    for i, (e, a, b, _) in enumerate(items):
        c = (colors or CYC)[i % 8]; x = _node(20, y, 320, nh, c, e, a, b)
        if i and arrows: x = arr(180, y - gap + 1, 180, y - 1, MU, 2.5, 7, False) + x
        s += g(i + o, x, 'up'); y += nh + gap
    return scene(t, ([intro] if intro else []) + [i[3] for i in items], s, y - gap + 10)
def cards(t, items, intro=None, cols=2):
    """Picture cards in a grid: (emoji, head, sub, say)."""
    o = 1 if intro else 0; w = (332 - (cols - 1) * 8) / cols; ch = 98 if cols == 2 else 116; hy, by = (51, 77) if cols == 2 else (56, 92); s = ''
    for i, (e, a, b, _) in enumerate(items):
        c = CYC[i % 8]; x = 14 + (i % cols) * (w + 8); y = 10 + (i // cols) * (ch + 8)
        if i == len(items) - 1 and len(items) % cols == 1 and cols == 2: x = 14 + (332 - w) / 2
        s += g(i + o, R(x, y, w, ch, WH, 14, mix(c, .45)) + R(x, y, w, 38, mix(c, .84), 14) + em(x + w / 2, y + 20, e, 22) + tx(x + w / 2, y + hy, a, 13.5, mix(c, .35, '#000000'), True, 'middle', w - 8, 1 if cols == 2 else 2, 1.05) + tx(x + w / 2, y + by, b, 11, MU, False, 'middle', w - 10, 3, 1.12), 'pop')
    return scene(t, ([intro] if intro else []) + [i[3] for i in items], s, 20 + math.ceil(len(items) / cols) * (ch + 8) - 8)
def cycle(t, items, centre, intro=None, spin=True):
    """Ring of stages: (emoji, label, say)."""
    o = 1 if intro else 0; N = len(items); cx, cy, r = 180, 150, 98; s = C(cx, cy, r, 'none', LINE, 5)
    if spin: s += move(f'M{cx} {cy - r}A{r} {r} 0 1 1 {cx - .1} {cy - r}', 7, 6, OR)
    s += tx(cx, cy, centre, 15, INK, True, 'middle', 104, 3)
    for i, (e, a, _) in enumerate(items):
        q = math.radians(-90 + 360 * i / N); x, y = cx + r * math.cos(q), cy + r * math.sin(q); c = CYC[i % 8]
        lx = max(46, min(314, x + 18 * math.cos(q))); ly = y + 34 if math.sin(q) > -.2 else y - 32
        s += g(i + o, C(x, y, 21, mix(c, .8), c, 2.5) + em(x, y, e, 20) + tx(lx, ly, a, 12, mix(c, .3, '#000000'), True, 'middle', 92, 2, 1.1), 'pop')
    return scene(t, ([intro] if intro else []) + [i[2] for i in items], s, 304)
def timeline(t, items, intro=None):
    """(year, head, sub, say) down a line."""
    o = 1 if intro else 0; st = 46 if len(items) <= 5 else 39; y = 30; s = L(92, 14, 92, 20 + st * (len(items) - 1) + 20, LINE, 5)
    for i, (yr, a, b, _) in enumerate(items):
        c = CYC[i % 8]
        s += g(i + o, C(92, y, 8, c, WH, 3) + tx(78, y, yr, 14, c, True, 'end', 70) + (tx(108, y - 8, a, 13.5, INK, True, 'start', 240) + tx(108, y + 9, b, 11.5, MU, False, 'start', 240) if b else tx(108, y, a, 13.5, INK, True, 'start', 240, 2)), 'side'); y += st
    return scene(t, ([intro] if intro else []) + [i[3] for i in items], s, y - st + 30)
def versus(t, A, B, rows, intro=None, ca=BL, cb=OR):
    """Two columns: A, B = (emoji, name); rows = (left, right, say) or (left, right, say, label)."""
    o = 1 if intro else 0; rh = 46; s = ''
    for (e, a), x, c in ((A, 12, ca), (B, 184, cb)): s += R(x, 8, 164, 42, c, 12) + em(x + 22, 29, e, 20) + tx(x + 96, 29, a, 14.5, WH, True, 'middle', 122, 2, 1.05)
    y = 58
    for i, r in enumerate(rows):
        lab = r[3] if len(r) > 3 else None; x = ''
        if lab: x += tx(180, y + 6, lab, 10.5, MU, True, 'middle', 200); y += 14
        x += R(12, y, 164, rh, mix(ca, .88), 10) + tx(94, y + rh / 2, r[0], 13, INK, True, 'middle', 150, 3, 1.1) + R(184, y, 164, rh, mix(cb, .88), 10) + tx(266, y + rh / 2, r[1], 13, INK, True, 'middle', 150, 3, 1.1)
        s += g(i + o, x, 'up'); y += rh + 7
    return scene(t, ([intro] if intro else []) + [r[2] for r in rows], s, y + 4)
def tree(t, root, kids=None, intro=None, e='🏛️'):
    if not isinstance(root, str): t, root, kids, intro = t + ' at a glance', t, root, kids   # tree(root, kids, intro)
    o = 1 if intro else 0; N = len(kids); two = N > 3; s = R(90, 10, 180, 42, INK, 12) + tx(180, 31, f'{e} {root}', 15, WH, True, 'middle', 164, 2, 1.05)
    cols = 2 if two else N; w = (336 - (cols - 1) * 8) / cols; ch = 92
    for i, (ee, a, b, _) in enumerate(kids):
        c = CYC[i % 8]; x = 12 + (i % cols) * (w + 8); y = 78 + (i // cols) * (ch + 12)
        if two and N % 2 and i == N - 1: x = 12 + (336 - w) / 2
        ln = P(f'M180 52V65H{n(x + w / 2)}V{n(y)}', mix(c, .3), 2) if i < cols else ''
        s += g(i + o, ln + R(x, y, w, ch, WH, 12, c, 1.8) + em(x + w / 2, y + 19, ee, 20) + tx(x + w / 2, y + 42, a, 13, mix(c, .3, '#000000'), True, 'middle', w - 10, 2, 1.05) + tx(x + w / 2, y + 71, b, 11, MU, False, 'middle', w - 10, 3, 1.12), 'pop')
    return scene(t, ([intro] if intro else []) + [k[3] for k in kids], s, 78 + math.ceil(N / cols) * (ch + 12) - 2)
def pyramid(t, levels, intro=None):
    """Top to bottom: (label, sub, say); revealed bottom to top."""
    o = 1 if intro else 0; N = len(levels); h = min(52, 230 / N); s = ''
    for i, (a, b, _) in enumerate(levels):
        y = 12 + i * h; w0, w1 = 104 + 226 * i / N, 104 + 226 * (i + 1) / N; c = CYC[i % 8]
        s += g(N - 1 - i + o, poly([(180 - w0 / 2, y), (180 + w0 / 2, y), (180 + w1 / 2, y + h - 4), (180 - w1 / 2, y + h - 4)], c, c, 1) + tx(180, y + h / 2 - (8 if b else 2), a, 13, WH, True, 'middle', max(70, w0 - 4)) + (tx(180, y + h / 2 + 9, b, 11, WH, False, 'middle', w0) if b else ''), 'pop')
    return scene(t, ([intro] if intro else []) + [l[2] for l in reversed(levels)], s, 20 + N * h)
def bars(t, items, intro=None, note=None):
    """(label, value, shown, say)."""
    o = 1 if intro else 0; m = max(i[1] for i in items); s = ''; y = 12
    for i, (a, v, d, _) in enumerate(items):
        c = CYC[i % 8]; w = max(6, 236 * v / m)
        s += g(i + o, tx(16, y + 7, a, 13, INK, True, 'start', 320) + f'<rect x="16" y="{y + 17}" width="{n(w)}" height="22" rx="6" fill="{c}" class="gx"/>' + tx(16 + w + 7, y + 28, d, 14, c, True, 'start', 336 - w - 8), 'fade'); y += 50
    if note: s += tx(180, y + 8, note, 12, MU, False, 'middle', 330, 2); y += 26
    return scene(t, ([intro] if intro else []) + [i[3] for i in items], s, y)
def pie(t, parts, intro=None, centre=''):
    """(label, share, shown, say)."""
    o = 1 if intro else 0; tot = sum(p[1] for p in parts); a = 90; s = ''; y = 128 - (len(parts) - 1) * 21
    for i, (l, v, d, _) in enumerate(parts):
        c = CYC[i % 8]; b = a - 360 * v / tot
        s += g(i + o, P(arc(98, 128, 58, a - .8, b + .8), c, 40, draw=False).replace('stroke-linecap="round"', '') + R(192, y - 8, 14, 16, c, 4) + tx(213, y - 7, l, 13, INK, True, 'start', 138) + tx(213, y + 9, d, 12, c, True, 'start', 138), 'fade'); a = b; y += 42
    return scene(t, ([intro] if intro else []) + [p[3] for p in parts], s + tx(98, 128, centre, 14, INK, True, 'middle', 66, 3), 256)
def hub(t, centre, items, intro=None):
    """Mind map: (emoji, label, say) around a centre."""
    o = 1 if intro else 0; N = len(items); big = N > 6; cx, cy = 180, 160 if big else 148; rx, ry, bw = (130, 124, 88) if big else (124, 106, 104); s = ''
    for i, (e, a, _) in enumerate(items):
        a = tr(a); q = math.radians(-90 + 360 * i / N); x, y = cx + rx * math.cos(q), cy + ry * math.sin(q); c = CYC[i % 8]
        s += g(i + o, L(cx, cy, x, y, mix(c, .4), 3, draw=True) + R(x - bw / 2, y - 25, bw, 50, WH, 14, c, 2) + em(x, y - 10, e, 18) + tx(x, y + 12, a, 11.5, INK, True, 'middle', bw - 8, 1 if width(a, 10.5) < bw - 8 else 2, 1.02), 'pop')
    return scene(t, ([intro] if intro else []) + [i[2] for i in items], s + C(cx, cy, 36, INK) + tx(cx, cy, centre, 13.5, WH, True, 'middle', 62, 3, 1.1), 322 if big else 296)
def formula(t, big, parts, intro=None, note=None):
    """One big formula, then what each symbol means: (symbol, meaning, say)."""
    s = g(0, R(16, 10, 328, 62, INK, 16) + tx(180, 41, big, 25, WH, True, 'middle', 304), 'pop'); y = 84
    for i, (a, b, _) in enumerate(parts):
        c = CYC[i % 8]; s += g(i + 1, R(16, y, 328, 36, mix(c, .88), 10) + R(16, y, 78, 36, c, 10) + tx(55, y + 18, a, 16, WH, True, 'middle', 72) + tx(104, y + 18, b, 13, INK, True, 'start', 234, 2, 1.1), 'side'); y += 42
    if note: s += g(len(parts), tx(180, y + 10, note, 12.5, MU, True, 'middle', 330, 2)); y += 28
    return scene(t, [intro or big] + [p[2] for p in parts], s, y + 6)
def board(t, problem, lines, ans=None):
    """Worked example on a chalk board: problem = (shown, say), lines = (shown, say). The last line is the answer."""
    P_ = [Done(x) for x in wrap(tr(problem[0]), 14.5, 306)]; top = 26 + 18 * len(P_); st = 36; h = top + st * len(lines) + 20
    s = R(8, 8, 344, h - 16, '#173f35', 14, '#8d5524', 5) + ''.join(tx(26, 32 + 18 * i, l, 14.5, '#ffe08a', True, 'start') for i, l in enumerate(P_))
    for i, (a, _) in enumerate(lines):
        y = top + 24 + st * i; last = i == len(lines) - 1
        s += g(i + 1, (R(20, y - 15, 320, 30, '#ffe08a', 8) if last else '') + tx(30, y, a, 16, '#173f35' if last else WH, True, 'start', 302), 'side')
    return scene(t, [problem[1]] + [l[1] for l in lines], s, h)
def grid100(t, k, c=OR, say=(), notes=(), cols=10, tot=100):
    """Hundred-square: k coloured; notes appear at the side."""
    z = 18; s = ''.join(R(14 + (j % cols) * z, 14 + (j // cols) * z, z - 2.5, z - 2.5, mix(BL, .85), 3) for j in range(tot))
    s += g(1, ''.join(R(14 + (j % cols) * z, 14 + (j // cols) * z, z - 2.5, z - 2.5, c, 3) for j in range(k)))
    for i, a in enumerate(notes): s += g(i + 1, tx(276, 50 + i * 50, a, 18 if i else 20, c if i else INK, True, 'middle', 146, 2))
    return scene(t, say, s, 14 + tot / cols * z + 12)
class G:
    """Graph paper: G(x0,x1,y0,y1) then .c(function,k), .pt, .lab ..."""
    def __init__(s, x0, x1, y0, y1, xl='x', yl='y', h=230, grid=True, l=34, b=26):
        s.a, s.b, s.c_, s.d, s.h, s.l, s.bm = x0, x1, y0, y1, h, l, b; s.s = ''
        s.s += R(l, 12, 346 - l, h - b - 12, WH, 6, LINE, 1)
        if grid:
            for i in range(1, 8): s.s += L(l + (346 - l) * i / 8, 12, l + (346 - l) * i / 8, h - b, '#eef1f8', 1)
            for i in range(1, 6): s.s += L(l, 12 + (h - b - 12) * i / 6, 346, 12 + (h - b - 12) * i / 6, '#eef1f8', 1)
        ax = s.X(0) if x0 < 0 < x1 else l; ay = s.Y(0) if y0 < 0 < y1 else h - b
        s.s += arr(l, ay, 350, ay, INK, 2, 7, False) + arr(ax, h - b, ax, 6, INK, 2, 7, False) + tx(340, h - 10, xl, 12, MU, True, 'end', 230) + tx(l + 2 if ax == l else ax + 8, 14, yl, 12, MU, True, 'start', 160, mid=False).replace('y="14"', 'y="24"')
    def X(s, x): return s.l + (346 - s.l) * (x - s.a) / (s.b - s.a)
    def Y(s, y): return s.h - s.bm - (s.h - s.bm - 12) * (y - s.c_) / (s.d - s.c_)
    def path(s, f, x0=None, x1=None, N=110):
        x0 = s.a if x0 is None else x0; x1 = s.b if x1 is None else x1; d = ''
        for i in range(N + 1):
            x = x0 + (x1 - x0) * i / N
            try: y = f(x)
            except Exception: continue
            if s.c_ - 1e-9 <= y <= s.d + 1e-9: d += ('L' if d else 'M') + f'{n(s.X(x))} {n(s.Y(y))}'
        return d
    def c(s, f, k, col=BL, w=3.5, x0=None, x1=None, dash=None): s.s += g(k, P(s.path(f, x0, x1), col, w, dash=dash), 'fade'); return s
    def pt(s, x, y, k, lab='', col=RD, dx=8, dy=-10, a='start'): s.s += g(k, C(s.X(x), s.Y(y), 5.5, col, WH, 2) + (tx(s.X(x) + dx, s.Y(y) + dy, lab, 12.5, col, True, a) if lab else '')); return s
    def lab(s, x, y, t, k, col=INK, size=13, a='middle', mw=150, lines=2): s.s += g(k, tx(s.X(x), s.Y(y), t, size, col, True, a, mw, lines), 'fade'); return s
    def ln(s, x0, y0, x1, y1, k, col=MU, w=2, dash='5 5', arrow=False): s.s += g(k, (arr if arrow else L)(s.X(x0), s.Y(y0), s.X(x1), s.Y(y1), col, w) if arrow or not dash else L(s.X(x0), s.Y(y0), s.X(x1), s.Y(y1), col, w, dash), 'fade'); return s
    def area(s, f, x0, x1, k, col=OR, base=0): s.s += g(k, f'<path d="M{n(s.X(x0))} {n(s.Y(base))}{s.path(f, x0, x1).replace("M", "L", 1)}L{n(s.X(x1))} {n(s.Y(base))}Z" fill="{col}" opacity=".3"/>', 'fade'); return s
    def raw(s, k, x, an='pop'): s.s += g(k, x, an); return s
    def go(s, t, say): return scene(t, say, s.s, s.h)
def balance(t, left, right, say, tilt=0, notes=()):
    """Weighing balance: left/right = lists of (text, k)."""
    s = P('M180 40V196M130 200H230', BR, 6, draw=False) + C(180, 38, 7, YE, BR, 2) + L(70, 52 + tilt, 290, 52 - tilt, BR, 5)
    for x, dy, its, c in ((70, tilt, left, BL), (290, -tilt, right, OR)):
        s += L(x, 52 + dy, x - 40, 140 + dy, MU, 1.5) + L(x, 52 + dy, x + 40, 140 + dy, MU, 1.5) + P(f'M{x - 54} {140 + dy}H{x + 54}Q{x} {182 + dy} {x - 54} {140 + dy}Z', c, 2, mix(c, .6), False)
        for i, (a, k) in enumerate(its): s += g(k, R(x - 50, 112 - i * 28 + dy, 100, 25, c, 6) + tx(x, 125 - i * 28 + dy, a, 12, WH, True, 'middle', 94), 'drop')
    for i, (a, k) in enumerate(notes): s += g(k, tx(180, 222 + i * 24, a, 15, CYC[i + 1], True, 'middle', 340))
    return scene(t, say, s, 214 + 24 * len(notes))
def layers(t, items, intro=None, up=False):
    """Stacked bands top to bottom: (name, detail, say). up=True reveals from the bottom."""
    o = 1 if intro else 0; N = len(items); h = min(46, 260 / N); s = ''
    for i, (a, b, _) in enumerate(items):
        c = CYC[i % 8]; k = (N - 1 - i if up else i) + o
        s += g(k, R(14, 10 + i * h, 332, h - 4, c, 8) + R(134, 13 + i * h, 209, h - 10, mix(c, .9), 6) + tx(74, 8 + i * h + h / 2, a, 13, WH, True, 'middle', 112, 2, 1.05) + tx(142, 8 + i * h + h / 2, b, 12, INK, True, 'start', 194, 2, 1.1), 'side')
    says = [i[2] for i in items]
    return scene(t, ([intro] if intro else []) + (says[::-1] if up else says), s, 18 + N * h)
def taccount(t, name, dr, cr, say, total=None):
    """T-account: dr/cr = lists of (text, amount, k)."""
    N = max(len(dr), len(cr)); h = 74 + N * 34 + (34 if total else 0)
    s = R(12, 8, 336, h - 16, WH, 12, LINE) + tx(180, 28, name, 15, INK, True, 'middle', 300) + L(24, 48, 336, 48, INK, 2.5) + L(180, 48, 180, h - 16, INK, 2.5) + tx(28, 39, 'Dr', 12, BL, True, 'start') + tx(332, 39, 'Cr', 12, OR, True, 'end')
    for its, x, c in ((dr, 24, BL), (cr, 186, OR)):
        for i, (a, v, k) in enumerate(its): s += g(k, R(x, 56 + i * 34, 150, 28, mix(c, .86), 7) + tx(x + 7, 70 + i * 34, a, 12, INK, True, 'start', 88) + tx(x + 144, 70 + i * 34, v, 13, c, True, 'end', 52), 'side')
    if total: s += g(total[2], L(24, h - 42, 336, h - 42, INK, 1.5) + tx(168, h - 28, total[0], 14, BL, True, 'end') + tx(330, h - 28, total[1], 14, OR, True, 'end'))
    return scene(t, say, s, h)
_GEO = None
def _inbox(d, h):
    """Zoomed map: leave out shapes that lie fully outside the picture."""
    out = ''
    for s in d.split('Z'):
        v = [tuple(map(int, q.replace('M', '').split())) for q in s.split('L') if q.strip()]
        if v and not (max(a for a, _ in v) < 0 or min(a for a, _ in v) > 360 or max(b for _, b in v) < 0 or min(b for _, b in v) > h): out += s + 'Z'
    return out
def india(t, say, states=(), pts=(), lines=(), h=330, extra='', box=None):
    """Map of India. states=(name, colour, k), pts=(lon, lat, label, k[, side]), lines=([(lon,lat)...], colour, k, label, at)."""
    global _GEO
    if _GEO is None: _GEO = json.load(open(os.path.join(os.path.dirname(__file__), '..', 'states-geo.json'), encoding='utf-8'))
    k0 = math.cos(math.radians(22)); x0, x1, y0, y1 = box or (67.5, 98, 7.5, 37.6)   # box = zoom: lon from, to, lat from, to
    z = 360 / ((x1 - x0) * k0) if box else (h - 16) / (y1 - y0)
    if box: h = round((y1 - y0) * z) + 16
    ox = 180 - (x1 - x0) * z * k0 / 2
    X = lambda a: ox + (a - x0) * z * k0; Y = lambda b: 8 + (y1 - b) * z
    def shape(rings):
        d = ''
        for r in rings:
            pr = None; seg = ''; c = 0
            for i in range(0, len(r), 2):
                q = (round(X(r[i])), round(Y(r[i + 1])))
                if q != pr: seg += ('L' if seg else 'M') + f'{q[0]} {q[1]}'; c += 1
                pr = q
            if c > 2: d += seg + 'Z'
        return _inbox(d, h) if box else d
    s = f'<path d="{"".join(shape(v) for v in _GEO.values())}" fill="#e6ecd9" stroke="#b9c4a2" stroke-width=".7"/>'
    for nm, c, k in states:
        if nm not in _GEO: raise Err('no state ' + nm)
        s += g(k, f'<path d="{shape(_GEO[nm])}" fill="{c}" stroke="#fff" stroke-width="1"/>', 'fade')
    for pl, c, k, lab, at in lines:
        lab = tr(lab)
        s += g(k, P('M' + 'L'.join(f'{n(X(a))} {n(Y(b))}' for a, b in pl), c, 3) + (R(X(at[0]) - width(lab, 11.5) / 2 - 4, Y(at[1]) - 8, width(lab, 11.5) + 8, 16, WH, 5, op=.88) + tx(X(at[0]), Y(at[1]), lab, 11.5, c, True) if lab else ''), 'fade')
    for p in pts:
        a, b, lab, k = p[:4]; lab = tr(lab); sd = p[4] if len(p) > 4 else 'r'; w = width(lab, 11.5); x, y = X(a), Y(b)
        lx = x + 9 if sd == 'r' else x - 9 - w if sd == 'l' else x - w / 2; ly = y if sd in 'rl' else y - 15 if sd == 't' else y + 15
        lx = max(5, min(355 - w, lx))
        s += g(k, C(x, y, 5, RD, WH, 2) + R(lx - 3, ly - 8, w + 6, 16, WH, 5, op=.88) + tx(lx, ly, lab, 11.5, INK, True, 'start'))
    return scene(t, say, s + extra, h)
def seats(t, names, say, order=None, face='in', ks=None):
    """Round table. names clockwise from the top; ks = step at which each sits."""
    N = len(names); cx, cy, r = 180, 140, 92; s = C(cx, cy, 58, '#c98b4b', '#8d5524', 4) + tx(cx, cy, 'facing centre' if face == 'in' else 'facing outside', 11.5, WH, True, 'middle', 100, 2)
    for i, a in enumerate(names):
        q = math.radians(-90 + 360 * i / N); x, y = cx + r * math.cos(q), cy + r * math.sin(q); c = CYC[i % 8]
        s += C(x, y, 22, 'none', LINE, 2) + g(ks[i] if ks else i + 1, C(x, y, 22, c, WH, 3) + tx(x, y, a, 17, WH, True))
    return scene(t, say, s, 280)
def remember(*lines):
    """Closing card: up to 5 one-line points."""
    h = 34 * len(lines) + 56; s = R(10, 8, 340, h - 14, '#fff8e1', 16, YE, 2) + tx(28, 30, '⭐ In one look', 15, OR, True, 'start')
    for i, l in enumerate(lines): s += g(i, C(30, 60 + 34 * i, 8, GR) + tx(30, 60 + 34 * i, '✓', 11, WH) + tx(46, 60 + 34 * i, l, 13.5, INK, True, 'start', 294, 2, 1.08), 'side')
    return scene('Remember', [l.replace('¶', ' ') for l in lines], s, h)
def raw(t, say, parts, h=240, base=''):
    """Own drawing: base picture + list of (k, svg[, animation])."""
    return scene(t, say, base + ''.join(g(*p) for p in parts), h)
def quiz(q, opts, a, why): return dict(q=q, o=[str(x) for x in opts], a=a, why=why)
LESSONS = []
def lesson(url, title, *scenes, sub='', id=None, also=()):
    """url = study topic, e.g. 'mathematics/percentage'; also = other topics that show the same lesson."""
    LESSONS.append(dict(id=id or url.replace('/', '--'), url=f'/study/{url}/', title=title, scenes=list(scenes), sub=sub, also=[f'/study/{u}/' for u in also]))
