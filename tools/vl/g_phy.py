from _kit import sc, q, summary, facts, GA
TOPIC = 'General Science and Life Science (up to Class 10 CBSE)'; PART = 1; SUBJ = GA
TITLE = 'General Science (part 1): Physics'
LEAD = 'SI units, motion and Newton\'s laws, work and energy, sound, light and electricity at Class 10 level.'
SCENES = [
 facts('SI units', 'Every quantity has an SI unit.', [
    ('Force is measured in newtons, work and energy in joules, and power in watts.', 'Force N · energy J · power W'),
    ('Pressure is measured in pascals, and frequency in hertz.', 'Pressure Pa · frequency Hz'),
    ('Electric current is measured in amperes, and resistance in ohms.', 'Current A · resistance Ω')]),
 q('What is the SI unit of power?', ['Joule', 'Watt', 'Newton', 'Pascal'], 1, 'Power is measured in watts (1 watt = 1 joule per second).'),
 sc('Newton\'s laws of motion',
    ('First law: an object stays at rest or keeps moving in a straight line unless a force acts on it. This is inertia.', '1st: inertia'),
    ('Second law: force equals mass times acceleration.', '2nd: F = m × a'),
    ('Third law: every action has an equal and opposite reaction. A rocket works this way.', '3rd: action = reaction (rocket)')),
 sc('Sound and light',
    ('Sound needs a medium. It travels fastest in solids and cannot travel through a vacuum.', 'Sound: solids fastest, not in vacuum'),
    ('Light travels at about 3 lakh kilometres per second in a vacuum, that is 3 times 10 to the 8 metres per second.', 'Light ≈ 3 × 10⁸ m/s'),
    ('A convex lens converges light and is used to correct long-sightedness. A concave lens is used for short-sightedness.', 'Convex → long-sight · concave → short-sight')),
 q('Short-sightedness (myopia) is corrected using a:', ['Convex lens', 'Concave lens', 'Plane mirror', 'Prism'], 1, 'Myopia is corrected with a concave (diverging) lens.'),
 sc('Electricity',
    ('Ohm\'s law: voltage equals current times resistance.', 'V = I × R'),
    ('A bulb on 220 volts with a current of 0.5 amperes has a resistance of 440 ohms.', '220 ÷ 0.5 = <b>440 Ω</b>'),
    ('Electric power is voltage times current. That bulb uses 110 watts.', 'P = V × I = 220 × 0.5 = <b>110 W</b>')),
 q('A heater draws 4 A from a 220 V supply. What is its power?', ['55 W', '880 W', '224 W', '440 W'], 1, 'P = V × I = 220 × 4 = 880 W.'),
 summary(('Learn the SI units.', 'N · J · W · Pa · Hz · A · Ω'),
         ('Force equals mass times acceleration; action equals reaction.', 'F = ma · action = reaction'),
         ('Ohm\'s law V equals I R, and power equals V times I.', 'V = IR · P = VI')),
]
assert 220/0.5 == 440 and 220*0.5 == 110 and 220*4 == 880
