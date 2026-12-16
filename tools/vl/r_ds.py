from _kit import sc, q, summary
TOPIC = 'Data Sufficiency'; PART = 1; SUBJ = 'General Intelligence and Reasoning'
TITLE = 'Data Sufficiency'
LEAD = 'Deciding whether statement I alone, II alone, either, both together, or neither is enough to answer a question, without solving fully.'
SCENES = [
 sc('What is asked',
    ('You get a question and two statements. You do not need the answer, only whether the data is enough.', 'Enough data? Not the answer'),
    ('Check statement I alone. Then II alone. Only if neither works alone, check them together.', 'I alone → II alone → together'),
    ('The usual options: I alone, II alone, either alone, both together, or neither.', 'I · II · either · both · neither')),
 sc('Worked example',
    ('Question: what is Ravi\'s age? Statement I: Ravi is 4 years older than Sita. Statement II: Sita is 20.', 'Ravi\'s age?'),
    ('Statement I alone gives a relation but no number. Not enough.', 'I alone ✗'),
    ('Statement II alone says nothing about Ravi. Not enough.', 'II alone ✗'),
    ('Together: Ravi is 24. So both statements together are needed.', 'Together ✓ → <b>both needed</b>')),
 q('Is x an even number? I: x is divisible by 4. II: x is a multiple of 3.', ['II alone', 'I alone', 'Both together', 'Neither'], 1, 'Divisible by 4 means even, so I alone is enough. II alone is not (3 is odd, 6 is even).'),
 q('What is the area of a rectangle? I: Its perimeter is 30 cm. II: Its length is 10 cm.', ['I alone', 'Both together', 'II alone', 'Neither'], 1, 'From I and II together, breadth = 15 − 10 = 5 cm and area = 50 cm². Neither alone is enough.'),
 q('Which direction is A facing? I: When A turns right, A faces north. II: When A turns left, A faces south.', ['I alone', 'Either alone', 'Both together', 'Neither'], 1, 'From I, A faces west. From II, A also faces west. Each alone is enough.'),
 summary(('Do not solve fully; just check if it can be solved.', 'Check, do not solve'),
         ('Test each statement alone before combining.', 'Alone first'),
         ('"Either" means each one alone is enough.', 'Either = each alone works')),
]
assert all(x % 2 == 0 for x in range(0, 100, 4)) and (3 % 2, 6 % 2) == (1, 0) and 10*(15 - 10) == 50
D = ['N', 'E', 'S', 'W']; assert D[(D.index('W') + 1) % 4] == 'N' and D[(D.index('W') - 1) % 4] == 'S'
