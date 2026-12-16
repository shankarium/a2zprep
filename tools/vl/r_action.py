from _kit import sc, q, summary
TOPIC = 'Statement and Courses of Action'; PART = 1; SUBJ = 'General Intelligence and Reasoning'
TITLE = 'Statement and Courses of Action'
LEAD = 'Choosing practical, reasonable actions for a problem: what solves or reduces the problem, and what is extreme, impractical or off-topic.'
SCENES = [
 sc('What makes a good action',
    ('A course of action should reduce or solve the problem in the statement.', 'Reduces or solves the problem'),
    ('It should be practical and reasonable, not extreme.', 'Practical, not extreme'),
    ('Actions like "ban it completely" or "punish everyone" usually do not follow.', 'Ban everything / punish all → usually ✗')),
 sc('Worked example',
    ('Statement: Many passengers are travelling without tickets on suburban trains.', 'Problem: ticketless travel'),
    ('Action I: Increase ticket checking and fines. This is practical and targets the problem. It follows.', 'I ✓ more checks and fines'),
    ('Action II: Stop all suburban trains. This is extreme and harms everyone. It does not follow.', 'II ✗ stop all trains')),
 q('Statement: Several villages report a shortage of drinking water this summer. Action I: Send water tankers to the affected villages. Action II: Ask the villagers to move to cities.', ['Only II', 'Only I', 'Both', 'Neither'], 1, 'Tankers give immediate relief. Moving villagers is extreme and impractical.'),
 q('Statement: A sudden rise in dengue cases has been reported in a town. Action I: Clear stagnant water and spray against mosquitoes. Action II: Set up awareness camps about prevention.', ['Only I', 'Both', 'Only II', 'Neither'], 1, 'Both are practical and reduce the problem.'),
 summary(('A good action reduces the problem and is practical.', 'Reduce + practical'),
         ('Extreme or unrelated actions do not follow.', 'No extremes'),
         ('Both actions can follow if both help.', 'Both can follow')),
]
