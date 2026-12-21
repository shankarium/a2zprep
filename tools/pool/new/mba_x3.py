"""XAT decision making, CMAT business awareness, extra IIT JAM and Sainik School questions (A2Z Prep, original).
Run: python3 tools/pool/new/mba_x3.py > tools/pool/new/mba_x3.json"""
import json, random, math, re
from fractions import Fraction as F
random.seed(77)
Q = []


def n(x):
    x = F(x)
    return str(x.numerator) if x.denominator == 1 else f'{x.numerator}/{x.denominator}'


def add(s, t, q, a, w, m, ex, lv='M'):
    o = [str(a)]
    for x in map(str, w):
        k = 1
        while x in o:
            mt = re.search(r'\d+', x); assert mt, (q, x)
            x = x[:mt.start()] + str(int(mt.group(0)) + k) + x[mt.end():]; k += 1
        o.append(x)
    assert len(set(o)) == 4, q
    random.shuffle(o)
    Q.append(dict(subject=s, topic=t, q=q, o=o, a=o.index(str(a)), m=m, level=lv, exams=ex))


DM = [
 ('A store manager finds that a long-serving, reliable cashier was ₹500 short in the till once, with no other lapses in ten years. What is the most appropriate first step?', 'Talk to the cashier privately to understand what happened before deciding anything', ['Dismiss the cashier immediately to set an example', 'Ignore it because the amount is small', 'Announce the shortage to all staff'], 'Fair process first: hear the employee, check the facts, then act proportionately.'),
 ('A start-up can either launch a product now with a known minor defect or delay three months to fix it, losing first-mover advantage. Customers\' safety is not affected. Which is the most balanced decision?', 'Launch with clear disclosure and a committed free fix, while monitoring feedback', ['Hide the defect and launch', 'Cancel the product entirely', 'Delay indefinitely until it is perfect'], 'Transparency protects trust while capturing the market; safety is not at stake.'),
 ('A team leader must choose between two equally qualified candidates for promotion: one is a close friend. What should the leader do?', 'Declare the conflict of interest and let an independent panel decide', ['Promote the friend quietly', 'Promote the other candidate to avoid gossip without telling anyone', 'Postpone the promotion forever'], 'Disclosing a conflict and recusing keeps the process fair.'),
 ('A factory can save 20% on costs by moving waste disposal to a cheaper contractor whose methods are unclear. What should management do first?', 'Verify that the contractor meets environmental laws before deciding', ['Sign the contract at once to save money', 'Stop production', 'Ask workers to vote'], 'Legal and environmental compliance must be confirmed before cost savings.'),
 ('A customer posts an angry but partly false review about a restaurant. The best response is to:', 'Reply politely, correct the facts calmly and invite the customer to discuss the issue', ['Delete the review and block the customer', 'Reply angrily point by point', 'Post fake positive reviews'], 'A calm, factual and courteous reply protects reputation and may resolve the complaint.'),
 ('Sales targets are being met only because one salesperson offers unauthorised discounts. The manager should:', 'Stop the practice, address it with the salesperson and review the pricing policy', ['Reward the salesperson for meeting targets', 'Ignore it while targets are met', 'Fire the whole sales team'], 'Unauthorised discounts hurt margins and policy; correct behaviour and check whether the policy itself needs change.'),
 ('A village cooperative has funds for either a new school building or a clean drinking water system. Children currently fall ill often from contaminated water. What is the better priority?', 'The drinking water system, since illness also keeps children out of school', ['The school building, since education is always first', 'Split the money so neither project is finished', 'Keep the money unused'], 'Safe water addresses a basic need and also improves school attendance.'),
 ('An employee finds a calculation error in a report already sent to a client that understates costs by 2%. The best action is to:', 'Inform the manager and send the client a corrected report with an explanation', ['Say nothing, since the error is small', 'Wait to see if the client notices', 'Blame a colleague'], 'Prompt, honest correction preserves credibility.'),
 ('A manager can either lay off 10% of staff or cut everyone\'s salary by 5% for six months to survive a temporary downturn. Most employees prefer to keep jobs. Which option best balances fairness and morale?', 'A temporary, transparent, across-the-board salary cut with a review date', ['Immediate layoffs without consultation', 'Cutting only junior staff salaries', 'Doing nothing until the company fails'], 'Shared, time-bound sacrifice with communication protects jobs and morale in a temporary downturn.'),
 ('A supplier offers a purchase manager an expensive gift during contract negotiations. The manager should:', 'Politely decline and follow the company\'s gift policy', ['Accept it privately', 'Accept it and give a larger order', 'Ask for cash instead'], 'Gifts during negotiations create a conflict of interest.'),
 ('In a group project, one member does almost no work but the group fears conflict. The most constructive step is to:', 'Discuss tasks and deadlines openly, then involve the guide if nothing changes', ['Do the work silently and complain later', 'Remove the member\'s name without telling anyone', 'Abandon the project'], 'Clear expectations first, escalation if needed.'),
 ('A hospital has one ventilator and two patients needing it equally. Which approach is ethically most defensible?', 'Use pre-agreed medical criteria applied consistently by a committee', ['Give it to the richer patient', 'Give it to the patient who arrived with a VIP reference', 'Toss a coin without any medical review'], 'Transparent, consistent medical criteria are fairest in scarcity.'),
]
for q, a, w, m in DM: add('Reasoning', 'Decision making', q, a, w, m, ['XAT', 'CMAT'], 'M')

BA = [
 ('Which body regulates the securities market in India?', 'SEBI', ['RBI', 'IRDAI', 'NABARD'], 'The Securities and Exchange Board of India regulates securities markets.'),
 ('The repo rate is the rate at which:', 'the RBI lends short-term funds to commercial banks', ['banks lend to the public', 'the RBI borrows from banks', 'the government borrows abroad'], 'Repo is RBI\'s lending rate against securities; reverse repo/SDF is for absorbing funds.'),
 ('GST in India was introduced on:', '1 July 2017', ['1 April 2016', '8 November 2016', '1 January 2018'], 'GST came into force on 1 July 2017.'),
 ('Which organisation publishes the World Economic Outlook?', 'International Monetary Fund', ['World Bank', 'World Trade Organization', 'United Nations Development Programme'], 'The IMF publishes the World Economic Outlook.'),
 ('Which organisation publishes the Human Development Index?', 'UNDP', ['IMF', 'World Bank', 'WTO'], 'The United Nations Development Programme publishes the HDI.'),
 ('The headquarters of the World Trade Organization is in:', 'Geneva', ['New York', 'Washington DC', 'Paris'], 'The WTO is based in Geneva.'),
 ('Which Indian company founded by Narayana Murthy and others is headquartered in Bengaluru?', 'Infosys', ['Wipro', 'TCS', 'HCLTech'], 'Infosys was founded in 1981 and is based in Bengaluru.'),
 ('The tagline "Connecting People" belonged to:', 'Nokia', ['Samsung', 'Motorola', 'Airtel'], '"Connecting People" was Nokia\'s long-time slogan.'),
 ('A market with a single seller and many buyers is called:', 'monopoly', ['oligopoly', 'perfect competition', 'monopsony'], 'Monopoly: one seller. Monopsony: one buyer.'),
 ('The "4 Ps" of marketing are product, price, place and:', 'promotion', ['profit', 'people only', 'planning'], 'The classic marketing mix is product, price, place and promotion.'),
 ('SWOT analysis stands for strengths, weaknesses, opportunities and:', 'threats', ['targets', 'trends', 'tactics'], 'SWOT = Strengths, Weaknesses, Opportunities, Threats.'),
 ('Which index tracks 30 large companies listed on the Bombay Stock Exchange?', 'Sensex', ['Nifty 50', 'Nasdaq', 'Dow Jones'], 'The S&P BSE Sensex has 30 stocks; Nifty 50 is NSE\'s index.'),
 ('UPI in India is operated by:', 'National Payments Corporation of India', ['State Bank of India', 'SEBI', 'Ministry of Finance directly'], 'NPCI runs UPI, RuPay and other retail payment systems.'),
 ('"Make in India" was launched in:', '2014', ['2010', '2016', '2019'], 'The Make in India initiative was launched in September 2014.'),
 ('Which document shows a company\'s assets, liabilities and equity at a point in time?', 'Balance sheet', ['Income statement', 'Cash flow statement', 'Annual budget'], 'The balance sheet is a snapshot of financial position.'),
]
for q, a, w, m in BA: add('General Awareness', 'Business awareness', q, a, w, m, ['CMAT', 'XAT'], 'M')

JAMQ = [
 ('Mathematics', 'Real analysis', 'Which of these sets is countable?', 'The set of rational numbers', ['The set of real numbers', 'The interval [0, 1]', 'The set of irrational numbers'], 'Rationals can be listed as a sequence; reals and intervals are uncountable.'),
 ('Mathematics', 'Real analysis', 'A continuous function on a closed and bounded interval [a, b] is always:', 'bounded and attains its maximum and minimum', ['differentiable', 'monotonic', 'periodic'], 'This is the extreme value theorem.'),
 ('Mathematics', 'Real analysis', 'Which sequence converges?', 'aₙ = 1/n', ['aₙ = (−1)ⁿ', 'aₙ = n', 'aₙ = n²/(n + 1)'], '1/n → 0; the others oscillate or diverge.'),
 ('Mathematics', 'Real analysis', 'What is lim (n→∞) (1 + 1/n)ⁿ?', 'e', ['1', '∞', '0'], 'This standard limit defines e ≈ 2.718.'),
 ('Mathematics', 'Real analysis', 'The function f(x) = |x| at x = 0 is:', 'continuous but not differentiable', ['differentiable but not continuous', 'neither continuous nor differentiable', 'continuous and differentiable'], 'Left derivative −1, right derivative +1, so no derivative at 0.'),
 ('Mathematics', 'Linear algebra', 'If A is a 3 × 3 matrix with rank 2, the dimension of its null space is:', '1', ['0', '2', '3'], 'Rank–nullity: nullity = 3 − 2 = 1.'),
 ('Mathematics', 'Linear algebra', 'The determinant of an orthogonal matrix is:', '+1 or −1', ['always 0', 'always 2', 'any real number'], 'AᵀA = I gives (det A)² = 1.'),
 ('Mathematics', 'Linear algebra', 'Eigenvalues of a real symmetric matrix are always:', 'real', ['purely imaginary', 'zero', 'negative'], 'The spectral theorem guarantees real eigenvalues.'),
 ('Mathematics', 'Group theory', 'By Lagrange\'s theorem, the order of a subgroup of a finite group:', 'divides the order of the group', ['equals the order of the group', 'is always prime', 'is always 2'], 'Lagrange: |H| divides |G|.'),
 ('Mathematics', 'Group theory', 'Every group of prime order is:', 'cyclic', ['non-abelian', 'of order 2 only', 'infinite'], 'A group of prime order p is generated by any non-identity element.'),
 ('Mathematics', 'Differential equations', 'The order and degree of (d²y/dx²)³ + (dy/dx)⁴ + y = 0 are:', 'order 2, degree 3', ['order 3, degree 2', 'order 2, degree 4', 'order 4, degree 3'], 'Highest derivative is second order; its power is 3.'),
 ('Mathematics', 'Differential equations', 'The equation y″ + 4y = 0 has general solution:', 'y = A cos 2x + B sin 2x', ['y = Ae²ˣ + Be⁻²ˣ', 'y = A + Bx', 'y = Ae⁴ˣ'], 'Auxiliary equation m² + 4 = 0 gives m = ±2i.'),
 ('Mathematics', 'Integral calculus', 'The value of ∫₀^∞ e^(−x) dx is:', '1', ['0', '∞', 'e'], '[−e^(−x)] from 0 to ∞ = 0 − (−1) = 1.'),
 ('Mathematics', 'Integral calculus', 'The value of ∫₀^π sin x dx is:', '2', ['0', '1', 'π'], '[−cos x] from 0 to π = 1 + 1 = 2.'),
 ('Physics', 'Classical mechanics', 'For a central force, which quantity is always conserved?', 'Angular momentum', ['Linear momentum', 'Kinetic energy only', 'Speed'], 'Central forces exert no torque about the centre.'),
 ('Physics', 'Classical mechanics', 'The escape velocity from Earth\'s surface is about:', '11.2 km/s', ['7.9 km/s', '3 km/s', '42 km/s'], 'v = √(2gR) ≈ 11.2 km/s.'),
 ('Physics', 'Classical mechanics', 'The Lagrangian of a system is defined as:', 'kinetic energy minus potential energy', ['kinetic energy plus potential energy', 'total momentum', 'potential energy minus kinetic energy'], 'L = T − V; the Hamiltonian is usually T + V.'),
 ('Physics', 'Thermal physics', 'In an adiabatic process:', 'no heat is exchanged with the surroundings', ['temperature remains constant', 'pressure remains constant', 'volume remains constant'], 'Adiabatic means Q = 0.'),
 ('Physics', 'Thermal physics', 'The entropy of an isolated system in a spontaneous process:', 'increases', ['decreases', 'stays zero', 'becomes negative'], 'Second law of thermodynamics.'),
 ('Physics', 'Solid state and electronics', 'An intrinsic semiconductor at absolute zero behaves as:', 'an insulator', ['a conductor', 'a superconductor', 'a p-type semiconductor'], 'At 0 K no electrons are in the conduction band.'),
 ('Physics', 'Solid state and electronics', 'A Zener diode is mainly used as a:', 'voltage regulator', ['rectifier only', 'amplifier', 'oscillator'], 'In reverse breakdown it holds a steady voltage.'),
 ('Physics', 'Solid state and electronics', 'In a p-type semiconductor the majority charge carriers are:', 'holes', ['electrons', 'protons', 'neutrons'], 'Acceptor impurities create holes.'),
 ('Physics', 'Waves and optics', 'The speed of a wave of frequency 500 Hz and wavelength 0.66 m is:', '330 m/s', ['500 m/s', '0.66 m/s', '758 m/s'], 'v = fλ = 500 × 0.66 = 330 m/s.'),
 ('Physics', 'Waves and optics', 'Polarisation of light shows that light is a:', 'transverse wave', ['longitudinal wave', 'stream of particles only', 'sound wave'], 'Only transverse waves can be polarised.'),
]
for s, t, q, a, w, m in JAMQ: add(s, t, q, a, w, m, ['JAM'], 'M')

R = random.Random(9)
for _ in range(12):
    a_, b_ = R.randint(12, 99), R.randint(12, 99)
    add('Mathematics', 'Arithmetic (school)', f'What is {a_} × {b_}?', a_ * b_, [a_ * b_ + 10, a_ * b_ - a_, a_ * b_ + b_], f'{a_} × {b_} = {a_ * b_}.', ['AISSEE'], 'E')
for _ in range(8):
    p, q_ = R.choice([(3, 4), (2, 5), (5, 8), (7, 10)]); tot = R.choice([200, 400, 800])
    add('Mathematics', 'Fractions (school)', f'What is {p}/{q_} of {tot}?', n(F(p, q_) * tot), [n(F(q_, p) * tot), n(F(p, q_) * tot + 10), n(F(1, q_) * tot)], f'{p}/{q_} × {tot} = {n(F(p, q_) * tot)}.', ['AISSEE'], 'E')
for _ in range(8):
    sp = R.choice([40, 50, 60, 72]); t = R.choice([2, 3, 4, 5])
    add('Mathematics', 'Speed (school)', f'A bus travels at {sp} km/h for {t} hours. How far does it go?', f'{sp * t} km', [f'{sp + t} km', f'{sp * t + 20} km', f'{sp // t} km'], f'Distance = speed × time = {sp} × {t} = {sp * t} km.', ['AISSEE'], 'E')
for nm, ans, w, m in [
    ('Which is the smallest prime number?', '2', ['1', '3', '0'], '2 is the only even prime and the smallest prime.'),
    ('How many sides does a hexagon have?', '6', ['5', '7', '8'], 'Hexa means six.'),
    ('What is the sum of the angles of a quadrilateral?', '360°', ['180°', '270°', '540°'], 'A quadrilateral splits into two triangles: 2 × 180° = 360°.'),
    ('Which number is divisible by both 3 and 4?', '84', ['74', '86', '94'], '84 = 12 × 7, divisible by 3 and 4.'),
    ('What is the Roman numeral for 49?', 'XLIX', ['IL', 'XXXXIX', 'LIX'], '49 = 40 (XL) + 9 (IX).'),
    ('How many millimetres make one metre?', '1000', ['100', '10', '10000'], '1 m = 100 cm = 1000 mm.'),
]:
    add('Mathematics', 'Number sense (school)', nm, ans, w, m, ['AISSEE'], 'E')
print(json.dumps(Q, ensure_ascii=False, indent=0))
