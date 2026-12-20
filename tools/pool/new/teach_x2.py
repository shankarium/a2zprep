"""Teaching aptitude (Kerala SET / UGC NET Paper I) and UP TGT science 2x batch (A2Z Prep, original).
Run: python3 tools/pool/new/teach_x2.py > tools/pool/new/teach_x2.json"""
import json, random, math
from fractions import Fraction as F
random.seed(20261229)
Q = []
TR = 'Teaching & Research Aptitude'


def n(x):
    x = F(x)
    if x.denominator == 1: return str(x.numerator)
    return f'{float(x):.2f}'.rstrip('0').rstrip('.')


def add(subject, topic, q, right, wrong, m, level='M'):
    import re
    opts = [str(right)]
    for w in map(str, wrong):
        k = 1
        while w in opts:
            mt = re.search(r'\d[\d,]*(\.\d+)?', w); assert mt, (q, w)
            w = w[:mt.start()] + n(F(mt.group(0).replace(',', '')) + k * 2) + w[mt.end():]; k += 1
        opts.append(w)
    assert len(set(opts)) == 4, (q, opts)
    random.shuffle(opts)
    Q.append(dict(subject=subject, topic=topic, q=q, o=opts, a=opts.index(str(right)), m=m, level=level))

TA = [
 ('Teaching aptitude', 'In the revised Bloom\'s taxonomy (2001), which is the highest level of the cognitive domain?', 'Creating', ['Evaluating', 'Analysing', 'Applying'], 'The revised order is remembering, understanding, applying, analysing, evaluating and creating.'),
 ('Teaching aptitude', 'In the original Bloom\'s taxonomy (1956), which is the lowest level of the cognitive domain?', 'Knowledge', ['Comprehension', 'Application', 'Synthesis'], 'The original levels start with knowledge and end with evaluation.'),
 ('Teaching aptitude', 'Formative evaluation is mainly done for what purpose?', 'To improve learning while teaching is going on', ['To award final grades', 'To select students for admission', 'To rank schools'], 'Formative evaluation gives feedback during the course; summative evaluation judges at the end.'),
 ('Teaching aptitude', 'Which evaluation is done at the end of a course to judge overall achievement?', 'Summative evaluation', ['Formative evaluation', 'Diagnostic evaluation', 'Placement evaluation'], 'Summative evaluation sums up learning at the end.'),
 ('Teaching aptitude', 'According to Piaget, abstract and hypothetical thinking develops in which stage?', 'Formal operational stage', ['Concrete operational stage', 'Pre-operational stage', 'Sensorimotor stage'], 'The formal operational stage begins at about 11–12 years.'),
 ('Teaching aptitude', 'The "Zone of Proximal Development" was proposed by whom?', 'Lev Vygotsky', ['Jean Piaget', 'B. F. Skinner', 'Jerome Bruner'], 'Vygotsky described the gap between what a learner can do alone and with help.'),
 ('Teaching aptitude', 'Which teaching method moves from specific examples to a general rule?', 'Inductive method', ['Deductive method', 'Lecture method', 'Analytic method'], 'Induction goes from examples to the rule; deduction goes from the rule to examples.'),
 ('Teaching aptitude', 'Operant conditioning is associated with which psychologist?', 'B. F. Skinner', ['Ivan Pavlov', 'Edward Thorndike', 'Albert Bandura'], 'Skinner developed operant conditioning based on reinforcement.'),
 ('Teaching aptitude', 'The "law of effect" in learning was given by whom?', 'Edward Thorndike', ['B. F. Skinner', 'Kurt Lewin', 'Wolfgang Köhler'], 'Thorndike\'s law of effect says satisfying results strengthen a response.'),
 ('Teaching aptitude', 'Learning by observing and imitating a model is central to whose theory?', 'Albert Bandura', ['Ivan Pavlov', 'Jean Piaget', 'Carl Rogers'], 'Bandura\'s social learning theory stresses observation and modelling.'),
 ('Teaching aptitude', 'A test that consistently gives the same results on repeated use is said to be high in what?', 'Reliability', ['Validity', 'Objectivity', 'Usability'], 'Reliability is consistency; validity is measuring what it claims to measure.'),
 ('Teaching aptitude', 'A test that measures exactly what it is meant to measure has high what?', 'Validity', ['Reliability', 'Norms', 'Difficulty'], 'Validity means the test measures what it intends to.'),
 ('Teaching aptitude', 'Which of these is a learner-centred teaching method?', 'Project method', ['Lecture method', 'Dictation', 'Demonstration by the teacher only'], 'In the project method, learners plan and carry out the work.'),
 ('Teaching aptitude', '"SWAYAM" is India\'s platform for what?', 'Free online courses (MOOCs)', ['Student loans', 'School admissions', 'Teacher recruitment'], 'SWAYAM hosts free online courses from school to postgraduate level.'),
 ('Teaching aptitude', 'Multiple intelligences theory was proposed by whom?', 'Howard Gardner', ['Daniel Goleman', 'Charles Spearman', 'Alfred Binet'], 'Gardner proposed several distinct intelligences in 1983.'),
 ('Research aptitude', 'Research that aims to solve an immediate practical problem is called what?', 'Applied research', ['Fundamental research', 'Historical research', 'Philosophical research'], 'Applied research seeks practical solutions; fundamental research builds theory.'),
 ('Research aptitude', 'A tentative statement about the relation between variables that is tested in research is called what?', 'Hypothesis', ['Theory', 'Law', 'Abstract'], 'A hypothesis is a testable proposition.'),
 ('Research aptitude', 'The variable that the researcher changes to observe its effect is called what?', 'Independent variable', ['Dependent variable', 'Control variable', 'Intervening variable'], 'The independent variable is manipulated; the dependent variable is measured.'),
 ('Research aptitude', 'In which sampling method does every member of the population have an equal chance of selection?', 'Simple random sampling', ['Quota sampling', 'Convenience sampling', 'Snowball sampling'], 'Simple random sampling gives each member an equal chance.'),
 ('Research aptitude', 'Snowball sampling is a type of what?', 'Non-probability sampling', ['Probability sampling', 'Stratified sampling', 'Systematic sampling'], 'In snowball sampling, participants refer others; selection chance is not known.'),
 ('Research aptitude', 'Rejecting a true null hypothesis is called what?', 'Type I error', ['Type II error', 'Sampling error', 'Standard error'], 'A Type I error is a false positive.'),
 ('Research aptitude', 'Plagiarism means what?', 'Presenting another person\'s work or ideas as one\'s own', ['Publishing in two journals', 'Using a large sample', 'Citing too many sources'], 'Plagiarism is using others\' work without credit.'),
 ('Research aptitude', 'Which citation style is commonly used in psychology and education?', 'APA', ['MLA', 'IEEE', 'Bluebook'], 'The American Psychological Association style is widely used in social sciences.'),
 ('Research aptitude', 'Action research in education is mainly done by whom?', 'Teachers, to improve their own practice', ['Government auditors', 'Publishers', 'Examination boards only'], 'Action research is practitioner research for immediate improvement.'),
 ('Research aptitude', 'Which measure of central tendency is most affected by extreme values?', 'Mean', ['Median', 'Mode', 'Quartile'], 'The mean uses every value, so outliers pull it.'),
 ('Communication', 'In the communication process, turning ideas into a message is called what?', 'Encoding', ['Decoding', 'Feedback', 'Noise'], 'The sender encodes; the receiver decodes.'),
 ('Communication', 'Anything that disturbs or distorts a message in communication is called what?', 'Noise', ['Channel', 'Feedback', 'Context'], 'Noise is any barrier that distorts the message.'),
 ('Communication', 'Communication through gestures, facial expressions and posture is called what?', 'Non-verbal communication', ['Written communication', 'Formal communication', 'Mass communication'], 'Body language is non-verbal communication.'),
 ('Communication', 'Communication within oneself, such as thinking, is called what?', 'Intrapersonal communication', ['Interpersonal communication', 'Group communication', 'Mass communication'], 'Intrapersonal communication happens within a person.'),
 ('Communication', 'Which is the receiver\'s response that tells the sender how the message was understood?', 'Feedback', ['Encoding', 'Channel', 'Noise'], 'Feedback completes the two-way communication loop.'),
 ('Higher education system', 'The University Grants Commission was established by an Act of Parliament in which year?', '1956', ['1948', '1964', '1986'], 'The UGC Act was passed in 1956.'),
 ('Higher education system', 'NAAC, which accredits higher education institutions, is located in which city?', 'Bengaluru', ['New Delhi', 'Hyderabad', 'Chennai'], 'The National Assessment and Accreditation Council was set up in 1994 at Bengaluru.'),
 ('Higher education system', 'The Kothari Commission (1964–66) is also known as what?', 'Education Commission', ['University Education Commission', 'Secondary Education Commission', 'Knowledge Commission'], 'The Kothari Commission was the Education Commission of 1964–66.'),
 ('Higher education system', 'The University Education Commission of 1948–49 was headed by whom?', 'S. Radhakrishnan', ['D. S. Kothari', 'A. L. Mudaliar', 'Sam Pitroda'], 'Dr S. Radhakrishnan chaired it.'),
 ('Higher education system', 'The National Education Policy 2020 proposes which school structure in place of 10 + 2?', '5 + 3 + 3 + 4', ['4 + 4 + 4', '6 + 3 + 3', '5 + 5 + 2'], 'NEP 2020 recommends the 5 + 3 + 3 + 4 design.'),
 ('Higher education system', 'NEP 2020 aims for what Gross Enrolment Ratio in higher education by 2035?', '50%', ['30%', '75%', '100%'], 'NEP 2020 targets a GER of 50% by 2035.'),
 ('Higher education system', 'The National Testing Agency (NTA) conducts which of these?', 'UGC NET', ['Kerala SET', 'UPSC Civil Services', 'CBSE board exams'], 'NTA conducts UGC NET; Kerala SET is conducted by the LBS Centre.'),
]
for t, q, a, w, x in TA: add(TR, t, q, a, w, x, 'E')

# UP TGT science: computed physics and chemistry
for m, v in [(2, 10), (5, 4), (0.5, 20)]:
    ke = F(str(m)) * v * v / 2
    add('Physics', 'Laws of motion', f'What is the kinetic energy of a body of mass {m} kg moving at {v} m/s?', f'{n(ke)} J', [f'{n(ke * 2)} J', f'{n(ke + 10)} J', f'{n(ke / 2)} J'], f'KE = ½mv² = ½ × {m} × {v}² = {n(ke)} J.', 'E')
for F_, m in [(20, 4), (45, 9), (12, 3)]:
    add('Physics', 'Laws of motion', f'A force of {F_} N acts on a mass of {m} kg. What is the acceleration?', f'{n(F(F_, m))} m/s²', [f'{F_ * m} m/s²', f'{n(F(m, F_))} m/s²', f'{n(F(F_, m) + 1)} m/s²'], f'a = F/m = {F_}/{m} = {n(F(F_, m))} m/s².', 'E')
for V, R in [(12, 4), (220, 55), (9, 3)]:
    I = F(V, R)
    add('Physics', 'Current electricity', f'A {R} Ω resistor is connected to {V} V. What current flows?', f'{n(I)} A', [f'{V * R} A', f'{n(I + 1)} A', f'{n(F(R, V))} A'], f'I = V/R = {V}/{R} = {n(I)} A.', 'E')
    add('Physics', 'Current electricity', f'What power is used by a {R} Ω resistor connected to {V} V?', f'{n(F(V * V, R))} W', [f'{V * R} W', f'{n(I)} W', f'{n(F(V * V, R) / 2)} W'], f'P = V²/R = {V}²/{R} = {n(F(V * V, R))} W.', 'M')
for rs in [(2, 3, 6), (4, 4, 2), (6, 3, 2)]:
    par = 1 / sum(F(1, r) for r in rs)
    add('Physics', 'Current electricity', f'Resistors of {rs[0]} Ω, {rs[1]} Ω and {rs[2]} Ω are connected in parallel. What is the equivalent resistance?', f'{n(par)} Ω', [f'{sum(rs)} Ω', f'{n(par * 2)} Ω', f'{n(F(sum(rs), 3))} Ω'],
        f'1/R = 1/{rs[0]} + 1/{rs[1]} + 1/{rs[2]}, so R = {n(par)} Ω.', 'M')
for f in [20, 25, 50]:
    add('Physics', 'Optics', f'What is the power of a convex lens of focal length {f} cm?', f'+{n(F(100, f))} D', [f'−{n(F(100, f))} D', f'+{f} D', f'+{n(F(f, 100))} D'], f'P = 100/f(cm) = 100/{f} = +{n(F(100, f))} dioptre.', 'E')
for m1, m2, r in [(1, 1, 1)]:
    pass
add('Physics', 'Gravitation', 'If the distance between two masses is doubled, the gravitational force between them becomes what?', 'One-fourth', ['Half', 'Double', 'Four times'], 'F ∝ 1/r², so doubling r makes F one-fourth.', 'E')
add('Physics', 'Gravitation', 'The value of g at the centre of the Earth is what?', 'Zero', ['9.8 m/s²', 'Maximum', '4.9 m/s²'], 'At the centre the pulls from all sides cancel, so g = 0.', 'E')
add('Physics', 'Magnetism', 'Like magnetic poles do what?', 'Repel each other', ['Attract each other', 'Have no effect', 'Become neutral'], 'Like poles repel and unlike poles attract.', 'E')
for g_, M in [(18, 18), (44, 44), (88, 44), (9, 18)]:
    mol = F(g_, M)
    add('Chemistry', 'Mole concept', f'How many moles are there in {g_} g of a substance with molar mass {M} g/mol?', n(mol), [n(mol * 2), n(F(M, g_)), str(g_ * M)], f'Moles = mass ÷ molar mass = {g_}/{M} = {n(mol)}.', 'E')
for mol in [1, 2, F(1, 2)]:
    add('Chemistry', 'Mole concept', f'What volume does {n(mol)} mol of an ideal gas occupy at STP (22.4 L per mole)?', f'{n(F('22.4') * mol)} L', [f'{n(F('11.2') * mol)} L', f'{n(F('22.4') * mol + 1)} L', f'{n(F('22.4') / mol)} L' if mol != 1 else '24 L'],
        f'{n(mol)} × 22.4 = {n(F("22.4") * mol)} L.', 'E')
add('Chemistry', 'Chemical bonding', 'What type of bond is formed between sodium and chlorine in NaCl?', 'Ionic bond', ['Covalent bond', 'Metallic bond', 'Hydrogen bond'], 'Sodium gives an electron to chlorine, forming ions held by an ionic bond.', 'E')
add('Chemistry', 'Chemical bonding', 'How many covalent bonds are there between the two nitrogen atoms in N₂?', '3', ['1', '2', '4'], 'N₂ has a triple bond.', 'E')
add('Chemistry', 'Chemical bonding', 'What is the shape of a methane (CH₄) molecule?', 'Tetrahedral', ['Linear', 'Trigonal planar', 'Bent'], 'Four bond pairs around carbon give a tetrahedral shape with bond angles of about 109.5°.', 'M')
add('Chemistry', 'Electrochemistry', 'In an electrochemical cell, oxidation takes place at which electrode?', 'Anode', ['Cathode', 'Salt bridge', 'Both electrodes'], 'Oxidation occurs at the anode and reduction at the cathode.', 'E')
add('Chemistry', 'Electrochemistry', 'What is the charge of one mole of electrons approximately?', '96,500 C', ['9,650 C', '1.6 × 10⁻¹⁹ C', '6.02 × 10²³ C'], 'One faraday is about 96,500 coulombs.', 'M')
add('Biology', 'Cell biology', 'Which organelle is called the "powerhouse of the cell"?', 'Mitochondrion', ['Ribosome', 'Golgi body', 'Lysosome'], 'Mitochondria produce ATP through respiration.', 'E')
add('Biology', 'Cell biology', 'Which organelle is found in plant cells but not in animal cells?', 'Chloroplast', ['Mitochondrion', 'Ribosome', 'Nucleus'], 'Chloroplasts carry out photosynthesis in plant cells.', 'E')
add('Biology', 'Genetics', 'In Mendel\'s monohybrid cross, what is the phenotypic ratio in the F₂ generation?', '3 : 1', ['1 : 2 : 1', '9 : 3 : 3 : 1', '1 : 1'], 'Dominant and recessive traits appear in a 3 : 1 ratio.', 'E')
add('Biology', 'Plant physiology', 'Loss of water from the aerial parts of a plant as vapour is called what?', 'Transpiration', ['Guttation', 'Osmosis', 'Respiration'], 'Transpiration happens mostly through stomata.', 'E')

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
