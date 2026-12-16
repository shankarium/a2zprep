from _kit import sc, q, summary
TOPIC = 'Similarities and Differences'; PART = 1; SUBJ = 'General Intelligence and Reasoning'
TITLE = 'Similarities and Differences (Classification, Odd One Out)'
LEAD = 'Finding the common property in a group and the one item that does not share it: words, numbers and letter groups.'
P = lambda c: ord(c) - 64
SCENES = [
 sc('The idea',
    ('Three items share a property; one does not. Find the property first, then the odd one.', 'Find the common property → odd one out'),
    ('Common properties: same category, same use, same type of number, same letter pattern.', 'category · use · number type · letter pattern')),
 sc('Words',
    ('Rose, Lotus, Jasmine, Banyan. The first three are flowers; banyan is a tree.', 'Rose · Lotus · Jasmine · <b>Banyan</b>'),
    ('Mercury, Venus, Moon, Mars. Three are planets; the Moon is a satellite.', 'Mercury · Venus · <b>Moon</b> · Mars')),
 q('Find the odd one out: Kilogram, Litre, Metre, Thermometer', ['Litre', 'Thermometer', 'Metre', 'Kilogram'], 1, 'Kilogram, litre and metre are units; a thermometer is an instrument.'),
 sc('Numbers',
    ('Check: even or odd, prime, square, cube, or multiples of one number.', 'even/odd · prime · square · cube · multiples'),
    ('Take 16, 25, 36, 48, 64. All are squares except 48.', '16, 25, 36, <b>48</b>, 64'),
    ('Take 21, 35, 49, 56, 62. All are multiples of 7 except 62.', '21, 35, 49, 56, <b>62</b>')),
 q('Find the odd one out: 11, 17, 23, 27, 31', ['17', '27', '31', '23'], 1, 'All are prime except 27 (= 3 × 9).'),
 sc('Letter groups',
    ('Write positions and check the gaps.', 'Positions → gaps'),
    ('ACE, GIK, MOQ, RTW. The first three move by 2 each time. RTW goes R, T, then a gap of 3 to W.', 'ACE · GIK · MOQ · <b>RTW</b>')),
 q('Find the odd one out: BD, FH, JL, NQ', ['FH', 'NQ', 'JL', 'BD'], 1, 'BD, FH, JL each skip one letter (+2). N to Q is +3.'),
 summary(('Name the common property first.', 'Common property first'),
         ('For numbers check primes, squares, cubes and multiples.', 'Prime, square, cube, multiple'),
         ('For letters, write the positions.', 'Positions and gaps')),
]
isp = lambda n: n > 1 and all(n % d for d in range(2, n))
assert [x for x in (16, 25, 36, 48, 64) if int(x**.5)**2 != x] == [48] and [x for x in (21, 35, 49, 56, 62) if x % 7] == [62]
assert [x for x in (11, 17, 23, 27, 31) if not isp(x)] == [27] and [g for g in ('ACE', 'GIK', 'MOQ', 'RTW') if not (P(g[1]) - P(g[0]) == 2 == P(g[2]) - P(g[1]))] == ['RTW']
assert [g for g in ('BD', 'FH', 'JL', 'NQ') if P(g[1]) - P(g[0]) != 2] == ['NQ']
