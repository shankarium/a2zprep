from itertools import product
from _kit import sc, q, summary
TOPIC = 'Syllogism'; PART = 1; SUBJ = 'General Intelligence and Reasoning'
TITLE = 'Syllogism'
LEAD = 'All, some and no statements, drawing Venn pictures, definite conclusions, and the "either-or" case.'
SCENES = [
 sc('Three kinds of statements',
    ('"All A are B" means the A circle sits fully inside the B circle.', 'All A are B → A inside B'),
    ('"Some A are B" means the circles overlap at least a little.', 'Some A are B → overlap'),
    ('"No A is B" means the circles do not touch.', 'No A is B → apart'),
    ('Rule: take the statements as true, even if they sound odd in real life.', 'Assume statements are true')),
 sc('Definite conclusions',
    ('All dogs are animals. All animals are living things.', 'All dogs are animals · All animals are living'),
    ('Draw it: dogs inside animals, animals inside living things.', 'Dogs ⊂ Animals ⊂ Living'),
    ('So "all dogs are living things" definitely follows.', '✓ All dogs are living things'),
    ('But "all living things are dogs" does not follow.', '✗ All living things are dogs')),
 q('Statements: All pens are books. Some books are bags. Conclusion I: Some pens are bags. Conclusion II: Some books are pens. Which follow?', ['Only I', 'Only II', 'Both', 'Neither'], 1, 'Pens sit inside books, so some books are pens (II follows). The bags may overlap books away from pens, so I does not definitely follow.'),
 sc('"Some" works both ways',
    ('If some A are B, then some B are A too.', 'Some A are B ⟺ Some B are A'),
    ('If all A are B, then some B are A. But not all B are A.', 'All A are B → Some B are A'),
    ('If no A is B, then no B is A.', 'No A is B ⟺ No B is A')),
 sc('The either-or case',
    ('Statements: Some cats are white. Conclusions: All cats are white. Some cats are not white.', 'Some cats are white'),
    ('Neither conclusion is certain alone. But one of them must be true, because the two cover every possibility.', 'Neither alone, but one must be true'),
    ('So the answer is "either I or II follows".', 'Either I or II')),
 q('Statements: No chair is a table. All tables are desks. Conclusion I: No desk is a chair. Conclusion II: Some desks are not chairs. Which follow?', ['Only I', 'Only II', 'Both', 'Neither'], 1, 'Tables are desks and no table is a chair, so those desks (the tables) are not chairs: II follows. Other desks could be chairs, so I does not follow.'),
 summary(('Draw circles for all, some and no.', 'Draw circles'),
         ('A conclusion follows only if it is true in every possible drawing.', 'True in every drawing'),
         ('Look for an either-or pair when two conclusions cover all cases.', 'Check either-or')),
]
# brute-force check of the two questions over small set models
def follows(prem, concl, sets=('P', 'K', 'G'), n=3):
    import itertools
    U = range(n)
    for bits in itertools.product(range(1 << n), repeat=len(sets)):
        S = {s: {u for u in U if b >> u & 1} for s, b in zip(sets, bits)}
        if all(S[s] for s in sets) and all(p(S) for p in prem) and not concl(S): return False
    return True
All = lambda a, b: lambda S: S[a] <= S[b]; Some = lambda a, b: lambda S: bool(S[a] & S[b]); No = lambda a, b: lambda S: not (S[a] & S[b]); SomeNot = lambda a, b: lambda S: bool(S[a] - S[b])
pr = [All('P', 'K'), Some('K', 'G')]
assert not follows(pr, Some('P', 'G')) and follows(pr, Some('K', 'P'))
pr = [No('C', 'T'), All('T', 'D')]
assert not follows(pr, No('D', 'C'), ('C', 'T', 'D')) and follows(pr, SomeNot('D', 'C'), ('C', 'T', 'D'))
