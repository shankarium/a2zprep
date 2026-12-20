"""Bank exams 2x batch (A2Z Prep, original): IBPS Clerk mains level. Run: python3 tools/pool/new/bank_x2.py > tools/pool/new/bank_x2.json
Numerical and reasoning answers are computed here."""
import json, random, math, re, itertools
from fractions import Fraction as F
random.seed(20261227)
Q = []
QA, RE, EN, GA = 'Quantitative Aptitude', 'Reasoning', 'English', 'General Awareness'


def n(x):
    x = F(x)
    if x.denominator == 1: return f'{x.numerator:,}'
    return f'{float(x):,.2f}'.rstrip('0').rstrip('.')


def add(subject, topic, q, right, wrong, m, level='M', sec=None):
    opts = [str(right)]
    for w in [str(w) for w in wrong]:
        k = 1
        while w in opts:
            mt = re.search(r'\d[\d,]*(\.\d+)?', w); assert mt, (q, w)
            b = F(mt.group(0).replace(',', '')); w = w[:mt.start()] + n(b + k * (10 ** max(0, len(str(int(b))) - 2))) + w[mt.end():]; k += 1
        opts.append(w)
    assert len(opts) == 4 and len(set(opts)) == 4, (q, opts)
    random.shuffle(opts)
    d = dict(subject=subject, topic=topic, q=q, o=opts, a=opts.index(str(right)), m=m, level=level)
    d['_sec'] = sec or subject
    Q.append(d)

# ---------------- Quantitative Aptitude ----------------
# Data interpretation: one table, several questions each
DI = [('Mobiles sold (in thousands) by five shops in two years', ['P', 'Q', 'R', 'S', 'T'], [[42, 36, 55, 48, 30], [50, 45, 44, 60, 39]], ['2025', '2026']),
      ('Number of students (in hundreds) enrolled in five colleges', ['A', 'B', 'C', 'D', 'E'], [[24, 30, 18, 36, 27], [30, 27, 24, 45, 33]], ['Arts', 'Science'])]
for title, rows, cols, cn in DI:
    tbl = f'{title}: ' + '; '.join(f'{r}: {cn[0]} {cols[0][i]}, {cn[1]} {cols[1][i]}' for i, r in enumerate(rows)) + '.'
    t1, t2 = cols
    i = random.randrange(5)
    pct = F(t2[i] - t1[i], t1[i]) * 100
    add(QA, 'Data interpretation', f'{tbl} What is the percentage change for {rows[i]} from {cn[0]} to {cn[1]}?', f'{n(abs(pct))}% {"increase" if pct > 0 else "decrease"}',
        [f'{n(abs(pct) + 5)}% {"increase" if pct > 0 else "decrease"}', f'{n(abs(F(t2[i] - t1[i], t2[i]) * 100))}% {"increase" if pct > 0 else "decrease"}', f'{n(abs(pct))}% {"decrease" if pct > 0 else "increase"}'],
        f'({t2[i]} − {t1[i]}) ÷ {t1[i]} × 100 = {n(pct)}%.', 'M')
    s1, s2 = sum(t1), sum(t2)
    r = F(s1, s2)
    add(QA, 'Data interpretation', f'{tbl} What is the ratio of the total for {cn[0]} to the total for {cn[1]}?', f'{r.numerator} : {r.denominator}',
        [f'{r.denominator} : {r.numerator}', f'{r.numerator + 1} : {r.denominator}', f'{r.numerator} : {r.denominator + 2}'], f'Totals: {s1} and {s2}; {s1} : {s2} = {r.numerator} : {r.denominator}.', 'M')
    av = F(s2, 5)
    add(QA, 'Data interpretation', f'{tbl} What is the average for {cn[1]} across the five?', n(av), [n(F(s1, 5)), n(av + 2), n(av - F(3, 2))], f'{" + ".join(map(str, t2))} = {s2}; {s2} ÷ 5 = {n(av)}.', 'E')
    j = max(range(5), key=lambda k: t1[k] + t2[k])
    add(QA, 'Data interpretation', f'{tbl} Which one has the highest total over both?', rows[j], [x for x in rows if x != rows[j]][:3], f'{rows[j]}: {t1[j]} + {t2[j]} = {t1[j] + t2[j]}, the highest.', 'E')
    a, b = random.sample(range(5), 2)
    pc = F(t1[a] + t2[a], t1[b] + t2[b]) * 100
    add(QA, 'Data interpretation', f'{tbl} The total for {rows[a]} is what percent of the total for {rows[b]}?', f'{n(pc)}%', [f'{n(pc + 6)}%', f'{n(F(t1[b] + t2[b], t1[a] + t2[a]) * 100)}%', f'{n(pc - 4)}%'],
        f'({t1[a]} + {t2[a]}) ÷ ({t1[b]} + {t2[b]}) × 100 = {n(pc)}%.', 'M')

# quadratic comparison
REL = ['x > y', 'x < y', 'x ≥ y', 'x ≤ y', 'x = y or no relation can be established']
def rel(xs, ys):
    if all(a > b for a in xs for b in ys): return 'x > y'
    if all(a < b for a in xs for b in ys): return 'x < y'
    if all(a >= b for a in xs for b in ys): return 'x ≥ y'
    if all(a <= b for a in xs for b in ys): return 'x ≤ y'
    return 'x = y or no relation can be established'
def quad(r1, r2):
    b, c = -(r1 + r2), r1 * r2
    bx = '' if b == 0 else f' {"+" if b > 0 else "−"} {"" if abs(b) == 1 else abs(b)}x'
    return f'x²{bx} {"+" if c >= 0 else "−"} {abs(c)} = 0'
for xr, yr in [((-3, -5), (-2, -1)), ((4, 6), (2, 3)), ((2, 5), (5, 7)), ((-4, 3), (-2, 1)), ((6, 7), (-7, -6)), ((-2, -3), (-3, -4))]:
    r = rel(xr, yr)
    qx = quad(*xr); qy = quad(*yr).replace('x', 'y')
    add(QA, 'Quadratic equations', f'I. {qx}   II. {qy}   What is the relation between x and y?', r, [w for w in REL if w != r][:3],
        f'Roots: x = {xr[0]}, {xr[1]} and y = {yr[0]}, {yr[1]}; comparing every pair gives "{r}".', 'M')

# number series (missing / wrong)
for kind in range(6):
    if kind == 0: s = [7]; [s.append(s[-1] * 2 + 1) for _ in range(5)]; why = 'each term is ×2 + 1'
    elif kind == 1: s = [5]; [s.append(s[-1] + k * k) for k in range(1, 6)]; why = 'differences are 1, 4, 9, 16, 25'
    elif kind == 2: s = [3]; [s.append(s[-1] * k) for k in range(1, 6)]; why = 'multiply by 1, 2, 3, 4, 5'
    elif kind == 3: s = [120]; [s.append(s[-1] - (6 * k)) for k in range(1, 6)]; why = 'subtract 6, 12, 18, 24, 30'
    elif kind == 4: s = [2]; [s.append(s[-1] * 3 - 2) for _ in range(5)]; why = 'each term is ×3 − 2'
    else: s = [11]; [s.append(s[-1] + (k ** 3)) for k in range(1, 6)]; why = 'differences are cubes 1, 8, 27, 64, 125'
    add(QA, 'Number series', f'Find the missing term: {", ".join(map(str, s[:-1]))}, ?', n(s[-1]), [n(s[-1] + 3), n(s[-1] - 5), n(s[-1] + 10)], f'The pattern: {why}.', 'M')

# arithmetic word problems
for P, r, t in [(18000, 10, 2), (25000, 8, 2), (40000, 5, 3)]:
    ci = F(P) * (F(100 + r, 100) ** t - 1); si = F(P * r * t, 100)
    add(QA, 'Simple and compound interest', f'What is the difference between compound interest and simple interest on ₹{n(P)} at {r}% a year for {t} years?', f'₹{n(ci - si)}',
        [f'₹{n(ci - si + 20)}', f'₹{n(si)}', f'₹{n((ci - si) * 2)}'], f'CI = ₹{n(ci)}, SI = ₹{n(si)}; difference = ₹{n(ci - si)}.', 'M')
for cp, mk, d in [(800, 40, 15), (1200, 25, 12), (2500, 30, 10)]:
    sp = F(cp) * F(100 + mk, 100) * F(100 - d, 100); p = (sp - cp) / cp * 100
    add(QA, 'Profit, loss and discount', f'A shopkeeper marks an item {mk}% above its cost of ₹{n(cp)} and gives a {d}% discount. What is his profit percent?', f'{n(p)}%',
        [f'{mk - d}%', f'{n(p + 2)}%', f'{n(p - 3)}%'], f'SP = {n(cp)} × {100 + mk}/100 × {100 - d}/100 = ₹{n(sp)}; profit = {n(p)}%.', 'M')
for a, b, c in [(12, 15, 20), (10, 12, 15), (8, 12, 24)]:
    t = F(1) / (F(1, a) + F(1, b) + F(1, c))
    add(QA, 'Time and work', f'A, B and C can do a job alone in {a}, {b} and {c} days. How long will they take working together?', f'{n(t)} days', [f'{n(t + 1)} days', f'{n(F(a + b + c, 3))} days', f'{n(t * 2)} days'],
        f'Together they do 1/{a} + 1/{b} + 1/{c} = {F(1, a) + F(1, b) + F(1, c)} of the job a day, so {n(t)} days.', 'M')
for ds, us in [(18, 12), (20, 14), (24, 16)]:
    add(QA, 'Time, speed and distance', f'A boat goes {ds} km/h downstream and {us} km/h upstream. What is the speed of the stream?', f'{n(F(ds - us, 2))} km/h', [f'{n(F(ds + us, 2))} km/h', f'{ds - us} km/h', f'{n(F(ds - us, 2) + 1)} km/h'],
        f'Stream speed = ({ds} − {us}) ÷ 2 = {n(F(ds - us, 2))} km/h.', 'E')
for x, y, m in [(30, 20, 26), (40, 25, 30), (50, 30, 45)]:
    # mixture/alligation: ratio of two kinds to get mean price m
    r = F(y - m if False else m - y, x - m)
    add(QA, 'Mixture and alligation', f'In what ratio must rice at ₹{x}/kg be mixed with rice at ₹{y}/kg to get a mixture worth ₹{m}/kg?', f'{r.numerator} : {r.denominator}',
        [f'{r.denominator} : {r.numerator}', f'{r.numerator + 1} : {r.denominator}', f'{x - y} : {m}'], f'By alligation: ({m} − {y}) : ({x} − {m}) = {r.numerator} : {r.denominator}.', 'M')

# ---------------- Reasoning ----------------
for a, b, c, d in [('P', 'Q', 'R', 'S'), ('K', 'L', 'M', 'N'), ('A', 'B', 'C', 'D')]:
    add(RE, 'Inequality', f'Statement: {a} > {b} ≥ {c} = {d}. Conclusions: I. {a} > {d}  II. {d} ≤ {b}. Which follows?', 'Both I and II follow', ['Only I follows', 'Only II follows', 'Neither follows'],
        f'{a} > {b} ≥ {c} = {d} gives {a} > {d}, and {b} ≥ {d} means {d} ≤ {b}.', 'E')
    add(RE, 'Inequality', f'Statement: {a} ≥ {b} < {c} ≤ {d}. Conclusions: I. {a} > {c}  II. {d} > {b}. Which follows?', 'Only II follows', ['Only I follows', 'Both I and II follow', 'Neither follows'],
        f'{b} < {c} ≤ {d} gives {d} > {b}; {a} and {c} cannot be compared because the signs point opposite ways at {b}.', 'M')
    add(RE, 'Inequality', f'Statement: {a} < {b} = {c} ≤ {d}. Conclusions: I. {d} > {a}  II. {b} > {d}. Which follows?', 'Only I follows', ['Only II follows', 'Both I and II follow', 'Neither follows'],
        f'{a} < {b} = {c} ≤ {d} gives {d} > {a}; but {b} = {c} ≤ {d}, so {b} > {d} is not true.', 'M')
# seating: 5 people in a row facing north, solved by brute force
names = ['Asha', 'Bina', 'Chetan', 'Dev', 'Esha']
cl = [('Chetan sits in the middle.', lambda p: p.index('Chetan') == 2),
      ('Asha sits at one of the ends.', lambda p: p.index('Asha') in (0, 4)),
      ('Dev sits immediately to the right of Chetan.', lambda p: p.index('Dev') == p.index('Chetan') + 1),
      ('Bina is not next to Chetan.', lambda p: abs(p.index('Bina') - p.index('Chetan')) != 1),
      ('Asha is to the left of Bina.', lambda p: p.index('Asha') < p.index('Bina'))]
sol = [p for p in itertools.permutations(names) if all(f(p) for _, f in cl)]
assert len(sol) == 1, sol
p = sol[0]; stem = 'Five friends sit in a row facing north. ' + ' '.join(c for c, _ in cl)
add(RE, 'Seating arrangement', stem + ' Who sits at the right end?', p[4], [x for x in names if x != p[4]][:3], 'Arrangement (left to right): ' + ', '.join(p) + '.', 'M')
add(RE, 'Seating arrangement', stem + ' Who sits second from the left?', p[1], [x for x in names if x != p[1]][:3], 'Arrangement (left to right): ' + ', '.join(p) + '.', 'M')
add(RE, 'Seating arrangement', stem + ' Who sits immediately to the left of Chetan?', p[1], [x for x in names if x not in (p[1], 'Chetan')][:3], 'Arrangement (left to right): ' + ', '.join(p) + '.', 'M')
# floor puzzle
people = ['G', 'H', 'J', 'K', 'L', 'M']
cl2 = [('H lives on an even-numbered floor.', lambda f: f['H'] % 2 == 0), ('J lives immediately above H.', lambda f: f['J'] == f['H'] + 1),
       ('K lives on the top floor.', lambda f: f['K'] == 6), ('G lives below L.', lambda f: f['G'] < f['L']), ('M lives on floor 1.', lambda f: f['M'] == 1),
       ('L does not live on floor 4.', lambda f: f['L'] != 4), ('H does not live on floor 4.', lambda f: f['H'] != 4)]
sols = []
for perm in itertools.permutations(range(1, 7)):
    f = dict(zip(people, perm))
    if all(c(f) for _, c in cl2): sols.append(f)
assert len(sols) == 1, sols
f = sols[0]; inv = {v: k for k, v in f.items()}
stem = 'Six people G, H, J, K, L and M live on floors 1 (bottom) to 6 of a building, one per floor. ' + ' '.join(c for c, _ in cl2)
add(RE, 'Puzzles', stem + ' Who lives on floor 5?', inv[5], [x for x in people if x != inv[5]][:3], 'Floors 1 to 6: ' + ', '.join(inv[k] for k in range(1, 7)) + '.', 'H')
add(RE, 'Puzzles', stem + ' On which floor does G live?', str(f['G']), [str(x) for x in range(1, 7) if x != f['G']][:3], 'Floors 1 to 6: ' + ', '.join(inv[k] for k in range(1, 7)) + '.', 'H')
# coding (word-shift)
def sh(w, k): return ''.join(chr((ord(c) - 65 + k) % 26 + 65) for c in w)
for w1, w2, k in [('DEPOSIT', 'CHEQUE', 2), ('CREDIT', 'LOAN', -2), ('BRANCH', 'RUPEE', 3)]:
    add(RE, 'Coding-decoding', f'If {w1} is coded as {sh(w1, k)}, how is {w2} coded?', sh(w2, k), [sh(w2, -k), sh(w2, k + 1), sh(w2[::-1], k)],
        f'Each letter moves {abs(k)} places {"forward" if k > 0 else "back"}.', 'M')
for w in ['MONEY', 'TRADE', 'VAULT']:
    c = w[1:] + w[0]
    add(RE, 'Coding-decoding', f'If BANK is written as ANKB, how is {w} written?', c, [w[-1] + w[:-1], w[::-1], w[0] + w[2:] + w[1]], 'The first letter moves to the end.', 'E')
# syllogism (possibility type)
for a, b, c in [('banks', 'offices', 'buildings'), ('coins', 'notes', 'cards')]:
    add(RE, 'Syllogism', f'Statements: Some {a} are {b}. All {b} are {c}. Conclusions: I. Some {a} are {c}. II. All {c} are {b}. Which follows?', 'Only I follows',
        ['Only II follows', 'Both follow', 'Neither follows'], f'The {a} that are {b} are also {c}, so I follows; nothing says every {c[:-1]} is a {b[:-1]}.', 'M')
    add(RE, 'Syllogism', f'Statements: No {a} is a {b[:-1]}. Some {b} are {c}. Conclusions: I. Some {c} are not {a}. II. No {c[:-1]} is a {a[:-1]}. Which follows?', 'Only I follows',
        ['Only II follows', 'Both follow', 'Neither follows'], f'The {c} that are {b} cannot be {a}, so some {c} are not {a}; II is not certain.', 'M')

# Computer aptitude (settled facts)
COMP = [('What does "RAM" stand for?', 'Random Access Memory', ['Read Access Memory', 'Rapid Action Memory', 'Run Access Module'], 'RAM is Random Access Memory, the main working memory.'),
        ('Which key combination is commonly used to copy selected text in Windows?', 'Ctrl + C', ['Ctrl + V', 'Ctrl + X', 'Ctrl + Z'], 'Ctrl + C copies; Ctrl + V pastes.'),
        ('Which of these is an input device?', 'Scanner', ['Monitor', 'Printer', 'Speaker'], 'A scanner sends data into the computer.'),
        ('1 kilobyte (KB) is equal to how many bytes in binary measure?', '1,024', ['1,000', '512', '2,048'], '1 KB = 2¹⁰ = 1,024 bytes.'),
        ('Which memory keeps its data when the power is switched off?', 'ROM', ['RAM', 'Cache', 'Registers'], 'ROM is non-volatile.'),
        ('What does "URL" stand for?', 'Uniform Resource Locator', ['Universal Routing Link', 'Unique Resource Line', 'Uniform Remote Location'], 'A URL is the address of a resource on the web.'),
        ('Which of these is an operating system?', 'Linux', ['Oracle', 'Python', 'Chrome extension'], 'Linux is an operating system.'),
        ('What is the full form of "HTTP"?', 'HyperText Transfer Protocol', ['High Transfer Text Process', 'HyperText Transmission Program', 'Hyper Terminal Transfer Protocol'], 'HTTP is the protocol used to transfer web pages.'),
        ('Which part of the computer is called its "brain"?', 'CPU', ['Hard disk', 'Monitor', 'Keyboard'], 'The Central Processing Unit carries out instructions.'),
        ('Malicious software that demands payment to unlock files is called what?', 'Ransomware', ['Firewall', 'Spyware', 'Freeware'], 'Ransomware encrypts files and demands a ransom.')]
CT = ['Memory and storage', 'Operating system and shortcuts', 'Input/output devices', 'Memory and storage', 'Memory and storage', 'Internet and email', 'Operating system and shortcuts', 'Internet and email', 'Computer basics and history', 'Cyber security']
for (q, a, w, x), t in zip(COMP, CT): add('Computer', t, q, a, w, x, 'E', sec='Reasoning')

# ---------------- English (original sentences) ----------------
ERR = [('The manager, along with his team members, (A) / have reached (B) / the branch on time (C) / for the meeting. (D)', 'B', 'With "along with", the verb agrees with the first subject "The manager": it should be "has reached".'),
       ('Neither the cashier (A) / nor the clerks was (B) / aware of the change (C) / in the timings. (D)', 'B', 'With "neither … nor", the verb agrees with the nearer subject "clerks": "were".'),
       ('She has been working (A) / in this bank since (B) / five years and (C) / plans to stay longer. (D)', 'B', 'For a period of time use "for": "for five years".'),
       ('Each of the applicants (A) / were asked to (B) / bring two photographs (C) / and an ID card. (D)', 'B', '"Each" is singular: "was asked".'),
       ('If I would have known (A) / about the holiday, (B) / I would have (C) / planned a trip. (D)', 'A', 'In the third conditional the if-clause takes the past perfect: "If I had known".'),
       ('The number of customers (A) / visiting the branch (B) / have increased (C) / this month. (D)', 'C', '"The number of" takes a singular verb: "has increased".'),
       ('He is one of those officers (A) / who always helps (B) / the customers patiently (C) / and politely. (D)', 'B', '"Who" refers to "officers" (plural): "who always help".'),
       ('Hardly had the train (A) / left the station (B) / than it started (C) / to rain heavily. (D)', 'C', '"Hardly" is followed by "when", not "than".'),
       ('The loan was sanctioned (A) / to him after (B) / verifying of all (C) / his documents. (D)', 'C', 'Use "verifying all" or "the verification of all", not "verifying of all".'),
       ('Despite of the heavy rain, (A) / the staff reached (B) / the office (C) / on time. (D)', 'A', '"Despite" takes no "of": "Despite the heavy rain".')]
for s, ans, x in ERR:
    add(EN, 'Error spotting', f'Find the part of the sentence that has an error: {s}', ans, [c for c in 'ABCD' if c != ans][:3] if ans != 'D' else ['A', 'B', 'C'], x, 'M')
FILL = [('The bank decided to ______ the interest rate on savings accounts from next month.', 'revise', ['revive', 'reverse', 'revere'], '"Revise" means to change or update.'),
        ('Her ______ handling of the complaint impressed the customer.', 'prompt', ['prone', 'probe', 'proper'], '"Prompt" means quick and without delay.'),
        ('The committee will ______ the proposal before taking a final decision.', 'scrutinise', ['scribble', 'scatter', 'scramble'], '"Scrutinise" means to examine closely.'),
        ('Investors are ______ about putting money into risky schemes.', 'wary', ['weary', 'wavy', 'worry'], '"Wary" means cautious.'),
        ('The new policy aims to ______ the gap between rural and urban banking.', 'bridge', ['breach', 'brand', 'brush'], '"Bridge the gap" means to reduce a difference.'),
        ('The customer\'s account was ______ because of suspicious transactions.', 'frozen', ['fried', 'frozenly', 'freed'], 'An account is "frozen" when no transactions are allowed.'),
        ('Due to the strike, banking services were ______ for two days.', 'disrupted', ['dismantled', 'distributed', 'disposed'], '"Disrupted" means interrupted.'),
        ('The auditor found a ______ between the cash book and the bank statement.', 'discrepancy', ['discretion', 'distinction', 'dispensary'], '"Discrepancy" means a mismatch.')]
for s, a, w, x in FILL: add(EN, 'Fill in the blanks', s, a, w, x, 'E')
SYN = [('LUCRATIVE', 'Profitable', ['Lazy', 'Lawful', 'Loose']), ('PRUDENT', 'Sensible', ['Proud', 'Rude', 'Careless']), ('AMBIGUOUS', 'Unclear', ['Ambitious', 'Certain', 'Huge']),
       ('DILIGENT', 'Hardworking', ['Delicate', 'Idle', 'Clever']), ('CANDID', 'Frank', ['Sweet', 'Hidden', 'Shy']), ('LENIENT', 'Tolerant', ['Strict', 'Thin', 'Slow'])]
for wd, a, w in SYN: add(EN, 'Synonyms and antonyms', f'Choose the word closest in meaning to {wd}.', a, w, f'{wd.capitalize()} means {a.lower()}.', 'E')
ANT = [('SCARCE', 'Plentiful', ['Rare', 'Scared', 'Little']), ('TRANSPARENT', 'Opaque', ['Clear', 'Thin', 'Bright']), ('EXPAND', 'Contract', ['Extend', 'Grow', 'Explain']),
       ('GENUINE', 'Fake', ['Real', 'Gentle', 'General']), ('CONCEAL', 'Reveal', ['Hide', 'Cover', 'Keep'])]
for wd, a, w in ANT: add(EN, 'Synonyms and antonyms', f'Choose the word opposite in meaning to {wd}.', a, w, f'The opposite of {wd.lower()} is {a.lower()}.', 'E')
SP = [('Accommodation', ['Acommodation', 'Accomodation', 'Accommadation']), ('Receive', ['Recieve', 'Receeve', 'Riceive']), ('Guarantee', ['Gaurantee', 'Guarentee', 'Garantee']),
      ('Necessary', ['Neccessary', 'Necesary', 'Neccesary']), ('Entrepreneur', ['Entreprenuer', 'Enterpreneur', 'Entrepeneur'])]
for a, w in SP: add(EN, 'Spelling', 'Choose the correctly spelt word.', a, w, f'The correct spelling is "{a}".', 'E')
IDI = [('to turn over a new leaf', 'to change one\'s behaviour for the better', ['to read a new book', 'to start gardening', 'to waste time']),
       ('a blessing in disguise', 'something good that first seemed bad', ['a hidden enemy', 'a costly gift', 'a false promise']),
       ('to cut corners', 'to do something badly or cheaply to save time or money', ['to take a short route', 'to reduce prices', 'to divide equally']),
       ('to burn the midnight oil', 'to work or study late into the night', ['to waste fuel', 'to start a fire', 'to sleep early'])]
for i, a, w in IDI: add(EN, 'Idioms and phrases', f'What does the idiom "{i}" mean?', a, w, f'"{i.capitalize()}" means {a}.', 'E')

# ---------------- General / Financial Awareness (settled facts) ----------------
BA = [('Economy and banking', 'Which body regulates the securities market in India?', 'SEBI', ['RBI', 'IRDAI', 'PFRDA'], 'The Securities and Exchange Board of India regulates the securities market.'),
      ('Economy and banking', 'IRDAI regulates which sector?', 'Insurance', ['Pensions', 'Stock markets', 'Banking'], 'The Insurance Regulatory and Development Authority of India regulates insurance.'),
      ('Economy and banking', 'What does "NEFT" stand for?', 'National Electronic Funds Transfer', ['New Electronic Fund Transaction', 'National Easy Funds Transfer', 'Net Electronic Finance Transfer'], 'NEFT is a nationwide payment system run by the RBI.'),
      ('Economy and banking', 'Which payment system is meant for high-value transfers settled transaction by transaction in real time?', 'RTGS', ['NEFT', 'IMPS', 'ECS'], 'Real Time Gross Settlement settles each transaction individually in real time.'),
      ('Economy and banking', 'Which organisation operates UPI in India?', 'NPCI', ['RBI', 'SBI', 'SEBI'], 'The National Payments Corporation of India operates UPI.'),
      ('Economy and banking', 'A loan whose principal or interest remains overdue for more than 90 days is generally classified as what?', 'Non-performing asset', ['Standard asset', 'Current account', 'Fixed asset'], 'Under RBI norms a loan becomes an NPA after 90 days overdue.'),
      ('Economy and banking', 'The rate at which the RBI lends short-term funds to banks against government securities is called what?', 'Repo rate', ['Reverse repo rate', 'Bank rate', 'CRR'], 'The repo rate is the RBI\'s main policy rate for lending to banks.'),
      ('Economy and banking', 'The share of deposits that banks must keep with the RBI as cash is called what?', 'Cash Reserve Ratio', ['Statutory Liquidity Ratio', 'Repo rate', 'Capital adequacy ratio'], 'CRR is kept as cash balances with the RBI.'),
      ('Economy and banking', 'Under SLR, banks must maintain liquid assets such as gold, cash and approved securities with whom?', 'With themselves', ['With the RBI', 'With SEBI', 'With NABARD'], 'SLR assets are maintained by banks themselves.'),
      ('Economy and banking', 'Which scheme, launched in 2014, aims at a bank account for every household?', 'Pradhan Mantri Jan Dhan Yojana', ['Atal Pension Yojana', 'Mudra Yojana', 'Stand-Up India'], 'PMJDY was launched on 28 August 2014 for financial inclusion.'),
      ('Economy and banking', 'MUDRA loans are given to whom?', 'Micro and small non-farm enterprises', ['Large industries', 'Foreign companies', 'State governments'], 'MUDRA supports micro and small business units.'),
      ('Economy and banking', 'What is the full form of "KYC"?', 'Know Your Customer', ['Keep Your Cash', 'Know Your Credit', 'Key Your Code'], 'KYC is the process banks use to verify customer identity.'),
      ('Economy and banking', 'Which bank is the largest public sector bank in India?', 'State Bank of India', ['Punjab National Bank', 'Bank of Baroda', 'Canara Bank'], 'SBI is India\'s largest public sector bank.'),
      ('Economy and banking', 'Where is the headquarters of the Asian Development Bank?', 'Manila', ['Tokyo', 'Beijing', 'New Delhi'], 'ADB is headquartered in Manila, Philippines.'),
      ('Economy and banking', 'Where is the headquarters of the International Monetary Fund?', 'Washington, D.C.', ['Geneva', 'New York', 'Paris'], 'The IMF is headquartered in Washington, D.C.'),
      ('Economy and banking', 'Regional Rural Banks were set up in India in which year?', '1975', ['1969', '1982', '1991'], 'RRBs were set up from 2 October 1975.'),
      ('Economy and banking', 'In which year were 14 major banks nationalised in India?', '1969', ['1955', '1980', '1991'], '14 banks were nationalised on 19 July 1969.'),
      ('Economy and banking', 'A cheque presented after how many months from its date becomes stale?', '3 months', ['6 months', '1 month', '12 months'], 'A cheque is valid for three months from its date.'),
      ('Economy and banking', 'Deposit insurance in India is provided by which body?', 'DICGC', ['SEBI', 'LIC', 'NABARD'], 'The Deposit Insurance and Credit Guarantee Corporation, an RBI subsidiary, insures deposits.'),
      ('Economy and banking', 'Which type of account usually allows unlimited transactions and is meant for businesses?', 'Current account', ['Savings account', 'Recurring deposit', 'Fixed deposit'], 'Current accounts suit businesses with frequent transactions.'),
      ('Economy and banking', 'The Basel norms relate to what?', 'Capital adequacy of banks', ['Foreign trade', 'Income tax', 'Stock exchange listing'], 'Basel norms set minimum capital standards for banks.'),
      ('Economy and banking', 'Who signs the currency notes of ₹10 and above in India?', 'RBI Governor', ['Finance Secretary', 'Finance Minister', 'President'], 'Notes of ₹2 and above issued by the RBI carry the Governor\'s signature.'),
      ('Economy and banking', 'NABARD was established in which year?', '1982', ['1969', '1975', '1990'], 'NABARD was set up on 12 July 1982.'),
      ('Economy and banking', 'SIDBI mainly finances which sector?', 'Micro, small and medium enterprises', ['Agriculture', 'Housing', 'Exports only'], 'SIDBI is the principal financial institution for MSMEs.'),
      ('Economy and banking', 'What does "CIBIL" mainly provide?', 'Credit scores and reports', ['Insurance cover', 'Foreign exchange', 'Pension accounts'], 'TransUnion CIBIL is a credit information company.'),
      ('Economy and banking', 'Which ministry presents the Union Budget?', 'Ministry of Finance', ['NITI Aayog', 'Ministry of Commerce', 'RBI'], 'The Finance Minister presents the Union Budget in Parliament.'),
      ('Economy and banking', 'The headquarters of the World Bank is in which city?', 'Washington, D.C.', ['New York', 'Geneva', 'London'], 'The World Bank Group is headquartered in Washington, D.C.'),
      ('Economy and banking', 'Which scheme provides pension to workers in the unorganised sector based on their contribution, launched in 2015?', 'Atal Pension Yojana', ['PM Kisan', 'Jan Dhan Yojana', 'Ujjwala'], 'Atal Pension Yojana was launched in 2015.'),
      ('Economy and banking', 'What is the full form of "MCLR"?', 'Marginal Cost of Funds based Lending Rate', ['Minimum Credit Lending Rate', 'Market Cost Linked Rate', 'Monetary Credit Loan Ratio'], 'MCLR was introduced by the RBI in 2016.'),
      ('Economy and banking', 'Which instrument is a negotiable instrument under the Negotiable Instruments Act, 1881?', 'Cheque', ['Passport', 'Aadhaar card', 'PAN card'], 'Cheques, promissory notes and bills of exchange are negotiable instruments.'),
      ('Ancient, medieval and modern history', 'Who was the first Indian Governor of the Reserve Bank of India?', 'C. D. Deshmukh', ['Osborne Smith', 'Manmohan Singh', 'B. Rama Rau'], 'Sir C. D. Deshmukh became the first Indian Governor in 1943.'),
      ('Indian and world geography', 'Which is the currency of Japan?', 'Yen', ['Yuan', 'Won', 'Ringgit'], 'Japan\'s currency is the yen.'),
      ('Indian and world geography', 'Which is the currency of Bangladesh?', 'Taka', ['Rupee', 'Ngultrum', 'Kyat'], 'Bangladesh uses the taka.'),
      ('Indian and world geography', 'What is the capital of Australia?', 'Canberra', ['Sydney', 'Melbourne', 'Perth'], 'Canberra is Australia\'s capital.'),
      ('Indian polity and Constitution', 'Which Article of the Constitution deals with the Annual Financial Statement (Budget)?', 'Article 112', ['Article 110', 'Article 280', 'Article 266'], 'Article 112 requires the annual financial statement to be laid before Parliament.'),
      ('Indian polity and Constitution', 'A Money Bill can be introduced only in which House?', 'Lok Sabha', ['Rajya Sabha', 'Either House', 'A joint sitting'], 'Under Article 109, Money Bills are introduced only in the Lok Sabha.')]
for t, q, a, w, x in BA: add(GA, t, q, a, w, x, 'E')

_P = json.load(open(__file__.rsplit('/', 2)[0] + '/questions.json'))
_seen = {' '.join(p['q'].lower().split()) for p in _P}
out = []
for q in Q:
    k = ' '.join(q['q'].lower().split())
    if k not in _seen: _seen.add(k); out.append(q)
Q = out
if __name__ == '__main__':
    print(json.dumps(Q, ensure_ascii=False, indent=1))
    import sys, collections; print(len(Q), collections.Counter(q['subject'] for q in Q), file=sys.stderr)
