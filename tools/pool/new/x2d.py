"""2x batch D (A2Z Prep, original): general studies, UGC NET Paper I, law, accountancy.
Run: python3 tools/pool/new/x2d.py > tools/pool/new/x2d.json"""
import json, random, re, math
from fractions import Fraction as F
random.seed(20261221)
Q = []


def n(x):
    x = F(x)
    if x.denominator == 1: return f'{x.numerator:,}'
    return f'{float(x):,.2f}'.rstrip('0').rstrip('.')


def add(subject, topic, q, right, wrong, m, level='M', exams=None):
    opts = [str(right)]
    for w in map(str, wrong):
        k = 1
        while w in opts:
            mt = re.search(r'\d[\d,]*(\.\d+)?', w); assert mt, (q, w)
            b = F(mt.group(0).replace(',', '')); w = w[:mt.start()] + n(b + k * (10 ** max(0, len(str(int(b))) - 2))) + w[mt.end():]; k += 1
        opts.append(w)
    assert len(set(opts)) == 4, (q, opts)
    random.shuffle(opts)
    d = dict(subject=subject, topic=topic, q=q, o=opts, a=opts.index(str(right)), m=m, level=level)
    if exams: d['exams'] = exams
    Q.append(d)

GA = 'General Awareness'
GS = [
 ('Indian polity and Constitution', 'Which Article provides for the office of the Attorney General of India?', 'Article 76', ['Article 148', 'Article 165', 'Article 124'], 'Article 76: the President appoints the Attorney General.'),
 ('Indian polity and Constitution', 'The Advocate General of a state is appointed by whom?', 'The Governor', ['The Chief Minister', 'The President', 'The High Court Chief Justice'], 'Article 165.'),
 ('Indian polity and Constitution', 'Which Article provides for the Union Public Service Commission?', 'Article 315', ['Article 312', 'Article 324', 'Article 280'], 'Article 315 provides for Public Service Commissions for the Union and the states.'),
 ('Indian polity and Constitution', 'All-India Services can be created under which Article?', 'Article 312', ['Article 315', 'Article 309', 'Article 311'], 'The Rajya Sabha must pass a resolution by a two-thirds majority.'),
 ('Indian polity and Constitution', 'The Election Commission of India is provided for in which Article?', 'Article 324', ['Article 315', 'Article 280', 'Article 338'], 'Article 324 vests superintendence of elections in the Election Commission.'),
 ('Indian polity and Constitution', 'The National Commission for Scheduled Castes is provided for in which Article?', 'Article 338', ['Article 338A', 'Article 340', 'Article 350B'], 'Article 338A is for Scheduled Tribes.'),
 ('Indian polity and Constitution', 'The Right to Education for children aged 6–14 was added as which Article?', 'Article 21A', ['Article 45', 'Article 51A(k)', 'Article 29'], 'The 86th Amendment (2002) added Article 21A.'),
 ('Indian polity and Constitution', 'Which Amendment lowered the voting age from 21 to 18?', '61st Amendment', ['42nd Amendment', '44th Amendment', '73rd Amendment'], 'The 61st Amendment, 1988.'),
 ('Indian polity and Constitution', 'The Right to Property was removed from the Fundamental Rights by which Amendment?', '44th Amendment', ['42nd Amendment', '24th Amendment', '86th Amendment'], 'It is now a legal right under Article 300A.'),
 ('Indian polity and Constitution', 'Who presides over a joint sitting of both Houses of Parliament?', 'The Speaker of the Lok Sabha', ['The President', 'The Vice-President', 'The Prime Minister'], 'Article 108: the Speaker presides.'),
 ('Indian polity and Constitution', 'What is the maximum gap allowed between two sessions of Parliament?', 'Six months', ['Three months', 'One year', 'Four months'], 'Article 85.'),
 ('Indian polity and Constitution', 'Which part of the Constitution deals with Municipalities?', 'Part IX-A', ['Part IX', 'Part X', 'Part XIV'], 'The 74th Amendment added Part IX-A.'),
 ('Indian polity and Constitution', 'The concept of "Concurrent List" was borrowed from which country?', 'Australia', ['Canada', 'USA', 'Ireland'], 'The Concurrent List was inspired by the Australian Constitution.'),
 ('Indian polity and Constitution', 'Who was the chairman of the Drafting Committee of the Constituent Assembly?', 'B. R. Ambedkar', ['Rajendra Prasad', 'B. N. Rau', 'Jawaharlal Nehru'], 'Dr Ambedkar chaired the Drafting Committee.'),
 ('Indian polity and Constitution', 'Who was the permanent President of the Constituent Assembly?', 'Rajendra Prasad', ['Sachchidananda Sinha', 'B. R. Ambedkar', 'H. C. Mukherjee'], 'Sachchidananda Sinha was the temporary President.'),
 ('Ancient, medieval and modern history', 'The Harappan site of Lothal is in which present-day state?', 'Gujarat', ['Rajasthan', 'Haryana', 'Punjab'], 'Lothal had a dockyard.'),
 ('Ancient, medieval and modern history', 'The Great Bath was found at which Harappan site?', 'Mohenjo-daro', ['Harappa', 'Kalibangan', 'Lothal'], 'It is in present-day Sindh, Pakistan.'),
 ('Ancient, medieval and modern history', 'Who wrote the "Arthashastra"?', 'Kautilya', ['Kalidasa', 'Megasthenes', 'Banabhatta'], 'Kautilya (Chanakya) wrote it on statecraft.'),
 ('Ancient, medieval and modern history', '"Indica" was written by which Greek ambassador?', 'Megasthenes', ['Herodotus', 'Ptolemy', 'Fa-Hien'], 'He was Seleucus\'s envoy to Chandragupta Maurya.'),
 ('Ancient, medieval and modern history', 'Which Chinese pilgrim visited India during Harsha\'s reign?', 'Hiuen Tsang (Xuanzang)', ['Fa-Hien', 'I-Tsing', 'Sung Yun'], 'He studied at Nalanda in the 7th century.'),
 ('Ancient, medieval and modern history', 'Who was the founder of the Delhi Sultanate\'s Slave (Mamluk) dynasty?', 'Qutb-ud-din Aibak', ['Iltutmish', 'Balban', 'Razia Sultan'], 'Aibak ruled from 1206.'),
 ('Ancient, medieval and modern history', 'Who introduced the market reforms (price control) in the Delhi Sultanate?', 'Alauddin Khalji', ['Muhammad bin Tughlaq', 'Firoz Shah Tughlaq', 'Balban'], 'Alauddin fixed prices and set up markets in Delhi.'),
 ('Ancient, medieval and modern history', 'The First Battle of Panipat (1526) was fought between Babur and whom?', 'Ibrahim Lodi', ['Rana Sanga', 'Hemu', 'Sher Shah'], 'Babur\'s victory founded the Mughal empire.'),
 ('Ancient, medieval and modern history', 'Who built the Grand Trunk Road in its medieval form?', 'Sher Shah Suri', ['Akbar', 'Ashoka', 'Shah Jahan'], 'Sher Shah rebuilt and extended the road.'),
 ('Ancient, medieval and modern history', 'Who founded the Ghadar Party in 1913?', 'Lala Har Dayal and others', ['Bhagat Singh', 'Subhas Chandra Bose', 'Chandrashekhar Azad'], 'It was founded in San Francisco by Indians abroad.'),
 ('Ancient, medieval and modern history', 'The Non-Cooperation Movement was withdrawn after which incident?', 'Chauri Chaura (1922)', ['Jallianwala Bagh (1919)', 'Kakori (1925)', 'Dandi (1930)'], 'Gandhiji withdrew it after violence at Chauri Chaura.'),
 ('Ancient, medieval and modern history', 'Who gave the slogan "Do or Die"?', 'Mahatma Gandhi', ['Subhas Chandra Bose', 'Bal Gangadhar Tilak', 'Bhagat Singh'], 'He gave it during the Quit India Movement in 1942.'),
 ('Ancient, medieval and modern history', 'The Cabinet Mission came to India in which year?', '1946', ['1942', '1945', '1947'], 'It proposed a plan for transfer of power and a Constituent Assembly.'),
 ('Ancient, medieval and modern history', 'Who was the first woman President of the Indian National Congress?', 'Annie Besant', ['Sarojini Naidu', 'Indira Gandhi', 'Nellie Sengupta'], 'Annie Besant presided over the 1917 Calcutta session.'),
 ('Ancient, medieval and modern history', 'The Simon Commission came to India in which year?', '1928', ['1925', '1930', '1919'], 'It had no Indian member and was boycotted.'),
 ('Indian and world geography', 'Which is the largest freshwater lake in India?', 'Wular Lake', ['Dal Lake', 'Loktak Lake', 'Chilika Lake'], 'Wular Lake is in Jammu and Kashmir; Chilika is brackish.'),
 ('Indian and world geography', 'Loktak Lake, known for floating phumdis, is in which state?', 'Manipur', ['Assam', 'Meghalaya', 'Tripura'], 'Keibul Lamjao National Park floats on Loktak.'),
 ('Indian and world geography', 'The Siachen Glacier lies in which mountain range?', 'Karakoram', ['Zanskar', 'Pir Panjal', 'Ladakh range'], 'It is one of the longest glaciers outside the polar regions.'),
 ('Indian and world geography', 'Which state is the largest producer of coffee in India?', 'Karnataka', ['Kerala', 'Tamil Nadu', 'Assam'], 'Karnataka produces most of India\'s coffee.'),
 ('Indian and world geography', 'Majuli, one of the largest river islands, is in which river?', 'Brahmaputra', ['Ganga', 'Godavari', 'Mahanadi'], 'Majuli is in Assam.'),
 ('Indian and world geography', 'Which pass connects Sikkim with Tibet?', 'Nathu La', ['Zoji La', 'Shipki La', 'Bomdi La'], 'Nathu La lies on the old silk trade route.'),
 ('Indian and world geography', 'The Indira Gandhi Canal mainly irrigates which state?', 'Rajasthan', ['Punjab', 'Gujarat', 'Haryana'], 'It brings water from the Harike barrage to the Thar desert.'),
 ('Indian and world geography', 'Which is the longest river of the world, as commonly accepted?', 'Nile', ['Amazon', 'Yangtze', 'Mississippi'], 'The Nile is commonly taken as the longest (about 6,650 km).'),
 ('Indian and world geography', 'The Great Barrier Reef lies off the coast of which country?', 'Australia', ['New Zealand', 'Indonesia', 'Philippines'], 'It is off Queensland.'),
 ('Indian and world geography', 'Which line separates India and Pakistan in Punjab?', 'Radcliffe Line', ['McMahon Line', 'Durand Line', 'Line of Actual Control'], 'Cyril Radcliffe drew it in 1947.'),
 ('Indian and world geography', 'The McMahon Line is the boundary between India and which country?', 'China', ['Nepal', 'Pakistan', 'Bhutan'], 'It runs along Arunachal Pradesh.'),
 ('Indian and world geography', 'Which planet is known as the "Red Planet"?', 'Mars', ['Jupiter', 'Venus', 'Mercury'], 'Iron oxide gives Mars its red colour.'),
 ('Economy and banking', 'NITI Aayog replaced which body in 2015?', 'Planning Commission', ['Finance Commission', 'National Development Council', 'Inter-State Council'], 'NITI Aayog was set up on 1 January 2015.'),
 ('Economy and banking', 'Who chairs NITI Aayog?', 'The Prime Minister', ['The Finance Minister', 'The President', 'The RBI Governor'], 'The Prime Minister is its ex officio chairperson.'),
 ('Economy and banking', 'The Finance Commission is set up under which Article?', 'Article 280', ['Article 112', 'Article 148', 'Article 266'], 'It is constituted every five years.'),
 ('Economy and banking', 'Disinvestment means what?', 'Selling government stake in public sector enterprises', ['Raising import duties', 'Printing more currency', 'Cutting interest rates'], 'Disinvestment reduces government ownership.'),
 ('Economy and banking', 'Which tax is a direct tax?', 'Income tax', ['GST', 'Customs duty', 'Excise duty'], 'A direct tax is paid by the person on whom it is levied.'),
 ('Economy and banking', 'The economic reforms of liberalisation, privatisation and globalisation in India began in which year?', '1991', ['1985', '1995', '2000'], 'They began with the 1991 budget and policy changes.'),
 ('Art and culture', 'The Khajuraho temples are famous for which architectural style?', 'Nagara style', ['Dravida style', 'Vesara style', 'Indo-Saracenic style'], 'They are fine examples of the northern Nagara style.'),
 ('Art and culture', 'Which festival marks the harvest in Tamil Nadu in mid-January?', 'Pongal', ['Onam', 'Bihu', 'Baisakhi'], 'Pongal is the Tamil harvest festival.'),
 ('Art and culture', 'Gotipua dance is associated with which state?', 'Odisha', ['West Bengal', 'Assam', 'Kerala'], 'Young boys dressed as girls perform it; it is a forerunner of Odissi.'),
 ('Art and culture', 'The Sun Temple at Modhera is in which state?', 'Gujarat', ['Odisha', 'Rajasthan', 'Madhya Pradesh'], 'It was built by the Chalukya (Solanki) king Bhima I.'),
 ('Physics', 'Which law states that current through a conductor is proportional to the voltage across it?', 'Ohm\'s law', ['Faraday\'s law', 'Coulomb\'s law', 'Newton\'s first law'], 'V = IR at constant temperature.'),
 ('Physics', 'Which type of lens is used to correct myopia (short sight)?', 'Concave lens', ['Convex lens', 'Bifocal lens', 'Cylindrical lens'], 'A diverging lens moves the image back onto the retina.'),
 ('Chemistry', 'Which element is the most abundant in the Earth\'s crust?', 'Oxygen', ['Silicon', 'Aluminium', 'Iron'], 'Oxygen is about 46% of the crust by mass.'),
 ('Chemistry', 'Which acid is present in lemons?', 'Citric acid', ['Acetic acid', 'Lactic acid', 'Tartaric acid'], 'Citrus fruits contain citric acid.'),
 ('Biology', 'Which vitamin is produced in the skin in sunlight?', 'Vitamin D', ['Vitamin A', 'Vitamin C', 'Vitamin K'], 'UV-B light helps the skin make vitamin D.'),
 ('Biology', 'Which disease is caused by the bacterium Mycobacterium tuberculosis?', 'Tuberculosis', ['Typhoid', 'Cholera', 'Leprosy'], 'Leprosy is caused by Mycobacterium leprae.'),
 ('Biology', 'Which organ filters blood to form urine?', 'Kidney', ['Liver', 'Lungs', 'Spleen'], 'Nephrons in the kidneys filter blood.'),
 ('Other', 'Which organisation awards the Nobel Peace Prize?', 'The Norwegian Nobel Committee', ['The Royal Swedish Academy of Sciences', 'The United Nations', 'The Nobel Assembly at Karolinska'], 'The Peace Prize is awarded in Oslo.'),
]
for t, q, a, w, x in GS: add(GA, t, q, a, w, x, 'M')

TR = 'Teaching & Research Aptitude'
for a, b, c in [(12, 18, 30), (8, 12, 20), (15, 25, 40)]:
    add(TR, 'Mathematical reasoning', f'If {a} pens cost ₹{b * 10}, how much will {c} pens cost?', f'₹{n(F(b * 10 * c, a))}', [f'₹{n(F(b * 10 * c, a) + 20)}', f'₹{n(b * c)}', f'₹{n(F(b * 10 * a, c))}'], f'Cost of one pen = {b * 10}/{a}; × {c} = ₹{n(F(b * 10 * c, a))}.', 'E')
for x, y in [(60, 40), (75, 25), (80, 60)]:
    add(TR, 'Mathematical reasoning', f'In a class, {x}% passed in English and {y}% passed in Hindi; everyone passed in at least one. What percent passed in both?', f'{x + y - 100}%' if x + y > 100 else '0%', [f'{x - y}%' if x != y else '10%', f'{100 - y}%', f'{min(x, y)}%'],
        f'Both = {x} + {y} − 100 = {max(0, x + y - 100)}%.', 'M')
for k in [6, 8, 10]:
    add(TR, 'Mathematical reasoning', f'How many handshakes happen if each of {k} people shakes hands with every other person once?', k * (k - 1) // 2, [k * (k - 1), k * k // 2, k * (k + 1) // 2], f'{k}C2 = {k} × {k - 1} ÷ 2 = {k * (k - 1) // 2}.', 'M')
for nn, r in [(5, 2), (6, 3), (7, 2)]:
    add(TR, 'Mathematical reasoning', f'In how many ways can {r} people be chosen from {nn}?', math.comb(nn, r), [math.perm(nn, r), math.comb(nn, r) + nn, nn * r], f'{nn}C{r} = {math.comb(nn, r)}.', 'M')
for p, r, t in [(10000, 10, 2), (5000, 8, 3)]:
    add(TR, 'Mathematical reasoning', f'What simple interest does ₹{n(p)} earn at {r}% a year in {t} years?', f'₹{n(F(p * r * t, 100))}', [f'₹{n(F(p * r, 100))}', f'₹{n(F(p * r * t, 100) + 200)}', f'₹{n(F(p) * (F(100 + r, 100) ** t - 1))}'], f'SI = {n(p)} × {r} × {t} ÷ 100.', 'E')
rows = [('Engineering', 450, 380), ('Medicine', 300, 330), ('Law', 150, 210), ('Management', 250, 280), ('Arts', 350, 300)]
tbl = 'Applications (in hundreds) received by a university in 2025 and 2026: ' + '; '.join(f'{a}: {b}, {c}' for a, b, c in rows) + '.'
d = [(c - b) for _, b, c in rows]
i = max(range(5), key=lambda k: F(rows[k][2] - rows[k][1], rows[k][1]))
add(TR, 'Data interpretation', f'{tbl} Which course had the highest percentage increase?', rows[i][0], [r[0] for r in rows if r[0] != rows[i][0]][:3], f'{rows[i][0]}: ({rows[i][2]} − {rows[i][1]}) ÷ {rows[i][1]} = {n(F(rows[i][2] - rows[i][1], rows[i][1]) * 100)}%, the highest.', 'M')
s25, s26 = sum(b for _, b, _ in rows), sum(c for _, _, c in rows)
add(TR, 'Data interpretation', f'{tbl} What was the total number of applications in 2026 (in hundreds)?', s26, [s25, s26 + 50, s26 - 30], f'Sum of the 2026 column = {s26}.', 'E')
add(TR, 'Data interpretation', f'{tbl} Engineering\'s share of all 2025 applications was about what?', f'{n(F(450 * 100, s25))}%', [f'{n(F(380 * 100, s26))}%', f'{n(F(450 * 100, s25) + 5)}%', '25%'], f'450 ÷ {s25} × 100 = {n(F(450 * 100, s25))}%.', 'M')
add(TR, 'Data interpretation', f'{tbl} In how many courses did applications fall from 2025 to 2026?', sum(1 for x in d if x < 0), ['1', '3', '0'] if sum(1 for x in d if x < 0) != 1 else ['2', '3', '0'], 'Engineering and Arts fell.', 'E')
add(TR, 'Data interpretation', f'{tbl} What is the ratio of Law applications in 2025 to Law applications in 2026?', '5 : 7', ['7 : 5', '3 : 4', '2 : 3'], '150 : 210 = 5 : 7.', 'E')
TA2 = [('Teaching aptitude', 'Which method gives learners real problems to solve as the starting point of learning?', 'Problem-based learning', ['Lecture method', 'Rote learning', 'Drill method'], 'Learning is organised around solving real problems.'),
       ('Teaching aptitude', 'Flipped classroom means what?', 'Learners study content at home and do activities in class', ['The teacher only lectures', 'Students teach the teacher', 'Exams come before teaching'], 'Class time is used for discussion and practice.'),
       ('Teaching aptitude', 'Which is a characteristic of a good test?', 'Objectivity', ['Ambiguous items', 'Very long duration', 'Only memory-based items'], 'Reliability, validity, objectivity and usability mark a good test.'),
       ('Teaching aptitude', 'Who gave the concept of "learning by doing"?', 'John Dewey', ['B. F. Skinner', 'Ivan Pavlov', 'Sigmund Freud'], 'Dewey stressed experience and activity in learning.'),
       ('Teaching aptitude', 'Which theory says learners build knowledge from their own experiences?', 'Constructivism', ['Behaviourism', 'Classical conditioning', 'Connectionism'], 'Piaget and Vygotsky are key constructivists.'),
       ('Teaching aptitude', 'Criterion-referenced tests compare a learner\'s performance with what?', 'A fixed standard', ['Other learners in the group', 'National averages only', 'Previous year toppers'], 'Norm-referenced tests compare with other learners.'),
       ('Research aptitude', 'The section of a thesis that reviews earlier studies is called what?', 'Review of literature', ['Abstract', 'Appendix', 'Bibliography'], 'It shows what is already known and the gap.'),
       ('Research aptitude', 'A study that follows the same group over many years is called what?', 'Longitudinal study', ['Cross-sectional study', 'Case study of one day', 'Pilot study'], 'Cross-sectional studies observe at one point in time.'),
       ('Research aptitude', 'Which tool is used to collect data from many respondents through written questions?', 'Questionnaire', ['Interview only', 'Observation', 'Case study'], 'A questionnaire is self-administered.'),
       ('Research aptitude', 'A trial run of a study on a small scale before the main study is called what?', 'Pilot study', ['Ex post facto study', 'Meta-analysis', 'Survey'], 'It tests the tools and procedure.'),
       ('Research aptitude', 'Which ethical principle requires that participants agree after knowing about the study?', 'Informed consent', ['Plagiarism check', 'Peer review', 'Random sampling'], 'Participants must understand and agree freely.'),
       ('Higher education system', 'Which body regulates technical education in India?', 'AICTE', ['UGC', 'NCTE', 'NAAC'], 'The All India Council for Technical Education.'),
       ('Higher education system', 'Which body regulates teacher education in India?', 'NCTE', ['AICTE', 'NCERT', 'UGC'], 'The National Council for Teacher Education.'),
       ('Higher education system', 'Which of these is a central university in Kerala?', 'Central University of Kerala, Kasaragod', ['University of Kerala', 'Mahatma Gandhi University', 'University of Calicut'], 'It was set up in 2009 at Kasaragod.'),
       ('Communication', 'Which of these is a barrier to communication?', 'Using jargon the listener does not know', ['Clear language', 'Feedback', 'Active listening'], 'Jargon is a semantic barrier.'),
       ('Communication', 'Classroom communication is most effective when it is what?', 'Two-way, with feedback', ['One-way only', 'Only written', 'Only through gestures'], 'Feedback lets the teacher check understanding.')]
for t, q, a, w, x in TA2: add(TR, t, q, a, w, x, 'E')

LAW2 = [('What does "Stare decisis" mean?', 'To stand by decided cases (follow precedent)', ['The thing speaks for itself', 'Let the buyer beware', 'Hear the other side'], 'Courts follow earlier decisions on the same point.'),
        ('What does "Ratio decidendi" mean?', 'The reason or principle on which a case is decided', ['A remark made in passing', 'A decision without reasons', 'A dissenting opinion'], 'Obiter dicta are remarks in passing.'),
        ('What does "Obiter dictum" mean?', 'A remark made in passing by a judge', ['The binding principle of a judgment', 'The final order', 'The written petition'], 'It is persuasive, not binding.'),
        ('"Ubi jus ibi remedium" means what?', 'Where there is a right, there is a remedy', ['No one is above the law', 'Let justice be done though the heavens fall', 'The law does not concern itself with trifles'], 'Every right has a remedy in law.'),
        ('"De minimis non curat lex" means what?', 'The law does not concern itself with trifles', ['The voice of the people is the voice of God', 'Ignorance of law is no excuse', 'Let the decision stand'], 'Very small matters are not taken up.'),
        ('Lok Adalats were given statutory status by which Act?', 'Legal Services Authorities Act, 1987', ['Code of Civil Procedure, 1908', 'Arbitration and Conciliation Act, 1996', 'Family Courts Act, 1984'], 'Their awards are deemed decrees of a civil court.'),
        ('The Juvenile Justice (Care and Protection of Children) Act currently in force was passed in which year?', '2015', ['2000', '2006', '2012'], 'The JJ Act, 2015 replaced the 2000 Act.'),
        ('The POCSO Act, protecting children from sexual offences, was enacted in which year?', '2012', ['2005', '2015', '2019'], 'The Protection of Children from Sexual Offences Act, 2012.'),
        ('The Protection of Women from Domestic Violence Act was passed in which year?', '2005', ['2000', '2010', '2013'], 'It came into force on 26 October 2006.'),
        ('Which body appoints judges of the Supreme Court in practice under the present system?', 'The President, on the recommendation of the collegium', ['Parliament by vote', 'The Prime Minister alone', 'The Law Commission'], 'The collegium system came from the Judges cases.'),
        ('What is the retirement age of a Supreme Court judge?', '65 years', ['62 years', '60 years', '70 years'], 'High Court judges retire at 62.'),
        ('A decree of divorce by mutual consent under the Hindu Marriage Act is provided in which section?', 'Section 13B', ['Section 9', 'Section 11', 'Section 24'], 'Section 13B was added in 1976.'),
        ('Under the Limitation Act, 1963, which section allows extension of time for sufficient cause?', 'Section 5', ['Section 3', 'Section 14', 'Section 29'], 'Courts may condone delay in appeals and applications for sufficient cause.'),
        ('What is an FIR?', 'The first information about a cognizable offence recorded by the police', ['A court\'s final judgment', 'A bail order', 'A charge sheet filed after investigation'], 'It sets the criminal law in motion for cognizable offences.'),
        ('Which offences can the police investigate without a magistrate\'s order?', 'Cognizable offences', ['Non-cognizable offences', 'Civil wrongs', 'Compoundable offences only'], 'For non-cognizable offences, a magistrate\'s order is needed.')]
for q, a, w, x in LAW2: add('Legal Reasoning', 'Other', q, a, w, x, 'M')

CA = 'Commerce & Accountancy'
for opening, purch, closing, sales in [(20000, 80000, 30000, 100000), (15000, 60000, 10000, 90000), (40000, 120000, 50000, 150000)]:
    cogs = opening + purch - closing
    add(CA, 'Final accounts and adjustments', f'Opening stock ₹{n(opening)}, purchases ₹{n(purch)}, closing stock ₹{n(closing)} and sales ₹{n(sales)}. What is the gross profit?', f'₹{n(sales - cogs)}',
        [f'₹{n(sales - purch)}', f'₹{n(sales - cogs + 5000)}', f'₹{n(sales - opening - purch)}'], f'Cost of goods sold = {n(opening)} + {n(purch)} − {n(closing)} = {n(cogs)}; GP = {n(sales)} − {n(cogs)} = ₹{n(sales - cogs)}.', 'M')
for cap, liab, assets in [(100000, 40000, None), (250000, 75000, None)]:
    add(CA, 'Accounting concepts', f'Capital is ₹{n(cap)} and liabilities are ₹{n(liab)}. What are the total assets?', f'₹{n(cap + liab)}', [f'₹{n(cap - liab)}', f'₹{n(cap)}', f'₹{n(cap + 2 * liab)}'], 'Assets = Capital + Liabilities.', 'E')
for fc, sp, vc in [(60000, 50, 30), (120000, 80, 50), (45000, 25, 16)]:
    be = F(fc, sp - vc)
    add(CA, 'Cost accounting', f'Fixed costs are ₹{n(fc)}, selling price ₹{sp} per unit and variable cost ₹{vc} per unit. What is the break-even point in units?', n(be),
        [n(F(fc, sp)), n(F(fc, vc)), n(be + 500)], f'BEP = fixed cost ÷ contribution per unit = {n(fc)} ÷ ({sp} − {vc}) = {n(be)} units.', 'M')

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
