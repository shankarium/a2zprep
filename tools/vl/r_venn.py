from _kit import sc, q, summary
TOPIC = 'Venn Diagrams'; PART = 1; SUBJ = 'General Intelligence and Reasoning'
TITLE = 'Venn Diagrams'
LEAD = 'Choosing the diagram that shows how three groups relate, and counting regions with the formula n(A or B) = n(A) + n(B) − n(both).'
V = lambda cls: f'<svg viewBox="0 0 200 110" width="220" data-k="{{k}}" role="img" aria-label="Venn diagram">{cls}</svg>'
C = lambda x, y, r, c: f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" fill-opacity=".25" stroke="currentColor"/>'
T = lambda x, y, s: f'<text x="{x}" y="{y}" font-size="11" text-anchor="middle" fill="currentColor">{s}</text>'
SCENES = [
 sc('Three ways circles meet',
    ('One group can sit inside another. All cats are animals.', V(C(100, 55, 50, '#e8a20c') + C(100, 65, 25, '#1d2a6b') + T(100, 25, 'Animals') + T(100, 70, 'Cats'))),
    ('Two groups can overlap. Some doctors are women.', V(C(75, 55, 40, '#e8a20c') + C(125, 55, 40, '#1d2a6b') + T(60, 58, 'Doctors') + T(142, 58, 'Women'))),
    ('Or they can be completely apart. No cat is a fish.', V(C(55, 55, 35, '#e8a20c') + C(145, 55, 35, '#1d2a6b') + T(55, 58, 'Cats') + T(145, 58, 'Fish')))),
 sc('Three groups',
    ('Which diagram shows: Mother, Woman, Doctor?', 'Mother, Woman, Doctor'),
    ('Every mother is a woman, so mother sits inside woman. Some women and some mothers are doctors, so the doctor circle overlaps both.', V(C(85, 55, 48, '#e8a20c') + C(80, 60, 24, '#1d2a6b') + C(140, 55, 35, '#1a7f52') + T(55, 25, 'Woman') + T(80, 64, 'Mother') + T(160, 58, 'Doctor')))),
 q('Which relationship fits: India, Kerala, Asia?', ['All three apart', 'One inside another inside another', 'Two overlapping, one apart', 'All three overlapping'], 1, 'Kerala is inside India, and India is inside Asia: three nested circles.'),
 sc('Counting with Venn diagrams',
    ('In a class, 25 students play cricket, 18 play football and 7 play both.', 'Cricket 25 · Football 18 · Both 7'),
    ('Students who play at least one game: 25 plus 18 minus 7, which is 36.', 'Either = 25 + 18 − 7 = <b>36</b>'),
    ('Only cricket is 25 minus 7, which is 18. Only football is 11.', 'Only cricket 18 · only football 11')),
 q('In a group of 60 people, 35 speak Hindi, 30 speak English and 10 speak neither. How many speak both?', ['5', '15', '10', '20'], 1, 'Speak at least one = 60 − 10 = 50. Both = 35 + 30 − 50 = 15.'),
 summary(('Inside, overlapping or apart: decide for each pair.', 'Decide pair by pair'),
         ('Either equals A plus B minus both.', 'n(A ∪ B) = A + B − both'),
         ('Subtract those who are in neither first.', 'Remove "neither" first')),
]
assert 25 + 18 - 7 == 36 and 25 - 7 == 18 and 18 - 7 == 11 and 35 + 30 - (60 - 10) == 15
