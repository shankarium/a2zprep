from _kit import sc, q, summary
TOPIC = 'Maps'; PART = 1; SUBJ = 'General Intelligence and Reasoning'
TITLE = 'Maps and Direction Sense'
LEAD = 'The eight directions, left and right turns, final direction and shortest distance from the start, and reading a simple map.'
SCENES = [
 sc('The eight directions',
    ('On a map, north is up, south is down, east is right and west is left.', 'N up · S down · E right · W left'),
    ('Between them are north-east, south-east, south-west and north-west.', 'NE · SE · SW · NW'),
    ('A right turn moves clockwise: north becomes east. A left turn moves anticlockwise: north becomes west.', 'Right = clockwise · left = anticlockwise')),
 sc('Distance from the start',
    ('Raju walks 6 kilometres north, then turns right and walks 8 kilometres.', '6 km N, right, 8 km'),
    ('Turning right from north means he walks east.', 'Right from N → E'),
    ('He is 6 north and 8 east of the start. The straight distance is root of 36 plus 64, which is 10 kilometres, towards the north-east.', '√(6² + 8²) = <b>10 km</b>, north-east')),
 q('Meera walks 5 km south, turns left and walks 3 km, then turns left again and walks 9 km. How far is she from the start, and in which direction?', ['5 km, North', '5 km, North-East', '4 km, North', '13 km, North-East'], 1, 'South 5, left = east 3, left = north 9. Net: 4 km north and 3 km east, so √(16 + 9) = 5 km to the north-east.'),
 sc('Shadows',
    ('In the morning the sun is in the east, so shadows fall towards the west.', 'Morning: shadow → west'),
    ('In the evening the sun is in the west, so shadows fall towards the east.', 'Evening: shadow → east')),
 q('One evening, Anil stands facing his shadow. Which direction is he facing?', ['West', 'East', 'North', 'South'], 1, 'In the evening the shadow falls to the east, so facing the shadow means facing east.'),
 q('Facing north, Sonu turns 90° clockwise, then 180° anticlockwise. Which direction does he face now?', ['East', 'West', 'South', 'North'], 1, '90° clockwise from north is east. 180° from east is west.'),
 summary(('Right turns are clockwise, left turns are anticlockwise.', 'Right ↻ · left ↺'),
         ('Use Pythagoras for the straight distance back to the start.', '√(x² + y²)'),
         ('Morning shadows point west, evening shadows point east.', 'Shadows: AM west, PM east')),
]
D = ['N', 'E', 'S', 'W']; R = lambda d, n: D[(D.index(d) + n) % 4]
assert R('N', 1) == 'E' and (6*6 + 8*8) == 100 and R('S', -1) == 'E' and R('E', -1) == 'N' and (9 - 5, 3) == (4, 3) and 4*4 + 3*3 == 25 and R(R('N', 1), -2) == 'W'
