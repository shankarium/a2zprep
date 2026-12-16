from _kit import sc, q, summary
TOPIC = 'Coding and Decoding'; PART = 1; SUBJ = 'General Intelligence and Reasoning'
TITLE = 'Coding and Decoding'
LEAD = 'Letter shifting, reverse-alphabet codes, number codes and word-to-word codes, with a quick way to find the rule.'
P = lambda c: ord(c) - 64
shift = lambda w, n: ''.join(chr((P(c) - 1 + n) % 26 + 65) for c in w)
rev = lambda w: ''.join(chr(91 - P(c)) for c in w)
SCENES = [
 sc('Letter shifting',
    ('In the simplest codes, every letter moves forward or back by the same number.', 'Each letter ± n'),
    ('If ROAD is written as TQCF, each letter moves 2 steps forward.', 'ROAD → TQCF (+2)'),
    ('So LAMP will be NCOR.', 'LAMP → <b>NCOR</b>')),
 sc('Reverse-alphabet codes',
    ('In a reverse code, A becomes Z, B becomes Y, and so on. A letter and its partner add up to 27.', 'A ↔ Z, B ↔ Y … (sum 27)'),
    ('Useful pairs to remember: A Z, B Y, C X, M N.', 'AZ · BY · CX · MN'),
    ('So GOLD is written TLOW.', 'GOLD → <b>TLOW</b>')),
 q('If CHAIR is coded as DIBJS, how is TABLE coded?', ['UBCMF', 'VBCMF', 'UCCMF', 'UBDMF'], 0, 'Each letter moves one step forward: T→U, A→B, B→C, L→M, E→F, giving UBCMF.'),
 sc('Number codes',
    ('Sometimes each letter is replaced by its position number.', 'Letter → position'),
    ('BAD could be 2, 1, 4. Or the code could be the sum: 7.', 'BAD → 2-1-4 or 7'),
    ('If CAB is 6, add the positions of FED: 6 plus 5 plus 4 is 15.', 'FED → 6 + 5 + 4 = <b>15</b>')),
 q('In a code, PEN = 35. Using the same rule (sum of letter positions), what is INK?', ['34', '35', '33', '36'], 0, 'I = 9, N = 14, K = 11. 9 + 14 + 11 = 34. Check PEN: 16 + 5 + 14 = 35.'),
 sc('Word codes',
    ('In a sentence code, find the word common to two sentences. Its code is the code common to both.', 'Common word ↔ common code'),
    ('"tik pa lo" means "good red apple", and "pa mo su" means "red ripe mango". The common word is red, and the common code is pa.', 'red = <b>pa</b>')),
 q('If MOTHER is coded as NLGSVI in reverse-alphabet code, how is SISTER coded?', ['HRHGVI', 'HRGHVI', 'GRHGVI', 'HSHGVI'], 0, 'Reverse partners: S→H, I→R, S→H, T→G, E→V, R→I, giving HRHGVI.'),
 summary(('Compare the first letters of the word and its code to spot the shift.', 'Compare letter by letter'),
         ('Reverse partners add up to 27.', 'Reverse: sum 27'),
         ('For number codes, try positions and their sum.', 'Positions, sum')),
]
assert shift('ROAD', 2) == 'TQCF' and shift('LAMP', 2) == 'NCOR' and rev('GOLD') == 'TLOW' and shift('CHAIR', 1) == 'DIBJS' and shift('TABLE', 1) == 'UBCMF'
assert sum(map(P, 'FED')) == 15 and sum(map(P, 'CAB')) == 6 and sum(map(P, 'PEN')) == 35 and sum(map(P, 'INK')) == 34 and rev('MOTHER') == 'NLGSVI' and rev('SISTER') == 'HRHGVI'
