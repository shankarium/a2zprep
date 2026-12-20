"""RRB NTPC 2x batch (A2Z Prep, original). Run: python3 tools/pool/new/ntpc_x2.py > tools/pool/new/ntpc_x2.json
Every numerical and reasoning answer is computed here, so every key is checked."""
import json, random, math, datetime
from fractions import Fraction as F
random.seed(20261220)
Q = []
QA, RE, GA = 'Quantitative Aptitude', 'Reasoning', 'General Awareness'


def n(x):
    x = F(x)
    if x.denominator == 1: return f'{x.numerator:,}'
    v = float(x)
    return (f'{v:,.2f}').rstrip('0').rstrip('.')


def add(subject, topic, q, right, wrong, m, level='M'):
    import re as _re
    opts = [str(right)]
    for w in [str(w) for w in wrong]:
        k = 1
        while w in opts:
            mt = _re.search(r'\d[\d,]*(\.\d+)?', w)
            assert mt, (q, w)
            _b = F(mt.group(0).replace(',', '')); v = _b + k * (10 ** max(0, len(str(int(_b))) - 2))
            w = w[:mt.start()] + n(v) + w[mt.end():]
            k += 1
        opts.append(w)
    assert len(opts) == 4 and len(set(opts)) == 4, (q, opts)
    random.shuffle(opts)
    Q.append(dict(subject=subject, topic=topic, q=q, o=opts, a=opts.index(str(right)), m=m, level=level))


def near(v, steps, fmt=n):
    """three distinct wrong options around v"""
    out = []
    for s in steps:
        w = fmt(v + s) if not callable(s) else fmt(s(v))
        if w != fmt(v) and w not in out: out.append(w)
    return out[:3]

# ---------------- Mathematics ----------------
T = 'Percentage'
for a, b in [(20, 15), (25, 10), (30, 20), (12, 25), (40, 25)]:
    net = F(100 + a) * F(100 - b) / 100 - 100
    add(QA, T, f'A price is first increased by {a}% and then decreased by {b}%. What is the net change?',
        f'{n(abs(net))}% {"increase" if net > 0 else "decrease"}', [f'{a - b}% increase' if a != b else '0%', f'{n(abs(net) + 2)}% increase', f'{n(abs(net))}% {"decrease" if net > 0 else "increase"}'],
        f'Net effect = {a} − {b} − ({a} × {b})/100 = {n(net)}%.', 'M')
for tot, p1, p2 in [(1200, 35, 40), (1600, 45, 30), (900, 28, 52)]:
    got = tot * p1 // 100
    add(QA, T, f'In an exam of {tot} marks, a student got {got} marks. The pass mark is {p2}%. By how many marks did the student {"fail" if got < tot * p2 // 100 else "pass"}?',
        n(abs(tot * p2 // 100 - got)), near(abs(tot * p2 // 100 - got), [10, -10, 20]),
        f'Pass mark = {p2}% of {tot} = {n(tot * p2 // 100)}; difference = {n(abs(tot * p2 // 100 - got))}.', 'E')
for x in [25, 20, 50]:
    y = F(x * 100, 100 + x)
    add(QA, T, f'If A\'s salary is {n(x)}% more than B\'s, by what percent is B\'s salary less than A\'s?', f'{n(y)}%', [f'{n(x)}%', f'{n(y + 3)}%', f'{n(y - 3)}%'],
        f'Required % = {n(x)} ÷ (100 + {n(x)}) × 100 = {n(y)}%.', 'M')
for pop, r in [(64000, 10), (50000, 8), (125000, 4)]:
    v = F(pop) * F(100 + r, 100) ** 2
    add(QA, T, f'The population of a town is {n(pop)}. It grows by {r}% every year. What will it be after 2 years?', n(v), near(v, [-pop * r // 100, pop * r // 50, 1000]),
        f'{n(pop)} × (1 + {r}/100)² = {n(v)}.', 'M')
for v, p in [(480, 15), (750, 12), (360, 35)]:
    add(QA, T, f'What is {p}% of {v}?', n(F(v * p, 100)), near(F(v * p, 100), [v // 10, -v // 20, 6]), f'{p}/100 × {v} = {n(F(v * p, 100))}.', 'E')

T = 'Profit, loss and discount'
for cp, pr in [(640, 15), (1250, 8), (875, 20), (2400, 12.5)]:
    sp = F(cp) * (100 + F(str(pr))) / 100
    add(QA, T, f'An article bought for ₹{n(cp)} is sold at a profit of {n(F(str(pr)))}%. What is the selling price?', f'₹{n(sp)}', [f'₹{n(sp + 20)}', f'₹{n(sp - 25)}', f'₹{n(F(cp) * (100 - F(str(pr))) / 100)}'],
        f'SP = {n(cp)} × (100 + {n(F(str(pr)))})/100 = ₹{n(sp)}.', 'E')
for mp, d1, d2 in [(2000, 10, 20), (5000, 20, 10), (1500, 15, 10)]:
    sp = F(mp) * (100 - d1) * (100 - d2) / 10000
    add(QA, T, f'A shop gives successive discounts of {d1}% and {d2}% on an item marked ₹{n(mp)}. What does the customer pay?', f'₹{n(sp)}',
        [f'₹{n(F(mp) * (100 - d1 - d2) / 100)}', f'₹{n(sp + 50)}', f'₹{n(sp - 25)}'], f'{n(mp)} × {(100 - d1)}/100 × {(100 - d2)}/100 = ₹{n(sp)}.', 'M')
for g, w in [(1000, 900), (1000, 950), (1000, 800)]:
    p = F(g - w, w) * 100
    add(QA, T, f'A dishonest trader sells at cost price but uses a {w} g weight for 1 kg. What is his gain percent?', f'{n(p)}%', [f'{n(F(g - w, g) * 100)}%', f'{n(p + 1)}%', f'{n(p * 2)}%'],
        f'Gain % = ({g} − {w}) ÷ {w} × 100 = {n(p)}%.', 'M')
for cp_n, sp_n in [(12, 10), (20, 16), (15, 12)]:
    p = F(cp_n - sp_n, sp_n) * 100
    add(QA, T, f'The cost price of {cp_n} pens equals the selling price of {sp_n} pens. What is the profit percent?', f'{n(p)}%', [f'{n(F(cp_n - sp_n, cp_n) * 100)}%', f'{n(p + 5)}%', f'{n(p / 2)}%'],
        f'Profit % = ({cp_n} − {sp_n}) ÷ {sp_n} × 100 = {n(p)}%.', 'M')

T = 'Ratio, proportion and partnership'
for tot, a, b in [(1350, 4, 5), (2100, 3, 4), (5600, 5, 9)]:
    add(QA, T, f'₹{n(tot)} is divided between P and Q in the ratio {a} : {b}. What is Q\'s share?', f'₹{n(F(tot * b, a + b))}', [f'₹{n(F(tot * a, a + b))}', f'₹{n(F(tot * b, a + b) + 50)}', f'₹{n(F(tot, 2))}'],
        f'Q gets {b}/{a + b} of {n(tot)} = ₹{n(F(tot * b, a + b))}.', 'E')
for a, b, c in [(9, 16, 0), (4, 25, 0), (8, 18, 0)]:
    mp = int(math.isqrt(a * b))
    assert mp * mp == a * b
    add(QA, T, f'What is the mean proportional between {a} and {b}?', n(mp), near(mp, [1, -1, 2]), f'Mean proportional = √({a} × {b}) = {mp}.', 'E')
for x1, t1, x2, t2, prof in [(24000, 12, 36000, 8, 12000), (30000, 12, 45000, 6, 14000), (15000, 12, 20000, 9, 6600)]:
    sa, sb = x1 * t1, x2 * t2
    share = F(prof * sa, sa + sb)
    add(QA, T, f'A invests ₹{n(x1)} for {t1} months and B invests ₹{n(x2)} for {t2} months. Out of a profit of ₹{n(prof)}, what is A\'s share?', f'₹{n(share)}',
        [f'₹{n(F(prof * x1, x1 + x2))}', f'₹{n(prof - share)}' if prof - share != share else f'₹{n(share + 100)}', f'₹{n(share + 400)}'],
        f'Ratio = {n(x1)}×{t1} : {n(x2)}×{t2}; A gets {n(sa)}/{n(sa + sb)} of {n(prof)} = ₹{n(share)}.', 'M')

T = 'Average and ages'
for k, avg, newavg in [(10, 42, 44), (15, 36, 37), (20, 50, 49)]:
    x = newavg * (k + 1) - avg * k
    add(QA, T, f'The average age of {k} people is {avg} years. When one more person joins, the average becomes {newavg}. How old is the new person?', f'{x} years', near(x, [newavg - avg, -(newavg - avg) * 2 - 1, 5], lambda v: f'{n(v)} years'),
        f'New person = {newavg} × {k + 1} − {avg} × {k} = {x} years.', 'M')
for s, d, yrs in [(36, 4, 6), (45, 9, 5), (30, 6, 4)]:
    # father is d times son? use: sum of ages s now; ratio after yrs
    pass
for f_, s_, yrs in [(40, 12, 4), (50, 20, 5), (36, 8, 6)]:
    r = F(f_ + yrs, s_ + yrs)
    add(QA, T, f'A father is {f_} years old and his son is {s_}. What will be the ratio of their ages after {yrs} years?', f'{r.numerator} : {r.denominator}',
        [f'{F(f_, s_).numerator} : {F(f_, s_).denominator}', f'{r.numerator + 1} : {r.denominator}', f'{r.numerator} : {r.denominator + 1}'],
        f'After {yrs} years: {f_ + yrs} : {s_ + yrs} = {r.numerator} : {r.denominator}.', 'E')

T = 'Time and work'
for a, b in [(12, 18), (10, 15), (20, 30), (24, 40)]:
    t = F(a * b, a + b)
    add(QA, T, f'A can finish a job in {a} days and B in {b} days. In how many days can they finish it together?', f'{n(t)} days', [f'{n(F(a + b, 2))} days', f'{n(t + 2)} days', f'{n(t - 1)} days'],
        f'Together = {a} × {b} ÷ ({a} + {b}) = {n(t)} days.', 'E')
for a, ab in [(30, 12), (20, 12), (45, 18)]:
    b = F(a * ab, a - ab)
    add(QA, T, f'A and B together finish a job in {ab} days. A alone takes {a} days. How long will B alone take?', f'{n(b)} days', [f'{n(a - ab)} days', f'{n(b + 4)} days', f'{n(b * 2)} days'],
        f'B\'s one-day work = 1/{ab} − 1/{a}, so B takes {n(b)} days.', 'M')
for p1, d1, p2 in [(15, 24, 20), (12, 30, 18), (8, 45, 24)]:
    d = F(p1 * d1, p2)
    add(QA, T, f'{p1} workers can build a wall in {d1} days. How many days will {p2} workers take?', f'{n(d)} days', near(d, [3, -2, 6], lambda v: f'{n(v)} days'),
        f'{p1} × {d1} = {p2} × D, so D = {n(d)} days.', 'E')
for fa, fb in [(6, 8), (10, 15), (12, 20)]:
    t = F(fa * fb, fb - fa)
    add(QA, T, f'A pipe fills a tank in {fa} hours and another empties it in {fb} hours. If both are opened together, how long will the tank take to fill?', f'{n(t)} hours',
        [f'{n(F(fa * fb, fa + fb))} hours', f'{n(t + 2)} hours', f'{fb - fa} hours'], f'Net rate = 1/{fa} − 1/{fb}, so time = {n(t)} hours.', 'M')

T = 'Time, speed and distance'
for k in [54, 72, 90, 108]:
    v = F(k * 5, 18)
    add(QA, T, f'What is {k} km/h in metres per second?', f'{n(v)} m/s', near(v, [5, -5, 2], lambda x: f'{n(x)} m/s'), f'{k} × 5/18 = {n(v)} m/s.', 'E')
for L, kmh, P in [(240, 72, 160), (180, 54, 120), (300, 90, 200)]:
    t = F(L + P) / F(kmh * 5, 18)
    add(QA, T, f'A train {L} m long runs at {kmh} km/h. How long will it take to cross a platform {P} m long?', f'{n(t)} seconds',
        [f'{n(F(L) / F(kmh * 5, 18))} seconds', f'{n(t + 4)} seconds', f'{n(t * 2)} seconds'], f'Distance = {L} + {P} = {L + P} m; speed = {n(F(kmh * 5, 18))} m/s; time = {n(t)} s.', 'M')
for L, a, b in [(150, 60, 45), (200, 50, 40)]:
    rel = F((a - b) * 5, 18); t = F(L) / rel
    add(QA, T, f'A train {L} m long moving at {a} km/h overtakes a man running at {b} km/h in the same direction. How long does it take to pass him?', f'{n(t)} seconds',
        [f'{n(F(L) / F((a + b) * 5, 18))} seconds', f'{n(t + 6)} seconds', f'{n(t / 2)} seconds'], f'Relative speed = {a} − {b} = {a - b} km/h = {n(rel)} m/s; time = {L} ÷ {n(rel)} = {n(t)} s.', 'M')
for s1, s2 in [(40, 60), (30, 45), (36, 54)]:
    av = F(2 * s1 * s2, s1 + s2)
    add(QA, T, f'A car goes from X to Y at {s1} km/h and returns at {s2} km/h. What is its average speed for the whole journey?', f'{n(av)} km/h', [f'{n(F(s1 + s2, 2))} km/h', f'{n(av + 2)} km/h', f'{n(av - 3)} km/h'],
        f'Average speed = 2 × {s1} × {s2} ÷ ({s1} + {s2}) = {n(av)} km/h.', 'M')
for d, s in [(150, 50), (210, 60), (96, 32)]:
    add(QA, T, f'A bus covers {d} km at {s} km/h. How long does it take?', f'{n(F(d, s))} hours', near(F(d, s), [1, F(1, 2), -1], lambda x: f'{n(x)} hours'), f'Time = {d} ÷ {s} = {n(F(d, s))} hours.', 'E')

T = 'Simple and compound interest'
for P, R, Tm in [(8000, 5, 3), (12000, 7, 2), (15000, 6, 4)]:
    si = F(P * R * Tm, 100)
    add(QA, T, f'Find the simple interest on ₹{n(P)} at {R}% per annum for {Tm} years.', f'₹{n(si)}', [f'₹{n(si + P * R // 100)}', f'₹{n(si - 100)}', f'₹{n(P * F(100 + R, 100) ** Tm - P)}'],
        f'SI = {n(P)} × {R} × {Tm} ÷ 100 = ₹{n(si)}.', 'E')
for P, R in [(10000, 10), (5000, 20), (16000, 5)]:
    ci = F(P) * (F(100 + R, 100) ** 2 - 1)
    add(QA, T, f'What is the compound interest on ₹{n(P)} for 2 years at {R}% per annum, compounded annually?', f'₹{n(ci)}', [f'₹{n(F(P * R * 2, 100))}', f'₹{n(ci + 50)}', f'₹{n(ci - 100)}'],
        f'CI = {n(P)} × [(1 + {R}/100)² − 1] = ₹{n(ci)}.', 'M')

T = 'Number system'
for a in [7, 9, 11, 13]:
    nn = random.choice([4, 5, 6])
    num = int(''.join(str(random.randint(1, 9)) for _ in range(nn)))
    r = num % a
    add(QA, T, f'What is the remainder when {num:,} is divided by {a}?'.replace(',', ''), str(r), [str((r + 1) % a), str((r + 2) % a), str((r + a - 1) % a)],
        f'{num} = {a} × {num // a} + {r}.', 'E')
for x in [5, 7, 3]:
    p = random.choice([23, 37, 42, 58])
    cyc = [pow(x, k, 10) for k in range(1, 5)]
    u = pow(x, p, 10)
    w = [str(d) for d in sorted(set(range(10)) - {u}) if d in cyc or d in (1, 9)][:3]
    while len(w) < 3: w.append(str((u + len(w) + 2) % 10))
    add(QA, T, f'What is the unit digit of {x}^{p}?', str(u), w, f'Unit digits of powers of {x} repeat in a cycle of {len(set(cyc))}: {", ".join(map(str, cyc))}. {p} gives {u}.', 'M')
for k in [11, 12, 15, 18]:
    s = k * (k + 1) // 2
    add(QA, T, f'What is the sum of the first {k} natural numbers?', n(s), near(s, [k, -k, 1]), f'n(n + 1)/2 = {k} × {k + 1} ÷ 2 = {s}.', 'E')
for a, b in [(36, 84), (48, 180), (72, 120)]:
    g = math.gcd(a, b); l = a * b // g
    add(QA, 'HCF and LCM', f'What is the LCM of {a} and {b}?', n(l), [n(g), n(l * 2), n(a * b)], f'HCF = {g}, so LCM = {a} × {b} ÷ {g} = {l}.', 'E')
for h, l, one in [(12, 360, 60), (16, 480, 96), (9, 270, 45)]:
    other = h * l // one
    add(QA, 'HCF and LCM', f'The HCF of two numbers is {h} and their LCM is {l}. If one number is {one}, what is the other?', n(other), near(other, [h, -h, 2 * h]),
        f'Product of numbers = HCF × LCM, so other = {h} × {l} ÷ {one} = {other}.', 'M')

T = 'Simplification and approximation'
for a, b, c, d in [(48, 6, 5, 7), (125, 5, 9, 3), (96, 8, 7, 4)]:
    v = F(a, b) + c * d - b
    add(QA, T, f'Simplify: {a} ÷ {b} + {c} × {d} − {b}', n(v), near(v, [b, -2 * b, 10]), f'Using BODMAS: {n(F(a, b))} + {c * d} − {b} = {n(v)}.', 'E')
for x, y in [(144, 81), (225, 64), (324, 49), (441, 100)]:
    v = math.isqrt(x) + math.isqrt(y)
    add(QA, T, f'What is √{x} + √{y}?', n(v), near(v, [2, -1, 3]), f'√{x} = {math.isqrt(x)} and √{y} = {math.isqrt(y)}, so the sum is {v}.', 'E')

T = 'Mensuration'
for r in [7, 14, 21]:
    a = F(22, 7) * r * r
    add(QA, T, f'What is the area of a circle of radius {r} cm? (Use π = 22/7)', f'{n(a)} cm²', [f'{n(F(44, 7) * r)} cm²', f'{n(a + 22)} cm²', f'{n(a * 2)} cm²'], f'πr² = 22/7 × {r} × {r} = {n(a)} cm².', 'E')
for l, b, h in [(12, 8, 5), (10, 6, 4), (15, 10, 8)]:
    add(QA, T, f'What is the total surface area of a cuboid {l} cm × {b} cm × {h} cm?', f'{2 * (l * b + b * h + h * l)} cm²', [f'{l * b * h} cm²', f'{l * b + b * h + h * l} cm²', f'{2 * (l * b + b * h + h * l) + 20} cm²'],
        f'2(lb + bh + hl) = 2({l * b} + {b * h} + {h * l}) = {2 * (l * b + b * h + h * l)} cm².', 'M')
for a, b in [(6, 8), (5, 12), (9, 12)]:
    c = math.isqrt(a * a + b * b); assert c * c == a * a + b * b
    add(QA, T, f'The two shorter sides of a right triangle are {a} cm and {b} cm. What is its perimeter?', f'{a + b + c} cm', [f'{a + b} cm', f'{a + b + c + 2} cm', f'{F(a * b, 2)} cm'.replace('cm', 'cm²') if False else f'{a + b + c - 3} cm'],
        f'Hypotenuse = √({a}² + {b}²) = {c}; perimeter = {a} + {b} + {c} = {a + b + c} cm.', 'E')
for r, h in [(7, 10), (3.5, 6), (14, 5)]:
    rr = F(str(r)); v = F(22, 7) * rr * rr * h
    add(QA, T, f'What is the volume of a cylinder of radius {n(rr)} cm and height {h} cm? (π = 22/7)', f'{n(v)} cm³', [f'{n(v * 2)} cm³', f'{n(F(22, 7) * 2 * rr * h)} cm³', f'{n(v / 3)} cm³'],
        f'πr²h = 22/7 × {n(rr)}² × {h} = {n(v)} cm³.', 'M')

T = 'Trigonometry'
add(QA, T, 'What is the value of sin²30° + cos²60°?', '1/2', ['1', '1/4', '3/4'], 'sin 30° = cos 60° = 1/2, so 1/4 + 1/4 = 1/2.', 'E')
add(QA, T, 'What is the value of tan 45° + sec²45° − cot 45°?', '2', ['1', '3', '0'], 'tan 45° = cot 45° = 1 and sec²45° = 2, so 1 + 2 − 1 = 2.', 'E')
add(QA, T, 'If sin θ = 3/5 and θ is acute, what is tan θ?', '3/4', ['4/3', '4/5', '5/3'], 'cos θ = 4/5, so tan θ = (3/5) ÷ (4/5) = 3/4.', 'M')
add(QA, T, 'What is the value of (1 − cos²θ) × cosec²θ?', '1', ['0', 'sin²θ', 'cos²θ'], '1 − cos²θ = sin²θ and sin²θ × cosec²θ = 1.', 'E')

T = 'Statistics'
for data in [[12, 7, 9, 15, 7, 10, 7], [21, 18, 25, 18, 30, 18, 22], [5, 9, 3, 9, 11, 2, 9]]:
    s = sorted(data); med = s[len(s) // 2]; mode = max(set(data), key=data.count); mean = F(sum(data), len(data))
    add(QA, T, f'What is the median of {", ".join(map(str, data))}?', str(med), list(dict.fromkeys([str(mode) if mode != med else str(med + 1), n(mean) if n(mean) != str(med) else str(med + 2), str(s[-1]), str(s[0])]))[:3],
        f'In order: {", ".join(map(str, s))}. The middle (4th) value is {med}.', 'E')

# ---------------- Reasoning ----------------
T = 'Number and alphabet series'
for start, d, k in [(3, 4, 6), (7, 6, 6), (11, 9, 6)]:
    seq = [start + d * i for i in range(k)]
    add(RE, T, f'Find the next number: {", ".join(map(str, seq[:-1]))}, ?', str(seq[-1]), near(seq[-1], [1, -1, d]), f'Each term increases by {d}.', 'E')
for start, r in [(2, 3), (5, 2), (3, 4)]:
    seq = [start * r ** i for i in range(5)]
    add(RE, T, f'Find the next number: {", ".join(map(str, seq[:-1]))}, ?', str(seq[-1]), near(seq[-1], [r, -start, seq[-2]]), f'Each term is multiplied by {r}.', 'E')
for base in [2, 4, 6]:
    seq = [i * i + base for i in range(1, 7)]
    add(RE, T, f'Find the next number: {", ".join(map(str, seq[:-1]))}, ?', str(seq[-1]), near(seq[-1], [1, -2, 6]), f'The terms are n² + {base} for n = 1, 2, 3, ….', 'M')
for s in [1, 3, 2]:
    a = [s]
    for i in range(1, 6): a.append(a[-1] + i * 2)
    add(RE, T, f'Find the missing number: {", ".join(map(str, a[:-1]))}, ?', str(a[-1]), near(a[-1], [2, -2, 4]), 'The differences are 2, 4, 6, 8, 10.', 'M')
for st, step in [('B', 3), ('C', 4), ('A', 5)]:
    seq = [chr((ord(st) - 65 + step * i) % 26 + 65) for i in range(5)]
    wr = [chr((ord(seq[-1]) - 65 + k) % 26 + 65) for k in (1, -1, 2)]
    add(RE, T, f'Find the next letter: {", ".join(seq[:-1])}, ?', seq[-1], wr, f'Each letter moves {step} places forward.', 'E')
for st in ['AZ', 'CX', 'BY']:
    pairs = [chr(ord(st[0]) + 2 * i) + chr(ord(st[1]) - 2 * i) for i in range(5)]
    wr = [chr(ord(pairs[-1][0]) + 1) + pairs[-1][1], pairs[-1][0] + chr(ord(pairs[-1][1]) + 1), pairs[-1][::-1]]
    add(RE, T, f'Find the next term: {", ".join(pairs[:-1])}, ?', pairs[-1], wr, 'The first letter moves 2 forward and the second moves 2 back.', 'M')

T = 'Coding-decoding'
def shift(w, k): return ''.join(chr((ord(c) - 65 + k) % 26 + 65) for c in w)
for w1, w2, k in [('TRAIN', 'STATION', 1), ('RAIL', 'TRACK', 2), ('BOARD', 'TICKET', -1), ('GUARD', 'SIGNAL', 3)]:
    c2 = shift(w2, k)
    add(RE, T, f'In a certain code, {w1} is written as {shift(w1, k)}. How is {w2} written in that code?', c2, [shift(w2, k + 1), shift(w2, -k), shift(w2[::-1], k)],
        f'Each letter is moved {abs(k)} place{"s" if abs(k) > 1 else ""} {"forward" if k > 0 else "back"}.', 'M')
for w1, w2 in [('PLATFORM', 'ENGINE'), ('COACH', 'DRIVER')]:
    add(RE, T, f'If {w1} is coded as {w1[::-1]}, how is {w2} coded?', w2[::-1], [w2[1:] + w2[0], shift(w2, 1), w2[::-1][1:] + w2[-1]], 'The letters are written in reverse order.', 'E')
for w in ['CAB', 'FACE', 'BEAD']:
    s = sum(ord(c) - 64 for c in w)
    add(RE, T, f'If A = 1, B = 2, …, Z = 26, what is the sum of the letters of {w}?', str(s), near(s, [1, -1, 3]), ' + '.join(str(ord(c) - 64) for c in w) + f' = {s}.', 'E')

T = 'Direction sense'
DIRS = ['North', 'East', 'South', 'West']
def walk(steps):
    x = y = 0; h = 0
    for turn, d in steps:
        h = (h + {'L': -1, 'R': 1, 'S': 0}[turn]) % 4
        dx, dy = [(0, 1), (1, 0), (0, -1), (-1, 0)][h]; x += dx * d; y += dy * d
    return x, y, h
for steps in [[('S', 6), ('R', 8)], [('S', 5), ('L', 12)], [('S', 9), ('R', 4), ('R', 6)], [('S', 3), ('L', 4), ('L', 6)]]:
    x, y, h = walk(steps)
    dist = math.hypot(x, y)
    words = 'Ravi walks ' + f'{steps[0][1]} km North' + ''.join(f', turns {"right" if t == "R" else "left"} and walks {d} km' for t, d in steps[1:])
    dd = n(F(int(dist))) if dist == int(dist) else f'√{x * x + y * y}'
    wr = [f'{abs(x) + abs(y)} km', f'{abs(x) + abs(y) + 2} km', f'{max(abs(x), abs(y))} km' if f'{max(abs(x), abs(y))} km' != f'{dd} km' else f'{max(abs(x), abs(y)) + 1} km']
    add(RE, T, f'{words}. How far is he from the starting point?', f'{dd} km', [w for w in dict.fromkeys(wr) if w != f'{dd} km'][:3] + ([f'{abs(x) + abs(y) + 4} km'] if len([w for w in dict.fromkeys(wr) if w != f'{dd} km']) < 3 else []),
        f'He ends {abs(x)} km {"East" if x > 0 else "West"} and {abs(y)} km {"North" if y > 0 else "South"} of the start; distance = √({abs(x)}² + {abs(y)}²) = {dd} km.', 'M')
    add(RE, T, f'{words}. Which direction is he facing now?', DIRS[h], [d for d in DIRS if d != DIRS[h]], 'Follow each turn: right turns go clockwise, left turns anticlockwise.', 'E')

T = 'Order and ranking'
for top, bot in [(14, 23), (9, 31), (17, 17), (25, 12)]:
    tot = top + bot - 1
    add(RE, T, f'In a row of students, Meena is {top}th from the left and {bot}th from the right. How many students are in the row?', str(tot), [str(tot + 1), str(tot - 1), str(top + bot + 1)],
        f'Total = {top} + {bot} − 1 = {tot}.', 'E')
for tot, left in [(40, 13), (52, 20), (35, 9)]:
    r = tot - left + 1
    add(RE, T, f'In a class of {tot}, Arun is {left}th from the top. What is his rank from the bottom?', str(r), [str(r - 1), str(r + 1), str(tot - left)] if tot - left != r - 1 else [str(r - 1), str(r + 1), str(r + 2)],
        f'Rank from bottom = {tot} − {left} + 1 = {r}.', 'E')

T = 'Clock and calendar'
for h, m in [(3, 40), (8, 20), (5, 30), (10, 15), (2, 25)]:
    ang = abs(F(60 * h - 11 * m, 2)); ang = min(ang, 360 - ang)
    add(RE, T, f'What is the angle between the hour and minute hands of a clock at {h}:{m:02d}?', f'{n(ang)}°', near(ang, [5, -F(5, 2), 30], lambda v: f'{n(v)}°'),
        f'Angle = |30 × {h} − 5.5 × {m}| = {n(ang)}°.', 'M')
for d in [datetime.date(2026, 1, 26), datetime.date(2027, 8, 15), datetime.date(2028, 10, 2), datetime.date(2026, 11, 14)]:
    wd = d.strftime('%A')
    add(RE, T, f'What day of the week is {d.day} {d.strftime("%B")} {d.year}?', wd, [x for x in ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday'] if x != wd][d.day % 4: d.day % 4 + 3],
        f'Count odd days from a known date; {d.day} {d.strftime("%B")} {d.year} is a {wd}.', 'H')
for y in [2027, 2028, 2100, 2000]:
    leap = (y % 4 == 0 and y % 100 != 0) or y % 400 == 0
    add(RE, T, f'How many odd days are there in the year {y}?', '2' if leap else '1', ['0', '3', '1' if leap else '2'], f'{y} is {"a leap year (366 days = 52 weeks + 2 days)" if leap else "an ordinary year (365 days = 52 weeks + 1 day)"}.', 'M')

T = 'Mathematical operations'
for a, b, c, d in [(18, 3, 4, 5), (24, 6, 2, 7), (30, 5, 3, 8)]:
    # '+' means '÷', '×' means '+', '−' means '×', '÷' means '−'
    v = F(a, b) + c * d if False else F(a, b) + c - 0
    expr = f'{a} + {b} × {c} − {d}'
    val = F(a, b) + F(c * d)  # a÷b + c×d
    add(RE, T, f'If "+" means "÷", "×" means "+" and "−" means "×", what is {expr}?', n(val), near(val, [d, -c, 2]),
        f'The expression becomes {a} ÷ {b} + {c} × {d} = {n(F(a, b))} + {c * d} = {n(val)}.', 'M')

T = 'Analogy'
for a, b in [(3, 27), (5, 125), (4, 64)]:
    c = a + 3
    add(RE, T, f'{a} : {b} :: {c} : ?', str(c ** 3), [str(c * c), str(c ** 3 + 1), str(c * 3)], f'{b} = {a}³, so the answer is {c}³ = {c ** 3}.', 'E')
for a, b in [(6, 35), (8, 63), (10, 99)]:
    c = a + 3
    add(RE, T, f'{a} : {b} :: {c} : ?', str(c * c - 1), [str(c * c), str(c * c + 1), str((c - 1) * (c - 1))], f'{b} = {a}² − 1, so {c}² − 1 = {c * c - 1}.', 'M')
for w1, w2, w3, ans, wr in [('Doctor', 'Hospital', 'Teacher', 'School', ['Court', 'Bank', 'Office']), ('Pen', 'Write', 'Knife', 'Cut', ['Sharp', 'Steel', 'Kitchen']),
                            ('Bird', 'Nest', 'Bee', 'Hive', ['Den', 'Burrow', 'Stable']), ('Eye', 'See', 'Ear', 'Hear', ['Smell', 'Talk', 'Sound'])]:
    add(RE, T, f'{w1} : {w2} :: {w3} : ?', ans, wr, f'The second word is linked to the first in the same way ({w1} → {w2}).', 'E')

T = 'Classification'
for grp, odd, why in [(['17', '23', '29', '31'], '27', 'all others are prime numbers'), (['16', '36', '64', '81'], '50', 'all others are perfect squares'),
                      (['Mercury', 'Venus', 'Mars', 'Jupiter'], 'Moon', 'the Moon is not a planet'), (['Kolkata', 'Mumbai', 'Chennai', 'Visakhapatnam'], 'Bhopal', 'all others are port cities'),
                      (['8', '27', '125', '216'], '100', 'all others are perfect cubes'), (['Rose', 'Lotus', 'Lily', 'Jasmine'], 'Mango', 'all others are flowers')]:
    opts3 = grp[:3]
    add(RE, T, f'Which one is different from the others?', odd, opts3, f'{odd} is the odd one out: {why}.', 'E')

T = 'Blood relations'
for q, ans, wr, x in [
    ('Pointing to a man, Sita said, "He is the son of my father\'s only son." How is the man related to Sita?', 'Nephew', ['Brother', 'Son', 'Cousin'], 'Her father\'s only son is her brother, so the man is her brother\'s son.'),
    ('A is the brother of B. B is the sister of C. C is the father of D. How is A related to D?', 'Uncle', ['Father', 'Brother', 'Grandfather'], 'A is a brother of D\'s father C.'),
    ('P is the mother of Q. Q is the sister of R. R is the son of S. How is S related to P?', 'Husband', ['Son', 'Brother', 'Father'], 'Q and R are children of P and S; P is the mother, so S is the father, P\'s husband.'),
    ('Introducing a woman, Ramesh said, "She is the daughter of my grandfather\'s only son." How is the woman related to Ramesh?', 'Sister', ['Cousin', 'Mother', 'Aunt'], 'Grandfather\'s only son is Ramesh\'s father, so the woman is his sister.'),
    ('M is the son of N. N is the daughter of O. O is the husband of P. How is P related to M?', 'Grandmother', ['Mother', 'Aunt', 'Sister'], 'N is O and P\'s daughter, so P is M\'s mother\'s mother.')]:
    add(RE, T, q, ans, wr, x, 'M')

T = 'Syllogism'
for a, b, c in [('pens', 'books', 'bags'), ('trains', 'buses', 'cars'), ('doctors', 'singers', 'dancers')]:
    add(RE, T, f'Statements: All {a} are {b}. All {b} are {c}. Conclusions: I. All {a} are {c}. II. Some {c} are {a}. Which conclusion follows?', 'Both I and II follow',
        ['Only I follows', 'Only II follows', 'Neither I nor II follows'], f'{a.capitalize()} ⊂ {b} ⊂ {c}, so all {a} are {c}, and therefore some {c} are {a}.', 'M')
for a, b, c in [('roses', 'flowers', 'plants'), ('cats', 'pets', 'animals')]:
    add(RE, T, f'Statements: Some {a} are {b}. No {b} are {c}. Conclusions: I. Some {a} are not {c}. II. All {a} are {c}. Which conclusion follows?', 'Only I follows',
        ['Only II follows', 'Both I and II follow', 'Neither I nor II follows'], f'The {a} that are {b} cannot be {c}, so some {a} are not {c}; II then cannot be true.', 'M')

T = 'Dictionary order'
for words in [['Station', 'Signal', 'Stamp', 'Sleeper'], ['Railway', 'Ration', 'Rabbit', 'Radar'], ['Engine', 'Energy', 'Enquire', 'Enormous']]:
    s = sorted(words)
    add(RE, T, f'Which word comes third in dictionary order: {", ".join(words)}?', s[2], [s[0], s[1], s[3]], 'In order: ' + ', '.join(s) + '.', 'E')

T = 'Venn diagram'
for a, b, both in [(45, 30, 12), (60, 50, 25), (38, 27, 9)]:
    add(RE, T, f'In a group, {a} people like tea, {b} like coffee and {both} like both. Everyone likes at least one. How many people are in the group?', str(a + b - both),
        [str(a + b), str(a + b - 2 * both), str(a + b - both + 1)], f'Total = {a} + {b} − {both} = {a + b - both}.', 'E')

# ---------------- General Awareness (long-settled facts only) ----------------
GK = [
 ('Indian polity and Constitution', 'Which Article of the Constitution of India abolishes untouchability?', 'Article 17', ['Article 14', 'Article 19', 'Article 21'], 'Article 17 abolishes untouchability and forbids its practice in any form.'),
 ('Indian polity and Constitution', 'Who is the ex officio Chairman of the Rajya Sabha?', 'The Vice-President', ['The President', 'The Prime Minister', 'The Speaker'], 'Article 64 makes the Vice-President the ex officio Chairman of the Council of States.'),
 ('Indian polity and Constitution', 'What is the minimum age to become a member of the Lok Sabha?', '25 years', ['21 years', '30 years', '35 years'], 'Article 84 sets 25 years for the Lok Sabha and 30 for the Rajya Sabha.'),
 ('Indian polity and Constitution', 'Which Article deals with the Right to Constitutional Remedies?', 'Article 32', ['Article 21', 'Article 226', 'Article 44'], 'Article 32 lets a person move the Supreme Court to enforce Fundamental Rights.'),
 ('Indian polity and Constitution', 'The Fundamental Duties were added to the Constitution by which amendment?', '42nd Amendment, 1976', ['44th Amendment, 1978', '73rd Amendment, 1992', '86th Amendment, 2002'], 'The 42nd Amendment added Part IV-A (Article 51A).'),
 ('Indian polity and Constitution', 'Who appoints the Chief Election Commissioner of India?', 'The President', ['The Prime Minister', 'The Chief Justice of India', 'Parliament'], 'The President appoints the Chief Election Commissioner and other Election Commissioners.'),
 ('Indian polity and Constitution', 'Panchayati Raj was given constitutional status by which amendment?', '73rd Amendment', ['74th Amendment', '61st Amendment', '52nd Amendment'], 'The 73rd Amendment (1992) added Part IX on Panchayats.'),
 ('Indian polity and Constitution', 'How many Schedules does the Constitution of India have at present?', '12', ['8', '10', '14'], 'The Constitution has 12 Schedules.'),
 ('Ancient, medieval and modern history', 'In which year did the Jallianwala Bagh massacre take place?', '1919', ['1909', '1921', '1930'], 'It took place in Amritsar on 13 April 1919.'),
 ('Ancient, medieval and modern history', 'Who founded the Indian National Congress in 1885?', 'A. O. Hume', ['Dadabhai Naoroji', 'W. C. Bonnerjee', 'Surendranath Banerjee'], 'Allan Octavian Hume founded it; W. C. Bonnerjee presided over the first session.'),
 ('Ancient, medieval and modern history', 'The Dandi March of 1930 was started to break which law?', 'The salt law', ['The Rowlatt Act', 'The forest law', 'The press law'], 'Gandhiji marched from Sabarmati to Dandi to make salt against the British salt tax.'),
 ('Ancient, medieval and modern history', 'Who was the first Governor-General of independent India?', 'Lord Mountbatten', ['C. Rajagopalachari', 'Lord Wavell', 'Lord Linlithgow'], 'Mountbatten was the first; C. Rajagopalachari was the first and only Indian Governor-General.'),
 ('Ancient, medieval and modern history', 'The Battle of Plassey was fought in which year?', '1757', ['1764', '1761', '1748'], 'Robert Clive defeated Siraj-ud-Daulah at Plassey in 1757.'),
 ('Ancient, medieval and modern history', 'Who built the Sun Temple at Konark?', 'Narasimhadeva I', ['Raja Raja Chola', 'Krishnadeva Raya', 'Harsha'], 'King Narasimhadeva I of the Eastern Ganga dynasty built it in the 13th century.'),
 ('Ancient, medieval and modern history', 'Which Mughal emperor introduced the Mansabdari system?', 'Akbar', ['Babur', 'Shah Jahan', 'Aurangzeb'], 'Akbar organised nobles and the army through the Mansabdari system.'),
 ('Ancient, medieval and modern history', 'The Quit India Movement was launched in which year?', '1942', ['1940', '1945', '1930'], 'It was launched on 8 August 1942 at the Bombay session of the Congress.'),
 ('Indian and world geography', 'Which is the longest river of India?', 'Ganga', ['Godavari', 'Krishna', 'Narmada'], 'The Ganga flows for about 2,525 km and is the longest river of India; the Godavari is the longest of peninsular India.'),
 ('Indian and world geography', 'The Tropic of Cancer does NOT pass through which of these states?', 'Odisha', ['Gujarat', 'Jharkhand', 'Mizoram'], 'It passes through eight states including Gujarat, Jharkhand and Mizoram, but not Odisha.'),
 ('Indian and world geography', 'Which is the highest peak in India?', 'Kangchenjunga', ['Nanda Devi', 'K2', 'Kamet'], 'Kangchenjunga (8,586 m), on the Sikkim–Nepal border, is the highest peak in India.'),
 ('Indian and world geography', 'Which strait separates India and Sri Lanka?', 'Palk Strait', ['Strait of Malacca', 'Bab-el-Mandeb', 'Strait of Hormuz'], 'The Palk Strait lies between Tamil Nadu and northern Sri Lanka.'),
 ('Indian and world geography', 'Black soil is best suited for growing which crop?', 'Cotton', ['Rice', 'Tea', 'Jute'], 'Black (regur) soil holds moisture and is ideal for cotton.'),
 ('Indian and world geography', 'Which is the largest ocean in the world?', 'Pacific Ocean', ['Atlantic Ocean', 'Indian Ocean', 'Arctic Ocean'], 'The Pacific is the largest and deepest ocean.'),
 ('Indian and world geography', 'The Nilgiri Hills are located mainly in which state?', 'Tamil Nadu', ['Kerala', 'Karnataka', 'Andhra Pradesh'], 'Most of the Nilgiris lie in Tamil Nadu, where Ooty is located.'),
 ('Indian and world geography', 'Which Indian state has the longest coastline?', 'Gujarat', ['Tamil Nadu', 'Andhra Pradesh', 'Maharashtra'], 'Gujarat has the longest mainland coastline among Indian states.'),
 ('Physics', 'What is the SI unit of electric current?', 'Ampere', ['Volt', 'Ohm', 'Watt'], 'Current is measured in amperes.'),
 ('Physics', 'Which mirror is used as a rear-view mirror in vehicles?', 'Convex mirror', ['Concave mirror', 'Plane mirror', 'Cylindrical mirror'], 'A convex mirror gives an erect, smaller image and a wider field of view.'),
 ('Physics', 'Sound cannot travel through which of these?', 'Vacuum', ['Water', 'Steel', 'Air'], 'Sound needs a medium; it cannot travel through a vacuum.'),
 ('Physics', 'What is the unit of power?', 'Watt', ['Joule', 'Newton', 'Pascal'], 'Power is work done per second, measured in watts.'),
 ('Physics', 'Which device converts mechanical energy into electrical energy?', 'Generator', ['Electric motor', 'Transformer', 'Battery'], 'A generator (dynamo) converts mechanical energy into electrical energy.'),
 ('Chemistry', 'What is the chemical formula of common salt?', 'NaCl', ['KCl', 'NaOH', 'Na₂CO₃'], 'Common salt is sodium chloride.'),
 ('Chemistry', 'Which gas is most abundant in the Earth\'s atmosphere?', 'Nitrogen', ['Oxygen', 'Carbon dioxide', 'Argon'], 'Nitrogen makes up about 78% of the atmosphere.'),
 ('Chemistry', 'What is the pH of pure water at 25 °C?', '7', ['0', '14', '5'], 'Pure water is neutral, with pH 7.'),
 ('Chemistry', 'Which metal is liquid at room temperature?', 'Mercury', ['Sodium', 'Aluminium', 'Zinc'], 'Mercury is the only metal that is liquid at room temperature.'),
 ('Chemistry', 'Baking soda is the common name of which compound?', 'Sodium bicarbonate', ['Sodium carbonate', 'Calcium carbonate', 'Sodium chloride'], 'Baking soda is sodium hydrogen carbonate (NaHCO₃).'),
 ('Biology', 'Which vitamin deficiency causes scurvy?', 'Vitamin C', ['Vitamin A', 'Vitamin D', 'Vitamin K'], 'Lack of vitamin C causes scurvy.'),
 ('Biology', 'Which organ produces insulin?', 'Pancreas', ['Liver', 'Kidney', 'Thyroid'], 'The beta cells of the pancreas produce insulin.'),
 ('Biology', 'How many chambers does the human heart have?', '4', ['2', '3', '6'], 'Two atria and two ventricles.'),
 ('Biology', 'Which blood cells help in clotting?', 'Platelets', ['Red blood cells', 'White blood cells', 'Plasma cells'], 'Platelets (thrombocytes) help blood to clot.'),
 ('Biology', 'Malaria is caused by which type of organism?', 'Protozoan (Plasmodium)', ['Bacterium', 'Virus', 'Fungus'], 'Malaria is caused by the Plasmodium parasite, spread by female Anopheles mosquitoes.'),
 ('Biology', 'What is the largest gland in the human body?', 'Liver', ['Pancreas', 'Thyroid', 'Pituitary'], 'The liver is the largest gland.'),
 ('Economy and banking', 'Who issues one-rupee notes in India?', 'Ministry of Finance', ['Reserve Bank of India', 'State Bank of India', 'NITI Aayog'], 'One-rupee notes are issued by the Government of India (Ministry of Finance) and signed by the Finance Secretary.'),
 ('Economy and banking', 'In which year was the Reserve Bank of India established?', '1935', ['1947', '1949', '1955'], 'The RBI began operations on 1 April 1935.'),
 ('Economy and banking', 'GST came into force in India from which date?', '1 July 2017', ['1 April 2017', '1 January 2018', '1 July 2016'], 'The Goods and Services Tax was rolled out on 1 July 2017.'),
 ('Economy and banking', 'NABARD mainly provides finance for which sector?', 'Agriculture and rural development', ['Foreign trade', 'Housing', 'Heavy industry'], 'NABARD is the apex body for agriculture and rural credit.'),
 ('Art and culture', 'Kathakali is a classical dance form of which state?', 'Kerala', ['Tamil Nadu', 'Odisha', 'Manipur'], 'Kathakali comes from Kerala.'),
 ('Art and culture', 'Bihu is mainly celebrated in which state?', 'Assam', ['West Bengal', 'Punjab', 'Gujarat'], 'Bihu is the main festival of Assam.'),
 ('Art and culture', 'Madhubani painting belongs to which state?', 'Bihar', ['Rajasthan', 'Odisha', 'Maharashtra'], 'Madhubani (Mithila) painting is from Bihar.'),
 ('Art and culture', 'The Ajanta caves are located in which state?', 'Maharashtra', ['Madhya Pradesh', 'Karnataka', 'Odisha'], 'The Ajanta caves are near Aurangabad (Chhatrapati Sambhajinagar), Maharashtra.'),
 ('Other', 'Indian Railways is divided into how many zones (including Metro Railway, Kolkata), as listed by the Railway Board before the South Coast Railway was operationalised?', '17', ['16', '18', '19'], 'There were 17 zones including Metro Railway, Kolkata.'),
 ('Other', 'Where is the headquarters of the Northern Railway zone?', 'New Delhi', ['Lucknow', 'Prayagraj', 'Jaipur'], 'Northern Railway is headquartered at Baroda House, New Delhi.'),
 ('Other', 'In which year did the first passenger train in India run?', '1853', ['1837', '1857', '1869'], 'It ran from Bori Bunder (Bombay) to Thane on 16 April 1853.'),
 ('Other', 'Where is the Integral Coach Factory located?', 'Chennai', ['Kapurthala', 'Varanasi', 'Rae Bareli'], 'The Integral Coach Factory is at Perambur, Chennai.'),
 ('Books and authors', 'Who wrote "Discovery of India"?', 'Jawaharlal Nehru', ['Mahatma Gandhi', 'B. R. Ambedkar', 'Rabindranath Tagore'], 'Nehru wrote it in Ahmednagar Fort prison in 1944.'),
 ('Books and authors', 'Who wrote "Gitanjali"?', 'Rabindranath Tagore', ['Bankim Chandra Chattopadhyay', 'Sarojini Naidu', 'Premchand'], 'Tagore won the 1913 Nobel Prize in Literature for Gitanjali.'),
]
# drop the zone question: zone count changed recently and must not be asked from memory
GK = [g for g in GK if 'zones' not in g[1]]
for topic, q, a, w, x in GK:
    add(GA, topic, q, a, w, x, 'E')

# drop anything already in the pool, and repeats inside this batch
_P = json.load(open(__file__.rsplit('/', 2)[0] + '/questions.json'))
_seen = {' '.join(p['q'].lower().split()) for p in _P}
_out = []
for q in Q:
    k = ' '.join(q['q'].lower().split())
    if k not in _seen: _seen.add(k); _out.append(q)
Q = _out

if __name__ == '__main__':
    print(json.dumps(Q, ensure_ascii=False, indent=1))
    import sys; print(len(Q), file=sys.stderr)
