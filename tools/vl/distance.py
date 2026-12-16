from fractions import Fraction as F
from _kit import bar, big, flow, summ, q
TITLE = 'Time and Distance'; SUBJ = 'Mathematics'
LEAD = 'Speed, distance and time, km/h to m/s, average speed, relative speed, and trains passing poles, platforms and other trains.'
SCENES = [
 dict(t='The speed triangle', say=['Distance equals speed times time.', 'So speed is distance divided by time, and time is distance divided by speed.', 'A bus covers 180 kilometres in 4 hours. Its speed is 45 kilometres an hour.'],
      show=big('Distance = Speed × Time', 0) + big('Speed = D ÷ T · Time = D ÷ S', 1) + big('180 km ÷ 4 h = <b>45 km/h</b>', 2)),
 dict(t='km/h to m/s', say=['Train questions often mix kilometres per hour and metres per second.', 'To change kilometres per hour into metres per second, multiply by 5 over 18.', '72 kilometres an hour times 5 over 18 is 20 metres per second.', 'To go back, multiply by 18 over 5.'],
      show=big('km/h → m/s: × 5/18', 1) + big('72 × 5/18 = <b>20 m/s</b>', 2) + big('m/s → km/h: × 18/5', 3)),
 q('What is 90 km/h in metres per second?', ['20', '25', '30', '32.4'], 1, '90 × 5/18 = 25 m/s.'),
 dict(t='Average speed', say=['A car goes to a town at 40 kilometres an hour and comes back at 60.', 'The average speed is not 50.', 'For equal distances, average speed is 2 x y over x plus y.', '2 times 40 times 60 is 4,800. Divide by 100: 48 kilometres an hour.'],
      show=big('Go 40 km/h, return 60 km/h', 0) + big('✗ (40 + 60) ÷ 2 = 50', 1, 'vwarn') + big('Equal distances: 2xy ÷ (x + y)', 2) + big('4,800 ÷ 100 = <b>48 km/h</b>', 3)),
 dict(t='Relative speed', say=['When two objects move in the same direction, subtract their speeds.', 'When they move towards each other, add their speeds.', 'This combined speed is called the relative speed.'],
      show=big('Same direction: S₁ − S₂', 0) + big('Opposite directions: S₁ + S₂', 1) + big('= relative speed', 2)),
 dict(t='Trains: poles and platforms', say=['To pass a pole, a train covers only its own length.', 'A 180 metre train at 54 kilometres an hour, which is 15 metres per second, passes a pole in 12 seconds.', 'To pass a platform, it covers its own length plus the platform.', 'With a 120 metre platform: 300 metres at 15 metres per second is 20 seconds.'],
      show=big('Pole: distance = train length', 0) + big('180 m ÷ 15 m/s = <b>12 s</b>', 1) + big('Platform: train + platform', 2) + big('(180 + 120) ÷ 15 = <b>20 s</b>', 3)),
 dict(t='Two trains crossing', say=['Two trains, 120 metres and 80 metres long, run towards each other at 50 and 40 kilometres an hour.', 'Relative speed is 90 kilometres an hour, which is 25 metres per second.', 'Distance to cover is both lengths: 200 metres.', '200 divided by 25 is 8 seconds.'],
      show=big('120 m & 80 m · 50 & 40 km/h, opposite', 0) + big('50 + 40 = 90 km/h = 25 m/s', 1) + big('Distance = 120 + 80 = 200 m', 2) + big('200 ÷ 25 = <b>8 s</b>', 3)),
 q('A man walks to office at 30 km/h and returns at 20 km/h. What is his average speed?', ['25 km/h', '24 km/h', '22 km/h', '26 km/h'], 1, '2 × 30 × 20 ÷ (30 + 20) = 1,200 ÷ 50 = 24 km/h.'),
 q('A 240 m long train passes a pole in 16 seconds. What is its speed in km/h?', ['15', '54', '48', '60'], 1, '240 ÷ 16 = 15 m/s. 15 × 18/5 = 54 km/h.'),
 q('A 150 m train running at 72 km/h crosses a 250 m bridge. How long does it take?', ['12.5 s', '20 s', '7.5 s', '25 s'], 1, '72 km/h = 20 m/s. Distance = 150 + 250 = 400 m. 400 ÷ 20 = 20 s.'),
 dict(t='Summary', say=['To sum up.', 'Distance is speed times time. Multiply by 5 over 18 to get metres per second.', 'For equal distances, average speed is 2 x y over x plus y.', 'Relative speed: subtract for the same direction, add for opposite. Trains cover their own length plus whatever they cross.'],
      show=summ(['D = S × T · km/h × 5/18 = m/s', 'Average (equal distances) = 2xy/(x + y)', 'Same dir −, opposite + · train covers its length + object'])),
]
assert 180/4 == 45 and 72*F(5, 18) == 20 and 90*F(5, 18) == 25 and F(2*40*60, 100) == 48
assert 54*F(5, 18) == 15 and 180/15 == 12 and 300/15 == 20 and 90*F(5, 18) == 25 and 200/25 == 8
assert F(2*30*20, 50) == 24 and F(240, 16)*F(18, 5) == 54 and 72*F(5, 18) == 20 and 400/20 == 20
