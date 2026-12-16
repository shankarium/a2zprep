from fractions import Fraction as F
from _kit import sc, q, table, summary
TOPIC = 'Mensuration'; PART = 1; SUBJ = 'Mathematics'
TITLE = 'Mensuration (part 1): Flat Shapes'
LEAD = 'Area and perimeter of rectangles, squares, triangles (including Heron\'s formula), circles and sectors, and how area changes when sides change.'
PI = F(22, 7)
SCENES = [
 sc('Rectangle and square',
    ('A rectangle\'s area is length times breadth. Its perimeter is 2 times length plus breadth.', 'Area = l × b · Perimeter = 2(l + b)'),
    ('Its diagonal is the square root of length squared plus breadth squared. For 24 by 10, that is 26.', 'Diagonal = √(l² + b²) → √(576 + 100) = <b>26</b>'),
    ('A square of side a has area a squared and diagonal a times root 2.', 'Square: a² · diagonal a√2')),
 q('The diagonal of a square is 10√2 cm. What is its area?', ['200 cm²', '100 cm²', '50 cm²', '141 cm²'], 1, 'Diagonal = a√2, so a = 10 cm and area = 100 cm².'),
 sc('Triangles',
    ('The area of a triangle is half of base times height.', 'Area = ½ × base × height'),
    ('An equilateral triangle of side a has area root 3 over 4, times a squared.', 'Equilateral: (√3/4) a²'),
    ('When you know all three sides, use Heron\'s formula. Take s as half the perimeter.', 'Heron: √(s(s − a)(s − b)(s − c)), s = (a + b + c)/2'),
    ('For sides 7, 15 and 20, s is 21. The area is root of 21 times 14 times 6 times 1, which is 42.', '7, 15, 20: s = 21 → √1764 = <b>42</b>')),
 sc('Circles',
    ('A circle\'s circumference is 2 pi r, and its area is pi r squared. Take pi as 22 over 7.', 'C = 2πr · A = πr² · π = 22/7'),
    ('For radius 7 centimetres, the circumference is 44 and the area is 154 square centimetres.', 'r = 7: C = <b>44 cm</b>, A = <b>154 cm²</b>'),
    ('A sector with angle theta has area theta over 360, times pi r squared.', 'Sector = (θ/360) × πr²')),
 q('The circumference of a circle is 88 cm. What is its area?', ['308 cm²', '616 cm²', '1,232 cm²', '154 cm²'], 1, '2πr = 88 gives r = 14. Area = 22/7 × 14 × 14 = 616 cm².'),
 sc('When sides change',
    ('If both sides of a rectangle grow by 10%, the area grows by more than 20%.', 'Each side +10%'),
    ('Area multiplies by 1.1 times 1.1, which is 1.21. That is a 21% increase.', '1.1 × 1.1 = 1.21 → <b>+21%</b>'),
    ('If the radius of a circle doubles, the area becomes 4 times.', 'Radius × 2 → area × 4')),
 q('A sector of a circle of radius 21 cm has an angle of 60°. What is its area?', ['462 cm²', '231 cm²', '115.5 cm²', '693 cm²'], 1, '60/360 × 22/7 × 21 × 21 = 1/6 × 1,386 = 231 cm².'),
 q('The length of a rectangle is increased by 20% and its breadth is decreased by 20%. What happens to the area?', ['No change', '4% decrease', '4% increase', '2% decrease'], 1, '1.2 × 0.8 = 0.96, a 4% decrease.'),
 summary(('Rectangle: l times b. Square diagonal: a root 2.', 'l × b · a√2'),
         ('Triangle: half base times height, or Heron\'s formula.', '½bh · Heron'),
         ('Circle: 2 pi r and pi r squared. Area changes multiply.', '2πr, πr² · changes multiply')),
]
assert (24**2 + 10**2) == 26**2 and F(1, 2)*21*14*6*1 and 21*14*6*1 == 42**2 and 2*PI*7 == 44 and PI*49 == 154
assert 88/(2*PI) == 14 and PI*14*14 == 616 and F(60, 360)*PI*21*21 == 231 and F(11, 10)**2 == F(121, 100) and F(12, 10)*F(8, 10) == F(96, 100)
