"""Mock tests for the December 2026 3x content push (A2Z Prep).
Builds the question files under tools/mocks/ (only if missing) and defines MOCKS entries.
Sources: questions written for this push (tools/pool/new/*_x3.json) plus original pool questions not yet used in any mock,
and freshly generated numerical-answer items (computed in code). Run directly to (re)write the files:
    python3 tools/mocks_x3.py --write"""
import json, os, random, math, sys
from fractions import Fraction as F

TOOLS = os.path.dirname(os.path.abspath(__file__))
MK = os.path.join(TOOLS, 'mocks')
L = 'ABCD'


def _n(x):
    x = F(x)
    return str(x.numerator) if x.denominator == 1 else f'{float(x):.2f}'.rstrip('0').rstrip('.')


# ---------- extra hand-written content used only in these mocks ----------
DM2 = [
 ('A bank branch manager notices that a junior officer approved a loan slightly outside policy to help a farmer in distress after floods. The loan is well secured. What should the manager do?', 'Record the deviation, regularise it through the proper approval and brief the officer on policy', ['Cancel the loan immediately', 'Suspend the officer without inquiry', 'Ignore it because the cause was good'], 'Good intent does not remove the need for process; regularise and coach.'),
 ('A company must choose a site for a new plant. Site X is cheaper; site Y is costlier but near a skilled workforce and a highway. Which factor should weigh most for a long-term plant?', 'Total long-run cost including labour availability and logistics', ['Only the land price', 'The manager\'s home town', 'Which site was suggested first'], 'Long-run total cost, not the initial price alone, decides location.'),
 ('A product recall would cost ₹2 crore, but a known defect could injure a few users. What should the company do?', 'Recall the product, because customer safety comes first', ['Continue sales and handle lawsuits later', 'Quietly change the design for new units only', 'Blame the users'], 'Safety risks require a recall regardless of cost.'),
 ('An NGO receives a large donation from a company with a poor environmental record, on condition of publicity. The NGO works on clean rivers. What is the most sensible course?', 'Evaluate whether accepting harms its mission and credibility, and accept only with transparent terms', ['Accept without thinking', 'Reject all corporate donations forever', 'Accept but hide the donor'], 'Weigh mission fit and credibility; transparency is essential.'),
 ('Two departments blame each other for a delayed project. As the project head, the first step should be to:', 'Bring both teams together to map the delays against facts and agree on fixes', ['Punish the department you suspect', 'Escalate to the CEO at once', 'Extend the deadline without discussion'], 'Fact-based joint review resolves blame and focuses on solutions.'),
 ('A new employee is highly productive but often rude to colleagues. The manager should:', 'Give clear feedback on behaviour, set expectations and support improvement', ['Ignore it because output is high', 'Dismiss the employee immediately', 'Ask colleagues to tolerate it'], 'Performance includes conduct; address it directly and fairly.'),
 ('A school principal must cut one activity due to budget limits: the science lab upgrade or the annual festival. Exams require practical work. What should be preferred?', 'Keep the science lab upgrade and run a smaller festival', ['Cancel the lab and keep the full festival', 'Cancel both', 'Borrow money without approval'], 'Core learning needs take priority; the festival can be scaled down.'),
 ('A manager learns that a top client wants a discount the company cannot afford. The best response is to:', 'Explain the limits and offer added value or flexible terms instead of a loss-making price', ['Agree to the discount to keep the client', 'Refuse rudely', 'Promise and later deliver less'], 'Protect margins while preserving the relationship.'),
 ('During a crisis, a company spokesperson does not yet know the cause of an accident. The best public statement is to:', 'Share what is known, admit what is not yet known and promise regular updates', ['Guess a cause to calm people', 'Say nothing for weeks', 'Blame the workers'], 'Honest, timely communication builds trust in a crisis.'),
 ('A team can meet a deadline only by working the whole weekend; the client would accept a two-day delay. The leader should:', 'Discuss with the client and team, and choose the option that protects quality and team health', ['Force the weekend work without asking', 'Miss the deadline without informing the client', 'Lower quality to finish early'], 'Consult stakeholders when a small delay is acceptable.'),
]
IE = [
 ('A business that starts small with a scalable, innovative idea and seeks rapid growth is usually called a:', 'start-up', ['cooperative society', 'public sector unit', 'sole trading shop'], 'Start-ups aim at scalable growth based on innovation.'),
 ('The Startup India initiative was launched by the Government of India in:', '2016', ['2010', '2014', '2020'], 'Startup India was launched on 16 January 2016.'),
 ('An investor who funds early-stage start-ups with personal money is called an:', 'angel investor', ['investment banker', 'auditor', 'bank manager'], 'Angel investors are individuals who back early ventures.'),
 ('Venture capital is mainly provided to:', 'high-growth businesses with high risk', ['government departments', 'retired employees', 'only large listed companies'], 'VC funds invest in risky but high-potential firms for equity.'),
 ('A minimum viable product (MVP) is:', 'the simplest version of a product that can be tested with real users', ['the final perfect product', 'the most expensive version', 'a legal document'], 'An MVP helps learn from customers quickly with little cost.'),
 ('Which legal right protects a new invention for a limited period?', 'Patent', ['Trademark', 'Copyright', 'Franchise'], 'Patents protect inventions; trademarks protect brand marks; copyright protects creative works.'),
 ('A trademark protects:', 'a brand name, logo or symbol', ['an invention', 'a novel', 'a land title'], 'Trademarks identify the source of goods or services.'),
 ('"Disruptive innovation" was a concept popularised by:', 'Clayton Christensen', ['Peter Drucker', 'Philip Kotler', 'Michael Porter'], 'Christensen described how simpler, cheaper products can displace incumbents.'),
 ('Bootstrapping in entrepreneurship means:', 'funding a business from personal savings and its own revenue', ['borrowing from many banks', 'listing on the stock exchange', 'selling the company early'], 'Bootstrapped firms grow without outside investors.'),
 ('A "unicorn" is a privately held start-up valued at:', 'over 1 billion US dollars', ['over 1 million US dollars', 'over ₹1 crore', 'over 1 trillion US dollars'], 'The term was coined by Aileen Lee in 2013.'),
 ('Atal Innovation Mission (AIM) is run under:', 'NITI Aayog', ['RBI', 'SEBI', 'Ministry of Defence'], 'AIM, including Atal Tinkering Labs, is a NITI Aayog initiative.'),
 ('Design thinking usually begins with:', 'empathising with users to understand their needs', ['setting the price', 'hiring a large team', 'filing for a patent'], 'The design-thinking cycle starts with empathy, then define, ideate, prototype and test.'),
 ('A business model where customers pay a recurring fee for continued access is the:', 'subscription model', ['franchise model', 'auction model', 'barter model'], 'Subscriptions (e.g. streaming) charge periodically.'),
 ('In the Business Model Canvas, "value proposition" means:', 'the benefit a product offers customers', ['the company\'s share price', 'the cost of raw materials', 'the number of employees'], 'It describes why customers would choose the product.'),
 ('A pivot in a start-up means:', 'changing strategy or product based on learning from the market', ['closing the company', 'raising prices only', 'hiring a new CEO only'], 'Pivots redirect the business when the first plan does not work.'),
 ('Which of these is an example of social entrepreneurship?', 'A venture selling low-cost solar lamps to villages without power', ['A luxury watch brand', 'A casino', 'A real-estate speculation firm'], 'Social enterprises aim at social impact along with sustainability.'),
 ('Crowdfunding means:', 'raising small amounts of money from many people, usually online', ['a bank loan', 'government subsidy only', 'issuing bonds'], 'Platforms let many backers contribute small sums.'),
 ('The "lean start-up" approach emphasises:', 'build–measure–learn cycles to reduce waste', ['large upfront investment', 'avoiding customer feedback', 'long secret development'], 'Eric Ries\'s lean start-up uses rapid experiments.'),
 ('Incubators mainly help start-ups by providing:', 'workspace, mentoring and early support', ['only bank loans', 'government jobs', 'tax exemptions only'], 'Incubators nurture early ventures.'),
 ('Intellectual property rights mainly encourage innovation by:', 'giving creators exclusive rights to benefit from their work for a time', ['banning all copying forever', 'making all ideas public property immediately', 'reducing competition to zero'], 'Temporary exclusivity rewards innovation.'),
]
COMP = [
 ('Which of these is an output device?', 'Printer', ['Keyboard', 'Mouse', 'Scanner'], 'A printer produces output; the others give input.'),
 ('1 kilobyte (KB) is equal to:', '1024 bytes', ['1000 bits', '1024 bits', '100 bytes'], 'In binary measure, 1 KB = 1024 bytes.'),
 ('The brain of the computer is the:', 'CPU', ['RAM', 'monitor', 'hard disk'], 'The central processing unit executes instructions.'),
 ('Which memory is volatile?', 'RAM', ['ROM', 'Hard disk', 'Pen drive'], 'RAM loses its contents when power is off.'),
 ('The shortcut Ctrl + Z is generally used to:', 'undo the last action', ['save a file', 'cut text', 'print'], 'Ctrl + Z undoes; Ctrl + Y redoes.'),
 ('Which of these is an operating system?', 'Linux', ['MS Word', 'Google Chrome', 'Excel'], 'Linux, Windows and macOS are operating systems.'),
 ('HTTP stands for:', 'HyperText Transfer Protocol', ['High Transfer Text Protocol', 'HyperText Transmission Program', 'Home Text Transfer Protocol'], 'HTTP is the protocol of the World Wide Web.'),
 ('In MS Excel, a cell reference like $A$1 is called:', 'an absolute reference', ['a relative reference', 'a mixed reference', 'a circular reference'], '$ before both column and row fixes the reference.'),
 ('Phishing is:', 'tricking people into revealing personal details through fake messages or sites', ['a type of hardware', 'a backup method', 'an antivirus program'], 'Phishing uses deception to steal credentials.'),
 ('Which device connects a local network to the internet and directs data packets?', 'Router', ['Monitor', 'Printer', 'Keyboard'], 'Routers forward data between networks.'),
 ('The binary number 1010 equals which decimal number?', '10', ['5', '12', '8'], '1010₂ = 8 + 0 + 2 + 0 = 10.'),
 ('Which file extension is used for a PDF document?', '.pdf', ['.docx', '.xlsx', '.pptx'], 'PDF files end with .pdf.'),
]
RAJ2 = [
 ('The Sambhar Lake, India\'s largest inland saltwater lake, is mainly in which state?', 'Rajasthan', ['Gujarat', 'Haryana', 'Madhya Pradesh'], 'Sambhar Lake lies near Jaipur and Ajmer in Rajasthan.'),
 ('Lake Pichola is in which city?', 'Udaipur', ['Jaipur', 'Ajmer', 'Kota'], 'Lake Pichola is in Udaipur, the City of Lakes.'),
 ('The Dargah of Khwaja Moinuddin Chishti is at:', 'Ajmer', ['Jaipur', 'Nagaur', 'Tonk'], 'The famous Sufi shrine is in Ajmer.'),
 ('Kota in Rajasthan stands on which river?', 'Chambal', ['Luni', 'Banas', 'Mahi'], 'Kota lies on the Chambal.'),
 ('The Thar Desert covers mostly which part of Rajasthan?', 'Western Rajasthan', ['Eastern Rajasthan', 'Southern hills', 'The Hadoti plateau'], 'The Thar lies west of the Aravallis.'),
 ('The Dilwara Jain temples are at:', 'Mount Abu', ['Ranakpur', 'Chittorgarh', 'Jaisalmer'], 'The marble Dilwara temples are at Mount Abu.'),
 ('Rajasthan is the largest state of India by:', 'area', ['population', 'number of districts', 'coastline'], 'Rajasthan is the largest state by area since 2000.'),
 ('Bhil and Meena are major tribes of:', 'Rajasthan', ['Kerala', 'Assam', 'Punjab'], 'Bhils and Meenas are among Rajasthan\'s largest tribal communities.'),
]
GK_IND = [
 ('Who presides over the joint sitting of both Houses of Parliament?', 'Speaker of the Lok Sabha', ['President of India', 'Vice-President of India', 'Prime Minister'], 'Article 108: the Speaker presides over joint sittings.'),
 ('Fundamental Duties were added to the Constitution by which amendment?', '42nd Amendment, 1976', ['44th Amendment, 1978', '73rd Amendment, 1992', '86th Amendment, 2002'], 'The 42nd Amendment added Part IVA (Article 51A).'),
 ('Which article of the Constitution abolishes untouchability?', 'Article 17', ['Article 14', 'Article 21', 'Article 32'], 'Article 17 abolishes untouchability.'),
 ('The Indian National Congress was founded in:', '1885', ['1857', '1905', '1919'], 'Founded in December 1885 at Bombay.'),
 ('The Jallianwala Bagh massacre took place in:', '1919', ['1905', '1920', '1930'], 'It happened at Amritsar on 13 April 1919.'),
 ('Which is the longest river of peninsular India?', 'Godavari', ['Krishna', 'Kaveri', 'Narmada'], 'The Godavari, about 1,465 km, is called the Dakshin Ganga.'),
]

ENG = [
 ('Choose the synonym of "candid".', 'frank', ['secretive', 'careful', 'rude'], 'Candid means open and honest.'),
 ('Choose the synonym of "diligent".', 'hard-working', ['lazy', 'clever', 'quiet'], 'Diligent means showing care and effort.'),
 ('Choose the synonym of "lucid".', 'clear', ['bright red', 'confusing', 'lucky'], 'Lucid means easy to understand.'),
 ('Choose the synonym of "meticulous".', 'very careful', ['careless', 'quick', 'rough'], 'Meticulous means paying great attention to detail.'),
 ('Choose the synonym of "obsolete".', 'outdated', ['modern', 'useful', 'rare'], 'Obsolete means no longer in use.'),
 ('Choose the synonym of "prudent".', 'wise', ['reckless', 'proud', 'shy'], 'Prudent means acting with care for the future.'),
 ('Choose the synonym of "resilient".', 'able to recover quickly', ['fragile', 'stubborn', 'silent'], 'Resilient people or things bounce back.'),
 ('Choose the synonym of "vivid".', 'bright and clear', ['dull', 'faint', 'empty'], 'Vivid means intensely clear or bright.'),
 ('Choose the antonym of "scarce".', 'plentiful', ['rare', 'few', 'limited'], 'Scarce means in short supply.'),
 ('Choose the antonym of "humble".', 'arrogant', ['modest', 'meek', 'simple'], 'Humble is the opposite of arrogant.'),
 ('Choose the antonym of "transparent".', 'opaque', ['clear', 'visible', 'obvious'], 'Opaque things do not let light through.'),
 ('Choose the antonym of "optimistic".', 'pessimistic', ['hopeful', 'cheerful', 'positive'], 'Optimists expect good outcomes; pessimists expect bad ones.'),
 ('Choose the antonym of "permanent".', 'temporary', ['lasting', 'fixed', 'stable'], 'Temporary means lasting a short time.'),
 ('Choose the antonym of "reluctant".', 'willing', ['hesitant', 'unwilling', 'slow'], 'Reluctant means unwilling.'),
 ('Choose the antonym of "generous".', 'stingy', ['kind', 'giving', 'liberal'], 'Stingy means unwilling to give or spend.'),
 ('Choose the antonym of "victory".', 'defeat', ['triumph', 'success', 'win'], 'Victory and defeat are opposites.'),
 ('Fill in the blank: She has lived here ___ 2015.', 'since', ['for', 'from', 'by'], '"Since" with a point in time.'),
 ('Fill in the blank: The book is ___ the table.', 'on', ['in', 'at', 'into'], 'Something resting on a surface is "on" it.'),
 ('Fill in the blank: He apologised ___ being late.', 'for', ['of', 'on', 'about to'], 'We apologise for something.'),
 ('Fill in the blank: I prefer tea ___ coffee.', 'to', ['than', 'over to', 'from'], '"Prefer A to B" is the standard pattern.'),
 ('Fill in the blank: If I ___ a bird, I would fly.', 'were', ['was being', 'am', 'will be'], 'Unreal conditionals use "were" for all persons.'),
 ('Fill in the blank: She ___ the letter before I arrived.', 'had written', ['has written', 'writes', 'will write'], 'An action completed before another past action takes the past perfect.'),
 ('Fill in the blank: The children ___ playing since morning.', 'have been', ['has been', 'are', 'were being'], 'Present perfect continuous with a plural subject.'),
 ('Fill in the blank: This is ___ university of great repute.', 'a', ['an', 'the', 'no article'], '"University" begins with a "yu" consonant sound, so "a".'),
 ('Fill in the blank: Each of the players ___ given a medal.', 'was', ['were', 'are', 'have been'], '"Each" takes a singular verb.'),
 ('Fill in the blank: Hardly had he left ___ it started raining.', 'when', ['than', 'then', 'while'], '"Hardly … when" is the correct pairing.'),
 ('Fill in the blank: No sooner did we reach ___ the train left.', 'than', ['when', 'then', 'that'], '"No sooner … than" is the correct pairing.'),
 ('One word for "a person who cannot be corrected":', 'incorrigible', ['invincible', 'indelible', 'infallible'], 'Incorrigible means beyond correction.'),
 ('One word for "a speech made without preparation":', 'extempore', ['eulogy', 'monologue', 'sermon'], 'Extempore means spoken without preparation.'),
 ('One word for "the study of birds":', 'ornithology', ['entomology', 'zoology', 'anthropology'], 'Ornithology is the study of birds; entomology of insects.'),
 ('One word for "a list of items to be discussed at a meeting":', 'agenda', ['minutes', 'memo', 'manifesto'], 'An agenda lists the items for a meeting.'),
 ('One word for "a person who loves books":', 'bibliophile', ['philanthropist', 'misanthrope', 'bibliographer'], 'A bibliophile loves books.'),
 ('One word for "that which cannot be seen":', 'invisible', ['inaudible', 'illegible', 'intangible'], 'Invisible: cannot be seen; inaudible: cannot be heard.'),
 ('The idiom "to burn the midnight oil" means:', 'to work or study late into the night', ['to waste fuel', 'to start a fire', 'to sleep early'], 'It means staying up late working.'),
 ('The idiom "to turn a blind eye" means:', 'to deliberately ignore something', ['to become blind', 'to look carefully', 'to wink'], 'Choosing not to notice something wrong.'),
 ('The idiom "once in a blue moon" means:', 'very rarely', ['every month', 'at night', 'very often'], 'It describes something that seldom happens.'),
 ('The idiom "to hit the nail on the head" means:', 'to describe exactly what is causing a situation', ['to hurt oneself', 'to build something', 'to make a mistake'], 'It means being exactly right.'),
 ('The idiom "to let the cat out of the bag" means:', 'to reveal a secret', ['to free an animal', 'to cause trouble deliberately', 'to buy a pet'], 'It means disclosing something secret.'),
 ('Choose the correctly spelt word.', 'accommodation', ['accomodation', 'acommodation', 'accommodasion'], 'Accommodation has double c and double m.'),
 ('Choose the correctly spelt word.', 'occurrence', ['occurence', 'ocurrence', 'occurrance'], 'Occurrence: double c, double r, -ence.'),
 ('Choose the correctly spelt word.', 'embarrass', ['embarass', 'embarras', 'emberrass'], 'Embarrass has double r and double s.'),
 ('Choose the correctly spelt word.', 'privilege', ['priviledge', 'privelege', 'privilage'], 'Privilege has no d.'),
 ('Choose the correct sentence.', 'The news is good.', ['The news are good.', 'The news were good.', 'The newses is good.'], '"News" is uncountable and singular.'),
 ('Choose the correct sentence.', 'He is one of the best players who have played for India.', ['He is one of the best player who has played for India.', 'He is one of the best players who has played for India.', 'He is one of best players who have played for India.'], '"Who" refers to "players" (plural), so "have".'),
 ('Change to passive: They will announce the results tomorrow.', 'The results will be announced tomorrow.', ['The results will announce tomorrow.', 'The results are announced tomorrow.', 'The results would be announced tomorrow.'], 'Future passive: will be + past participle.'),
 ('Change to indirect speech: He asked me, "Where do you live?"', 'He asked me where I lived.', ['He asked me where do I live.', 'He asked me where did I live.', 'He asked me that where I lived.'], 'Reported questions use statement order and backshift.'),
 ('Choose the word that best completes: The scientist was ___ about the results until the experiment was repeated.', 'sceptical', ['ecstatic', 'indifferent', 'jubilant'], 'Doubt until repetition suggests scepticism.'),
 ('Choose the word that best completes: The committee\'s decision was ___; all members agreed.', 'unanimous', ['divided', 'tentative', 'arbitrary'], 'Unanimous means agreed by all.'),
 ('Choose the word that best completes: His ___ remarks hurt everyone in the room.', 'tactless', ['tactful', 'polite', 'gentle'], 'Hurtful remarks are tactless.'),
 ('Choose the word that best completes: The medicine had an immediate ___ on the patient.', 'effect', ['affect', 'effort', 'affair'], '"Effect" is the noun; "affect" is usually the verb.'),
]

R = random.Random(2027)


def jee_num(subject, k, seed):
    r = random.Random(seed); out = []
    while len(out) < k:
        t = r.randrange(6)
        if subject == 'mat':
            if t == 0:
                n_ = r.randint(6, 12); out.append((f'The number of diagonals of a polygon with {n_} sides is ____.', n_ * (n_ - 3) // 2, f'n(n − 3)/2 = {n_}×{n_ - 3}/2 = {n_ * (n_ - 3) // 2}.'))
            elif t == 1:
                a = r.randint(1, 3); b = r.randint(2, 4); out.append((f'The value of ∫₀^{b} {3 * a}x² dx is ____.', a * b ** 3, f'[{a}x³] from 0 to {b} = {a * b ** 3}.'))
            elif t == 2:
                n_ = r.randint(5, 9); r_ = r.randint(2, 3); out.append((f'The number of ways of choosing {r_} items from {n_} distinct items is ____.', math.comb(n_, r_), f'{n_}C{r_} = {math.comb(n_, r_)}.'))
            elif t == 3:
                a, d, n_ = r.randint(1, 6), r.randint(2, 5), r.randint(8, 15); out.append((f'The sum of the first {n_} terms of the AP {a}, {a + d}, {a + 2 * d}, … is ____.', n_ * (2 * a + (n_ - 1) * d) // 2, f'S = n/2[2a + (n − 1)d] = {n_ * (2 * a + (n_ - 1) * d) // 2}.'))
            elif t == 4:
                p, q = r.choice([(3, 4), (5, 12), (8, 15), (6, 8)]); out.append((f'If z = {p} + {q}i, then |z|² is ____.', p * p + q * q, f'|z|² = {p}² + {q}² = {p * p + q * q}.'))
            else:
                a, b, c, d = r.randint(1, 6), r.randint(1, 6), r.randint(1, 6), r.randint(1, 6)
                if a * d - b * c > 0: out.append((f'The determinant of [[{a}, {b}], [{c}, {d}]] is ____.', a * d - b * c, f'ad − bc = {a * d} − {b * c} = {a * d - b * c}.'))
        elif subject == 'phy':
            if t == 0:
                u, a, tt = r.randint(0, 10), r.randint(1, 4), r.randint(2, 6); out.append((f'A body starts at {u} m/s with acceleration {a} m/s². The distance (in m) covered in {tt} s is ____.', u * tt + a * tt * tt // 2 if (a * tt * tt) % 2 == 0 else None, f's = ut + ½at² = {u * tt} + {F(a * tt * tt, 2)}.'))
            elif t == 1:
                m, v = r.randint(1, 5), r.choice([2, 4, 6, 10]); out.append((f'The kinetic energy (in J) of a {m} kg body moving at {v} m/s is ____.', m * v * v // 2, f'½ × {m} × {v}² = {m * v * v // 2} J.'))
            elif t == 2:
                rs = r.choice([(2, 3, 6), (3, 6, 2), (4, 4, 2), (6, 12, 4)]); out.append((f'Resistances of {rs[0]} Ω, {rs[1]} Ω and {rs[2]} Ω are in series. The equivalent resistance (in Ω) is ____.', sum(rs), f'{rs[0]} + {rs[1]} + {rs[2]} = {sum(rs)} Ω.'))
            elif t == 3:
                f_, u = r.choice([(10, 15), (10, 30), (20, 60), (12, 36), (15, 45)]); v = F(1) / (F(1, f_) - F(1, u)); out.append((f'An object is {u} cm from a convex lens of focal length {f_} cm. The image distance (in cm) is ____.', int(v) if v.denominator == 1 else None, f'1/v = 1/{f_} − 1/{u}, v = {_n(v)} cm.'))
            elif t == 4:
                h = r.choice([5, 20, 45, 80]); out.append((f'A stone is dropped from {h} m (g = 10 m/s²). Its speed (in m/s) on reaching the ground is ____.', int(math.sqrt(20 * h)), f'v = √(2gh) = √{20 * h} = {int(math.sqrt(20 * h))} m/s.'))
            else:
                T1, T2 = r.choice([(500, 300), (400, 300), (600, 450), (800, 600)]); out.append((f'The efficiency (in %) of a Carnot engine between {T1} K and {T2} K is ____.', (T1 - T2) * 100 // T1, f'η = (1 − {T2}/{T1}) × 100 = {(T1 - T2) * 100 // T1}%.'))
        else:
            if t in (0, 1):
                g_, M = r.choice([(36, 18), (88, 44), (64, 32), (34, 17), (200, 100)]); out.append((f'The number of moles in {g_} g of a substance of molar mass {M} g/mol is ____.', g_ // M, f'{g_}/{M} = {g_ // M} mol.'))
            elif t == 2:
                c = r.choice([2, 3, 4, 5]); out.append((f'The pH of a 10^−{c} M HCl solution is ____.', c, f'pH = −log(10^−{c}) = {c}.'))
            elif t == 3:
                P1, V1, P2 = r.choice([(1, 12, 3), (2, 10, 4), (3, 8, 6), (1, 20, 5)]); out.append((f'A gas at {P1} atm occupies {V1} L. At constant temperature, its volume (in L) at {P2} atm is ____.', P1 * V1 // P2, f'V₂ = {P1}×{V1}/{P2} = {P1 * V1 // P2} L.'))
            elif t == 4:
                comp, val, why = r.choice([('[Co(NH₃)₆]³⁺', 6, 'six NH₃ ligands'), ('[Ni(CO)₄]', 4, 'four CO ligands'), ('[Fe(CN)₆]⁴⁻', 6, 'six CN⁻ ligands'), ('[Cu(NH₃)₄]²⁺', 4, 'four NH₃ ligands')]); out.append((f'The coordination number of the metal in {comp} is ____.', val, f'There are {why}.'))
            else:
                n_ = r.choice([2, 3, 4]); out.append((f'The maximum number of electrons in the shell with principal quantum number n = {n_} is ____.', 2 * n_ * n_, f'2n² = {2 * n_ * n_}.'))
        if out and out[-1][1] is None: out.pop()
        if len({o[0] for o in out}) < len(out): out.pop()
    return out


def jam_nat(k, seed):
    r = random.Random(seed); out = []
    while len(out) < k:
        t = r.randrange(5)
        if t == 0:
            a, b = r.randint(0, 2), r.randint(3, 5); out.append((f'The value of ∫ from {a} to {b} of 2x dx is ____.', b * b - a * a, f'[x²] from {a} to {b} = {b * b - a * a}.'))
        elif t == 1:
            n_ = r.randint(4, 8); out.append((f'The number of elements of order 2 in the group Z_{2 * n_} is ____.', 1, 'A cyclic group of even order has exactly one element of order 2.'))
        elif t == 2:
            m = r.choice([((2, 1), (1, 2)), ((3, 1), (1, 3)), ((4, 2), (1, 3))]); (a, b), (c, d) = m; out.append((f'The sum of the eigenvalues of [[{a}, {b}], [{c}, {d}]] is ____.', a + d, f'Sum of eigenvalues = trace = {a + d}.'))
        elif t == 3:
            n_ = r.randint(3, 6); out.append((f'The rank of the {n_} × {n_} identity matrix is ____.', n_, f'The identity matrix has {n_} independent rows.'))
        else:
            k_ = r.randint(2, 5); out.append((f'lim (x→0) (e^({k_}x) − 1)/x = ____.', k_, f'(e^({k_}x) − 1)/x → {k_}.'))
        if len({o[0] for o in out}) < len(out): out.pop()
    return out


def _mcq_block(q, o, a, m):
    return f'Q: {q}\n' + ''.join(f'{L[i]}) {x}\n' for i, x in enumerate(o)) + f'ANS: {L[a]}\nEXP: {m}\n'


def _write(name, blocks, head):
    with open(os.path.join(MK, name + '.txt'), 'w', encoding='utf-8') as f:
        f.write(f'# {head}\n\n' + '\n'.join(blocks))


def write_all():
    pool = json.load(open(os.path.join(TOOLS, 'pool', 'questions.json'), encoding='utf-8'))
    newq = []
    for fn in ['apt_x3', 'state_x3', 'sci_x3', 'mba_x3']:
        newq += json.load(open(os.path.join(TOOLS, 'pool', 'new', fn + '.json'), encoding='utf-8'))
    used = set()
    rnd = random.Random(42)

    def sh(q, o, a):
        o = list(o); right = o[a]; rnd.shuffle(o); return o, o.index(right)

    def pick(pred, k, src=None):
        src = src if src is not None else newq + [dict(subject=p['subject'], topic=p['topic'], q=p['q'], o=p['o'], a=p['a'], m=p.get('m', ''), exams=[], _pool=True)
                                                    for p in pool if not any(u['kind'] == 'mock' for u in p['uses'])]
        out = []
        for d in src:
            if d['q'] in used or len(d['o']) != 4 or '\n' in d['q'] or not d.get('m') or not pred(d): continue
            used.add(d['q']); o, a = sh(d['q'], d['o'], d['a']); out.append(_mcq_block(d['q'], o, a, d['m']))
            if len(out) == k: break
        assert len(out) == k, (k, len(out))
        return out

    def hand(lst, k):
        out = []
        for q, a, w, m in lst:
            if (q, a) in used: continue
            used.add((q, a)); o, ai = sh(q, [a] + w, 0); out.append(_mcq_block(q, o, ai, m))
            if len(out) == k: break
        assert len(out) == k, (k, len(out))
        return out
    S = lambda *names: (lambda d: d['subject'] in names)
    T = lambda *names: (lambda d: d['topic'] in names)
    EX = lambda e: (lambda d: e in d.get('exams', []))
    # JEE Main mocks 2 and 3
    for i, seed in [(2, 1), (3, 2)]:
        for subj, key in [('Mathematics', 'mat'), ('Physics', 'phy'), ('Chemistry', 'che')]:
            _write(f'jee{i}_{key}_a', pick(lambda d, s=subj: d['subject'] == s and ('JEEM' in d.get('exams', []) or d.get('_pool')), 20), f'JEE Main mock {i}: {subj}, Section A (20 MCQ)')
            nums = jee_num(key, 5, seed * 10 + len(key))
            _write(f'jee{i}_{key}_b', [f'Q: {q}\nANS: {a}\nEXP: {m}\n' for q, a, m in nums], f'JEE Main mock {i}: {subj}, Section B (5 numerical)')
    # Rajasthan CET mock 2
    _write('rcet2_ind', pick(lambda d: d['subject'] == 'General Awareness' and d.get('topic') not in ('Rajasthan GK', 'Tamil Nadu GK', 'Andhra Pradesh GK', 'Haryana GK', 'Uttar Pradesh GK', 'Business awareness') and len(d['q']) < 200, 32) + hand(GK_IND, 6), 'Rajasthan CET mock 2: India GK (38)')
    _write('rcet2_raj', pick(T('Rajasthan GK'), 22) + hand(RAJ2, 8), 'Rajasthan CET mock 2: Rajasthan (30)')
    _write('rcet2_rsn', pick(S('Reasoning', 'Quantitative Aptitude'), 45), 'Rajasthan CET mock 2: Mental ability, reasoning and maths (45)')
    _write('rcet2_lang', pick(lambda d: d['subject'] == 'English' and len(d['q']) < 160, 12) + pick(S('General Hindi'), 10), 'Rajasthan CET mock 2: English (12) and Hindi (10)')
    _write('rcet2_comp', hand(COMP, 12) + pick(S('Computer'), 3), 'Rajasthan CET mock 2: Basic computer (15)')
    # XAT mock 2
    _write('xat2_va', pick(lambda d: d['subject'] == 'English' and len(d['q']) < 220, 26), 'XAT mock 2: Verbal ability (26)')
    _write('xat2_dm', pick(T('Decision making'), 11) + hand(DM2, 10), 'XAT mock 2: Decision making (21)')
    _write('xat2_qa', pick(lambda d: d['subject'] == 'Quantitative Aptitude' and d.get('level') in ('M', 'H'), 28), 'XAT mock 2: Quantitative ability and DI (28)')
    _write('xat2_gk', pick(lambda d: d['subject'] == 'General Awareness' and d.get('topic') in ('Business awareness',) or (d['subject'] == 'General Awareness' and d.get('_pool') and len(d['q']) < 160), 20), 'XAT mock 2: General knowledge (20)')
    # CMAT mock 2
    _write('cmat2_qt', pick(S('Quantitative Aptitude'), 20), 'CMAT mock 2: Quantitative techniques (20)')
    _write('cmat2_lr', pick(S('Reasoning'), 20), 'CMAT mock 2: Logical reasoning (20)')
    _write('cmat2_lc', hand(ENG, 20), 'CMAT mock 2: Language comprehension (20)')
    _write('cmat2_ga', pick(lambda d: d['subject'] == 'General Awareness' and d.get('_pool') and len(d['q']) < 180, 20), 'CMAT mock 2: General awareness (20)')
    _write('cmat2_ie', hand(IE, 20), 'CMAT mock 2: Innovation and entrepreneurship (20)')
    # TNPSC Group 4 Part B sectional mock
    _write('tng4p2_gs', pick(T('Tamil Nadu GK'), 30) + pick(lambda d: d['subject'] == 'General Awareness' and d.get('_pool') and len(d['q']) < 180, 45), 'TNPSC Group 4 Part B mock: General studies (75)')
    _write('tng4p2_apt', pick(lambda d: d['subject'] in ('Quantitative Aptitude', 'Reasoning') and d.get('level') in ('E', 'M'), 25), 'TNPSC Group 4 Part B mock: Aptitude and mental ability (25)')
    _write('tng4t_tam', pick(T('Tamil language and literature'), 50), 'TNPSC Group 4: Tamil practice test (50)')
    # Sainik School (AISSEE) Class 6 pattern mock
    _write('ais1_lang', hand(ENG, 25), 'AISSEE Class 6 mock 1: Language (25)')
    _write('ais1_mat', pick(lambda d: d['subject'] == 'Mathematics' and ('AISSEE' in d.get('exams', [])), 36) + pick(lambda d: d['subject'] in ('Quantitative Aptitude', 'Mathematics') and d.get('level') in ('E', None) and len(d['q']) < 130 and d.get('_pool'), 14), 'AISSEE Class 6 mock 1: Mathematics (50)')
    _write('ais1_int', pick(lambda d: d['subject'] == 'Reasoning' and len(d['q']) < 140, 25), 'AISSEE Class 6 mock 1: Intelligence (25)')
    _write('ais1_gk', pick(lambda d: d['subject'] == 'General Awareness' and ('AISSEE' in d.get('exams', []) or (d.get('_pool') and len(d['q']) < 120)), 25), 'AISSEE Class 6 mock 1: General knowledge (25)')
    # IIT JAM Mathematics mock
    _write('jam1_mcq', pick(lambda d: d['subject'] == 'Mathematics' and ('JAM' in d.get('exams', []) or (d.get('_pool') and d.get('topic') in ('Linear algebra', 'Real analysis', 'Calculus', 'Differential equations', 'Group theory', 'Vector calculus', 'Integral calculus')))), 30) if False else None
    jm = pick(lambda d: d['subject'] == 'Mathematics' and 'JAM' in d.get('exams', []), 30)
    _write('jam1_mcq', jm, 'IIT JAM Mathematics mock 1: Section A (30 MCQ)')
    _write('jam1_nat', [f'Q: {q}\nANS: {a}\nEXP: {m}\n' for q, a, m in jam_nat(20, 7)], 'IIT JAM Mathematics mock 1: Section C (20 numerical)')


_CS = 'Questions are original A2Z Prep questions, written and checked by our team; this is practice, not an official paper.'
MOCKS = [
    dict(slug='jee-main-2027-mock-test-2', code='JEEM', title='JEE Main 2027: Full Mock Test 2', mins=180, sectional=False,
         sections=[('Mathematics: Section A (MCQ)', 'jee2_mat_a', 4, 1, None), ('Mathematics: Section B (numerical)', 'jee2_mat_b', 4, 1, None),
                   ('Physics: Section A (MCQ)', 'jee2_phy_a', 4, 1, None), ('Physics: Section B (numerical)', 'jee2_phy_b', 4, 1, None),
                   ('Chemistry: Section A (MCQ)', 'jee2_che_a', 4, 1, None), ('Chemistry: Section B (numerical)', 'jee2_che_b', 4, 1, None)],
         setting='JEE Main Paper 1 pattern: 75 questions (20 MCQ + 5 numerical per subject), 300 marks, 3 hours, +4 for correct and −1 for a wrong answer in both sections. ' + _CS, qual=None),
    dict(slug='jee-main-2027-mock-test-3', code='JEEM', title='JEE Main 2027: Full Mock Test 3', mins=180, sectional=False,
         sections=[('Mathematics: Section A (MCQ)', 'jee3_mat_a', 4, 1, None), ('Mathematics: Section B (numerical)', 'jee3_mat_b', 4, 1, None),
                   ('Physics: Section A (MCQ)', 'jee3_phy_a', 4, 1, None), ('Physics: Section B (numerical)', 'jee3_phy_b', 4, 1, None),
                   ('Chemistry: Section A (MCQ)', 'jee3_che_a', 4, 1, None), ('Chemistry: Section B (numerical)', 'jee3_che_b', 4, 1, None)],
         setting='JEE Main Paper 1 pattern: 75 questions (20 MCQ + 5 numerical per subject), 300 marks, 3 hours, +4 for correct and −1 for a wrong answer in both sections. ' + _CS, qual=None),
    dict(slug='rajasthan-cet-graduation-level-mock-test-2', code='RJCET', title='Rajasthan CET (Graduation Level): Full Mock Test 2', mins=180, sectional=False,
         sections=[('India: History, Polity, Geography and Economy', 'rcet2_ind', 2, 2 / 3, None), ('Rajasthan: History, Geography, Art and Culture', 'rcet2_raj', 2, 2 / 3, None),
                   ('Mental Ability, Reasoning and Basic Maths', 'rcet2_rsn', 2, 2 / 3, None), ('General English and General Hindi', 'rcet2_lang', 2, 2 / 3, None), ('Basic Computer', 'rcet2_comp', 2, 2 / 3, None)],
         setting='Set to the Rajasthan CET Graduation Level pattern: 150 questions, 300 marks, 3 hours, one-third negative marking. Check the RSSB notification for the exact section split. ' + _CS, qual=None),
    dict(slug='xat-2027-mock-test-2', code='XAT', title='XAT 2027: Full Mock Test 2', mins=180, sectional=False,
         sections=[('Verbal Ability and Logical Reasoning', 'xat2_va', 1, 0.25, None), ('Decision Making', 'xat2_dm', 1, 0.25, None),
                   ('Quantitative Ability and Data Interpretation', 'xat2_qa', 1, 0.25, None), ('General Knowledge (Part 2, not counted in percentile)', 'xat2_gk', 1, 0, None)],
         setting='Set to the XAT pattern: Part 1 has 75 questions (26 + 21 + 28) with −0.25 for a wrong answer; General Knowledge (20) has no negative marking and is not used for the percentile. ' + _CS, qual=None),
    dict(slug='cmat-2027-mock-test-2', code='CMAT', title='CMAT 2027: Full Mock Test 2', mins=180, sectional=False,
         sections=[('Quantitative Techniques and Data Interpretation', 'cmat2_qt', 4, 1, None), ('Logical Reasoning', 'cmat2_lr', 4, 1, None), ('Language Comprehension', 'cmat2_lc', 4, 1, None),
                   ('General Awareness', 'cmat2_ga', 4, 1, None), ('Innovation and Entrepreneurship', 'cmat2_ie', 4, 1, None)],
         setting='CMAT pattern: 100 questions (20 per section), 400 marks, 3 hours, +4 for correct and −1 for a wrong answer. ' + _CS, qual=None),
    dict(slug='tnpsc-group-4-part-b-mock-test-2', code='TNG4', title='TNPSC Group 4: Part B Mock Test 2 (General Studies and Aptitude)', mins=90, sectional=False,
         sections=[('Part B: General Studies', 'tng4p2_gs', 1.5, 0, None), ('Part B: Aptitude and Mental Ability', 'tng4p2_apt', 1.5, 0, None)],
         setting='Part B of the TNPSC Group 4 paper: 100 questions (75 general studies + 25 aptitude), 1.5 marks each, no negative marking. Take the Tamil practice test separately for Part A. ' + _CS, qual=None),
    dict(slug='tnpsc-group-4-tamil-practice-test-1', code='TNG4', title='TNPSC Group 4: Tamil Practice Test (Part A, 50 questions)', mins=45, sectional=False,
         sections=[('Part A: Tamil (பொதுத் தமிழ்)', 'tng4t_tam', 1.5, 0, None)],
         setting='Half-length practice for Part A (Tamil eligibility-cum-scoring test): 50 questions on Tamil grammar and literature, 1.5 marks each, no negative marking. The real Part A has 100 questions. ' + _CS, qual=None),
    dict(slug='sainik-school-aissee-class-6-mock-test-1', code='AISSEE', title='Sainik School (AISSEE) Class 6: Full Mock Test 1', mins=150, sectional=False,
         sections=[('Language', 'ais1_lang', 2, 0, None), ('Mathematics', 'ais1_mat', 3, 0, None), ('Intelligence', 'ais1_int', 2, 0, None), ('General Knowledge', 'ais1_gk', 2, 0, None)],
         setting='AISSEE Class 6 pattern: 125 questions, 300 marks (Language 25 × 2, Mathematics 50 × 3, Intelligence 25 × 2, GK 25 × 2), 150 minutes, no negative marking. This mock uses English for the language section. ' + _CS, qual=None),
    dict(slug='iit-jam-mathematics-mock-test-1', code='JAM', title='IIT JAM Mathematics: Mock Test 1 (MCQ and numerical)', mins=150, sectional=False,
         sections=[('Section A: Multiple choice', 'jam1_mcq', 2, 2 / 3, None), ('Section C: Numerical answer', 'jam1_nat', 2, 0, None)],
         setting='Practice in the IIT JAM Mathematics style: 30 MCQs (−⅓ of the marks for a wrong answer) and 20 numerical-answer questions (no negative marking). The real paper also has a multiple-select section and 1- and 2-mark questions; check the JAM brochure. ' + _CS, qual=None),
]

if __name__ == '__main__' and '--write' in sys.argv:
    write_all(); print('written')
