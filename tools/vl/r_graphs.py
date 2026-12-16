from fractions import Fraction as F
from _kit import sc, q, summary
TOPIC = 'Interpretation of Graphs'; PART = 1; SUBJ = 'General Intelligence and Reasoning'
TITLE = 'Interpretation of Graphs and Tables'
LEAD = 'Reading bar graphs, tables and pie charts: totals, averages, percentage change and ratios, with quick approximation.'
Y = [('2021', 40), ('2022', 50), ('2023', 45), ('2024', 60), ('2025', 75)]
BARS = ''.join(f'<div class="vbar" data-k="{{k}}"><span>{y}: {v} lakh</span><b style="--w:{v}%"></b></div>' for y, v in Y)
SCENES = [
 sc('Read the graph first',
    ('Before any question, read the title, the units and the scale.', 'Title · units · scale'),
    ('This graph shows passengers at a station, in lakhs, from 2021 to 2025.', BARS)),
 sc('Totals and averages',
    ('Total passengers over five years: 40 plus 50 plus 45 plus 60 plus 75, which is 270 lakh.', 'Total = <b>270 lakh</b>'),
    ('The average per year is 270 divided by 5, which is 54 lakh.', 'Average = 270 ÷ 5 = <b>54 lakh</b>')),
 sc('Percentage change',
    ('From 2024 to 2025, passengers rose from 60 to 75 lakh.', '60 → 75'),
    ('The increase is 15, divided by the old value 60, times 100.', '15 ÷ 60 × 100'),
    ('That is 25 percent.', '= <b>25%</b>')),
 q('In which year did passengers fall compared with the year before?', ['2022', '2023', '2024', '2025'], 1, 'From 2022 (50) to 2023 (45) the number fell.'),
 q('What is the ratio of passengers in 2021 to those in 2025?', ['4 : 5', '8 : 15', '2 : 3', '5 : 8'], 1, '40 : 75 = 8 : 15.'),
 sc('Pie charts',
    ('A pie chart shows parts of a whole. The full circle is 360 degrees, or 100 percent.', '360° = 100%'),
    ('A slice of 72 degrees is 72 over 360, which is 20 percent.', '72° = 20%'),
    ('If the total budget is 5,000 rupees, that slice is 1,000 rupees.', '20% of 5,000 = <b>₹1,000</b>')),
 q('In a pie chart of a family\'s ₹40,000 monthly spending, food takes 54°. How much is spent on food?', ['₹5,400', '₹6,000', '₹7,200', '₹4,500'], 1, '54/360 = 15%. 15% of 40,000 = ₹6,000.'),
 summary(('Read the title, units and scale first.', 'Units first'),
         ('Percentage change is change over the old value.', 'Change ÷ old'),
         ('In a pie chart, 360 degrees is 100 percent.', '360° = 100%')),
]
v = [x for _, x in Y]
assert sum(v) == 270 and F(sum(v), 5) == 54 and F(15, 60)*100 == 25 and [Y[i][0] for i in range(1, 5) if v[i] < v[i-1]] == ['2023'] and F(40, 75) == F(8, 15)
assert F(72, 360) == F(1, 5) and 5000*F(1, 5) == 1000 and 40000*F(54, 360) == 6000
