from _kit import sc, q, summary
TOPIC = 'Decision Making'; PART = 1; SUBJ = 'General Intelligence and Reasoning'
TITLE = 'Decision Making'
LEAD = 'Applying given rules or conditions to a case and picking the right decision, step by step, without adding your own assumptions.'
SCENES = [
 sc('How these questions work',
    ('You are given conditions, for example for selecting a candidate, and then a person\'s details.', 'Conditions + a case'),
    ('Check each condition one by one, in order.', 'Check each condition'),
    ('If a condition is not met, look for an exception rule before rejecting.', 'Look for exceptions')),
 sc('Worked example',
    ('Conditions: a candidate must be at least 18, must have passed Class 12, and must score at least 50% in a test. If the age is under 18 but the test score is above 80%, refer the case to the principal.', '≥ 18 · Class 12 · test ≥ 50% · exception: < 18 & > 80% → refer'),
    ('Asha is 17, has passed Class 12 and scored 85%.', 'Asha: 17 · Class 12 ✓ · 85%'),
    ('She fails the age rule, but the exception applies. So her case is referred to the principal.', 'Decision: <b>refer to principal</b>')),
 q('Using the same rules, Kiran is 19, has passed Class 12 and scored 48% in the test. What is the decision?', ['Selected', 'Not selected', 'Referred to principal', 'Data inadequate'], 1, 'Kiran fails the test-score condition (48% < 50%) and no exception covers it.'),
 q('Using the same rules, Neha is 20 and scored 72% in the test. Nothing is said about Class 12. What is the decision?', ['Selected', 'Not selected', 'Referred to principal', 'Data inadequate'], 3, 'Class 12 status is not given, so the decision cannot be made: data inadequate.'),
 summary(('Check conditions in order.', 'In order'),
         ('Use exception rules before rejecting.', 'Exceptions first'),
         ('If information is missing, the answer is "data inadequate".', 'Missing → data inadequate')),
]
def decide(age, c12, score):
    if c12 is None: return 'Data inadequate'
    if age < 18 and score > 80 and c12: return 'Referred to principal'
    return 'Selected' if age >= 18 and c12 and score >= 50 else 'Not selected'
assert decide(17, True, 85) == 'Referred to principal' and decide(19, True, 48) == 'Not selected' and decide(20, None, 72) == 'Data inadequate'
