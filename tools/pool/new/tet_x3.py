"""HTET and UPTET 3x batch (A2Z Prep, original questions).
Run: python3 tools/pool/new/tet_x3.py > tools/pool/new/tet_x3.json"""
import json, random, re
from fractions import Fraction as F
random.seed(20261221)
Q = []
CDP, GA, EN, MA, HI = 'Child Development & Pedagogy', 'General Awareness', 'English', 'Mathematics', 'General Hindi'
BOTH = ['HTET', 'UPTET']


def n(x):
    x = F(x)
    return str(x.numerator) if x.denominator == 1 else f'{float(x):.2f}'.rstrip('0').rstrip('.')


def add(s, t, q, right, wrong, m, lv='M', exams=BOTH):
    opts = [str(right)]
    for w in map(str, wrong):
        k = 1
        while w in opts:
            mt = re.search(r'\d+', w); assert mt, (q, w)
            w = w[:mt.start()] + str(int(mt.group(0)) + k) + w[mt.end():]; k += 1
        opts.append(w)
    assert len(set(opts)) == 4, (q, opts)
    random.shuffle(opts)
    Q.append(dict(subject=s, topic=t, q=q, o=opts, a=opts.index(str(right)), m=m, level=lv, exams=exams))


# ---------- Child development and pedagogy ----------
C = [
 ('Piaget and Vygotsky', 'A child of 4 says the sun follows her because it wants to play with her. Piaget would call this:', 'animism', ['conservation', 'reversibility', 'seriation'], 'Pre-operational children (about 2–7 years) often give life and feelings to objects; Piaget called this animism.'),
 ('Piaget and Vygotsky', 'A child understands that 200 ml of water is the same amount in a tall glass and a wide bowl. This shows:', 'conservation', ['egocentrism', 'centration', 'animism'], 'Conservation, the idea that quantity stays the same when shape changes, develops in the concrete operational stage.'),
 ('Piaget and Vygotsky', 'In Piaget\'s theory, fitting new information into an existing scheme without changing it is called:', 'assimilation', ['accommodation', 'equilibration', 'adaptation of the environment'], 'Assimilation uses an existing scheme; accommodation changes the scheme to fit new experience.'),
 ('Piaget and Vygotsky', 'In Piaget\'s theory, changing an existing scheme to fit a new experience is called:', 'accommodation', ['assimilation', 'scaffolding', 'imitation'], 'Accommodation modifies or creates a scheme when the old one does not fit.'),
 ('Piaget and Vygotsky', 'According to Piaget, a child of 8 is usually in which stage?', 'Concrete operational', ['Pre-operational', 'Sensorimotor', 'Formal operational'], 'The concrete operational stage is roughly 7 to 11 years.'),
 ('Piaget and Vygotsky', 'A teacher gives step-by-step hints and slowly withdraws them as the child becomes able to work alone. This is:', 'scaffolding', ['reinforcement', 'rote learning', 'conditioning'], 'Scaffolding, linked with Vygotsky\'s ideas, is temporary support that is removed as competence grows.'),
 ('Piaget and Vygotsky', 'Vygotsky believed that a child\'s private speech (talking to oneself) mainly helps to:', 'guide and regulate thinking', ['show egocentrism only', 'attract attention', 'replace social speech'], 'For Vygotsky, private speech is a tool that helps children plan and control their actions.'),
 ('Piaget and Vygotsky', 'For Vygotsky, the most important driver of cognitive development is:', 'social interaction and culture', ['biological maturation alone', 'rewards and punishment', 'heredity alone'], 'Vygotsky\'s sociocultural theory stresses learning through interaction with more knowledgeable others.'),
 ('Piaget and Vygotsky', '"More Knowledgeable Other" (MKO) in Vygotsky\'s theory can be:', 'a teacher, parent, peer or even a book or computer', ['only an adult teacher', 'only a parent', 'only an older sibling'], 'Anyone or anything with greater skill on the task can act as the MKO.'),
 ('Kohlberg and Erikson', 'In Kohlberg\'s theory, a child who obeys rules only to avoid punishment is at which level?', 'Pre-conventional', ['Conventional', 'Post-conventional', 'Universal ethical'], 'At the pre-conventional level, morality is judged by punishment and reward.'),
 ('Kohlberg and Erikson', 'In Kohlberg\'s theory, the "good boy–good girl" orientation belongs to which level?', 'Conventional', ['Pre-conventional', 'Post-conventional', 'Sensorimotor'], 'Stage 3, seeking approval of others, is part of the conventional level.'),
 ('Kohlberg and Erikson', 'Kohlberg studied moral reasoning mainly by asking people to respond to:', 'moral dilemmas such as the Heinz dilemma', ['intelligence tests', 'personality inventories', 'reaction-time tasks'], 'He presented dilemmas and analysed the reasoning, not just the answer.'),
 ('Kohlberg and Erikson', 'According to Erikson, the main conflict of the primary school years (about 6–12) is:', 'industry versus inferiority', ['trust versus mistrust', 'identity versus role confusion', 'intimacy versus isolation'], 'Children in school age either develop a sense of competence (industry) or feel inferior.'),
 ('Kohlberg and Erikson', 'Erikson\'s stage of adolescence is:', 'identity versus role confusion', ['industry versus inferiority', 'autonomy versus shame and doubt', 'generativity versus stagnation'], 'Adolescents work out who they are; failure leads to role confusion.'),
 ('Learning theories', 'In Pavlov\'s experiment, the bell that comes to produce salivation after pairing with food is the:', 'conditioned stimulus', ['unconditioned stimulus', 'unconditioned response', 'neutral response'], 'The bell was neutral at first; after pairing with food it became a conditioned stimulus.'),
 ('Learning theories', 'Taking away an unpleasant thing to increase a behaviour is called:', 'negative reinforcement', ['punishment', 'positive reinforcement', 'extinction'], 'Negative reinforcement removes something unpleasant, so the behaviour becomes more likely.'),
 ('Learning theories', 'Köhler\'s experiments with chimpanzees (Sultan) are linked to learning by:', 'insight', ['trial and error', 'classical conditioning', 'imitation'], 'Köhler showed sudden understanding of the whole problem, called insight learning.'),
 ('Learning theories', 'Thorndike\'s "law of readiness" means that learning is better when the learner is:', 'prepared and willing to act', ['punished often', 'given the answers', 'tested daily'], 'Readiness means the learner is physically and mentally prepared to respond.'),
 ('Learning theories', 'A child learns to say "thank you" after seeing her elder brother praised for it. This is mainly:', 'observational learning', ['classical conditioning', 'insight learning', 'maturation'], 'Bandura showed that children learn by watching models and the results of their actions.'),
 ('Learning and constructivism', 'In a constructivist classroom, the teacher\'s main role is that of a:', 'facilitator of learning', ['source of all knowledge', 'strict disciplinarian', 'examiner only'], 'Constructivism sees learners building knowledge; the teacher guides and supports.'),
 ('Learning and constructivism', 'Children\'s errors in a constructivist view are best treated as:', 'windows into their thinking', ['signs of laziness', 'things to be punished', 'proof of low intelligence'], 'Errors show how a child is reasoning and help the teacher plan the next step.'),
 ('Learning and constructivism', 'Which activity best fits learning by doing?', 'Children measure the length of their classroom with a rope and a scale', ['Children copy definitions from the board', 'The teacher reads a chapter aloud', 'Children memorise a table for a test'], 'Hands-on measuring lets children build the idea of length through experience.'),
 ('Intelligence', 'The Intelligence Quotient (IQ) is calculated as:', '(mental age ÷ chronological age) × 100', ['(chronological age ÷ mental age) × 100', 'mental age × chronological age', 'mental age + chronological age'], 'Stern\'s formula: IQ = MA ÷ CA × 100.'),
 ('Intelligence', 'Emotional intelligence was made popular by:', 'Daniel Goleman', ['Howard Gardner', 'Alfred Binet', 'Charles Spearman'], 'Goleman\'s 1995 book popularised the idea of emotional intelligence.'),
 ('Intelligence', 'Spearman\'s theory of intelligence is known as the:', 'two-factor theory (g and s)', ['multiple intelligences theory', 'triarchic theory', 'structure of intellect model'], 'Spearman proposed a general factor (g) and specific factors (s).'),
 ('Intelligence', 'Sternberg\'s triarchic theory includes analytical, creative and:', 'practical intelligence', ['musical intelligence', 'bodily intelligence', 'naturalist intelligence'], 'Sternberg described analytical, creative and practical (contextual) intelligence.'),
 ('Multiple intelligences', 'A child who learns best through movement, sports and hands-on work shows strong:', 'bodily-kinesthetic intelligence', ['logical-mathematical intelligence', 'intrapersonal intelligence', 'musical intelligence'], 'Gardner\'s bodily-kinesthetic intelligence is skill in using the body.'),
 ('Multiple intelligences', 'A child who easily understands other people\'s feelings and works well in groups shows strong:', 'interpersonal intelligence', ['intrapersonal intelligence', 'spatial intelligence', 'linguistic intelligence'], 'Interpersonal intelligence is understanding others; intrapersonal is understanding oneself.'),
 ('Heredity and environment', 'Development follows the cephalocaudal principle, which means it proceeds:', 'from head to toe', ['from toe to head', 'from hands to the centre', 'in no fixed order'], 'Control develops first in the head region and later in the lower body.'),
 ('Heredity and environment', 'Development follows the proximodistal principle, which means it proceeds:', 'from the centre of the body outward', ['from the fingers inward', 'from the feet upward', 'randomly'], 'Children control the trunk and arms before the fingers.'),
 ('Heredity and environment', 'Which statement about development is correct?', 'It is continuous and each child develops at his or her own rate', ['It stops at age 12', 'All children develop at exactly the same speed', 'It depends only on heredity'], 'Development is lifelong, continuous and shows individual differences.'),
 ('Heredity and environment', 'Socialisation of a young child begins first in the:', 'family', ['school', 'peer group', 'mass media'], 'The family is the primary agent of socialisation.'),
 ('Inclusive education', 'Inclusive education means:', 'all children, including those with disabilities, learn together in regular schools with support', ['separate schools for children with disabilities', 'admitting only bright children', 'home schooling for slow learners'], 'Inclusion places all learners in the same classroom with the support they need.'),
 ('Inclusive education', 'A teacher of a child with low vision should mainly:', 'seat the child near the board and use large print and oral explanation', ['ask the child to sit at the back', 'excuse the child from all reading', 'send the child to another school'], 'Simple adjustments let the child take part fully.'),
 ('Inclusive education', 'The Rights of Persons with Disabilities Act was passed in:', '2016', ['1995', '2009', '2020'], 'The RPwD Act 2016 replaced the PwD Act 1995 and recognises 21 disabilities.'),
 ('Learning difficulties', 'Difficulty in reading, spelling and recognising words despite normal intelligence is called:', 'dyslexia', ['dyscalculia', 'dysgraphia', 'dyspraxia'], 'Dyslexia is a specific learning difficulty with reading.'),
 ('Learning difficulties', 'Difficulty in handwriting and putting thoughts on paper is called:', 'dysgraphia', ['dyslexia', 'dyscalculia', 'aphasia'], 'Dysgraphia affects writing.'),
 ('Learning difficulties', 'A child who is very restless, cannot sit still and is easily distracted may have:', 'ADHD (attention deficit hyperactivity disorder)', ['dyscalculia', 'autism only', 'colour blindness'], 'ADHD involves inattention, hyperactivity and impulsivity.'),
 ('Assessment', 'Continuous and Comprehensive Evaluation (CCE) assesses:', 'both scholastic and co-scholastic areas throughout the year', ['only the final written exam', 'only attendance', 'only sports'], 'CCE covers academic and non-academic growth on a regular basis.'),
 ('Assessment', 'A portfolio in assessment is:', 'a collection of a child\'s work over time showing progress', ['a single end-of-year test', 'a list of marks only', 'the teacher\'s diary'], 'Portfolios show growth across many pieces of work.'),
 ('Assessment', 'Assessment "for" learning is mainly used to:', 'find out what children have understood and improve teaching', ['declare pass or fail', 'compare schools', 'select toppers'], 'Assessment for learning is formative and guides the next step in teaching.'),
 ('Assessment', 'Which is the best example of a diagnostic test?', 'A test to find the exact steps where a child goes wrong in subtraction with borrowing', ['A test to rank the class', 'A final term exam', 'An entrance test'], 'Diagnostic tests locate specific learning difficulties.'),
 ('RTE Act and NEP 2020', 'Under the RTE Act 2009, free and compulsory education is the right of children aged:', '6 to 14 years', ['3 to 10 years', '5 to 15 years', '6 to 18 years'], 'Article 21A and the RTE Act cover children aged 6 to 14.'),
 ('RTE Act and NEP 2020', 'Under the RTE Act, private unaided schools must reserve what share of entry-class seats for disadvantaged children?', '25%', ['10%', '15%', '50%'], 'Section 12(1)(c) requires 25% of seats for children from weaker and disadvantaged groups.'),
 ('RTE Act and NEP 2020', 'The RTE Act prohibits:', 'physical punishment and mental harassment of children', ['homework', 'class tests', 'school uniforms'], 'Section 17 bans physical punishment and mental harassment.'),
 ('RTE Act and NEP 2020', 'Article 21A, which makes education a fundamental right, was added by which Constitutional Amendment?', '86th Amendment, 2002', ['42nd Amendment, 1976', '73rd Amendment, 1992', '101st Amendment, 2016'], 'The 86th Amendment inserted Article 21A.'),
 ('RTE Act and NEP 2020', 'NEP 2020 says that, wherever possible, the medium of instruction till at least Grade 5 should be:', 'the home language or mother tongue', ['English only', 'Sanskrit', 'Hindi only'], 'NEP 2020 recommends the mother tongue or local language at least till Grade 5.'),
 ('RTE Act and NEP 2020', 'Under NEP 2020, the "Foundational Stage" covers:', 'ages 3 to 8 (pre-school plus Classes 1 and 2)', ['Classes 3 to 5', 'Classes 6 to 8', 'Classes 9 to 12'], 'The 5 years of the foundational stage are 3 years of pre-school and Grades 1–2.'),
 ('RTE Act and NEP 2020', 'The National Curriculum Framework 2005 recommends that learning should be:', 'connected to life outside the school', ['based on rote memorisation', 'limited to textbooks', 'exam-centred only'], 'NCF 2005 asks for connecting knowledge to life outside school and moving away from rote learning.'),
 ('RTE Act and NEP 2020', 'NIPUN Bharat Mission aims at:', 'foundational literacy and numeracy for all children by Grade 3', ['vocational training for adults', 'free laptops for colleges', 'teacher pay revision'], 'NIPUN Bharat (2021) targets foundational literacy and numeracy by the end of Grade 3.'),
 ('Learning theories', 'Motivation that comes from the joy of the activity itself is called:', 'intrinsic motivation', ['extrinsic motivation', 'negative reinforcement', 'punishment'], 'Intrinsic motivation comes from inside the learner; prizes and marks are extrinsic.'),
 ('Learning theories', 'Which is the best way to sustain children\'s interest in a lesson?', 'Link the topic to their daily life and let them take part actively', ['Give long lectures', 'Punish those who lose attention', 'Ask them to copy notes'], 'Relevance and active participation keep attention.'),
 ('Learning and constructivism', 'Which question encourages higher-order thinking?', '"Why do you think the plant kept in the dark turned yellow?"', ['"What is the colour of a leaf?"', '"Name one plant."', '"Repeat the definition of a leaf."'], 'Why and how questions ask children to reason, not just recall.'),
 ('Heredity and environment', 'Adolescence is a period of:', 'rapid physical, emotional and social change', ['no change', 'only physical growth', 'complete stability'], 'Puberty brings physical, emotional and social changes.'),
 ('Learning difficulties', 'A "gifted" child in class is best helped by:', 'enrichment activities and challenging tasks', ['making the child repeat easy work', 'ignoring the child', 'promoting the child without study'], 'Enrichment keeps gifted children engaged and growing.'),
 ('Assessment', 'Rubrics are mainly useful for:', 'scoring open-ended work fairly using clear criteria', ['taking attendance', 'arranging seats', 'timetable making'], 'A rubric lists criteria and levels so scoring is consistent.'),
]
for t, q, a, w, m in C: add(CDP, t, q, a, w, m, 'M')

# ---------- Mathematics (computed) ----------
for a_, b_ in [(18, 24), (36, 60), (45, 75), (28, 42), (64, 96)]:
    from math import gcd
    g = gcd(a_, b_); l = a_ * b_ // g
    add(MA, 'HCF and LCM', f'What is the HCF of {a_} and {b_}?', g, [l, g * 2, g // 2 if g % 2 == 0 else g + 3], f'Prime factors give the common part {g}. HCF = {g}.', 'E')
    add(MA, 'HCF and LCM', f'What is the LCM of {a_} and {b_}?', l, [g, l * 2, a_ * b_], f'LCM = ({a_} × {b_}) ÷ HCF {g} = {l}.', 'E')
for p, x in [(25, 360), (12.5, 480), (40, 250), (15, 600), (35, 840)]:
    v = F(str(p)) * x / 100
    add(MA, 'Percentage', f'What is {n(F(str(p)))}% of {x}?', n(v), [n(v + 10), n(v * 2), n(v - 5)], f'{n(F(str(p)))}% of {x} = {n(F(str(p)))} × {x} ÷ 100 = {n(v)}.', 'E')
for cp, sp in [(400, 460), (250, 225), (800, 920), (1200, 1050), (650, 702)]:
    pct = F(sp - cp, cp) * 100
    word = 'profit' if sp > cp else 'loss'
    add(MA, 'Profit and loss', f'An item bought for ₹{cp} is sold for ₹{sp}. What is the {word} per cent?', f'{n(abs(pct))}%', [f'{n(abs(pct) + 5)}%', f'{n(abs(F(sp - cp, sp)) * 100)}%' if n(abs(F(sp - cp, sp)) * 100) != n(abs(pct)) else f'{n(abs(pct) + 2)}%', f'{n(abs(pct) * 2)}%'], f'{word.title()} = ₹{abs(sp - cp)}; {word} % = {abs(sp - cp)} ÷ {cp} × 100 = {n(abs(pct))}%.', 'M')
for P, R, T in [(5000, 8, 3), (12000, 5, 2), (8000, 6, 4), (2500, 10, 5)]:
    si = P * R * T // 100
    add(MA, 'Simple interest', f'Find the simple interest on ₹{P} at {R}% per annum for {T} years.', f'₹{si}', [f'₹{si + 200}', f'₹{P + si}', f'₹{si // T}'], f'SI = P × R × T ÷ 100 = {P} × {R} × {T} ÷ 100 = ₹{si}.', 'E')
for a_, b_, c_, d_ in [(1, 2, 1, 3), (3, 4, 1, 6), (2, 5, 3, 10), (5, 6, 2, 9), (7, 8, 1, 4)]:
    s = F(a_, b_) + F(c_, d_)
    add(MA, 'Fractions and decimals', f'What is {a_}/{b_} + {c_}/{d_}?', f'{s.numerator}/{s.denominator}' if s.denominator > 1 else str(s.numerator), [f'{a_ + c_}/{b_ + d_}', f'{s.numerator + 1}/{s.denominator}', f'{s.numerator}/{s.denominator + 2}'], f'Use the LCM of {b_} and {d_} as the common denominator: the sum is {s.numerator}/{s.denominator}.', 'E')
for d in ['0.25', '0.6', '0.125', '1.75', '0.04']:
    f_ = F(d)
    add(MA, 'Fractions and decimals', f'Write {d} as a fraction in its lowest terms.', f'{f_.numerator}/{f_.denominator}', [f'{f_.numerator + 1}/{f_.denominator}', f'{f_.numerator}/{f_.denominator * 2}', f'{f_.denominator}/{f_.numerator}' if f_.numerator != 1 else f'{f_.numerator}/{f_.denominator + 1}'], f'{d} = {f_.numerator}/{f_.denominator} in lowest terms.', 'E')
for l_, b_ in [(12, 8), (15, 9), (20, 14), (25, 16)]:
    add(MA, 'Mensuration', f'A rectangular field is {l_} m long and {b_} m wide. What is its perimeter?', f'{2 * (l_ + b_)} m', [f'{l_ * b_} m', f'{l_ + b_} m', f'{2 * (l_ + b_) + 4} m'], f'Perimeter = 2 × (l + b) = 2 × ({l_} + {b_}) = {2 * (l_ + b_)} m.', 'E')
    add(MA, 'Mensuration', f'What is the area of a rectangle {l_} cm by {b_} cm?', f'{l_ * b_} cm²', [f'{2 * (l_ + b_)} cm²', f'{l_ * b_ + 10} cm²', f'{l_ + b_} cm²'], f'Area = l × b = {l_} × {b_} = {l_ * b_} cm².', 'E')
for s_ in [7, 9, 12]:
    add(MA, 'Mensuration', f'What is the area of a square of side {s_} cm?', f'{s_ * s_} cm²', [f'{4 * s_} cm²', f'{s_ * s_ + 7} cm²', f'{2 * s_} cm²'], f'Area = side × side = {s_ * s_} cm².', 'E')
for r in [7, 14, 21]:
    c = F(22, 7) * 2 * r
    add(MA, 'Mensuration', f'Taking π = 22/7, what is the circumference of a circle of radius {r} cm?', f'{n(c)} cm', [f'{n(c / 2)} cm', f'{n(F(22, 7) * r * r)} cm', f'{n(c + 14)} cm'], f'C = 2πr = 2 × 22/7 × {r} = {n(c)} cm.', 'M')
for h, m_ in [(2, 45), (3, 20), (1, 50)]:
    add(MA, 'Measurement', f'How many minutes are there in {h} hours {m_} minutes?', h * 60 + m_, [h * 100 + m_, h * 60 + m_ + 10, h * 60], f'{h} × 60 + {m_} = {h * 60 + m_} minutes.', 'E')
for kg, g_ in [(3, 250), (5, 75), (2, 600)]:
    add(MA, 'Measurement', f'How many grams are there in {kg} kg {g_} g?', kg * 1000 + g_, [kg * 100 + g_, kg * 1000 + g_ * 10, kg * 1000], f'1 kg = 1000 g, so {kg} kg {g_} g = {kg * 1000 + g_} g.', 'E')
for t1, t2 in [('9:45 am', '1:15 pm'), ('10:30 am', '4:05 pm'), ('8:50 am', '11:20 am')]:
    def mins(t):
        h, rest = t.split(':'); mm, ap = rest.split(); h = int(h) % 12 + (12 if ap == 'pm' else 0); return h * 60 + int(mm)
    d = mins(t2) - mins(t1)
    ans = f'{d // 60} hours {d % 60} minutes'
    add(MA, 'Time and calendar', f'A school trip starts at {t1} and ends at {t2}. How long is the trip?', ans, [f'{d // 60 + 1} hours {d % 60} minutes', f'{d // 60} hours {(d % 60 + 10) % 60} minutes', f'{d // 60 - 1} hours {d % 60} minutes'], f'From {t1} to {t2} is {d} minutes = {ans}.', 'E')
for a_ in [(64,), (144,), (225,), (196,)]:
    x = a_[0]; r_ = int(x ** 0.5)
    add(MA, 'Number system', f'What is the square root of {x}?', r_, [r_ + 1, r_ - 2, x // 2], f'{r_} × {r_} = {x}.', 'E')
for num in [7, 13, 29, 51, 91]:
    isp = all(num % d for d in range(2, int(num ** 0.5) + 1))
    add(MA, 'Number system', f'Is {num} a prime number?', 'Yes' if isp else 'No', ['No' if isp else 'Yes', 'It is both prime and composite', 'It is neither prime nor composite'], f'{num} ' + ('has no factors other than 1 and itself, so it is prime.' if isp else f'= {[d for d in range(2, num) if num % d == 0][0]} × {num // [d for d in range(2, num) if num % d == 0][0]}, so it is composite.'), 'E')
for n_ in [4527, 9135, 6248]:
    add(MA, 'Number system', f'What is the place value of the digit in the hundreds place of {n_}?', (n_ // 100 % 10) * 100, [n_ // 100 % 10, (n_ // 100 % 10) * 10, (n_ // 100 % 10) * 1000], f'The hundreds digit is {n_ // 100 % 10}, so its place value is {(n_ // 100 % 10) * 100}.', 'E')
for ang in [35, 62, 90]:
    add(MA, 'Geometry', f'Two angles of a triangle are {ang}° and 48°. What is the third angle?', f'{180 - ang - 48}°', [f'{180 - ang}°', f'{ang + 48}°', f'{180 - ang - 38}°'], f'Angles of a triangle add to 180°: 180 − {ang} − 48 = {180 - ang - 48}°.', 'E')
MP = [
 ('Mathematics pedagogy', 'Before teaching place value, a primary teacher should first use:', 'bundles of sticks or beads that children can group in tens', ['the formal definition of place value', 'long written exercises', 'a test on place value'], 'Concrete materials come before symbols at the primary stage.'),
 ('Mathematics pedagogy', 'A child writes 25 + 17 = 312. The child most likely:', 'has not understood carrying (regrouping) in place value', ['is careless only', 'cannot read numbers', 'does not know addition facts at all'], 'Writing 12 in full instead of carrying 1 ten shows a place-value gap.'),
 ('Mathematics pedagogy', 'The best sequence for teaching a new maths concept to young children is:', 'concrete → pictorial → abstract', ['abstract → pictorial → concrete', 'pictorial → abstract → concrete', 'abstract only'], 'The CPA approach moves from objects to pictures to symbols.'),
 ('Mathematics pedagogy', 'According to Van Hiele, the first level of geometric thinking is:', 'visualisation (recognising shapes by their look)', ['formal deduction', 'rigour', 'informal deduction'], 'At level 0 children identify shapes by appearance.'),
 ('Mathematics pedagogy', 'NCF 2005 describes the main goal of school mathematics as:', 'mathematisation of the child\'s thinking', ['speed in calculation only', 'memorising formulae', 'preparing for competitive exams'], 'NCF 2005 wants children to think mathematically, not just compute.'),
 ('Mathematics pedagogy', 'Mathematics anxiety in children can best be reduced by:', 'giving tasks of increasing difficulty and valuing their methods', ['giving timed tests every day', 'scolding mistakes', 'comparing children publicly'], 'Success in small steps and respect for thinking build confidence.'),
]
for t, q, a, w, m in MP: add(MA, t, q, a, w, m, 'M')

# ---------- EVS ----------
EV = [
 ('EVS', 'Which gas do green plants take in from the air to make their food?', 'Carbon dioxide', ['Oxygen', 'Nitrogen', 'Hydrogen'], 'In photosynthesis plants use carbon dioxide and water, with sunlight, to make food and release oxygen.'),
 ('EVS', 'Which part of the plant usually absorbs water and minerals from the soil?', 'Root', ['Leaf', 'Flower', 'Stem only'], 'Roots absorb water and minerals; the stem carries them up.'),
 ('EVS', 'Which of these animals lays eggs?', 'Hen', ['Cow', 'Dog', 'Bat'], 'Birds such as hens lay eggs; cows, dogs and bats give birth to young ones.'),
 ('EVS', 'Which of these is a herbivore?', 'Deer', ['Lion', 'Tiger', 'Crocodile'], 'Herbivores eat only plants.'),
 ('EVS', 'The main source of energy for the Earth is:', 'the Sun', ['the Moon', 'coal', 'electricity'], 'Almost all energy on Earth comes from the Sun.'),
 ('EVS', 'Water turns into water vapour by:', 'evaporation', ['condensation', 'freezing', 'melting'], 'Heating turns liquid water into vapour.'),
 ('EVS', 'Tiny water droplets forming on the outside of a glass of ice water is due to:', 'condensation', ['evaporation', 'melting', 'boiling'], 'Water vapour in air cools on the glass and becomes droplets.'),
 ('EVS', 'Which vitamin does our skin make when exposed to sunlight?', 'Vitamin D', ['Vitamin A', 'Vitamin C', 'Vitamin K'], 'Sunlight helps the skin make vitamin D.'),
 ('EVS', 'Deficiency of vitamin C causes:', 'scurvy', ['rickets', 'night blindness', 'beriberi'], 'Scurvy, with bleeding gums, is caused by lack of vitamin C.'),
 ('EVS', 'Which food is the best source of protein?', 'Pulses (dal)', ['Rice', 'Sugar', 'Butter'], 'Pulses are rich in protein; rice is mainly carbohydrate.'),
 ('EVS', 'Malaria spreads through the bite of the female:', 'Anopheles mosquito', ['Aedes mosquito', 'housefly', 'Culex mosquito'], 'The female Anopheles mosquito carries the malaria parasite.'),
 ('EVS', 'Dengue is spread mainly by the:', 'Aedes mosquito', ['Anopheles mosquito', 'housefly', 'rat flea'], 'Aedes mosquitoes, which breed in stored clean water, spread dengue.'),
 ('EVS', 'Which of these is a renewable source of energy?', 'Wind', ['Coal', 'Petrol', 'Natural gas'], 'Wind is replenished naturally; fossil fuels are not.'),
 ('EVS', 'The layer of the atmosphere that protects us from harmful ultraviolet rays contains:', 'ozone', ['carbon dioxide', 'nitrogen', 'water vapour'], 'The ozone layer absorbs most of the Sun\'s UV radiation.'),
 ('EVS', 'Which waste is biodegradable?', 'Vegetable peels', ['Plastic bags', 'Glass bottles', 'Aluminium cans'], 'Vegetable peels are broken down by microbes.'),
 ('EVS', 'A camel can live in the desert because it:', 'can go without water for many days and has broad padded feet', ['has gills', 'hibernates in winter', 'has thick fur for snow'], 'Camels are adapted to heat, dryness and sand.'),
 ('EVS', 'Which animal is called the "ship of the desert"?', 'Camel', ['Horse', 'Elephant', 'Yak'], 'Camels carry people and goods across deserts.'),
 ('EVS', 'The tree that is considered the national tree of India is the:', 'banyan', ['neem', 'peepal', 'mango'], 'The banyan (Ficus benghalensis) is India\'s national tree.'),
 ('EVS', 'Houses built on stilts are common in areas that face:', 'floods or heavy rain', ['extreme cold', 'deserts', 'earthquakes only'], 'Stilts keep homes above floodwater.'),
 ('EVS', 'Which of these is NOT a means of water conservation?', 'Leaving the tap running while brushing', ['Rainwater harvesting', 'Drip irrigation', 'Fixing leaking taps'], 'Leaving the tap running wastes water.'),
 ('EVS', 'The number of bones in an adult human body is:', '206', ['300', '108', '212'], 'An adult skeleton has 206 bones; a newborn has around 300 that later fuse.'),
 ('EVS', 'Which organ pumps blood through the body?', 'Heart', ['Lungs', 'Kidney', 'Liver'], 'The heart pumps blood through blood vessels.'),
 ('EVS', 'Which planet is known as the Red Planet?', 'Mars', ['Venus', 'Jupiter', 'Mercury'], 'Iron oxide on its surface makes Mars look red.'),
 ('EVS', 'The Earth takes about how long to complete one rotation on its axis?', '24 hours', ['365 days', '30 days', '12 hours'], 'One rotation makes one day and night.'),
 ('EVS pedagogy', 'The main aim of teaching EVS at the primary level is to:', 'help children connect classroom learning with their surroundings', ['make children memorise definitions', 'prepare for board exams', 'teach science and social science separately'], 'EVS builds on children\'s experience of their environment.'),
 ('EVS pedagogy', 'Which is the best method to teach "plants around us" in Class 3?', 'A nature walk in the school campus to observe and record plants', ['Reading the chapter aloud', 'Copying names from the board', 'A written test'], 'First-hand observation is central to EVS.'),
 ('EVS pedagogy', 'In EVS, a survey of "how families in the neighbourhood store water" mainly develops:', 'observation, data collection and connecting with real life', ['handwriting', 'memorisation', 'speed reading'], 'Surveys build process skills and link learning to life.'),
 ('EVS pedagogy', 'Up to Class 2, NCF 2005 suggests EVS themes should be taught:', 'as part of language and mathematics', ['as a separate subject with a textbook', 'not at all', 'only through tests'], 'In Classes 1–2, environmental themes are integrated with language and maths.'),
]
for t, q, a, w, m in EV: add(GA, t, q, a, w, m, 'E')

# ---------- English ----------
E_ = [
 ('Grammar', 'Choose the correct article: She is ___ honest girl.', 'an', ['a', 'the', 'no article'], '"Honest" begins with a vowel sound (the h is silent), so we use "an".'),
 ('Grammar', 'Choose the correct form: Neither the teacher nor the students ___ present.', 'were', ['was', 'is', 'has'], 'With neither…nor, the verb agrees with the nearer subject, "students".'),
 ('Grammar', 'Choose the correct preposition: He has been ill ___ Monday.', 'since', ['for', 'from', 'by'], '"Since" is used with a point of time; "for" with a period.'),
 ('Grammar', 'Identify the part of speech of the underlined word: She sings *beautifully*.', 'Adverb', ['Adjective', 'Noun', 'Verb'], '"Beautifully" tells how she sings, so it is an adverb.'),
 ('Grammar', 'Change into the passive voice: The boy kicked the ball.', 'The ball was kicked by the boy.', ['The ball is kicked by the boy.', 'The ball has been kicked by the boy.', 'The boy was kicked by the ball.'], 'Past simple active becomes "was/were + past participle" in the passive.'),
 ('Grammar', 'Choose the correct reported speech: He said, "I am tired."', 'He said that he was tired.', ['He said that I am tired.', 'He said that he is tired.', 'He says that he was tired.'], 'With a past reporting verb, "am" changes to "was" and "I" to "he".'),
 ('Grammar', 'The plural of "child" is:', 'children', ['childs', 'childes', 'childrens'], '"Child" has an irregular plural, "children".'),
 ('Grammar', 'Choose the correct degree: This is the ___ book I have ever read.', 'best', ['good', 'better', 'most good'], 'The superlative of "good" is "best".'),
 ('Grammar', 'Choose the correct tense: By next June, she ___ her course.', 'will have completed', ['completes', 'has completed', 'completed'], 'An action finished before a future time takes the future perfect.'),
 ('Grammar', 'Which sentence is correct?', 'Each of the girls has a pencil.', ['Each of the girls have a pencil.', 'Each of the girl has a pencil.', 'Each of the girls are having pencil.'], '"Each" is singular and takes "has".'),
 ('Vocabulary', 'Choose the synonym of "brave".', 'courageous', ['timid', 'cruel', 'lazy'], 'Brave and courageous both mean showing courage.'),
 ('Vocabulary', 'Choose the antonym of "ancient".', 'modern', ['old', 'historic', 'aged'], 'Ancient means very old; modern is its opposite.'),
 ('Vocabulary', 'Choose the correctly spelt word.', 'necessary', ['neccessary', 'necesary', 'neccesary'], 'Necessary has one c and double s.'),
 ('Vocabulary', 'The idiom "a piece of cake" means:', 'something very easy', ['a small reward', 'a birthday treat', 'something expensive'], '"A piece of cake" describes a very easy task.'),
 ('Vocabulary', 'One word for "a person who writes poems" is:', 'poet', ['novelist', 'editor', 'author of plays'], 'A poet writes poems; a dramatist writes plays.'),
 ('English pedagogy', 'The natural order of learning language skills is:', 'listening, speaking, reading, writing', ['reading, writing, listening, speaking', 'writing, reading, speaking, listening', 'speaking, writing, listening, reading'], 'Children first listen and speak, then read and write (LSRW).'),
 ('English pedagogy', 'Reading a passage quickly to get the general idea is called:', 'skimming', ['scanning', 'intensive reading', 'loud reading'], 'Skimming gives the gist; scanning looks for specific information.'),
 ('English pedagogy', 'Looking quickly through a text to find a particular date or name is called:', 'scanning', ['skimming', 'extensive reading', 'silent reading'], 'Scanning searches for specific details.'),
 ('English pedagogy', 'Which approach teaches language through meaningful communication and real-life situations?', 'Communicative approach', ['Grammar-translation method', 'Rote drill method', 'Dictation method'], 'The communicative approach focuses on using language to communicate.'),
 ('English pedagogy', 'A child says "I goed to school." The teacher should:', 'model the correct form naturally, e.g. "Oh, you went to school?"', ['punish the child', 'make the child write "went" 50 times', 'ignore the child completely'], 'Errors are a normal stage; gentle modelling corrects without discouraging.'),
]
for t, q, a, w, m in E_: add(EN, t, q, a, w, m, 'E')

# ---------- Hindi (UPTET Hindi; HTET language) ----------
H_ = [
 ('Hindi grammar', '"सूर्य" का पर्यायवाची शब्द कौन-सा है?', 'दिनकर', ['निशाकर', 'सुधाकर', 'हिमकर'], 'दिनकर, भानु, रवि सूर्य के पर्यायवाची हैं; निशाकर, सुधाकर और हिमकर चंद्रमा के।'),
 ('Hindi grammar', '"जल" का पर्यायवाची शब्द कौन-सा है?', 'नीर', ['अनल', 'पवन', 'अंबर'], 'नीर, वारि, तोय जल के पर्यायवाची हैं; अनल आग है।'),
 ('Hindi grammar', '"उत्थान" का विलोम शब्द है:', 'पतन', ['उन्नति', 'प्रगति', 'विकास'], 'उत्थान का अर्थ ऊपर उठना, विलोम पतन।'),
 ('Hindi grammar', '"आदान" का विलोम शब्द है:', 'प्रदान', ['आगमन', 'आरंभ', 'अपमान'], 'आदान (लेना) का विलोम प्रदान (देना)।'),
 ('Hindi grammar', '"विद्यालय" में कौन-सी संधि है?', 'दीर्घ स्वर संधि', ['गुण संधि', 'यण संधि', 'वृद्धि संधि'], 'विद्या + आलय = विद्यालय; आ + आ = आ, दीर्घ संधि।'),
 ('Hindi grammar', '"महेश" में कौन-सी संधि है?', 'गुण संधि', ['दीर्घ संधि', 'यण संधि', 'अयादि संधि'], 'महा + ईश = महेश; आ + ई = ए, गुण संधि।'),
 ('Hindi grammar', '"नीलकंठ" में कौन-सा समास है?', 'बहुव्रीहि समास', ['तत्पुरुष समास', 'द्वंद्व समास', 'अव्ययीभाव समास'], 'नीला है कंठ जिसका, अर्थात् शिव; अन्य पद प्रधान होने से बहुव्रीहि।'),
 ('Hindi grammar', '"माता-पिता" में कौन-सा समास है?', 'द्वंद्व समास', ['कर्मधारय समास', 'द्विगु समास', 'बहुव्रीहि समास'], 'माता और पिता, दोनों पद प्रधान, द्वंद्व समास।'),
 ('Hindi grammar', '"चौराहा" में कौन-सा समास है?', 'द्विगु समास', ['द्वंद्व समास', 'अव्ययीभाव समास', 'बहुव्रीहि समास'], 'चार राहों का समूह; पहला पद संख्यावाचक, द्विगु समास।'),
 ('Hindi grammar', '"सुंदरता" शब्द में कौन-सा प्रत्यय है?', 'ता', ['सुं', 'दर', 'रता'], 'सुंदर + ता = सुंदरता।'),
 ('Hindi grammar', '"अनपढ़" शब्द में कौन-सा उपसर्ग है?', 'अन', ['अ', 'पढ़', 'अनप'], 'अन + पढ़ = अनपढ़।'),
 ('Hindi grammar', '"राम ने रावण को बाण से मारा।" में "बाण से" कौन-सा कारक है?', 'करण कारक', ['कर्म कारक', 'अपादान कारक', 'संप्रदान कारक'], 'जिस साधन से क्रिया होती है वह करण कारक है; चिह्न "से"।'),
 ('Hindi grammar', '"पेड़ से पत्ते गिरते हैं।" में "पेड़ से" कौन-सा कारक है?', 'अपादान कारक', ['करण कारक', 'अधिकरण कारक', 'संबंध कारक'], 'अलग होने का भाव अपादान कारक है।'),
 ('Hindi grammar', '"आँख का तारा" मुहावरे का अर्थ है:', 'बहुत प्यारा', ['बहुत चालाक', 'आँख का रोग', 'दूर का तारा'], 'आँख का तारा होना यानी अत्यंत प्रिय होना।'),
 ('Hindi grammar', '"नौ दो ग्यारह होना" का अर्थ है:', 'भाग जाना', ['गिनती करना', 'लाभ होना', 'झगड़ा करना'], 'इस मुहावरे का अर्थ है भाग जाना।'),
 ('Hindi grammar', 'शुद्ध वर्तनी वाला शब्द कौन-सा है?', 'आशीर्वाद', ['आर्शीवाद', 'आशिर्वाद', 'आशीरवाद'], 'शुद्ध रूप आशीर्वाद है।'),
 ('Hindi grammar', 'हिंदी वर्णमाला में "क" वर्ग के व्यंजनों का उच्चारण स्थान है:', 'कंठ', ['तालु', 'मूर्धा', 'ओष्ठ'], 'क, ख, ग, घ, ङ कंठ्य व्यंजन हैं।'),
 ('Hindi grammar', '"जो ईश्वर में विश्वास रखता हो" के लिए एक शब्द है:', 'आस्तिक', ['नास्तिक', 'धार्मिक', 'भक्त'], 'ईश्वर में विश्वास करने वाला आस्तिक कहलाता है।'),
 ('Hindi pedagogy', 'प्राथमिक स्तर पर भाषा सीखने का सबसे स्वाभाविक तरीका है:', 'सुनना और बोलना, फिर पढ़ना और लिखना', ['व्याकरण के नियम रटना', 'केवल लिखना', 'केवल पाठ पढ़ना'], 'बच्चे पहले सुनकर और बोलकर भाषा सीखते हैं।'),
 ('Hindi pedagogy', 'कक्षा में बच्चों की घर की भाषा का प्रयोग करने से:', 'सीखना आसान होता है और बच्चों का आत्मविश्वास बढ़ता है', ['पढ़ाई में बाधा आती है', 'अनुशासन बिगड़ता है', 'मानक भाषा कभी नहीं सीखी जाती'], 'घर की भाषा को संसाधन मानना भाषा शिक्षण का आधार है।'),
]
for t, q, a, w, m in H_: add(HI, t, q, a, w, m, 'E', ['UPTET', 'HTET'])

# ---------- Haryana GK (HTET only) ----------
HR = [
 ('Haryana GK', 'Haryana was formed as a separate state on:', '1 November 1966', ['26 January 1950', '1 November 1956', '15 August 1966'], 'Haryana was carved out of Punjab on 1 November 1966 under the Punjab Reorganisation Act, 1966.'),
 ('Haryana GK', 'The capital of Haryana is:', 'Chandigarh', ['Gurugram', 'Rohtak', 'Ambala'], 'Chandigarh, a Union Territory, is the shared capital of Haryana and Punjab.'),
 ('Haryana GK', 'The First Battle of Panipat (1526) was fought between Babur and:', 'Ibrahim Lodi', ['Hemu', 'Rana Sanga', 'Sher Shah Suri'], 'Babur defeated Ibrahim Lodi and founded the Mughal Empire in India.'),
 ('Haryana GK', 'The Third Battle of Panipat (1761) was fought between the Marathas and:', 'Ahmad Shah Abdali', ['Nadir Shah', 'Akbar', 'the British'], 'Ahmad Shah Abdali defeated the Marathas in 1761.'),
 ('Haryana GK', 'Kurukshetra, linked with the Mahabharata and the Bhagavad Gita, is a district of:', 'Haryana', ['Punjab', 'Uttar Pradesh', 'Rajasthan'], 'Kurukshetra is in northern Haryana.'),
 ('Haryana GK', 'Which river flows along the eastern boundary of Haryana?', 'Yamuna', ['Ghaggar', 'Sutlej', 'Beas'], 'The Yamuna separates Haryana from Uttar Pradesh.'),
 ('Haryana GK', 'Which seasonal river flows through Haryana and is often linked with the ancient Saraswati?', 'Ghaggar', ['Chambal', 'Gomti', 'Betwa'], 'The Ghaggar flows from the Shivaliks through Haryana into Rajasthan.'),
 ('Haryana GK', 'Sultanpur National Park, known for migratory birds, is in which district?', 'Gurugram', ['Hisar', 'Sirsa', 'Karnal'], 'Sultanpur National Park lies in Gurugram district.'),
 ('Haryana GK', 'Rakhigarhi, one of the largest Harappan sites, is in which state?', 'Haryana', ['Punjab', 'Rajasthan', 'Gujarat'], 'Rakhigarhi lies in Haryana (long counted in Hisar district; the new Hansi district was notified in December 2025).'),
 ('Haryana GK', 'Which folk dance is associated with Haryana?', 'Phag', ['Bhangra', 'Garba', 'Bihu'], 'Phag, Ghoomar (Haryanvi), Loor and Dhamal are Haryana folk dances; Bhangra is Punjabi.'),
 ('Haryana GK', 'The Surajkund International Crafts Mela is held every year in:', 'Faridabad', ['Panchkula', 'Sonipat', 'Rewari'], 'Surajkund is in Faridabad district; the mela is held in February.'),
 ('Haryana GK', 'How many seats does Haryana have in the Lok Sabha?', '10', ['5', '13', '14'], 'Haryana elects 10 members to the Lok Sabha.'),
 ('Haryana GK', 'How many members are there in the Haryana Legislative Assembly?', '90', ['60', '117', '119'], 'The Haryana Vidhan Sabha has 90 members.'),
 ('Haryana GK', 'Haryana shares its northern border with which state?', 'Himachal Pradesh', ['Rajasthan', 'Uttar Pradesh', 'Uttarakhand'], 'Himachal Pradesh lies to the north; Rajasthan to the south-west; UP to the east.'),
 ('Haryana GK', 'The famous "Murrah" breed, developed in Haryana, is a breed of:', 'buffalo', ['cow', 'goat', 'sheep'], 'Murrah buffaloes from Haryana are known for high milk yield.'),
 ('Haryana GK', 'Which city of Haryana is known as the "City of Weavers"?', 'Panipat', ['Hisar', 'Bhiwani', 'Jind'], 'Panipat is famous for handloom and textile weaving.'),
 ('Haryana GK', 'Kalpana Chawla, the first woman of Indian origin in space, was born in:', 'Karnal', ['Rohtak', 'Ambala', 'Kaithal'], 'Kalpana Chawla was born in Karnal, Haryana.'),
 ('Haryana GK', 'The state animal of Haryana is the:', 'blackbuck', ['tiger', 'nilgai', 'elephant'], 'The blackbuck (krishna mriga) is the state animal of Haryana.'),
 ('Haryana GK', 'The state bird of Haryana is the:', 'black francolin', ['peacock', 'sarus crane', 'kingfisher'], 'The black francolin (kala teetar) is the state bird.'),
 ('Haryana GK', 'Haryana\'s only hill station, Morni Hills, is in which district?', 'Panchkula', ['Yamunanagar', 'Ambala', 'Mahendragarh'], 'Morni Hills is in Panchkula district.'),
]
for t, q, a, w, m in HR: add(GA, t, q, a, w, m, 'M', ['HTET'])

# ---------- Uttar Pradesh GK (UPTET only) ----------
UP = [
 ('Uttar Pradesh GK', 'The capital of Uttar Pradesh is:', 'Lucknow', ['Prayagraj', 'Kanpur', 'Varanasi'], 'Lucknow is the state capital; the High Court sits at Prayagraj.'),
 ('Uttar Pradesh GK', 'The Allahabad High Court has its principal seat at:', 'Prayagraj', ['Lucknow', 'Agra', 'Meerut'], 'The principal seat is at Prayagraj with a bench at Lucknow.'),
 ('Uttar Pradesh GK', 'How many seats does Uttar Pradesh have in the Lok Sabha?', '80', ['48', '40', '85'], 'Uttar Pradesh elects the most Lok Sabha members, 80.'),
 ('Uttar Pradesh GK', 'How many members are elected to the Uttar Pradesh Legislative Assembly?', '403', ['288', '243', '425'], 'The UP Vidhan Sabha has 403 elected seats.'),
 ('Uttar Pradesh GK', 'The rivers Ganga, Yamuna and the mythical Saraswati meet at:', 'Prayagraj', ['Varanasi', 'Haridwar', 'Kanpur'], 'The Triveni Sangam is at Prayagraj.'),
 ('Uttar Pradesh GK', 'Sarnath, where the Buddha gave his first sermon, is near:', 'Varanasi', ['Kushinagar', 'Ayodhya', 'Mathura'], 'Sarnath lies about 10 km from Varanasi.'),
 ('Uttar Pradesh GK', 'Kushinagar, in Uttar Pradesh, is the place where the Buddha:', 'attained mahaparinirvana', ['was born', 'attained enlightenment', 'gave his first sermon'], 'The Buddha passed away at Kushinagar; he was born at Lumbini and enlightened at Bodh Gaya.'),
 ('Uttar Pradesh GK', 'The Taj Mahal is on the bank of which river?', 'Yamuna', ['Ganga', 'Gomti', 'Chambal'], 'The Taj Mahal at Agra stands on the Yamuna.'),
 ('Uttar Pradesh GK', 'Fatehpur Sikri was built by:', 'Akbar', ['Babur', 'Shah Jahan', 'Aurangzeb'], 'Akbar built Fatehpur Sikri near Agra in the 16th century.'),
 ('Uttar Pradesh GK', 'Dudhwa National Park is in which district?', 'Lakhimpur Kheri', ['Bahraich', 'Pilibhit', 'Gorakhpur'], 'Dudhwa National Park is in Lakhimpur Kheri district.'),
 ('Uttar Pradesh GK', 'The state animal of Uttar Pradesh is the:', 'barasingha (swamp deer)', ['tiger', 'blackbuck', 'elephant'], 'The barasingha is UP\'s state animal.'),
 ('Uttar Pradesh GK', 'The state bird of Uttar Pradesh is the:', 'sarus crane', ['peacock', 'great hornbill', 'black francolin'], 'The sarus crane is the state bird of UP.'),
 ('Uttar Pradesh GK', 'The classical dance form Kathak is closely associated with which UP city\'s gharana?', 'Lucknow', ['Meerut', 'Aligarh', 'Bareilly'], 'The Lucknow gharana is one of the main Kathak gharanas.'),
 ('Uttar Pradesh GK', 'Which city of Uttar Pradesh is famous for brassware?', 'Moradabad', ['Firozabad', 'Bhadohi', 'Kannauj'], 'Moradabad is known as the brass city; Firozabad for glass bangles.'),
 ('Uttar Pradesh GK', 'Firozabad in Uttar Pradesh is famous for:', 'glass bangles', ['carpets', 'perfume', 'locks'], 'Firozabad is the glass city of India.'),
 ('Uttar Pradesh GK', 'Kannauj in Uttar Pradesh is famous for:', 'perfume (attar)', ['brassware', 'leather', 'silk sarees'], 'Kannauj is known for traditional attar.'),
 ('Uttar Pradesh GK', 'The 1857 revolt began on 10 May 1857 at:', 'Meerut', ['Kanpur', 'Lucknow', 'Jhansi'], 'Soldiers at Meerut began the revolt on 10 May 1857.'),
 ('Uttar Pradesh GK', 'The Chauri Chaura incident (1922), after which Gandhi withdrew the Non-Cooperation Movement, took place in which district?', 'Gorakhpur', ['Ballia', 'Varanasi', 'Azamgarh'], 'Chauri Chaura is in Gorakhpur district.'),
 ('Uttar Pradesh GK', 'Uttar Pradesh was given its present name in:', '1950', ['1937', '1947', '1956'], 'United Provinces was renamed Uttar Pradesh on 24 January 1950.'),
 ('Uttar Pradesh GK', 'Which state was carved out of Uttar Pradesh in 2000?', 'Uttarakhand', ['Jharkhand', 'Chhattisgarh', 'Himachal Pradesh'], 'Uttaranchal (now Uttarakhand) was formed on 9 November 2000.'),
]
for t, q, a, w, m in UP: add(GA, t, q, a, w, m, 'M', ['UPTET'])

print(json.dumps(Q, ensure_ascii=False, indent=0))
