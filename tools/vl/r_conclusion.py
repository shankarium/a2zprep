from _kit import sc, q, summary
TOPIC = 'Statement and Conclusion'; PART = 1; SUBJ = 'General Intelligence and Reasoning'
TITLE = 'Statement and Conclusion'
LEAD = 'When does a conclusion follow from a statement? Staying inside the statement, avoiding extreme words, and spotting assumptions.'
SCENES = [
 sc('The one rule',
    ('A conclusion follows only if it can be drawn from the statement itself, without outside knowledge.', 'Only from the statement'),
    ('Accept the statement as true, even if you disagree with it.', 'Accept it as true'),
    ('Be careful with strong words like "all", "only", "always" and "never" in a conclusion.', 'Beware: all, only, always, never')),
 sc('Worked example',
    ('Statement: Regular exercise keeps the heart healthy.', 'Statement: exercise → healthy heart'),
    ('Conclusion I: People who exercise regularly are likely to have healthier hearts. This follows.', 'I ✓ follows'),
    ('Conclusion II: Only exercise keeps the heart healthy. This does not follow; the word "only" goes beyond the statement.', 'II ✗ ("only" goes too far)')),
 q('Statement: The railway has added more trains on the busy Mumbai–Pune route. Conclusion I: The route had heavy demand. Conclusion II: All other routes have enough trains.', ['Only II', 'Only I', 'Both', 'Neither'], 1, 'Adding trains on a busy route suggests demand (I). Nothing is said about other routes, so II does not follow.'),
 q('Statement: Students who revise daily score better in exams. Conclusion I: Daily revision helps in exams. Conclusion II: Students who do not revise daily always fail.', ['Only II', 'Only I', 'Both', 'Neither'], 1, 'I restates the idea. II uses "always fail", which the statement does not say.'),
 sc('Assumptions are different',
    ('An assumption is something the speaker takes for granted before making the statement.', 'Assumption = taken for granted'),
    ('Notice: "Use our app to book tickets quickly." The assumption is that people want to book tickets quickly.', '"Book quickly with our app" → people want speed'),
    ('A conclusion comes after the statement; an assumption comes before it.', 'Conclusion: after · assumption: before')),
 q('Statement: "Carry an umbrella; it may rain today." Which is an assumption?', ['It will rain all week', 'An umbrella can protect from rain', 'Umbrellas are expensive', 'It never rains here'], 1, 'The advice only makes sense if an umbrella protects you from rain.'),
 summary(('Stay inside the statement.', 'Stay inside'),
         ('Extreme words usually make a conclusion fail.', 'Extreme words fail'),
         ('An assumption is what the speaker takes for granted.', 'Assumption: taken for granted')),
]
