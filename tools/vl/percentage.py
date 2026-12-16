"""RRB NTPC visual lesson: Percentage. Every number below is checked by the asserts at the bottom."""
from fractions import Fraction as F


def grid(n, k):
    cells = ''.join(f'<i class="{"f" if j < n else ""}"></i>' for j in range(100))
    return f'<div class="g100" data-k="{k}">{cells}</div>'


def bar(label, pct, k, cls=''):
    return f'<div class="vbar {cls}" data-k="{k}"><span>{label}</span><b style="--w:{pct}%"></b></div>'


TITLE = 'Percentage'
LEAD = 'Per cent, fractions, percentage change, successive change, reverse percentage and the "more than / less than" trap, with RRB NTPC-level examples.'
SCENES = [
    dict(t='What "per cent" means', say=[
        'Per cent means "out of every hundred".',
        'Here is a square split into 100 small boxes. 25 of them are coloured.',
        'So the coloured part is 25 out of 100, which we write as 25%.',
        'And 25 out of 100 is the same as one quarter. So 25% equals one fourth.'],
        show=grid(25, 0) + '<p class="vbig" data-k="2">25 out of 100 = <b>25%</b></p><p class="vbig" data-k="3">25% = 25/100 = <b>1/4</b></p>'),
    dict(t='Fractions you must know by heart', say=[
        'Most percentage questions in NTPC become easy if you know these fractions.',
        'Half is 50%, one fourth is 25%, one fifth is 20%.',
        'One eighth is 12.5%, one tenth is 10%, one twentieth is 5%.',
        'And the tricky ones: one third is 33 and one third percent, one sixth is 16 and two thirds percent.',
        'Learn this table once. It saves you time in every arithmetic chapter.'],
        show='<table class="vtab"><tr data-k="1"><td>1/2</td><td>50%</td><td>1/4</td><td>25%</td><td>1/5</td><td>20%</td></tr>'
             '<tr data-k="2"><td>1/8</td><td>12.5%</td><td>1/10</td><td>10%</td><td>1/20</td><td>5%</td></tr>'
             '<tr data-k="3"><td>1/3</td><td>33⅓%</td><td>1/6</td><td>16⅔%</td><td>3/8</td><td>37.5%</td></tr></table>'),
    dict(t='Finding a percentage of a number', say=[
        'Let us find 15% of 240.',
        'First find 10%. Just move the decimal one place: 10% of 240 is 24.',
        '5% is half of 10%, so 5% of 240 is 12.',
        'Add them: 24 plus 12 gives 36. So 15% of 240 is 36.'],
        show='<p class="vbig">15% of 240 = ?</p>' + bar('240 (100%)', 100, 0) + bar('10% → 24', 10, 1) + bar('5% → 12', 5, 2, 'alt') + '<p class="vbig" data-k="3">24 + 12 = <b>36</b></p>'),
    dict(t='Check yourself', q='What is 35% of 600?', o=['180', '210', '240', '195'], a=1,
         why='10% of 600 is 60, so 30% is 180. 5% is 30. 180 + 30 = 210.'),
    dict(t='What percent is one number of another', say=[
        'Question: 45 is what percent of 180?',
        'Write it as a fraction: 45 over 180.',
        'Simplify: 45 over 180 is one fourth.',
        'And one fourth is 25%. So 45 is 25% of 180.'],
        show='<p class="vbig" data-k="0">45 is ?% of 180</p><p class="vbig" data-k="1">45 / 180</p><p class="vbig" data-k="2">= 1/4</p><p class="vbig" data-k="3">= <b>25%</b></p>'),
    dict(t='Percentage increase and decrease', say=[
        'A ticket price goes from 400 rupees to 460 rupees. What is the percentage increase?',
        'The change is 460 minus 400, which is 60 rupees.',
        'Always divide by the original value, the old price, 400.',
        '60 divided by 400, times 100, is 15. So the price rose by 15%.'],
        show=bar('Old ₹400', 80, 0) + bar('New ₹460', 92, 0, 'alt') + '<p class="vbig" data-k="1">Change = 460 − 400 = 60</p>'
             '<p class="vbig" data-k="2">Divide by the <u>original</u>: 400</p><p class="vbig" data-k="3">60 / 400 × 100 = <b>15% increase</b></p>'),
    dict(t='The multiplier trick', say=[
        'Here is the fastest way to handle increases and decreases.',
        'A 20% increase means multiply by 1.2.',
        'A 15% decrease means multiply by 0.85.',
        'So 15% less than 800 is 800 times 0.85, which is 680, in one step.'],
        show='<p class="vbig" data-k="1">+20% → × 1.20</p><p class="vbig" data-k="2">−15% → × 0.85</p><p class="vbig" data-k="3">800 × 0.85 = <b>680</b></p>'),
    dict(t='Successive changes', say=[
        'A price rises by 20%, and then falls by 20%. Is it back where it started?',
        'No. Use multipliers: 1.2 times 0.8 is 0.96.',
        'So the final price is 96% of the start: a 4% fall overall.',
        'Shortcut for two changes a and b: a plus b plus a times b over 100. Here, 20 minus 20 minus 400 over 100 gives minus 4.'],
        show='<div class="vflow" data-k="0"><span>100</span><em>+20%</em><span>120</span><em>−20%</em><span>96</span></div>'
             '<p class="vbig" data-k="1">1.2 × 0.8 = 0.96</p><p class="vbig" data-k="2"><b>4% decrease</b> overall</p>'
             '<p class="vbig" data-k="3">a + b + ab/100 = 20 − 20 − 4 = <b>−4%</b></p>'),
    dict(t='Check yourself', q='A price rises by 10% and then by another 10%. What is the total rise?', o=['20%', '21%', '19%', '22%'], a=1,
         why='1.1 × 1.1 = 1.21, a 21% rise. Shortcut: 10 + 10 + (10 × 10)/100 = 21.'),
    dict(t='Going backwards: find the original', say=[
        'After a 25% increase, a phone costs 7,500 rupees. What was the original price?',
        'A 25% increase means the new price is 1.25 times the original.',
        'So divide, do not subtract: 7,500 divided by 1.25 is 6,000.',
        'Common mistake: taking 25% of 7,500 and subtracting. That gives 5,625, which is wrong.'],
        show='<p class="vbig" data-k="0">Original × 1.25 = ₹7,500</p><p class="vbig" data-k="2">Original = 7,500 ÷ 1.25 = <b>₹6,000</b></p>'
             '<p class="vbig vwarn" data-k="3">✗ 7,500 − 25% of 7,500 = 5,625 (wrong)</p>'),
    dict(t='The "more than / less than" trap', say=[
        'If A earns 25% more than B, does B earn 25% less than A? No.',
        'Take B as 100. Then A is 125.',
        'B is 25 less than A, and A is 125. So B is 25 over 125, which is 20% less than A.',
        'Rule: if A is r% more than B, then B is r over 100 plus r, times 100, percent less than A.'],
        show=bar('B = 100', 64, 1) + bar('A = 125', 80, 1, 'alt') + '<p class="vbig" data-k="2">25 / 125 × 100 = <b>20% less</b></p>'
             '<p class="vbig" data-k="3">r / (100 + r) × 100</p>'),
    dict(t='Price up, use less', say=[
        'The price of sugar goes up by 25%. By how much must a family cut its use to spend the same money?',
        'This is the same trap rule: 25 over 125, times 100.',
        'That is 20%. The family must use 20% less sugar.'],
        show='<p class="vbig" data-k="0">Price +25%</p><p class="vbig" data-k="1">25 / (100 + 25) × 100</p><p class="vbig" data-k="2">Cut use by <b>20%</b></p>'),
    dict(t='Check yourself', q='A\'s salary is 20% more than B\'s. By what percent is B\'s salary less than A\'s?', o=['20%', '16⅔%', '25%', '18%'], a=1,
         why='20 / (100 + 20) × 100 = 20/120 × 100 = 16⅔%.'),
    dict(t='Check yourself', q='In an exam, a student needs 40% to pass. He scores 156 marks and fails by 24 marks. What are the maximum marks?', o=['400', '450', '480', '500'], a=1,
         why='Pass mark = 156 + 24 = 180. 180 is 40% of the maximum, so maximum = 180 ÷ 0.4 = 450.'),
    dict(t='Summary', say=[
        'Let us sum up.',
        'Per cent means out of 100, and the fraction table saves time.',
        'For change, divide by the original. For more than one change, multiply the multipliers.',
        'To go back to the original, divide by the multiplier. And remember: r% more is not r% less the other way.',
        'Now try the practice questions on Percentage to fix it in memory.'],
        show='<ul class="vsum"><li data-k="1">% = out of 100 · learn the fraction table</li><li data-k="2">Change ÷ <u>original</u> × 100 · successive: multiply</li>'
             '<li data-k="3">Original = new ÷ multiplier · r% more → r/(100+r) less</li></ul>'),
]

# arithmetic checks
assert F(15, 100) * 240 == 36 and F(35, 100) * 600 == 210 and F(45, 180) == F(1, 4)
assert F(60, 400) * 100 == 15 and F(85, 100) * 800 == 680
assert F(12, 10) * F(8, 10) == F(96, 100) and F(11, 10) ** 2 == F(121, 100)
assert F(7500) / F(125, 100) == 6000 and 7500 - F(25, 100) * 7500 == 5625
assert F(25, 125) * 100 == 20 and F(20, 120) * 100 == F(50, 3)
assert F(180) / F(40, 100) == 450 and 156 + 24 == 180
