"""2x batch C (A2Z Prep, original): law, accountancy, state GK, UGC NET Paper I, general studies.
Run: python3 tools/pool/new/x2c.py > tools/pool/new/x2c.json"""
import json, random, re, math
from fractions import Fraction as F
random.seed(20261220)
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

# ---------- Law (Rajasthan APO and other law papers) ----------
LAW = [
 ('What does the maxim "Audi alteram partem" mean?', 'Hear the other side', ['No one should be a judge in his own cause', 'Let the buyer beware', 'The act does not make one guilty unless the mind is guilty'], 'It is a rule of natural justice: no one should be condemned unheard.'),
 ('What does "Nemo judex in causa sua" mean?', 'No one should be a judge in his own cause', ['Hear the other side', 'Ignorance of law is no excuse', 'Let the decision stand'], 'It is the rule against bias, part of natural justice.'),
 ('What does "Ignorantia juris non excusat" mean?', 'Ignorance of law is no excuse', ['Ignorance of fact is an excuse', 'The law does not concern itself with trifles', 'Hear the other side'], 'A person cannot escape liability by claiming not to know the law.'),
 ('"Actus non facit reum nisi mens sit rea" relates to which idea?', 'An act is not guilty unless the mind is guilty', ['The thing speaks for itself', 'Let the buyer beware', 'You may have the body'], 'Criminal liability generally needs a guilty mind (mens rea) with the act.'),
 ('"Res ipsa loquitur" is used in which branch of law most often?', 'Law of torts (negligence)', ['Constitutional law', 'Company law', 'Law of evidence for confessions'], 'It means "the thing speaks for itself": negligence may be inferred from the facts.'),
 ('What does "Caveat emptor" mean?', 'Let the buyer beware', ['Let the seller beware', 'The thing speaks for itself', 'No one should be a judge in his own cause'], 'The buyer must take care when buying goods.'),
 ('The writ of "Habeas corpus" is issued to do what?', 'Produce a detained person before the court', ['Command a public official to do a duty', 'Stop a lower court from exceeding jurisdiction', 'Ask a person by what authority they hold an office'], 'Habeas corpus means "you may have the body" and protects against unlawful detention.'),
 ('Which writ asks a person "by what authority" he holds a public office?', 'Quo warranto', ['Mandamus', 'Certiorari', 'Prohibition'], 'Quo warranto challenges a person\'s right to hold a public office.'),
 ('Which writ commands a public authority to perform its legal duty?', 'Mandamus', ['Certiorari', 'Habeas corpus', 'Quo warranto'], 'Mandamus means "we command".'),
 ('Under which Article can a High Court issue writs?', 'Article 226', ['Article 32', 'Article 136', 'Article 214'], 'Article 226 gives High Courts power to issue writs, for Fundamental Rights and other purposes.'),
 ('Which Article provides for Special Leave Petitions to the Supreme Court?', 'Article 136', ['Article 32', 'Article 143', 'Article 226'], 'Article 136 lets the Supreme Court grant special leave to appeal.'),
 ('Under which Article can the President seek the Supreme Court\'s advisory opinion?', 'Article 143', ['Article 136', 'Article 72', 'Article 124'], 'Article 143 deals with the advisory jurisdiction of the Supreme Court.'),
 ('From which date did the Bharatiya Nyaya Sanhita, 2023 come into force?', '1 July 2024', ['1 January 2024', '26 January 2024', '1 April 2025'], 'The BNS, BNSS and BSA came into force on 1 July 2024.'),
 ('The Bharatiya Nyaya Sanhita, 2023 replaced which law?', 'Indian Penal Code, 1860', ['Code of Criminal Procedure, 1973', 'Indian Evidence Act, 1872', 'Indian Contract Act, 1872'], 'BNS replaced the IPC; BNSS replaced the CrPC and BSA replaced the Evidence Act.'),
 ('The Bharatiya Sakshya Adhiniyam, 2023 replaced which law?', 'Indian Evidence Act, 1872', ['Indian Penal Code, 1860', 'Code of Criminal Procedure, 1973', 'Code of Civil Procedure, 1908'], 'BSA is the new law of evidence.'),
 ('Under the Indian Contract Act, 1872, an agreement enforceable by law is called what?', 'A contract', ['A proposal', 'A promise', 'A consideration'], 'Section 2(h): an agreement enforceable by law is a contract.'),
 ('An agreement made with a minor is treated as what under Indian law?', 'Void from the beginning (void ab initio)', ['Voidable at the minor\'s option', 'Valid', 'Valid if registered'], 'Mohori Bibee v. Dharmodas Ghose (1903) held a minor\'s agreement void.'),
 ('What is the age of majority under the Indian Majority Act, 1875 (general rule)?', '18 years', ['16 years', '21 years', '25 years'], 'A person attains majority at 18 (21 if under a court-appointed guardian in some cases).'),
 ('Which Article of the Constitution provides for free legal aid?', 'Article 39A', ['Article 21A', 'Article 45', 'Article 51A'], 'Article 39A, added by the 42nd Amendment, directs the State to provide free legal aid.'),
 ('Which Article guarantees protection of life and personal liberty?', 'Article 21', ['Article 19', 'Article 14', 'Article 22'], 'No person shall be deprived of life or personal liberty except by procedure established by law.'),
 ('Protection against double jeopardy is provided by which Article?', 'Article 20(2)', ['Article 20(1)', 'Article 20(3)', 'Article 22(1)'], 'No person shall be prosecuted and punished for the same offence more than once.'),
 ('The right against self-incrimination is in which Article?', 'Article 20(3)', ['Article 20(2)', 'Article 21', 'Article 22(2)'], 'No accused person shall be compelled to be a witness against himself.'),
 ('Within how many hours must an arrested person be produced before a magistrate under Article 22?', '24 hours', ['12 hours', '48 hours', '72 hours'], 'Excluding travel time, within 24 hours of arrest.'),
 ('Which landmark case laid down the "basic structure" doctrine?', 'Kesavananda Bharati v. State of Kerala (1973)', ['Maneka Gandhi v. Union of India (1978)', 'A. K. Gopalan v. State of Madras (1950)', 'Golaknath v. State of Punjab (1967)'], 'The 13-judge bench held that Parliament cannot alter the basic structure.'),
 ('Which case widened Article 21 to require procedure to be fair, just and reasonable?', 'Maneka Gandhi v. Union of India (1978)', ['Kesavananda Bharati (1973)', 'Minerva Mills (1980)', 'Indra Sawhney (1992)'], 'Maneka Gandhi linked Articles 14, 19 and 21.'),
 ('The Vishaka guidelines (1997) concern what?', 'Sexual harassment of women at the workplace', ['Arrest procedures', 'Environmental protection', 'Reservation in promotions'], 'They applied until the POSH Act, 2013 was passed.'),
 ('The "polluter pays" principle is part of which branch of law?', 'Environmental law', ['Contract law', 'Family law', 'Company law'], 'The polluter must pay for the damage caused.'),
 ('The Right to Information Act was passed in which year?', '2005', ['2002', '2009', '2013'], 'The RTI Act, 2005 came fully into force on 12 October 2005.'),
 ('Under the RTI Act, information must normally be supplied within how many days?', '30 days', ['15 days', '45 days', '60 days'], 'Within 30 days of the request; 48 hours where life or liberty is involved.'),
 ('Which court is the highest court of appeal in a state?', 'High Court', ['District Court', 'Sessions Court', 'Lok Adalat'], 'The High Court is the highest court in a state.'),
]
for q, a, w, x in LAW: add('Legal Reasoning', 'Other', q, a, w, x, 'M')

# ---------- Accountancy (UP Auditor and commerce papers) ----------
CA = 'Commerce & Accountancy'
for cost, salv, life in [(50000, 5000, 9), (120000, 12000, 6), (80000, 8000, 8)]:
    d = F(cost - salv, life)
    add(CA, 'Depreciation', f'A machine costs ₹{n(cost)}, has a residual value of ₹{n(salv)} and a useful life of {life} years. What is the yearly depreciation by the straight line method?', f'₹{n(d)}',
        [f'₹{n(F(cost, life))}', f'₹{n(d + 500)}', f'₹{n(F(cost + salv, life))}'], f'({n(cost)} − {n(salv)}) ÷ {life} = ₹{n(d)}.', 'E')
for cost, r in [(100000, 10), (60000, 20), (200000, 15)]:
    v2 = F(cost) * F(100 - r, 100) ** 2
    add(CA, 'Depreciation', f'An asset bought for ₹{n(cost)} is depreciated at {r}% a year by the written down value method. What is its book value after 2 years?', f'₹{n(v2)}',
        [f'₹{n(F(cost) * (100 - 2 * r) / 100)}', f'₹{n(v2 - 1000)}', f'₹{n(F(cost) * F(100 - r, 100))}'], f'{n(cost)} × {(100 - r)}/100 × {(100 - r)}/100 = ₹{n(v2)}.', 'M')
for ca, cl, inv in [(200000, 100000, 50000), (150000, 60000, 30000), (90000, 45000, 15000)]:
    add(CA, 'Other', f'Current assets are ₹{n(ca)} (including stock of ₹{n(inv)}) and current liabilities ₹{n(cl)}. What is the quick ratio?', f'{n(F(ca - inv, cl))} : 1',
        [f'{n(F(ca, cl))} : 1', f'{n(F(ca - inv, cl) + F(1, 2))} : 1', f'{n(F(cl, ca - inv))} : 1'], f'Quick ratio = (CA − stock) ÷ CL = {n(ca - inv)} ÷ {n(cl)} = {n(F(ca - inv, cl))} : 1.', 'M')
for sales, gp in [(500000, 125000), (800000, 160000), (300000, 90000)]:
    add(CA, 'Other', f'Sales are ₹{n(sales)} and gross profit is ₹{n(gp)}. What is the gross profit ratio?', f'{n(F(gp * 100, sales))}%', [f'{n(F(gp * 100, sales - gp))}%', f'{n(F(gp * 100, sales) + 5)}%', f'{n(F(sales - gp, sales) * 100)}%'],
        f'GP ratio = GP ÷ sales × 100 = {n(F(gp * 100, sales))}%.', 'E')
for a, b, c, prof in [(3, 2, 1, 60000), (5, 3, 2, 90000), (2, 2, 1, 75000)]:
    add(CA, 'Partnership and company accounts', f'A, B and C share profits in the ratio {a} : {b} : {c}. What is C\'s share of a profit of ₹{n(prof)}?', f'₹{n(F(prof * c, a + b + c))}',
        [f'₹{n(F(prof * b, a + b + c))}' if b != c else f'₹{n(F(prof * a, a + b + c))}', f'₹{n(F(prof, 3))}', f'₹{n(F(prof * c, a + b + c) + 2000)}'], f'C gets {c}/{a + b + c} of {n(prof)} = ₹{n(F(prof * c, a + b + c))}.', 'E')
for old, newr in [((3, 2), (1, 1)), ((5, 3), (1, 1)), ((2, 1), (3, 2))]:
    a0, b0 = F(old[0], sum(old)), F(old[1], sum(old)); a1, b1 = F(newr[0], sum(newr)), F(newr[1], sum(newr))
    g = b1 - b0
    add(CA, 'Partnership and company accounts', f'A and B share profits {old[0]} : {old[1]}. They change to {newr[0]} : {newr[1]}. What is B\'s gaining ratio?', f'{g.numerator}/{g.denominator}' if g > 0 else 'B sacrifices',
        [f'{a1.numerator}/{a1.denominator}', f'{b0.numerator}/{b0.denominator}', f'{(g + F(1, 10)).numerator}/{(g + F(1, 10)).denominator}'] if g > 0 else ['1/5', '1/10', '1/4'],
        f'Gain = new share − old share = {b1} − {b0} = {g}.', 'M')
for val, rate in [(10000, 18), (25000, 12), (8000, 5)]:
    t = F(val * rate, 100)
    add(CA, 'GST and income tax', f'A seller in Uttar Pradesh sells goods worth ₹{n(val)} to a buyer in the same state at {rate}% GST. How much CGST is charged?', f'₹{n(t / 2)}',
        [f'₹{n(t)}', f'₹{n(t / 2 + 100)}', '₹0'], f'Intra-state sale: GST {rate}% splits into CGST {n(F(rate, 2))}% and SGST {n(F(rate, 2))}%; CGST = ₹{n(t / 2)}.', 'M')
for val, rate in [(40000, 18), (15000, 12)]:
    add(CA, 'GST and income tax', f'Goods worth ₹{n(val)} are sold from Rajasthan to Gujarat at {rate}% GST. Which tax is charged and how much?', f'IGST of ₹{n(F(val * rate, 100))}',
        [f'CGST of ₹{n(F(val * rate, 200))}', f'SGST of ₹{n(F(val * rate, 100))}', f'IGST of ₹{n(F(val * rate, 200))}'], 'Inter-state supply attracts IGST at the full rate.', 'M')
ACC = [('Accounting concepts', 'Which concept assumes that a business will continue to run in the foreseeable future?', 'Going concern', ['Money measurement', 'Consistency', 'Materiality'], 'Assets are valued on the basis that the business will continue.'),
       ('Accounting concepts', 'Which concept records every transaction with two aspects, a debit and a credit?', 'Dual aspect', ['Accrual', 'Realisation', 'Entity'], 'Assets = Liabilities + Capital follows from the dual aspect concept.'),
       ('Accounting concepts', 'Recording expenses in the same period as the revenue they help earn follows which principle?', 'Matching principle', ['Prudence', 'Going concern', 'Historical cost'], 'Expenses are matched with revenues of the period.'),
       ('Journal, ledger and trial balance', 'Which error does NOT affect the agreement of a trial balance?', 'Error of principle', ['Wrong totalling of a ledger account', 'Posting to the wrong side', 'Omitting one side of an entry'], 'Errors of principle, omission and compensating errors do not affect agreement.'),
       ('Journal, ledger and trial balance', 'Goods withdrawn by the owner for personal use are debited to which account?', 'Drawings account', ['Purchases account', 'Capital account', 'Sales account'], 'Drawings A/c Dr. To Purchases A/c.'),
       ('Bank reconciliation', 'A cheque issued but not yet presented for payment makes the pass book balance (credit) what compared with the cash book?', 'Higher', ['Lower', 'Equal', 'Nil'], 'The bank has not yet paid it, so the bank balance is still higher.'),
       ('Bank reconciliation', 'Bank charges debited only in the pass book make the cash book balance what, compared with the pass book?', 'Higher', ['Lower', 'Equal', 'Negative'], 'The cash book has not recorded the charge yet, so it shows more.'),
       ('Auditing', 'Who appoints the Comptroller and Auditor General of India?', 'The President', ['The Prime Minister', 'Parliament', 'The Chief Justice of India'], 'Article 148: the President appoints the CAG.'),
       ('Government accounting', 'All revenues received by the Union Government go into which fund?', 'Consolidated Fund of India', ['Contingency Fund of India', 'Public Account of India', 'National Disaster Response Fund'], 'Article 266(1) sets up the Consolidated Fund.'),
       ('Government accounting', 'The Contingency Fund of India is placed at whose disposal?', 'The President', ['The Finance Minister', 'The CAG', 'The Lok Sabha Speaker'], 'Article 267: it is held by the President to meet unforeseen expenditure.'),
       ('Cost accounting', 'Prime cost is the total of which costs?', 'Direct materials, direct labour and direct expenses', ['All factory overheads', 'Selling and distribution costs', 'Office overheads'], 'Prime cost = direct material + direct labour + direct expenses.'),
       ('Final accounts and adjustments', 'Outstanding salary is shown on which side of the balance sheet?', 'Liabilities side', ['Assets side', 'Not shown', 'Debit side of trading account'], 'It is an amount owed, so it is a current liability.')]
for t, q, a, w, x in ACC: add(CA, t, q, a, w, x, 'E')

# ---------- State GK (sent only to the matching state exam) ----------
BIHAR = [('Which city was the capital of the Magadha empire under the Mauryas?', 'Pataliputra', ['Vaishali', 'Rajgir', 'Gaya'], 'Pataliputra (modern Patna) was the Mauryan capital.'),
         ('Nalanda University was founded under which dynasty?', 'Gupta dynasty', ['Maurya dynasty', 'Pala dynasty', 'Kushan dynasty'], 'It was founded in the 5th century CE, traditionally under Kumaragupta I.'),
         ('Vikramashila University was founded by which ruler?', 'Dharmapala', ['Ashoka', 'Harsha', 'Devapala'], 'The Pala king Dharmapala founded Vikramashila.'),
         ('Where did Gautama Buddha attain enlightenment?', 'Bodh Gaya', ['Sarnath', 'Kushinagar', 'Lumbini'], 'He attained enlightenment under the Bodhi tree at Bodh Gaya.'),
         ('Vardhamana Mahavira was born at which place in Bihar?', 'Kundagrama, near Vaishali', ['Pawapuri', 'Rajgir', 'Gaya'], 'Mahavira was born at Kundagrama near Vaishali.'),
         ('Gandhiji\'s first satyagraha in India (1917) was at which place in Bihar?', 'Champaran', ['Darbhanga', 'Bhagalpur', 'Munger'], 'The Champaran Satyagraha supported indigo farmers.'),
         ('Bihar was separated from which province in 1912?', 'Bengal Presidency', ['United Provinces', 'Central Provinces', 'Orissa'], 'Bihar and Orissa province was formed from the Bengal Presidency in 1912.'),
         ('Chhath Puja, a major festival of Bihar, is dedicated to whom?', 'The Sun God', ['Lord Shiva', 'Goddess Durga', 'Lord Vishnu'], 'Chhath is devoted to Surya and Chhathi Maiya.'),
         ('Which river is called the "Sorrow of Bihar"?', 'Kosi', ['Son', 'Gandak', 'Bagmati'], 'The Kosi floods often and changes course.'),
         ('Who was the first Chief Minister of Bihar?', 'Shri Krishna Sinha', ['Anugrah Narayan Sinha', 'Karpoori Thakur', 'Rajendra Prasad'], 'Shri Krishna Sinha (Sri Babu) was Bihar\'s first Chief Minister.')]
for q, a, w, x in BIHAR: add('General Awareness', 'State GK', q, a, w, x, 'E', exams=['BPSC'])
MP = [('Which is the state animal of Madhya Pradesh?', 'Barasingha (swamp deer)', ['Tiger', 'Blackbuck', 'Leopard'], 'The hard-ground barasingha is MP\'s state animal.'),
      ('The Khajuraho group of temples was built mainly by which dynasty?', 'Chandela', ['Paramara', 'Kalachuri', 'Pratihara'], 'The Chandelas built them between about 950 and 1050 CE.'),
      ('Sanchi Stupa was originally commissioned by which emperor?', 'Ashoka', ['Kanishka', 'Harsha', 'Chandragupta II'], 'The Great Stupa at Sanchi dates from Ashoka\'s time.'),
      ('Bhimbetka rock shelters, a World Heritage Site, are in which district of Madhya Pradesh?', 'Raisen', ['Sehore', 'Vidisha', 'Hoshangabad'], 'Bhimbetka lies in Raisen district.'),
      ('The Narmada river originates at which place?', 'Amarkantak', ['Mahabaleshwar', 'Pachmarhi', 'Mhow'], 'The Narmada rises at Amarkantak in Anuppur district.'),
      ('Kanha National Park lies mainly in which districts?', 'Mandla and Balaghat', ['Shivpuri and Gwalior', 'Panna and Chhatarpur', 'Seoni and Chhindwara'], 'Kanha is in Mandla and Balaghat districts.'),
      ('Madhya Pradesh was formed on which date?', '1 November 1956', ['26 January 1950', '1 November 2000', '15 August 1947'], 'It was formed under the States Reorganisation Act on 1 November 1956.'),
      ('Which is the highest peak of Madhya Pradesh?', 'Dhupgarh', ['Amarkantak', 'Guru Shikhar', 'Mahendragiri'], 'Dhupgarh in the Satpura range near Pachmarhi is the highest point.'),
      ('The Bhopal gas tragedy took place in which year?', '1984', ['1982', '1986', '1990'], 'The gas leak happened on the night of 2–3 December 1984.'),
      ('Which hill station of Madhya Pradesh is called the "Queen of Satpura"?', 'Pachmarhi', ['Mandu', 'Amarkantak', 'Shivpuri'], 'Pachmarhi is in Narmadapuram district.')]
for q, a, w, x in MP: add('General Awareness', 'State GK', q, a, w, x, 'E', exams=['MPPSC'])
AP = [('Andhra State was formed on 1 October 1953 after the death of which leader on fast?', 'Potti Sriramulu', ['Tanguturi Prakasam', 'Alluri Sitarama Raju', 'N. G. Ranga'], 'Potti Sriramulu died after a 58-day fast in 1952.'),
      ('Who was the first Chief Minister of Andhra State (1953)?', 'Tanguturi Prakasam', ['Neelam Sanjiva Reddy', 'Bezawada Gopala Reddy', 'Damodaram Sanjivayya'], 'Tanguturi Prakasam, "Andhra Kesari", was the first Chief Minister.'),
      ('Kuchipudi dance takes its name from a village in which district of Andhra Pradesh?', 'Krishna', ['Guntur', 'Nellore', 'Kurnool'], 'Kuchipudi village is in Krishna district.'),
      ('The Amaravati Stupa belongs to which religion?', 'Buddhism', ['Jainism', 'Hinduism', 'Sikhism'], 'It is an important early Buddhist stupa on the Krishna river.'),
      ('The Sriharikota launch centre of ISRO is in which district of Andhra Pradesh?', 'Tirupati (formerly Nellore)', ['Prakasam', 'Kadapa', 'Anantapur'], 'Satish Dhawan Space Centre is at Sriharikota.'),
      ('Which lake in Andhra Pradesh is the second largest brackish water lagoon in India?', 'Pulicat Lake', ['Kolleru Lake', 'Chilika Lake', 'Vembanad Lake'], 'Pulicat, on the AP–Tamil Nadu border, is second to Chilika.'),
      ('Kolleru Lake lies between the deltas of which two rivers?', 'Godavari and Krishna', ['Krishna and Pennar', 'Godavari and Vamsadhara', 'Tungabhadra and Krishna'], 'Kolleru is a freshwater lake between the two deltas.'),
      ('Alluri Sitarama Raju led which uprising?', 'The Rampa Rebellion (1922–24)', ['The Champaran Satyagraha', 'The Moplah Rebellion', 'The Vellore Mutiny'], 'He led tribal people in the Rampa Rebellion.')]
for q, a, w, x in AP: add('General Awareness', 'State GK', q, a, w, x, 'E', exams=['APG1'])

# ---------- UGC NET Paper I ----------
TR = 'Teaching & Research Aptitude'
for rows in [[('2022', 120, 80), ('2023', 150, 90), ('2024', 180, 120), ('2025', 200, 150)]]:
    tbl = 'Students admitted (Science, Arts) in a college: ' + '; '.join(f'{y}: {a}, {b}' for y, a, b in rows) + '.'
    tot = [a + b for _, a, b in rows]
    add(TR, 'Data interpretation', f'{tbl} What was the total admission in 2024?', tot[2], [tot[1], tot[3], tot[2] + 20], f'{rows[2][1]} + {rows[2][2]} = {tot[2]}.', 'E')
    g = F(tot[3] - tot[0], tot[0]) * 100
    add(TR, 'Data interpretation', f'{tbl} By what percent did total admission rise from 2022 to 2025?', f'{n(g)}%', [f'{n(g + 10)}%', f'{n(F(tot[3] - tot[0], tot[3]) * 100)}%', f'{n(g - 5)}%'], f'({tot[3]} − {tot[0]}) ÷ {tot[0]} × 100 = {n(g)}%.', 'M')
    r = F(sum(a for _, a, _ in rows), sum(b for _, _, b in rows))
    add(TR, 'Data interpretation', f'{tbl} What is the ratio of total Science to total Arts admissions over the four years?', f'{r.numerator} : {r.denominator}', [f'{r.denominator} : {r.numerator}', f'{r.numerator + 1} : {r.denominator}', '3 : 2' if f'{r.numerator} : {r.denominator}' != '3 : 2' else '4 : 3'],
        f'{sum(a for _, a, _ in rows)} : {sum(b for _, _, b in rows)} = {r.numerator} : {r.denominator}.', 'M')
    av = F(sum(b for _, _, b in rows), 4)
    add(TR, 'Data interpretation', f'{tbl} What was the average Arts admission per year?', n(av), [n(av + 10), n(F(sum(a for _, a, _ in rows), 4)), n(av - 5)], f'{" + ".join(str(b) for _, _, b in rows)} = {sum(b for _, _, b in rows)}; ÷ 4 = {n(av)}.', 'E')
ICT = [('Which protocol is used to send email?', 'SMTP', ['FTP', 'HTTP', 'POP3 only for sending'], 'SMTP sends mail; POP3 and IMAP retrieve it.'),
       ('What does "IP" in IP address stand for?', 'Internet Protocol', ['Internal Program', 'Internet Provider', 'Indexed Page'], 'An IP address identifies a device on a network.'),
       ('How many bits are there in an IPv4 address?', '32', ['64', '128', '16'], 'IPv4 uses 32 bits; IPv6 uses 128.'),
       ('Which of these is an open-source operating system?', 'Linux', ['Windows', 'macOS', 'iOS'], 'Linux is released under open-source licences.'),
       ('What does "MOOC" stand for?', 'Massive Open Online Course', ['Multiple Online Open Class', 'Main Open Online Curriculum', 'Massive Offline Open Course'], 'MOOCs are open online courses for large numbers of learners.'),
       ('Which is India\'s national e-library platform for students and researchers?', 'National Digital Library of India', ['SWAYAM Prabha', 'DIKSHA', 'e-PG Pathshala only'], 'NDLI, developed by IIT Kharagpur, hosts digital learning resources.'),
       ('Which of these is NOT a web browser?', 'Linux', ['Firefox', 'Chrome', 'Safari'], 'Linux is an operating system.'),
       ('In computing, "phishing" means what?', 'Tricking people into revealing personal details through fake messages or sites', ['Speeding up a computer', 'Backing up files', 'Compressing data'], 'Phishing is a social-engineering attack.')]
for q, a, w, x in ICT: add(TR, 'ICT', q, a, w, x, 'E')
ENV = [('The Kyoto Protocol is linked to which issue?', 'Reduction of greenhouse gas emissions', ['Protection of the ozone layer', 'Biodiversity conservation', 'Trade in endangered species'], 'It was adopted in 1997 under the UNFCCC.'),
       ('The Montreal Protocol (1987) aims to protect what?', 'The ozone layer', ['Wetlands', 'Migratory birds', 'Coral reefs'], 'It phases out ozone-depleting substances.'),
       ('The Paris Agreement aims to limit global warming to well below how many °C above pre-industrial levels?', '2 °C', ['1 °C', '3 °C', '4 °C'], 'It aims for well below 2 °C and efforts to limit it to 1.5 °C.'),
       ('Which gas is the main contributor to the greenhouse effect by volume of emissions from human activity?', 'Carbon dioxide', ['Nitrogen', 'Oxygen', 'Argon'], 'CO₂ is the largest human-caused greenhouse gas.'),
       ('The Ramsar Convention is about the conservation of what?', 'Wetlands', ['Forests', 'Deserts', 'Mountains'], 'It was signed at Ramsar, Iran, in 1971.'),
       ('How many Sustainable Development Goals did the UN adopt in 2015?', '17', ['8', '12', '21'], 'The 2030 Agenda has 17 SDGs.'),
       ('PM2.5 refers to particles of what size?', '2.5 micrometres or less in diameter', ['2.5 millimetres', '25 micrometres', '0.25 nanometres'], 'Fine particles of 2.5 µm or less can enter deep into the lungs.')]
for q, a, w, x in ENV: add(TR, 'People, development and environment', q, a, w, x, 'E')
LOG = [('In Indian logic (Nyaya), knowledge gained by inference is called what?', 'Anumana', ['Pratyaksha', 'Upamana', 'Shabda'], 'Anumana is inference; pratyaksha is perception.'),
       ('Knowledge gained by comparison or analogy in Indian logic is called what?', 'Upamana', ['Anumana', 'Arthapatti', 'Anupalabdhi'], 'Upamana means comparison.'),
       ('Which pramana means "verbal testimony"?', 'Shabda', ['Pratyaksha', 'Upamana', 'Anumana'], 'Shabda is knowledge from reliable words or testimony.'),
       ('An argument in which the conclusion follows necessarily from the premises is called what?', 'Deductive', ['Inductive', 'Analogical', 'Fallacious'], 'Valid deduction guarantees the conclusion if the premises are true.'),
       ('"All men are mortal; Socrates is a man; so Socrates is mortal" is an example of what?', 'A categorical syllogism', ['An inductive generalisation', 'An analogy', 'A circular argument'], 'It has two premises and a conclusion with three terms.'),
       ('Two propositions that cannot both be true and cannot both be false are called what?', 'Contradictories', ['Contraries', 'Sub-contraries', 'Sub-alterns'], 'In the square of opposition, A and O (and E and I) are contradictories.')]
for q, a, w, x in LOG: add(TR, 'Logical reasoning', q, a, w, x, 'M')
for a, d, k in [(5, 4, 12), (2, 3, 10), (7, 5, 15)]:
    add(TR, 'Mathematical reasoning', f'What is the {k}th term of the arithmetic progression {a}, {a + d}, {a + 2 * d}, …?', a + (k - 1) * d, [a + k * d, a + (k - 2) * d, a * k], f'a + (n − 1)d = {a} + {k - 1} × {d} = {a + (k - 1) * d}.', 'E')
for p, r in [(3, 2), (2, 3)]:
    add(TR, 'Mathematical reasoning', f'What is the sum of the first 5 terms of the geometric progression {p}, {p * r}, {p * r * r}, …?', p * (r ** 5 - 1) // (r - 1), [p * r ** 4, p * r ** 5, p * (r ** 5 - 1) // (r - 1) + p], f'S = a(rⁿ − 1)/(r − 1) = {p}({r}⁵ − 1)/({r} − 1) = {p * (r ** 5 - 1) // (r - 1)}.', 'M')

# ---------- General studies (UPSC and state PSCs) ----------
GS = [('Indian polity and Constitution', 'Which Schedule of the Constitution contains the anti-defection provisions?', 'Tenth Schedule', ['Ninth Schedule', 'Eighth Schedule', 'Seventh Schedule'], 'The 52nd Amendment (1985) added the Tenth Schedule.'),
      ('Indian polity and Constitution', 'The Seventh Schedule of the Constitution deals with what?', 'Division of powers between the Union and the states', ['Languages', 'Oaths', 'Tribal areas'], 'It has the Union, State and Concurrent Lists.'),
      ('Indian polity and Constitution', 'Who decides whether a bill is a Money Bill?', 'The Speaker of the Lok Sabha', ['The President', 'The Chairman of the Rajya Sabha', 'The Finance Minister'], 'Article 110(3): the Speaker\'s decision is final.'),
      ('Indian polity and Constitution', 'The Inter-State Council is provided for in which Article?', 'Article 263', ['Article 280', 'Article 312', 'Article 356'], 'Article 263 lets the President set up an Inter-State Council.'),
      ('Indian polity and Constitution', 'Which Article deals with the imposition of President\'s Rule in a state?', 'Article 356', ['Article 352', 'Article 360', 'Article 365'], 'Article 356 covers failure of constitutional machinery in a state.'),
      ('Indian polity and Constitution', 'Financial Emergency is provided for under which Article?', 'Article 360', ['Article 352', 'Article 356', 'Article 365'], 'Article 360 has never been invoked.'),
      ('Ancient, medieval and modern history', 'Who was the founder of the Vijayanagara Empire?', 'Harihara and Bukka', ['Krishnadeva Raya', 'Deva Raya II', 'Rama Raya'], 'The Sangama brothers founded it in 1336.'),
      ('Ancient, medieval and modern history', 'The Permanent Settlement of Bengal (1793) was introduced by whom?', 'Lord Cornwallis', ['Lord Wellesley', 'Warren Hastings', 'Lord Dalhousie'], 'It fixed land revenue with zamindars permanently.'),
      ('Ancient, medieval and modern history', 'The Doctrine of Lapse is associated with which Governor-General?', 'Lord Dalhousie', ['Lord Curzon', 'Lord Wellesley', 'Lord Bentinck'], 'Dalhousie annexed states such as Satara and Jhansi under it.'),
      ('Ancient, medieval and modern history', 'The Subsidiary Alliance system was introduced by whom?', 'Lord Wellesley', ['Lord Cornwallis', 'Lord Dalhousie', 'Lord Hastings'], 'Wellesley introduced it around 1798.'),
      ('Ancient, medieval and modern history', 'Who founded the Brahmo Samaj?', 'Raja Ram Mohan Roy', ['Debendranath Tagore', 'Keshab Chandra Sen', 'Swami Dayananda'], 'He founded the Brahmo Sabha in 1828.'),
      ('Ancient, medieval and modern history', 'The Arya Samaj was founded in 1875 by whom?', 'Swami Dayananda Saraswati', ['Swami Vivekananda', 'Raja Ram Mohan Roy', 'Jyotiba Phule'], 'It was founded in Bombay in 1875.'),
      ('Ancient, medieval and modern history', 'The partition of Bengal was announced in 1905 by which Viceroy?', 'Lord Curzon', ['Lord Minto', 'Lord Ripon', 'Lord Hardinge'], 'It was annulled in 1911.'),
      ('Ancient, medieval and modern history', 'The Lucknow Pact of 1916 was between which two organisations?', 'Indian National Congress and Muslim League', ['Congress and Hindu Mahasabha', 'Muslim League and the British', 'Congress and Swaraj Party'], 'The two agreed on joint demands for reforms.'),
      ('Indian and world geography', 'Which Indian river flows through a rift valley and drains into the Arabian Sea?', 'Narmada', ['Godavari', 'Krishna', 'Mahanadi'], 'The Narmada (and Tapi) flow west through rift valleys.'),
      ('Indian and world geography', 'The Western Ghats are known as what in Kerala?', 'Sahyadri is the general name; in Kerala they include the Anamalai and Cardamom Hills', ['Nilgiris only', 'Aravallis', 'Shivaliks'], 'The Western Ghats (Sahyadri) include the Anamalai and Cardamom Hills in Kerala.'),
      ('Indian and world geography', 'Which is the oldest mountain range in India?', 'Aravalli', ['Himalaya', 'Satpura', 'Western Ghats'], 'The Aravallis are among the oldest fold mountains in the world.'),
      ('Indian and world geography', 'Laterite soil is formed mainly by what process?', 'Leaching in areas of high temperature and heavy rain', ['Deposition by rivers', 'Wind action in deserts', 'Volcanic eruptions'], 'Heavy rain leaches silica, leaving iron and aluminium oxides.'),
      ('Indian and world geography', 'The Tropic of Capricorn passes through which of these countries?', 'Brazil', ['India', 'Egypt', 'Mexico'], 'It crosses Brazil, Australia, South Africa and others.'),
      ('Indian and world geography', 'Which strait connects the Red Sea with the Gulf of Aden?', 'Bab-el-Mandeb', ['Strait of Hormuz', 'Strait of Gibraltar', 'Bosphorus'], 'Bab-el-Mandeb lies between Yemen and Djibouti/Eritrea.'),
      ('Art and culture', 'Which classical dance form originated in Manipur?', 'Manipuri', ['Sattriya', 'Odissi', 'Mohiniyattam'], 'Manipuri dance is linked with Vaishnavite themes like the Ras Lila.'),
      ('Art and culture', 'Sattriya dance was introduced by which saint?', 'Srimanta Sankardev', ['Chaitanya Mahaprabhu', 'Kabir', 'Namdev'], 'Sankardev introduced it in Assam in the 15th–16th century.'),
      ('Art and culture', 'The Hampi group of monuments belongs to which empire?', 'Vijayanagara', ['Chola', 'Chalukya', 'Hoysala'], 'Hampi was the Vijayanagara capital.'),
      ('Art and culture', 'The Brihadeeswarar Temple at Thanjavur was built by whom?', 'Rajaraja Chola I', ['Rajendra Chola', 'Narasimhavarman I', 'Krishnadeva Raya'], 'It was completed around 1010 CE.'),
      ('Economy and banking', 'GDP measured at constant prices shows what?', 'Real growth, removing the effect of price changes', ['Nominal growth including inflation', 'Only government spending', 'Only exports'], 'Real GDP uses base-year prices.'),
      ('Economy and banking', 'Fiscal deficit is best described as what?', 'Total expenditure minus total receipts excluding borrowings', ['Revenue expenditure minus revenue receipts', 'Imports minus exports', 'Interest payments only'], 'It shows how much the government must borrow.'),
      ('Economy and banking', 'Which index is used by the RBI as the main measure for its inflation target?', 'Consumer Price Index (Combined)', ['Wholesale Price Index', 'GDP deflator', 'Index of Industrial Production'], 'The flexible inflation target is set in terms of CPI-Combined.'),
      ('Economy and banking', 'The RBI\'s inflation target under the flexible inflation targeting framework is what?', '4% with a band of ±2%', ['2% with a band of ±1%', '5% with a band of ±1%', '6% with no band'], 'The target is 4% CPI inflation with a tolerance band of 2% to 6%.'),
      ('Physics', 'Why does the sky appear blue?', 'Scattering of shorter wavelengths of light by the atmosphere', ['Reflection from oceans', 'Absorption of red light by clouds', 'Refraction by ice crystals'], 'Blue light scatters more (Rayleigh scattering).'),
      ('Chemistry', 'Which gas is used in the manufacture of vanaspati (hydrogenated oil)?', 'Hydrogen', ['Nitrogen', 'Oxygen', 'Chlorine'], 'Vegetable oils are hydrogenated with a nickel catalyst.'),
      ('Biology', 'Which part of the brain controls balance and coordination?', 'Cerebellum', ['Cerebrum', 'Medulla oblongata', 'Hypothalamus'], 'The cerebellum coordinates movement and balance.'),
      ('Biology', 'Which disease is caused by a deficiency of iodine?', 'Goitre', ['Rickets', 'Beriberi', 'Pellagra'], 'Iodine is needed for thyroid hormones.')]
GS = [g for g in GS if 'Western Ghats are known as' not in g[1]]
for t, q, a, w, x in GS: add('General Awareness', t, q, a, w, x, 'M')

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
