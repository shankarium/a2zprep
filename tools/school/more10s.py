"""Extra step-by-step explanations with diagrams for Class 10 Science."""
from more10m import fig, sec, p, OR, BL, GR, PK, PU

def ball(x, y, c, t, r=16):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" fill-opacity=".85"/><text x="{x}" y="{y + 5}" text-anchor="middle" fill="#fff" font-weight="700">{t}</text>'
def arrow(x1, y, x2):
    return f'<path d="M{x1} {y}H{x2}" stroke="currentColor" stroke-width="2"/><path d="M{x2 - 7} {y - 5}L{x2} {y}L{x2 - 7} {y + 5}" fill="none" stroke="currentColor" stroke-width="2"/>'
def flow(items, cols=None, w=340, bw=None):
    n = len(items); bw = bw or (w - 20 * (n - 1)) // n; out = ''
    for i, t in enumerate(items):
        x = i * (bw + 20); c = (cols or [BL] * n)[i]
        lines = t.split('|')
        out += f'<rect x="{x}" y="10" width="{bw}" height="60" rx="10" fill="{c}" fill-opacity=".15" stroke="{c}" stroke-width="2"/>' + ''.join(f'<text x="{x + bw / 2}" y="{44 - 8 * (len(lines) - 1) + 16 * k}" text-anchor="middle" font-size="12" font-weight="700">{l}</text>' for k, l in enumerate(lines))
        if i < n - 1: out += arrow(x + bw + 2, 40, x + bw + 18)
    return out

S = {}

S['chemical-reactions'] = sec('Understand it step by step',
 p('In a reaction, atoms are not destroyed; they just <b>change partners</b>, like dancers swapping at a party. The four main patterns are easy to picture:'),
 fig(340, 250, f'''<g font-size="12" font-weight="700">
<text x="0" y="16">Combination</text>{ball(30, 40, BL, 'A')}<text x="54" y="45">+</text>{ball(80, 40, OR, 'B')}{arrow(104, 40, 150)}{ball(176, 40, BL, 'A')}{ball(204, 40, OR, 'B')}
<text x="0" y="80">Decomposition</text>{ball(30, 104, BL, 'A')}{ball(58, 104, OR, 'B')}{arrow(82, 104, 128)}{ball(152, 104, BL, 'A')}<text x="176" y="109">+</text>{ball(204, 104, OR, 'B')}
<text x="0" y="144">Displacement</text>{ball(30, 168, GR, 'C')}<text x="52" y="173">+</text>{ball(80, 168, BL, 'A')}{ball(108, 168, OR, 'B')}{arrow(132, 168, 170)}{ball(194, 168, GR, 'C')}{ball(222, 168, OR, 'B')}<text x="246" y="173">+</text>{ball(272, 168, BL, 'A')}
<text x="0" y="208">Double displacement</text>{ball(30, 232, BL, 'A')}{ball(58, 232, OR, 'B')}<text x="80" y="237">+</text>{ball(104, 232, GR, 'C')}{ball(132, 232, PU, 'D')}{arrow(156, 232, 186)}{ball(206, 232, BL, 'A')}{ball(234, 232, PU, 'D')}<text x="256" y="237">+</text>{ball(280, 232, GR, 'C')}{ball(308, 232, OR, 'B')}</g>''',
     'Ball diagrams of combination, decomposition, displacement and double displacement reactions', 'In displacement, the more reactive C pushes A out. In double displacement, the partners swap.'),
 p('<b>Balancing, step by step.</b> Count each kind of atom on both sides. Fix the most complicated molecule first, then adjust the others by changing the number <i>in front</i> of a formula. Never change the small numbers inside a formula: that would make a different substance.'),
 '<table><tr><th>Step</th><th>Fe + H₂O → Fe₃O₄ + H₂</th></tr><tr><td>Count</td><td>Fe: 1 vs 3 · O: 1 vs 4 · H: 2 vs 2</td></tr><tr><td>Fix O</td><td>Fe + 4H₂O → Fe₃O₄ + H₂</td></tr><tr><td>Fix H</td><td>Fe + 4H₂O → Fe₃O₄ + 4H₂</td></tr><tr><td>Fix Fe</td><td><b>3Fe + 4H₂O → Fe₃O₄ + 4H₂</b> ✓</td></tr></table>',
 p('<b>Oxidation and reduction come as a pair.</b> If one substance gains oxygen, another must lose it. Remember <b>OIL RIG</b>-style thinking for oxygen: <b>O</b>xidation = gain of oxygen (or loss of hydrogen); <b>R</b>eduction = loss of oxygen (or gain of hydrogen).'))

S['acids-bases-salts'] = sec('Understand it step by step',
 p('The <b>pH scale</b> is a ruler for sourness and soapiness. Lower numbers are more acidic, 7 is neutral and higher numbers are more basic. Each step is <b>ten times</b> stronger than the next.'),
 fig(340, 120, ''.join(f'<rect x="{10 + i * 22}" y="20" width="22" height="34" fill="{c}"/><text x="{21 + i * 22}" y="70" text-anchor="middle" font-size="11">{i}</text>' for i, c in enumerate(['#c92a2a', '#e03131', '#f03e3e', '#f76707', '#fd7e14', '#fab005', '#fcc419', '#94d82d', '#51cf66', '#20c997', '#22b8cf', '#339af0', '#4c6ef5', '#5f3dc4', '#4c2a85'])) +
     '<g font-size="11" font-weight="700"><text x="10" y="94">stomach acid ~1–2</text><text x="10" y="110">lemon ~2.5</text><text x="140" y="94">water 7</text><text x="140" y="110">blood ~7.4</text><text x="232" y="94">antacid ~10</text><text x="232" y="110">NaOH ~14</text></g><text x="10" y="14" font-size="11">acidic ←</text><text x="270" y="14" font-size="11">→ basic</text>',
     'pH scale from 0 to 14 coloured red to violet with everyday examples', 'Universal indicator colours: red for strong acids, green for neutral, violet for strong bases.'),
 p('<b>What makes an acid acidic?</b> In water, an acid releases H⁺ ions (they join water as H₃O⁺). A base releases OH⁻ ions. When they meet, H⁺ + OH⁻ → H₂O. The leftover ions form a salt. That is neutralisation.'),
 fig(340, 80, flow(['acid|gives H⁺', 'base|gives OH⁻', 'salt|+ water'], [PK, BL, GR]), 'Acid plus base gives salt and water', 'Acid + base → salt + water (neutralisation).'),
 p('<b>Everyday uses:</b> antacids neutralise extra stomach acid; toothpaste is basic to fight tooth decay; bee stings (acidic) are soothed with baking soda; farmers add lime to very acidic soil.'))

S['metals-non-metals'] = sec('Understand it step by step',
 p('Think of metals as <b>generous</b>: their outer electrons are loosely held and easily given away. The more easily a metal gives away electrons, the more reactive it is. Line them up and you get the <b>reactivity series</b>:'),
 fig(340, 230, ''.join(f'<rect x="{20 + i * 8}" y="{16 + i * 16}" width="{300 - i * 16}" height="14" rx="4" fill="{BL}" fill-opacity="{max(.3, .85 - i * .06)}"/><text x="170" y="{27 + i * 16}" text-anchor="middle" font-size="11" fill="{'#fff' if i < 7 else '#0b2545'}" font-weight="700">{m}</text>' for i, m in enumerate(['K  potassium', 'Na  sodium', 'Ca  calcium', 'Mg  magnesium', 'Al  aluminium', 'Zn  zinc', 'Fe  iron', 'Pb  lead', 'H  (hydrogen)', 'Cu  copper', 'Hg  mercury', 'Ag  silver', 'Au  gold'])) + f'<text x="20" y="11" font-size="11" fill="{PK}">most reactive ↑</text><text x="0" y="226" font-size="11" fill="{GR}">least reactive</text>',
     'Reactivity series ladder from potassium to gold', 'A metal higher up can displace any metal below it from its salt solution. Metals above H release hydrogen from dilute acids.'),
 p('<b>How salt forms (ionic bond).</b> Sodium has 1 outer electron it wants to lose; chlorine needs 1 more to fill its shell. Sodium hands over its electron. Now Na⁺ and Cl⁻ have opposite charges and hold each other tightly.'),
 fig(340, 120, f'''<circle cx="70" cy="60" r="40" fill="none" stroke="{OR}" stroke-width="2"/><text x="70" y="65" text-anchor="middle" font-weight="700">Na</text><circle cx="110" cy="60" r="6" fill="{PK}"/>
<circle cx="260" cy="60" r="40" fill="none" stroke="{GR}" stroke-width="2"/><text x="260" y="65" text-anchor="middle" font-weight="700">Cl</text>{''.join(f'<circle cx="{260 + 40 * __import__("math").cos(a)}" cy="{60 + 40 * __import__("math").sin(a)}" r="5" fill="{GR}"/>' for a in [0.4 * k + 2.2 for k in range(7)])}
<path d="M122 52Q170 20 214 52" fill="none" stroke="{PK}" stroke-width="2" stroke-dasharray="5 4"/><path d="M206 46l8 6-10 2" fill="none" stroke="{PK}" stroke-width="2"/><text x="140" y="24" fill="{PK}" font-size="12" font-weight="700">1 electron moves</text><text x="40" y="114" font-weight="700">Na⁺</text><text x="236" y="114" font-weight="700">Cl⁻</text>''',
     'Sodium giving one electron to chlorine', 'Na loses one electron (Na⁺); Cl gains it (Cl⁻). Opposite charges attract: an ionic bond.'),
 p('<b>Getting metals out of rocks</b> depends on their place in the series. Very reactive metals cling tightly to their partners, so we need electricity to pull them apart. Middle metals can be pulled out by carbon. Unreactive gold is often found as the metal itself.'))

S['carbon-compounds'] = sec('Understand it step by step',
 p('Carbon has 4 outer electrons. Gaining or losing 4 would take too much energy, so carbon <b>shares</b>: each shared pair is one covalent bond. Carbon can share with other carbons too, making chains of any length.'),
 fig(370, 130, f'''<g font-weight="700" text-anchor="middle">
<text x="45" y="64">C</text><text x="85" y="64">C</text><path d="M53 59H77" stroke="currentColor" stroke-width="2.5"/>{''.join(f'<text x="{x}" y="{y}">H</text><path d="M{x1} {y1}L{x2} {y2}" stroke="currentColor" stroke-width="2"/>' for x, y, x1, y1, x2, y2 in [(15, 64, 23, 59, 37, 59), (45, 28, 45, 34, 45, 50), (45, 100, 45, 68, 45, 84), (85, 28, 85, 34, 85, 50), (85, 100, 85, 68, 85, 84), (115, 64, 93, 59, 107, 59)])}<text x="65" y="124">ethane (single)</text>
<text x="180" y="64">C</text><text x="220" y="64">C</text><path d="M188 55H212M188 63H212" stroke="currentColor" stroke-width="2.5"/>{''.join(f'<text x="{x}" y="{y}">H</text>' for x, y in [(160, 34), (160, 96), (240, 34), (240, 96)])}<path d="M175 54L165 40M175 68L165 84M225 54L235 40M225 68L235 84" stroke="currentColor" stroke-width="2"/><text x="200" y="124">ethene (double)</text>
<text x="290" y="64">C</text><text x="320" y="64">C</text><path d="M297 53H313M297 59H313M297 65H313" stroke="currentColor" stroke-width="2"/><text x="268" y="64">H</text><text x="340" y="64">H</text><text x="310" y="124">ethyne (triple)</text></g>''',
     'Structures of ethane, ethene and ethyne', 'Single, double and triple bonds. Ethane is saturated; ethene and ethyne are unsaturated.'),
 p('<b>How soap cleans.</b> A soap molecule is like a tadpole: a water-loving <b>head</b> and an oil-loving <b>tail</b>. In water, the tails dig into a drop of oily dirt and the heads stay outside facing the water. This ball is a <b>micelle</b>. Rinsing washes the whole ball away.'),
 fig(260, 200, f'''<circle cx="130" cy="100" r="34" fill="#fab005" fill-opacity=".55"/><text x="130" y="105" text-anchor="middle" font-weight="700">oil</text>{''.join(f'<path d="M{130 + 36 * __import__("math").cos(a)} {100 + 36 * __import__("math").sin(a)}L{130 + 72 * __import__("math").cos(a)} {100 + 72 * __import__("math").sin(a)}" stroke="currentColor" stroke-width="2"/><circle cx="{130 + 78 * __import__("math").cos(a)}" cy="{100 + 78 * __import__("math").sin(a)}" r="7" fill="{BL}"/>' for a in [k * 0.5236 for k in range(12)])}''',
     'A soap micelle with tails pointing into an oil drop and heads facing outward', 'Blue heads face the water; tails hold the oil in the centre.'))

S['life-processes'] = sec('Understand it step by step',
 p('Your body is like a factory that never shuts. Food is the raw material, oxygen burns it for energy, blood is the delivery van and the kidneys are the waste department.'),
 '<h4>The journey of food</h4>',
 fig(340, 160, f'<g font-size="11">{flow(["mouth|chewing,|saliva", "food pipe|peristalsis", "stomach|acid,|pepsin"], [OR, OR, OR])}</g><g transform="translate(0 80)" font-size="11">{flow(["small intestine|digest +|absorb (villi)", "large intestine|absorb|water", "anus|waste out"], [GR, BL, PU])}</g>', 'Flow of food through the digestive system', 'Bile from the liver breaks fat into small droplets; pancreatic juice finishes digestion in the small intestine.'),
 p('<b>Double circulation.</b> Blood passes through the heart <b>twice</b> in one round: once to the lungs to pick up oxygen, and once to the body to deliver it. The four chambers keep oxygen-rich (red) and oxygen-poor (blue) blood apart, which gives birds and mammals lots of energy.'),
 fig(320, 210, f'''<rect x="110" y="10" width="100" height="36" rx="10" fill="{BL}" fill-opacity=".15" stroke="{BL}"/><text x="160" y="33" text-anchor="middle" font-weight="700">lungs</text>
<rect x="110" y="164" width="100" height="36" rx="10" fill="{PU}" fill-opacity=".12" stroke="{PU}"/><text x="160" y="187" text-anchor="middle" font-weight="700">body</text>
<rect x="125" y="80" width="35" height="25" fill="{BL}" fill-opacity=".5"/><rect x="160" y="80" width="35" height="25" fill="{PK}" fill-opacity=".55"/><rect x="125" y="105" width="35" height="30" fill="{BL}" fill-opacity=".7"/><rect x="160" y="105" width="35" height="30" fill="{PK}" fill-opacity=".75"/>
<text x="142" y="97" text-anchor="middle" font-size="10" fill="#fff">RA</text><text x="178" y="97" text-anchor="middle" font-size="10" fill="#fff">LA</text><text x="142" y="124" text-anchor="middle" font-size="10" fill="#fff">RV</text><text x="178" y="124" text-anchor="middle" font-size="10" fill="#fff">LV</text>
<path d="M120 120C60 120 60 30 108 28" fill="none" stroke="{BL}" stroke-width="3"/><path d="M212 28C260 30 260 90 198 92" fill="none" stroke="{PK}" stroke-width="3"/><path d="M198 125C270 130 270 180 212 182" fill="none" stroke="{PK}" stroke-width="3"/><path d="M108 182C50 180 50 95 122 92" fill="none" stroke="{BL}" stroke-width="3"/>''',
     'Double circulation: right side of heart to lungs, left side to body', 'Right side (blue) pumps oxygen-poor blood to the lungs. Left side (red) pumps oxygen-rich blood to the body.'),
 p('<b>Respiration in one line:</b> glucose + oxygen → carbon dioxide + water + energy (stored as ATP). Without oxygen, yeast makes alcohol and our muscles make lactic acid, which gives cramps after hard exercise.'))

S['control-and-coordination'] = sec('Understand it step by step',
 p('Your nerves are like the <b>wires</b> of a phone network: fast electrical messages to exact places. Hormones are like <b>radio broadcasts</b>: slower chemical messages sent through the blood to the whole body, and only the right "receivers" respond.'),
 fig(340, 110, f'''<path d="M20 55C40 20 60 90 80 55" fill="none" stroke="{PU}" stroke-width="2"/><path d="M20 55C40 90 60 20 80 55" fill="none" stroke="{PU}" stroke-width="2"/><circle cx="90" cy="55" r="20" fill="{PU}" fill-opacity=".3" stroke="{PU}" stroke-width="2"/><circle cx="90" cy="55" r="6" fill="{PU}"/>
<path d="M110 55H270" stroke="{PU}" stroke-width="5"/><path d="M270 55L300 35M270 55L300 55M270 55L300 75" stroke="{PU}" stroke-width="2.5"/>
<text x="22" y="104" font-weight="700">dendrites</text><text x="72" y="22" font-weight="700">cell body</text><text x="170" y="44" font-weight="700">axon</text><text x="276" y="104" font-weight="700">nerve endings</text>''',
     'A neuron: dendrites, cell body, axon and nerve endings', 'Signal travels: dendrite → cell body → axon → nerve ending → (synapse) → next cell.'),
 p('<b>Reflex arc: why you pull your hand away before you feel the pain.</b> The message from the hot plate goes to the <b>spinal cord</b>, which sends the "move!" order straight back to the muscle. The brain is informed a moment later.'),
 fig(340, 80, f'<g font-size="11">{flow(["skin|receptor", "sensory|nerve", "spinal|cord", "motor|nerve", "muscle|moves"], [PK, OR, PU, OR, GR], bw=52)}</g>', 'Reflex arc from skin to spinal cord to muscle', 'The whole loop takes a fraction of a second.'),
 p('<b>Plants have no nerves</b> but still respond. Shoots bend towards light because the hormone <b>auxin</b> collects on the shaded side and makes those cells grow longer. Roots grow down with gravity. The touch-me-not plant folds its leaves by moving water in its cells.'))

S['reproduction'] = sec('Understand it step by step',
 p('<b>Asexual reproduction</b> needs only one parent and gives near-identical copies. It is fast, which is useful when conditions are good:'),
 fig(340, 120, f'''<circle cx="35" cy="45" r="22" fill="{BL}" fill-opacity=".3" stroke="{BL}" stroke-width="2"/>{arrow(62, 45, 88)}<ellipse cx="120" cy="45" rx="30" ry="18" fill="{BL}" fill-opacity=".3" stroke="{BL}" stroke-width="2"/><path d="M120 27v36" stroke="{BL}" stroke-width="2"/>{arrow(154, 45, 178)}<circle cx="200" cy="45" r="16" fill="{BL}" fill-opacity=".3" stroke="{BL}" stroke-width="2"/><circle cx="236" cy="45" r="16" fill="{BL}" fill-opacity=".3" stroke="{BL}" stroke-width="2"/>
<text x="10" y="94" font-weight="700">Binary fission (Amoeba)</text><ellipse cx="300" cy="55" rx="16" ry="30" fill="{GR}" fill-opacity=".3" stroke="{GR}" stroke-width="2"/><circle cx="322" cy="40" r="9" fill="{GR}" fill-opacity=".45" stroke="{GR}"/><text x="262" y="112" font-weight="700">Budding</text>''',
     'Amoeba splitting into two, and yeast forming a bud', 'Left: one cell splits into two. Right: a small bud grows and breaks off.'),
 p('<b>Inside a flower.</b> Pollen from the anther (male) lands on the stigma (female). A pollen tube grows down to the ovule in the ovary, where fertilisation happens. Then the ovary swells into a fruit and the ovules become seeds.'),
 fig(300, 210, f'''<path d="M150 200V120" stroke="{GR}" stroke-width="5"/><ellipse cx="150" cy="120" rx="26" ry="20" fill="{GR}" fill-opacity=".35" stroke="{GR}" stroke-width="2"/><circle cx="144" cy="120" r="5" fill="{OR}"/><circle cx="156" cy="124" r="5" fill="{OR}"/>
<path d="M150 100V48" stroke="{PK}" stroke-width="5"/><ellipse cx="150" cy="44" rx="12" ry="6" fill="{PK}"/><path d="M118 108L100 50M182 108L200 50" stroke="#fab005" stroke-width="3"/><ellipse cx="100" cy="46" rx="9" ry="6" fill="#fab005"/><ellipse cx="200" cy="46" rx="9" ry="6" fill="#fab005"/>
<path d="M124 112C80 90 70 150 124 128M176 112C220 90 230 150 176 128" fill="#f783ac" fill-opacity=".3" stroke="#f783ac"/>
<text x="164" y="44" font-size="12" font-weight="700">stigma</text><text x="160" y="78" font-size="12">style</text><text x="182" y="128" font-size="12" font-weight="700">ovary (ovules)</text><text x="34" y="40" font-size="12" font-weight="700">anther</text><text x="20" y="150" font-size="12">petal</text>''',
     'Parts of a flower: anther, stigma, style, ovary with ovules, petals', 'Stamen = anther + filament (male). Pistil = stigma + style + ovary (female).'),
 p('<b>Why is variation good?</b> If a disease or a change in weather comes, some slightly different individuals may survive. Sexual reproduction mixes DNA from two parents, so the offspring are never all the same.'))

S['heredity'] = sec('Understand it step by step',
 p('Each trait (like height in pea plants) is controlled by a <b>pair</b> of genes, one from each parent. Write a capital letter for the dominant version (T, tall) and a small letter for the recessive one (t, short). If even one T is present, the plant is tall.'),
 p('<b>The Punnett square</b> is a grid that shows every possible child. Put one parent\'s genes across the top and the other\'s down the side, then fill each box.'),
 fig(260, 210, f'''<g text-anchor="middle" font-weight="700" font-size="16"><text x="125" y="26">T</text><text x="205" y="26">t</text><text x="55" y="95">T</text><text x="55" y="175">t</text>
<rect x="85" y="40" width="80" height="80" fill="{GR}" fill-opacity=".3" stroke="currentColor"/><rect x="165" y="40" width="80" height="80" fill="{GR}" fill-opacity=".3" stroke="currentColor"/><rect x="85" y="120" width="80" height="80" fill="{GR}" fill-opacity=".3" stroke="currentColor"/><rect x="165" y="120" width="80" height="80" fill="#fab005" fill-opacity=".35" stroke="currentColor"/>
<text x="125" y="86">TT</text><text x="205" y="86">Tt</text><text x="125" y="166">Tt</text><text x="205" y="166">tt</text></g><text x="10" y="26" font-size="11">Tt × Tt</text>''',
     'Punnett square for Tt crossed with Tt', 'Green = tall (TT, Tt, Tt), yellow = short (tt). Ratio 3 tall : 1 short.'),
 p('<b>Boy or girl?</b> A mother\'s eggs all carry an X chromosome. A father\'s sperm carry either X or Y, half and half. So the father\'s sperm decides: X + X = girl, X + Y = boy, each with a 50% chance.'),
 fig(300, 150, f'''<g text-anchor="middle" font-weight="700">{''.join(f'<rect x="{x}" y="{y}" width="60" height="30" rx="8" fill="{c}" fill-opacity=".2" stroke="{c}"/><text x="{x + 30}" y="{y + 20}">{t}</text>' for x, y, t, c in [(40, 10, 'mother XX', PK), (200, 10, 'father XY', BL), (10, 110, 'XX girl', PK), (90, 110, 'XY boy', BL), (150, 110, 'XX girl', PK), (230, 110, 'XY boy', BL)])}</g>
<path d="M70 40L40 110M70 40L120 110M70 40L180 110M70 40L260 110" stroke="{PK}" stroke-opacity=".5"/><path d="M230 40L40 110M230 40L180 110" stroke="{BL}" stroke-opacity=".5" stroke-dasharray="4 3"/><path d="M230 40L120 110M230 40L260 110" stroke="{BL}"/>''',
     'Sex determination: mother XX and father XY give XX girls or XY boys', 'Two of four combinations are girls and two are boys: 50% each.'))

S['light'] = sec('Understand it step by step',
 p('<b>Ray diagrams in three rules (concave mirror):</b> a ray parallel to the axis reflects through the focus F; a ray through F reflects parallel; a ray through the centre C comes straight back. Where two reflected rays meet, the image forms.'),
 fig(340, 170, f'''<path d="M10 90H330" stroke="currentColor" stroke-dasharray="4 4"/><path d="M300 20Q330 90 300 160" fill="none" stroke="{BL}" stroke-width="4"/>
<circle cx="130" cy="90" r="3"/><text x="124" y="108" font-weight="700">C</text><circle cx="215" cy="90" r="3"/><text x="210" y="108" font-weight="700">F</text>
<path d="M60 90V50" stroke="{GR}" stroke-width="4"/><path d="M54 56L60 46L66 56" fill="{GR}"/><text x="40" y="44" fill="{GR}">object</text>
<path d="M60 50H310L140 122" fill="none" stroke="{OR}" stroke-width="2"/><path d="M60 50L310 116L110 116" fill="none" stroke="{PK}" stroke-width="2"/>
<path d="M150 90V120" stroke="{PU}" stroke-width="4"/><text x="120" y="146" fill="{PU}">image (real, inverted)</text>''',
     'Ray diagram for a concave mirror with the object beyond C', 'Object beyond C → image between C and F: real, inverted and smaller.'),
 p('<b>Why does light bend?</b> Light travels slower in glass than in air. Imagine a toy car rolling from a smooth floor onto a carpet at an angle: the wheel that hits the carpet first slows down first, so the car turns. Light turns the same way, <b>towards the normal</b> when it slows down.'),
 fig(340, 170, f'''<rect x="100" y="40" width="140" height="90" fill="{BL}" fill-opacity=".15" stroke="{BL}" stroke-width="2"/><text x="200" y="125" font-size="11">glass</text>
<path d="M40 10L140 40L200 130L300 160" fill="none" stroke="{OR}" stroke-width="3"/><path d="M140 15V65M200 105V155" stroke="currentColor" stroke-dasharray="4 3"/><path d="M200 130L260 148" stroke="{OR}" stroke-dasharray="3 3" stroke-opacity=".5"/>
<text x="10" y="34" font-size="11">air</text><text x="146" y="24" font-size="11">normal</text>''',
     'Refraction through a glass slab', 'The ray bends towards the normal entering glass and away from it when leaving. The exit ray is parallel to the entry ray, just shifted sideways.'),
 '<table><tr><th>Mirror/lens</th><th>Object position</th><th>Image</th></tr><tr><td>Concave mirror</td><td>beyond C</td><td>between C and F, real, inverted, smaller</td></tr><tr><td>Concave mirror</td><td>between F and the mirror</td><td>behind the mirror, virtual, erect, magnified</td></tr><tr><td>Convex lens</td><td>beyond 2F</td><td>between F and 2F, real, inverted, smaller</td></tr><tr><td>Convex lens</td><td>between F and the lens</td><td>same side, virtual, erect, magnified (magnifying glass)</td></tr><tr><td>Convex mirror / concave lens</td><td>anywhere</td><td>virtual, erect, smaller</td></tr></table>')

S['human-eye'] = sec('Understand it step by step',
 p('The eye works like a camera. Light enters through the clear <b>cornea</b>, passes the <b>pupil</b> (the hole in the coloured iris), is focused by the <b>lens</b>, and makes an upside-down image on the <b>retina</b>. The brain flips it the right way up.'),
 fig(340, 180, f'''<circle cx="190" cy="90" r="80" fill="{BL}" fill-opacity=".06" stroke="currentColor" stroke-width="2.5"/><path d="M110 60A40 40 0 0 0 110 120" fill="none" stroke="{BL}" stroke-width="4"/>
<ellipse cx="130" cy="90" rx="10" ry="26" fill="{BL}" fill-opacity=".4" stroke="{BL}" stroke-width="2"/><path d="M118 52V68M118 112V128" stroke="#795548" stroke-width="5"/><path d="M265 60A80 80 0 0 1 265 120" fill="none" stroke="{PK}" stroke-width="6"/>
<path d="M10 70L130 82L268 104M10 110L130 98L268 76" stroke="{OR}" stroke-width="1.5" fill="none"/><path d="M270 90h60" stroke="#fab005" stroke-width="5"/>
<text x="84" y="40" font-size="11" font-weight="700">cornea</text><text x="96" y="152" font-size="11" font-weight="700">iris</text><text x="140" y="128" font-size="11" font-weight="700">lens</text><text x="250" y="40" font-size="11" font-weight="700" fill="{PK}">retina</text><text x="280" y="82" font-size="11" font-weight="700">optic nerve</text>''',
     'Parts of the human eye with light focusing on the retina', 'The ciliary muscles change the lens shape so both near and far objects focus on the retina.'),
 p('<b>Short sight vs long sight.</b> In <b>myopia</b> the image forms <i>in front of</i> the retina (eyeball too long, or lens too strong): a concave lens spreads the rays a little to push the focus back. In <b>hypermetropia</b> the image forms <i>behind</i> the retina: a convex lens brings the focus forward.'),
 fig(340, 120, f'''<circle cx="90" cy="60" r="44" fill="none" stroke="currentColor" stroke-width="2"/><path d="M10 40L60 50L112 60M10 80L60 70L112 60" stroke="{OR}" fill="none" stroke-width="2"/><circle cx="112" cy="60" r="4" fill="{PK}"/><text x="40" y="116" font-weight="700" font-size="12">myopia: focus in front</text>
<circle cx="260" cy="60" r="44" fill="none" stroke="currentColor" stroke-width="2"/><path d="M180 40L230 50L320 68M180 80L230 70L320 52" stroke="{OR}" fill="none" stroke-width="2"/><circle cx="318" cy="60" r="4" fill="{PK}"/><text x="196" y="116" font-weight="700" font-size="12">hypermetropia: behind</text>''',
     'Focus in front of the retina for myopia and behind it for hypermetropia', 'Red dot = where the rays meet. It should be on the back of the eye (the retina).'),
 p('<b>Why is the sky blue and the sunset red?</b> Air molecules scatter short (blue) wavelengths much more than long (red) ones. At noon, scattered blue light reaches us from every direction. At sunset, light crosses much more air, most blue is scattered away, and the red-orange light that is left reaches our eyes.'))

S['electricity'] = sec('Understand it step by step',
 p('Picture water in pipes. The <b>battery</b> is a pump that creates pressure (<b>potential difference, V</b>). The flow of water is the <b>current, I</b>. A narrow pipe that resists the flow is a <b>resistor, R</b>. More pressure, more flow; more resistance, less flow: that is Ohm\'s law, V = IR.'),
 fig(340, 180, f'''<path d="M40 30H300V150H40Z" fill="none" stroke="currentColor" stroke-width="2.5"/><rect x="30" y="70" width="20" height="40" style="fill:var(--surface)"/><path d="M30 80H50M34 90H46M30 100H50M34 110H46" stroke="currentColor" stroke-width="3"/><text x="58" y="96" font-weight="700">battery</text>
<path d="M140 22l8 16 8-16 8 16 8-16 8 16 8-16" fill="none" stroke="{OR}" stroke-width="3"/><rect x="138" y="18" width="62" height="24" fill="none" stroke="none"/><text x="212" y="24" font-weight="700" fill="{OR}">R</text>
<circle cx="300" cy="90" r="16" style="fill:var(--surface)" stroke="{BL}" stroke-width="2.5"/><text x="300" y="95" text-anchor="middle" font-weight="700" fill="{BL}">A</text><text x="236" y="126" font-size="11">in series</text>
<path d="M140 30V70H210V30" fill="none" stroke="{GR}" stroke-width="2" stroke-dasharray="4 3"/><circle cx="175" cy="70" r="16" style="fill:var(--surface)" stroke="{GR}" stroke-width="2.5"/><text x="175" y="75" text-anchor="middle" font-weight="700" fill="{GR}">V</text><text x="200" y="106" font-size="11" fill="{GR}">in parallel</text>
<path d="M180 150l-10-6v12z" fill="{PK}"/><text x="120" y="172" font-size="11" fill="{PK}">conventional current: + to −</text>''',
     'Circuit with a battery, resistor, ammeter in series and voltmeter in parallel', 'Ammeter (A) goes in series to count the current flowing through. Voltmeter (V) goes in parallel across the part it measures.'),
 p('<b>Series vs parallel.</b> In <b>series</b>, current has one path, so resistances add up (R = R₁ + R₂): one bulb fails and all go off. In <b>parallel</b>, current has several paths, so the total resistance becomes <i>smaller</i> than the smallest one (1/R = 1/R₁ + 1/R₂). Each appliance gets the full voltage: that is why houses are wired in parallel.'),
 fig(340, 120, f'''<path d="M20 30H320" stroke="currentColor" stroke-width="2"/>{''.join(f'<rect x="{x}" y="20" width="40" height="20" fill="{OR}" fill-opacity=".3" stroke="{OR}" stroke-width="2"/>' for x in [80, 200])}<text x="20" y="60" font-weight="700">series: R = R₁ + R₂</text>
<path d="M20 90H100M240 90H320M100 75V105M240 75V105M100 75H240M100 105H240" stroke="currentColor" stroke-width="2"/>{''.join(f'<rect x="150" y="{y - 10}" width="40" height="20" fill="{BL}" fill-opacity=".3" stroke="{BL}" stroke-width="2"/>' for y in [75, 105])}<text x="200" y="64" font-weight="700" font-size="12">parallel: 1/R = 1/R₁ + 1/R₂</text>''',
     'Two resistors in series and two in parallel', 'Two 10 Ω resistors: 20 Ω in series, but only 5 Ω in parallel.'),
 p('<b>Your electricity bill</b> counts energy in units: 1 unit = 1 kWh = a 1000 W appliance running for 1 hour. A 100 W bulb on for 10 hours also uses 1 unit.'))

S['magnetic-effects'] = sec('Understand it step by step',
 p('A magnet is surrounded by an invisible <b>magnetic field</b>. Sprinkle iron filings near it and they line up along curved <b>field lines</b> that come out of the north pole and go into the south pole. Where the lines crowd together, the field is strongest.'),
 fig(340, 170, f'''<rect x="120" y="70" width="50" height="30" fill="{PK}"/><rect x="170" y="70" width="50" height="30" fill="{BL}"/><text x="145" y="90" text-anchor="middle" fill="#fff" font-weight="700">N</text><text x="195" y="90" text-anchor="middle" fill="#fff" font-weight="700">S</text>
{''.join(f'<path d="M120 {85 - d / 4}C{110 - d} {40 - d}, {230 + d} {40 - d}, 220 {85 - d / 4}" fill="none" stroke="currentColor" stroke-opacity=".6"/><path d="M120 {85 + d / 4}C{110 - d} {130 + d}, {230 + d} {130 + d}, 220 {85 + d / 4}" fill="none" stroke="currentColor" stroke-opacity=".6"/>' for d in [0, 18, 36])}<path d="M166 25l8 -4-8 -4" fill="none" stroke="{GR}" stroke-width="2"/>''',
     'Magnetic field lines around a bar magnet from N to S', 'Outside the magnet the lines go from N to S. They never cross.'),
 p('<b>Fleming\'s left-hand rule (for motors).</b> Hold your left thumb, first finger and middle finger at right angles. <b>F</b>irst finger = <b>F</b>ield, se<b>C</b>ond finger = <b>C</b>urrent, thu<b>M</b>b = <b>M</b>otion (force). In a motor, this force turns the coil round and round.'),
 fig(340, 180, f'''<path d="M120 120V30" stroke="{GR}" stroke-width="6"/><path d="M110 40l10-14 10 14" fill="{GR}"/><text x="128" y="36" font-weight="700" fill="{GR}">thumb: motion (force)</text>
<path d="M120 120H230" stroke="{BL}" stroke-width="6"/><path d="M220 110l14 10-14 10" fill="{BL}"/><text x="150" y="146" font-weight="700" fill="{BL}">first finger: field</text>
<path d="M120 120L50 160" stroke="{OR}" stroke-width="6"/><path d="M52 148l-8 15 16 1" fill="{OR}"/><text x="64" y="172" font-weight="700" fill="{OR}">second finger: current</text>''',
     "Fleming's left-hand rule: thumb, first finger and second finger at right angles", 'All three at right angles to each other.'),
 p('<b>Safety at home.</b> The <b>fuse</b> or <b>MCB</b> is a guard that cuts power when too much current flows (overload or short circuit). The <b>earth wire</b> gives leaking current an easy path into the ground, so it goes there instead of through your body.'))

S['our-environment'] = sec('Understand it step by step',
 p('A <b>food chain</b> shows who eats whom. Energy enters from the sun into plants and then passes up the chain. At each step most energy is used for living (moving, breathing, keeping warm) and lost as heat, so only about <b>10%</b> moves up.'),
 fig(340, 80, f'<g font-size="11">{flow(["grass|10,000 J", "grasshopper|1,000 J", "frog|100 J", "snake|10 J"], [GR, "#82c91e", OR, PK])}</g>', 'Food chain grass to grasshopper to frog to snake with energy at each level', 'Each level gets about one tenth of the energy of the level below.'),
 fig(300, 170, ''.join(f'<rect x="{150 - w / 2}" y="{20 + i * 36}" width="{w}" height="32" fill="{c}" fill-opacity=".55"/><text x="150" y="{41 + i * 36}" text-anchor="middle" font-weight="700" font-size="12">{t}</text>' for i, (w, c, t) in enumerate([(70, PK, 'top carnivore'), (130, OR, 'carnivores'), (200, '#82c91e', 'herbivores'), (280, GR, 'producers (plants)')])),
     'Energy pyramid with producers at the base and top carnivores at the tip', 'The energy pyramid is always widest at the bottom.'),
 p('<b>Biological magnification.</b> Some pesticides cannot be broken down. A little gets into water and plants, then every fish eats many plants, and every bird eats many fish, so the chemical piles up. The top of the chain, often humans, gets the highest dose.'),
 p('<b>The ozone shield.</b> High in the sky, a layer of ozone (O₃) absorbs harmful ultraviolet rays. CFCs from old fridges and sprays break ozone down, which is why the world agreed to phase them out.'))
