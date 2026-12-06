"""Generated kids game pages: one per class and subject. build.py turns each into /kids/<slug>/index.html from shell.html."""

M = 'Maths'; S = 'Science'
BOOK = {1: 'Joyful Mathematics (Class 1)', 2: 'Joyful Mathematics (Class 2)', 3: 'Maths Mela (Class 3)', 4: 'Maths Mela (Class 4)', 5: 'Maths Mela (Class 5)'}

PAGES = [
 dict(slug='class-2-maths', js='c2m', cls=2, sub=M,
      covers='Tens and ones to 99, bigger and smaller, adding and taking away with carry and borrow, skip counting, equal groups and sharing, solid and flat shapes, lines, measuring, days, months, seasons, the clock and money with change.'),
 dict(slug='class-3-maths', js='c3m', cls=3, sub=M,
      covers='Numbers to 999 with hundreds, tens and ones, 3-digit adding and subtracting, times tables 2 to 10, fair sharing and division, halves and quarters, metres, kilograms and litres, time to 5 minutes, money and number patterns.'),
 dict(slug='class-4-maths', js='c4m', cls=4, sub=M,
      covers='Thousands and rounding, 4-digit sums, multiplying by 10, 100 and 2-digit numbers, division with remainders, fractions and equal fractions, mm, cm, m and km, grams and millilitres, clocks, 24-hour time and calendars, symmetry and bar graphs.'),
 dict(slug='class-5-maths', js='c5m', cls=5, sub=M,
      covers='Lakhs and rounding, big sums, 3-digit × 2-digit, division, simplest form, adding and comparing fractions, angles as turns, km, kg and litres, area and perimeter, multiples and factors, seconds and minutes, and reading charts.'),
 dict(slug='class-1-science', js='c1s', cls=1, sub=S,
      covers='My body and five senses, keeping clean, animals and their homes and food, plant parts and what plants need, food and water, day and night, weather and the sky. NCERT has no separate Class 1 science book, so these follow the Foundational Stage "world around us" goals.'),
 dict(slug='class-2-science', js='c2s', cls=2, sub=S,
      covers='Healthy habits, inside my body and safety, baby animals, how animals move and help us, parts of plants we eat and uses of plants, water, solids, liquids and gases, air, seasons, shadows, Earth and moon.'),
 dict(slug='class-3-science', js='c3s', cls=3, sub=S,
      covers='The science chapters of NCERT Our Wondrous World (Class 3): Getting to Know Plants, Plants and Animals Live Together, Water: A Precious Gift, Food We Eat, Staying Healthy and Happy, This World of Things, Making Things and Taking Charge of Waste.'),
 dict(slug='class-4-science', js='c4s', cls=4, sub=S,
      covers='The science chapters of NCERT Our Wondrous World (Class 4): Nature Trail, Growing up with Nature, Food for Health, Happy and Healthy Living, How Things Work and Our Sky.'),
 dict(slug='class-5-science', js='c5s', cls=5, sub=S,
      covers='The science chapters of NCERT Our Wondrous World (Class 5): life around us, Journey of a River and the water cycle, health and our body, Clothes: How Things are Made, Rhythms of Nature and Earth: Our Shared Home.'),
]

for p in PAGES:
    c, s = p['cls'], p['sub']
    p['h1'] = f"{s} Play"
    p['subline'] = f"Grade {c} / Class {c} · " + (f"based on NCERT {BOOK[c]}" if s == M else ("based on NCERT Our Wondrous World" if c >= 3 else "the world around me"))
    p['title'] = f"{s} Play Class {c}: Free NCERT {s} Games for Grade {c} | A2Z Prep Kids"
    p['desc'] = (f"Free Class {c} {s.lower()} games with Pip the chick, matched to the NCERT syllabus. "
                 f"Levels adjust to your child, with stars, stickers and a parents' progress table. No sign-up.")
    p['hello'] = f"Hi! I'm Pip. Let's play Class {c} {s.lower()}!"
