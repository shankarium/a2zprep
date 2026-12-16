from _kit import sc, q, summary, facts, GA
TOPIC = 'Current Events of National and International Importance'; PART = 1; SUBJ = GA
TITLE = 'Current Affairs: How to Study Them for RRB NTPC'
LEAD = 'What kind of current affairs questions come, a simple daily and monthly routine, and the standing facts that every news question builds on.'
SCENES = [
 sc('What gets asked',
    ('Current affairs questions usually cover the last 6 to 12 months before the exam.', 'Last 6–12 months'),
    ('Common areas: appointments, awards, sports events, government schemes, summits, space missions and important days.', 'appointments · awards · sports · schemes · summits · space · days'),
    ('The question usually asks who, where, or which, not long explanations.', 'Who? Where? Which?')),
 sc('A 15-minute daily routine',
    ('Read one reliable source each day, such as a national newspaper or the Press Information Bureau website.', 'One reliable source daily (PIB, newspaper)'),
    ('Write each item as one line: what, who, where.', 'One line: what · who · where'),
    ('At the end of each month, revise your notes and take a short quiz.', 'Monthly revision + quiz')),
 sc('Link news to static facts',
    ('Every news item connects to a fixed fact. News about a summit links to where that organisation is based.', 'Summit → organisation HQ'),
    ('News about a space mission links to ISRO, set up in 1969 with its headquarters in Bengaluru.', 'Space news → ISRO (1969, Bengaluru)'),
    ('News about a tiger reserve links to Project Tiger, started in 1973.', 'Tiger news → Project Tiger (1973)')),
 q('Which is the most reliable official source for Government of India announcements?', ['Social media forwards', 'Press Information Bureau (PIB)', 'Unverified blogs', 'Video comments'], 1, 'PIB is the Government of India\'s official agency for press releases.'),
 facts('Important days to remember', 'Some days are asked again and again.', [
    ('National Science Day is on 28 February, marking the Raman effect discovery.', '28 Feb · National Science Day'),
    ('World Environment Day is on 5 June.', '5 Jun · World Environment Day'),
    ('National Sports Day is on 29 August, the birthday of Major Dhyan Chand.', '29 Aug · National Sports Day'),
    ('Engineers\' Day is on 15 September, for M. Visvesvaraya. National Mathematics Day is on 22 December, for Ramanujan.', '15 Sep · Engineers\' Day · 22 Dec · Mathematics Day')]),
 q('National Sports Day in India is celebrated on the birthday of:', ['Milkha Singh', 'Major Dhyan Chand', 'P. T. Usha', 'Kapil Dev'], 1, 'National Sports Day, 29 August, marks the birthday of hockey player Major Dhyan Chand.'),
 summary(('Study the last 6 to 12 months from one reliable source.', 'Last 6–12 months, one source'),
         ('Write one-line notes and revise monthly.', 'One-liners, monthly revision'),
         ('Link each news item to a static fact.', 'News → static fact')),
]
