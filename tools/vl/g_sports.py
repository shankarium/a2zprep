from _kit import sc, q, summary, facts, GA, table
TOPIC = 'Games and Sports'; PART = 1; SUBJ = GA
TITLE = 'Games and Sports'
LEAD = 'Players per team, famous trophies and the games they belong to, the Olympics basics, and India\'s national sports awards.'
SCENES = [
 sc('Players in a team',
    ('Cricket, football and hockey each have 11 players on the field.', 'Cricket · Football · Hockey → 11'),
    ('Volleyball has 6, basketball has 5, and kabaddi has 7.', 'Volleyball 6 · Basketball 5 · Kabaddi 7'),
    ('Kho-kho has 9 players on the field, and polo has 4.', 'Kho-kho 9 · Polo 4')),
 q('How many players does a volleyball team have on the court?', ['5', '6', '7', '9'], 1, 'Volleyball: 6 players a side.'),
 facts('Trophies and their games', 'Trophies tell you the sport.', [
    ('The Ranji Trophy and the Duleep Trophy are cricket.', 'Ranji · Duleep → cricket'),
    ('The Durand Cup and the Santosh Trophy are football.', 'Durand Cup · Santosh Trophy → football'),
    ('The Thomas Cup and the Uber Cup are badminton. The Davis Cup is tennis.', 'Thomas · Uber → badminton · Davis Cup → tennis')]),
 q('The Santosh Trophy is associated with:', ['Cricket', 'Football', 'Hockey', 'Badminton'], 1, 'The Santosh Trophy is India\'s national football championship for state teams.'),
 sc('The Olympics',
    ('The modern Summer Olympics are held every four years. The first modern Games were in Athens in 1896.', 'Every 4 years · first modern Games: Athens 1896'),
    ('The Olympic flag has five interlocking rings, standing for five continents.', '5 rings'),
    ('India\'s first individual Olympic gold was won by Abhinav Bindra in shooting, at Beijing in 2008.', 'First individual gold: Abhinav Bindra, 2008 (shooting)')),
 facts('National sports awards', 'India gives these sports awards every year.', [
    ('The highest sports honour is the Major Dhyan Chand Khel Ratna Award.', 'Major Dhyan Chand Khel Ratna'),
    ('The Arjuna Award is for outstanding sportspersons.', 'Arjuna Award'),
    ('The Dronacharya Award is for coaches.', 'Dronacharya Award → coaches')]),
 q('The Dronacharya Award is given to:', ['Sportspersons', 'Coaches', 'Sports journalists', 'Umpires'], 1, 'The Dronacharya Award honours outstanding coaches.'),
 summary(('Know team sizes: 11 for cricket, football and hockey.', '11 · 6 · 5 · 7 · 9'),
         ('Match trophies to their sport.', 'Trophy → sport'),
         ('Khel Ratna is the top honour; Dronacharya is for coaches.', 'Khel Ratna · Arjuna · Dronacharya')),
]
