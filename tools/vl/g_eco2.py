from _kit import sc, q, summary, facts, GA
TOPIC = 'Indian Economy'; PART = 2; SUBJ = GA
TITLE = 'Indian Economy (part 2): Banking and Money'
LEAD = 'The Reserve Bank of India and its tools, bank nationalisation, types of banks, and key financial bodies.'
SCENES = [
 facts('The Reserve Bank of India', 'The RBI is India\'s central bank.', [
    ('It was set up on 1 April 1935 and nationalised in 1949. Its headquarters are in Mumbai.', 'RBI: 1935 · nationalised 1949 · Mumbai'),
    ('It issues currency notes, except the one-rupee note, which is issued by the Ministry of Finance.', 'Issues notes (₹1 note: Finance Ministry)'),
    ('It is the banker to the government and the banker\'s bank.', 'Banker to government and banks')]),
 sc('How the RBI controls money',
    ('The repo rate is the rate at which the RBI lends to banks for a short time.', 'Repo: RBI lends to banks'),
    ('If the repo rate goes up, loans become costlier and inflation tends to fall.', 'Repo ↑ → loans costlier → inflation ↓'),
    ('The cash reserve ratio is the share of deposits that banks must keep with the RBI.', 'CRR: share of deposits kept with RBI')),
 q('When the RBI raises the repo rate, bank loans usually become:', ['Cheaper', 'Costlier', 'Unchanged', 'Free'], 1, 'Banks borrow from the RBI at a higher rate, so they lend at higher rates too.'),
 facts('Bank nationalisation', 'The government took over private banks in two rounds.', [
    ('14 major banks were nationalised in 1969, and 6 more in 1980.', '1969: 14 banks · 1980: 6 banks'),
    ('The State Bank of India was formed in 1955 from the Imperial Bank of India.', 'SBI: 1955 (from Imperial Bank)')]),
 facts('Other financial bodies', 'Other bodies regulate and support the system.', [
    ('SEBI regulates the stock market. It got statutory powers in 1992.', 'SEBI: markets (statutory 1992)'),
    ('NABARD, set up in 1982, supports agriculture and rural development.', 'NABARD: 1982'),
    ('Regional Rural Banks were started in 1975.', 'RRBs: 1975')]),
 q('How many banks were nationalised in 1969?', ['6', '14', '20', '19'], 1, '14 major commercial banks were nationalised in July 1969.'),
 q('Which body regulates the stock market in India?', ['RBI', 'SEBI', 'NABARD', 'IRDAI'], 1, 'The Securities and Exchange Board of India regulates the securities market.'),
 summary(('RBI was set up in 1935 and is headquartered in Mumbai.', 'RBI 1935'),
         ('A higher repo rate makes loans costlier and cools inflation.', 'Repo ↑'),
         ('14 banks in 1969, 6 in 1980. SEBI for markets, NABARD for rural credit.', '1969 · 1980 · SEBI · NABARD')),
]
