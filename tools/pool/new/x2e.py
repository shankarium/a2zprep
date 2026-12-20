"""2x batch E (A2Z Prep, original): top-up for UPSC, state PSCs, UGC NET Paper I and law. Run: python3 tools/pool/new/x2e.py > tools/pool/new/x2e.json"""
import json, random, math
from fractions import Fraction as F
random.seed(20261223)
Q = []


def add(subject, topic, q, right, wrong, m, level='M', exams=None):
    opts = [str(right)] + [str(w) for w in wrong]
    assert len(set(opts)) == 4, (q, opts)
    random.shuffle(opts)
    d = dict(subject=subject, topic=topic, q=q, o=opts, a=opts.index(str(right)), m=m, level=level)
    if exams: d['exams'] = exams
    Q.append(d)

GA = 'General Awareness'
GS = [
 ('Indian polity and Constitution', 'Which Article empowers Parliament to amend the Constitution?', 'Article 368', ['Article 356', 'Article 370', 'Article 352'], 'Article 368 sets out the power and procedure of amendment.'),
 ('Indian polity and Constitution', 'The Preamble was amended by which Amendment to add "socialist", "secular" and "integrity"?', '42nd Amendment', ['44th Amendment', '1st Amendment', '73rd Amendment'], 'The 42nd Amendment, 1976.'),
 ('Indian polity and Constitution', 'The President can be removed by what process?', 'Impeachment', ['A no-confidence motion', 'A Supreme Court order', 'A referendum'], 'Article 61 sets out impeachment for violation of the Constitution.'),
 ('Indian polity and Constitution', 'Who administers the oath of office to the President of India?', 'The Chief Justice of India', ['The Vice-President', 'The Speaker', 'The Prime Minister'], 'Article 60.'),
 ('Indian polity and Constitution', 'The pardoning power of the President is in which Article?', 'Article 72', ['Article 161', 'Article 74', 'Article 123'], 'Article 161 gives Governors a similar power.'),
 ('Indian polity and Constitution', 'Ordinances are issued by the President under which Article?', 'Article 123', ['Article 213', 'Article 72', 'Article 352'], 'Article 213 is the Governor\'s ordinance power.'),
 ('Indian polity and Constitution', 'What is the term of a member of the Rajya Sabha?', 'Six years', ['Five years', 'Four years', 'Permanent'], 'One-third of members retire every two years.'),
 ('Indian polity and Constitution', 'Which Schedule lists the languages recognised by the Constitution?', 'Eighth Schedule', ['Sixth Schedule', 'Fifth Schedule', 'Fourth Schedule'], 'It now lists 22 languages.'),
 ('Indian polity and Constitution', 'The Sixth Schedule deals with tribal areas of which states?', 'Assam, Meghalaya, Tripura and Mizoram', ['Odisha, Jharkhand and Chhattisgarh', 'Gujarat and Rajasthan', 'All states with tribal populations'], 'Autonomous district councils administer these areas.'),
 ('Ancient, medieval and modern history', 'The Rigveda is divided into how many mandalas?', '10', ['8', '12', '4'], 'The Rigveda has ten books (mandalas).'),
 ('Ancient, medieval and modern history', 'Which Ashokan edict describes the Kalinga war?', 'Major Rock Edict XIII', ['Major Rock Edict I', 'Pillar Edict VII', 'Minor Rock Edict I'], 'Edict XIII expresses Ashoka\'s remorse after Kalinga.'),
 ('Ancient, medieval and modern history', 'Who composed the Allahabad Pillar inscription praising Samudragupta?', 'Harishena', ['Kalidasa', 'Banabhatta', 'Ravikirti'], 'Harishena was Samudragupta\'s court poet.'),
 ('Ancient, medieval and modern history', 'The Aihole inscription is associated with which ruler?', 'Pulakeshin II', ['Harsha', 'Narasimhavarman I', 'Krishna I'], 'Written by Ravikirti, it records Pulakeshin II\'s achievements.'),
 ('Ancient, medieval and modern history', 'Who was the last Mughal emperor?', 'Bahadur Shah Zafar', ['Aurangzeb', 'Shah Alam II', 'Akbar II'], 'He was exiled to Rangoon after 1857.'),
 ('Ancient, medieval and modern history', 'Who founded the Servants of India Society in 1905?', 'Gopal Krishna Gokhale', ['Bal Gangadhar Tilak', 'Dadabhai Naoroji', 'M. G. Ranade'], 'It trained people for public service.'),
 ('Ancient, medieval and modern history', 'The Poona Pact of 1932 was signed between Gandhiji and whom?', 'B. R. Ambedkar', ['Muhammad Ali Jinnah', 'Lord Irwin', 'Ramsay MacDonald'], 'It replaced separate electorates for depressed classes with reserved seats.'),
 ('Ancient, medieval and modern history', 'The Gandhi–Irwin Pact was signed in which year?', '1931', ['1929', '1932', '1935'], 'It led to Gandhiji attending the Second Round Table Conference.'),
 ('Indian and world geography', 'Which Indian state has the largest area under forest cover?', 'Madhya Pradesh', ['Arunachal Pradesh', 'Chhattisgarh', 'Odisha'], 'MP has the largest forest cover by area according to the India State of Forest Reports.'),
 ('Indian and world geography', 'The Thar Desert lies mostly in which state?', 'Rajasthan', ['Gujarat', 'Haryana', 'Punjab'], 'The Great Indian Desert lies mainly in western Rajasthan.'),
 ('Indian and world geography', 'Which river is known as Dakshin Ganga?', 'Godavari', ['Krishna', 'Kaveri', 'Mahanadi'], 'The Godavari is the largest peninsular river.'),
 ('Indian and world geography', 'The Hirakud Dam is built across which river?', 'Mahanadi', ['Godavari', 'Damodar', 'Sutlej'], 'It is in Odisha.'),
 ('Indian and world geography', 'The Bhakra Nangal Dam is on which river?', 'Sutlej', ['Beas', 'Ravi', 'Chenab'], 'It is on the Himachal Pradesh–Punjab border.'),
 ('Indian and world geography', 'Which is the southernmost point of India?', 'Indira Point', ['Kanyakumari', 'Rameswaram', 'Dhanushkodi'], 'Indira Point is in the Great Nicobar Island.'),
 ('Economy and banking', 'Which body compiles the Consumer Price Index for India?', 'National Statistics Office (MoSPI)', ['RBI', 'NITI Aayog', 'Ministry of Commerce'], 'NSO under the Ministry of Statistics publishes CPI.'),
 ('Economy and banking', 'The Wholesale Price Index is released by which office?', 'Office of the Economic Adviser, DPIIT', ['RBI', 'NSO', 'CAG'], 'WPI is released by the Office of the Economic Adviser.'),
 ('Economy and banking', 'Stagflation means what?', 'High inflation together with slow growth and high unemployment', ['Falling prices and high growth', 'Stable prices and full employment', 'Rapid growth with no inflation'], 'Stagnation plus inflation.'),
 ('Economy and banking', 'Which measure shows income inequality, ranging from 0 to 1?', 'Gini coefficient', ['Human Development Index', 'Consumer Price Index', 'Purchasing Managers\' Index'], '0 is perfect equality and 1 is maximum inequality.'),
 ('Art and culture', 'The Ellora caves include temples of which religions?', 'Hindu, Buddhist and Jain', ['Only Buddhist', 'Only Hindu', 'Hindu and Islamic'], 'Ellora has 34 caves of three traditions.'),
 ('Art and culture', 'Thumri is a form of which music?', 'Hindustani music', ['Carnatic music', 'Folk music of Kerala', 'Western classical'], 'It is a light classical Hindustani form.'),
 ('Art and culture', 'The Kailasa temple at Ellora was built by which dynasty?', 'Rashtrakuta', ['Chalukya', 'Pallava', 'Chola'], 'Krishna I built it in the 8th century.'),
 ('Physics', 'The unit of frequency is what?', 'Hertz', ['Newton', 'Pascal', 'Tesla'], 'One hertz is one cycle per second.'),
 ('Chemistry', 'Which gas is known as laughing gas?', 'Nitrous oxide', ['Nitrogen dioxide', 'Carbon monoxide', 'Methane'], 'N₂O causes euphoria and is used as an anaesthetic.'),
 ('Biology', 'Which blood vessels carry blood away from the heart?', 'Arteries', ['Veins', 'Capillaries', 'Lymph vessels'], 'Arteries carry blood away; veins return it.'),
]
for t, q, a, w, x in GS: add(GA, t, q, a, w, x, 'M')

BIHAR = [('Which ancient city in Bihar was the capital of the Licchavi republic?', 'Vaishali', ['Rajgir', 'Champa', 'Pataliputra'], 'Vaishali was the seat of the Vajji confederacy.'),
         ('The First Buddhist Council was held at which place?', 'Rajgriha (Rajgir)', ['Vaishali', 'Pataliputra', 'Kashmir'], 'It was held soon after the Buddha\'s death under Ajatashatru.'),
         ('The Third Buddhist Council was held at Pataliputra under which ruler?', 'Ashoka', ['Ajatashatru', 'Kalashoka', 'Kanishka'], 'It was presided over by Moggaliputta Tissa.'),
         ('Who among these was born in Bihar and was the first President of India?', 'Rajendra Prasad', ['S. Radhakrishnan', 'Zakir Husain', 'V. V. Giri'], 'He was born at Ziradei in Siwan district.'),
         ('Jayaprakash Narayan, who led the 1974 "Total Revolution" movement, was born in which state?', 'Bihar', ['Uttar Pradesh', 'West Bengal', 'Odisha'], 'He was born at Sitabdiara.'),
         ('Kunwar Singh, a leader of the 1857 revolt, belonged to which place in Bihar?', 'Jagdishpur', ['Darbhanga', 'Gaya', 'Purnia'], 'He led the revolt in the Shahabad region.'),
         ('Madhubani painting originated in which region of Bihar?', 'Mithila', ['Magadh', 'Bhojpur', 'Anga'], 'It is also called Mithila painting.'),
         ('Valmiki National Park, Bihar\'s tiger reserve, is in which district?', 'West Champaran', ['Gaya', 'Nalanda', 'Bhagalpur'], 'It borders Nepal\'s Chitwan National Park.'),
         ('Which river joins the Ganga at Patna?', 'Gandak (at Hajipur, opposite Patna)', ['Kosi', 'Mahananda', 'Phalgu'], 'The Gandak meets the Ganga at Hajipur, across from Patna; the Son joins upstream near Patna.'),
         ('Sher Shah Suri\'s tomb is located in which town of Bihar?', 'Sasaram', ['Gaya', 'Arrah', 'Munger'], 'The tomb stands in an artificial lake at Sasaram.'),
         ('Who founded the Shishunaga dynasty\'s capital at Vaishali according to tradition?', 'Shishunaga', ['Bimbisara', 'Ajatashatru', 'Mahapadma Nanda'], 'Shishunaga is said to have moved the capital to Vaishali for a time.'),
         ('Bihar Diwas (Bihar Day) is celebrated on which date?', '22 March', ['1 April', '15 November', '26 January'], 'Bihar was separated from Bengal on 22 March 1912.'),
         ('Which is the oldest university of modern Bihar, established in 1917?', 'Patna University', ['Magadh University', 'Bihar University', 'Nalanda University (new)'], 'Patna University was founded in 1917.'),
         ('Sonepur Mela, famous for cattle trading, is held at the confluence of which rivers?', 'Ganga and Gandak', ['Ganga and Son', 'Kosi and Ganga', 'Gandak and Burhi Gandak'], 'It is held around Kartik Purnima.'),
         ('Which hill in Bihar is sacred to Jains as the place where Mahavira attained nirvana?', 'Pawapuri', ['Parasnath', 'Rajgir', 'Barabar'], 'Mahavira attained nirvana at Pawapuri.'),
         ('The Barabar caves, among the oldest rock-cut caves in India, are in which district of Bihar?', 'Jehanabad', ['Gaya', 'Rohtas', 'Kaimur'], 'They date from the Mauryan period.')]
BIHAR = [b for b in BIHAR if 'Shishunaga dynasty' not in b[0] and 'joins the Ganga at Patna' not in b[0]]
for q, a, w, x in BIHAR: add(GA, 'State GK', q, a, w, x, 'E', exams=['BPSC'])

TR = 'Teaching & Research Aptitude'
for a, b in [(3, 5), (4, 7), (2, 9)]:
    add(TR, 'Mathematical reasoning', f'The ratio of boys to girls in a class is {a} : {b}. If there are {a * 6} boys, how many girls are there?', b * 6, [a * 6 + b, b * 5, (a + b) * 6], f'Each part = {a * 6} ÷ {a} = 6, so girls = {b} × 6 = {b * 6}.', 'E')
for s, t in [(60, 3), (45, 4), (80, 2)]:
    add(TR, 'Mathematical reasoning', f'A car travels at {s} km/h for {t} hours. How far does it go?', f'{s * t} km', [f'{s + t} km', f'{s * (t + 1)} km', f'{s * t // 2} km'], f'Distance = speed × time = {s} × {t} = {s * t} km.', 'E')
for x in [20, 25, 40]:
    add(TR, 'Mathematical reasoning', f'A price rises by {x}%. By what percent must it fall to return to the original?', f'{F(x * 100, 100 + x).numerator / F(x * 100, 100 + x).denominator:.2f}'.rstrip('0').rstrip('.') + '%',
        [f'{x}%', f'{x + 5}%', f'{x // 2}%'], f'Fall needed = {x} ÷ (100 + {x}) × 100.', 'M')
for seq, nxt, why in [([2, 6, 12, 20, 30], 42, 'n(n + 1)'), ([1, 8, 27, 64], 125, 'cubes'), ([3, 5, 9, 17, 33], 65, '×2 − 1'), ([4, 9, 16, 25, 36], 49, 'squares from 2²')]:
    add(TR, 'Mathematical reasoning', f'What comes next: {", ".join(map(str, seq))}, ?', nxt, [nxt + 2, nxt - 3, nxt + 7], f'The pattern is {why}.', 'E')
LR = [('In a valid deductive argument, if the premises are true, the conclusion must be what?', 'True', ['False', 'Probable', 'Unknown'], 'Validity guarantees truth preservation.'),
      ('Which fallacy attacks the person instead of the argument?', 'Ad hominem', ['Straw man', 'Begging the question', 'False dilemma'], 'Ad hominem means "against the person".'),
      ('Assuming what is to be proved within the premises is called what?', 'Begging the question (circular reasoning)', ['Hasty generalisation', 'Red herring', 'Slippery slope'], 'The conclusion is hidden in a premise.'),
      ('Presenting only two options when more exist is which fallacy?', 'False dilemma', ['Ad hominem', 'Straw man', 'Appeal to authority'], 'Also called a false dichotomy.'),
      ('"All S are P" is which type of categorical proposition?', 'Universal affirmative (A)', ['Universal negative (E)', 'Particular affirmative (I)', 'Particular negative (O)'], 'A = all S are P; E = no S are P.'),
      ('Which pair of propositions can both be false but cannot both be true?', 'Contraries (A and E)', ['Contradictories (A and O)', 'Sub-contraries (I and O)', 'Sub-alterns (A and I)'], 'A and E are contraries.')]
for q, a, w, x in LR: add(TR, 'Logical reasoning', q, a, w, x, 'M')
TA3 = [('Teaching aptitude', 'Which of these best describes "differentiated instruction"?', 'Adjusting teaching to learners\' different needs and levels', ['Teaching every learner exactly the same way', 'Separating learners by gender', 'Testing learners more often'], 'Content, process and products are varied to suit learners.'),
       ('Teaching aptitude', 'Peer tutoring means what?', 'Learners teaching and helping each other', ['Parents teaching at home', 'Teachers observing each other', 'Online lectures only'], 'It benefits both tutor and tutee.'),
       ('Teaching aptitude', 'Which device is an example of an educational "hardware" aid?', 'Projector', ['Lesson plan', 'Textbook content', 'Teaching method'], 'Hardware means equipment; software means materials and content.'),
       ('Research aptitude', 'In research, a variable that may affect the result but is not studied is called what?', 'Extraneous (confounding) variable', ['Independent variable', 'Dependent variable', 'Moderator chosen by design'], 'Researchers try to control extraneous variables.'),
       ('Research aptitude', 'Which measure shows the spread of data around the mean?', 'Standard deviation', ['Mode', 'Median', 'Range of years'], 'A larger SD means more spread.'),
       ('Communication', 'Which is a feature of effective classroom communication?', 'Clarity and suitable pace', ['Using difficult words', 'Avoiding questions', 'Speaking very fast'], 'Clear language and pace help understanding.')]
for t, q, a, w, x in TA3: add(TR, t, q, a, w, x, 'E')

LAW3 = [('What does "Sub judice" mean?', 'A matter under judicial consideration', ['A matter already decided', 'A matter outside jurisdiction', 'A matter withdrawn'], 'Comment on sub judice matters is restricted.'),
        ('What does "Amicus curiae" mean?', 'A friend of the court', ['A party to the case', 'A judge\'s clerk', 'A witness for the defence'], 'A person, often a senior lawyer, who assists the court.'),
        ('What does "Bona fide" mean?', 'In good faith', ['In bad faith', 'By force', 'Without consent'], 'Mala fide means in bad faith.'),
        ('What does "Ultra vires" mean?', 'Beyond the powers', ['Within the powers', 'By the way', 'From the beginning'], 'An act beyond legal authority is ultra vires.'),
        ('What does "Ab initio" mean?', 'From the beginning', ['At the end', 'In the meantime', 'For the time being'], 'A void ab initio agreement is void from the start.'),
        ('What does "Suo motu" mean?', 'On its own motion', ['On a party\'s request', 'By mutual consent', 'On appeal'], 'Courts may take up matters suo motu.'),
        ('What does "Locus standi" mean?', 'The right to bring a case before a court', ['The place of the crime', 'The court\'s jurisdiction', 'The standard of proof'], 'PIL relaxed the rule of locus standi.'),
        ('What does "Per incuriam" mean?', 'A decision given through lack of care, ignoring a binding law or precedent', ['A unanimous decision', 'A decision on appeal', 'A decision by consent'], 'Such a decision is not binding as precedent.')]
for q, a, w, x in LAW3: add('Legal Reasoning', 'Other', q, a, w, x, 'E')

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
