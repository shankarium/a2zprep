"""Original aptitude and reasoning questions for the round-3 model papers (A2Z Prep). Every answer is computed or solved in code."""
import random, math, itertools, re, datetime
from fractions import Fraction as F

R = random.Random(22122026)
OUT = {}      # (subject, topic) -> list of dict(q, o[5], m, lv); o[0] is the right answer
SEEN = set()
QA, RS = 'Quantitative Aptitude', 'Reasoning'
NAMES = ['Asha', 'Ravi', 'Meena', 'Kiran', 'Farhan', 'Latha', 'Joseph', 'Neha', 'Vikram', 'Sunita', 'Imran', 'Deepa', 'Gopal', 'Anita', 'Manoj', 'Rekha', 'Arjun', 'Priya', 'Suresh', 'Kavita']


def n(x):
    x = F(x)
    if x.denominator == 1:
        s = str(abs(x.numerator)); t = s[-3:]; s = s[:-3]
        while s: t = s[-2:] + ',' + t; s = s[:-2]
        return ('−' if x < 0 else '') + t
    if (x * 100).denominator == 1: return f'{float(x):.2f}'.rstrip('0').rstrip('.').replace('-', '−')
    w, r = divmod(abs(x.numerator), x.denominator)
    return ('−' if x < 0 else '') + (f'{w} ' if w else '') + f'{r}/{x.denominator}'


def add(s, t, q, right, wrong, m, lv='M', fmt=None):
    """right/wrong are numbers (with fmt '₹{}' etc.) or strings."""
    if q in SEEN: return
    f = (lambda v: (fmt or '{}').format(n(v))) if not isinstance(right, str) else str
    o = [f(right)]
    for w in wrong:
        if not isinstance(right, str) and (F(w) <= 0 < F(right)): continue
        if f(w) not in o: o.append(f(w))
    if not isinstance(right, str):
        step = max(F(1), F(round(abs(F(right)) / 10))) if abs(F(right)) >= 10 else F(1)
        k = 1
        while len(o) < 5:
            for c in (F(right) + k * step, F(right) - k * step):
                if (c > 0 or F(right) <= 0) and f(c) not in o and len(o) < 5: o.append(f(c))
            k += 1
    if len(o) < 4: return
    SEEN.add(q)
    OUT.setdefault((s, t), []).append(dict(q=q, o=o[:5], m=m, lv=lv))


def many(k, fn):
    for _ in range(k): fn()


def nm(k=1): return R.sample(NAMES, k)


# ---------------------------------------------------------------- numbers
def f():
    d = R.choice([13, 17, 19, 23, 27, 29, 31, 37]); N = R.randint(3000, 9800); r = N % d
    if not r: return
    if R.random() < .5: add(QA, 'Number system', f'What is the smallest number that should be subtracted from {N} so that the result is divisible by {d}?', r, [d - r, r + 1, r + 3, d], f'{N} = {d} × {N // d} + {r}. Subtract the remainder {r}.', 'E')
    else: add(QA, 'Number system', f'Which smallest number must be added to {N} to get a multiple of {d}?', d - r, [r, d - r + 2, d, d - r + 5], f'{N} leaves the remainder {r} when divided by {d}. Add {d} − {r} = {d - r}.', 'E')
many(26, f)
def f():
    b = R.choice([2, 3, 7, 8, 12, 13, 17, 18, 23, 27]); p = R.randint(35, 160); c = R.choice([4, 9, 14, 19]); q = R.randint(21, 60)
    a = (pow(b, p, 10) + pow(c, q, 10)) % 10
    add(QA, 'Number system', f'Find the unit digit of {b}^{p} + {c}^{q}.', a, [(a + k) % 10 or 5 for k in (2, 4, 7, 1)] if a else [2, 4, 6, 8], f'Unit digits repeat in cycles. {b}^{p} ends in {pow(b, p, 10)} and {c}^{q} ends in {pow(c, q, 10)}. The sum ends in {a}.', 'M')
many(16, f)
def f():
    a, b, c = R.randint(2, 4), R.randint(1, 3), R.randint(1, 2); N = 2 ** a * 3 ** b * 5 ** c; t = (a + 1) * (b + 1) * (c + 1)
    add(QA, 'Number system', f'How many factors does {N} have?', t, [t - 2, t + 2, a * b * c, t + 4], f'{N} = 2^{a} × 3^{b} × 5^{c}. Number of factors = ({a}+1)({b}+1)({c}+1) = {t}.', 'M')
many(10, f)
def f():
    d = R.choice([7, 9, 11, 13]); r1 = R.randint(2, d - 1); k = R.randint(2, 6); D = d * R.choice([3, 4, 5]); big = R.choice([r1 + d, r1 + 2 * d])
    add(QA, 'Number system', f'A number leaves the remainder {big} when divided by {D}. What remainder will it leave when divided by {d}?', r1, [r1 + 1, big, (r1 + 3) % d or 1, d - r1], f'{D} is a multiple of {d}, so only the remainder matters: {big} ÷ {d} leaves {r1}.', 'M')
many(12, f)
def f():
    h = R.choice([4, 6, 7, 8, 9, 12, 13, 15]); a, b = R.choice([(3, 4), (4, 5), (5, 7), (3, 7), (5, 6), (4, 9), (7, 8), (5, 8)]); l = h * a * b
    add(QA, 'HCF and LCM', f'Two numbers are in the ratio {a} : {b} and their HCF is {h}. What is their LCM?', l, [h * (a + b), h * a, a * b, l // 2], f'The numbers are {a * h} and {b * h}. LCM = {h} × {a} × {b} = {n(l)}.', 'E')
many(14, f)
def f():
    t = R.choice([(6, 8, 12), (9, 12, 15), (10, 15, 20), (12, 16, 24), (8, 10, 12), (15, 20, 30), (12, 15, 18), (16, 24, 36)]); r = R.randint(2, 5); l = math.lcm(*t)
    add(QA, 'HCF and LCM', f'Find the smallest number that leaves the remainder {r} when divided by {t[0]}, {t[1]} and {t[2]}.', l + r, [l, l - r, 2 * l + r, l + r + 5], f'LCM of {t[0]}, {t[1]} and {t[2]} is {l}. Add the common remainder: {l} + {r} = {l + r}.', 'E')
many(12, f)
def f():
    g = R.choice([15, 20, 25, 30, 35, 40, 45]); a, b = R.choice([(9, 7), (8, 5), (11, 6), (12, 7), (13, 9), (7, 4)])
    add(QA, 'HCF and LCM', f'A hall is {a * g} cm long and {b * g} cm wide. What is the least number of equal square tiles needed to cover the floor fully?', a * b, [a + b, g, a * b + 4, (a - 1) * b], f'The largest tile has side HCF({a * g}, {b * g}) = {g} cm. Tiles = {a} × {b} = {a * b}.', 'M')
many(12, f)
def f():
    a, b, c, d, e_ = R.randint(12, 48), R.randint(3, 9), R.randint(2, 9), R.choice([2, 3, 4, 6]), R.randint(11, 60)
    v = a * b + c * d * d - e_
    add(QA, 'Simplification and approximation', f'What should come in place of the question mark? {a} × {b} + {c * d * d * d} ÷ {d} − {e_} = ?', v, [v + 10, v - 12, v + 2 * e_, v + d], f'{a} × {b} = {a * b} and {c * d * d * d} ÷ {d} = {c * d * d}. {a * b} + {c * d * d} − {e_} = {v}.', 'E')
many(30, f)
def f():
    p = R.choice([15, 20, 25, 35, 40, 45, 60, 75]); x = R.choice([240, 360, 480, 640, 720, 840, 1200, 1600]); q = R.choice([10, 30, 50]); y = R.choice([150, 250, 350, 450, 620]); v = F(p * x + q * y, 100)
    add(QA, 'Simplification and approximation', f'What should come in place of the question mark? {p}% of {x} + {q}% of {y} = ?', v, [v + 15, v - 20, v + 24, v - 9], f'{p}% of {x} = {n(F(p * x, 100))} and {q}% of {y} = {n(F(q * y, 100))}. Total = {n(v)}.', 'E')
many(26, f)
def f():
    a, b, c = R.randint(14, 39), R.randint(12, 29), R.randint(5, 19); x = R.choice([3, 4, 6, 7]); v = a * b + c * x
    add(QA, 'Simplification and approximation', f'What approximate value should come in place of the question mark? {a - .02:.2f} × {b + .01:.2f} + {c * 10 + .3:.1f} ÷ 9.98 × {x} = ?', v, [v + 40, v - 35, v + 75, v - 80], f'Round the numbers: {a} × {b} + {c * 10} ÷ 10 × {x} = {a * b} + {c * x} = {v}.', 'M')
many(24, f)
def f():
    a, b, c = R.randint(12, 31), R.randint(11, 25), R.choice([4, 6, 8, 11, 13]); v = a * a - b * b + c ** 2
    add(QA, 'Simplification and approximation', f'What should come in place of the question mark? {a}² − {b}² + √{c ** 4} = ?', v, [v - 10, v + 18, v - 2 * c, v + 31], f'{a}² = {a * a}, {b}² = {b * b} and √{c ** 4} = {c * c}. So the value is {v}.', 'E')
many(16, f)
def f():
    b = R.choice([2, 3, 5]); p, q, r = R.randint(5, 9), R.randint(3, 6), R.randint(4, 8); x = p + q - r
    add(QA, 'Surds and indices', f'If {b}^{p} × {b}^{q} ÷ {b}^{r} = {b}^x, what is the value of x?', x, [p + q + r, x + 2, abs(p - q + r), x - 1], f'Add the powers when multiplying and subtract when dividing: {p} + {q} − {r} = {x}.', 'E')
many(8, f)
# ---------------------------------------------------------------- percentage
def f():
    w = R.choice([52, 54, 55, 56, 58, 60, 62, 65]); V = R.choice([6000, 8000, 9000, 12000, 15000, 24000]); inv = R.choice([5, 10, 20]); val = F(V * (100 - inv), 100); mj = val * (2 * w - 100) / 100
    add(QA, 'Percentage', f'In an election between two candidates, {n(V)} votes were cast and {inv}% of them were invalid. The winner got {w}% of the valid votes. By how many votes did the winner win?', mj, [val * w / 100, F(V * (2 * w - 100), 100), mj + 120, mj - 80], f'Valid votes = {n(val)}. Margin = ({w} − {100 - w})% = {2 * w - 100}% of {n(val)} = {n(mj)}.', 'M')
many(20, f)
def f():
    a, b = R.choice([10, 20, 5, 25]), R.choice([10, 20, 30, 4]); P = R.choice([20000, 40000, 50000, 80000, 125000]); v = F(P) * (100 + a) / 100 * (100 - b) / 100
    add(QA, 'Percentage', f'The population of a town is {n(P)}. It rises by {a}% in the first year and falls by {b}% in the second. What is the population after two years?', v, [F(P) * (100 + a - b) / 100, F(P) * (100 + a) / 100, v + 1000, v - 800], f'{n(P)} × {100 + a}/100 × {100 - b}/100 = {n(v)}.', 'M')
many(16, f)
def f():
    p = R.choice([33, 35, 36, 40, 45]); g = R.choice([120, 150, 180, 210]); s = R.choice([10, 15, 20, 25, 30]); 
    if (g + s) * 100 % p: return
    T = (g + s) * 100 // p
    add(QA, 'Percentage', f'A student needs {p}% marks to pass. {nm()[0]} scored {g} marks and failed by {s} marks. What are the maximum marks?', T, [T + 50, T - 50, (g + s) * 2, T + 100], f'Pass marks = {g} + {s} = {g + s}, which is {p}% of the total. Total = {g + s} × 100 ÷ {p} = {T}.', 'E')
many(60, f)
def f():
    r = R.choice([20, 25, 50, 60, 10, 40]); ans = F(100 * r, 100 + r)
    who = R.choice(['petrol', 'sugar', 'rice', 'cooking oil', 'wheat flour', 'milk'])
    add(QA, 'Percentage', f'The price of {who} rises by {r}%. By what per cent should a family cut its use so that the spending on {who} does not change?', ans, [r, ans + 5, ans - 3, F(100 * r, 100 - r) if r < 100 else 90], f'Cut = {r} ÷ (100 + {r}) × 100 = {n(ans)}%.', 'M', '{}%')
many(26, f)
def f():
    a, b, c = R.choice([(30, 20, 10), (40, 15, 25), (25, 20, 15), (35, 25, 10), (30, 25, 20)]); sv = 100 - a - b - c; I = R.choice([20000, 30000, 40000, 50000, 60000]); v = F(I * sv, 100)
    add(QA, 'Percentage', f'{nm()[0]} spends {a}% of the monthly income on rent, {b}% on food and {c}% on travel, and saves the remaining {n(v)} rupees. What is the monthly income?', I, [I + 5000, I - 5000, I * 2, F(v * 100, a)], f'Savings = 100 − {a} − {b} − {c} = {sv}%. Income = {n(v)} × 100 ÷ {sv} = ₹{n(I)}.', 'E', '₹{}')
many(20, f)
# ---------------------------------------------------------------- profit and loss
def f():
    a, b = R.choice([(12, 10), (15, 12), (20, 16), (25, 20), (18, 15), (10, 8), (16, 20), (20, 25), (8, 10)]); v = F(100 * (a - b), b)
    k = 'profit' if v > 0 else 'loss'; v = abs(v)
    add(QA, 'Profit, loss and discount', f'The cost price of {a} articles is equal to the selling price of {b} articles. What is the {k} per cent?', v, [v + 5, F(100 * abs(a - b), a), v - 5, v + 10], f'{k.capitalize()} % = ({a} − {b}) ÷ {b} × 100, taken without the sign = {n(v)}%.', 'M', '{}%')
many(20, f)
def f():
    c = R.choice([240, 360, 450, 500, 640, 800, 1250, 1500]); d = R.choice([10, 20, 25, 15]); p = R.choice([8, 12.5, 20, 35, 26]); p = F(p); sp = c * (100 + p) / 100; mp = sp * 100 / (100 - d)
    if (mp * 4).denominator != 1: return
    add(QA, 'Profit, loss and discount', f'A trader buys an article for ₹{n(c)}. At what price should it be marked so that after a discount of {d}% there is still a profit of {n(p)}%?', mp, [sp, c * (100 + p + d) / 100, mp + 40, mp - 30], f'Selling price = {n(c)} × {n(100 + p)}/100 = ₹{n(sp)}. Marked price = {n(sp)} × 100/{100 - d} = ₹{n(mp)}.', 'M', '₹{}')
many(60, f)
def f():
    x = R.choice([10, 20, 25, 15, 5, 30]); s = R.choice([990, 1200, 1500, 2400, 3960, 4800]); v = F(x * x, 100)
    add(QA, 'Profit, loss and discount', f'A man sells two phones for ₹{n(s)} each. He gains {x}% on one and loses {x}% on the other. What is his overall result?', f'Loss of {n(v)}%', [f'Gain of {n(v)}%', 'No gain, no loss', f'Loss of {x}%', f'Gain of {n(v + 1)}%'], f'When the selling prices are equal and the gain and loss per cent are the same, there is always a loss of x²/100 = {n(v)}%.', 'M')
many(16, f)
def f():
    w = R.choice([900, 800, 950, 960, 750, 850]); v = F(100 * (1000 - w), w)
    add(QA, 'Profit, loss and discount', f'A shopkeeper claims to sell at cost price but uses a weight of {w} g for 1 kg. What is his gain per cent?', v, [F(1000 - w, 10), v + 2, v - 1, v + 5], f'He gives {w} g and charges for 1,000 g. Gain = {1000 - w}/{w} × 100 = {n(v)}%.', 'M', '{}%')
many(8, f)
def f():
    p1, p2 = R.choice([(10, 15), (5, 12), (8, 14), (12, 20), (6, 18)]); d = R.choice([30, 45, 60, 72, 90]); 
    if d * 100 % (p2 + p1): return
    c = F(d * 100, p1 + p2)
    add(QA, 'Profit, loss and discount', f'An item is sold at a loss of {p1}%. If it had been sold for ₹{d} more, there would have been a profit of {p2}%. What is the cost price?', c, [c + 60, c - 40, F(d * 100, p2), c + 100], f'The difference is {p1} + {p2} = {p1 + p2}% of the cost price = ₹{d}. Cost price = ₹{n(c)}.', 'M', '₹{}')
many(40, f)
def f():
    b, g = R.choice([(3, 1), (4, 1), (5, 1), (2, 1), (5, 2), (7, 3), (9, 1)]); v = F(100 * g, b + g)
    add(QA, 'Profit, loss and discount', f'A shop offers "Buy {b}, get {g} free". What discount per cent does this work out to?', v, [F(100 * g, b), v + 5, v - 4, v + 10], f'You pay for {b} and get {b + g}. Discount = {g}/{b + g} × 100 = {n(v)}%.', 'E', '{}%')
many(10, f)
# ---------------------------------------------------------------- interest
def f():
    P = R.choice([5000, 8000, 10000, 12000, 15000, 20000, 25000]); r = R.choice([4, 5, 6, 8, 10, 12]); d = F(P * r * r, 10000)
    add(QA, 'Simple and compound interest', f'What is the difference between compound interest and simple interest on ₹{n(P)} for 2 years at {r}% a year?', d, [F(P * r, 100), d * 2, d + 10, d + 25], f'For 2 years the difference is P(r/100)² = {n(P)} × ({r}/100)² = ₹{n(d)}.', 'M', '₹{}')
many(26, f)
def f():
    P = R.choice([2000, 3000, 4500, 6000, 7500, 8400]); r = R.choice([5, 6, 8, 9, 10, 12]); t = R.choice([2, 3, 4, 5]); s = F(P * r * t, 100)
    k = R.randrange(3); w = nm()[0]
    if k == 0: add(QA, 'Simple and compound interest', f'{w} lent ₹{n(P)} at simple interest and got ₹{n(s)} as interest after {t} years. What was the yearly rate?', r, [r + 1, r + 2, r - 1, r + 3], f'Rate = {n(s)} × 100 ÷ ({n(P)} × {t}) = {r}%.', 'E', '{}%')
    elif k == 1: add(QA, 'Simple and compound interest', f'In how many years will ₹{n(P)} earn a simple interest of ₹{n(s)} at {r}% a year?', t, [t + 1, t + 2, t - 1, t + 3], f'Time = {n(s)} × 100 ÷ ({n(P)} × {r}) = {t} years.', 'E', '{} years')
    else: add(QA, 'Simple and compound interest', f'A sum becomes ₹{n(P + s)} in {t} years at {r}% simple interest a year. What is the sum?', P, [P + 500, P - 400, P + 1000, s], f'Amount = P(1 + {r}×{t}/100) = P × {n(F(100 + r * t, 100))}. So P = ₹{n(P)}.', 'M', '₹{}')
many(46, f)
def f():
    P = R.choice([8000, 10000, 16000, 20000, 50000]); r = R.choice([5, 10, 20, 25]); t = R.choice([2, 3]); A = P * F(100 + r, 100) ** t
    add(QA, 'Simple and compound interest', f'₹{n(P)} is invested at {r}% a year, compounded yearly. What is the amount after {t} years?', A, [P + F(P * r * t, 100), A + 200, A - 300, A + 500], f'Amount = {n(P)} × ({n(F(100 + r, 100))})^{t} = ₹{n(A)}.', 'M', '₹{}')
many(24, f)
def f():
    k = R.choice([2, 3]); t = R.choice([4, 5, 6, 8, 10]); m_ = R.choice([4, 8] if k == 2 else [9, 27]); e_ = round(math.log(m_, k))
    add(QA, 'Simple and compound interest', f'A sum at compound interest becomes {k} times itself in {t} years. In how many years will it become {m_} times itself?', t * e_, [t * m_ // k, t * e_ + t, t + e_, t * m_], f'{m_} = {k}^{e_}, so it takes {e_} periods of {t} years = {t * e_} years.', 'M', '{} years')
many(14, f)
# ---------------------------------------------------------------- ratio, average, ages
def f():
    a, b, c = R.choice([(2, 3, 4), (3, 4, 5), (1, 2, 3), (2, 5, 8), (3, 5, 7), (4, 5, 6)]); u = R.choice([150, 200, 250, 340, 420, 560]); T = (a + b + c) * u; p = nm(3)
    add(QA, 'Ratio, proportion and partnership', f'₹{n(T)} is divided among {p[0]}, {p[1]} and {p[2]} in the ratio {a} : {b} : {c}. How much more does {p[2]} get than {p[0]}?', (c - a) * u, [b * u, c * u, (c - b) * u, (c - a) * u + 100], f'One part = {n(T)} ÷ {a + b + c} = ₹{u}. The difference is {c} − {a} = {c - a} parts = ₹{n((c - a) * u)}.', 'E', '₹{}')
many(26, f)
def f():
    p = nm(2); x, y = R.choice([(20000, 30000), (45000, 30000), (24000, 36000), (50000, 40000), (16000, 24000)]); t = R.choice([3, 4, 6, 8]); sx, sy = x * 12, y * (12 - t); g = math.gcd(sx, sy); u = R.choice([800, 1200, 1500, 2100]); T = (sx + sy) // g * u
    add(QA, 'Ratio, proportion and partnership', f'{p[0]} starts a business with ₹{n(x)}. {p[1]} joins {t} months later with ₹{n(y)}. The profit at the end of the year is ₹{n(T)}. What is {p[1]}\'s share?', sy // g * u, [sx // g * u, F(T, 2), F(T * y, x + y), sy // g * u + 600], f'Ratio = {n(x)} × 12 : {n(y)} × {12 - t} = {sx // g} : {sy // g}. Share = {sy // g}/{(sx + sy) // g} of ₹{n(T)} = ₹{n(sy // g * u)}.', 'M', '₹{}')
many(26, f)
def f():
    a, b, c, d = R.choice([(2, 3, 4, 5), (3, 4, 6, 7), (5, 6, 3, 4), (4, 5, 2, 3), (3, 5, 10, 13)]); x, y, z = a * c, b * c, b * d; g = math.gcd(math.gcd(x, y), z)
    add(QA, 'Ratio, proportion and partnership', f'If A : B = {a} : {b} and B : C = {c} : {d}, what is A : B : C?', f'{x // g} : {y // g} : {z // g}', [f'{a} : {b} : {d}', f'{x // g} : {z // g} : {y // g}', f'{a} : {c} : {d}', f'{y // g} : {x // g} : {z // g}'], f'Make B equal in both: A : B = {a * c} : {b * c} and B : C = {b * c} : {b * d}. So A : B : C = {x // g} : {y // g} : {z // g}.', 'E')
many(10, f)
def f():
    N = R.choice([8, 10, 12, 15, 20, 25]); inc = R.choice([1, 1.5, 2, 2.5, 3]); inc = F(inc); old = R.choice([45, 48, 52, 55, 60, 65]); new = old + N * inc
    add(QA, 'Average and ages', f'The average weight of {N} persons rises by {n(inc)} kg when a new person replaces one who weighs {old} kg. What is the weight of the new person?', new, [old + inc, new - 5, new + 5, new + N], f'The total rises by {N} × {n(inc)} = {n(N * inc)} kg. New person = {old} + {n(N * inc)} = {n(new)} kg.', 'E', '{} kg')
many(26, f)
def f():
    N = R.choice([10, 11, 12, 15, 16, 20]); avg = R.randint(32, 48); inc = R.choice([1, 2, 3]); last = avg + inc * N + inc; 
    add(QA, 'Average and ages', f'A batter has an average of {avg} runs in {N} innings. How many runs must be scored in the next innings to raise the average to {avg + inc}?', avg + inc * (N + 1), [avg + inc * N, avg + inc, avg + inc * (N + 2), avg + 10], f'New total = {avg + inc} × {N + 1} = {(avg + inc) * (N + 1)}; old total = {avg * N}. Runs needed = {avg + inc * (N + 1)}.', 'M')
many(24, f)
def f():
    p = nm(2); k = R.choice([2, 3, 4]); y = R.choice([5, 6, 8, 10, 12]); k2 = k - 1 if k > 2 else None
    s = R.randint(6, 16); fa = k * s; r = F(fa + y, s + y)
    add(QA, 'Average and ages', f'{p[0]} is {k} times as old as {p[1]}. The sum of their ages after {y} years will be {fa + s + 2 * y} years. How old is {p[1]} now?', s, [s + 2, s + 4, fa, s - 2], f'Present sum = {fa + s + 2 * y} − {2 * y} = {fa + s}. {p[1]} is 1 part out of {k + 1}: {fa + s} ÷ {k + 1} = {s} years.', 'M', '{} years')
many(26, f)
def f():
    a = R.choice([5, 7, 9, 11]); st = R.randint(11, 60); kind = R.choice(['even', 'odd']); st += (st % 2 == (kind == 'even')); m_ = st + (a - 1)
    add(QA, 'Average and ages', f'The average of {a} consecutive {kind} numbers is {m_}. What is the largest of them?', st + 2 * (a - 1), [m_ + a, st, m_ + 2 * a, st + 2 * a], f'The middle number is {m_}. The largest is {(a - 1) // 2} steps of 2 above it: {st + 2 * (a - 1)}.', 'E')
many(16, f)
# ---------------------------------------------------------------- work, pipes, speed, boats
def f():
    p = nm(2); a, b = R.choice([(12, 24), (10, 15), (20, 30), (12, 18), (15, 30), (24, 40), (18, 36), (21, 28), (30, 45), (36, 45)]); t = F(a * b, a + b); d = R.choice([2, 3, 4])
    k = R.randrange(2)
    if k == 0: add(QA, 'Time and work', f'{p[0]} can finish a job in {a} days and {p[1]} in {b} days. In how many days will they finish it together?', t, [F(a + b, 2), t + 2, t - 1, t + 4], f'One day\'s work = 1/{a} + 1/{b} = {n(1 / t) if (1/t).denominator == 1 else f"{(1 / t).numerator}/{(1 / t).denominator}"}. Time = {n(t)} days.', 'E', '{} days')
    elif d < t:
        rem = (1 - d / t) * b
        add(QA, 'Time and work', f'{p[0]} and {p[1]} can do a piece of work in {a} and {b} days. They work together for {d} days and then {p[0]} leaves. In how many more days will {p[1]} finish the work?', rem, [rem + 2, rem - 2, b - d, rem + 4], f'In {d} days they finish {d} × (1/{a} + 1/{b}) = {(d / t).numerator}/{(d / t).denominator}. The rest takes {p[1]} {n(rem)} days.', 'M', '{} days')
many(60, f)
def f():
    m1, d1, h1 = R.choice([(12, 20, 8), (15, 24, 6), (18, 16, 7), (20, 18, 8), (24, 15, 9), (16, 30, 6)]); m2 = R.choice([10, 12, 16, 20, 24, 30, 36]); h2 = R.choice([6, 8, 9]); v = F(m1 * d1 * h1, m2 * h2)
    if v.denominator != 1 or m1 == m2: return
    add(QA, 'Time and work', f'{m1} workers can build a wall in {d1} days working {h1} hours a day. In how many days will {m2} workers build it working {h2} hours a day?', v, [F(m1 * d1, m2), v + 3, v - 2, v + 6], f'Total work = {m1} × {d1} × {h1} = {n(m1 * d1 * h1)} worker-hours. Days = {n(m1 * d1 * h1)} ÷ ({m2} × {h2}) = {n(v)}.', 'M', '{} days')
many(60, f)
def f():
    a, b, c = R.choice([(12, 15, 20), (10, 12, 15), (20, 24, 30), (6, 8, 12), (18, 24, 36), (8, 12, 24)]); v = 1 / (F(1, a) + F(1, b) - F(1, c))
    add(QA, 'Pipes and cisterns', f'Two pipes can fill a tank in {a} and {b} hours. A third pipe empties it in {c} hours. If all three are opened together, how long will the empty tank take to fill?', v, [1 / (F(1, a) + F(1, b)), v + 2, v - 1, v + 4], f'In one hour the tank fills by 1/{a} + 1/{b} − 1/{c} = {(1 / v).numerator}/{(1 / v).denominator}. Time = {n(v)} hours.', 'M', '{} hours')
many(10, f)
def f():
    L = R.choice([120, 150, 180, 200, 240, 270, 300]); s = R.choice([36, 54, 72, 90, 108]); P = R.choice([0, 130, 180, 240, 300, 360]); v = F(L + P) / (F(s) * 5 / 18)
    if v.denominator not in (1, 2): return
    what = f'a platform {P} m long' if P else R.choice(['a signal pole', 'a man standing on the platform'])
    add(QA, 'Time, speed and distance', f'A train {L} m long runs at {s} km/h. How long will it take to cross {what}?', v, [v + 4, v + 6, v - 2, F(L + P, s)], f'Speed = {s} × 5/18 = {n(F(s) * 5 / 18)} m/s. Distance = {L + P} m. Time = {n(v)} seconds.', 'E', '{} seconds')
many(60, f)
def f():
    a, b = R.choice([(40, 60), (30, 45), (60, 90), (20, 30), (48, 72), (36, 45), (50, 75), (24, 40)]); v = F(2 * a * b, a + b)
    add(QA, 'Time, speed and distance', f'{nm()[0]} drives to office at {a} km/h and returns by the same road at {b} km/h. What is the average speed for the whole trip?', v, [F(a + b, 2), v + 3, v - 4, v + 6], f'For equal distances, average speed = 2 × {a} × {b} ÷ ({a} + {b}) = {n(v)} km/h.', 'E', '{} km/h')
many(12, f)
def f():
    a, b = R.choice([(4, 5), (5, 6), (12, 15), (30, 40), (40, 50), (10, 12), (20, 25)]); l, e_ = R.choice([(10, 5), (6, 6), (15, 9), (12, 8), (5, 10)]); d = F(a * b * (l + e_), (b - a) * 60)
    add(QA, 'Time, speed and distance', f'Going at {a} km/h, a person reaches {l} minutes late. At {b} km/h the same person reaches {e_} minutes early. How far is the place?', d, [d + 2, d - 1, d + 5, d * 2], f'The difference in time is {l + e_} minutes. d/{a} − d/{b} = {l + e_}/60, so d = {n(d)} km.', 'M', '{} km')
many(26, f)
def f():
    a, b = R.choice([(140, 160), (120, 180), (150, 250), (200, 220), (110, 130)]); s1, s2 = R.choice([(42, 30), (60, 48), (50, 40), (64, 44), (72, 36)]); v = F(a + b) / (F(s1 + s2) * 5 / 18)
    if v.denominator > 2: return
    add(QA, 'Time, speed and distance', f'Two trains {a} m and {b} m long run towards each other on parallel tracks at {s1} km/h and {s2} km/h. In how many seconds will they cross each other?', v, [F(a + b) / (F(s1 - s2) * 5 / 18), v + 3, v + 6, v - 2], f'Relative speed = {s1 + s2} km/h = {n(F(s1 + s2) * 5 / 18)} m/s. Time = {a + b} ÷ {n(F(s1 + s2) * 5 / 18)} = {n(v)} seconds.', 'M', '{} seconds')
many(26, f)
def f():
    b, c = R.choice([(10, 2), (12, 3), (15, 5), (9, 3), (8, 2), (18, 6), (14, 4), (20, 5)]); t = R.choice([2, 3, 4]); k = R.randrange(2)
    if k: add(QA, 'Boats and streams', f'A boat goes {(b + c) * t} km downstream in {t} hours and {(b - c) * t} km upstream in the same time. What is the speed of the stream?', c, [b, c + 1, c + 2, 2 * c], f'Downstream = {b + c} km/h, upstream = {b - c} km/h. Stream = ({b + c} − {b - c}) ÷ 2 = {c} km/h.', 'E', '{} km/h')
    else:
        D = (b * b - c * c) * R.choice([1, 2]); T = F(D, b + c) + F(D, b - c)
        add(QA, 'Boats and streams', f'A boat moves at {b} km/h in still water and the stream flows at {c} km/h. How long will it take to go {D} km downstream and come back?', T, [F(2 * D, b), T + 2, T - 1, T + 3], f'Downstream {D}/{b + c} = {n(F(D, b + c))} h and upstream {D}/{b - c} = {n(F(D, b - c))} h. Total = {n(T)} hours.', 'M', '{} hours')
many(30, f)
def f():
    a, b, m_ = R.choice([(20, 35, 26), (40, 60, 48), (30, 50, 45), (24, 40, 30), (60, 90, 72), (18, 30, 23), (45, 70, 55)]); x, y = b - m_, m_ - a; g = math.gcd(x, y); it = R.choice(['rice', 'tea', 'pulses', 'wheat'])
    add(QA, 'Mixture and alligation', f'In what ratio should {it} costing ₹{a} a kg be mixed with {it} costing ₹{b} a kg so that the mixture costs ₹{m_} a kg?', f'{x // g} : {y // g}', [f'{y // g} : {x // g}', f'{a // math.gcd(a, b)} : {b // math.gcd(a, b)}', f'{x // g + 1} : {y // g}', f'{x // g} : {y // g + 2}'], f'Cheaper : dearer = ({b} − {m_}) : ({m_} − {a}) = {x} : {y} = {x // g} : {y // g}.', 'M')
many(20, f)
def f():
    V = R.choice([40, 50, 60, 80, 100]); q = R.choice([4, 5, 8, 10, 20]); 
    if V % q: return
    v = V * F(V - q, V) ** 2
    add(QA, 'Mixture and alligation', f'A can holds {V} litres of milk. {q} litres are taken out and replaced with water, and this is done once more. How much milk is left?', v, [V - 2 * q, V - q, v + 2, v - 1], f'Milk left = {V} × (1 − {q}/{V})² = {n(v)} litres.', 'M', '{} litres')
many(26, f)
# ---------------------------------------------------------------- algebra, geometry, mensuration, trigonometry
def f():
    k = R.randint(3, 9); t = R.randrange(3)
    if t == 0: add(QA, 'Algebra', f'If x + 1/x = {k}, what is the value of x² + 1/x²?', k * k - 2, [k * k + 2, k * k, k * k - 4, 2 * k], f'Square both sides: x² + 1/x² = {k}² − 2 = {k * k - 2}.', 'E')
    elif t == 1: add(QA, 'Algebra', f'If x + 1/x = {k}, find x³ + 1/x³.', k ** 3 - 3 * k, [k ** 3 + 3 * k, k ** 3, k ** 3 - k, k ** 3 - 3], f'x³ + 1/x³ = {k}³ − 3 × {k} = {k ** 3 - 3 * k}.', 'M')
    else: add(QA, 'Algebra', f'If x − 1/x = {k}, what is x² + 1/x²?', k * k + 2, [k * k - 2, k * k, k * k + 4, 2 * k + 2], f'Square both sides: x² + 1/x² = {k}² + 2 = {k * k + 2}.', 'E')
many(40, f)
def f():
    a, b = R.randint(4, 15), R.randint(2, 11); s, p = a + b, a * b; t = R.randrange(3)
    if t == 0: add(QA, 'Algebra', f'If a + b = {s} and ab = {p}, find a² + b².', a * a + b * b, [s * s, s * s + 2 * p, s * s - p, a * a + b * b + 6], f'a² + b² = (a + b)² − 2ab = {s * s} − {2 * p} = {a * a + b * b}.', 'E')
    elif t == 1: add(QA, 'Algebra', f'If a + b = {s} and ab = {p}, what is the value of a³ + b³?', a ** 3 + b ** 3, [s ** 3, s ** 3 - p * s, a ** 3 + b ** 3 + 27, a ** 3 + b ** 3 - 18], f'a³ + b³ = (a + b)³ − 3ab(a + b) = {s ** 3} − {3 * p * s} = {a ** 3 + b ** 3}.', 'M')
    elif a != b: add(QA, 'Algebra', f'If a + b = {s} and ab = {p}, what is (a − b)²?', (a - b) ** 2, [s * s - 2 * p, abs(a - b), (a - b) ** 2 + 4, (a - b) ** 2 + 9], f'(a − b)² = (a + b)² − 4ab = {s * s} − {4 * p} = {(a - b) ** 2}.', 'M')
many(50, f)
def f():
    x, y = R.randint(2, 12), R.randint(1, 9); a, b, c, d = R.randint(2, 5), R.randint(1, 4), R.randint(1, 4), R.randint(2, 5)
    if a * d == b * c: return
    add(QA, 'Algebra', f'If {a}x + {b}y = {a * x + b * y} and {c}x + {d}y = {c * x + d * y}, what is x + y?', x + y, [x + y + 1, x + y + 2, x + y - 1, abs(x - y) + 3], f'Solving the two equations gives x = {x} and y = {y}, so x + y = {x + y}.'.replace('1x', 'x').replace('1y', 'y') if False else f'Solving the two equations gives x = {x} and y = {y}, so x + y = {x + y}.', 'M')
many(20, f)
def f():
    t = R.randrange(7)
    if t == 0:
        a = R.randint(35, 85); b = R.randint(30, 80)
        if a + b >= 175: return
        add(QA, 'Geometry', f'Two angles of a triangle are {a}° and {b}°. What is the exterior angle at the third vertex?', a + b, [180 - a - b, 180 - a, 180 - b, a + b + 10], f'An exterior angle equals the sum of the two opposite interior angles: {a}° + {b}° = {a + b}°.', 'E', '{}°')
    elif t == 1:
        r, h, c = R.choice([(5, 3, 8), (13, 5, 24), (10, 6, 16), (17, 8, 30), (25, 7, 48), (15, 9, 24), (25, 15, 40)])
        add(QA, 'Geometry', f'A chord of a circle of radius {r} cm is {h} cm from the centre. What is the length of the chord?', c, [c // 2, c + 2, 2 * r, c + 4], f'Half chord = √({r}² − {h}²) = {c // 2} cm. Chord = {c} cm.', 'E', '{} cm')
    elif t == 2:
        N = R.choice([5, 6, 8, 9, 10, 12, 15, 18, 20, 24]); i = F(180 * (N - 2), N)
        add(QA, 'Geometry', f'Each interior angle of a regular polygon is {n(i)}°. How many sides does it have?', N, [N + 1, N + 2, N - 1, N + 3], f'Exterior angle = 180° − {n(i)}° = {n(180 - i)}°. Sides = 360 ÷ {n(180 - i)} = {N}.', 'M')
    elif t == 3:
        a, b = R.choice([(3, 4), (2, 3), (4, 5), (5, 7), (3, 5), (4, 7)]); u = R.choice([1, 4, 9, 2, 3])
        add(QA, 'Geometry', f'The sides of two similar triangles are in the ratio {a} : {b}. If the area of the smaller one is {a * a * u} cm², what is the area of the larger one?', b * b * u, [a * b * u, b * b * u + 10, b * u, a * a * u * 2], f'Areas are in the ratio of the squares of the sides, {a * a} : {b * b}. Larger area = {b * b * u} cm².', 'M', '{} cm²')
    elif t == 4:
        r, d, l = R.choice([(5, 13, 12), (8, 17, 15), (7, 25, 24), (6, 10, 8), (9, 15, 12), (9, 41, 40), (12, 20, 16)])
        add(QA, 'Geometry', f'A tangent is drawn to a circle of radius {r} cm from a point {d} cm from the centre. What is the length of the tangent?', l, [d - r, l + 1, l + 3, d + r], f'Tangent = √({d}² − {r}²) = {l} cm.', 'E', '{} cm')
    elif t == 5:
        a = R.choice([40, 50, 56, 64, 70, 76, 84, 96, 100, 110]); add(QA, 'Geometry', f'O is the centre of a circle. An arc makes an angle of {a}° at O. What angle does the same arc make at a point on the remaining part of the circle?', F(a, 2), [a, 180 - a, 90 - F(a, 2), F(a, 2) + 10], f'The angle at the centre is twice the angle at the circle: {a}° ÷ 2 = {a // 2}°.', 'E', '{}°')
    else:
        a = R.choice([62, 68, 75, 82, 95, 104, 110, 118]); add(QA, 'Geometry', f'ABCD is a cyclic quadrilateral in which angle A = {a}°. What is angle C?', 180 - a, [a, 90, 360 - 2 * a, 180 - a + 10], f'Opposite angles of a cyclic quadrilateral add up to 180°. Angle C = 180° − {a}° = {180 - a}°.', 'E', '{}°')
many(110, f)
def f():
    t = R.randrange(8)
    if t == 0:
        r = R.choice([7, 14, 21, 3.5, 10.5]); r = F(r); h = R.choice([5, 8, 10, 12, 15, 20]); v = F(22, 7) * r * r * h
        add(QA, 'Mensuration', f'Find the volume of a cylinder of radius {n(r)} cm and height {h} cm. (Use π = 22/7)', v, [2 * F(22, 7) * r * h, v / 3, v + 110, v - 77], f'Volume = 22/7 × {n(r)}² × {h} = {n(v)} cm³.', 'E', '{} cm³')
    elif t == 1:
        l, b = R.choice([(40, 30), (60, 45), (50, 40), (36, 24), (80, 60), (25, 15)]); w = R.choice([2, 2.5, 3, 4]); w = F(w); v = (l + 2 * w) * (b + 2 * w) - l * b
        add(QA, 'Mensuration', f'A garden is {l} m by {b} m. A path {n(w)} m wide runs all around it on the outside. What is the area of the path?', v, [2 * w * (l + b), (l + w) * (b + w) - l * b, v + 20, v - 24], f'Area = ({l} + {n(2 * w)})({b} + {n(2 * w)}) − {l} × {b} = {n(v)} m².', 'M', '{} m²')
    elif t == 2:
        a, b, c = R.choice([(3, 4, 5), (6, 8, 10), (1, 6, 8)]); s = round((a ** 3 + b ** 3 + c ** 3) ** (1 / 3))
        if s ** 3 != a ** 3 + b ** 3 + c ** 3: return
        add(QA, 'Mensuration', f'Three metal cubes with edges {a} cm, {b} cm and {c} cm are melted into one cube. What is the edge of the new cube?', s, [a + b + c, s + 1, s + 3, s - 1], f'Volume = {a ** 3} + {b ** 3} + {c ** 3} = {s ** 3} cm³. Edge = {s} cm.', 'M', '{} cm')
    elif t == 3:
        r = R.choice([7, 14, 21, 28, 35, 42]); N = R.choice([100, 200, 250, 500, 1000]); v = F(2 * 22 * r * N, 7 * 100)
        add(QA, 'Mensuration', f'A wheel has a radius of {r} cm. How far does it travel in {N} full turns? (Use π = 22/7)', v, [v / 2, v + 44, v * 2, v + 110], f'Circumference = 2 × 22/7 × {r} = {n(F(44 * r, 7))} cm. Distance = {N} × {n(F(44 * r, 7))} cm = {n(v)} m.', 'M', '{} m')
    elif t == 4:
        l, b, h = R.choice([(12, 8, 6), (10, 9, 5), (15, 10, 8), (20, 12, 9), (8, 6, 5), (14, 9, 7), (18, 10, 6)]); v = 2 * (l * b + b * h + h * l)
        add(QA, 'Mensuration', f'What is the total surface area of a cuboid {l} cm long, {b} cm wide and {h} cm high?', v, [l * b * h, v // 2, 2 * h * (l + b), v + 40], f'Surface area = 2(lb + bh + hl) = 2({l * b} + {b * h} + {h * l}) = {v} cm².', 'E', '{} cm²')
    elif t == 5:
        a, b, c, h = R.choice([(6, 8, 10, 24), (9, 12, 15, 54), (10, 24, 26, 120), (13, 14, 15, 84), (8, 15, 17, 60), (20, 21, 29, 210)])
        add(QA, 'Mensuration', f'The sides of a triangle are {a} cm, {b} cm and {c} cm. What is its area?', h, [F(a * b * c, 10), h + 12, h * 2, a + b + c], f'Use Heron\'s formula with s = {n(F(a + b + c, 2))}: area = {h} cm².', 'M', '{} cm²')
    elif t == 6:
        p = R.choice([10, 20, 25, 30, 40, 50]); q = R.choice([10, 20, 30]); v = F((100 + p) * (100 - q), 100) - 100
        if v == 0: return
        add(QA, 'Mensuration', f'The length of a rectangle is increased by {p}% and its width is reduced by {q}%. What is the change in its area?', f'{n(abs(v))}% {"increase" if v > 0 else "decrease"}', [f'{abs(p - q) or 5}% {"decrease" if v > 0 else "increase"}', f'{n(abs(v) + 6)}% increase', f'{n(abs(v) + 3)}% decrease', 'No change'], f'New area = {100 + p}/100 × {100 - q}/100 = {n(100 + v)}% of the old area.', 'M')
    else:
        r, h, l = R.choice([(7, 24, 25), (21, 28, 35), (5, 12, 13), (14, 48, 50)]); v = F(22, 7) * r * l
        if v.denominator != 1: return
        add(QA, 'Mensuration', f'The radius of a cone is {r} cm and its height is {h} cm. What is its curved surface area? (Use π = 22/7)', v, [F(22, 7) * r * h, F(22, 7) * r * (l + r), v + 66, F(22, 21) * r * r * h], f'Slant height = √({r}² + {h}²) = {l} cm. Curved surface = 22/7 × {r} × {l} = {n(v)} cm².', 'M', '{} cm²')
many(130, f)
def f():
    a, b, c = R.choice([(3, 4, 5), (5, 12, 13), (8, 15, 17), (7, 24, 25), (20, 21, 29), (4, 3, 5), (12, 5, 13), (15, 8, 17)]); t = R.randrange(4); fr = lambda x: f'{F(x).numerator}/{F(x).denominator}' if F(x).denominator != 1 else str(F(x).numerator)
    if t == 0: r, q, m_ = F(a + b, c), f'If tan θ = {a}/{b} and θ is acute, what is the value of sin θ + cos θ?', f'The hypotenuse is {c}, so sin θ = {a}/{c} and cos θ = {b}/{c}. The sum is {a + b}/{c}.'
    elif t == 1: r, q, m_ = F(c + a, b), f'If sin θ = {a}/{c} and θ is acute, find sec θ + tan θ.', f'cos θ = {b}/{c}. sec θ + tan θ = {c}/{b} + {a}/{b} = {fr(F(c + a, b))}.'
    elif t == 2: r, q, m_ = F(2 * a * b, c * c), f'If cos θ = {b}/{c} and θ is acute, what is 2 sin θ cos θ?', f'sin θ = {a}/{c}. 2 × {a}/{c} × {b}/{c} = {fr(F(2 * a * b, c * c))}.'
    else:
        x, y = R.randint(2, 6), R.randint(1, 5); r = F(x * a + y * b, abs(x * a - y * b)) if x * a > y * b else None
        if r is None: return
        q, m_ = f'If tan θ = {a}/{b}, what is ({x} sin θ + {y} cos θ) ÷ ({x} sin θ − {y} cos θ)?', f'Divide by cos θ: ({x} × {a}/{b} + {y}) ÷ ({x} × {a}/{b} − {y}) = {fr(r)}.'
    add(QA, 'Trigonometry', q, fr(r), [fr(r + F(1, c)), fr(1 / r) if r != 1 else '2', fr(F(a, b) + 2), fr(F(b + 1, c))], m_, 'M')
many(70, f)
VAL = {'sin 30°': F(1, 2), 'cos 60°': F(1, 2), 'tan 45°': F(1), 'sin² 60°': F(3, 4), 'cos² 30°': F(3, 4), 'tan² 60°': F(3), 'tan² 30°': F(1, 3), 'sin² 45°': F(1, 2), 'sec² 45°': F(2), 'sin 90°': F(1), 'cot² 30°': F(3), 'cosec 30°': F(2)}
def f():
    (a, b, c) = R.sample(list(VAL), 3); x, y = R.randint(2, 6), R.randint(2, 5); v = x * VAL[a] + y * VAL[b] - VAL[c]
    if v <= 0: return
    add(QA, 'Trigonometry', f'Find the value of {x} {a} + {y} {b} − {c}.', v, [v + 1, v + F(1, 2), v - F(1, 4) if v > 1 else v + 2, v + 2], f'{a} = {n(VAL[a])}, {b} = {n(VAL[b])} and {c} = {n(VAL[c])}. The value is {n(v)}.', 'E')
many(34, f)
def f():
    h = R.choice([30, 45, 60, 75, 90, 120, 24, 36]); t = R.randrange(3)
    if t == 0: add(QA, 'Heights and distances', f'The angle of elevation of the top of a tower from a point {h} m away from its foot is 45°. What is the height of the tower?', f'{h} m', [f'{h}√3 m', f'{h // 3}√3 m', f'{h // 2} m', f'{2 * h} m'], f'tan 45° = height ÷ {h} = 1, so the height is {h} m.', 'E')
    elif t == 1: add(QA, 'Heights and distances', f'From a point on the ground, the angle of elevation of the top of a {h} m high building is 30°. How far is the point from the building?', f'{h}√3 m', [f'{h} m', f'{h // 3}√3 m', f'{2 * h} m', f'{h // 2}√3 m' if h // 2 != h // 3 else f'{h + 5} m'], f'tan 30° = {h} ÷ distance, so distance = {h}√3 m.', 'M')
    else: add(QA, 'Heights and distances', f'A ladder leans against a wall and makes an angle of 60° with the ground. Its foot is {h // 3} m from the wall. What is the length of the ladder?', f'{2 * (h // 3)} m', [f'{h // 3}√3 m', f'{h // 3 + 5} m', f'{h} m', f'{h // 3} m'], f'cos 60° = {h // 3} ÷ length = 1/2, so the length is {2 * (h // 3)} m.', 'E')
many(30, f)
def f():
    t = R.randrange(3)
    if t == 0:
        L = sorted(R.sample(range(12, 70), R.choice([7, 9]))); m_ = L[len(L) // 2]; s = L[:]; R.shuffle(s)
        add(QA, 'Statistics', f'What is the median of {", ".join(map(str, s))}?', m_, [L[len(L) // 2 - 1], L[len(L) // 2 + 1], s[len(s) // 2], L[-1]], f'In order: {", ".join(map(str, L))}. The middle value is {m_}.', 'E')
    elif t == 1:
        me, md = R.randint(24, 40), R.randint(24, 40); mo = 3 * md - 2 * me
        if mo < 5 or me == md: return
        add(QA, 'Statistics', f'The mean of a set of data is {me} and its median is {md}. Using the empirical relation, what is the mode?', mo, [3 * me - 2 * md, me + md, mo + 2, mo + 5], f'Mode = 3 × median − 2 × mean = {3 * md} − {2 * me} = {mo}.', 'M')
    else:
        L = [R.randint(4, 30) for _ in range(6)]; add(QA, 'Statistics', f'What is the range of the data {", ".join(map(str, L))}?', max(L) - min(L), [max(L), min(L), max(L) - min(L) + 2, max(L) + min(L)], f'Range = largest − smallest = {max(L)} − {min(L)} = {max(L) - min(L)}.', 'E')
many(30, f)
def f():
    t = R.randrange(4)
    if t == 0:
        r, b, g = R.randint(3, 6), R.randint(2, 6), R.randint(2, 5); T = r + b + g; v = F(r, T)
        q, m_ = f'A bag has {r} red, {b} blue and {g} green balls. One ball is picked at random. What is the probability that it is red?', f'Favourable outcomes = {r} out of {T}, so the probability is {v}.'
    elif t == 1:
        s = R.randint(3, 11); c = 6 - abs(7 - s); v = F(c, 36); q, m_ = f'Two dice are thrown together. What is the probability that the sum is {s}?', f'{c} of the 36 outcomes give {s}, so the probability is {v}.'
    elif t == 2:
        r, b = R.randint(3, 7), R.randint(3, 7); v = F(r * (r - 1), (r + b) * (r + b - 1)); q, m_ = f'A box has {r} white and {b} black balls. Two balls are drawn one after the other without putting the first back. What is the probability that both are white?', f'{r}/{r + b} × {r - 1}/{r + b - 1} = {v}.'
    else:
        k, v, w = R.choice([('a king', F(1, 13), ''), ('a red card', F(1, 2), ''), ('a face card', F(3, 13), ''), ('a spade', F(1, 4), ''), ('a black queen', F(1, 26), '')]); q, m_ = f'One card is drawn from a pack of 52 cards. What is the probability of getting {k}?', f'Favourable cards = {v * 52}. Probability = {v * 52}/52 = {v}.'
    if v == 1: return
    add(QA, 'Probability', q, str(v), [str(x) for x in (1 - v, v + F(1, 12), v / 2, v + F(1, 6))], m_, 'M')
many(60, f)
# ---------------------------------------------------------------- number series, quadratic comparison
def series():
    t = R.randrange(9)
    if t == 0: a, d, e_ = R.randint(3, 20), R.randint(3, 9), R.randint(2, 6); s = [a]; [s.append(s[-1] + d + i * e_) for i in range(6)]; w = f'the differences rise by {e_} each time'
    elif t == 1: a, k = R.randint(2, 6), R.choice([2, 3]); c = R.randint(1, 5); s = [a]; [s.append(s[-1] * k + c) for _ in range(5)]; w = f'each term is the previous term × {k} + {c}'
    elif t == 2: b = R.randint(3, 11); c = R.choice([-1, 1, 2, 3]); s = [(b + i) ** 2 + c for i in range(6)]; w = f'the terms are {b}² {"+" if c > 0 else "−"} {abs(c)}, {b + 1}² {"+" if c > 0 else "−"} {abs(c)} and so on'
    elif t == 3: a = R.randint(2, 6); s = [a]; [s.append(s[-1] * (i + 2)) for i in range(5)]; w = 'the terms are multiplied by 2, 3, 4, 5, 6'
    elif t == 4: a, b = R.randint(2, 9), R.randint(3, 12); s = [a, b]; [s.append(s[-1] + s[-2]) for _ in range(5)]; w = 'each term is the sum of the two terms before it'
    elif t == 5: b = R.randint(1, 5); c = R.choice([-1, 0, 1]); s = [(b + i) ** 3 + c for i in range(6)]; w = 'the terms are consecutive cubes' + (f' {"plus" if c > 0 else "minus"} 1' if c else '')
    elif t == 6: a = R.randint(300, 700); s = [a]; p = R.randint(2, 5); [s.append(s[-1] - (p + i) ** 2) for i in range(6)]; w = f'the squares {p}², {p + 1}², {p + 2}² and so on are subtracted'
    elif t == 7: a = R.randint(3, 15); d1, d2 = R.randint(3, 8), R.randint(2, 6); s = [a]; [s.append(s[-1] + d1 if i % 2 == 0 else s[-1] * 2 - d2) for i in range(5)]; w = f'the steps alternate: + {d1}, then × 2 − {d2}'
    else: a = R.choice([48, 64, 96, 160]) ; s = [F(a)]; [s.append(s[-1] * F(i + 1, 2)) for i in range(5)]; w = 'the terms are multiplied by 0.5, 1, 1.5, 2, 2.5'
    return [F(x) for x in s], w
def f():
    s, w = series()
    if min(s) <= 0 or len(set(s)) < len(s) - 1: return
    j = R.choice([len(s) - 1] * 3 + [len(s) // 2]); show = [n(x) if i != j else '?' for i, x in enumerate(s)]; v = s[j]; sub = R.choice([QA, RS])
    add(sub, 'Number series' if sub == QA else 'Number and alphabet series', R.choice(['What should come in place of the question mark in the series? ', 'Find the missing number in the series: ', 'Which number will replace the question mark? ']) + ', '.join(show), v, [v + R.choice([2, 3, 4]), v - R.choice([1, 2, 5]), v + R.choice([6, 7, 10]), v - R.choice([8, 9])], f'Here {w}. So the missing number is {n(v)}.', 'M')
many(190, f)
def f():
    s, w = series()
    if min(s) <= 0 or any(x.denominator != 1 for x in s): return
    j = R.randint(2, len(s) - 2); bad = s[:]; bad[j] += R.choice([-3, -2, 2, 3, 4])
    if bad[j] <= 0 or bad[j] in s: return
    add(QA, 'Number series', f'One number in this series is wrong. Which one? {", ".join(n(x) for x in bad)}', n(bad[j]), [n(bad[i]) for i in range(len(bad)) if i != j][:4], f'Here {w}. The number {n(bad[j])} should be {n(s[j])}.', 'M')
many(50, f)
def f():
    a, b, c, d = [R.choice([-1, 1]) * R.randint(2, 12) for _ in range(4)]
    def eq(v, p, q):
        B, C = -(p + q), p * q; return f'{v}² ' + (f'{"+" if B > 0 else "−"} {abs(B)}{v} ' if B else '') + f'{"+" if C > 0 else "−"} {abs(C)} = 0'
    X, Y = (a, b), (c, d)
    if min(X) > max(Y): r = 'x > y'
    elif min(X) >= max(Y): r = 'x ≥ y'
    elif max(X) < min(Y): r = 'x < y'
    elif max(X) <= min(Y): r = 'x ≤ y'
    else: r = 'x = y or no relation can be found'
    O = ['x > y', 'x < y', 'x ≥ y', 'x ≤ y', 'x = y or no relation can be found']
    add(QA, 'Quadratic equations', f'Solve both equations and choose the correct relation. I. {eq("x", a, b)}   II. {eq("y", c, d)}'.replace(' 1x', ' x').replace(' 1y', ' y'), r, [o for o in O if o != r], f'x = {n(max(X))}, {n(min(X))} and y = {n(max(Y))}, {n(min(Y))}. Comparing all pairs gives: {r}.', 'M')
many(60, f)
# ================================================================ reasoning
def sh(w, k): return ''.join(chr((ord(c) - 65 + k) % 26 + 65) for c in w)
WORDS = 'TABLE CHAIR RIVER MANGO PAPER TRAIN BREAD CLOUD FIELD HOUSE LEMON MUSIC NIGHT OCEAN PLANT QUEEN ROBOT SUGAR TIGER VOICE WHEAT YOUNG ZEBRA BRIDGE CAMERA DOCTOR FLOWER GARDEN MARKET PENCIL SCHOOL WINDOW'.split()
def f():
    a, b = R.sample(WORDS, 2); t = R.randrange(5)
    if t == 0: k = R.choice([1, 2, 3, 4, -1, -2, -3]); g = lambda w: sh(w, k); w_ = f'every letter moves {abs(k)} place{"s" if abs(k) > 1 else ""} {"forward" if k > 0 else "back"}'; alt = [sh(b, k + 1), sh(b, -k), sh(b, k)[::-1], sh(b, k - 1)]
    elif t == 1: g = lambda w: ''.join(chr(155 - ord(c)) for c in w); w_ = 'every letter is replaced by its opposite letter (A–Z, B–Y, C–X)'; alt = [sh(g(b), 1), g(b)[::-1], sh(b, 1), sh(g(b), -1)]
    elif t == 2: g = lambda w: sh(w[::-1], 1); w_ = 'the word is reversed and every letter moves 1 place forward'; alt = [b[::-1], sh(b, 1), sh(b[::-1], -1), sh(b[::-1], 2)]
    elif t == 3: g = lambda w: ''.join(sh(c, i + 1) for i, c in enumerate(w)); w_ = 'the letters move 1, 2, 3 ... places forward in turn'; alt = [sh(b, 1), sh(b, 2), ''.join(sh(c, i) for i, c in enumerate(b)), ''.join(sh(c, i + 2) for i, c in enumerate(b))]
    else: g = lambda w: ''.join(sh(c, 1 if i % 2 == 0 else -1) for i, c in enumerate(w)); w_ = 'the letters move 1 forward and 1 back in turn'; alt = [''.join(sh(c, -1 if i % 2 == 0 else 1) for i, c in enumerate(b)), sh(b, 1), sh(b, -1), g(b)[::-1]]
    add(RS, 'Coding-decoding', f'In a certain code, {a} is written as {g(a)}. How will {b} be written in that code?', g(b), alt, f'In this code {w_}. So {b} becomes {g(b)}.', 'E' if t < 2 else 'M')
many(110, f)
def f():
    a, b = R.sample([w for w in WORDS if len(w) == 5], 2); s = lambda w: sum(ord(c) - 64 for c in w); t = R.randrange(2); k = R.choice([0, 3, 5, 10]) if t else 0
    add(RS, 'Coding-decoding', f'If {a} is coded as {s(a) + k}, how is {b} coded?', s(b) + k, [s(b), s(b) + k + 2, s(b) + k - 3, s(b) + 26], f'Add the positions of the letters in the alphabet{f" and then {k}" if k else ""}. {b} = {" + ".join(str(ord(c) - 64) for c in b)}{f" + {k}" if k else ""} = {s(b) + k}.', 'M')
many(24, f)
CW = {'sky': 'ka', 'is': 'mo', 'blue': 'ti', 'water': 'pe', 'clean': 'lu', 'very': 'sa', 'good': 'ni', 'trees': 'ro', 'give': 'du', 'fruits': 'fi', 'are': 'ne', 'sweet': 'jo', 'we': 'ba', 'need': 'ge', 'air': 'zu'}
def f():
    w = R.sample(list(CW), 5); codes = R.sample(['ka', 'mo', 'ti', 'pe', 'lu', 'sa', 'ni', 'ro', 'du', 'fi', 'ne', 'jo', 'ba', 'ge', 'zu'], 5); m_ = dict(zip(w, codes))
    s1, s2, s3 = [w[0], w[1], w[2]], [w[0], w[3], w[4]], [w[1], w[3], R.choice([w[0]])]
    def c(s): x = [m_[y] for y in s]; R.shuffle(x); return ' '.join(x)
    t = R.choice([w[2], w[4]]); st = f'In a code language, "{" ".join(s1)}" is "{c(s1)}", "{" ".join(s2)}" is "{c(s2)}" and "{" ".join(s3)}" is "{c(s3)}".'
    add(RS, 'Coding-decoding', f'{st} What is the code for "{t}"?', m_[t], [m_[x] for x in w if x != t], f'"{w[0]}" is common to all three, so it is "{m_[w[0]]}". Comparing pairs gives "{w[1]}" = "{m_[w[1]]}" and "{w[3]}" = "{m_[w[3]]}". The code left for "{t}" is "{m_[t]}".', 'M')
many(40, f)
def f():
    k = R.choice([2, 3, 4, 5]); a = R.randint(0, 25); s = [chr((a + i * k) % 26 + 65) for i in range(6)]; t = R.randrange(3)
    if t == 0: add(RS, 'Number and alphabet series', f'Which letter comes next? {", ".join(s[:5])}, ?', s[5], [sh(s[5], 1), sh(s[5], -1), sh(s[5], 2), sh(s[5], -2)], f'Each letter is {k} places after the one before it.', 'E')
    else:
        b, j = R.randint(0, 25), R.choice([-1, 1, 2, -2]); c, l = R.randint(0, 25), R.choice([1, 3, -1, 4]); g = lambda i: chr((a + i * k) % 26 + 65) + chr((b + i * j) % 26 + 65) + chr((c + i * l) % 26 + 65)
        z = g(4); add(RS, 'Number and alphabet series', f'Find the next group of letters: {", ".join(g(i) for i in range(4))}, ?', z, [sh(z[0], 1) + z[1:], z[0] + sh(z[1], 1) + z[2], z[:2] + sh(z[2], -1), sh(z[0], -1) + z[1] + sh(z[2], 1)], f'The first letters move by {k:+d}, the second by {j:+d} and the third by {l:+d}. The next group is {z}.', 'M')
many(56, f)
def f():
    t = R.randrange(5); g, w_ = [(lambda x: x * x + 1, 'the square of the first plus 1'), (lambda x: x ** 3, 'the cube of the first'), (lambda x: x * (x + 1), 'the first multiplied by the next number'), (lambda x: x * x - x, 'the square of the first minus the first'), (lambda x: 3 * x + 2, 'three times the first plus 2')][t]
    a, b = R.sample(range(4, 14), 2); v = g(b)
    add(RS, 'Analogy', f'Choose the number that completes the pair: {a} : {g(a)} :: {b} : ?', v, [v + 1, v - 2, v + b, v + 5], f'The second number is {w_}. For {b} it is {n(v)}.', 'E')
many(36, f)
def f():
    t = R.randrange(4)
    if t == 0: good = [str(x * x) for x in R.sample(range(5, 20), 4)]; bad = str(R.choice([50, 65, 82, 120, 150, 170, 200, 230])); w_ = 'The others are perfect squares.'
    elif t == 1: good = [str(x) for x in R.sample([11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71], 4)]; bad = str(R.choice([21, 27, 33, 39, 51, 57, 63, 69])); w_ = 'The others are prime numbers.'
    elif t == 2: good = [f'{x} – {x * x}' for x in R.sample(range(4, 15), 4)]; x = R.randint(4, 14); bad = f'{x} – {x * x + R.choice([-2, 2, 3])}'; w_ = 'In the others, the second number is the square of the first.'
    else:
        k = R.choice([2, 3]); good = []; 
        for i in R.sample(range(0, 18), 4): good.append(''.join(chr(65 + i + j * k) for j in range(3)))
        i = R.randint(0, 17); bad = ''.join(chr(65 + i + x) for x in (0, k, 2 * k + 1)); w_ = f'In the others, each letter is {k} places after the one before it.'
    if bad in good: return
    add(RS, 'Classification', f'Find the odd one out: {", ".join(R.sample(good + [bad], 5))}', bad, good, w_, 'E')
many(50, f)
def f():
    a, b, c, d = R.choice([(24, 6, 5, 8), (36, 9, 4, 7), (48, 8, 3, 10), (30, 5, 6, 9), (56, 7, 4, 12), (40, 8, 6, 11), (63, 9, 5, 6), (72, 12, 4, 15)]); s = ['÷', '×', '+', '−']; sy = R.sample(['P', 'Q', 'R', 'S'], 4); m_ = dict(zip(s, sy)); v = F(a, b) * c + d if R.random() < .5 else F(a, b) * c - d
    pl = v == F(a, b) * c + d; op = '+' if pl else '−'
    add(RS, 'Mathematical operations', f'If {sy[0]} means ÷, {sy[1]} means ×, {sy[2]} means + and {sy[3]} means −, what is the value of {a} {m_["÷"]} {b} {m_["×"]} {c} {m_[op]} {d}?', v, [v + 4, v - 3, v + 9, abs(F(a, b) * (c + d))], f'{a} ÷ {b} × {c} {op} {d} = {n(F(a, b))} × {c} {op} {d} = {n(v)}.', 'E')
many(30, f)
def f():
    rows = []; t = R.randrange(3)
    for _ in range(3):
        a, b = R.randint(3, 12), R.randint(2, 9); rows.append((a, b, [a * b, a * a + b, (a + b) * 2][t]))
    w_ = ['the first number × the second', 'the square of the first + the second', 'twice the sum of the first two'][t]; v = rows[2][2]
    add(RS, 'Missing number', f'Study the rows and find the missing number: ({rows[0][0]}, {rows[0][1]}, {rows[0][2]}); ({rows[1][0]}, {rows[1][1]}, {rows[1][2]}); ({rows[2][0]}, {rows[2][1]}, ?)', v, [v + 2, v - 3, v + 5, rows[2][0] + rows[2][1]], f'In each row the third number is {w_}. So the answer is {v}.', 'M')
many(26, f)
# blood relations: chains with known results
CH = [('{a} is the brother of {b}. {b} is the mother of {c}. How is {a} related to {c}?', 'Maternal uncle', ['Father', 'Grandfather', 'Paternal uncle', 'Cousin'], "A mother's brother is a maternal uncle."),
      ('{a} is the father of {b}. {b} is the sister of {c}. {c} is the husband of {d}. How is {a} related to {d}?', 'Father-in-law', ['Father', 'Uncle', 'Brother-in-law', 'Grandfather'], '{a} is also the father of {c}, who is the husband of {d}. So {a} is the father-in-law of {d}.'),
      ('{a} is the son of {b}. {b} is the daughter of {c}. {c} is the husband of {d}. How is {d} related to {a}?', 'Grandmother', ['Mother', 'Aunt', 'Sister', 'Mother-in-law'], '{d} is the mother of {b}, and {b} is the mother of {a}. So {d} is the grandmother.'),
      ('Pointing to a woman, {a} said, "She is the only daughter of my mother\'s father." How is the woman related to {a}?', 'Mother', ['Aunt', 'Sister', 'Grandmother', 'Cousin'], "The only daughter of the mother's father is the mother."),
      ('Pointing to a man, {a} said, "His mother is the only daughter of my mother." {a} is a woman. How is {a} related to the man?', 'Mother', ['Sister', 'Aunt', 'Grandmother', 'Daughter'], 'The only daughter of the mother of {a} is {a} herself. So {a} is the mother of the man.'),
      ('{a} is the sister of {b}. {b} is the son of {c}. {c} is the brother of {d}. {c} is a man. How is {d} related to {a}, if {d} is a man?', 'Uncle', ['Father', 'Brother', 'Cousin', 'Grandfather'], "{c} is the father of {a} and {b}. {d} is the father's brother, that is, an uncle."),
      ('{a} is the wife of {b}. {b} is the only son of {c}. {c} has a daughter {d}. How is {d} related to {a}?', 'Sister-in-law', ['Sister', 'Mother-in-law', 'Daughter', 'Cousin'], "{d} is the sister of {a}'s husband, so she is a sister-in-law."),
      ('{a} introduces a boy as the son of the only son of his grandfather. {a} is a man with no uncle on that side. How is the boy related to {a}?', 'Brother', ['Cousin', 'Son', 'Uncle', 'Nephew'], "The only son of {a}'s grandfather is {a}'s father. The boy is his father's son, so a brother."),
      ('{a} is the mother of {b}. {b} is the father of {c}. {c} is the brother of {d}, who is a girl. How is {d} related to {a}?', 'Granddaughter', ['Daughter', 'Niece', 'Sister', 'Daughter-in-law'], '{b} is the father of both {c} and {d}. So {d} is the granddaughter of {a}.'),
      ('{a} and {b} are brothers. {c} is the daughter of {b}. {d} is the wife of {a}. How is {d} related to {c}?', 'Aunt', ['Mother', 'Sister', 'Grandmother', 'Cousin'], "{d} is the wife of {c}'s uncle, so she is an aunt."),
      ('{a} is the only child of {b} and {c}. {c} is the daughter of {d}. {d} is a man. How is {d} related to {a}?', 'Maternal grandfather', ['Father', 'Paternal grandfather', 'Uncle', 'Father-in-law'], "{c} is the mother of {a}, and {d} is her father. So he is the maternal grandfather."),
      ('A lady in a photo is the sister of the father of {a}\'s son. {a} is a woman. How is the lady related to {a}\'s husband?', 'Sister', ['Wife', 'Mother', 'Daughter', 'Aunt'], "The father of {a}'s son is {a}'s husband. The lady is his sister.")]
def f():
    q, r, w, m_ = R.choice(CH); p = R.sample(['P', 'Q', 'R', 'S', 'T', 'M', 'N', 'K'] if R.random() < .6 and 'Pointing' not in q else NAMES, 4); d = dict(zip('abcd', p))
    if 'Pointing' in q or 'introduces' in q or 'photo' in q: d['a'] = R.choice(['Asha', 'Meena', 'Neha', 'Kavita', 'Rekha', 'Deepa'] if 'woman' in q or 'She' in q else ['Ravi', 'Arjun', 'Gopal', 'Imran', 'Manoj'])
    add(RS, 'Blood relations', q.format(**d), r, w, m_.format(**d), 'M')
many(60, f)
DIRS = ['North', 'East', 'South', 'West']; V = [(0, 1), (1, 0), (0, -1), (-1, 0)]
def f():
    h = R.randrange(4); x = y = 0; who = nm()[0]; st = []; h0 = h
    for i in range(R.choice([3, 3, 4])):
        if i: tr = R.choice(['left', 'right']); h = (h + (1 if tr == 'right' else -1)) % 4
        d = R.choice([2, 3, 4, 5, 6, 8, 9, 10, 12]); x += V[h][0] * d; y += V[h][1] * d; st.append(f'walks {d} km towards the {DIRS[h].lower()}' if not i else f'turns {tr} and walks {d} km')
    D = math.isqrt(x * x + y * y)
    if D * D != x * x + y * y or D == 0: return
    dr = ('North' if y > 0 else 'South' if y < 0 else '') + ('-' if x and y else '') + (('East' if x > 0 else 'West') if x else ''); dr = dr.replace('-E', '-e').replace('-W', '-w')
    s = f'{who} ' + ', then '.join(st) + '.'
    if R.random() < .5: add(RS, 'Direction sense', f'{s} How far is {who} from the starting point?', D, [abs(x) + abs(y), D + 1, D + 2, D + 4], f'The net movement is {abs(x)} km {"east" if x > 0 else "west"} and {abs(y)} km {"north" if y > 0 else "south"}. Distance = √({abs(x)}² + {abs(y)}²) = {D} km.', 'M', '{} km')
    else: add(RS, 'Direction sense', f'{s} In which direction is {who} now from the starting point?', dr, [z for z in ['North', 'South', 'East', 'West', 'North-east', 'North-west', 'South-east', 'South-west'] if z != dr][R.randint(0, 3):][:4], f'The net movement is {abs(x)} km {"east" if x > 0 else "west"} and {abs(y)} km {"north" if y > 0 else "south"}, so {who} is to the {dr.lower()}.', 'M')
many(420, f)
def f():
    p = nm(2); T = R.randint(30, 60); a = R.randint(7, T - 8); t = R.randrange(3); pl = R.choice(['a row of students', 'a class', 'a queue'])
    if t == 0: add(RS, 'Order and ranking', f'In a class of {T} students, {p[0]} ranks {a}th from the top. What is the rank from the bottom?'.replace('1th', '1st').replace('2th', '2nd').replace('3th', '3rd').replace('11st', '11th').replace('12nd', '12th').replace('13rd', '13th'), T - a + 1, [T - a, T - a + 2, T - a - 1, a + 1], f'Rank from the bottom = {T} − {a} + 1 = {T - a + 1}.', 'E')
    elif t == 1:
        b = R.randint(8, 25); a = R.randint(8, 25); g = R.randint(3, 9); add(RS, 'Order and ranking', f'In a row, {p[0]} is at position {a} from the left and {p[1]} is at position {b} from the right. There are {g} persons between them, and {p[0]} is to the left of {p[1]}. How many persons are in the row?', a + b + g, [a + b, a + b + g + 1, a + b + g - 1, a + b - g], f'Total = {a} + {g} + {b} = {a + b + g}.', 'M')
    else:
        a, b = R.randint(8, 20), R.randint(8, 20); c = a + R.randint(3, 8); add(RS, 'Order and ranking', f'In a row facing north, {p[0]} is at position {a} from the left and {p[1]} is at position {b} from the right. When they exchange places, {p[0]} is at position {c} from the left. How many persons are in the row?', c + b - 1, [a + b - 1, c + b, c + b + 1, a + c], f'After the exchange {p[0]} is at position {c} from the left and {b} from the right. Total = {c} + {b} − 1 = {c + b - 1}.', 'M')
many(60, f)
# syllogism by checking every possible arrangement of three sets
SETS = [('pens', 'books', 'bags'), ('dogs', 'cats', 'cows'), ('teachers', 'singers', 'dancers'), ('cars', 'buses', 'trains'), ('apples', 'mangoes', 'fruits'), ('chairs', 'tables', 'desks'), ('rivers', 'lakes', 'ponds'), ('doctors', 'writers', 'players'), ('phones', 'laptops', 'watches'), ('roses', 'lilies', 'flowers'), ('kings', 'queens', 'ministers'), ('boxes', 'jars', 'bottles')]
REG = [x for x in range(1, 8)]
MODELS = [m_ for k in range(1, 128) for m_ in [[r for i, r in enumerate(REG) if k >> i & 1]] if all(any(r >> s & 1 for r in m_) for s in range(3))]
def hold(st, m_):
    k, a, b = st; ab = any(r >> a & 1 and r >> b & 1 for r in m_); an = any(r >> a & 1 and not r >> b & 1 for r in m_)
    return {'A': not an, 'E': not ab, 'I': ab, 'O': an}[k]
TX = {'A': 'All {} are {}', 'E': 'No {} are {}', 'I': 'Some {} are {}', 'O': 'Some {} are not {}'}
def f():
    S = R.choice(SETS); s = R.sample(range(3), 3); p1, p2 = (R.choice('AAIE'), s[0], s[1]), (R.choice('AAEI'), s[1], s[2])
    c1, c2 = [(R.choice('AIEI'), *R.choice([(s[0], s[2]), (s[2], s[0]), (s[1], s[0]), (s[2], s[1])])) for _ in range(2)]
    if c1 == c2 or c1 in (p1, p2) or c2 in (p1, p2) or {c1[1:], c2[1:]} == {c1[1:]} and c1[0] == c2[0]: return
    M = [m_ for m_ in MODELS if hold(p1, m_) and hold(p2, m_)]
    if not M: return
    a, b = all(hold(c1, m_) for m_ in M), all(hold(c2, m_) for m_ in M); ei = not a and not b and all(hold(c1, m_) or hold(c2, m_) for m_ in M)
    r = 'Both I and II follow' if a and b else 'Only I follows' if a else 'Only II follows' if b else 'Either I or II follows' if ei else 'Neither I nor II follows'
    if r.startswith('Neither') and R.random() < .55: return
    O = ['Only I follows', 'Only II follows', 'Both I and II follow', 'Neither I nor II follows', 'Either I or II follows']; t = lambda c: TX[c[0]].format(S[c[1]], S[c[2]])
    why = lambda c, z: f'"{t(c)}" ' + ('is true in every arrangement that fits the statements' if z else 'is not true in every arrangement that fits the statements')
    add(RS, 'Syllogism', f'Statements: {t(p1)}. {t(p2)}. Conclusions: I. {t(c1)}. II. {t(c2)}. Which conclusion follows?', r, [o for o in O if o != r][:3] + ['Either I or II follows'] if r != 'Either I or II follows' else O[:4], (why(c1, a) + '. ' + why(c2, b) + '.') + (' But one of the two must always be true, so either I or II follows.' if ei else ''), 'M')
many(420, f)
def f():
    L = R.sample('ABCDEFGHJKLMNPQRST', 5); ops = [R.choice(['>', '≥', '=', '<', '≤']) for _ in range(4)]
    def rel(i, j):
        s = ops[i:j]
        if all(o in '>≥=' for o in s): return '>' if '>' in s else ('≥' if '≥' in s else '=')
        if all(o in '<≤=' for o in s): return '<' if '<' in s else ('≤' if '≤' in s else '=')
        return None
    prs = [(i, j) for i in range(5) for j in range(i + 2, 5)]; (a, b), (c, d) = R.sample(prs, 2); o1, o2 = R.choice(['>', '<', '≥', '≤']), R.choice(['>', '<', '≥', '≤'])
    ok = lambda r, o: r == o or (o == '≥' and r in ('>', '=') and r is not None) or (o == '≤' and r in ('<', '=') and r is not None)
    x, y = rel(a, b), rel(c, d)
    if x is None and y is None and R.random() < .8: return
    if x and R.random() < .6: o1 = x if x != '=' else '≥'
    t1, t2 = ok(x, o1) if x else False, ok(y, o2) if y else False
    r = 'Both I and II are true' if t1 and t2 else 'Only I is true' if t1 else 'Only II is true' if t2 else 'Neither I nor II is true'
    st = ' '.join(z for i in range(5) for z in ([L[i], ops[i]] if i < 4 else [L[i]]))
    g = lambda i, j, z: f'{L[i]} {z} {L[j]}' if z else f'no fixed relation between {L[i]} and {L[j]}'
    add(RS, 'Inequality', f'Statement: {st}. Conclusions: I. {L[a]} {o1} {L[b]}. II. {L[c]} {o2} {L[d]}. Which conclusion is true?', r, [z for z in ['Only I is true', 'Only II is true', 'Both I and II are true', 'Neither I nor II is true', 'Either I or II is true'] if z != r], f'From the statement we get {g(a, b, x)}, and {g(c, d, y)}.', 'M')
many(170, f)
def f():
    base = R.choice([['Garden', 'Garage', 'Garlic', 'Garment', 'Garnish'], ['Market', 'Marble', 'March', 'Margin', 'Marker'], ['Plain', 'Planet', 'Plank', 'Plant', 'Plate'], ['Storm', 'Story', 'Stove', 'Store', 'Stork'], ['Train', 'Trace', 'Track', 'Trade', 'Trail'], ['Company', 'Compass', 'Compete', 'Compile', 'Complete'], ['Present', 'Press', 'Pretend', 'Pretty', 'Prevent'], ['Bread', 'Break', 'Breath', 'Breeze', 'Brew'], ['Charm', 'Chart', 'Charge', 'Charity', 'Chapter'], ['Second', 'Secret', 'Section', 'Sector', 'Secure']])
    s = sorted(base); k = R.randrange(1, 5); o = ['first', 'second', 'third', 'fourth', 'last'][k]; x = base[:]; R.shuffle(x)
    add(RS, 'Dictionary order', f'If these words are arranged as in a dictionary, which one comes {o}? {", ".join(x)}', s[k], [z for z in s if z != s[k]], f'Dictionary order: {", ".join(s)}.', 'E')
many(50, f)
def f():
    h, m_ = R.randint(1, 12), R.choice(range(5, 60, 5)); a = abs(F(60 * (h % 12) - 11 * m_, 2)); a = min(a, 360 - a)
    if a in (0,): return
    add(RS, 'Clock and calendar', f'What is the smaller angle between the hands of a clock at {h}:{m_:02d}?', a, [a + 5, a + 15, a - 10 if a > 15 else a + 20, a + F(15, 2)], f'Angle = |30 × {h % 12} − 5.5 × {m_}| = {n(abs(F(60 * (h % 12) - 11 * m_, 2)))}°. The smaller angle is {n(a)}°.', 'M', '{}°')
many(34, f)
DN = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
def f():
    t = R.randrange(2)
    if t: d0, k = R.randrange(7), R.randint(40, 200); r = DN[(d0 + k) % 7]; add(RS, 'Clock and calendar', f'If today is {DN[d0]}, what day will it be after {k} days?', r, [x for x in DN if x != r][:4], f'{k} = 7 × {k // 7} + {k % 7}. Move {k % 7} day(s) ahead of {DN[d0]}: {r}.', 'E')
    else:
        y = R.randint(1947, 2040); m_, d, w = R.choice([(8, 15, '15 August'), (1, 26, '26 January'), (10, 2, '2 October'), (11, 14, '14 November')]); r = DN[datetime.date(y, m_, d).weekday()]; j = datetime.date(y, 1, 1); o = (datetime.date(y, m_, d) - j).days
        add(RS, 'Clock and calendar', f'1 January {y} was a {DN[j.weekday()]}. What day of the week was {w} {y}?'.replace('was', 'is') if y > 2026 else f'1 January {y} was a {DN[j.weekday()]}. What day of the week was {w} {y}?', r, [x for x in DN if x != r][:4], f'{w} comes {o} days after 1 January. {o} leaves the remainder {o % 7} when divided by 7, so the day is {r}.', 'M')
many(56, f)
def f():
    T, a, b = R.choice([100, 120, 150, 200, 80]), 0, 0; a, b = R.randint(T // 3, T // 2 + 10), R.randint(T // 3, T // 2 + 5); c = R.randint(5, min(a, b) // 2 + 5); nn = T - (a + b - c)
    if nn < 3: return
    x, y = R.choice([('tea', 'coffee'), ('cricket', 'football'), ('Hindi', 'English'), ('maths', 'science')])
    add(RS, 'Venn diagram', f'In a group of {T} people, {a} like {x}, {b} like {y} and {c} like both. How many like neither?', nn, [nn + c, T - a, nn + 5, a + b - c], f'People who like at least one = {a} + {b} − {c} = {a + b - c}. Neither = {T} − {a + b - c} = {nn}.', 'E')
many(30, f)
def f():
    k = R.choice([3, 4, 5, 6]); t = R.randrange(3); v, w = [(12 * (k - 2), 'exactly two faces painted. These lie along the 12 edges: 12 × ({0} − 2)'), (6 * (k - 2) ** 2, 'exactly one face painted. These lie inside the 6 faces: 6 × ({0} − 2)²'), ((k - 2) ** 3, 'no face painted. These lie inside: ({0} − 2)³')][t]
    col = R.choice(['red', 'blue', 'green', 'yellow'])
    add(RS, 'Cube and dice', f'A cube is painted {col} on all its faces and cut into {k ** 3} equal small cubes. How many small cubes have {w.split(".")[0]}?', v, [v + 4, 8, v + 12, 6 * k], f'Each edge is cut into {k} parts. {w.split(". ")[1].format(k)} = {v}.', 'M')
many(20, f)


# ---------------------------------------------------------------- Class 12 mathematics (CUET), topics filed under Maths12
M12 = 'Maths12'
sg = lambda v, first=False: ('' if first and v > 0 else '+ ' if v > 0 else '−' if first else '− ') + str(abs(v))
def f():
    a, b, c, d = [R.randint(-6, 9) or 1 for _ in range(4)]; v = a * d - b * c; k = R.choice([2, 3])
    t = R.randrange(4)
    if t == 0: add(M12, 'Matrices and determinants', f'What is the determinant of the 2 × 2 matrix with rows ({n(a)}, {n(b)}) and ({n(c)}, {n(d)})?', n(v), [n(a * d + b * c), n(v + 3), n(-v if v else 5), n(v - 4)], f'ad − bc = ({n(a)})({n(d)}) − ({n(b)})({n(c)}) = {n(v)}.', 'E')
    elif t == 1 and v: add(M12, 'Matrices and determinants', f'A is a 3 × 3 matrix and |A| = {n(v)}. What is |{k}A|?', n(k ** 3 * v), [n(k * v), n(k * k * v), n(3 * k * v), n(k ** 3 * v + k)], f'For a 3 × 3 matrix, |kA| = k³|A| = {k ** 3} × ({n(v)}) = {n(k ** 3 * v)}.', 'M')
    elif t == 2 and v: add(M12, 'Matrices and determinants', f'If A is a 3 × 3 matrix with |A| = {n(v)}, what is |adj A|?', n(v * v), [n(v), n(v ** 3), n(3 * v), n(v * v + 1)], f'|adj A| = |A|² for a 3 × 3 matrix = {n(v * v)}.', 'M')
    elif t == 3:
        m_, p, q = R.sample(range(2, 7), 3); add(M12, 'Matrices and determinants', f'A is of order {m_} × {p} and B is of order {p} × {q}. What is the order of AB?', f'{m_} × {q}', [f'{p} × {p}', f'{q} × {m_}', f'{m_} × {p}', f'{p} × {q}'], f'The inner numbers ({p}) match, so AB has the order {m_} × {q}.', 'E')
many(44, f)
def f():
    a, b, c, x = R.randint(1, 5), R.randint(-6, 6) or 2, R.randint(-9, 9) or 4, R.randint(1, 4); t = R.randrange(3)
    if t == 0: add(M12, 'Differentiation', f'If f(x) = {a if a > 1 else ""}x³ {sg(b)}x² {sg(c)}x, what is f′({x})?'.replace(' 1x', ' x'), n(3 * a * x * x + 2 * b * x + c), [n(a * x ** 3 + b * x * x + c * x), n(3 * a * x * x + 2 * b * x), n(3 * a * x * x + b * x + c), n(3 * a * x * x + 2 * b * x + c + 2)], f'f′(x) = {3 * a}x² {sg(2 * b)}x {sg(c)}. At x = {x} it is {n(3 * a * x * x + 2 * b * x + c)}.', 'E')
    elif t == 1:
        h = R.randint(1, 6); add(M12, 'Applications of derivatives', f'At which value of x does f(x) = x² − {2 * h}x + {h * h + a} have its minimum?', str(h), [str(2 * h), str(h + 1), f'−{h}', '0'], f'f′(x) = 2x − {2 * h} = 0 gives x = {h}, and f″(x) = 2 > 0, so it is a minimum.', 'E')
    else:
        r = R.randint(2, 9); add(M12, 'Applications of derivatives', f'The radius of a circle is {r} cm and is growing at {a} cm/s. At what rate is its area growing?', f'{2 * r * a}π cm²/s', [f'{r * r}π cm²/s', f'{r * a}π cm²/s', f'{2 * r}π cm²/s' if a > 1 else f'{4 * r}π cm²/s', f'{2 * r * a + 2}π cm²/s'], f'dA/dt = 2πr × dr/dt = 2π × {r} × {a} = {2 * r * a}π cm²/s.', 'M')
many(40, f)
def f():
    a, b, k = R.randint(1, 4), R.randint(1, 6), R.randint(2, 4); t = R.randrange(3)
    if t == 0: v = F(a * k ** 3) + b * k; add(M12, 'Integration', f'What is the value of the integral of ({3 * a}x² + {b}) from 0 to {k}?', v, [v + b, F(3 * a * k ** 3) + b * k, v - k, v + 6], f'The antiderivative is {a if a > 1 else ""}x³ + {b if b > 1 else ""}x. At {k} it is {n(v)} and at 0 it is 0.', 'E')
    elif t == 1: v = F(k ** 3, 3); add(M12, 'Applications of integrals', f'What is the area in square units between the curve y = x², the x-axis and the line x = {k}?', v, [F(k ** 3), F(k ** 2, 2), v + 1, v + 3], f'Area = ∫x² dx from 0 to {k} = {k}³/3 = {n(v)} square units.', 'M')
    else: add(M12, 'Integration', f'If f is an odd function, what is the integral of f(x) from −{k + b} to {k + b}?', '0', [str(2 * (k + b)), str(k + b), '1', str(-1).replace('-', '−')], 'The areas on the two sides of the y-axis cancel for an odd function.', 'E')
many(34, f)
def f():
    a, b = [[R.randint(-4, 6) for _ in range(3)] for _ in range(2)]; dot = sum(x * y for x, y in zip(a, b)); vec = lambda u: '(' + ', '.join(n(x) for x in u) + ')'; t = R.randrange(3)
    if t == 0: add(M12, 'Vectors and 3D geometry', f'What is the dot product of the vectors {vec(a)} and {vec(b)}?', n(dot), [n(dot + 2), n(-dot if dot else 7), n(dot - 5), n(sum(a) + sum(b) + 11)], f'Multiply the matching parts and add: {n(dot)}.', 'E')
    elif t == 1:
        u, m_ = R.choice([((1, 2, 2), 3), ((2, 3, 6), 7), ((1, 4, 8), 9), ((4, 4, 7), 9), ((2, 6, 9), 11), ((6, 6, 7), 11), ((3, 4, 12), 13)]); u = [x * R.choice([1, -1]) for x in u]
        add(M12, 'Vectors and 3D geometry', f'What is the magnitude of the vector {vec(u)}?', str(m_), [str(sum(map(abs, u))), str(m_ + 1), str(m_ * m_), str(m_ - 1)], f'√({u[0] ** 2} + {u[1] ** 2} + {u[2] ** 2}) = √{m_ * m_} = {m_}.', 'E')
    else:
        k = R.randint(2, 9); p, q = R.randint(1, 5), R.randint(1, 5); r = p * k + q; add(M12, 'Vectors and 3D geometry', f'For what value of k are the vectors ({p}, 1, {q}) and (k, −{r}, 1) at right angles to each other?', k, [k + 1, k + 2, k - 1, r], f'The dot product must be 0: {p}k − {r} + {q} = 0, so k = {k}.', 'M')
many(44, f)
def f():
    a, b = R.randint(2, 6), R.randint(2, 6); x1, y1 = R.randint(4, 10), R.randint(4, 10); s = R.randint(max(x1, y1) + 1, x1 + y1 - 1); C = {(0, 0), (x1, 0), (0, y1), (x1, s - x1), (s - y1, y1)}; Z = {c: a * c[0] + b * c[1] for c in C}; M = max(Z.values())
    add(M12, 'Linear programming', f'The corner points of a feasible region are {", ".join(f"({x}, {y})" for x, y in sorted(C))}. What is the maximum value of Z = {a}x + {b}y?', M, [v for v in sorted(set(Z.values()), reverse=True) if v not in (0, M)][:3] + [M + a], 'Check Z at each corner: ' + ', '.join(f'({x}, {y}) gives {Z[(x, y)]}' for x, y in sorted(C)) + f'. The largest is {M}.', 'M')
many(16, f)
def f():
    pa, pb = F(R.randint(2, 6), 10), F(R.randint(3, 7), 10); t = R.randrange(3); d = lambda x: f'{float(x):g}'
    if t == 0: ab = pa * pb; add(M12, 'Probability', f'A and B are independent events with P(A) = {d(pa)} and P(B) = {d(pb)}. What is P(A or B)?', d(pa + pb - ab), [d(pa + pb), d(ab), d(1 - ab), d(pa + pb - ab + F(1, 20))], f'P(A or B) = {d(pa)} + {d(pb)} − {d(ab)} = {d(pa + pb - ab)}.', 'M')
    elif t == 1:
        k = R.randint(1, int(min(pa, pb) * 10)); ab = F(k, 10); add(M12, 'Probability', f'If P(B) = {d(pb)} and P(A and B) = {d(ab)}, what is P(A | B)?', str(ab / pb), [str(pb * ab), str(1 - ab / pb) if ab != pb and ab / pb != F(1, 2) else '1/5', str(ab / pb + F(1, 14)), str(ab / pb + F(1, 9))], f'P(A | B) = P(A and B) ÷ P(B) = {d(ab)} ÷ {d(pb)} = {ab / pb}.', 'M')
    else:
        N, k = R.choice([(4, 2), (5, 2), (5, 3), (4, 3), (6, 2), (6, 3)]); v = F(math.comb(N, k), 2 ** N); add(M12, 'Probability', f'A fair coin is tossed {N} times. What is the probability of getting exactly {k} heads?', str(v), [str(F(k, N)), str(1 - v), str(v + F(1, 16)), str(F(1, 2 ** N))], f'C({N}, {k}) ÷ 2^{N} = {math.comb(N, k)}/{2 ** N} = {v}.', 'M')
many(34, f)
FX = """
The principal value of sin⁻¹(1/2) is:|π/6|π/3|π/4|π/2|sin π/6 = 1/2 and π/6 lies in the principal range.
The principal value of cos⁻¹(−1/2) is:|2π/3|π/3|−π/3|5π/6|The range of cos⁻¹ is 0 to π, and cos 2π/3 = −1/2.
What is sin⁻¹x + cos⁻¹x for x between −1 and 1?|π/2|π|0|π/4|This is a standard identity.
A relation that is reflexive, symmetric and transitive is called:|an equivalence relation|a function|an identity relation only|a void relation|These three properties define an equivalence relation.
The order of the differential equation d²y/dx² + (dy/dx)³ + y = 0 is:|2|3|1|0|The highest derivative is the second derivative.
The degree of the differential equation (d²y/dx²)³ + dy/dx = 0 is:|3|2|1|6|The highest derivative is raised to the power 3.
The derivative of log x with respect to x is:|1/x|x|eˣ|−1/x²|This holds for x > 0.
The derivative of tan x is:|sec² x|cot x|sec x tan x|−cosec² x|It follows from the quotient rule on sin x/cos x.
The integral of 1/(1 + x²) is:|tan⁻¹x + C|sin⁻¹x + C|log(1 + x²) + C|cot x + C|The derivative of tan⁻¹x is 1/(1 + x²).
The integral of eˣ(sin x + cos x) is:|eˣ sin x + C|eˣ cos x + C|eˣ tan x + C|−eˣ sin x + C|Use ∫eˣ(f + f′) dx = eˣ f + C with f = sin x.
A square matrix A is symmetric if:|A′ = A|A′ = −A|A² = A|AA′ = 0|A′ is the transpose of A.
A square matrix A is skew-symmetric. Its diagonal elements are all:|0|1|equal but not zero|−1|From aᵢᵢ = −aᵢᵢ we get aᵢᵢ = 0.
The integrating factor of dy/dx + y/x = x is:|x|1/x|eˣ|log x|The factor is e raised to ∫dx/x = e^(log x) = x.
If the cross product of two non-zero vectors is zero, the vectors are:|parallel|at right angles|equal in length only|unit vectors||a × b| = |a||b| sin θ, which is zero when θ is 0° or 180°.
The sum of the squares of the direction cosines of a line is:|1|0|3|2|l² + m² + n² = 1.
If f(x) = |x|, then at x = 0 the function is:|continuous but not differentiable|differentiable|not continuous|not defined|The left and right derivatives are −1 and 1.
The function f(x) = x³ is:|increasing for all real x|decreasing for all real x|increasing only for x > 0|constant|f′(x) = 3x² is never negative.
In a linear programming problem, the best value of the objective function is found at:|a corner point of the feasible region|the origin always|the centre of the region|any inside point|This is the corner point theorem.
"""
for ln in FX.strip().split('\n'):
    p_ = ln.replace('|a × b| = |a||b|', '¦a × b¦ = ¦a¦¦b¦').replace('f(x) = |x|', 'f(x) = ¦x¦').split('|'); p_ = [x.replace('¦', '|') for x in p_]
    p_ = [x for x in p_ if x]; assert len(p_) == 6, ln
    OUT.setdefault((M12, 'Standard results'), []).append(dict(q=p_[0], o=p_[1:5], m=p_[5], lv='M'))

# ---------------------------------------------------------------- sets: data tables and arrangement puzzles
DI, PZ = [], []
def di():
    kind = R.randrange(4); yr = [2022, 2023, 2024, 2025]
    who, unit, what = [(['Kochi', 'Pune', 'Jaipur', 'Patna', 'Indore'], 'thousand', 'tourists who visited five cities (in thousands)'), (['A', 'B', 'C', 'D', 'E'], 'units', 'scooters sold by five dealers'), (['Physics', 'Chemistry', 'Botany', 'History', 'Commerce'], 'students', 'students in five departments of a college'), (['Mon', 'Tue', 'Wed', 'Thu', 'Fri'], 'litres', 'litres of milk sold by two booths on five days')][kind]
    cols = yr[:R.choice([3, 4])] if kind != 3 else ['Booth P', 'Booth Q']; T = {w: [R.randrange(12, 60) * 5 for _ in cols] for w in who}
    lab = {'A': 'Dealer A', 'B': 'Dealer B', 'C': 'Dealer C', 'D': 'Dealer D', 'E': 'Dealer E'}; L = lambda w: lab.get(w, w)
    cn = lambda j: f'in {cols[j]}' if kind != 3 else f'at {cols[j]}'
    p = f'The table shows the number of {what}.\n<table><tr><th></th>' + ''.join(f'<th>{c}</th>' for c in cols) + '</tr>' + ''.join(f'<tr><td>{L(w)}</td>' + ''.join(f'<td>{v}</td>' for v in T[w]) + '</tr>' for w in who) + '</table>'
    qs = []
    def q(text, v, wr, m_, fmt='{}'):
        o = [fmt.format(n(v))]
        for x in wr:
            s = fmt.format(n(x)) if not isinstance(x, str) else x
            if s not in o: o.append(s)
        k = 1
        while len(o) < 5: 
            s = fmt.format(n(F(v) + k * 7)); k += 1
            if s not in o: o.append(s)
        qs.append(dict(q=text, o=o[:5], m=m_))
    j = R.randrange(len(cols)); tot = sum(T[w][j] for w in who); q(f'What is the total for all five {cn(j)}?', tot, [tot + 20, tot - 15, tot + 45, tot - 40], ' + '.join(str(T[w][j]) for w in who) + f' = {n(tot)}.')
    w = R.choice(who); a = F(sum(T[w]), len(cols)); q(f'What is the average for {L(w)} over all the columns?', a, [a + 5, a - 10, a + 15, a + 8], f'({" + ".join(map(str, T[w]))}) ÷ {len(cols)} = {n(a)}.')
    a_, b_ = R.sample(who, 2); x, y = T[a_][j], T[b_][j]; g = math.gcd(x, y); qs.append(dict(q=f'What is the ratio of {L(a_)} to {L(b_)} {cn(j)}?', o=[f'{p_} : {q_}' for p_, q_ in {F(p_, q_): (p_, q_) for p_, q_ in reversed([(x // g, y // g), (y // g, x // g), (x // g + 1, y // g), (x // g, y // g + 2), (x // g + 3, y // g + 1), (x // g + 4, y // g + 3)])}.values()][::-1][:5], m=f'{x} : {y} = {x // g} : {y // g}.'))
    w = max(who, key=lambda z: T[z][-1] - T[z][0]); a, b = T[w][0], T[w][-1]
    if b > a: v = F(100 * (b - a), a); vr = F(round(v * 10), 10); q(f'By about what per cent is the value of {L(w)} {cn(len(cols) - 1)} more than its value {cn(0)}?', vr, [vr + 8, vr + 17, vr - 6 if vr > 6 else vr + 25, vr + 30], f'({b} − {a}) ÷ {a} × 100 = about {n(vr)}%.', '{}%')
    s = {z: sum(T[z]) for z in who}; z = max(who, key=lambda k_: s[k_])
    if list(s.values()).count(s[z]) == 1: qs.append(dict(q='Which of the five has the highest total over all the columns?', o=[L(z)] + [L(k_) for k_ in who if k_ != z], m='Totals: ' + ', '.join(f'{L(k_)} {n(s[k_])}' for k_ in who) + '.'))
    if len(qs) == 5 and all(len(set(x['o'])) == 5 for x in qs): DI.append((p, qs))
many(44, di)

def puzzle():
    kind = R.randrange(3); N = 7 if kind != 0 else R.choice([6, 7]); P = R.sample(list('ABCDEFGHJKLMNPQRST'), N); order = P[:]; R.shuffle(order); pos = {p: i for i, p in enumerate(order)}
    if kind == 0: intro = f'{N} friends ({", ".join(sorted(P))}) sit in a row facing north.'; at = lambda i: f'{i + 1} from the left end'; mk = lambda a, b, k: f'{a} sits {["", "immediately", "second", "third"][k]} to the left of {b}.' if k < 4 else None; gap = lambda a, b, k: f'{k} {"person sits" if k == 1 else "persons sit"} between {a} and {b}.'; end = lambda a: f'{a} sits at one of the ends.'; nend = lambda a: f'{a} does not sit at an end.'; ado = lambda a, b: f'{a} sits somewhere to the left of {b}.'
    elif kind == 1: intro = f'Seven people ({", ".join(sorted(P))}) live on seven floors of a building. The lowest floor is number 1 and the top floor is number 7. Only one person lives on each floor.'; at = lambda i: f'floor {i + 1}'; mk = lambda a, b, k: f'{a} lives {["", "immediately", "two floors", "three floors"][k]} below {b}.' if k < 4 else None; gap = lambda a, b, k: f'{k} {"person lives" if k == 1 else "people live"} between {a} and {b}.'; end = lambda a: f'{a} lives on the lowest or the top floor.'; nend = lambda a: f'{a} lives neither on the lowest nor on the top floor.'; ado = lambda a, b: f'{a} lives on a floor below {b}.'
    else: intro = f'Seven meetings ({", ".join(sorted(P))}) are held in one week from Monday to Sunday, one on each day.'; at = lambda i: DN[i]; mk = lambda a, b, k: f'Meeting {a} is held {["", "just before", "two days before", "three days before"][k]} meeting {b}.' if k < 4 else None; gap = lambda a, b, k: f'{k} {"meeting is" if k == 1 else "meetings are"} held between {a} and {b}.'; end = lambda a: f'Meeting {a} is held on Monday or on Sunday.'; nend = lambda a: f'Meeting {a} is held neither on Monday nor on Sunday.'; ado = lambda a, b: f'Meeting {a} is held before meeting {b}.'
    cl = []
    for a, b in itertools.permutations(P, 2):
        d = pos[b] - pos[a]
        if 0 < d < 4: cl.append((mk(a, b, d), lambda q, a=a, b=b, d=d: q[b] - q[a] == d, 3))
        if 1 < d: cl.append((gap(a, b, d - 1), lambda q, a=a, b=b, d=d: abs(q[b] - q[a]) == d, 3))
        if d > 0: cl.append((ado(a, b), lambda q, a=a, b=b: q[a] < q[b], 1))
    for a in P:
        cl.append((end(a), lambda q, a=a: q[a] in (0, N - 1), 2)) if pos[a] in (0, N - 1) else cl.append((nend(a), lambda q, a=a: q[a] not in (0, N - 1), 1))
    i0 = R.choice(P); fixed = [(f'{"Meeting " if kind == 2 else ""}{i0} is ' + (f'held on {at(pos[i0])}.' if kind == 2 else f'at position {at(pos[i0])}.' if kind == 0 else f'on {at(pos[i0])}.'), lambda q, a=i0: q[a] == pos[a], 1)]
    R.shuffle(cl); perms = [dict(zip(p, range(N))) for p in itertools.permutations(P)]; use = []
    pool = sorted(cl, key=lambda c: -c[2] + R.random() * 2.5)
    for c in fixed * (R.random() < .6) + pool:
        k = [q for q in perms if c[1](q)]
        if len(k) < len(perms): use.append(c); perms = k
        if len(perms) == 1: break
    # drop clues that are not needed
    allp = [dict(zip(p, range(N))) for p in itertools.permutations(P)]
    for c in use[:]:
        rest = [x for x in use if x is not c]
        if sum(all(x[1](q) for x in rest) for q in allp) == 1: use = rest
    if not 4 <= len(use) <= 7 or len(use) < 4: return
    R.shuffle(use); passage = intro + ' ' + ' '.join(c[0] for c in use); qs = []
    M = 'Meeting ' if kind == 2 else ''; sol = ', '.join(order); why = (f'Left to right the order is {sol}.' if kind == 0 else f'From floor 1 up to floor {N}: {sol}.' if kind == 1 else f'From Monday to Sunday: {sol}.')
    def q(t, r, w): 
        w = [x for x in dict.fromkeys(w) if x != r]; qs.append(dict(q=t, o=[r] + w[:4], m=why + ' ' + f'So the answer is {r}.'))
    i = R.randrange(N); q({0: f'Who sits at position {i + 1} from the left end?', 1: f'Who lives on floor {i + 1}?', 2: f'Which meeting is held on {DN[i]}?'}[kind], order[i], R.sample(order, N)) if order[i] != i0 else None
    a, b = sorted(R.sample(range(N), 2)); q({0: f'How many persons sit between {order[a]} and {order[b]}?', 1: f'How many people live between {order[a]} and {order[b]}?', 2: f'How many meetings are held between {order[a]} and {order[b]}?'}[kind], str(b - a - 1), [str(x) for x in R.sample(range(0, 6), 6)])
    c = R.randrange(N - 1); q({0: f'Who sits immediately to the right of {order[c]}?', 1: f'Who lives just above {order[c]}?', 2: f'Which meeting is held just after {order[c]}?'}[kind], order[c + 1], [z for z in R.sample(order, N) if z != order[c]])
    c = R.randrange(N); q({0: f'What is the position of {order[c]} from the right end?', 1: f'How many people live above {order[c]}?', 2: f'How many meetings are held after {order[c]}?'}[kind], str(N - c if kind == 0 else N - 1 - c), [str(x) for x in range(0 if kind else 1, N)] if R.random() < .5 else [str(x) for x in range(N - 1, 0, -1)])
    e1, e2 = order[0], order[-1]; q({0: 'Who are sitting at the two ends?', 1: 'Who live on the lowest and the top floors?', 2: 'Which meetings are held on Monday and Sunday?'}[kind], f'{e1} and {e2}', [f'{order[1]} and {e2}', f'{e1} and {order[-2]}', f'{order[1]} and {order[-2]}', f'{order[2]} and {e1}'])
    if len(qs) == 5 and all(len(set(x['o'])) == 5 for x in qs): PZ.append((passage, qs))
many(130, puzzle)
if __name__ == '__main__':
    print({f'{k[1]}': len(v) for k, v in OUT.items()}, 'total', sum(map(len, OUT.values())), 'DI', len(DI), 'PZ', len(PZ))
    for k in OUT:
        x = R.choice(OUT[k]); print(k[1], '|', x['q'], '|', x['o'], '|', x['m'])
    print(DI[0]); print(PZ[0]); print(PZ[1]); print(PZ[2][0])
