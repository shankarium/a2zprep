from fractions import Fraction as F
from _kit import bar, big, flow, summ, q
TITLE = 'Time and Work'; SUBJ = 'Mathematics'
LEAD = 'One day\'s work, working together, the LCM (total units) method, finding one person\'s time, pipes and cisterns, and men-days.'
SCENES = [
 dict(t='One day\'s work', say=['If A finishes a job in 10 days, A does one tenth of the job each day.', 'This is the key idea: time and one day\'s work are reciprocals.', 'B finishes the same job in 15 days, so B does one fifteenth each day.'],
      show=big('A: 10 days → <b>1/10</b> per day', 0) + big('time ↔ 1 ÷ time', 1) + big('B: 15 days → <b>1/15</b> per day', 2)),
 dict(t='Working together', say=['Together, A and B do one tenth plus one fifteenth each day.', 'That is 3 thirtieths plus 2 thirtieths, which is 5 thirtieths, or one sixth.', 'So together they finish the job in 6 days.'],
      show=big('1/10 + 1/15', 0) + big('= 3/30 + 2/30 = 1/6', 1) + big('Together: <b>6 days</b>', 2)),
 dict(t='The units method (faster)', say=['Here is a faster way. Take the total work as the LCM of 10 and 15, which is 30 units.', 'A does 30 over 10, which is 3 units a day. B does 2 units a day.', 'Together they do 5 units a day. 30 divided by 5 is 6 days. Same answer, no fractions.'],
      show=big('Total work = LCM(10, 15) = 30 units', 0) + bar('A: 3 units/day', 60, 1) + bar('B: 2 units/day', 40, 1, 'alt') + big('30 ÷ (3 + 2) = <b>6 days</b>', 2)),
 q('A can do a job in 12 days and B in 24 days. In how many days can they do it together?', ['18', '8', '6', '9'], 1, 'Total = 24 units. A does 2 a day, B does 1. 24 ÷ 3 = 8 days.'),
 dict(t='Finding one person\'s time', say=['A and B together take 12 days. A alone takes 20 days. How long does B take alone?', 'Take total work as LCM of 12 and 20, which is 60 units.', 'Together they do 5 units a day. A does 3. So B does 2 units a day.', 'B alone takes 60 divided by 2, which is 30 days.'],
      show=big('A + B: 12 days · A: 20 days', 0) + big('Total = LCM(12, 20) = 60 units', 1) + big('A + B = 5/day, A = 3/day → B = 2/day', 2) + big('B alone: 60 ÷ 2 = <b>30 days</b>', 3)),
 q('A, B and C can do a job in 10, 12 and 15 days. In how many days can they finish it together?', ['5', '4', '6', '3'], 1, 'Total = LCM = 60 units. Per day: 6 + 5 + 4 = 15 units. 60 ÷ 15 = 4 days.'),
 dict(t='Pipes and cisterns', say=['A pipe that fills a tank does positive work. A leak or an outlet does negative work.', 'A pipe fills a tank in 6 hours. A leak empties it in 12 hours.', 'Take 12 units. The pipe adds 2 an hour, the leak removes 1. Net: 1 unit an hour.', 'So the tank fills in 12 hours.'],
      show=big('Filling = +, emptying = −', 0) + big('Fill 6 h, leak 12 h → total 12 units', 1) + big('+2 − 1 = 1 unit an hour', 2) + big('Tank fills in <b>12 hours</b>', 3)),
 dict(t='Men and days', say=['If more people work, the job takes fewer days. Men times days stays the same.', 'Men 1 times days 1 equals men 2 times days 2.', '12 men finish a job in 15 days: that is 180 man-days.', '9 men will need 180 divided by 9, which is 20 days.'],
      show=big('More men → fewer days', 0) + big('M₁ × D₁ = M₂ × D₂', 1) + big('12 × 15 = 180 man-days', 2) + big('9 men: 180 ÷ 9 = <b>20 days</b>', 3)),
 q('20 men can build a wall in 18 days. How many men are needed to build it in 12 days?', ['24', '30', '27', '36'], 1, '20 × 18 = 360 man-days. 360 ÷ 12 = 30 men.'),
 q('Pipe A fills a tank in 20 minutes. Pipe B empties it in 30 minutes. If both are open, how long will the tank take to fill?', ['50 min', '60 min', '12 min', '40 min'], 1, 'Total = 60 units. A adds 3 a minute, B removes 2. Net 1 a minute, so 60 minutes.'),
 dict(t='Summary', say=['To sum up.', 'One day\'s work is 1 over the time. Add rates when people work together.', 'The units method, with total work as an LCM, avoids fractions.', 'Leaks are negative work, and men times days stays constant.'],
      show=summ(['Rate = 1 ÷ time · together: add rates', 'Units method: total = LCM of the times', 'Leak/outlet = negative · M₁D₁ = M₂D₂'])),
]
assert F(1, 10)+F(1, 15) == F(1, 6) and 30/(3+2) == 6 and 24/(2+1) == 8 and 60/(5-3) == 30
assert 60/(6+5+4) == 4 and 12/(2-1) == 12 and 12*15/9 == 20 and 20*18/12 == 30 and 60/(3-2) == 60
