"""Kerala SCERT Class 10 science lessons (new textbooks): Physics, Chemistry, Biology. Original explanations by A2Z Prep."""
from schoollib import *


def circ(cx, cy, r, c="currentColor"):
    return f"<circle cx=\"{cx}\" cy=\"{cy}\" r=\"{r}\" fill=\"none\" stroke=\"{c}\" stroke-width=\"2\"/>"

WAVE = fig(340, 150, f'''<path d="M10 70H330" stroke="currentColor" stroke-dasharray="3 4"/>
<path d="{'M10 70 ' + ' '.join(f'L{10 + i * 2} {70 - 40 * math.sin(i * 2 * math.pi / 80):.1f}' for i in range(161))}" fill="none" stroke="{BL}" stroke-width="3"/>
<path d="M30 20H110" stroke="{OR}" stroke-width="2"/><path d="M30 14v12M110 14v12" stroke="{OR}" stroke-width="2"/><text x="56" y="14" fill="{OR}" font-weight="700">λ</text>
<path d="M190 70V30" stroke="{GR}" stroke-width="2"/><text x="196" y="54" fill="{GR}" font-weight="700">amplitude</text>
<g font-size="12"><text x="10" y="140">crest at the top, trough at the bottom: one wavelength λ from crest to crest</text></g>''',
           'A transverse wave showing wavelength and amplitude', 'One wavelength (λ) is the distance between two neighbouring crests. Amplitude is the largest displacement from the middle.')
LENS = fig(360, 190, f'''<path d="M10 95H350" stroke="currentColor" stroke-dasharray="3 4"/><path d="M180 25Q198 95 180 165Q162 95 180 25Z" fill="{BL}" fill-opacity=".15" stroke="{BL}" stroke-width="2"/>
<path d="M70 95V45" stroke="{GR}" stroke-width="3"/><path d="M64 51l6-8 6 8" fill="{GR}"/><path d="M70 45H180L300 155" stroke="{OR}" stroke-width="2" fill="none"/><path d="M70 45L300 155" stroke="{PK}" stroke-width="2"/>
<path d="M290 95V155" stroke="{PU}" stroke-width="3"/><path d="M284 149l6 8 6-8" fill="{PU}"/>
<g font-size="12" font-weight="700"><circle cx="240" cy="95" r="3"/><text x="234" y="112">F</text><circle cx="120" cy="95" r="3"/><text x="114" y="112">F</text><text x="40" y="40" fill="{GR}">object</text><text x="300" y="176" fill="{PU}">real, inverted image</text></g>''',
           'Ray diagram for a convex lens forming a real inverted image', 'A ray parallel to the axis bends through the focus F; a ray through the centre goes straight. Where they meet is the image.')
LEVER = fig(360, 150, f'''<path d="M20 80H340" stroke="{BL}" stroke-width="6"/><path d="M130 84l-14 26h28Z" fill="{OR}"/><text x="108" y="128" font-weight="700" fill="{OR}">fulcrum</text>
<rect x="20" y="40" width="40" height="38" fill="{PK}" fill-opacity=".3" stroke="{PK}"/><text x="18" y="32" fill="{PK}" font-weight="700">load</text><path d="M320 30V74" stroke="{GR}" stroke-width="3"/><path d="M314 68l6 8 6-8" fill="{GR}"/><text x="292" y="24" fill="{GR}" font-weight="700">effort</text>
<path d="M40 100H128" stroke="{PK}" stroke-width="2"/><text x="56" y="96" fill="{PK}" font-size="12">load arm</text><path d="M132 100H320" stroke="{GR}" stroke-width="2"/><text x="200" y="96" fill="{GR}" font-size="12">effort arm</text>
<text x="20" y="144" font-size="12">Load × load arm = Effort × effort arm: a long effort arm makes a small effort lift a big load.</text>''',
            'A first class lever with fulcrum between load and effort', 'First class lever: the fulcrum is between the load and the effort, as in a see-saw or a crowbar.')
PULLEY = fig(340, 190, f'''<path d="M20 10H320" stroke="currentColor" stroke-width="4"/>
{circ(80, 40, 18, BL)}<path d="M80 10V22" stroke="currentColor" stroke-width="2"/><path d="M62 40V150M98 40V110" stroke="{OR}" stroke-width="2"/><rect x="48" y="150" width="28" height="26" fill="{PK}" fill-opacity=".3" stroke="{PK}"/><path d="M98 110l-6-8h12Z" fill="{GR}"/>
<text x="30" y="188" font-size="12" font-weight="700">Fixed: MA = 1</text>
{circ(240, 110, 18, BL)}<path d="M222 10V110M258 10V60" stroke="{OR}" stroke-width="2"/><path d="M240 128V146" stroke="currentColor" stroke-width="2"/><rect x="226" y="146" width="28" height="26" fill="{PK}" fill-opacity=".3" stroke="{PK}"/><path d="M258 60l-6 8h12Z" fill="{GR}"/>
<text x="190" y="188" font-size="12" font-weight="700">Movable: MA = 2</text>''',
             'A fixed pulley and a movable pulley', 'A fixed pulley only changes the direction of the force. A movable pulley is held by two strands, so the effort is about half the load.')
PRISM = fig(340, 170, f'''<path d="M110 20L40 150H180Z" fill="{BL}" fill-opacity=".1" stroke="{BL}" stroke-width="2"/><path d="M0 100L80 80" stroke="currentColor" stroke-width="3"/>
<path d="M80 80L140 88" stroke="currentColor" stroke-width="2"/>''' + ''.join(f'<path d="M140 88L330 {70 + i * 13}" stroke="{c}" stroke-width="3"/>' for i, c in enumerate(['#e03131', '#f08c00', '#fab005', '#2b9348', '#3b6fe0', '#4c3fb0', '#7048e8']))
            + '<g font-size="11" font-weight="700"><text x="300" y="64" fill="#e03131">red (bends least)</text><text x="280" y="168" fill="#7048e8">violet (bends most)</text><text x="0" y="92">white light</text></g>',
            'White light split into colours by a glass prism', 'Dispersion: each colour bends by a different amount in glass, so white light spreads into VIBGYOR. Violet bends the most, red the least.')
DNA = fig(340, 150, ''.join(f'<path d="M{20 + i * 30} {75 - 45 * math.sin(i / 1.6):.1f}V{75 + 45 * math.sin(i / 1.6):.1f}" stroke="{[BL, OR, GR, PK][i % 4]}" stroke-width="3"/>' for i in range(11))
          + f'<path d="{"M20 75 " + " ".join(f"L{20 + i * 3} {75 - 45 * math.sin(i / 16):.1f}" for i in range(101))}" fill="none" stroke="currentColor" stroke-width="2"/><path d="{"M20 75 " + " ".join(f"L{20 + i * 3} {75 + 45 * math.sin(i / 16):.1f}" for i in range(101))}" fill="none" stroke="currentColor" stroke-width="2"/>'
          + '<text x="10" y="146" font-size="12">Two sugar–phosphate strands; the rungs are base pairs A–T and G–C.</text>',
          'A DNA double helix with base pairs as rungs', 'DNA is a twisted ladder: the sides are sugar and phosphate, and the rungs are pairs of bases.')
GALV = fig(360, 170, f'''<rect x="30" y="70" width="110" height="80" rx="6" fill="{BL}" fill-opacity=".1" stroke="{BL}" stroke-width="2"/><rect x="220" y="70" width="110" height="80" rx="6" fill="{OR}" fill-opacity=".1" stroke="{OR}" stroke-width="2"/>
<rect x="70" y="40" width="14" height="90" fill="#888"/><rect x="270" y="40" width="14" height="90" fill="#b87333"/><path d="M110 70V50H250V70" fill="none" stroke="{PU}" stroke-width="6"/><text x="150" y="44" font-size="11" font-weight="700" fill="{PU}">salt bridge</text>
<path d="M77 40V20H277V40" fill="none" stroke="currentColor" stroke-width="2"/><path d="M160 14l12 6-12 6" fill="currentColor"/><text x="130" y="12" font-size="11">electrons flow →</text>
<g font-size="11" font-weight="700"><text x="34" y="166">Zn: anode (oxidation)</text><text x="214" y="166">Cu: cathode (reduction)</text></g>''',
           'Daniell cell: zinc and copper half cells joined by a salt bridge', 'In a Daniell cell zinc (more reactive) gives up electrons; they flow through the wire to copper, where Cu²⁺ ions gain them.')

PHYSICS = [
 ('sound-waves', 1, 'Sound Waves', 'Oscillations, the simple pendulum, resonance, and how sound travels as a wave.', lesson(
  'Sound is energy carried by vibrations passing from particle to particle, and every sound starts with something oscillating.',
  [p('<b>Oscillation.</b> A swing, a pendulum or a guitar string moves back and forth about a rest position. One complete back-and-forth is one oscillation; the time it takes is the <b>period</b> T, and the number per second is the <b>frequency</b> f = 1/T, measured in hertz (Hz).'),
   p('<b>The simple pendulum.</b> Its period depends on its length (longer string, slower swing) but not on the mass of the bob or, for small swings, on how wide it swings. So pendulums of equal length swing together.'),
   p('<b>Natural frequency, forced vibration and resonance.</b> Every object has a natural frequency at which it vibrates when disturbed. If a vibrating source pushes it at some other frequency, it vibrates at the source’s frequency: a forced vibration. If the source’s frequency equals the natural frequency, the object vibrates with a large amplitude: <b>resonance</b>. A swing pushed at the right moment, or a glass shattered by a singer’s note, are examples.'),
   WAVE,
   p('<b>Waves.</b> In a <b>transverse</b> wave particles move at right angles to the direction of the wave (a wave on a rope, light). In a <b>longitudinal</b> wave they move along it, making compressions and rarefactions; sound in air is longitudinal. All waves obey speed = frequency × wavelength.'),
   p('<b>Sound needs a medium.</b> It cannot travel through vacuum. It is fastest in solids, slower in liquids and slowest in gases (about 340 m/s in air at room temperature). Loudness depends on amplitude; pitch depends on frequency. Humans hear roughly 20 Hz to 20 000 Hz.'),
   p('<b>Echo.</b> A reflected sound heard separately from the original. Our ear holds a sound for about 0.1 s, so the reflecting surface must be at least about 17 m away in air.')],
  ['f = 1/T.', 'Pendulum period depends on length only (for small swings).', 'Resonance: driving frequency = natural frequency, giving maximum amplitude.', 'v = f λ for every wave.'],
  ['<b>v = f λ</b>', '<b>f = 1/T</b>'],
  ('A sound of frequency 680 Hz travels in air at 340 m/s. Find its wavelength.', 'λ = v ÷ f.', '= 340 ÷ 680.', '= <b>0.5 m</b>.'),
  ['Thinking a heavier bob makes a pendulum swing slower.', 'Calling sound in air a transverse wave.', 'Confusing loudness (amplitude) with pitch (frequency).'])),
 ('lenses', 2, 'Lenses', 'Convex and concave lenses, ray diagrams, the images they form, the lens formula and power.', lesson(
  'A convex lens bends light inwards to meet at a focus, a concave lens spreads it out, and three simple rays are enough to find any image.',
  [p('<b>Two kinds.</b> A <b>convex</b> (converging) lens is thicker in the middle; parallel rays meet at its principal focus F. A <b>concave</b> (diverging) lens is thinner in the middle; parallel rays spread out as if coming from its focus. The distance from the optical centre to F is the <b>focal length</b> f.'),
   LENS,
   p('<b>Three rays.</b> (1) A ray parallel to the axis passes through F (convex) or seems to come from F (concave). (2) A ray through the optical centre goes straight on. (3) A ray through F comes out parallel.'),
   T([['Beyond 2F', 'between F and 2F', 'real, inverted, smaller'], ['At 2F', 'at 2F', 'real, inverted, same size'], ['Between F and 2F', 'beyond 2F', 'real, inverted, larger'], ['At F', 'at infinity', 'very large'], ['Between F and lens', 'same side as object', 'virtual, erect, larger (magnifying glass)']], ['Object (convex lens)', 'Image', 'Nature']),
   p('A concave lens always gives a virtual, erect, smaller image on the same side as the object.'),
   p('<b>Lens formula and power.</b> With distances measured from the optical centre (positive in the direction light travels), 1/v − 1/u = 1/f. Magnification m = v/u (= image height ÷ object height). Power P = 1/f with f in metres; unit dioptre (D). Convex lenses have positive power, concave negative.')],
  ['Real images are inverted and can be caught on a screen; virtual images are erect and cannot.', 'Convex: f positive; concave: f negative.', 'A short focal length means a powerful lens.'],
  ['1/v − 1/u = 1/f', 'm = v/u', 'P = 1/f (f in metres)'],
  ('An object is 30 cm in front of a convex lens of focal length 20 cm. Where is the image?', 'u = −30 cm, f = +20 cm.', '1/v = 1/f + 1/u = 1/20 − 1/30 = 1/60.', 'v = <b>+60 cm</b>: a real, inverted image 60 cm behind the lens, twice the size (m = −2).'),
  ['Forgetting the sign of u (the object is on the incoming side, so u is negative).', 'Using f in cm when finding power.', 'Saying a concave lens can form a real image of a real object.'])),
 ('world-of-colours-and-vision', 3, 'The World of Colours and Vision', 'Refraction through a prism, dispersion and the spectrum, rainbows, and how we see colours.', lesson(
  'White light is a mixture of colours, and a prism or a raindrop separates them because each colour bends by a different amount.',
  [p('<b>Refraction through a prism.</b> Light bends towards the base of a glass prism, once entering and once leaving. The angle between the incoming and outgoing rays is the angle of deviation.'),
   PRISM,
   p('<b>Dispersion and the spectrum.</b> The speed of light in glass is slightly different for each colour, so each bends differently. The band of colours VIBGYOR (violet, indigo, blue, green, yellow, orange, red) is the visible spectrum. Newton showed the colours can be recombined into white light with a second, inverted prism.'),
   p('<b>Rainbow.</b> Sunlight entering raindrops is refracted, reflected inside the drop and refracted again on leaving, splitting into colours. A rainbow is seen with the Sun behind you, in the opposite part of the sky, usually after rain in the morning or evening.'),
   p('<b>Colours of objects and mixing light.</b> An object looks red because it reflects red light and absorbs the rest. Red, green and blue are the <b>primary colours of light</b>: mixing them in pairs gives yellow, cyan and magenta, and all three give white. A colour that makes white with a primary is its complementary colour.'),
   p('<b>Persistence of vision.</b> An image stays on the retina for about 1/16 s after the object is gone, so quickly changing pictures blend into motion (films) and a spinning disc of colours (Newton’s colour disc) looks white.'),
   p('<b>Scattering.</b> Tiny particles in air scatter blue light much more than red, which is why the clear sky looks blue and the Sun looks reddish at sunrise and sunset, when its light passes through more air.')],
  ['Violet deviates most, red least.', 'Rainbow = refraction + internal reflection + dispersion in water drops.', 'Primary colours of light: red, green, blue.', 'Persistence of vision ≈ 1/16 s.'],
  None,
  ('Why does a red rose look black in pure green light?', 'The rose reflects only red light and absorbs other colours.', 'Green light falling on it is absorbed and nothing is reflected.', 'So it looks <b>black</b>.'),
  ['Thinking the prism adds colour to light: it only separates what is already there.', 'Mixing paint colours and light colours: they follow different rules.', 'Looking for a rainbow towards the Sun.'])),
 ('magnetic-effect-of-electric-current', 4, 'Magnetic Effect of Electric Current', 'Oersted’s discovery, magnetic fields around wires, loops and solenoids, electromagnets and the motor effect.', lesson(
  'Every electric current creates a magnetic field around it, and a stronger current or more turns of wire makes a stronger field.',
  [p('<b>Oersted’s discovery (1820).</b> A compass needle placed near a wire swings when current flows and swings the other way when the current is reversed. A current produces a magnetic field.'),
   p('<b>Straight wire.</b> The field lines are circles around the wire. The <b>right-hand thumb rule</b>: hold the wire with the thumb along the current; the curled fingers show the direction of the field. The field is stronger close to the wire and with more current.'),
   p('<b>Circular loop and solenoid.</b> In a loop the fields from every part add up at the centre. A <b>solenoid</b> (a long coil) behaves like a bar magnet with north and south poles; inside, the field is strong and nearly uniform. Placing a soft iron core inside makes an <b>electromagnet</b>, which is magnetic only while the current flows: used in cranes, electric bells and relays.'),
   T([['Current', 'more current, stronger field'], ['Number of turns', 'more turns, stronger field'], ['Core', 'soft iron core makes it much stronger'], ['Distance', 'field weakens away from the wire']], ['Factor', 'Effect']),
   p('<b>Force on a current in a magnetic field.</b> A wire carrying current in a magnetic field feels a force. Fleming’s <b>left-hand rule</b>: first finger = field, second finger = current, thumb = motion. This is the principle of the electric motor, where a coil turns continuously in a magnetic field.')],
  ['Current → magnetic field (Oersted).', 'Right-hand thumb rule gives the field direction around a wire.', 'A solenoid acts like a bar magnet; with an iron core it becomes an electromagnet.', 'Motor: electrical energy → mechanical energy.'],
  None,
  ('Which end of a solenoid is its north pole?', 'Look at one end: if the current flows anticlockwise as you look at it, that end is a north pole.', 'If clockwise, it is a south pole.', 'Reversing the current <b>swaps the poles</b>.'),
  ['Using the left-hand rule for the field around a wire: that is the right-hand thumb rule.', 'Thinking an electromagnet stays magnetic after the current stops (soft iron does not).', 'Mixing up the fingers in Fleming’s rule.'])),
 ('electric-energy', 5, 'Electric Energy: Consumption and Conservation', 'The heating effect of current, electric power, measuring energy in units, and saving electricity.', lesson(
  'When current flows through a resistance, electrical energy turns into heat, and the energy used depends on power and time.',
  [p('<b>Joule’s law of heating.</b> Heat produced H = I²Rt (current I in ampere, resistance R in ohm, time t in second). Doubling the current makes four times the heat.'),
   p('<b>Heating devices.</b> Irons, heaters and kettles use a <b>heating element</b> of nichrome: high resistivity and a high melting point, and it does not oxidise easily when red hot. A <b>fuse</b> wire has a low melting point and melts to break the circuit when too much current flows.'),
   p('<b>Electric power.</b> Power is energy per second: P = VI = I²R = V²/R, in watts (W). A bulb marked 60 W, 230 V uses 60 J every second at 230 V.'),
   p('<b>Energy we pay for.</b> Energy = power × time. The unit on the electricity bill is the kilowatt hour: 1 unit = 1 kWh = 1000 W for 1 hour = 3.6 × 10⁶ J.'),
   T([['Incandescent bulb', 'most energy lost as heat'], ['CFL', 'better'], ['LED', 'most efficient; least heat']], ['Lamp', 'Efficiency']),
   p('<b>Saving energy.</b> Switch off unused devices, use LED lamps and appliances with a higher star rating, and use natural light and ventilation. Saving electricity also saves the fuel and water used to generate it.')],
  ['H = I²Rt.', 'P = VI; Energy = P × t.', '1 unit = 1 kWh = 3.6 × 10⁶ J.', 'Heating element: high resistivity, high melting point. Fuse: low melting point.'],
  ['H = I²Rt', 'P = VI = I²R = V²/R', 'Energy (kWh) = power (kW) × time (h)'],
  ('A 1500 W heater is used for 2 hours a day for 30 days. How many units does it use, and what is the cost at ₹5 a unit?', 'Energy = 1.5 kW × 2 h × 30 = 90 kWh.', '= 90 units.', 'Cost = 90 × 5 = <b>₹450</b>.'),
  ['Forgetting to convert watts to kilowatts.', 'Using a thick copper wire as a fuse.', 'Thinking a higher-wattage bulb has a higher resistance (at the same voltage it has a lower one).'])),
 ('electromagnetic-induction', 6, 'Electromagnetic Induction in Daily Life', 'Producing current from magnetism, AC and DC, generators, transformers and power transmission.', lesson(
  'A changing magnetic field through a coil produces a current in it, and that idea runs every power station, transformer and charger.',
  [p('<b>Electromagnetic induction (Faraday).</b> Move a magnet into a coil connected to a galvanometer and the needle moves; take it out and it moves the other way; hold it still and nothing happens. An emf is induced only while the magnetic flux through the coil changes. More turns, a stronger magnet and faster motion give a bigger current.'),
   p('<b>Direction.</b> Fleming’s <b>right-hand rule</b> (for generators): first finger = field, thumb = motion, second finger = induced current.'),
   p('<b>AC and DC.</b> Direct current (DC) flows one way (cells, batteries). Alternating current (AC) reverses direction regularly; in India mains AC has a frequency of 50 Hz. AC is easy to step up and down with transformers.'),
   p('<b>Generator.</b> A coil rotated in a magnetic field has a changing flux, so an alternating emf is induced: mechanical energy → electrical energy. Slip rings take the AC out. (A DC generator uses a split ring commutator.)'),
   p('<b>Mutual induction and the transformer.</b> A changing current in one coil induces an emf in a nearby coil. A transformer has a primary and a secondary coil on a soft iron core: Vs/Vp = Ns/Np. More turns in the secondary steps the voltage up; fewer steps it down. It works only with AC.'),
   p('<b>Transmission.</b> Power is sent over long lines at very high voltage (and so low current) to cut the I²R heat loss, then stepped down near homes. Safety: earthing, fuses and MCBs, and never touching switches with wet hands.')],
  ['Induced current needs a changing magnetic field.', 'Generator: mechanical → electrical; motor: electrical → mechanical.', 'Transformers work only on AC.', 'High-voltage transmission reduces energy loss.'],
  ['Vs/Vp = Ns/Np', 'For an ideal transformer, Vp Ip = Vs Is'],
  ('A transformer has 200 turns in the primary and 4000 in the secondary. If 230 V is applied, find the output voltage.', 'Vs/Vp = Ns/Np = 4000/200 = 20.', 'Vs = 20 × 230.', 'Vs = <b>4600 V</b>: a step-up transformer.'),
  ['Thinking a steady magnet inside a coil produces current.', 'Using a transformer with DC.', 'Mixing up the left-hand (motor) and right-hand (generator) rules.'])),
 ('mechanical-advantage', 7, 'Mechanical Advantage in Action', 'Simple machines, levers of three kinds, pulleys and inclined planes, and how they make work easier.', lesson(
  'A simple machine lets a small effort move a large load, but you pay for it by moving the effort through a longer distance.',
  [p('<b>Measuring how helpful a machine is.</b> <b>Mechanical advantage</b> MA = load ÷ effort. <b>Velocity ratio</b> VR = distance moved by effort ÷ distance moved by load. <b>Efficiency</b> = MA/VR × 100%. Friction makes real efficiency less than 100%.'),
   LEVER,
   p('<b>Law of the lever.</b> Load × load arm = effort × effort arm. So MA = effort arm ÷ load arm.'),
   T([['First class', 'fulcrum between load and effort', 'see-saw, scissors, crowbar'], ['Second class', 'load between fulcrum and effort (MA > 1)', 'wheelbarrow, nutcracker, bottle opener'], ['Third class', 'effort between fulcrum and load (MA < 1)', 'tongs, fishing rod, forearm']], ['Lever', 'Arrangement', 'Examples']),
   PULLEY,
   p('<b>Pulleys.</b> A single fixed pulley has MA = 1 but lets you pull down to lift up. A movable pulley is supported by two strands, so MA = 2 (ideally). In a block and tackle the ideal MA equals the number of strands supporting the load.'),
   p('<b>Inclined plane.</b> Pushing a load up a ramp of length l to a height h needs less force than lifting it straight up: ideal MA = l/h. Screws and wedges are inclined planes in disguise.')],
  ['MA = load/effort; VR = effort distance/load distance.', 'Third class levers have MA < 1 but give speed and range of movement.', 'No machine gives out more work than is put in.'],
  ['MA = Load ÷ Effort', 'Load × load arm = Effort × effort arm', 'Efficiency = (MA ÷ VR) × 100%'],
  ('A crowbar 1.5 m long has its fulcrum 0.3 m from a 600 N load. What effort is needed at the other end?', 'Load arm = 0.3 m, effort arm = 1.2 m.', 'Effort × 1.2 = 600 × 0.3 = 180.', 'Effort = <b>150 N</b> (MA = 4).'),
  ['Measuring the arms from the end of the bar instead of from the fulcrum.', 'Thinking a machine reduces the work done.', 'Calling tongs a second class lever.'])),
]

CHEMISTRY = [
 ('nomenclature-and-isomerism', 1, 'Nomenclature of Organic Compounds and Isomerism', 'Naming hydrocarbons and compounds with functional groups by IUPAC rules, and isomers.', lesson(
  'An IUPAC name is built like an address: a root for the length of the main chain, a suffix for the family, and prefixes with numbers for whatever is attached.',
  [T([['1', 'meth-', 'CH₄ methane'], ['2', 'eth-', 'C₂H₆ ethane'], ['3', 'prop-', 'C₃H₈ propane'], ['4', 'but-', 'C₄H₁₀ butane'], ['5', 'pent-', 'C₅H₁₂ pentane'], ['6', 'hex-', 'C₆H₁₄ hexane']], ['Carbon atoms', 'Root', 'Alkane']),
   p('<b>Alkanes</b> (CₙH₂ₙ₊₂) have only single bonds. Successive members differ by CH₂: a <b>homologous series</b>.'),
   p('<b>Branched alkanes.</b> (1) Find the longest carbon chain: that gives the root. (2) Number it from the end nearest a branch. (3) Name branches as methyl (–CH₃), ethyl (–C₂H₅) with their positions; use di-, tri- for repeats. Example: CH₃–CH(CH₃)–CH₂–CH₃ is <b>2-methylbutane</b>.'),
   p('<b>Unsaturated hydrocarbons.</b> A double bond gives the suffix <b>-ene</b> (alkenes, CₙH₂ₙ) and a triple bond <b>-yne</b> (alkynes, CₙH₂ₙ₋₂). Number the chain to give the multiple bond the lowest number: CH₂=CH–CH₂–CH₃ is but-1-ene.'),
   T([['Alcohol', '–OH', '-ol', 'CH₃CH₂OH ethanol'], ['Carboxylic acid', '–COOH', '-oic acid', 'CH₃COOH ethanoic acid'], ['Aldehyde', '–CHO', '-al', 'HCHO methanal'], ['Ketone', '>C=O', '-one', 'CH₃COCH₃ propanone'], ['Halogen', '–Cl, –Br', 'chloro-, bromo- (prefix)', 'CH₃Cl chloromethane']], ['Family', 'Group', 'Name ending', 'Example']),
   p('<b>Isomerism.</b> Isomers have the same molecular formula but different structures. <b>Chain isomers</b> differ in the carbon chain (butane and 2-methylpropane, both C₄H₁₀). <b>Position isomers</b> differ in where a group or bond sits (propan-1-ol and propan-2-ol). <b>Functional isomers</b> belong to different families (ethanol CH₃CH₂OH and methoxymethane CH₃OCH₃, both C₂H₆O).')],
  ['Root = longest chain; suffix = family; prefix = branches.', 'Give the lowest possible numbers.', 'Isomers: same formula, different structure.'],
  ['Alkane CₙH₂ₙ₊₂ · Alkene CₙH₂ₙ · Alkyne CₙH₂ₙ₋₂'],
  ('Name CH₃–CH(CH₃)–CH(CH₃)–CH₃.', 'Longest chain: 4 carbons → butane.', 'Methyl groups on carbons 2 and 3 (from either end).', 'Name: <b>2,3-dimethylbutane</b>.'),
  ['Taking the chain as drawn in a straight line instead of the longest chain.', 'Numbering from the wrong end.', 'Calling compounds with the same name but drawn differently "isomers".'])),
 ('reactions-of-organic-compounds', 2, 'Chemical Reactions of Organic Compounds', 'Substitution, addition and polymerisation reactions, combustion, and important organic compounds.', lesson(
  'Saturated compounds react by swapping atoms (substitution), while compounds with double or triple bonds open them up to add atoms (addition).',
  [p('<b>Substitution.</b> In sunlight, chlorine replaces hydrogen atoms of methane one by one: CH₄ + Cl₂ → CH₃Cl + HCl, and further to CH₂Cl₂, CHCl₃ and CCl₄.'),
   p('<b>Addition.</b> Ethene adds hydrogen (with a nickel catalyst) to become ethane: CH₂=CH₂ + H₂ → CH₃–CH₃. Bromine water is decolourised by alkenes, a test for unsaturation.'),
   p('<b>Polymerisation.</b> Many small molecules (monomers) join into a giant molecule (polymer). Ethene gives polythene; vinyl chloride gives PVC. Natural polymers include starch, cellulose and proteins.'),
   flowfig(['ethene|monomer', 'heat, pressure,|catalyst', 'polythene|polymer'], [BL, OR, GR], 'Ethene polymerising to polythene', 'Thousands of ethene molecules join end to end to make polythene.', 100),
   p('<b>Combustion and cracking.</b> Hydrocarbons burn in plenty of air to give CO₂ and water and release heat. Heating large hydrocarbons without air breaks them into smaller ones (thermal cracking), which gives more useful fuels.'),
   p('<b>Alcohols and acids.</b> Ethanol is made by fermenting sugars (molasses) with yeast. Ethanoic acid (vinegar is a dilute solution) reacts with ethanol in the presence of concentrated sulphuric acid to form a sweet-smelling <b>ester</b> (esterification).')],
  ['Substitution: saturated compounds; addition: unsaturated compounds.', 'Bromine water test: decolourised by alkenes.', 'Polymer = many monomers joined.', 'Acid + alcohol → ester + water.'],
  None,
  ('What type of reaction converts ethene to ethane, and what is needed?', 'Hydrogen atoms add across the double bond.', 'This is an addition reaction (hydrogenation).', 'It needs a <b>nickel catalyst</b> and heat.'),
  ['Saying methane undergoes addition reactions.', 'Calling the polymer a monomer.', 'Forgetting the catalyst in hydrogenation and esterification.'])),
 ('periodic-table-and-electron-configuration', 3, 'Periodic Table and Electron Configuration', 'Shells and subshells, writing electron configurations, the s, p, d, f blocks and periodic trends.', lesson(
  'Where an element sits in the periodic table is decided by how its electrons fill shells and subshells.',
  [p('<b>Shells and subshells.</b> Shells are numbered n = 1, 2, 3 … (the principal quantum number). Each shell has subshells: s (holds 2), p (6), d (10) and f (14). Shell 1 has only s; shell 2 has s and p; shell 3 has s, p and d; shell 4 has s, p, d and f.'),
   p('<b>Filling order.</b> Electrons fill the subshell of lowest energy first: 1s 2s 2p 3s 3p 4s 3d 4p 5s 4d … Note that 4s fills before 3d.'),
   T([['Na (11)', '1s² 2s² 2p⁶ 3s¹'], ['Cl (17)', '1s² 2s² 2p⁶ 3s² 3p⁵'], ['Ca (20)', '[Ar] 4s²'], ['Fe (26)', '[Ar] 3d⁶ 4s²'], ['Cr (24)', '[Ar] 3d⁵ 4s¹ (half-filled d is extra stable)'], ['Cu (29)', '[Ar] 3d¹⁰ 4s¹ (filled d is extra stable)']], ['Element', 'Configuration']),
   p('<b>Blocks.</b> The subshell that receives the last electron names the block. s-block: groups 1–2; p-block: groups 13–18; d-block (transition elements): groups 3–12; f-block: lanthanides and actinides.'),
   p('<b>Reading the position.</b> Period = highest shell number. Group: s-block = number of s electrons in the outer shell; p-block = 12 + number of outer p electrons (Cl: 3p⁵ → group 17); d-block = (n − 1)d electrons + ns electrons (Fe: 6 + 2 → group 8).'),
   p('<b>Trends.</b> Across a period atomic size decreases, and ionisation energy and electronegativity increase; metallic character decreases. Down a group atomic size increases, and ionisation energy and electronegativity decrease; metallic character increases. d-block elements show variable valency and form coloured compounds.')],
  ['s 2, p 6, d 10, f 14 electrons.', '4s fills before 3d.', 'Period = outermost shell; block = last subshell filled.', 'Fluorine is the most electronegative element.'],
  None,
  ('An element has configuration 1s² 2s² 2p⁶ 3s² 3p⁴. Find its block, period and group.', 'Last electron enters a p subshell: p-block.', 'Highest shell is 3: period 3.', 'Group = 12 + 4 = <b>16</b> (it is sulphur).'),
  ['Filling 3d before 4s.', 'Writing Cr as 3d⁴ 4s² and Cu as 3d⁹ 4s².', 'Counting all electrons instead of outer ones to get the group.'])),
 ('gas-laws-and-mole-concept', 4, 'Gas Laws and Mole Concept', 'Boyle’s, Charles’s and Avogadro’s laws, the mole, molar mass and molar volume.', lesson(
  'Gas particles are far apart and moving fast, so the volume of a gas changes simply and predictably with pressure, temperature and amount.',
  [p('<b>Properties of gases.</b> Gases fill their container, can be compressed easily, and exert pressure because their molecules keep hitting the walls. Pressure, volume, temperature and amount are linked.'),
   p('<b>Boyle’s law.</b> At constant temperature, the volume of a fixed mass of gas is inversely proportional to its pressure: PV = constant, so P₁V₁ = P₂V₂. Squeeze a syringe with its end closed and the air inside pushes back harder.'),
   p('<b>Charles’s law.</b> At constant pressure, volume is directly proportional to temperature in kelvin: V/T = constant, so V₁/T₁ = V₂/T₂. T(K) = t(°C) + 273. A balloon shrinks in a fridge.'),
   p('<b>Avogadro’s law.</b> Equal volumes of all gases at the same temperature and pressure contain the same number of molecules. So volume is proportional to the number of molecules.'),
   p('<b>The mole.</b> One mole is 6.022 × 10²³ particles (Avogadro number). The mass of one mole of a substance in grams equals its atomic or molecular mass: 1 mol H₂O = 18 g. At STP (273 K and 1 atm), one mole of any gas occupies 22.4 L.'),
   T([['Number of moles', 'mass ÷ molar mass'], ['Number of particles', 'moles × 6.022 × 10²³'], ['Volume of gas at STP', 'moles × 22.4 L']], ['To find', 'Use'])],
  ['Boyle: P ∝ 1/V (T constant). Charles: V ∝ T (P constant). Avogadro: V ∝ n.', 'Always use kelvin in gas law calculations.', '1 mole = 6.022 × 10²³ particles = molar mass in grams = 22.4 L of gas at STP.'],
  ['P₁V₁ = P₂V₂', 'V₁/T₁ = V₂/T₂', 'n = mass/molar mass = volume at STP/22.4 L'],
  ('How many moles and molecules are there in 88 g of carbon dioxide? What volume does it occupy at STP?', 'Molar mass of CO₂ = 12 + 2 × 16 = 44 g.', 'Moles = 88 ÷ 44 = 2 mol; molecules = 2 × 6.022 × 10²³ = 1.2044 × 10²⁴.', 'Volume at STP = 2 × 22.4 = <b>44.8 L</b>.'),
  ['Using °C instead of kelvin in Charles’s law.', 'Applying Boyle’s law when temperature also changes.', 'Using 22.4 L for a gas that is not at STP.'])),
 ('electrochemistry', 5, 'Electrochemistry', 'The reactivity series, displacement reactions, galvanic cells and electrolysis.', lesson(
  'Electrochemistry is about moving electrons: a reaction can push electrons through a wire to make electricity, and electricity can drive a reaction that would not happen by itself.',
  [p('<b>Reactivity series.</b> K > Na > Ca > Mg > Al > Zn > Fe > Pb > H > Cu > Ag > Au. A more reactive metal loses electrons more easily and displaces a less reactive metal from its salt solution: zinc in copper sulphate solution becomes coated with copper and the blue colour fades.'),
   p('<b>Oxidation and reduction.</b> Losing electrons is oxidation; gaining electrons is reduction. They always happen together (redox). In Zn + Cu²⁺ → Zn²⁺ + Cu, zinc is oxidised and copper ions are reduced.'),
   GALV,
   p('<b>Galvanic cell.</b> If the two halves of a redox reaction are kept apart and joined by a wire and a salt bridge, the electrons flow through the wire: chemical energy becomes electrical energy. The more reactive metal is the <b>anode</b> (oxidation, negative); the less reactive is the <b>cathode</b> (reduction, positive). The farther apart two metals are in the series, the higher the voltage.'),
   p('<b>Electrolysis.</b> Passing electricity through a molten or dissolved ionic compound drives a reaction: electrical energy → chemical energy. In molten sodium chloride, Na⁺ gains electrons at the cathode (sodium metal) and Cl⁻ loses electrons at the anode (chlorine gas). Electroplating uses the object as the cathode and the plating metal as the anode.')],
  ['Galvanic cell: chemical → electrical. Electrolytic cell: electrical → chemical.', 'Anode = oxidation; cathode = reduction (in both kinds of cell).', 'Metals above hydrogen displace hydrogen from dilute acids.'],
  None,
  ('Will copper displace silver from silver nitrate solution? Write the change.', 'Copper is above silver in the reactivity series, so yes.', 'Cu → Cu²⁺ + 2e⁻ (oxidation); 2Ag⁺ + 2e⁻ → 2Ag (reduction).', 'The solution turns <b>blue</b> and silver deposits on the copper.'),
  ['Saying the anode is always positive: in a galvanic cell it is negative.', 'Thinking a less reactive metal displaces a more reactive one.', 'Confusing galvanic and electrolytic cells.'])),
 ('metals', 6, 'Metals', 'Properties and uses of metals, minerals and ores, concentration of ores and extraction.', lesson(
  'Most metals are found combined in rocks, so extracting them means concentrating the ore, turning it into the metal by reduction, and then purifying it.',
  [p('<b>Properties.</b> Metals are lustrous, good conductors of heat and electricity, malleable (beaten into sheets) and ductile (drawn into wires), and usually have high melting points. They form basic oxides. Uses follow from properties: copper for wires, aluminium for aircraft and foil, iron (as steel) for construction.'),
   p('<b>Minerals and ores.</b> A mineral is a naturally occurring compound of a metal. An ore is a mineral from which the metal can be extracted profitably. Bauxite is the ore of aluminium; haematite and magnetite of iron; calamine and zinc blende of zinc. The unwanted rock in an ore is the <b>gangue</b>.'),
   T([['Gravity separation (levigation)', 'ore heavier than gangue: washed in running water', 'oxide ores'], ['Froth flotation', 'ore particles stick to oil froth', 'sulphide ores'], ['Magnetic separation', 'ore or gangue is magnetic', 'magnetite'], ['Leaching', 'ore dissolves in a suitable solution', 'bauxite in NaOH']], ['Concentration method', 'Idea', 'Used for']),
   p('<b>From ore to metal.</b> Carbonate ores are heated in little or no air (calcination) and sulphide ores in air (roasting) to give oxides. Oxides are then reduced: by carbon or carbon monoxide for metals such as zinc and iron; by electrolysis for very reactive metals such as sodium and aluminium. Impure metals are refined, for example copper by electrolytic refining.'),
   p('<b>Iron in the blast furnace.</b> Haematite, coke and limestone are fed in. Coke burns to carbon monoxide, which reduces iron oxide to iron. Limestone removes silica impurities as calcium silicate slag. The product, pig iron, is turned into steel.'),
   p('<b>Corrosion.</b> Iron rusts in the presence of air and water. Painting, oiling, galvanising (zinc coating) and alloying (stainless steel) prevent it.')],
  ['All ores are minerals, but not all minerals are ores.', 'Froth flotation for sulphide ores.', 'Reactive metals are extracted by electrolysis.', 'Slag removes impurities in the blast furnace.'],
  None,
  ('Why is aluminium not extracted by heating its oxide with carbon?', 'Aluminium is more reactive than carbon.', 'Carbon cannot remove oxygen from aluminium oxide.', 'So aluminium is obtained by <b>electrolysis</b> of molten alumina.'),
  ['Calling every mineral an ore.', 'Mixing up calcination (without air) and roasting (in air).', 'Saying rusting needs only air.'])),
 ('compounds-of-industrial-importance', 7, 'Some Compounds of Industrial Importance', 'Making ammonia, sulphuric acid and sodium hydroxide, and why the conditions are chosen.', lesson(
  'Industries choose temperature, pressure and catalysts to get the most product as fast and as cheaply as possible from reversible reactions.',
  [p('<b>Reversible reactions and equilibrium.</b> Many industrial reactions go both ways. When the forward and backward rates become equal, the mixture is at equilibrium. Le Chatelier’s principle: if conditions change, the equilibrium shifts to reduce the change. Higher pressure favours the side with fewer gas molecules; for an exothermic forward reaction, lower temperature favours more product (but slows the reaction, so a compromise is used).'),
   p('<b>Ammonia: Haber process.</b> N₂ + 3H₂ ⇌ 2NH₃ (exothermic). Conditions: high pressure (about 200 atm), moderate temperature (about 450 °C) and an iron catalyst. Ammonia is liquefied and removed, and unreacted gases are recycled. Ammonia is a colourless gas with a sharp smell, very soluble in water, and turns red litmus blue. Used to make fertilisers (urea, ammonium salts) and nitric acid, and in refrigeration.'),
   p('<b>Sulphuric acid: Contact process.</b> Sulphur is burnt to SO₂. 2SO₂ + O₂ ⇌ 2SO₃ over a vanadium pentoxide (V₂O₅) catalyst at about 450 °C. SO₃ is absorbed in concentrated sulphuric acid to form oleum (H₂S₂O₇), which is diluted to get sulphuric acid. It is not dissolved directly in water because that forms a fine mist of acid.'),
   p('<b>Properties of sulphuric acid.</b> Concentrated acid is a strong dehydrating agent (it chars sugar) and an oxidising agent. Always add acid to water, slowly, never water to acid. Uses: fertilisers, detergents, batteries, chemicals.'),
   p('<b>Sodium hydroxide: chlor-alkali process.</b> Electrolysis of brine (concentrated NaCl solution) gives chlorine at the anode, hydrogen at the cathode and sodium hydroxide in the solution: three useful products. NaOH is used for soap, paper and textiles; chlorine for disinfection and bleach.')],
  ['Haber: N₂ + 3H₂ ⇌ 2NH₃, iron catalyst.', 'Contact: 2SO₂ + O₂ ⇌ 2SO₃, V₂O₅ catalyst.', 'Chlor-alkali: brine → NaOH + Cl₂ + H₂.', 'Add acid to water, never water to acid.'],
  None,
  ('Why is high pressure used in the Haber process?', '4 molecules of gas on the left (1 N₂ + 3 H₂) become 2 on the right.', 'Higher pressure shifts the equilibrium towards fewer gas molecules.', 'So high pressure <b>increases the yield of ammonia</b>.'),
  ['Saying a catalyst increases the yield (it only makes equilibrium arrive faster).', 'Dissolving SO₃ directly in water.', 'Mixing up the catalysts of the two processes.'])),
]

BIOLOGY = [
 ('genetics-of-life', 1, 'Genetics of Life', 'DNA, chromosomes and genes, RNA and protein synthesis, Mendel’s laws, and genetic disorders.', lesson(
  'DNA carries the instructions for making proteins, and proteins build the characters that pass from parents to children.',
  [DNA,
   p('<b>DNA.</b> Found mainly in the nucleus, packed with proteins into <b>chromosomes</b>. It is a double helix of nucleotides; each has deoxyribose sugar, phosphate and one of four bases: adenine (A), thymine (T), guanine (G), cytosine (C). A pairs with T, G with C. A <b>gene</b> is a segment of DNA that carries the code for one protein.'),
   p('<b>RNA and protein synthesis.</b> RNA is single-stranded, has ribose sugar and uracil (U) in place of thymine. The code of a gene is copied into messenger RNA (mRNA) in the nucleus. mRNA goes to a ribosome, where transfer RNA (tRNA) brings amino acids in the order the code specifies. The chain of amino acids folds into a protein.'),
   flowfig(['DNA|(gene)', 'mRNA', 'ribosome|+ tRNA', 'protein', 'character'], [BL, OR, PU, GR, PK], 'From gene to character', 'Gene → mRNA → protein on the ribosome → a character such as eye colour.', 62),
   p('<b>Mendel’s experiments on pea plants.</b> Crossing pure tall (TT) with pure dwarf (tt) gives all tall (Tt) in F₁: tall is <b>dominant</b>, dwarf <b>recessive</b>. Selfing F₁ gives 3 tall : 1 dwarf in F₂ (genotypes 1 TT : 2 Tt : 1 tt). With two characters at once, F₂ shows 9 : 3 : 3 : 1, because the factors for different characters are inherited independently.'),
   p('<b>Sex determination in humans.</b> Women have XX and men XY sex chromosomes. Every egg carries X; a sperm carries X or Y. So the father’s sperm decides the sex of the child, with equal chances.'),
   p('<b>Mutations and genetic disorders.</b> A change in the DNA is a mutation. Sickle cell anaemia (a change in the haemoglobin gene) and haemophilia (blood does not clot properly) are inherited disorders. New techniques such as gene editing aim to correct faulty genes.')],
  ['A–T and G–C pairing in DNA; A–U in RNA.', 'Gene → protein → character.', 'Monohybrid F₂ ratio 3 : 1; dihybrid 9 : 3 : 3 : 1.', 'XY = male, XX = female; the sperm decides.'],
  None,
  ('A DNA strand has the base sequence ATGCCA. Write its partner strand and the mRNA copied from the first strand.', 'Partner DNA pairs A–T and G–C: TACGGT.', 'mRNA uses U instead of T and pairs with the first strand.', 'mRNA: <b>UACGGU</b>.'),
  ['Writing T in RNA.', 'Saying the mother decides the sex of the child.', 'Thinking recessive characters disappear for ever (they reappear in F₂).'])),
 ('paths-of-evolution', 2, 'Paths of Evolution', 'Evolution seen today in antibiotic resistance, Lamarck’s and Darwin’s ideas, and how new species form.', lesson(
  'Living things change over generations because individuals vary, and those whose variations suit the environment survive and leave more offspring.',
  [p('<b>Evolution happening now.</b> When an antibiotic is used, a few bacteria that happen to resist it survive and multiply, so the next population is mostly resistant. This is why antibiotics should be taken only on prescription and as a full course.'),
   p('<b>Lamarckism.</b> Lamarck proposed that organs used more grow stronger, unused ones weaken, and these acquired characters are passed on (for example, giraffes’ necks lengthening by stretching). Later experiments showed that characters acquired during life are not inherited, so this idea was rejected.'),
   p('<b>Darwinism: natural selection.</b> (1) Organisms produce more offspring than can survive. (2) There is a struggle for existence. (3) Individuals vary. (4) Those with useful variations survive and reproduce ("survival of the fittest"). (5) Over many generations, useful variations accumulate and new species can arise.'),
   p('<b>Neo-Darwinism.</b> The modern theory combines natural selection with genetics: variations come from mutations and from the reshuffling of genes in reproduction, and isolation of populations (for example, by a mountain or sea) lets them change separately until they become different species.'),
   p('<b>Evidence.</b> Fossils show simpler forms in older rocks; homologous organs (a human arm, a whale’s flipper and a bat’s wing share one plan) show common ancestry; similarities in DNA confirm how closely species are related.')],
  ['Variation + selection + inheritance = evolution.', 'Acquired characters are not inherited.', 'Isolation leads to new species.', 'Antibiotic resistance is natural selection in action.'],
  None,
  ('How would Darwin explain the long neck of the giraffe?', 'Giraffes varied in neck length.', 'When low leaves were scarce, those with longer necks reached more food, survived and had more young.', 'Over generations the population came to have <b>long necks</b>; the change was selected, not acquired by stretching.'),
  ['Giving Lamarck’s explanation for Darwin’s theory.', 'Thinking individuals evolve during their lifetime.', 'Thinking bacteria become resistant because they "get used to" the drug.'])),
 ('behind-sensations', 3, 'Behind Sensations', 'Stimuli and receptors, the structure of the eye, how we see and see colours, and eye defects.', lesson(
  'Sense organs contain receptors that turn a stimulus into nerve impulses, and the brain turns those impulses into what we see, hear and feel.',
  [p('<b>Stimuli and receptors.</b> A stimulus is any change that the body responds to. Receptors are specialised: photoreceptors (light, in the eye), mechanoreceptors (touch, sound, balance), thermoreceptors (heat and cold), chemoreceptors (taste and smell).'),
   T([['Cornea', 'transparent front; bends light most'], ['Iris and pupil', 'iris changes the size of the pupil to control light'], ['Lens', 'changes shape to focus near and far objects (accommodation)'], ['Retina', 'has rods and cones that sense light'], ['Yellow spot', 'most cones; sharpest vision'], ['Blind spot', 'where the optic nerve leaves; no receptors'], ['Optic nerve', 'carries impulses to the brain']], ['Part', 'Job']),
   p('<b>How we see.</b> The image on the retina is real, inverted and small; the brain interprets it upright. <b>Rods</b> work in dim light and sense brightness; <b>cones</b> work in bright light and sense colour. There are three types of cone (sensitive to red, green and blue), and the brain combines their signals into all colours. Rods use a pigment (rhodopsin) that needs vitamin A.'),
   T([['Myopia (short sight)', 'image forms in front of the retina', 'concave lens'], ['Hypermetropia (long sight)', 'image forms behind the retina', 'convex lens'], ['Cataract', 'lens becomes cloudy', 'surgery to replace the lens'], ['Colour blindness', 'faulty cones; red and green confused', 'inherited, no cure'], ['Night blindness', 'poor vision in dim light', 'vitamin A in the diet']], ['Defect', 'Cause', 'Correction or prevention']),
   p('<b>Other senses.</b> The ear turns sound vibrations into impulses in the cochlea and senses balance in the semicircular canals. The skin has receptors for touch, pressure, pain, heat and cold.')],
  ['Receptors convert stimuli into nerve impulses.', 'Rods: dim light; cones: colour.', 'Myopia → concave lens; hypermetropia → convex lens.', 'Vitamin A deficiency causes night blindness.'],
  None,
  ('Why can we not see an object whose image falls on the blind spot?', 'The blind spot is where the optic nerve leaves the eye.', 'It has no rods or cones.', 'So <b>no impulses are produced</b> from that part of the image.'),
  ['Saying rods sense colour.', 'Mixing up the lenses that correct myopia and hypermetropia.', 'Thinking the brain sees the inverted image as upside down.'])),
 ('chemoreception-in-organisms', 4, 'Chemoreception in Organisms', 'Plant hormones and Went’s experiment, tropisms, and hormones that control life processes in animals.', lesson(
  'Plants and animals coordinate their bodies with chemical messengers, hormones, made in one place and acting somewhere else.',
  [p('<b>Discovering a plant hormone.</b> Went cut off the tips of oat seedlings (coleoptiles) and placed them on agar blocks. A block placed squarely on a cut stump made it grow straight; placed to one side, it made the stump bend away from that side. A chemical had moved from the tip into the agar and promoted growth: he called it <b>auxin</b>.'),
   flowfig(['tip on|agar block', 'auxin moves|into agar', 'block on one|side of stump', 'stump bends|away'], [GR, OR, BL, PK], 'Went’s experiment', 'Auxin from the tip diffuses into agar; placed on one side of a stump it makes that side grow faster, so the stump bends.', 84),
   p('<b>Phototropism.</b> Light from one side makes auxin move to the shaded side of the shoot. The shaded side grows faster, so the shoot bends towards light.'),
   T([['Auxin', 'cell elongation, phototropism, rooting of cuttings'], ['Gibberellin', 'stem elongation, seed germination, fruit size'], ['Cytokinin', 'cell division, delays ageing of leaves'], ['Ethylene', 'ripening of fruits'], ['Abscisic acid', 'closing stomata, dormancy, leaf fall']], ['Plant hormone', 'Main effect']),
   p('<b>Animal hormones.</b> Endocrine glands release hormones directly into blood. Examples: pituitary (growth hormone, and it controls other glands), thyroid (thyroxine: metabolism; needs iodine), pancreas (insulin lowers blood sugar, glucagon raises it), adrenal (adrenaline for emergencies), testes and ovaries (sex hormones). Levels are kept steady by feedback: rising blood sugar triggers insulin, which brings it back down.'),
   p('<b>Pheromones</b> are chemicals released outside the body to signal others of the same species, as ants do to mark a trail.')],
  ['Hormones are chemical messengers acting away from where they are made.', 'Auxin moves to the shaded side; the shoot bends to light.', 'Insulin lowers blood glucose.', 'Iodine is needed for thyroxine.'],
  None,
  ('A ripe banana kept with unripe ones makes them ripen faster. Why?', 'Ripe fruits release ethylene gas.', 'Ethylene is the plant hormone that speeds up ripening.', 'So the unripe fruits <b>ripen sooner</b>.'),
  ['Saying light destroys auxin on the lit side (it moves it to the shaded side).', 'Calling insulin an enzyme.', 'Confusing exocrine glands (with ducts) and endocrine glands.'])),
 ('immunity-and-healthcare', 5, 'Immunity and Healthcare', 'Health and disease, the body’s first defences, white blood cells and antibodies, and vaccines.', lesson(
  'The body defends itself in layers: barriers that keep germs out, a fast general response, and a slower response that targets a specific germ and remembers it.',
  [p('<b>Health and disease.</b> Health is physical, mental and social well-being, not just the absence of disease. Diseases can be caused by pathogens (bacteria, viruses, fungi, protozoa), poor diet, lifestyle or genes.'),
   p('<b>Innate (non-specific) immunity.</b> Present from birth. Skin and mucous membranes block germs; tears and saliva contain lysozyme, which kills bacteria; stomach acid kills germs in food. If germs get in, <b>inflammation</b> (redness, heat, swelling) and fever help, and white blood cells such as neutrophils and monocytes engulf germs (phagocytosis).'),
   p('<b>Acquired (specific) immunity.</b> Lymphocytes recognise a particular germ by its antigens. <b>B lymphocytes</b> make antibodies that bind to that antigen; <b>T lymphocytes</b> destroy infected cells and help coordinate the response. Memory cells remain, so a second infection is fought off quickly.'),
   p('<b>Vaccines.</b> A vaccine contains a weakened, killed or partial form of a germ (or instructions to make its antigen). It trains the immune system and creates memory cells without causing the disease. Mass vaccination wiped out smallpox and has nearly eliminated polio.'),
   p('<b>Treatment and care.</b> Antibiotics act on bacteria but not on viruses. Clean water, sanitation, nutritious food, exercise and avoiding tobacco and alcohol prevent many diseases.')],
  ['First line: barriers. Second: inflammation and phagocytes. Third: lymphocytes and antibodies.', 'Antibodies are specific to one antigen.', 'Vaccines create memory without disease.', 'Antibiotics do not work against viruses.'],
  None,
  ('Why does a person who had chickenpox usually not get it again?', 'During the first infection, lymphocytes made antibodies against the virus.', 'Memory cells for that virus remain in the body.', 'On a new exposure they respond <b>quickly</b>, before the disease develops.'),
  ['Taking antibiotics for a cold or flu.', 'Thinking fever is always harmful: it is part of the defence.', 'Confusing antigen (on the germ) with antibody (made by the body).'])),
 ('biology-and-technology', 6, 'Biology and Technology', 'Biotechnology, genetic engineering with recombinant DNA, CRISPR gene editing and their uses.', lesson(
  'Genetic engineering cuts a useful gene out of one organism and puts it into another, so that the second organism makes what the gene codes for.',
  [p('<b>Biotechnology</b> uses living organisms or their parts to make useful products: curd and bread (microbes, an old technology), antibiotics, vaccines, enzymes and biofuels.'),
   flowfig(['cut gene with|restriction enzyme', 'join into plasmid|with ligase', 'put plasmid|into bacterium', 'bacteria make|the product'], [BL, OR, GR, PK], 'Steps of recombinant DNA technology', 'Recombinant DNA: cut, join, insert, and let the bacteria multiply and make the protein.', 84),
   p('<b>Tools.</b> <b>Restriction enzymes</b> are "genetic scissors" that cut DNA at specific sequences. <b>Ligase</b> is "genetic glue" that joins DNA pieces. A <b>vector</b>, usually a bacterial plasmid (a small ring of DNA), carries the gene into the host cell.'),
   p('<b>Uses.</b> Human insulin for diabetes is made by bacteria carrying the human insulin gene. Growth hormone and vaccines (such as hepatitis B) are made the same way. Bt cotton carries a bacterial gene that makes a protein toxic to certain insects. DNA fingerprinting compares DNA patterns to identify people in forensic and parentage cases. Gene therapy tries to replace a faulty gene.'),
   p('<b>CRISPR gene editing.</b> A guide RNA leads the Cas9 enzyme to an exact spot in the DNA, where it cuts; the cell’s repair can then switch the gene off or insert a corrected version. It is precise and cheaper than older methods, and is being tried for genetic diseases such as sickle cell anaemia.'),
   p('<b>Concerns.</b> Effects of genetically modified organisms on ecosystems and health, privacy of genetic data, and ethical limits on editing human genes are debated, so these technologies are regulated.')],
  ['Restriction enzyme cuts; ligase joins; plasmid carries.', 'Insulin from bacteria was one of the first products of genetic engineering.', 'CRISPR-Cas9 edits DNA at a chosen spot.'],
  None,
  ('Why can bacteria make human insulin after genetic engineering?', 'The human insulin gene is joined into a plasmid and put into the bacterium.', 'All living things read the genetic code the same way.', 'So the bacterium <b>reads the human gene</b> and makes insulin as it multiplies.'),
  ['Calling ligase the "scissors".', 'Thinking DNA fingerprinting uses actual fingerprints.', 'Saying all biotechnology is genetic engineering.'])),
]
