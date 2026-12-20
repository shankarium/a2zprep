"""NDA / CDS / UP TGT mathematics 2x batch (A2Z Prep, original). Run: python3 tools/pool/new/nda_x2.py > tools/pool/new/nda_x2.json
Every answer is computed here with exact arithmetic."""
import json, random, math, re, itertools
from fractions import Fraction as F
random.seed(20261222)
Q = []
M, QA = 'Mathematics', 'Quantitative Aptitude'


def n(x):
    x = F(x)
    return str(x.numerator) if x.denominator == 1 else f'{x.numerator}/{x.denominator}'


def add(subject, topic, q, right, wrong, m, level='M'):
    opts = [str(right)]
    for w in map(str, wrong):
        k = 1
        while w in opts:
            try: w = n(F(w.replace('−', '-')) + F(k, 12))
            except (ValueError, ZeroDivisionError):
                w = re.sub(r'-?\d+', lambda mt: str(int(mt.group(0)) + k), w, count=1)
            k += 1
        opts.append(w)
    assert len(set(opts)) == 4, (q, opts)
    random.shuffle(opts)
    Q.append(dict(subject=subject, topic=topic, q=q, o=opts, a=opts.index(str(right)), m=m, level=level))

# Sets, relations and functions
for a, b, c in [(40, 30, 12), (55, 45, 20), (70, 50, 25)]:
    add(M, 'Sets, relations and functions', f'If n(A) = {a}, n(B) = {b} and n(A ∩ B) = {c}, what is n(A ∪ B)?', a + b - c, [a + b, a + b - 2 * c, a + b + c], f'n(A ∪ B) = {a} + {b} − {c} = {a + b - c}.', 'E')
for k in [3, 4, 5, 6]:
    add(M, 'Sets, relations and functions', f'How many subsets does a set with {k} elements have?', 2 ** k, [k * k, 2 ** k - 1, 2 * k], f'A set with n elements has 2ⁿ subsets: 2^{k} = {2 ** k}.', 'E')
for a, b in [(3, 2), (4, 3), (2, 5)]:
    add(M, 'Sets, relations and functions', f'If A has {a} elements and B has {b}, how many relations are there from A to B?', 2 ** (a * b), [a * b, 2 ** (a + b), (a * b) ** 2],
        f'A × B has {a * b} elements, so there are 2^{a * b} = {2 ** (a * b)} relations.', 'M')
for a, b in [(2, 3), (3, 5), (1, 4)]:
    # f(x) = ax + b, g(x) = x^2 ; (fog)(2)
    v = a * 4 + b
    add(M, 'Sets, relations and functions', f'If f(x) = {a}x + {b} and g(x) = x², what is (f∘g)(2)?', v, [(a * 2 + b) ** 2, v + a, a * 2 + b], f'g(2) = 4, so f(4) = {a} × 4 + {b} = {v}.', 'M')

# Complex numbers
for a, b in [(3, 4), (5, 12), (8, 15), (7, 24)]:
    add(M, 'Complex numbers', f'What is the modulus of {a} + {b}i?', int(math.hypot(a, b)), [a + b, abs(a - b), int(math.hypot(a, b)) + 1], f'|z| = √({a}² + {b}²) = {int(math.hypot(a, b))}.', 'E')
for k in [25, 42, 59, 100, 77]:
    v = ['1', 'i', '−1', '−i'][k % 4]
    add(M, 'Complex numbers', f'What is the value of i^{k}?', v, [x for x in ['1', 'i', '−1', '−i'] if x != v], f'Powers of i repeat every 4; {k} leaves remainder {k % 4}, so i^{k} = {v}.', 'E')
for a, b, c, d in [(2, 3, 1, -1), (3, -2, 1, 4), (1, 1, 2, -3)]:
    re_, im = a * c - b * d, a * d + b * c
    fmt = lambda r, i: f'{r} {"+" if i >= 0 else "−"} {abs(i)}i'
    add(M, 'Complex numbers', f'What is ({fmt(a, b)})({fmt(c, d)})?', fmt(re_, im), [fmt(a * c + b * d, im), fmt(re_, a * d - b * c), fmt(a * c, b * d)],
        f'(a + bi)(c + di) = (ac − bd) + (ad + bc)i = {fmt(re_, im)}.', 'M')

# Quadratic equations (NDA style)
def poly(a, b, c):
    t = f'{a if a != 1 else ""}x²'
    if b: t += f' {"+" if b > 0 else "−"} {abs(b) if abs(b) != 1 else ""}x'
    if c: t += f' {"+" if c > 0 else "−"} {abs(c)}'
    return t + ' = 0'
for r1, r2, d in [(2, 3, 1), (-1, 4, 1), (5, -3, 1), (F(1, 2), 2, 2), (F(-2, 3), 3, 3)]:
    a, b, c = d, int(-(r1 + r2) * d), int(r1 * r2 * d)
    assert F(-b, a) == r1 + r2 and F(c, a) == r1 * r2
    add(M, 'Quadratic equations', f'Which quadratic equation has roots {n(r1)} and {n(r2)}?', poly(a, b, c), [poly(a, -b, c), poly(a, b, -c), poly(a, -b, -c)],
        f'Sum of roots = {n(r1 + r2)} and product = {n(r1 * r2)}, so the equation is {poly(a, b, c)}.', 'M')
for a, b, c in [(1, -5, 6), (2, -7, 3), (1, 2, -15), (3, -10, 3)]:
    s, p = F(-b, a), F(c, a)
    add(M, 'Quadratic equations', f'If α and β are the roots of {a if a > 1 else ""}x² {"−" if b < 0 else "+"} {abs(b)}x {"−" if c < 0 else "+"} {abs(c)} = 0, what is α² + β²?', n(s * s - 2 * p),
        [n(s * s + 2 * p), n(s * s), n(s * s - p)], f'α + β = {n(s)}, αβ = {n(p)}; α² + β² = (α + β)² − 2αβ = {n(s * s - 2 * p)}.', 'M')
for a, b, c in [(1, 4, 4), (1, 2, 5), (2, 5, 2), (1, -6, 9)]:
    D = b * b - 4 * a * c
    v = 'Real and equal' if D == 0 else ('Real and distinct' if D > 0 else 'Not real (complex)')
    add(M, 'Quadratic equations', f'What is the nature of the roots of {a if a > 1 else ""}x² {"−" if b < 0 else "+"} {abs(b)}x + {c} = 0?', v,
        [x for x in ['Real and equal', 'Real and distinct', 'Not real (complex)', 'Rational and negative only'] if x != v][:3], f'Discriminant b² − 4ac = {D}.', 'E')

# Binomial theorem
for nn, r in [(6, 2), (7, 3), (8, 4), (5, 2)]:
    add(M, 'Binomial theorem', f'What is the coefficient of x^{r} in (1 + x)^{nn}?', math.comb(nn, r), [math.comb(nn, r - 1), math.comb(nn, r) + nn, nn * r], f'Coefficient = ⁿCᵣ = {nn}C{r} = {math.comb(nn, r)}.', 'E')
for nn in [8, 10, 12]:
    add(M, 'Binomial theorem', f'How many terms are there in the expansion of (a + b)^{nn}?', nn + 1, [nn, nn + 2, 2 * nn], f'(a + b)ⁿ has n + 1 terms: {nn + 1}.', 'E')
for nn in [5, 7, 9]:
    add(M, 'Binomial theorem', f'What is the sum of the binomial coefficients in (1 + x)^{nn}?', 2 ** nn, [nn * nn, 2 ** (nn - 1), 2 ** nn - 1], f'Put x = 1: sum = 2^{nn} = {2 ** nn}.', 'E')
for nn, k in [(6, 2), (8, 2), (6, 3)]:
    # middle / general term of (x + k/x)^n constant term
    if nn % 2 == 0:
        r = nn // 2; v = math.comb(nn, r) * k ** r
        add(M, 'Binomial theorem', f'What is the term independent of x in (x + {k}/x)^{nn}?', v, [math.comb(nn, r), v * k, math.comb(nn, r - 1) * k ** (r - 1)],
            f'General term {nn}Cᵣ x^({nn}−2r) {k}^r; independent when r = {r}: {math.comb(nn, r)} × {k}^{r} = {v}.', 'H')

# Probability
for red, blue in [(4, 6), (5, 3), (7, 5)]:
    t = red + blue
    p = F(math.comb(red, 2), math.comb(t, 2))
    add(M, 'Probability', f'A bag has {red} red and {blue} blue balls. Two balls are drawn at random without replacement. What is the probability that both are red?', n(p),
        [n(F(red, t) ** 2), n(F(math.comb(blue, 2), math.comb(t, 2))), n(F(red, t))], f'P = {red}C2 ÷ {t}C2 = {math.comb(red, 2)}/{math.comb(t, 2)} = {n(p)}.', 'M')
for s in [7, 9, 10, 5]:
    ways = sum(1 for a in range(1, 7) for b in range(1, 7) if a + b == s)
    add(M, 'Probability', f'Two dice are thrown. What is the probability that the sum is {s}?', n(F(ways, 36)), [n(F(ways + 1, 36)), n(F(1, 6)) if n(F(ways, 36)) != '1/6' else n(F(1, 9)), n(F(ways, 12))],
        f'{ways} of the 36 outcomes give a sum of {s}: {n(F(ways, 36))}.', 'E')
for k in [3, 4]:
    p = 1 - F(1, 2 ** k)
    add(M, 'Probability', f'A coin is tossed {k} times. What is the probability of getting at least one head?', n(p), [n(F(1, 2 ** k)), n(F(k, 2 ** k)), n(F(1, 2))], f'1 − P(no head) = 1 − 1/{2 ** k} = {n(p)}.', 'E')
for pa, pb in [(F(1, 2), F(1, 3)), (F(2, 5), F(1, 4)), (F(3, 4), F(2, 3))]:
    pu = pa + pb - pa * pb
    add(M, 'Probability', f'A and B are independent events with P(A) = {n(pa)} and P(B) = {n(pb)}. What is P(A ∪ B)?', n(pu), [n(pa + pb) if pa + pb <= 1 else n(pa * pb + F(1, 10)), n(pa * pb), n(1 - pa * pb)],
        f'P(A ∪ B) = P(A) + P(B) − P(A)P(B) = {n(pu)}.', 'M')
for cards, desc, cnt in [(52, 'a king', 4), (52, 'a heart', 13), (52, 'a red face card', 6)]:
    add(M, 'Probability', f'A card is drawn from a well-shuffled pack of 52. What is the probability that it is {desc}?', n(F(cnt, 52)), [n(F(cnt + 1, 52)), n(F(cnt, 26)), n(F(1, 4)) if n(F(cnt, 52)) != '1/4' else n(F(1, 2))],
        f'{cnt} favourable cards out of 52: {n(F(cnt, 52))}.', 'E')

# Surds and indices
for a, b in [(8, F(2, 3)), (27, F(4, 3)), (16, F(3, 4)), (32, F(3, 5))]:
    v = round(a ** float(b)); assert abs(v - a ** float(b)) < 1e-9
    add(M, 'Surds and indices', f'What is the value of {a}^({n(b)})?', v, [v * 2, int(a * b), v + 1 if v + 1 != v * 2 else v + 3], f'{a}^({n(b)}) = {v}.', 'E')
for x in [2, 3, 5]:
    add(M, 'Surds and indices', f'If {x}^(k + 1) = {x ** 4}, what is k?', 3, [4, 2, 5], f'{x ** 4} = {x}⁴, so k + 1 = 4 and k = 3.', 'E')
for a, b in [(5, 3), (7, 2), (6, 5)]:
    # rationalise 1/(√a − √b)
    add(M, 'Surds and indices', f'What is 1/(√{a} − √{b}) after rationalising the denominator?', f'(√{a} + √{b})/{a - b}', [f'(√{a} − √{b})/{a - b}', f'(√{a} + √{b})/{a + b}', f'√{a} + √{b}'],
        f'Multiply by (√{a} + √{b}): the denominator becomes {a} − {b} = {a - b}.', 'M')

# Statistics
for data in [[4, 8, 6, 10, 12], [3, 7, 7, 9, 14], [10, 20, 30, 40, 50]]:
    mu = F(sum(data), len(data)); var = sum((F(d) - mu) ** 2 for d in data) / len(data)
    add(M, 'Statistics', f'What is the variance of {", ".join(map(str, data))} (population variance)?', n(var), [n(var * len(data) / (len(data) - 1)), n(var + 2), n(mu)],
        f'Mean = {n(mu)}; average of squared deviations = {n(var)}.', 'M')
for data in [[2, 4, 4, 4, 5, 5, 7, 9]]:
    mu = F(sum(data), len(data)); sd = math.sqrt(float(sum((F(d) - mu) ** 2 for d in data) / len(data)))
    add(M, 'Statistics', f'What is the standard deviation of {", ".join(map(str, data))}?', f'{sd:g}', ['4', '1', '2.5'], f'Mean = {n(mu)}, variance = 4, so SD = 2.', 'M')
for mean, k, newv in [(40, 10, 62), (25, 8, 9), (50, 12, 74)]:
    # one value wrongly read as newv instead of newv-20?
    wrongv, rightv = newv, newv - 20
    nm = F(mean * k - wrongv + rightv, k)
    add(M, 'Statistics', f'The mean of {k} observations was {mean}. Later it was found that one value, {rightv}, was wrongly copied as {wrongv}. What is the correct mean?', n(nm),
        [n(F(mean * k + 20, k)), str(mean - 20), n(nm - 1)], f'Correct total = {mean * k} − {wrongv} + {rightv} = {mean * k - 20}; mean = {n(nm)}.', 'M')

# Linear algebra: determinants and matrices
for mtx in [[[2, 3], [1, 4]], [[5, -2], [3, 1]], [[4, 6], [2, 3]], [[-1, 2], [3, 5]]]:
    d = mtx[0][0] * mtx[1][1] - mtx[0][1] * mtx[1][0]
    add(M, 'Linear algebra', f'What is the determinant of the matrix [[{mtx[0][0]}, {mtx[0][1]}], [{mtx[1][0]}, {mtx[1][1]}]]?', d,
        [mtx[0][0] * mtx[1][1] + mtx[0][1] * mtx[1][0], d + 2, -d if d else 1], f'ad − bc = {mtx[0][0]}×{mtx[1][1]} − {mtx[0][1]}×{mtx[1][0]} = {d}.', 'E')
for k, d in [(2, 3), (3, 5), (3, -2)]:
    add(M, 'Linear algebra', f'If A is a 3 × 3 matrix with |A| = {d}, what is |{k}A|?', k ** 3 * d, [k * d, k * k * d, k ** 3 + d], f'|kA| = k³|A| for a 3 × 3 matrix: {k}³ × {d} = {k ** 3 * d}.', 'M')
for d in [4, 5, -3]:
    add(M, 'Linear algebra', f'A is a 3 × 3 matrix with |A| = {d}. What is |adj A|?', d * d, [d, d ** 3, 2 * d], f'|adj A| = |A|^(n−1) = {d}² = {d * d}.', 'M')

# Coordinate geometry
for (x1, y1), (x2, y2) in [((1, 2), (4, 6)), ((-2, 3), (4, -5)), ((0, 0), (5, 12))]:
    dd = math.hypot(x2 - x1, y2 - y1); assert dd == int(dd)
    add(M, 'Coordinate geometry', f'What is the distance between ({x1}, {y1}) and ({x2}, {y2})?', int(dd), [abs(x2 - x1) + abs(y2 - y1), int(dd) + 1, int(dd) * 2], f'√(({x2}−{x1})² + ({y2}−{y1})²) = {int(dd)}.', 'E')
    sl = F(y2 - y1, x2 - x1)
    add(M, 'Coordinate geometry', f'What is the slope of the line through ({x1}, {y1}) and ({x2}, {y2})?', n(sl), [n(1 / sl), n(-sl), n(-1 / sl)], f'Slope = ({y2} − {y1}) ÷ ({x2} − {x1}) = {n(sl)}.', 'E')
for a, b, c in [(3, 4, 10), (5, 12, 26), (8, 6, 20)]:
    d = F(c, int(math.hypot(a, b)))
    add(M, 'Coordinate geometry', f'What is the distance of the line {a}x + {b}y − {c} = 0 from the origin?', n(d), [n(F(c, a + b)), n(d * 2), str(c)], f'|c| ÷ √(a² + b²) = {c} ÷ {int(math.hypot(a, b))} = {n(d)}.', 'M')
for h, k, r in [(2, -3, 4), (-1, 5, 3), (0, 4, 6)]:
    eq = f'x² + y² {"−" if h > 0 else "+"} {abs(2 * h)}x {"−" if k > 0 else "+"} {abs(2 * k)}y {"+" if h * h + k * k - r * r >= 0 else "−"} {abs(h * h + k * k - r * r)} = 0'.replace(' + 0x', '').replace(' − 0x', '')
    add(M, 'Coordinate geometry', f'What is the radius of the circle {eq}?', r, [r * r, r + 1, h * h + k * k], f'Centre ({h}, {k}); r² = {h}² + {k}² − ({h * h + k * k - r * r}) = {r * r}, so r = {r}.', 'M')

# Calculus
for a, b, c in [(3, 2, 5), (4, -3, 1), (2, 5, -7)]:
    x0 = 2
    add(M, 'Calculus (engineering)', f'If y = {a}x³ {"+" if b >= 0 else "−"} {abs(b)}x² {"+" if c >= 0 else "−"} {abs(c)}x, what is dy/dx at x = {x0}?', 3 * a * 4 + 2 * b * 2 + c,
        [a * 8 + b * 4 + c * 2, 3 * a * 4 + 2 * b * 2, 3 * a * 2 + 2 * b + c], f'dy/dx = {3 * a}x² {"+" if b >= 0 else "−"} {abs(2 * b)}x {"+" if c >= 0 else "−"} {abs(c)}; at x = 2 it is {3 * a * 4 + 2 * b * 2 + c}.', 'E')
for a, b in [(3, 2), (4, 1), (6, 3)]:
    v = F(a * b ** 2, 2) if False else F(a, 3) * b ** 3
    add(M, 'Calculus (engineering)', f'Evaluate the integral of {a}x² dx from 0 to {b}.', n(F(a * b ** 3, 3)), [n(F(a * b ** 2, 2)), n(a * b ** 3), n(F(a * b ** 3, 3) + 1)], f'∫{a}x² dx = {n(F(a, 3))}x³; from 0 to {b}: {n(F(a * b ** 3, 3))}.', 'M')
for k in [2, 3, 5]:
    add(M, 'Calculus (engineering)', f'What is the limit of sin({k}x)/x as x → 0?', k, [1, 0, F(1, k)], f'sin({k}x)/x = {k} × sin({k}x)/({k}x) → {k} × 1 = {k}.', 'E')
for a, b in [(1, 6), (2, 12), (3, 27)]:
    # minimum of a x^2 - b x : x = b/(2a)
    x = F(b, 2 * a); v = a * x * x - b * x
    add(M, 'Calculus (engineering)', f'What is the minimum value of f(x) = {a if a > 1 else ""}x² − {b}x?', n(v), [n(x), n(-v), n(v - 1)], f'f\'(x) = 0 at x = {n(x)}; f({n(x)}) = {n(v)}.', 'M')

# Differential equations
for o, d in [('d²y/dx² + 3(dy/dx)³ + y = 0', (2, 1)), ('(dy/dx)² + 4y = x', (1, 2)), ('d³y/dx³ + (d²y/dx²)² = 0', (3, 1))]:
    add(M, 'Differential equations', f'What are the order and degree of {o}?', f'Order {d[0]}, degree {d[1]}', [f'Order {d[1]}, degree {d[0]}', f'Order {d[0]}, degree {d[1] + 1}', f'Order {d[0] + 1}, degree {d[1]}'],
        'Order is the highest derivative; degree is the power of that highest derivative.', 'M')

# Geometry (school level, NDA/CDS)
for nn in [5, 6, 8, 10, 12]:
    add(M, 'Geometry', f'What is each interior angle of a regular polygon with {nn} sides?', f'{n(F(180 * (nn - 2), nn))}°', [f'{n(F(360, nn))}°', f'{180 * (nn - 2)}°', f'{n(F(180 * (nn - 2), nn) + 10)}°'],
        f'Each interior angle = (n − 2) × 180° ÷ n = {n(F(180 * (nn - 2), nn))}°.', 'E')
for a in [35, 60, 70]:
    add(M, 'Geometry', f'An angle in a semicircle is how many degrees, and what is the angle at the centre subtended by an arc that subtends {a}° at the circumference?', f'90° and {2 * a}°',
        [f'90° and {a}°', f'180° and {2 * a}°', f'60° and {2 * a}°'], f'The angle in a semicircle is 90°; the angle at the centre is twice that at the circumference: {2 * a}°.', 'M')

_P = json.load(open(__file__.rsplit('/', 2)[0] + '/questions.json'))
_seen = {' '.join(p['q'].lower().split()) for p in _P}
out = []
for q in Q:
    k = ' '.join(q['q'].lower().split())
    if k not in _seen: _seen.add(k); out.append(q)
Q = out
if __name__ == '__main__':
    print(json.dumps(Q, ensure_ascii=False, indent=1))
    import sys, collections; print(len(Q), collections.Counter(q['topic'] for q in Q), file=sys.stderr)
