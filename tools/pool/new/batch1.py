"""Batch 1 of new pool questions (original, A2Z Prep). Run: python3 tools/pool/new/batch1.py > tools/pool/new/batch1.json
Numerical answers are computed here, so every key is checked."""
import json, random
from fractions import Fraction as F
random.seed(20261215)
Q = []


def inr(x):
    x = round(x, 2)
    s = f'{x:,.2f}'.rstrip('0').rstrip('.')
    return s


def add(subject, topic, q, right, wrong, m, level='M', unit=''):
    opts = [right] + wrong
    assert len(set(opts)) == 4, (q, opts)
    random.shuffle(opts)
    Q.append(dict(subject=subject, topic=topic, q=q, o=[f'{unit}{o}' if unit == '₹' else f'{o}{unit}' for o in opts], a=opts.index(right), m=m, level=level))


QA, RE = 'Quantitative Aptitude', 'Reasoning'
SI = 'Simple and compound interest'
# ---- simple and compound interest
for P, R, T in [(7200, 6.5, 4), (9600, 7.5, 3), (13500, 8, 2.5)]:
    si = P * R * T / 100
    add(QA, SI, f'What is the simple interest on ₹{inr(P)} at {R}% a year for {T} years?', inr(si), [inr(si * 1.1), inr(si * 0.9), inr(si + P * R / 100)],
        f'SI = P × R × T ÷ 100 = {inr(P)} × {R} × {T} ÷ 100 = ₹{inr(si)}.', 'E', '₹')
for P, si, T in [(4800, 1056, 4), (11250, 2700, 3)]:
    r = 100 * si / (P * T)
    add(QA, SI, f'At what rate of simple interest does ₹{inr(P)} earn ₹{inr(si)} in {T} years?', inr(r), [inr(r + 1), inr(r - 0.5), inr(r * 1.5)],
        f'R = 100 × SI ÷ (P × T) = 100 × {inr(si)} ÷ ({inr(P)} × {T}) = {inr(r)}%.', 'E', '%')
add(QA, SI, 'At simple interest, a sum becomes 1.6 times itself in 5 years. In how many years will it become 2.5 times itself at the same rate?',
    '12.5', ['10', '15', '7.5'], 'Interest of 0.6P in 5 years means 12% a year. To earn 1.5P takes 1.5 ÷ 0.12 = 12.5 years.', 'M', ' years')
for P, R in [(25000, 6), (18000, 9)]:
    d = P * (R / 100) ** 2
    add(QA, SI, f'What is the difference between compound and simple interest on ₹{inr(P)} for 2 years at {R}% a year?', inr(d), [inr(d * 2), inr(d / 2), inr(P * R / 100)],
        f'For 2 years, CI − SI = P(R/100)² = {inr(P)} × ({R}/100)² = ₹{inr(d)}.', 'M', '₹')
P = 32000
a = P * 1.025 ** 4
add(QA, SI, f'What will ₹{inr(P)} amount to in 1 year at 10% a year, compounded quarterly? (to the nearest rupee)', inr(round(a)), [inr(round(P * 1.1)), inr(round(P * 1.05 ** 2)), inr(round(a) + 200)],
    f'Rate per quarter 2.5%, 4 quarters: {inr(P)} × 1.025⁴ ≈ ₹{inr(round(a))}.', 'M', '₹')
P = 20000; a = P * 1.08 * 1.10 * 1.12
add(QA, SI, f'₹{inr(P)} is invested at compound interest for 3 years at 8%, 10% and 12% in the three years. What is the amount at the end?', inr(round(a, 2)),
    [inr(P * 1.3), inr(round(P * 1.1 ** 3, 2)), inr(round(a, 2) - 300)], f'A = {inr(P)} × 1.08 × 1.10 × 1.12 = ₹{inr(round(a, 2))}.', 'H', '₹')
add(QA, SI, 'A sum at compound interest amounts to ₹17,496 in 2 years and ₹18,895.68 in 3 years. What is the rate of interest?', '8', ['7', '9', '6'],
    'R = (18,895.68 − 17,496) ÷ 17,496 × 100 = 1,399.68 ÷ 17,496 × 100 = 8%.', 'M', '%')
add(QA, SI, 'A sum doubles in 6 years at compound interest. In how many years will it become 8 times itself?', '18', ['24', '12', '48'],
    'The factor for 6 years is 2, so 8 = 2³ needs 3 × 6 = 18 years.', 'M', ' years')
add(QA, SI, 'What is the effective rate of interest for 2 years at 12% a year compounded annually?', '25.44', ['24', '25', '26.44'],
    'Effective rate = 2R + R²/100 = 24 + 1.44 = 25.44%.', 'M', '%')
add(QA, SI, 'Two equal sums are lent: one at 9% simple interest for 4 years, the other at 7% simple interest for 6 years. The second earns ₹960 more. What is each sum?',
    '16,000', ['12,000', '19,200', '9,600'], 'Interest per ₹100: 36 and 42, a difference of 6 per ₹100. So P × 6/100 = 960 and P = ₹16,000.', 'H', '₹')

AV = 'Average and ages'
add(QA, AV, 'The average of 9 numbers is 47. What is their sum?', '423', ['413', '432', '470'], 'Sum = average × count = 47 × 9 = 423.', 'E')
add(QA, AV, 'What is the average of 13, 20, 27, 34, 41, 48 and 55?', '34', ['33', '35', '41'], 'The numbers are equally spaced, so the average is (13 + 55) ÷ 2 = 34.', 'E')
add(QA, AV, 'What is the average of the first 40 even natural numbers?', '41', ['40', '42', '20.5'], 'The average of the first n even numbers is n + 1 = 41.', 'E')
add(QA, AV, 'The average weight of 14 players rises by 0.75 kg when one player of 61 kg is replaced. How much does the new player weigh?', '71.5 kg',
    ['70 kg', '72.5 kg', '68.5 kg'], 'Total rises by 14 × 0.75 = 10.5 kg, so the new player weighs 61 + 10.5 = 71.5 kg.', 'M')
add(QA, AV, 'The average age of 32 students is 13 years. When the class teacher is included, the average becomes 14 years. How old is the teacher?', '46 years',
    ['45 years', '47 years', '42 years'], 'New total = 33 × 14 = 462; old total = 416. Teacher = 46 years.', 'M')
add(QA, AV, 'The average of 17 numbers is 60. The average of the first 9 is 57 and of the last 9 is 64. What is the 9th number?', '69',
    ['63', '66', '72'], 'First 9 total 513, last 9 total 576, all 17 total 1,020. The 9th is counted twice: 513 + 576 − 1,020 = 69.', 'M')
add(QA, AV, 'In a class, 25 boys average 64 marks and 15 girls average 72 marks. What is the class average?', '67', ['68', '66', '67.5'],
    '(25 × 64 + 15 × 72) ÷ 40 = (1,600 + 1,080) ÷ 40 = 67.', 'M')
add(QA, AV, 'A batter scores 104 runs in her 21st innings and raises her average by 3. What is her average after the 21st innings?', '44', ['41', '47', '43'],
    'Let the old average be a: 20a + 104 = 21(a + 3), so a = 41 and the new average is 44.', 'H')
add(QA, AV, 'The ratio of the present ages of P and Q is 4 : 7. Eight years ago it was 2 : 5. What is P\'s present age?', '16 years',
    ['12 years', '20 years', '24 years'], '(4k − 8)/(7k − 8) = 2/5 → 20k − 40 = 14k − 16 → k = 4. P = 16 years.', 'M')
add(QA, AV, 'A father is now four times as old as his son. In 16 years he will be twice as old as his son. How old is the son now?', '8 years',
    ['6 years', '10 years', '12 years'], 'Let the son be x: 4x + 16 = 2(x + 16) → x = 8 years.', 'M')
add(QA, AV, 'The sum of the ages of three siblings is 57 years. Their ages are in the ratio 4 : 6 : 9. How old is the eldest?', '27 years',
    ['24 years', '30 years', '18 years'], '19 parts = 57, so one part = 3; the eldest is 9 × 3 = 27 years.', 'E')

TW = 'Time and work'
add(QA, TW, 'A can tile a floor in 14 days and B in 21 days. In how many days can they tile it together?', '8.4', ['8', '9', '17.5'],
    '14 × 21 ÷ 35 = 8.4 days.', 'E', ' days')
add(QA, TW, '24 workers can lay a pipeline in 15 days. How many days will 20 workers take?', '18', ['12', '20', '16'],
    '24 × 15 = 360 worker-days; 360 ÷ 20 = 18 days.', 'E', ' days')
add(QA, TW, 'A and B together finish a job in 10 days; A alone takes 15 days. How long does B take alone?', '30', ['25', '20', '35'],
    '10 × 15 ÷ (15 − 10) = 30 days.', 'M', ' days')
add(QA, TW, 'A is 40% more efficient than B. If B takes 28 days to finish a job, how long will A take?', '20', ['16.8', '22', '24'],
    'A works 1.4 times as fast, so A takes 28 ÷ 1.4 = 20 days.', 'M', ' days')
add(QA, TW, 'A, B and C can do a job in 12, 20 and 30 days. They start together, and A leaves after 2 days. How many more days do B and C need to finish?', '8', ['7', '9', '10'],
    'Take 60 units: A 5, B 3, C 2 per day. In 2 days they do 20 units; 40 remain. B and C do 5 a day, so 40 ÷ 5 = 8 more days.', 'H', ' days')
add(QA, TW, '16 men working 9 hours a day complete a job in 12 days. How many days will 18 men working 8 hours a day take for the same job?', '12', ['10', '14', '13.5'],
    '16 × 9 × 12 = 18 × 8 × D → D = 1,728 ÷ 144 = 12 days.', 'M', ' days')
add(QA, TW, 'A and B earn ₹9,000 together for a job. A alone could do it in 9 days and B in 12 days. They work together. What is A\'s share?', '5,142.86',
    ['4,500', '3,857.14', '5,400'], 'Shares are in the ratio of rates, 1/9 : 1/12 = 4 : 3. A gets 9,000 × 4/7 ≈ ₹5,142.86.', 'M', '₹')
PC = 'Pipes and cisterns'
add(QA, PC, 'Pipe A fills a tank in 8 hours and pipe B in 12 hours. How long do both together take?', '4.8', ['5', '4', '10'],
    '8 × 12 ÷ 20 = 4.8 hours.', 'E', ' hours')
add(QA, PC, 'Two pipes fill a cistern in 10 and 15 hours; an outlet empties it in 12 hours. All three are opened. How long to fill it?', '12', ['10', '15', '8'],
    'Take 60 units: inlets 6 and 4, outlet −5. Net 5 an hour, so 60 ÷ 5 = 12 hours.', 'M', ' hours')
add(QA, PC, 'A tank normally fills in 9 hours, but a leak makes it take 12 hours. How long would the leak take to empty the full tank?', '36', ['30', '21', '27'],
    'Leak time = 9 × 12 ÷ (12 − 9) = 36 hours.', 'M', ' hours')

SY = 'Syllogism'
def syl(stm, c1, c2, ans, why, level='M'):
    opts = ['Only conclusion I follows', 'Only conclusion II follows', 'Both I and II follow', 'Neither I nor II follows', 'Either I or II follows']
    right = opts[ans]; wrong = [o for o in opts if o != right][:3] if ans != 4 else opts[:3]
    add(RE, SY, f'Statements: {stm}\nConclusions: I. {c1} II. {c2}', right, wrong, why, level)
syl('All kettles are pots. All pots are jars.', 'All kettles are jars.', 'Some jars are kettles.', 2, 'Kettles ⊂ pots ⊂ jars, so all kettles are jars, and so some jars are kettles.', 'E')
syl('Some lamps are bulbs. No bulb is a fan.', 'Some lamps are not fans.', 'Some fans are lamps.', 0, 'The lamps that are bulbs cannot be fans, so I follows. Fans and lamps need not overlap, so II does not follow.')
syl('All rivers are lakes. Some lakes are ponds.', 'Some rivers are ponds.', 'No pond is a river.', 4, 'Neither follows alone, but I and II are a complementary pair on the same terms (rivers, ponds), so either I or II follows.', 'M')
syl('No coin is a note. All notes are papers.', 'Some papers are not coins.', 'No coin is a paper.', 0, 'The papers that are notes cannot be coins, so I follows. Coins may still be papers that are not notes, so II does not follow.')
syl('Some apples are mangoes. Some mangoes are grapes.', 'Some apples are grapes.', 'No apple is a grape.', 4, 'Two particular statements give no definite link, but I and II together cover every case, so either I or II follows.', 'H')
syl('All stars are planets. No planet is a moon.', 'No star is a moon.', 'Some moons are stars.', 0, 'Stars are inside planets, and planets and moons are apart, so no star is a moon. II contradicts I.')
syl('Only a few desks are tables. All tables are boards.', 'Some desks are not tables.', 'All desks being boards is a possibility.', 2,
    '"Only a few desks are tables" means some desks are tables and some are not, so I follows. The desks that are not tables could still be boards, so II is possible.', 'H')
syl('All bottles are cups. No cup is a plate. Some plates are trays.', 'Some trays are not bottles.', 'No bottle is a plate.', 2,
    'Bottles are cups and cups are not plates, so no bottle is a plate (II). The trays that are plates cannot be bottles, so some trays are not bottles (I).', 'H')

BR = 'Blood relations'
add(RE, BR, 'Pointing to a boy, Meera says, "He is the son of my mother\'s only son." How is the boy related to Meera?', 'Nephew', ['Son', 'Brother', 'Cousin'],
    'Meera\'s mother\'s only son is Meera\'s brother. His son is Meera\'s nephew.', 'E')
add(RE, BR, 'X is the sister of Y. Y is the son of Z. W is the wife of Z. How is X related to W?', 'Daughter', ['Sister', 'Mother', 'Niece'],
    'Y is Z\'s son and W is Z\'s wife, so X and Y are W\'s children. X is female, so X is W\'s daughter.', 'E')
add(RE, BR, 'Introducing a woman, Kiran says, "Her husband is the only son of my grandfather." How is the woman related to Kiran?', 'Mother',
    ['Aunt', 'Sister', 'Grandmother'], 'The only son of Kiran\'s grandfather is Kiran\'s father (assuming the paternal side). His wife is Kiran\'s mother.', 'M')
add(RE, BR, 'If A % B means A is the son of B, A & B means A is the wife of B, and A ^ B means A is the brother of B, what does P ^ Q % R & S mean?', 'P is the son of S',
    ['P is the brother of S', 'S is the son of P', 'P is the nephew of S'], 'P is Q\'s brother; Q is R\'s son; R is S\'s wife. So P and Q are children of R and S: P is S\'s son.', 'M')
add(RE, BR, 'D is the brother of E. F is the father of D. G is the sister of F. How is E related to G?', 'Nephew or niece', ['Son', 'Cousin', 'Brother'],
    'E is a child of F, and G is F\'s sister, so E is G\'s nephew or niece; E\'s gender is not given.', 'M')
add(RE, BR, 'In a family of six (U, V, W, X, Y, Z) with three generations and two married couples, Z is the only grandchild. Y is Z\'s mother. U is Y\'s father-in-law and has one son, X. W is U\'s wife. How is W related to Z?', 'Paternal grandmother',
    ['Maternal grandmother', 'Mother', 'Aunt'], 'Y is U\'s daughter-in-law, so Y\'s husband is U\'s only son X, who is Z\'s father. U and W are Z\'s paternal grandparents.', 'H')

CC = 'Clock and calendar'
add(RE, CC, 'What is the angle between the hour and minute hands at 8:40?', '20°', ['10°', '30°', '40°'], '|30 × 8 − 5.5 × 40| = |240 − 220| = 20°.', 'E')
add(RE, CC, 'What is the smaller angle between the clock hands at 10:15?', '142.5°', ['137.5°', '150°', '127.5°'],
    '|30 × 10 − 5.5 × 15| = |300 − 82.5| = 217.5°; the smaller angle is 360° − 217.5° = 142.5°.', 'M')
add(RE, CC, 'At what time between 2 and 3 o\'clock are the hands of a clock at right angles?', '2:27 3/11', ['2:25', '2:30', '2:21 9/11'],
    'Minutes past H for θ° apart = 2(30H ± θ) ÷ 11. With H = 2 and θ = 90: 2(60 + 90) ÷ 11 = 300/11 = 27 3/11 minutes (the minus case is negative).', 'H')
add(RE, CC, 'Was the year 2100 (or will it be) a leap year?', 'No, because a century year must be divisible by 400', ['Yes, because it is divisible by 4', 'Yes, every century year is a leap year', 'No, because it is divisible by 100 and 4'],
    'Century years are leap years only if divisible by 400: 2000 was, 2100 will not be.', 'E')
add(RE, CC, 'If 4 January 2027 is a Monday, what day of the week is 4 March 2027?', 'Thursday', ['Wednesday', 'Friday', 'Tuesday'],
    'January has 31 days and February 2027 has 28, so 4 March is 59 days later: 8 weeks + 3 days. Monday + 3 = Thursday.', 'M')
add(RE, CC, 'How many odd days are there in 300 years?', '1', ['3', '5', '0'], '100 years give 5 odd days, so 300 years give 15, which is 2 weeks + 1 day: 1 odd day.', 'M')
add(RE, CC, 'A clock gains 4 minutes every hour. It is set right at 9 a.m. What time does it show at 3 p.m. the same day?', '3:24 p.m.',
    ['3:04 p.m.', '3:20 p.m.', '3:30 p.m.'], 'In 6 hours it gains 6 × 4 = 24 minutes.', 'E')
add(RE, CC, 'A clock shows 4:50. What time does its image in a vertical mirror show?', '7:10', ['8:10', '7:50', '6:10'],
    'Mirror time = 11:60 − 4:50 = 7:10.', 'E')

if __name__ == '__main__':
    print(json.dumps(Q, ensure_ascii=False, indent=1))
