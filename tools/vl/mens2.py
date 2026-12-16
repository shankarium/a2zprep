from fractions import Fraction as F
from _kit import sc, q, table, summary
TOPIC = 'Mensuration'; PART = 2; SUBJ = 'Mathematics'
TITLE = 'Mensuration (part 2): Solid Shapes'
LEAD = 'Volume and surface area of the cube, cuboid, cylinder, cone, sphere and hemisphere, with melting and recasting problems.'
PI = F(22, 7)
SCENES = [
 sc('Cube and cuboid',
    ('A cube of side a has volume a cubed and total surface area 6 a squared.', 'Cube: V = a³ · TSA = 6a²'),
    ('A cuboid has volume l times b times h, and surface area 2 times l b plus b h plus h l.', 'Cuboid: V = lbh · TSA = 2(lb + bh + hl)'),
    ('Its longest diagonal is root of l squared plus b squared plus h squared. For 12 by 4 by 3, that is 13.', 'Diagonal = √(l² + b² + h²) → √169 = <b>13</b>')),
 q('The total surface area of a cube is 150 cm². What is its volume?', ['150 cm³', '125 cm³', '216 cm³', '25 cm³'], 1, '6a² = 150 gives a = 5, so volume = 125 cm³.'),
 sc('Cylinder',
    ('A cylinder\'s volume is pi r squared h.', 'V = πr²h'),
    ('Its curved surface area is 2 pi r h, and total surface area adds two circles: 2 pi r times r plus h.', 'CSA = 2πrh · TSA = 2πr(r + h)'),
    ('For radius 7 and height 10, the volume is 1,540 cubic centimetres and the curved area is 440.', 'r = 7, h = 10: V = <b>1,540</b> · CSA = <b>440</b>')),
 sc('Cone',
    ('A cone holds one third of a cylinder with the same base and height.', 'V = ⅓ πr²h'),
    ('The slant height l is the square root of r squared plus h squared.', 'l = √(r² + h²)'),
    ('For radius 6 and height 8, the slant height is 10. Its curved area is pi r l, which is 60 pi.', 'r = 6, h = 8 → l = 10 · CSA = πrl = 60π')),
 sc('Sphere and hemisphere',
    ('A sphere has volume 4 thirds pi r cubed and surface area 4 pi r squared.', 'Sphere: V = (4/3)πr³ · SA = 4πr²'),
    ('A hemisphere has half the volume. Its total surface area is 3 pi r squared, counting the flat top.', 'Hemisphere: V = (2/3)πr³ · TSA = 3πr²'),
    ('A sphere of radius 21 centimetres has volume 38,808 cubic centimetres.', 'r = 21: V = <b>38,808 cm³</b>')),
 q('A cylinder has radius 14 cm and height 20 cm. What is its volume?', ['6,160 cm³', '12,320 cm³', '8,800 cm³', '1,760 cm³'], 1, '22/7 × 14 × 14 × 20 = 12,320 cm³.'),
 sc('Melting and recasting',
    ('When a solid is melted and made into new shapes, the volume stays the same.', 'Volume before = volume after'),
    ('How many cubes of side 2 can be made from a cube of side 6?', 'Side 6 → cubes of side 2'),
    ('216 divided by 8 is 27 small cubes.', '6³ ÷ 2³ = 216 ÷ 8 = <b>27</b>')),
 q('A sphere of radius 3 cm is melted into a cylinder of radius 2 cm. What is the height of the cylinder?', ['6 cm', '9 cm', '12 cm', '4.5 cm'], 1, '(4/3)π × 27 = π × 4 × h. So 36 = 4h and h = 9 cm.'),
 summary(('Cube a cubed, cuboid l b h, cylinder pi r squared h.', 'a³ · lbh · πr²h'),
         ('A cone is one third of a cylinder. Sphere: 4 thirds pi r cubed.', 'Cone ⅓πr²h · sphere (4/3)πr³'),
         ('When melting and recasting, volume stays the same.', 'Melt → volume constant')),
]
assert 12*12 + 4*4 + 3*3 == 169 and F(150, 6) == 25 and 5**3 == 125 and PI*49*10 == 1540 and 2*PI*7*10 == 440
assert 6*6 + 8*8 == 100 and F(4, 3)*PI*21**3 == 38808 and PI*14*14*20 == 12320 and 6**3 // 2**3 == 27 and F(4, 3)*27 / 4 == 9
