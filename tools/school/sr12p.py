"""Class 12 Physics (NCERT): theory lessons. Original explanations by A2Z Prep."""
from schoollib import *

RD = '#e03131'


def _charge(x, y, s, c):
    return f'<circle cx="{x}" cy="{y}" r="13" fill="{c}"/><text x="{x}" y="{y + 5}" text-anchor="middle" fill="#fff" font-weight="700" font-size="16">{s}</text>'


def _ar(x1, y1, x2, y2, c='currentColor', w=2):
    import math as m
    a = m.atan2(y2 - y1, x2 - x1)
    return (f'<path d="M{x1} {y1}L{x2} {y2}" stroke="{c}" stroke-width="{w}"/>'
            f'<path d="M{x2} {y2}L{x2 - 8 * m.cos(a - .4):.1f} {y2 - 8 * m.sin(a - .4):.1f}L{x2 - 8 * m.cos(a + .4):.1f} {y2 - 8 * m.sin(a + .4):.1f}Z" fill="{c}"/>')


# ---------- figures ----------
DIPOLE = fig(340, 170, ''.join(
    f'<path d="M110 85 C{110 + 60} {85 - k * 34}, {230 - 60} {85 - k * 34}, 230 85" fill="none" stroke="{BL}" stroke-opacity=".7" stroke-width="1.6"/>'
    f'<path d="M110 85 C{110 + 60} {85 + k * 34}, {230 - 60} {85 + k * 34}, 230 85" fill="none" stroke="{BL}" stroke-opacity=".7" stroke-width="1.6"/>' for k in (1, 2, 3))
    + '<path d="M110 85H230" stroke="#3b6fe0" stroke-width="1.6"/>' + _charge(110, 85, '+', RD) + _charge(230, 85, '−', BL)
    + _ar(150, 150, 190, 150, OR, 3) + f'<text x="200" y="155" fill="{OR}" font-weight="700">p (from − to +)? No: from −q to +q</text>',
    'Field lines of an electric dipole', 'Field lines leave the positive charge and end on the negative charge. They never cross, and they are closest where the field is strongest.')
DIPOLE = DIPOLE.replace(f'<text x="200" y="155" fill="{OR}" font-weight="700">p (from − to +)? No: from −q to +q</text>', f'<text x="170" y="168" text-anchor="middle" fill="{OR}" font-weight="700" font-size="12">dipole moment p points from −q to +q</text>').replace(_ar(150, 150, 190, 150, OR, 3), _ar(190, 150, 150, 150, OR, 3))

GAUSS = fig(340, 170, f'''<circle cx="110" cy="85" r="60" fill="{BL}" fill-opacity=".08" stroke="{BL}" stroke-width="2" stroke-dasharray="5 4"/>{_charge(110, 85, '+q', RD).replace('font-size="16"', 'font-size="11"')}
''' + ''.join(_ar(110 + 20 * __import__('math').cos(a), 85 + 20 * __import__('math').sin(a), 110 + 78 * __import__('math').cos(a), 85 + 78 * __import__('math').sin(a), OR, 1.6) for a in [i * 0.785 for i in range(8)])
              + f'<g font-size="11"><text x="196" y="50" font-weight="700">Closed surface</text><text x="196" y="70">Total flux out = q/ε₀</text><text x="196" y="92">Same for any shape</text><text x="196" y="108">or size of surface.</text><text x="196" y="132" fill="#6b7394">Charges outside</text><text x="196" y="148" fill="#6b7394">add nothing.</text></g>',
              'Gauss law: flux through a closed surface around a charge', 'Every field line from +q crosses the closed surface once, so the total flux depends only on the charge inside.')

CAP = fig(340, 160, f'''<rect x="90" y="30" width="10" height="100" fill="{RD}"/><rect x="200" y="30" width="10" height="100" fill="{BL}"/>
''' + ''.join(_ar(102, y, 196, y, OR, 1.6) for y in (45, 65, 85, 105, 125)) + f'''<g font-size="12" font-weight="700"><text x="78" y="24" fill="{RD}">+Q</text><text x="196" y="24" fill="{BL}">−Q</text><text x="135" y="150">d</text></g>
<path d="M100 140H200" stroke="currentColor"/><g font-size="12"><text x="230" y="60">E = σ/ε₀ (uniform)</text><text x="230" y="80">V = E d</text><text x="230" y="100" font-weight="700">C = ε₀A / d</text></g>''',
            'Parallel plate capacitor', 'Between the plates the field is uniform and points from + to −. A bigger area or a smaller gap stores more charge for the same voltage.')

DRIFT = fig(340, 140, f'''<rect x="20" y="40" width="300" height="60" rx="30" fill="{BL}" fill-opacity=".08" stroke="{BL}" stroke-width="2"/>
''' + ''.join(f'<circle cx="{x}" cy="{y}" r="5" fill="{OR}"/>' for x, y in [(60, 60), (110, 82), (150, 55), (200, 75), (250, 62), (285, 85)])
             + ''.join(f'<path d="M{x} {y}l{dx} {dy}" stroke="#adb5bd" stroke-width="1.4"/>' for x, y, dx, dy in [(60, 60, 14, 18), (110, 82, 18, -16), (150, 55, -12, 14), (200, 75, 16, 10), (250, 62, -10, -14)])
             + _ar(260, 125, 100, 125, OR, 2.5) + _ar(100, 18, 260, 18, RD, 2.5)
             + f'<g font-size="12" font-weight="700"><text x="120" y="138" fill="{OR}">electrons drift (slowly, ~mm/s)</text><text x="130" y="12" fill="{RD}">E field and current I</text></g>',
             'Electrons drift against the electric field in a wire', 'Electrons move randomly at high speed, but the field adds a small steady drift opposite to E. Current flows in the direction of E.')

WHEAT = fig(340, 200, f'''<g fill="none" stroke="currentColor" stroke-width="2"><path d="M60 100L170 30L280 100L170 170Z"/><path d="M170 30V170"/><path d="M60 100H20V190H320V100H280"/></g>
<rect x="160" y="90" width="20" height="20" fill="#fff" stroke="{OR}" stroke-width="2"/><text x="170" y="105" text-anchor="middle" fill="{OR}" font-weight="700">G</text>
<g font-size="13" font-weight="700"><text x="98" y="56">P</text><text x="232" y="56">Q</text><text x="98" y="150">R</text><text x="232" y="150">S</text><text x="160" y="196">cell</text></g>
<text x="20" y="16" font-size="12">Balanced (no current in G) when P/Q = R/S</text>''',
             'Wheatstone bridge', 'When the galvanometer shows zero, points B and D are at the same potential and P/Q = R/S.')

LORENTZ = fig(340, 170, ''.join(f'<text x="{x}" y="{y}" fill="#adb5bd" font-size="13">×</text>' for x in range(20, 330, 34) for y in range(22, 170, 30))
              + f'<circle cx="170" cy="85" r="55" fill="none" stroke="{OR}" stroke-width="2.4"/>' + _charge(170, 30, '+', RD).replace('r="13"', 'r="10"').replace('font-size="16"', 'font-size="13"')
              + _ar(185, 30, 225, 30, BL, 2.4) + _ar(170, 44, 170, 70, GR, 2.4)
              + f'<g font-size="12" font-weight="700"><text x="230" y="35" fill="{BL}">v</text><text x="178" y="68" fill="{GR}">F = qv × B</text><text x="210" y="165">B into the page (×)</text></g>',
              'A charge moving in a magnetic field goes in a circle', 'The magnetic force is always at right angles to the velocity, so it bends the path into a circle of radius r = mv/(qB) without changing the speed.')

FARADAY = fig(340, 160, f'''<g fill="none" stroke="{BL}" stroke-width="2.4">''' + ''.join(f'<ellipse cx="{x}" cy="80" rx="10" ry="40"/>' for x in range(200, 290, 16)) + f'''</g>
<rect x="40" y="65" width="100" height="30" fill="{RD}"/><rect x="40" y="65" width="50" height="30" fill="{BL}"/><g fill="#fff" font-weight="700"><text x="58" y="86">S</text><text x="108" y="86">N</text></g>
{_ar(150, 50, 185, 50, OR, 2.5)}<text x="140" y="40" fill="{OR}" font-size="12" font-weight="700">magnet moves in</text>
<circle cx="318" cy="40" r="14" fill="#fff" stroke="currentColor" stroke-width="2"/><path d="M318 40l8 -8" stroke="{RD}" stroke-width="2"/>
<text x="20" y="150" font-size="12">Changing flux through the coil → induced emf: ε = −dΦ/dt</text>''',
                'Moving a magnet into a coil induces a current', 'Only a changing flux induces an emf. Holding the magnet still gives no current; moving it faster gives more.')

ACPH = fig(340, 170, plot([(lambda x: __import__('math').sin(x), BL), (lambda x: 0.7 * __import__('math').sin(x - 1.5708), OR)], 0, 12.6, -1.3, 1.3, W=340, H=170) if True else '',
           'Voltage and current in a pure inductor', 'In a pure inductor the current (orange) lags the voltage (blue) by a quarter cycle (π/2). In a capacitor the current leads by π/2.')

EMW = fig(340, 170, f'''<path d="M20 90H330" stroke="currentColor" stroke-opacity=".4"/>
<path d="{'M20 90 ' + ' '.join(f'L{20 + i * 2} {90 - 55 * math.sin(i * 2 * math.pi / 75):.1f}' for i in range(155))}" fill="none" stroke="{RD}" stroke-width="2.4"/>
<path d="{'M20 90 ' + ' '.join(f'L{20 + i * 2 + 18 * math.sin(i * 2 * math.pi / 75):.1f} {90 + 20 * math.sin(i * 2 * math.pi / 75):.1f}' for i in range(155))}" fill="none" stroke="{BL}" stroke-width="2"/>
{_ar(290, 160, 330, 160, 'currentColor', 2)}<g font-size="12" font-weight="700"><text x="30" y="24" fill="{RD}">E (up–down)</text><text x="30" y="150" fill="{BL}">B (in–out, drawn slanted)</text><text x="230" y="155">travels at c</text></g>''',
          'Electromagnetic wave with E and B at right angles', 'E and B oscillate in phase, at right angles to each other and to the direction of travel. In vacuum the wave moves at c = 3 × 10⁸ m/s.')

MIRROR = fig(360, 180, f'''<path d="M10 100H350" stroke="currentColor" stroke-dasharray="3 4"/><path d="M300 20Q270 100 300 180" fill="none" stroke="{BL}" stroke-width="3"/>
<path d="M90 100V50" stroke="{GR}" stroke-width="3"/><path d="M84 56l6-8 6 8" fill="{GR}"/>
<path d="M90 50H290L204 121.7" stroke="{OR}" stroke-width="2" fill="none"/><path d="M90 50L288 120.7H204" stroke="{PK}" stroke-width="2" fill="none"/>
<path d="M204 100V121" stroke="{PU}" stroke-width="3"/><path d="M198 115l6 8 6-8" fill="{PU}"/><g font-size="12" font-weight="700"><circle cx="230" cy="100" r="3"/><text x="226" y="94">F</text><circle cx="170" cy="100" r="3"/><text x="166" y="94">C</text><text x="60" y="40" fill="{GR}">object</text><text x="120" y="160" fill="{PU}">real, inverted, smaller image</text></g>''',
             'Concave mirror ray diagram', 'A ray parallel to the axis reflects through F; a ray through F reflects parallel. With the object beyond C the image is real, inverted and smaller, between F and C.')

YDSE = fig(340, 180, f'''<rect x="80" y="20" width="6" height="60" fill="currentColor"/><rect x="80" y="90" width="6" height="0"/><rect x="80" y="100" width="6" height="60" fill="currentColor"/><rect x="80" y="82" width="6" height="16" fill="currentColor" fill-opacity=".9"/>
''' + ''.join(f'<path d="M86 {y}L300 {90 + k * 22}" stroke="{BL}" stroke-opacity=".25"/>' for y in (80, 100) for k in range(-3, 4))
          + ''.join(f'<rect x="300" y="{90 + k * 22 - 6}" width="22" height="12" fill="{OR}" fill-opacity="{1 if k % 2 == 0 else .0}"/>' for k in range(-3, 4))
          + f'<path d="M300 20V160" stroke="currentColor"/><g font-size="12" font-weight="700"><text x="40" y="94">S₁,S₂</text><text x="120" y="14">screen: bright and dark fringes</text><text x="150" y="176">fringe width β = λD/d</text></g>',
          'Young double slit experiment', 'Light from two narrow slits overlaps. Where path difference is a whole number of wavelengths the waves add (bright fringe); where it is half a wavelength they cancel (dark fringe).')

PHOTO = fig(340, 170, plot([(lambda x: max(0, 0.9 * (x - 4)), BL)], 0, 12, -0.5, 7, W=340, H=170)
            + '<g font-size="12" font-weight="700"><text x="102" y="160">ν₀</text><text x="150" y="40" fill="#3b6fe0">K_max = hν − φ</text><text x="150" y="58">slope = h</text></g>',
            'Maximum kinetic energy of photoelectrons against frequency', 'No electrons come out below the threshold frequency ν₀, however bright the light. Above it, K_max rises in a straight line whose slope is Planck’s constant h.')

BOHR = fig(340, 190, ''.join(f'<circle cx="120" cy="95" r="{r}" fill="none" stroke="currentColor" stroke-opacity=".35"/><text x="{120 + r - 4}" y="91" font-size="11">n={i + 1}</text>' for i, r in enumerate((24, 48, 78)))
            + _charge(120, 95, '+', RD).replace('r="13"', 'r="9"').replace('font-size="16"', 'font-size="12"')
            + f'<circle cx="198" cy="95" r="6" fill="{BL}"/>' + _ar(198, 95, 146, 95, OR, 2) + f'<path d="M150 80q8 -12 16 0t16 0" stroke="{PU}" fill="none" stroke-width="2"/>'
            + f'<g font-size="12"><text x="215" y="45" font-weight="700">Eₙ = −13.6 / n² eV</text><text x="215" y="70">Jump from n=3 to n=1:</text><text x="215" y="88">photon of energy</text><text x="215" y="106">13.6(1 − 1/9) = 12.1 eV</text><text x="215" y="140" fill="{PU}" font-weight="700">hν = Eᵢ − E_f</text></g>',
            'Bohr model of hydrogen with an electron jump', 'The electron can only be in certain orbits. Falling to a lower orbit gives out one photon carrying exactly the energy difference.')

BE = fig(340, 180, plot([(lambda x: 8.8 - 0.0066 * (x - 56) if x > 56 else 8.8 * (1 - math.exp(-x / 10)), BL)], 0, 240, 0, 10, W=340, H=180, grid=20)
          + '<g font-size="12" font-weight="700"><text x="90" y="30" fill="#3b6fe0">peak near Fe-56 (≈ 8.8 MeV)</text><text x="230" y="70">fission →</text><text x="20" y="120">← fusion</text></g>',
          'Binding energy per nucleon against mass number', 'Middle-sized nuclei like iron are the most tightly bound. Heavy nuclei release energy by splitting (fission); very light nuclei release energy by joining (fusion).')

PN = fig(340, 170, f'''<rect x="40" y="40" width="120" height="70" fill="{RD}" fill-opacity=".12" stroke="{RD}"/><rect x="180" y="40" width="120" height="70" fill="{BL}" fill-opacity=".12" stroke="{BL}"/>
<rect x="150" y="40" width="40" height="70" fill="#fab005" fill-opacity=".25"/>''' + ''.join(f'<circle cx="{x}" cy="{y}" r="5" fill="none" stroke="{RD}" stroke-width="1.6"/>' for x in (60, 90, 120) for y in (58, 92))
        + ''.join(f'<circle cx="{x}" cy="{y}" r="5" fill="{BL}"/>' for x in (215, 245, 275) for y in (58, 92))
        + f'<g font-size="12" font-weight="700"><text x="80" y="30" fill="{RD}">p-side (holes)</text><text x="200" y="30" fill="{BL}">n-side (electrons)</text><text x="132" y="130">depletion layer</text><text x="20" y="152" font-weight="400" font-size="11">Forward bias (p to +) narrows the layer: current flows.</text><text x="20" y="167" font-weight="400" font-size="11">Reverse bias widens it: almost no current.</text></g>',
        'p-n junction with depletion layer', 'Near the junction electrons and holes recombine, leaving a thin layer with no free carriers and a built-in barrier.')


# ---------- lessons: slug -> (summary, html) ----------
L12P = {}

L12P['electric-charges-and-fields'] = ('Charges exert forces through an electric field; Coulomb’s law gives the force, and Gauss’s law gives the field quickly for symmetric charge spreads.', lesson(
    'Like charges repel and unlike charges attract with a force F = kq₁q₂/r², and every charge fills the space around it with an electric field E = F/q₀ that pushes on other charges.',
    [p('<b>Charge.</b> Charge comes in two kinds, positive and negative. It is <b>conserved</b> (never created or destroyed in total) and <b>quantised</b>: any charge is a whole-number multiple of e = 1.6 × 10⁻¹⁹ C, so q = ne. Rubbing two bodies only moves electrons from one to the other.'),
     p('<b>Coulomb’s law.</b> Two point charges at distance r push or pull each other with F = (1/4πε₀) q₁q₂/r², where 1/4πε₀ = 9 × 10⁹ N m² C⁻². Double the distance and the force falls to a quarter. In a medium of dielectric constant K the force becomes F/K. With many charges, add the individual forces as vectors (superposition).'),
     p('<b>Electric field.</b> Field E at a point is the force on a small positive test charge divided by its charge: E = F/q₀ (unit N/C). For a point charge E = kq/r², pointing away from a positive charge and towards a negative one. Field lines start on + and end on −, never cross, and crowd together where E is strong.'),
     DIPOLE,
     p('<b>Electric dipole.</b> Two equal and opposite charges ±q a distance 2a apart. Its dipole moment p = q × 2a points from −q to +q. Far away (r ≫ a) the field on the axis is E = 2kp/r³ (along p) and on the equatorial line E = kp/r³ (opposite to p). In a uniform field a dipole feels no net force but a torque τ = p × E, of size pE sin θ, which turns it to line up with the field.'),
     p('<b>Flux and Gauss’s law.</b> Electric flux through an area is Φ = E·A = EA cos θ, roughly the number of field lines crossing it. Gauss’s law: the total flux out of any closed surface equals the charge enclosed divided by ε₀, Φ = q_in/ε₀.'),
     GAUSS,
     p('<b>Using Gauss’s law.</b> Pick a closed surface where E is the same everywhere on it. <i>Infinite line charge</i> (λ C/m): cylinder → E = λ/(2πε₀r). <i>Infinite plane sheet</i> (σ C/m²): pill box → E = σ/(2ε₀), the same at every distance. <i>Thin spherical shell</i> of charge q and radius R: outside E = kq/r² (as if all charge were at the centre); inside E = 0.')],
    ['Charge is conserved and quantised: q = ne.', 'F = kq₁q₂/r², with k = 9 × 10⁹ N m² C⁻²; forces add as vectors.', 'E = F/q₀; for a point charge E = kq/r².', 'Dipole: p = q(2a), axial field 2kp/r³, equatorial field kp/r³, torque τ = pE sin θ.', 'Gauss’s law: Φ = q_in/ε₀ through any closed surface.', 'Line: λ/2πε₀r · Sheet: σ/2ε₀ · Shell: kq/r² outside, 0 inside.'],
    box=['F = kq₁q₂ / r²', 'E = kq / r²', 'τ = pE sin θ, U = −pE cos θ', 'Φ = ∮E·dA = q_in / ε₀'],
    example=('Two charges +2 μC and −2 μC are 6 cm apart. Find the dipole moment and the field at a point 30 cm away on the axis.', 'p = q × 2a = 2 × 10⁻⁶ × 0.06 = 1.2 × 10⁻⁷ C m.', 'r = 0.30 m is much larger than a = 0.03 m, so use the short-dipole formula.', 'E = 2kp/r³ = 2 × 9 × 10⁹ × 1.2 × 10⁻⁷ / 0.027 = 8.0 × 10⁴ N/C, along p.'),
    mistakes=['Dipole moment points from −q to +q, not the other way.', 'For a plane sheet E does not depend on distance, so do not divide by r².', 'Gauss’s law counts only the charge inside the surface; charges outside change E on the surface but not the total flux.']))

L12P['electrostatic-potential-and-capacitance'] = ('Potential is energy per unit charge; capacitors store charge and energy, and their capacitance depends only on their shape and the material between the plates.', lesson(
    'Electric potential V is the work done per unit charge to bring a charge from infinity, and a capacitor stores charge Q = CV with energy ½CV².',
    [p('<b>Potential and potential difference.</b> Moving a charge against the field takes work. Potential V = W/q (unit volt = J/C). For a point charge V = kq/r, a scalar, so for many charges you simply add the values with their signs. The potential difference between two points is V_A − V_B = work per unit charge from B to A.'),
     p('<b>Field and potential.</b> The field points the way V falls fastest: E = −dV/dr. In a uniform field E = V/d. <b>Equipotential surfaces</b> join points at the same V; field lines cut them at right angles, and no work is done moving a charge along one.'),
     p('<b>Potential energy.</b> Two charges: U = kq₁q₂/r. A dipole in a uniform field: U = −pE cos θ, lowest when the dipole lines up with the field.'),
     p('<b>Conductors.</b> In electrostatics the field inside a conductor is zero, all excess charge sits on the outer surface, the surface is an equipotential, and the field just outside is σ/ε₀, at right angles to the surface. This is why a metal cage shields what is inside (electrostatic shielding).'),
     CAP,
     p('<b>Capacitors.</b> Two conductors with charges +Q and −Q. Capacitance C = Q/V (unit farad). Parallel plates: C = ε₀A/d. A dielectric of constant K between the plates multiplies C by K, because its molecules polarise and weaken the field inside.'),
     p('<b>Combining capacitors.</b> <i>Series</i> (same Q on each): 1/C = 1/C₁ + 1/C₂ + …, so the total is smaller than the smallest. <i>Parallel</i> (same V across each): C = C₁ + C₂ + …'),
     p('<b>Energy stored.</b> U = ½CV² = Q²/2C = ½QV. The energy lives in the field between the plates, with energy density u = ½ε₀E².')],
    ['V = kq/r for a point charge; potentials add as numbers.', 'E = −dV/dr; in a uniform field E = V/d.', 'Field lines are perpendicular to equipotentials.', 'Inside a conductor E = 0; charge lives on the surface.', 'C = ε₀A/d, multiplied by K with a dielectric.', 'Series: 1/C adds; parallel: C adds. U = ½CV².'],
    box=['V = kq / r,  U = kq₁q₂ / r', 'C = Q / V = Kε₀A / d', 'Series 1/C = Σ1/Cᵢ · Parallel C = ΣCᵢ', 'U = ½CV² = Q² / 2C'],
    example=('Capacitors of 2 μF and 3 μF are joined in series across 10 V. Find the total capacitance, the charge and the energy stored.', '1/C = 1/2 + 1/3 = 5/6, so C = 1.2 μF.', 'Q = CV = 1.2 × 10⁻⁶ × 10 = 1.2 × 10⁻⁵ C (the same on both).', 'U = ½CV² = ½ × 1.2 × 10⁻⁶ × 100 = 6 × 10⁻⁵ J.'),
    mistakes=['Series capacitors combine like parallel resistors, and parallel capacitors like series resistors. Do not mix them up.', 'Potential is a scalar: add with signs, do not use vector addition.', 'A battery kept connected holds V fixed; a disconnected capacitor holds Q fixed. Inserting a dielectric changes different quantities in each case.']))

L12P['current-electricity'] = ('Current is the flow of charge; Ohm’s law, resistivity and Kirchhoff’s rules let you work out the current and voltage anywhere in a circuit.', lesson(
    'A potential difference makes charges drift through a conductor; the current I = V/R depends on the resistance, and Kirchhoff’s rules solve any network.',
    [p('<b>Current and drift.</b> Current I = dq/dt (ampere). In a metal, free electrons move randomly at about 10⁵ m/s, but an electric field adds a slow drift v_d of about a millimetre per second against E. Then I = neAv_d, where n is the number of free electrons per m³ and A the cross-section.'),
     DRIFT,
     p('<b>Ohm’s law and resistivity.</b> For a metal at constant temperature V = IR. Resistance R = ρl/A, where the resistivity ρ is a property of the material. ρ = m/(ne²τ), where τ is the average time between collisions. For metals ρ rises with temperature: ρ_T = ρ₀[1 + α(T − T₀)]. Current density j = I/A = σE, where σ = 1/ρ is conductivity.'),
     p('<b>Power.</b> Electrical power P = VI = I²R = V²/R. This heat is why wires warm up and why power lines use high voltage and low current.'),
     p('<b>Cells.</b> A cell has emf ε and internal resistance r. With an external resistor R: I = ε/(R + r), and the terminal voltage V = ε − Ir is less than ε while current flows. Cells in series: emfs and internal resistances add. n identical cells in parallel: emf stays ε, internal resistance becomes r/n.'),
     p('<b>Kirchhoff’s rules.</b> <i>Junction rule</i>: the current going into a junction equals the current coming out (charge is conserved). <i>Loop rule</i>: around any closed loop the sum of emfs equals the sum of IR drops (energy is conserved).'),
     WHEAT,
     p('<b>Wheatstone bridge and meter bridge.</b> Four resistors in a diamond with a galvanometer across the middle. The bridge is balanced, with no current through G, when P/Q = R/S. A meter bridge uses a 1 m wire as P and Q: at the balance length l, R/S = l/(100 − l).')],
    ['I = neAv_d; drift speed is tiny, but the field travels almost at light speed.', 'R = ρl/A; ρ rises with temperature for metals.', 'P = VI = I²R = V²/R.', 'Terminal voltage V = ε − Ir.', 'Junction rule (charge) and loop rule (energy).', 'Balanced bridge: P/Q = R/S.'],
    box=['I = neAv_d', 'R = ρl / A,  ρ = m / ne²τ', 'I = ε / (R + r)', 'Series R = ΣRᵢ · Parallel 1/R = Σ1/Rᵢ'],
    example=('A cell of emf 2 V and internal resistance 0.5 Ω is connected to a 3.5 Ω resistor. Find the current and the terminal voltage.', 'I = ε/(R + r) = 2/(3.5 + 0.5) = 0.5 A.', 'V = ε − Ir = 2 − 0.5 × 0.5 = 1.75 V.', 'Check: V = IR = 0.5 × 3.5 = 1.75 V ✓.'),
    mistakes=['Stretching a wire to n times its length makes the resistance n² times (the area also shrinks).', 'Terminal voltage equals emf only when no current flows.', 'In the loop rule, a resistor crossed in the direction of current gives −IR.']))

L12P['moving-charges-and-magnetism'] = ('Moving charges and currents make magnetic fields, and magnetic fields push on moving charges and currents.', lesson(
    'A magnetic field exerts a force F = qv × B on a moving charge, and currents produce magnetic fields given by the Biot–Savart and Ampère laws.',
    [p('<b>Lorentz force.</b> A charge q moving with velocity v in a magnetic field B feels F = q(v × B), of size qvB sin θ. It is zero along B, largest at right angles, and always perpendicular to v, so it changes direction but never speed: magnetic forces do no work. With an electric field too, F = q(E + v × B).'),
     LORENTZ,
     p('<b>Circular motion.</b> If v ⟂ B, qvB = mv²/r, so r = mv/(qB) and the time for one turn T = 2πm/(qB) does not depend on speed. The <b>cyclotron</b> uses this: the frequency ν = qB/(2πm) stays fixed while the particle spirals outward gaining energy. If v has a part along B the path is a helix.'),
     p('<b>Force on a wire.</b> A straight wire of length l carrying current I in field B: F = I(l × B) = BIl sin θ. Use Fleming’s left-hand rule for the direction.'),
     p('<b>Biot–Savart law.</b> A small current element I dl makes dB = (μ₀/4π) I dl × r̂ / r², with μ₀ = 4π × 10⁻⁷ T m A⁻¹. Results: centre of a circular loop B = μ₀I/(2R); on its axis B = μ₀IR²/[2(R² + x²)^(3/2)].'),
     p('<b>Ampère’s circuital law.</b> ∮B·dl = μ₀I_enclosed. Long straight wire: B = μ₀I/(2πr), in circles round the wire (right-hand grip rule). Long solenoid with n turns per metre: B = μ₀nI inside, uniform, and almost zero outside. Toroid: B = μ₀NI/(2πr) inside the core.'),
     p('<b>Parallel wires.</b> Currents in the same direction attract, opposite directions repel, with force per metre F/l = μ₀I₁I₂/(2πd). This defines the ampere.'),
     p('<b>Current loop and galvanometer.</b> A loop of area A, N turns, in field B feels a torque τ = NIAB sin θ; it behaves like a magnetic dipole of moment m = NIA. A moving-coil galvanometer uses a radial field so deflection is proportional to current. Shunt (small resistance in parallel) → ammeter; large resistance in series → voltmeter.')],
    ['F = q(v × B); magnetic force does no work.', 'r = mv/qB, T = 2πm/qB (independent of speed).', 'F = BIl sin θ on a wire.', 'Loop centre: μ₀I/2R · Straight wire: μ₀I/2πr · Solenoid: μ₀nI.', 'Like currents attract.', 'Torque on a loop τ = NIAB sin θ; m = NIA.'],
    box=['F = qvB sin θ,  r = mv / qB', 'B_wire = μ₀I / 2πr', 'B_solenoid = μ₀nI', 'τ = NIAB sin θ'],
    example=('A proton (m = 1.67 × 10⁻²⁷ kg) moves at 2 × 10⁶ m/s at right angles to a 0.5 T field. Find the radius of its path.', 'r = mv/(qB).', '= 1.67 × 10⁻²⁷ × 2 × 10⁶ / (1.6 × 10⁻¹⁹ × 0.5).', '= 3.34 × 10⁻²¹ / 8 × 10⁻²⁰ ≈ 0.042 m, about 4.2 cm.'),
    mistakes=['For an electron (negative charge) the force is opposite to what v × B gives.', 'A magnetic field cannot change the kinetic energy of a charge.', 'μ₀I/2R is for the centre of a loop; μ₀I/2πr is for a long straight wire.']))

L12P['magnetism-and-matter'] = ('Magnets behave like magnetic dipoles; materials respond to a magnetic field as diamagnetic, paramagnetic or ferromagnetic.', lesson(
    'A bar magnet is a magnetic dipole of moment m, and materials are classed by how strongly their atoms line up with an applied field.',
    [p('<b>Bar magnet as a dipole.</b> A bar magnet acts like a current loop: its field far away looks like that of an electric dipole with p replaced by m and 1/4πε₀ by μ₀/4π. Axial field B = μ₀2m/(4πr³); equatorial field B = μ₀m/(4πr³). Magnetic poles always come in pairs: cutting a magnet gives two smaller magnets. Gauss’s law for magnetism: total magnetic flux out of any closed surface is zero.'),
     p('<b>Dipole in a field.</b> Torque τ = m × B (size mB sin θ) and energy U = −m·B. A freely suspended magnet oscillates about the field with period T = 2π√(I/mB).'),
     p('<b>Earth’s magnetism.</b> Earth behaves like a huge dipole whose south pole points roughly to geographic north. At any place: <i>declination</i> is the angle between true north and magnetic north; <i>inclination</i> (dip) is the angle the field makes with the horizontal; horizontal component B_H = B cos I.'),
     p('<b>Magnetisation.</b> Magnetisation M is the magnetic moment per unit volume. Magnetic intensity H = B/μ₀ − M, and M = χH, where χ is the susceptibility. Then B = μ₀(1 + χ)H = μH, with relative permeability μ_r = 1 + χ.'),
     p('<b>Kinds of materials.</b> <i>Diamagnetic</i> (χ small and negative, e.g. copper, water, bismuth): weakly pushed out of strong fields; superconductors are perfect diamagnets. <i>Paramagnetic</i> (χ small and positive, e.g. aluminium, oxygen): weakly pulled in; χ falls with temperature (Curie’s law χ = C/T). <i>Ferromagnetic</i> (χ very large, e.g. iron, nickel, cobalt): domains line up strongly; above the Curie temperature they turn paramagnetic.'),
     p('<b>Hysteresis.</b> Taking iron round a cycle of H gives a loop of B against H. Retentivity is the B left at H = 0; coercivity is the reverse H needed to remove it. Permanent magnets need high retentivity and coercivity (steel); transformer cores need a thin loop (soft iron) to waste little energy.')],
    ['Bar magnet = magnetic dipole; no isolated poles.', 'τ = mB sin θ, U = −mB cos θ.', 'Declination, dip and B_H = B cos I describe Earth’s field.', 'B = μ₀(H + M), M = χH, μ_r = 1 + χ.', 'Dia: χ < 0 · Para: small χ > 0 · Ferro: χ ≫ 1.', 'Curie’s law χ = C/T for paramagnets.'],
    box=['B_axial = μ₀2m / 4πr³', 'U = −mB cos θ', 'μ_r = 1 + χ', 'χ = C / T (paramagnetic)'],
    example=('A magnet of moment 0.5 J/T sits in a uniform 0.2 T field at 30° to it. Find the torque and the work needed to turn it from 0° to 90°.', 'τ = mB sin θ = 0.5 × 0.2 × 0.5 = 0.05 N m.', 'W = U(90°) − U(0°) = (−mB cos 90°) − (−mB cos 0°) = mB.', 'W = 0.5 × 0.2 = 0.1 J.'),
    mistakes=['The geographic north pole is near Earth’s magnetic south pole.', 'Diamagnetism is present in all materials but is masked in para and ferro materials.', 'Soft iron is easy to magnetise and demagnetise; that is why it is used in cores, not for permanent magnets.']))

L12P['electromagnetic-induction'] = ('A changing magnetic flux through a circuit induces an emf (Faraday), in a direction that opposes the change (Lenz).', lesson(
    'Whenever the magnetic flux through a circuit changes, an emf ε = −dΦ/dt is induced, and the induced current opposes the change that caused it.',
    [p('<b>Magnetic flux.</b> Φ = B·A = BA cos θ (weber). Flux changes if B changes, if the area changes, or if the angle changes (rotation).'),
     FARADAY,
     p('<b>Faraday’s law.</b> Induced emf ε = −N dΦ/dt for a coil of N turns. <b>Lenz’s law</b> gives the minus sign: the induced current flows so as to oppose the change in flux. Push a north pole into a coil and the near face becomes a north pole to push back. This is energy conservation: you must do work to keep the magnet moving.'),
     p('<b>Motional emf.</b> A rod of length l moving at speed v at right angles to B has emf ε = Blv between its ends. Force on the free charges, qvB, pushes them along the rod.'),
     p('<b>Eddy currents.</b> Changing flux in a solid metal piece sets up swirling currents that heat it and oppose motion. Useful in magnetic braking, induction furnaces and damping of meters; unwanted in transformer cores, so cores are laminated.'),
     p('<b>Self-inductance.</b> A coil’s own changing current changes its flux: ε = −L dI/dt. For a long solenoid L = μ₀n²Al. Energy stored U = ½LI². An inductor resists changes in current, like inertia.'),
     p('<b>Mutual inductance.</b> Current change in one coil induces emf in a nearby coil: ε₂ = −M dI₁/dt. This is how transformers work.'),
     p('<b>AC generator.</b> A coil of N turns, area A, rotating at angular speed ω in field B: Φ = NBA cos ωt, so ε = NBAω sin ωt, with peak ε₀ = NBAω.')],
    ['Φ = BA cos θ.', 'ε = −N dΦ/dt; Lenz’s law gives the direction.', 'Motional emf ε = Blv.', 'ε = −L dI/dt; U = ½LI².', 'Mutual inductance links two coils.', 'Generator: ε = NBAω sin ωt.'],
    box=['ε = −N dΦ / dt', 'ε = Blv', 'L = μ₀n²Al,  U = ½LI²', 'ε₀ = NBAω'],
    example=('A 50-turn coil of area 0.02 m² sits at right angles to a field that falls from 0.4 T to 0 in 0.1 s. Find the average emf.', 'Change in flux per turn = (0 − 0.4) × 0.02 = −0.008 Wb.', 'ε = −N ΔΦ/Δt = −50 × (−0.008)/0.1.', 'ε = 4 V.'),
    mistakes=['A steady flux, however large, induces nothing; only change matters.', 'Lenz’s law opposes the change in flux, not the flux itself.', 'In ε = Blv, v must be the velocity component perpendicular to both l and B.']))

L12P['alternating-current'] = ('Alternating current changes direction regularly; resistors, inductors and capacitors respond differently, and transformers change AC voltages.', lesson(
    'An AC voltage v = v_m sin ωt drives current through R, L and C with different phase shifts; together they set the impedance and allow resonance.',
    [p('<b>AC and rms values.</b> v = v_m sin ωt. The average over a cycle is zero, so we use rms values: I_rms = I_m/√2, V_rms = V_m/√2. Household 230 V is an rms value; the peak is about 325 V.'),
     p('<b>Resistor.</b> Current and voltage are in phase; P = V_rms I_rms.'),
     p('<b>Inductor.</b> Reactance X_L = ωL. Current lags voltage by π/2. Average power is zero: energy goes in and comes back each cycle.'),
     ACPH,
     p('<b>Capacitor.</b> Reactance X_C = 1/(ωC). Current leads voltage by π/2. Average power is zero. A capacitor blocks DC (ω = 0) and passes high frequencies easily.'),
     p('<b>Series LCR circuit.</b> Impedance Z = √(R² + (X_L − X_C)²) and I_m = V_m/Z. The phase angle tan φ = (X_L − X_C)/R. Draw it as a phasor diagram: V_R along I, V_L ahead by 90°, V_C behind by 90°.'),
     p('<b>Resonance.</b> When X_L = X_C, Z = R is smallest and current is largest. This happens at ω₀ = 1/√(LC). The sharpness of the peak is the quality factor Q = ω₀L/R. Radio tuning uses this.'),
     p('<b>Power.</b> Average power P = V_rms I_rms cos φ; cos φ is the power factor (1 for pure R, 0 for pure L or C). Wattless current is the part with cos φ = 0.'),
     p('<b>Transformer.</b> Two coils on one iron core. V_s/V_p = N_s/N_p, and for an ideal transformer I_p V_p = I_s V_s. A step-up transformer raises voltage and lowers current, which cuts I²R losses on power lines. Real losses: flux leakage, winding resistance, eddy currents (cut by laminating) and hysteresis.')],
    ['I_rms = I_m/√2.', 'R: in phase · L: current lags π/2 · C: current leads π/2.', 'X_L = ωL, X_C = 1/ωC.', 'Z = √(R² + (X_L − X_C)²).', 'Resonance at ω₀ = 1/√LC; Q = ω₀L/R.', 'P = V_rms I_rms cos φ; V_s/V_p = N_s/N_p.'],
    box=['X_L = ωL,  X_C = 1/ωC', 'Z = √(R² + (X_L − X_C)²)', 'ω₀ = 1/√(LC)', 'P = V_rms I_rms cos φ'],
    example=('A series circuit has R = 30 Ω, X_L = 80 Ω and X_C = 40 Ω on a 220 V rms supply. Find Z, I_rms and the power factor.', 'Z = √(30² + (80 − 40)²) = √(900 + 1600) = 50 Ω.', 'I_rms = 220/50 = 4.4 A.', 'cos φ = R/Z = 30/50 = 0.6.'),
    mistakes=['Do not add R, X_L and X_C directly; use Z = √(R² + (X_L − X_C)²).', 'Meters read rms values, not peak values.', 'A transformer does not work on steady DC.']))

L12P['electromagnetic-waves'] = ('Changing electric and magnetic fields create each other and travel as electromagnetic waves at the speed of light.', lesson(
    'A changing electric field makes a magnetic field (displacement current) and vice versa, so the fields travel together as a wave at c = 1/√(μ₀ε₀).',
    [p('<b>Displacement current.</b> While a capacitor charges, no charge crosses the gap, yet a magnetic field exists there. Maxwell explained it with a displacement current i_d = ε₀ dΦ_E/dt. Ampère’s law becomes ∮B·dl = μ₀(i_c + i_d).'),
     EMW,
     p('<b>The wave.</b> In an EM wave E and B oscillate in phase, at right angles to each other and to the direction of travel: they are transverse. Speed in vacuum c = 1/√(μ₀ε₀) ≈ 3 × 10⁸ m/s, and E₀/B₀ = c. They need no medium and are made by accelerated charges.'),
     p('<b>Energy and momentum.</b> EM waves carry energy and momentum, and exert radiation pressure. Energy is shared equally between the E and B fields.'),
     p('<b>The spectrum</b> (increasing frequency, decreasing wavelength):'),
     T([['Radio', '> 0.1 m', 'Broadcasting, mobile phones'], ['Microwaves', '1 mm – 0.1 m', 'Radar, microwave ovens'], ['Infrared', '700 nm – 1 mm', 'Heat, remote controls, night vision'], ['Visible', '400 – 700 nm', 'Sight'], ['Ultraviolet', '1 – 400 nm', 'Sterilising; ozone absorbs most'], ['X-rays', '~0.01 – 10 nm', 'Medical imaging'], ['Gamma rays', '< 0.01 nm', 'Nuclear reactions; cancer treatment']], ['Type', 'Wavelength (approx.)', 'Use or source'])],
    ['i_d = ε₀ dΦ_E/dt completes Ampère’s law.', 'E ⟂ B ⟂ direction of travel; transverse waves.', 'c = 1/√(μ₀ε₀); E₀ = cB₀.', 'Made by accelerating charges; need no medium.', 'Spectrum: radio, micro, IR, visible, UV, X, gamma.'],
    box=['c = 1 / √(μ₀ε₀)', 'E₀ / B₀ = c', 'c = νλ'],
    example=('The magnetic field of a wave in vacuum has amplitude 2 × 10⁻⁸ T. Find the electric field amplitude.', 'E₀ = cB₀.', '= 3 × 10⁸ × 2 × 10⁻⁸.', '= 6 V/m.'),
    mistakes=['All EM waves travel at the same speed in vacuum; frequency, not speed, sets their type.', 'Sound is not an EM wave.', 'Higher frequency means shorter wavelength and more energy per photon.']))

L12P['ray-optics-and-optical-instruments'] = ('Light travels in straight lines and bends at surfaces; mirror, lens and prism formulas predict images, and instruments combine lenses to see small or distant things.', lesson(
    'Mirrors reflect and lenses refract light to form images that obey 1/v + 1/u = 1/f (mirror) and 1/v − 1/u = 1/f (lens), with the Cartesian sign convention.',
    [p('<b>Sign convention.</b> Measure distances from the pole or optical centre. Along the incident light is positive, against it negative; above the axis positive. For a concave mirror f is negative; for a convex lens f is positive.'),
     MIRROR,
     p('<b>Mirrors.</b> f = R/2. Mirror formula 1/v + 1/u = 1/f; magnification m = −v/u. A concave mirror gives a real inverted image unless the object is inside F (then virtual, upright, enlarged: shaving mirror). A convex mirror always gives a small upright virtual image (rear-view mirror).'),
     p('<b>Refraction.</b> Snell’s law n₁ sin i = n₂ sin r. Real depth/apparent depth = n. <b>Total internal reflection</b> happens when light goes from denser to rarer and the angle exceeds the critical angle, where sin C = 1/n. Used in optical fibres, diamonds and prisms.'),
     p('<b>Lenses.</b> Lens maker’s formula 1/f = (n − 1)(1/R₁ − 1/R₂). Lens formula 1/v − 1/u = 1/f; m = v/u. Power P = 1/f (f in metres), unit dioptre. Lenses in contact: P = P₁ + P₂.'),
     p('<b>Prism.</b> A + δ = i + e and r₁ + r₂ = A. At minimum deviation r₁ = r₂ = A/2 and n = sin((A + δ_m)/2)/sin(A/2). White light splits into colours (dispersion) because n is larger for violet than for red.'),
     p('<b>Instruments.</b> Simple microscope: m = 1 + D/f (image at D = 25 cm). Compound microscope: m ≈ (L/f_o)(D/f_e), with a short-focus objective. Astronomical telescope: m = f_o/f_e in normal adjustment, length f_o + f_e; a large objective gathers more light and resolves finer detail. Reflecting telescopes use a mirror to avoid chromatic aberration.')],
    ['Use the Cartesian sign convention throughout.', 'Mirror: 1/v + 1/u = 1/f, m = −v/u, f = R/2.', 'Lens: 1/v − 1/u = 1/f, m = v/u, P = 1/f.', 'sin C = 1/n for total internal reflection.', 'Prism: n = sin((A + δ_m)/2)/sin(A/2).', 'Telescope m = f_o/f_e; microscope m ≈ (L/f_o)(D/f_e).'],
    box=['1/v + 1/u = 1/f (mirror)', '1/v − 1/u = 1/f (lens)', '1/f = (n − 1)(1/R₁ − 1/R₂)', 'sin C = 1/n'],
    example=('An object is 30 cm in front of a convex lens of focal length 20 cm. Find the image position and magnification.', 'u = −30 cm, f = +20 cm. 1/v = 1/f + 1/u = 1/20 − 1/30 = 1/60.', 'v = +60 cm: real image 60 cm behind the lens.', 'm = v/u = 60/(−30) = −2: inverted and twice the size.'),
    mistakes=['Forgetting that u is negative for a real object.', 'The mirror formula has +1/u and the lens formula −1/u.', 'Total internal reflection is impossible going from rarer to denser.']))

L12P['wave-optics'] = ('Light is a wave: Huygens’ principle explains reflection and refraction, and wave overlap gives interference, diffraction and polarisation.', lesson(
    'Treating light as a wave explains how two light beams can add to brightness or cancel to darkness (interference), spread round edges (diffraction) and vibrate in one plane (polarisation).',
    [p('<b>Huygens’ principle.</b> Every point on a wavefront acts as a source of secondary wavelets; the new wavefront is the surface touching them all. This gives the laws of reflection and refraction, and shows light travels slower in a denser medium (v = c/n).'),
     p('<b>Coherent sources and interference.</b> Two sources with a fixed phase difference are coherent. Where waves meet with path difference nλ they add (bright); with (n + ½)λ they cancel (dark). Resultant intensity I = I₁ + I₂ + 2√(I₁I₂) cos φ.'),
     YDSE,
     p('<b>Young’s double slit.</b> Slits a distance d apart, screen at distance D. Bright fringes at y = nλD/d, dark between them, fringe width β = λD/d. Fringe width grows with λ and D and shrinks as the slits move apart. In water all fringes shrink by the factor n.'),
     p('<b>Single-slit diffraction.</b> Light through one slit of width a spreads out: a wide central bright band, with minima where a sin θ = nλ. Angular width of the central maximum = 2λ/a. Narrower slit, wider pattern.'),
     p('<b>Resolving power.</b> Diffraction blurs images, setting a limit on how close two points can be and still be seen apart. A telescope’s limit is about 1.22λ/D; bigger lenses resolve better.'),
     p('<b>Polarisation.</b> Light waves are transverse, so their vibrations can be confined to one plane. A polaroid lets through only one direction. Malus’s law: I = I₀ cos² θ for polarised light through an analyser at angle θ. Unpolarised light through one polaroid loses half its intensity. Reflected light is fully polarised at Brewster’s angle, where tan i_B = n.')],
    ['Huygens: each point of a wavefront is a new source.', 'Bright: path difference nλ; dark: (n + ½)λ.', 'Fringe width β = λD/d.', 'Single slit minima: a sin θ = nλ; central width 2λ/a.', 'Malus: I = I₀ cos² θ.', 'Brewster: tan i_B = n.'],
    box=['β = λD / d', 'a sin θ = nλ (minima)', 'I = I₀ cos² θ', 'tan i_B = n'],
    example=('In a double-slit experiment λ = 600 nm, d = 0.3 mm and D = 1.5 m. Find the fringe width.', 'β = λD/d.', '= 600 × 10⁻⁹ × 1.5 / 0.3 × 10⁻³.', '= 3 × 10⁻³ m = 3 mm.'),
    mistakes=['Two separate bulbs are not coherent and give no steady fringes.', 'In single-slit diffraction a sin θ = nλ gives dark bands, the opposite of double-slit bright fringes.', 'Unpolarised light through a polaroid halves in intensity; it does not follow cos² θ.']))

L12P['dual-nature-of-radiation-and-matter'] = ('Light behaves as particles (photons) in the photoelectric effect, and particles like electrons behave as waves.', lesson(
    'Light arrives in packets of energy hν that can knock electrons out of metals, and every moving particle has a de Broglie wavelength λ = h/p.',
    [p('<b>Electron emission.</b> Electrons can be freed from a metal by heat (thermionic), strong fields (field emission) or light (photoelectric). The minimum energy needed is the work function φ.'),
     p('<b>Photoelectric observations.</b> (1) Below a threshold frequency ν₀ no electrons come out, however bright the light. (2) Above ν₀ emission is instant. (3) The photocurrent is proportional to intensity. (4) The maximum kinetic energy depends on frequency, not intensity. The stopping potential V₀ is the reverse voltage that just stops the fastest electrons: eV₀ = K_max.'),
     PHOTO,
     p('<b>Einstein’s equation.</b> Light is a stream of photons of energy E = hν and momentum p = h/λ. One photon gives all its energy to one electron: K_max = hν − φ, or eV₀ = h(ν − ν₀). Brighter light means more photons (more electrons), not more energetic ones. Wave theory could not explain the threshold or the instant emission.'),
     p('<b>de Broglie waves.</b> A particle of momentum p has wavelength λ = h/p = h/mv. For an electron accelerated through V volts, λ = h/√(2meV) ≈ 1.227/√V nm. Ordinary objects have unmeasurably tiny wavelengths; electrons have wavelengths like X-rays, which is why electron microscopes see fine detail.'),
     p('<b>Davisson–Germer experiment.</b> Electrons of 54 eV scattered from a nickel crystal showed a strong peak at 50°, exactly like X-ray diffraction, confirming λ = h/p for electrons.')],
    ['Work function φ is the minimum energy to free an electron.', 'Threshold frequency ν₀ = φ/h.', 'K_max = hν − φ = eV₀.', 'Intensity controls the number of electrons; frequency controls their energy.', 'λ = h/p; for electrons λ ≈ 1.227/√V nm.'],
    box=['E = hν = hc / λ', 'K_max = hν − φ = eV₀', 'λ = h / p = h / √(2mK)'],
    example=('Light of wavelength 400 nm falls on a metal of work function 2.0 eV. Find the maximum kinetic energy and stopping potential (hc = 1240 eV nm).', 'Photon energy = 1240/400 = 3.1 eV.', 'K_max = 3.1 − 2.0 = 1.1 eV.', 'Stopping potential V₀ = 1.1 V.'),
    mistakes=['Increasing intensity does not raise K_max or the stopping potential.', 'K_max is the maximum; most electrons come out with less.', 'In λ = h/p use momentum, not kinetic energy, directly.']))

L12P['atoms'] = ('Rutherford found the nucleus; Bohr’s model explains the hydrogen spectrum with fixed energy levels.', lesson(
    'An atom has a tiny heavy nucleus with electrons in fixed energy levels; jumps between levels give out or take in light of exact frequencies.',
    [p('<b>Rutherford’s experiment.</b> Alpha particles fired at thin gold foil mostly went straight through, but a few bounced back. So nearly all the mass and positive charge is in a tiny nucleus about 10⁻¹⁵ m across, while the atom is about 10⁻¹⁰ m. The distance of closest approach is where all the alpha’s kinetic energy becomes potential energy: K = k(2e)(Ze)/r₀. The impact parameter sets the scattering angle.'),
     p('<b>Problem with Rutherford’s model.</b> An orbiting electron accelerates, so classical physics says it should radiate, spiral in, and give a continuous spectrum. Real atoms are stable and give line spectra.'),
     BOHR,
     p('<b>Bohr’s postulates.</b> (1) Electrons move in certain stable orbits without radiating. (2) Allowed orbits have angular momentum mvr = nh/2π. (3) A jump between orbits gives out or takes in one photon with hν = E_i − E_f.'),
     p('<b>Results for hydrogen.</b> rₙ = 0.53 n² Å; vₙ ∝ 1/n; Eₙ = −13.6/n² eV. Ground state −13.6 eV, so ionisation energy is 13.6 eV. The negative sign means the electron is bound.'),
     p('<b>Spectral series.</b> 1/λ = R(1/n_f² − 1/n_i²), R = 1.097 × 10⁷ m⁻¹. Lyman (n_f = 1, ultraviolet), Balmer (n_f = 2, visible), Paschen (3), Brackett (4), Pfund (5) (infrared). de Broglie’s picture: allowed orbits fit a whole number of electron waves, 2πr = nλ. Bohr’s model works only for one-electron atoms.')],
    ['Nucleus is about 10⁻¹⁵ m; atom about 10⁻¹⁰ m.', 'mvr = nh/2π.', 'rₙ = 0.53n² Å; Eₙ = −13.6/n² eV.', 'hν = E_i − E_f.', 'Lyman UV, Balmer visible, the rest infrared.'],
    box=['Eₙ = −13.6 / n² eV', 'rₙ = 0.53 n² Å', '1/λ = R(1/n_f² − 1/n_i²)'],
    example=('Find the wavelength of light given out when hydrogen’s electron falls from n = 3 to n = 2.', 'ΔE = 13.6(1/4 − 1/9) = 13.6 × 5/36 = 1.89 eV.', 'λ = 1240/1.89 ≈ 656 nm.', 'This is the red Hα line of the Balmer series.'),
    mistakes=['Energy levels get closer together as n rises; they are not equally spaced.', 'Kinetic energy = −total energy in the Bohr model; potential energy = 2 × total energy.', 'Balmer lines end on n = 2, not start there.']))

L12P['nuclei'] = ('A nucleus is held by the strong nuclear force; its mass defect gives the binding energy, and fission and fusion release energy.', lesson(
    'The mass of a nucleus is less than the mass of its parts; this mass defect, through E = mc², is the binding energy that holds the nucleus together.',
    [p('<b>Make-up and size.</b> A nucleus has Z protons and N neutrons; A = Z + N. Isotopes share Z, isobars share A, isotones share N. Radius R = R₀A^(1/3), with R₀ ≈ 1.2 fm, so all nuclei have about the same density, about 2.3 × 10¹⁷ kg/m³. Masses are given in atomic mass units: 1 u = 1.66 × 10⁻²⁷ kg ≈ 931.5 MeV/c².'),
     p('<b>Mass defect and binding energy.</b> Δm = [Zm_p + Nm_n] − M_nucleus. Binding energy E_b = Δm c² (MeV = Δm in u × 931.5). Binding energy per nucleon tells how tightly bound a nucleus is.'),
     BE,
     p('<b>Binding energy curve.</b> E_b/A rises quickly for light nuclei, peaks around 8.75 MeV near A = 56 (iron) and falls slowly for heavy nuclei. The flat middle shows the nuclear force is short-ranged and saturates: each nucleon pulls only on its near neighbours.'),
     p('<b>Nuclear force.</b> Much stronger than the electric force over about 2–3 fm, almost nothing beyond; attractive but strongly repulsive below about 0.8 fm; the same for protons and neutrons.'),
     p('<b>Fission and fusion.</b> Fission: a heavy nucleus like U-235 absorbs a neutron and splits into two medium nuclei plus 2–3 neutrons, releasing about 200 MeV. Those neutrons can cause a chain reaction (controlled in reactors with moderators and control rods). Fusion: light nuclei join, as in the Sun where hydrogen becomes helium; it needs millions of degrees to overcome repulsion.'),
     p('<b>Radioactivity</b> (no longer in the NCERT chapter, but Kerala and entrance exams still use it). Decay law N = N₀e^(−λt); half-life T½ = 0.693/λ. Alpha, beta and gamma decays change Z and A in known ways.')],
    ['A = Z + N; R = R₀A^(1/3); nuclear density is constant.', '1 u = 931.5 MeV/c².', 'E_b = Δm c².', 'E_b/A peaks near iron (≈ 8.75 MeV).', 'Fission splits heavy nuclei; fusion joins light ones.'],
    box=['R = R₀ A^(1/3)', 'Δm = Zm_p + Nm_n − M', 'E_b = Δm × 931.5 MeV'],
    example=('The mass defect of helium-4 is 0.0304 u. Find its binding energy and binding energy per nucleon.', 'E_b = 0.0304 × 931.5 ≈ 28.3 MeV.', 'A = 4.', 'E_b/A ≈ 7.07 MeV per nucleon.'),
    mistakes=['Binding energy is energy released when a nucleus forms, not energy it contains to spend.', 'Use nuclear masses, or atomic masses with hydrogen atom masses, consistently.', 'Nuclear density does not depend on A.']))

L12P['semiconductor-electronics-materials-devices-and-simple-circuits'] = ('Semiconductors conduct in between metals and insulators; doping makes p and n types, and a p-n junction lets current flow one way only.', lesson(
    'Adding small amounts of impurity to silicon makes it n-type or p-type, and joining the two gives a diode that conducts in one direction: the basis of rectifiers and electronics.',
    [p('<b>Energy bands.</b> In a solid, atomic levels spread into bands. Metals have overlapping valence and conduction bands; insulators have a big gap (over 3 eV); semiconductors a small gap (Si 1.1 eV, Ge 0.7 eV), so some electrons cross it at room temperature.'),
     p('<b>Intrinsic semiconductors.</b> In pure Si an electron that breaks free leaves a hole that acts as a positive carrier. n_e = n_h = n_i. Conductivity rises with temperature.'),
     p('<b>Doping.</b> Adding a pentavalent impurity (P, As) gives extra electrons: <b>n-type</b>, electrons are majority carriers. Adding a trivalent impurity (B, Al, In) gives extra holes: <b>p-type</b>. In both, n_e n_h = n_i².'),
     PN,
     p('<b>p-n junction.</b> Electrons diffuse from n to p and holes from p to n, leaving a depletion layer of fixed ions and a barrier potential (about 0.7 V for Si). <i>Forward bias</i> (p to +): barrier falls, current rises steeply after the knee voltage. <i>Reverse bias</i>: barrier rises, only a tiny current flows until breakdown.'),
     p('<b>Rectifiers.</b> A half-wave rectifier uses one diode and passes half of each cycle. A full-wave rectifier (two diodes with a centre-tap transformer, or a bridge of four) uses both halves; output frequency is twice the input. A capacitor across the load smooths the ripple.'),
     p('<b>Special diodes</b> (for reference): Zener diodes are used in reverse breakdown to hold a steady voltage; photodiodes, LEDs and solar cells convert between light and electricity.')],
    ['Band gap: metal none, semiconductor ~1 eV, insulator > 3 eV.', 'Intrinsic: n_e = n_h; conductivity rises with temperature.', 'n-type: pentavalent dopant, electrons majority. p-type: trivalent, holes majority.', 'Forward bias conducts; reverse bias blocks.', 'Full-wave output frequency = 2 × input frequency.'],
    box=['n_e n_h = n_i²', 'Si barrier ≈ 0.7 V, Ge ≈ 0.3 V', 'Full-wave ripple frequency = 2f'],
    example=('A full-wave rectifier works on 50 Hz mains. What is the frequency of the output ripple?', 'A full-wave rectifier turns each negative half-cycle positive.', 'So there are two output pulses per input cycle.', 'Ripple frequency = 2 × 50 = 100 Hz.'),
    mistakes=['A doped semiconductor is still electrically neutral overall.', 'In n-type, holes are minority carriers, not absent.', 'Reverse current is not zero, just very small, until breakdown.']))
