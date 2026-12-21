"""Shared quantitative aptitude and reasoning batch, every answer computed (A2Z Prep, original).
Goes to TNPSC Group 4, Rajasthan CET, APPSC Group 1, CMAT; harder items also to XAT.
Run: python3 tools/pool/new/apt_x3.py > tools/pool/new/apt_x3.json"""
import json, random, re, math, itertools
from fractions import Fraction as F
random.seed(int(__import__("os").environ.get("APTSEED","5"))*7)
Q = []
QA, RS = 'Quantitative Aptitude', 'Reasoning'
BASE = ['TNG4', 'RJCET', 'APG1', 'CMAT']
HARD = BASE + ['XAT']
seen = set()


def n(x):
    x = F(x)
    return str(x.numerator) if x.denominator == 1 else f'{float(x):.2f}'.rstrip('0').rstrip('.')


def add(s, t, q, right, wrong, m, lv='M', exams=None):
    if q in seen: return
    seen.add(q)
    opts = [str(right)]
    for w in map(str, wrong):
        k = 1
        while w in opts:
            mt = re.search(r'\d+', w); assert mt, (q, w)
            w = w[:mt.start()] + str(int(mt.group(0)) + k) + w[mt.end():]; k += 1
        opts.append(w)
    assert len(set(opts)) == 4, (q, opts)
    random.shuffle(opts)
    Q.append(dict(subject=s, topic=t, q=q, o=opts, a=opts.index(str(right)), m=m, level=lv, exams=exams or (HARD if lv == 'H' else BASE)))


R = random.Random(int(__import__("os").environ.get("APTSEED","5")))
# Percentage
for _ in range(14):
    x = R.choice([20, 25, 30, 40, 50]); y = R.choice([10, 20, 25])
    net = F(100 + x) * F(100 - y) / 100 - 100
    add(QA, 'Percentage', f'A price is first increased by {x}% and then decreased by {y}%. What is the net change?', f'{"increase" if net > 0 else "decrease"} of {n(abs(net))}%' if net else 'no change',
        [f'increase of {x - y}%' if x != y else 'decrease of 1%', f'decrease of {n(abs(net) + 2)}%', f'increase of {n(abs(net) + 5)}%'], f'Net = (1 + {x}/100)(1 − {y}/100) − 1 = {n(net)}%.', 'M')
for _ in range(10):
    a_ = R.choice([20, 25, 40, 50]); b_ = R.choice([500, 640, 800, 1200])
    add(QA, 'Percentage', f'If {a_}% of a number is {b_ * a_ // 100}, what is the number?', b_, [b_ * 2, b_ // 2, b_ + 100], f'Number = {b_ * a_ // 100} × 100 ÷ {a_} = {b_}.', 'E')
for _ in range(8):
    p = R.choice([20, 25, 40, 60])
    d = F(p, 100 + p) * 100
    add(QA, 'Percentage', f'A\'s salary is {p}% more than B\'s. By what per cent is B\'s salary less than A\'s?', f'{n(d)}%', [f'{p}%', f'{n(d + 5)}%', f'{n(d - 3)}%'], f'Less by {p}/(100 + {p}) × 100 = {n(d)}%.', 'M')
# Profit and loss / discount
for _ in range(12):
    mp = R.choice([800, 1200, 1500, 2000, 2400]); d1 = R.choice([10, 20, 25]); pr = R.choice([10, 20, 25])
    sp = F(mp) * (100 - d1) / 100; cp = sp * 100 / (100 + pr)
    add(QA, 'Profit and loss', f'An article marked at ₹{mp} is sold at a discount of {d1}%, still giving a profit of {pr}%. What is its cost price?', f'₹{n(cp)}', [f'₹{n(sp)}', f'₹{n(cp + 50)}', f'₹{n(F(mp) * (100 - d1 - pr) / 100)}'], f'SP = {mp} × {100 - d1}/100 = ₹{n(sp)}; CP = SP × 100/{100 + pr} = ₹{n(cp)}.', 'M')
for _ in range(6):
    d1, d2 = R.choice([(10, 10), (20, 10), (20, 20), (25, 20), (30, 10)])
    eq = 100 - F(100 - d1) * F(100 - d2) / 100
    add(QA, 'Profit and loss', f'What single discount is equal to two successive discounts of {d1}% and {d2}%?', f'{n(eq)}%', [f'{d1 + d2}%', f'{n(eq - 3)}%', f'{n(eq + 4)}%'], f'Single discount = {d1} + {d2} − ({d1} × {d2})/100 = {n(eq)}%.', 'M')
# Ratio, ages, partnership
for _ in range(10):
    a_, b_ = R.choice([(2, 3), (3, 5), (4, 7), (5, 3), (7, 9)]); tot = (a_ + b_) * R.choice([60, 80, 120, 150])
    add(QA, 'Ratio and proportion', f'₹{tot} is divided between A and B in the ratio {a_} : {b_}. What is B\'s share?', f'₹{tot * b_ // (a_ + b_)}', [f'₹{tot * a_ // (a_ + b_)}', f'₹{tot // 2}', f'₹{tot * b_ // (a_ + b_) + 60}'], f'B\'s share = {b_}/{a_ + b_} × {tot} = ₹{tot * b_ // (a_ + b_)}.', 'E')
for _ in range(8):
    k = R.choice([3, 4, 5]); x = R.choice([4, 6, 8]); a_ = R.choice([2, 3]); b_ = a_ + R.choice([1, 2])
    # present ages a*m and b*m; after x years ratio (a m + x):(b m + x)
    m_ = R.choice([4, 5, 6, 8])
    A, B = a_ * m_, b_ * m_
    g = math.gcd(A + x, B + x)
    add(QA, 'Ages', f'The ages of A and B are in the ratio {a_} : {b_}, and B is {B - A} years older than A. What will be the ratio of their ages after {x} years?', f'{(A + x) // g} : {(B + x) // g}', [f'{a_} : {b_}', f'{(A + x) // g + 1} : {(B + x) // g}', f'{(A + x) // g} : {(B + x) // g + 2}'], f'One ratio part = {B - A} ÷ {b_ - a_} = {m_}, so ages are {A} and {B}; after {x} years: {A + x} : {B + x} = {(A + x) // g} : {(B + x) // g}.', 'M')
for _ in range(6):
    ca, cb = R.choice([(4000, 6000), (5000, 7500), (12000, 8000)]); ta, tb = R.choice([(12, 8), (12, 6), (9, 12)]); prof = R.choice([5000, 7000, 9000])
    sa, sb = ca * ta, cb * tb; g = math.gcd(sa, sb); share = F(sa, sa + sb) * prof
    add(QA, 'Partnership', f'A invests ₹{ca} for {ta} months and B invests ₹{cb} for {tb} months. Out of a profit of ₹{prof}, what is A\'s share?', f'₹{n(share)}', [f'₹{n(prof - share)}', f'₹{prof // 2}', f'₹{n(share + 250)}'], f'Ratio = {ca}×{ta} : {cb}×{tb} = {sa // g} : {sb // g}; A gets {sa // g}/{(sa + sb) // g} × {prof} = ₹{n(share)}.', 'M')
# Averages
for _ in range(10):
    k = R.choice([5, 6, 8, 10]); av = R.choice([24, 35, 42, 50]); new = R.choice([60, 72, 90])
    na = F(k * av + new, k + 1)
    add(QA, 'Average', f'The average of {k} numbers is {av}. If {new} is added, what is the new average?', n(na), [n(na + 2), n(F(av + new, 2)), n(na - 3)], f'New total = {k} × {av} + {new} = {k * av + new}; average = {k * av + new}/{k + 1} = {n(na)}.', 'E')
for _ in range(6):
    s = R.choice([11, 15, 21, 25])
    add(QA, 'Average', f'What is the average of the first {s} natural numbers?', n(F(s + 1, 2)), [n(F(s, 2)), n(F(s + 1, 2) + 1), str(s)], f'Average of 1 to n = (n + 1)/2 = {n(F(s + 1, 2))}.', 'E')
# Simple and compound interest
for _ in range(10):
    P = R.choice([5000, 8000, 10000, 12500, 20000]); r = R.choice([5, 8, 10, 12]); t = 2
    ci = F(P) * (F(100 + r, 100) ** t - 1); si = F(P * r * t, 100)
    add(QA, 'Compound interest', f'What is the difference between compound interest and simple interest on ₹{P} for 2 years at {r}% per annum?', f'₹{n(ci - si)}', [f'₹{n(si)}', f'₹{n((ci - si) * 2)}', f'₹{n(ci - si + 10)}'], f'For 2 years, CI − SI = P(r/100)² = {P} × ({r}/100)² = ₹{n(ci - si)}.', 'M')
for _ in range(6):
    r = R.choice([5, 10, 20, 25])
    t = 100 // r
    add(QA, 'Simple interest', f'At what time will a sum double itself at {r}% simple interest per annum?', f'{t} years', [f'{t + 2} years', f'{t * 2} years', f'{max(t - 2, 1) if t - 2 != t else t + 1} years'], f'To double, SI = P, so T = 100/R = 100/{r} = {t} years.', 'E')
# Time and work, pipes
for _ in range(12):
    a_, b_ = R.choice([(10, 15), (12, 24), (20, 30), (15, 10), (18, 36), (24, 40)])
    t = F(a_ * b_, a_ + b_)
    add(QA, 'Time and work', f'A can finish a job in {a_} days and B in {b_} days. In how many days can they finish it together?', f'{n(t)} days', [f'{(a_ + b_) // 2} days', f'{n(t + 2)} days', f'{a_ + b_} days'], f'Together per day: 1/{a_} + 1/{b_} = {(a_ + b_)}/{a_ * b_}; time = {n(t)} days.', 'M')
for _ in range(6):
    fa, eb = R.choice([(6, 9), (10, 15), (12, 18), (8, 24)])
    t = F(fa * eb, eb - fa)
    add(QA, 'Pipes and cisterns', f'A pipe fills a tank in {fa} hours and another empties it in {eb} hours. If both are opened together, how long will the tank take to fill?', f'{n(t)} hours', [f'{eb - fa} hours', f'{n(F(fa * eb, fa + eb))} hours', f'{n(t + 3)} hours'], f'Net rate = 1/{fa} − 1/{eb} = {eb - fa}/{fa * eb}; time = {n(t)} hours.', 'M')
# Speed, distance, trains, boats
for _ in range(10):
    L = R.choice([120, 150, 200, 240]); v = R.choice([36, 54, 72, 90])
    t = F(L) / (F(v) * 5 / 18)
    add(QA, 'Time, speed and distance', f'A train {L} m long, running at {v} km/h, crosses a pole in how many seconds?', f'{n(t)} seconds', [f'{n(t * 2)} seconds', f'{n(F(L, v))} seconds', f'{n(t + 4)} seconds'], f'{v} km/h = {n(F(v) * 5 / 18)} m/s; time = {L} ÷ {n(F(v) * 5 / 18)} = {n(t)} s.', 'E')
for _ in range(6):
    a_, b_ = R.choice([(40, 60), (30, 45), (36, 54), (50, 75)])
    av = F(2 * a_ * b_, a_ + b_)
    add(QA, 'Time, speed and distance', f'A car goes from P to Q at {a_} km/h and returns at {b_} km/h. What is its average speed for the whole journey?', f'{n(av)} km/h', [f'{(a_ + b_) // 2} km/h', f'{n(av + 4)} km/h', f'{n(av - 5)} km/h'], f'Average speed = 2ab/(a + b) = 2 × {a_} × {b_}/{a_ + b_} = {n(av)} km/h.', 'M')
for _ in range(6):
    b_, s_ = R.choice([(12, 3), (15, 5), (10, 2), (18, 4)]); d = R.choice([30, 45, 60, 72])
    up = b_ - s_; dn = b_ + s_
    t = F(d, up) + F(d, dn)
    add(QA, 'Boats and streams', f'A boat\'s speed in still water is {b_} km/h and the stream flows at {s_} km/h. How long will it take to go {d} km upstream and come back?', f'{n(t)} hours', [f'{n(F(2 * d, b_))} hours', f'{n(t + 1)} hours', f'{n(F(d, up))} hours'], f'Upstream {up} km/h, downstream {dn} km/h; time = {d}/{up} + {d}/{dn} = {n(t)} h.', 'H')
# Mixtures
for _ in range(6):
    c1, c2, target = R.choice([(20, 50, 30), (10, 40, 25), (30, 60, 40), (15, 45, 35)])
    r1, r2 = c2 - target, target - c1; g = math.gcd(r1, r2)
    add(QA, 'Mixtures and alligation', f'In what ratio must a {c1}% acid solution be mixed with a {c2}% acid solution to get a {target}% solution?', f'{r1 // g} : {r2 // g}', [f'{r2 // g} : {r1 // g}' if r1 != r2 else '2 : 1', f'{c1} : {c2}', f'{r1 // g + 1} : {r2 // g}'], f'By alligation: ({c2} − {target}) : ({target} − {c1}) = {r1} : {r2} = {r1 // g} : {r2 // g}.', 'H')
# Number system
for _ in range(8):
    a_ = R.choice([3, 7, 9, 13]); p = R.choice([23, 37, 45, 102])
    last = pow(a_, p, 10)
    add(QA, 'Number system', f'What is the unit digit of {a_}^{p}?', last, [(last + 2) % 10, (last + 4) % 10, (last + 6) % 10], f'Unit digits of powers of {a_} repeat in a cycle of 4; {p} mod 4 = {p % 4}, giving unit digit {last}.', 'M')
for _ in range(6):
    nums = R.sample([12, 15, 18, 20, 24, 30], 3); l = math.lcm(*nums); rmd = R.choice([3, 5, 7])
    add(QA, 'HCF and LCM', f'What is the smallest number that leaves a remainder of {rmd} when divided by {nums[0]}, {nums[1]} and {nums[2]}?', l + rmd, [l, l + rmd + nums[0], l * 2 + rmd], f'LCM of {nums[0]}, {nums[1]}, {nums[2]} = {l}; add the remainder: {l + rmd}.', 'M')
# Mensuration
for _ in range(6):
    r = R.choice([7, 14, 21]); h = R.choice([10, 12, 15])
    v = F(22, 7) * r * r * h
    add(QA, 'Mensuration', f'Taking π = 22/7, what is the volume of a cylinder with radius {r} cm and height {h} cm?', f'{n(v)} cm³', [f'{n(v / 3)} cm³', f'{n(F(22, 7) * 2 * r * h)} cm³', f'{n(v + 154)} cm³'], f'V = πr²h = 22/7 × {r}² × {h} = {n(v)} cm³.', 'M')
for _ in range(4):
    a_ = R.choice([6, 8, 10, 12])
    add(QA, 'Mensuration', f'What is the total surface area of a cube of side {a_} cm?', f'{6 * a_ * a_} cm²', [f'{a_ ** 3} cm²', f'{4 * a_ * a_} cm²', f'{6 * a_ * a_ + 12} cm²'], f'TSA = 6a² = 6 × {a_}² = {6 * a_ * a_} cm².', 'E')
# Data interpretation (small table)
for _ in range(6):
    yrs = ['2021', '2022', '2023', '2024']; vals = [R.choice(range(120, 260, 10)) for _ in yrs]
    i = R.randrange(1, 4)
    g = F(vals[i] - vals[i - 1], vals[i - 1]) * 100
    tbl = ', '.join(f'{y}: {v}' for y, v in zip(yrs, vals))
    add(QA, 'Data interpretation', f'Sales of a shop (in thousand units) were {tbl}. What was the percentage change from {yrs[i - 1]} to {yrs[i]}?', f'{n(abs(g))}% {"increase" if g >= 0 else "decrease"}', [f'{n(abs(g) + 5)}% {"increase" if g >= 0 else "decrease"}', f'{n(abs(g))}% {"decrease" if g >= 0 else "increase"}', f'{n(abs(F(vals[i] - vals[i - 1], vals[i])) * 100)}% {"increase" if g >= 0 else "decrease"}'], f'Change = ({vals[i]} − {vals[i - 1]})/{vals[i - 1]} × 100 = {n(g)}%.', 'H')
# Reasoning: number series
for _ in range(10):
    kind = R.choice(['ap', 'gp', 'sq', 'diff'])
    if kind == 'ap':
        a_, d = R.randint(3, 20), R.randint(3, 9); s = [a_ + d * i for i in range(6)]; why = f'each term increases by {d}'
    elif kind == 'gp':
        a_, r = R.randint(2, 5), R.choice([2, 3]); s = [a_ * r ** i for i in range(6)]; why = f'each term is multiplied by {r}'
    elif kind == 'sq':
        b = R.randint(2, 6); s = [(b + i) ** 2 + 1 for i in range(6)]; why = 'terms are n² + 1 for consecutive n'
    else:
        a_ = R.randint(2, 9); s = [a_]
        for i in range(5): s.append(s[-1] + (i + 1) * 2)
        why = 'the differences are 2, 4, 6, 8, 10'
    add(RS, 'Number series', f'Find the next term: {", ".join(map(str, s[:5]))}, ?', s[5], [s[5] + 2, s[5] - 3, s[5] + 7], f'Here {why}, so the next term is {s[5]}.', 'E')
# Reasoning: coding
for w in ['TEACH', 'RIVER', 'PLANT', 'MONEY', 'GREEN', 'LIGHT', 'WATER', 'STONE']:
    k = R.choice([1, 2, 3])
    enc = ''.join(chr((ord(c) - 65 + k) % 26 + 65) for c in w)
    w2 = R.choice(['CLOUD', 'BRICK', 'FIELD', 'NIGHT', 'SMILE'])
    enc2 = ''.join(chr((ord(c) - 65 + k) % 26 + 65) for c in w2)
    wrong = [''.join(chr((ord(c) - 65 + k + 1) % 26 + 65) for c in w2), ''.join(chr((ord(c) - 65 - k) % 26 + 65) for c in w2), enc2[::-1]]
    add(RS, 'Coding-decoding', f'If {w} is written as {enc}, how is {w2} written in that code?', enc2, wrong, f'Each letter moves {k} place(s) forward in the alphabet, so {w2} → {enc2}.', 'E')
# Reasoning: direction
for _ in range(6):
    a_, b_ = R.choice([(3, 4), (6, 8), (5, 12), (9, 12)])
    d = int(math.hypot(a_, b_))
    add(RS, 'Direction sense', f'Ravi walks {a_} km north, then turns right and walks {b_} km. How far is he from the starting point?', f'{d} km', [f'{a_ + b_} km', f'{d + 1} km', f'{abs(b_ - a_)} km'], f'He ends {a_} km north and {b_} km east: distance = √({a_}² + {b_}²) = {d} km.', 'E')
# Reasoning: calendar and clock
for h, m_ in [(3, 30), (4, 20), (8, 10), (2, 45), (9, 15)]:
    ang = abs(F(60 * h - 11 * m_, 2)); ang = min(ang, 360 - ang)
    add(RS, 'Clock', f'What is the angle between the hour and minute hands at {h}:{m_:02d}?', f'{n(ang)}°', [f'{n(ang + 15)}°', f'{n(abs(30 * h - 6 * m_))}°' if n(abs(30 * h - 6 * m_)) != n(ang) else f'{n(ang + 10)}°', f'{n(360 - ang) if ang != 180 else 90}°'], f'Angle = |30h − 5.5m| = |{30 * h} − {n(F(11 * m_, 2))}| = {n(ang)}°.', 'M')
for y, d0 in [(2027, 'Friday'), (2025, 'Wednesday')]:
    days = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
    import datetime as dt
    real = days[dt.date(y, 1, 1).weekday()]
    later = days[dt.date(y, 3, 1).weekday()]
    add(RS, 'Calendar', f'1 January {y} is a {real}. What day of the week is 1 March {y}?', later, [d for d in days if d != later][:3], f'January has 31 days and February {29 if y % 4 == 0 else 28} in {y}: {31 + (29 if y % 4 == 0 else 28)} days = {(31 + (29 if y % 4 == 0 else 28)) // 7} weeks + {(31 + (29 if y % 4 == 0 else 28)) % 7} days, so {later}.', 'M')
print(json.dumps(Q, ensure_ascii=False, indent=0))
