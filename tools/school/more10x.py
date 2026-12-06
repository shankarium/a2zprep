"""Second diagrams for chapters that had only one."""
from more10m import fig, p, OR, BL, GR, PK, PU

def plot(fns, x0, x1, y0, y1, marks=(), W=320, H=220, grid=1):
    sx = lambda x: 20 + (x - x0) / (x1 - x0) * (W - 40); sy = lambda y: H - 20 - (y - y0) / (y1 - y0) * (H - 40)
    g = ''.join(f'<path d="M{sx(x)} {sy(y0)}V{sy(y1)}" stroke="currentColor" stroke-opacity=".1"/>' for x in range(int(x0), int(x1) + 1, grid)) + ''.join(f'<path d="M{sx(x0)} {sy(y)}H{sx(x1)}" stroke="currentColor" stroke-opacity=".1"/>' for y in range(int(y0), int(y1) + 1, grid * 2))
    g += f'<path d="M{sx(x0)} {sy(0)}H{sx(x1)}M{sx(0)} {sy(y0)}V{sy(y1)}" stroke="currentColor" stroke-opacity=".6" stroke-width="1.5"/>'
    for f, c in fns:
        pts = [(x0 + (x1 - x0) * i / 200) for i in range(201)]; d = 'M' + ' L'.join(f'{sx(x):.1f} {sy(f(x)):.1f}' for x in pts if y0 - 5 <= f(x) <= y1 + 5)
        g += f'<path d="{d}" fill="none" stroke="{c}" stroke-width="3"/>'
    for x, y, t, c in marks:
        g += f'<circle cx="{sx(x)}" cy="{sy(y)}" r="5" fill="{c}"/><text x="{sx(x) + 7}" y="{sy(y) - 8}" font-weight="700" fill="{c}">{t}</text>'
    return g

X = {}
X['polynomials'] = fig(320, 220, plot([(lambda x: x * x - 2 * x - 8, BL)], -4, 6, -10, 10, [(-2, 0, '−2', PK), (4, 0, '4', PK)]), 'Graph of x squared minus 2x minus 8 crossing the x-axis at minus 2 and 4', 'y = x² − 2x − 8 crosses the x-axis at x = −2 and x = 4: these are its zeroes.')
X['linear-equations'] = fig(320, 220, plot([(lambda x: (13 - 2 * x) / 3, BL), (lambda x: 4 * x - 5, OR)], -1, 6, -2, 8, [(2, 3, '(2, 3)', PK)]), 'Lines 2x + 3y = 13 and 4x − y = 5 meeting at (2, 3)', 'Blue: 2x + 3y = 13. Orange: 4x − y = 5. They meet at (2, 3), the solution of the worked example.')
X['quadratic-equations'] = fig(320, 220, plot([(lambda x: x * x + 7 * x + 12, GR)], -6, 0, -1, 6, [(-4, 0, '', PK), (-3, 0, '', PK)]) + '<text x="104" y="196" font-weight="700" fill="#d6336c">−4</text><text x="156" y="196" font-weight="700" fill="#d6336c">−3</text>', 'Graph of x squared plus 7x plus 12 cutting the axis at minus 4 and minus 3', 'y = x² + 7x + 12 = (x + 3)(x + 4) cuts the x-axis at −4 and −3.')
X['areas-related-to-circles'] = fig(220, 220, f'''<circle cx="110" cy="110" r="90" fill="none" stroke="currentColor" stroke-width="3"/><path d="M110 110L110 20A90 90 0 0 1 187.9 155Z" fill="{OR}" fill-opacity=".35" stroke="{OR}" stroke-width="2"/>{''.join(f'<text x="{110 + 75 * __import__("math").sin(k * 0.5236):.1f}" y="{115 - 75 * __import__("math").cos(k * 0.5236):.1f}" text-anchor="middle" font-weight="700" font-size="12">{k or 12}</text>' for k in range(12))}<path d="M110 110L187.9 155" stroke="{PK}" stroke-width="4"/><circle cx="110" cy="110" r="4"/>''', 'Clock face with the area swept by the minute hand from 12 to 4 shaded', 'From 12 to 4 (20 minutes) the minute hand sweeps 120°, one third of the circle.')
X['statistics'] = fig(320, 210, plot([(lambda x: 39 / (1 + 2.718 ** (-(x - 25) / 6)), PU)], 0, 50, 0, 40, [(25, 19.5, 'median', PK)], grid=10) + '<text x="200" y="40" font-size="11">cumulative frequency</text>', 'S-shaped cumulative frequency curve (ogive) with the median at the middle height', 'An ogive: add up frequencies as you go. The value at half the total height (n/2) is the median.')
X['chemical-reactions'] = fig(320, 190, f'''{''.join(f'<path d="M{x} 20V140A25 25 0 0 0 {x + 50} 140V20" fill="none" stroke="currentColor" stroke-width="2.5"/><rect x="{x + 2}" y="60" width="46" height="100" rx="20" fill="{c}" fill-opacity=".55"/><path d="M{x + 25} 10V120" stroke="{n}" stroke-width="6"/>' for x, c, n in [(50, BL, '#868e96'), (220, '#a9e34b', '#a0522d')])}<path d="M130 90h60" stroke="currentColor" stroke-width="2"/><path d="M182 84l8 6-8 6" fill="none" stroke="currentColor" stroke-width="2"/>
<text x="20" y="186" font-size="12" font-weight="700">blue CuSO₄ + iron nail</text><text x="196" y="186" font-size="12" font-weight="700">green FeSO₄ + Cu coat</text>''', 'Iron nail in blue copper sulphate becomes coated with brown copper while the solution turns pale green', 'After about 20 minutes: the nail turns brownish (copper deposits) and the blue colour fades (iron sulphate forms). Iron displaced copper.')
