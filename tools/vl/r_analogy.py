from _kit import sc, q, summary
TOPIC = 'Analogies'; PART = 1; SUBJ = 'General Intelligence and Reasoning'
TITLE = 'Analogies'
LEAD = 'Word, number and letter analogies: finding the relationship in the first pair and applying it to the second.'
P = lambda c: ord(c) - 64
SCENES = [
 sc('What an analogy is',
    ('An analogy says: A is to B as C is to D. The same relationship links both pairs.', 'A : B :: C : D'),
    ('Your job is to name the relationship in the first pair in one short sentence.', 'Step 1: name the relationship'),
    ('Then apply exactly that relationship to the second pair.', 'Step 2: apply it to C')),
 sc('Word analogies',
    ('Doctor is to hospital as teacher is to school. The relationship is "works in".', 'Doctor : Hospital :: Teacher : School (works in)'),
    ('Pen is to write as knife is to cut. The relationship is "is used to".', 'Pen : Write :: Knife : Cut (used to)'),
    ('Common types are: worker and place, tool and use, part and whole, animal and young one, and word and opposite.', 'worker–place · tool–use · part–whole · animal–young · opposites')),
 q('Cow : Calf :: Horse : ?', ['Pony', 'Foal', 'Colt', 'Kid'], 1, 'A calf is the young one of a cow; the young one of a horse is called a foal.'),
 sc('Number analogies',
    ('Look for squares, cubes, doubling or adding a fixed number.', 'squares · cubes · × n · + n'),
    ('3 is to 27 as 5 is to what? 27 is 3 cubed, so the answer is 5 cubed, 125.', '3 : 27 :: 5 : <b>125</b> (cube)'),
    ('6 is to 35 as 8 is to what? 35 is 6 squared minus 1, so the answer is 63.', '6 : 35 :: 8 : <b>63</b> (n² − 1)')),
 q('7 : 50 :: 9 : ?', ['81', '82', '80', '90'], 1, '7² + 1 = 50, so 9² + 1 = 82.'),
 sc('Letter analogies',
    ('Write letter positions: A is 1, B is 2, up to Z is 26.', 'A = 1 … Z = 26'),
    ('ACE is to BDF. Each letter moves one step forward.', 'ACE → BDF (+1 each)'),
    ('So GIK goes to HJL.', 'GIK → <b>HJL</b>')),
 q('CAT : DCW :: DOG : ?', ['EPH', 'EQJ', 'FQJ', 'EQI'], 1, 'C→D (+1), A→C (+2), T→W (+3). D+1 = E, O+2 = Q, G+3 = J: EQJ.'),
 q('Book : Library :: Painting : ?', ['Artist', 'Gallery', 'Canvas', 'Frame'], 1, 'Books are kept and shown in a library; paintings are kept and shown in a gallery.'),
 summary(('Say the relationship of the first pair in one line.', 'Name the relationship'),
         ('For numbers, test squares, cubes and plus or minus 1.', 'n², n³, ± 1'),
         ('For letters, write the positions and look at the steps.', 'A = 1 … Z = 26, look at steps')),
]
sh = lambda w, d: ''.join(chr((P(c) - 1 + s) % 26 + 65) for c, s in zip(w, d))
assert 5**3 == 125 and 8*8 - 1 == 63 and 7*7 + 1 == 50 and 9*9 + 1 == 82 and sh('ACE', [1, 1, 1]) == 'BDF' and sh('GIK', [1, 1, 1]) == 'HJL'
assert sh('CAT', [1, 2, 3]) == 'DCW' and sh('DOG', [1, 2, 3]) == 'EQJ'
