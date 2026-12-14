"""Class 12 Chemistry (NCERT): theory lessons. Original explanations by A2Z Prep."""
from schoollib import *

RD = '#e03131'

RAOULT = fig(320, 220, f'''<path d="M40 30V190H290V30" fill="none" stroke="currentColor" stroke-width="1.5"/>
<path d="M40 60L290 190" stroke="{BL}" stroke-width="2" stroke-dasharray="5 4"/><path d="M40 190L290 100" stroke="{OR}" stroke-width="2" stroke-dasharray="5 4"/>
<path d="M40 60L290 100" stroke="{GR}" stroke-width="3"/>
<path d="M40 60Q165 30 290 100" stroke="{PK}" stroke-width="2.5" fill="none"/><path d="M40 60Q165 112 290 100" stroke="{PU}" stroke-width="2.5" fill="none"/>
<g font-size="11" font-weight="700"><text x="44" y="54">p°A</text><text x="262" y="94">p°B</text><text x="120" y="70" fill="{GR}">ideal: p = p_A + p_B</text><text x="120" y="38" fill="{PK}">+ve deviation</text><text x="140" y="126" fill="{PU}">−ve deviation</text>
<text x="30" y="208">x_A = 1</text><text x="250" y="208">x_B = 1</text></g>''', 'Vapour pressure of an ideal solution and deviations',
             'For an ideal solution the total vapour pressure is a straight line between the pure liquids. Weaker A–B attraction gives a positive deviation (higher curve); stronger attraction gives a negative deviation.')

CELL = fig(340, 190, f'''<path d="M30 70V170H130V70M210 70V170H310V70" fill="none" stroke="currentColor" stroke-width="2"/><rect x="32" y="100" width="96" height="68" fill="{BL}" fill-opacity=".15"/><rect x="212" y="100" width="96" height="68" fill="{OR}" fill-opacity=".2"/>
<rect x="70" y="40" width="16" height="110" fill="#868e96"/><rect x="254" y="40" width="16" height="110" fill="#b5651d"/><path d="M110 85V60Q170 20 230 60V85" fill="none" stroke="{GR}" stroke-width="10" stroke-opacity=".5"/>
<path d="M78 40V20H262V40" fill="none" stroke="currentColor" stroke-width="2"/><circle cx="170" cy="20" r="11" fill="#fff" stroke="currentColor" stroke-width="2"/><text x="170" y="24" text-anchor="middle" font-size="11" font-weight="700">V</text>
<g font-size="11" font-weight="700"><text x="36" y="186">Zn anode (−)</text><text x="214" y="186">Cu cathode (+)</text><text x="140" y="52" fill="{GR}">salt bridge</text><text x="96" y="14">e⁻ →</text></g>''',
          'Daniell cell with zinc and copper electrodes', 'Zinc is oxidised at the anode and gives electrons, which flow through the wire to copper ions at the cathode. The salt bridge keeps both solutions neutral. E°cell = 0.34 − (−0.76) = 1.10 V.')

EA = fig(320, 200, f'''<path d="M30 20V180H300" fill="none" stroke="currentColor" stroke-width="1.5"/>
<path d="M40 130C90 130 110 40 160 40S230 150 290 150" fill="none" stroke="{BL}" stroke-width="3"/><path d="M40 130C90 130 115 85 160 85S230 150 290 150" fill="none" stroke="{GR}" stroke-width="2.5" stroke-dasharray="6 4"/>
<path d="M60 130V40" stroke="{OR}" stroke-width="1.5"/><path d="M56 48l4-8 4 8" fill="{OR}"/><g font-size="11" font-weight="700"><text x="64" y="80" fill="{OR}">Eₐ</text><text x="44" y="124">reactants</text><text x="236" y="144">products</text><text x="168" y="36" fill="{BL}">without catalyst</text><text x="168" y="100" fill="{GR}">with catalyst</text><text x="120" y="196">reaction progress →</text></g>''',
        'Energy profile showing activation energy and a catalyst', 'Reactants must climb the activation energy hill Eₐ. A catalyst gives a lower path, so more molecules have enough energy and the reaction is faster.')

CFT = fig(320, 190, f'''<path d="M30 100H110" stroke="currentColor" stroke-width="3"/>{''.join(f'<path d="M{x} 100h18" stroke="currentColor" stroke-width="3"/>' for x in ())}
<g stroke="currentColor" stroke-width="3">{''.join(f'<path d="M{170 + i * 30} 60h22"/>' for i in range(2))}{''.join(f'<path d="M{160 + i * 30} 140h22"/>' for i in range(3))}</g>
<path d="M115 100L160 60M115 100L155 140" stroke="currentColor" stroke-dasharray="3 3"/><path d="M270 60V140" stroke="{OR}" stroke-width="2"/><path d="M266 68l4-8 4 8M266 132l4 8 4-8" fill="{OR}"/>
<g font-size="12" font-weight="700"><text x="20" y="90">5 d orbitals</text><text x="178" y="48">e_g (2)</text><text x="168" y="164">t₂g (3)</text><text x="276" y="104" fill="{OR}">Δ₀</text></g>''',
         'Crystal field splitting in an octahedral complex', 'In an octahedral field the five d orbitals split: three (t₂g) go lower and two (e_g) higher, separated by Δ₀. The colour and magnetism of complexes depend on how electrons fill them.')

SN = fig(340, 150, f'''<g font-size="14" font-weight="700"><text x="10" y="80" fill="{GR}">OH⁻</text><text x="74" y="80">C</text><text x="104" y="80" fill="{PU}">Br</text>
<text x="140" y="80">→</text><text x="160" y="80" fill="{GR}">[HO···C···Br]⁻</text><text x="270" y="80">→</text></g>
<g font-size="14" font-weight="700"><text x="20" y="130" fill="{GR}">HO</text><text x="48" y="130">–C</text><text x="90" y="130">+</text><text x="110" y="130" fill="{PU}">Br⁻</text></g>
<path d="M40 60Q60 40 72 66" stroke="{OR}" fill="none" stroke-width="2"/><path d="M68 60l4 6 2-7" fill="{OR}"/>
<text x="150" y="130" font-size="12">One step; inversion.</text>''', 'SN2 mechanism', 'In SN2 the nucleophile attacks from the side opposite the leaving group in one step. Rate = k[RX][Nu⁻], and the product has inverted configuration.')

L12C = {}

L12C['solutions'] = ('A solution is a uniform mixture; its concentration, vapour pressure and colligative properties follow simple laws for dilute solutions.', lesson(
    'Adding a non-volatile solute lowers vapour pressure, so boiling point rises, freezing point falls and osmotic pressure appears; these colligative properties depend only on the number of solute particles.',
    [p('<b>Concentration.</b> Mass % = (mass of solute/mass of solution) × 100. Mole fraction x = moles of a component/total moles. Molarity M = moles of solute per litre of solution (changes with temperature). Molality m = moles of solute per kg of solvent (does not change with temperature).'),
     p('<b>Solubility of gases.</b> Henry’s law: the partial pressure of a gas above a solution is proportional to its mole fraction in the solution, p = K_H x. Gases dissolve less at higher temperature. This explains bubbles in soda bottles and the bends in deep-sea divers.'),
     RAOULT,
     p('<b>Raoult’s law.</b> For a solution of volatile liquids, p_A = p°_A x_A and p_total = p_A + p_B. An <b>ideal</b> solution obeys it at all compositions (ΔH_mix = 0, ΔV_mix = 0), e.g. benzene + toluene. <i>Positive deviation</i> (ethanol + water... actually ethanol + acetone): A–B attractions weaker, higher vapour pressure, can form a minimum-boiling azeotrope. <i>Negative deviation</i> (chloroform + acetone): stronger attractions, lower vapour pressure, maximum-boiling azeotrope.'),
     p('<b>Colligative properties</b> (for a non-volatile solute): (1) Relative lowering of vapour pressure (p° − p)/p° = x_solute. (2) Elevation of boiling point ΔT_b = K_b m. (3) Depression of freezing point ΔT_f = K_f m (why salt is spread on icy roads). (4) Osmotic pressure π = CRT, used to find molar masses of proteins and polymers.'),
     p('<b>Osmosis.</b> Solvent moves through a semipermeable membrane from dilute to concentrated solution. Isotonic solutions have equal π. Blood cells swell in hypotonic and shrink in hypertonic solution. Applying more pressure than π reverses the flow: reverse osmosis purifies sea water.'),
     p('<b>Van ’t Hoff factor.</b> Electrolytes split into ions, giving more particles: i = observed colligative property/calculated value. NaCl i ≈ 2, CaCl₂ i ≈ 3; acetic acid in benzene pairs up (i ≈ 0.5). Then ΔT_f = iK_f m and π = iCRT.')],
    ['Molality does not change with temperature; molarity does.', 'Henry’s law p = K_H x for gases.', 'Raoult’s law p_A = p°_A x_A.', 'Colligative: ΔT_b = K_b m, ΔT_f = K_f m, π = CRT.', 'Electrolytes: multiply by i.'],
    box=['p_A = p°_A x_A', 'ΔT_b = iK_b m,  ΔT_f = iK_f m', 'π = iCRT', '(p° − p)/p° = x_solute'],
    example=('1.8 g of glucose (M = 180) is dissolved in 100 g of water. Find the boiling point elevation (K_b = 0.52 K kg/mol).', 'Moles of glucose = 1.8/180 = 0.01 mol.', 'Molality m = 0.01/0.1 kg = 0.1 mol/kg.', 'ΔT_b = 0.52 × 0.1 = 0.052 K, so water boils at 100.052 °C.'),
    mistakes=['Using litres of solution for molality (it uses kg of solvent).', 'Forgetting the van ’t Hoff factor for salts.', 'Colligative properties depend on number of particles, not their kind.']))
L12C['solutions'] = (L12C['solutions'][0], L12C['solutions'][1].replace('<i>Positive deviation</i> (ethanol + water... actually ethanol + acetone)', '<i>Positive deviation</i> (ethanol + acetone)'))

L12C['electrochemistry'] = ('Electrochemistry links chemical reactions and electricity: cells turn reactions into current, and electrolysis uses current to drive reactions.', lesson(
    'In a galvanic cell oxidation at the anode releases electrons that flow to the cathode; the cell’s emf follows from standard electrode potentials and the Nernst equation.',
    [CELL,
     p('<b>Galvanic cell.</b> Oxidation at the anode (−), reduction at the cathode (+). Daniell cell: Zn | Zn²⁺ || Cu²⁺ | Cu. Electrons flow from Zn to Cu outside; the salt bridge completes the circuit inside.'),
     p('<b>Electrode potential.</b> Measured against the standard hydrogen electrode (E° = 0). The more positive E°, the stronger the oxidising agent (more easily reduced). E°cell = E°cathode − E°anode. A positive E°cell means the reaction is spontaneous: ΔG° = −nFE°cell.'),
     p('<b>Nernst equation.</b> For Mⁿ⁺ + ne⁻ → M at 298 K: E = E° − (0.059/n) log(1/[Mⁿ⁺]). For a cell: E = E°cell − (0.059/n) log Q. At equilibrium E = 0, so E°cell = (0.059/n) log K_c.'),
     p('<b>Conductance.</b> Conductivity κ (S/m) of a solution; molar conductivity Λ_m = κ/C. Λ_m rises on dilution. Strong electrolytes: Λ_m = Λ°_m − A√C (nearly straight). Weak electrolytes rise sharply at low concentration. Kohlrausch’s law: Λ°_m = sum of the limiting ionic conductivities, used to find Λ° of weak electrolytes and their degree of dissociation α = Λ_m/Λ°_m.'),
     p('<b>Electrolysis.</b> Faraday’s first law: mass deposited m = ZIt = (M/nF) It, with F = 96500 C/mol. Second law: for the same charge, masses are in the ratio of equivalent weights. Products depend on electrode potentials and overpotential: electrolysis of aqueous NaCl gives H₂ at the cathode and Cl₂ at the anode.'),
     p('<b>Batteries and corrosion.</b> Primary (dry cell, mercury cell) cannot be recharged; secondary (lead storage battery, Ni–Cd) can. Fuel cells (H₂–O₂) convert fuel directly into electricity. Rusting of iron is an electrochemical process; it is prevented by painting, galvanising (zinc coat) or sacrificial anodes.')],
    ['Anode: oxidation (−) in a galvanic cell; cathode: reduction (+).', 'E°cell = E°cathode − E°anode; positive means spontaneous.', 'ΔG° = −nFE°.', 'Nernst: E = E° − (0.059/n) log Q.', 'Λ_m = κ/C; Kohlrausch’s law for Λ°.', 'm = (M/nF) It.'],
    box=['E°cell = E°cathode − E°anode', 'ΔG° = −nFE°cell', 'E = E° − (0.059/n) log Q', 'm = MIt / nF'],
    example=('Find E°cell and ΔG° for the Daniell cell (E°Zn = −0.76 V, E°Cu = +0.34 V).', 'E°cell = 0.34 − (−0.76) = 1.10 V.', 'n = 2 electrons.', 'ΔG° = −2 × 96500 × 1.10 = −212 300 J ≈ −212 kJ/mol (spontaneous).'),
    mistakes=['In electrolysis the anode is positive; in a galvanic cell it is negative. Oxidation is at the anode in both.', 'Do not multiply E° by the number of moles when balancing.', 'Molar conductivity increases on dilution even though conductivity decreases.']))

L12C['chemical-kinetics'] = ('Chemical kinetics studies how fast reactions go, what controls the rate, and how rate depends on concentration and temperature.', lesson(
    'Rate depends on concentration through the rate law (rate = k[A]ˣ[B]ʸ) and on temperature through the activation energy in the Arrhenius equation.',
    [p('<b>Rate.</b> For aA → products, rate = −(1/a) d[A]/dt. Average rate is over an interval; instantaneous rate is the slope of the concentration–time curve. Unit: mol L⁻¹ s⁻¹.'),
     p('<b>Rate law and order.</b> Rate = k[A]ˣ[B]ʸ, where x and y are found by experiment, not from the balanced equation. Order = x + y. Molecularity is the number of molecules colliding in one elementary step (1, 2 or 3) and is always a whole number.'),
     p('<b>Zero order.</b> Rate = k; [A] = [A]₀ − kt; t½ = [A]₀/2k. Example: decomposition of NH₃ on hot platinum.'),
     p('<b>First order.</b> Rate = k[A]; k = (2.303/t) log([A]₀/[A]); t½ = 0.693/k, independent of starting concentration. Radioactive decay and many decompositions are first order. A graph of log[A] against t is a straight line.'),
     p('<b>Pseudo first order.</b> When one reactant is in large excess its concentration hardly changes, so a higher-order reaction behaves as first order (hydrolysis of an ester in water).'),
     EA,
     p('<b>Temperature.</b> Rate roughly doubles for every 10 °C rise. Arrhenius equation k = A e^(−Eₐ/RT); log(k₂/k₁) = (Eₐ/2.303R)(1/T₁ − 1/T₂). Only collisions with energy ≥ Eₐ and the right orientation react (collision theory). Catalysts lower Eₐ without being used up and do not change ΔG or the equilibrium position.')],
    ['Rate law found by experiment; order can be fractional or zero.', 'Molecularity is a whole number for an elementary step.', 'Zero order: t½ = [A]₀/2k. First order: t½ = 0.693/k.', 'k = Ae^(−Eₐ/RT).', 'Catalyst lowers Eₐ.'],
    box=['k = (2.303/t) log([A]₀/[A])', 't½ = 0.693/k (first order)', 'log(k₂/k₁) = (Eₐ/2.303R)(1/T₁ − 1/T₂)'],
    example=('A first-order reaction has k = 0.0693 min⁻¹. How long does it take for 75% of the reactant to react?', 't½ = 0.693/0.0693 = 10 min.', '75% reacted means 25% left: two half-lives (100 → 50 → 25).', 'Time = 2 × 10 = 20 min.'),
    mistakes=['Reading the order from the balanced equation.', 'Half-life of a first-order reaction does not depend on concentration.', 'A catalyst speeds up both forward and backward reactions equally.']))

L12C['the-d-and-f-block-elements'] = ('Transition (d-block) and inner transition (f-block) elements show variable oxidation states, coloured ions, magnetism, catalysis and complex formation.', lesson(
    'd-block elements fill (n − 1)d orbitals; partly filled d orbitals explain their variable oxidation states, colour, paramagnetism and catalytic power.',
    [p('<b>Position and configuration.</b> Groups 3–12, general configuration (n − 1)d¹⁻¹⁰ ns¹⁻². Exceptions: Cr 3d⁵4s¹ and Cu 3d¹⁰4s¹ (half-filled and full d subshells are extra stable). Zn, Cd and Hg have full d¹⁰ and are not counted as typical transition elements.'),
     p('<b>Properties.</b> High melting points (strong metallic bonding from many unpaired electrons), variable oxidation states (Mn shows +2 to +7), coloured ions (d–d transitions; Sc³⁺, Ti⁴⁺, Zn²⁺ with d⁰ or d¹⁰ are colourless), paramagnetism μ = √(n(n + 2)) BM for n unpaired electrons, catalysis (Fe in Haber process, V₂O₅ in contact process), interstitial compounds and alloys.'),
     p('<b>Trends.</b> Atomic radii change little across a series. Second and third series atoms are almost the same size (Zr ≈ Hf) because of the lanthanoid contraction. Ionisation enthalpies rise slowly across.'),
     p('<b>Potassium dichromate K₂Cr₂O₇.</b> Made from chromite ore. Orange dichromate and yellow chromate interconvert with pH: Cr₂O₇²⁻ + 2OH⁻ ⇌ 2CrO₄²⁻ + H₂O. Strong oxidiser in acid: Cr₂O₇²⁻ + 14H⁺ + 6e⁻ → 2Cr³⁺ + 7H₂O.'),
     p('<b>Potassium permanganate KMnO₄.</b> Made from pyrolusite (MnO₂). Purple, strong oxidiser. In acid: MnO₄⁻ + 8H⁺ + 5e⁻ → Mn²⁺ + 4H₂O (it decolourises, so it acts as its own indicator in titrations).'),
     p('<b>f-block.</b> Lanthanoids (Ce to Lu) fill 4f; their common oxidation state is +3. <b>Lanthanoid contraction</b>: steady decrease in size from La to Lu because 4f electrons shield poorly. Actinoids (Th to Lr) fill 5f, show more oxidation states and are all radioactive.')],
    ['Configuration (n − 1)d¹⁻¹⁰ns¹⁻²; Cr and Cu exceptions.', 'Variable oxidation states, colour, paramagnetism, catalysis.', 'μ = √(n(n + 2)) BM.', 'Lanthanoid contraction makes Zr ≈ Hf.', 'K₂Cr₂O₇ and KMnO₄ are strong oxidisers in acid.'],
    box=['μ = √(n(n + 2)) BM', 'MnO₄⁻ + 8H⁺ + 5e⁻ → Mn²⁺ + 4H₂O', 'Cr₂O₇²⁻ + 14H⁺ + 6e⁻ → 2Cr³⁺ + 7H₂O'],
    example=('Find the spin-only magnetic moment of Fe²⁺ (Z = 26).', 'Fe: [Ar]3d⁶4s²; Fe²⁺ loses the 4s electrons: 3d⁶.', '3d⁶ has 4 unpaired electrons (one pair, four single).', 'μ = √(4 × 6) = √24 ≈ 4.9 BM.'),
    mistakes=['Transition metals lose 4s electrons before 3d when forming ions.', 'Zn²⁺ is colourless because d¹⁰ has no d–d transition.', 'Lanthanoid contraction affects the elements after the lanthanoids, not only the lanthanoids themselves.']))

L12C['coordination-compounds'] = ('Coordination compounds have a central metal bonded to ligands; Werner’s theory, IUPAC names, isomerism and crystal field theory explain their structure, colour and magnetism.', lesson(
    'A metal ion accepts lone pairs from ligands to form a complex; the number of bonds is its coordination number, and the ligands split the d orbitals, giving colour and magnetism.',
    [p('<b>Terms.</b> In [Co(NH₃)₆]Cl₃: central atom Co, ligands NH₃, coordination sphere in square brackets, counter ions Cl⁻, coordination number 6, oxidation state +3. Ligands can be unidentate (NH₃, Cl⁻), bidentate (en, C₂O₄²⁻) or polydentate (EDTA⁴⁻, hexadentate). Chelating ligands form rings and very stable complexes. Ambidentate ligands bind through either of two atoms (NO₂⁻ / ONO⁻, SCN⁻ / NCS⁻).'),
     p('<b>Werner’s theory.</b> Metals show primary valency (oxidation state, satisfied by ions, ionisable) and secondary valency (coordination number, satisfied by ligands, directional). E.g. CoCl₃·6NH₃ gives 3 AgCl per formula, so it is [Co(NH₃)₆]Cl₃.'),
     p('<b>Naming.</b> Cation first. Inside the sphere: ligands in alphabetical order (with prefixes di, tri…), then the metal with its oxidation state in Roman numerals; an anionic complex ends in -ate. [Co(NH₃)₄Cl₂]Cl is tetraamminedichloridocobalt(III) chloride. K₄[Fe(CN)₆] is potassium hexacyanidoferrate(II).'),
     p('<b>Isomerism.</b> Structural: ionisation, linkage, coordination, solvate. Stereo: geometrical (cis/trans in square planar MA₂B₂ and octahedral MA₄B₂; fac/mer in MA₃B₃) and optical (non-superimposable mirror images, e.g. [Co(en)₃]³⁺).'),
     p('<b>Valence bond theory.</b> Hybridisation gives the shape: sp³ tetrahedral, dsp² square planar, d²sp³ (inner orbital, low spin) or sp³d² (outer orbital, high spin) octahedral.'),
     CFT,
     p('<b>Crystal field theory.</b> Ligands are point charges that split d orbitals. Octahedral: t₂g lower, e_g higher, gap Δ₀. Spectrochemical series: I⁻ < Br⁻ < Cl⁻ < F⁻ < OH⁻ < H₂O < NH₃ < en < CN⁻ < CO. Strong-field ligands give large Δ₀ and pairing (low spin); weak-field give high spin. Colour comes from d–d transitions: the complex absorbs one colour and shows the complementary colour.'),
     p('<b>Uses.</b> EDTA titration for water hardness, cisplatin in cancer treatment, chlorophyll (Mg), haemoglobin (Fe), vitamin B₁₂ (Co), extraction of silver and gold with cyanide.')],
    ['Coordination number = number of ligand donor atoms bonded.', 'Werner: primary (ionisable) and secondary (ligand) valencies.', 'Name ligands alphabetically, then metal with oxidation state.', 'Geometrical and optical isomers.', 'CFT: Δ₀ and the spectrochemical series explain colour and spin.'],
    box=['Octahedral: t₂g (3) below e_g (2), gap Δ₀', 'Strong field: CN⁻, CO, en, NH₃', 'Weak field: I⁻, Br⁻, Cl⁻, F⁻'],
    example=('Explain why [Fe(CN)₆]³⁻ is weakly paramagnetic but [FeF₆]³⁻ is strongly paramagnetic.', 'Fe³⁺ is 3d⁵.', 'CN⁻ is a strong-field ligand: large Δ₀, electrons pair in t₂g (t₂g⁵): 1 unpaired electron.', 'F⁻ is weak-field: small Δ₀, high spin t₂g³e_g²: 5 unpaired electrons.'),
    mistakes=['Counting ligands instead of donor atoms for coordination number (en counts as 2).', 'Writing the metal before the ligands in the name.', 'Forgetting -ate for anionic complexes (ferrate, cuprate, argentate).']))

L12C['haloalkanes-and-haloarenes'] = ('Compounds with halogen atoms on carbon; haloalkanes undergo substitution and elimination, while haloarenes are much less reactive.', lesson(
    'The C–X bond is polar, so haloalkanes are attacked by nucleophiles (SN1, SN2) or lose HX (elimination); in haloarenes resonance makes the C–X bond stronger and less reactive.',
    [p('<b>Classification and naming.</b> Primary, secondary and tertiary haloalkanes by the carbon holding X; allylic, benzylic, vinylic and aryl halides by position. Name as halo-alkanes: CH₃CHBrCH₃ is 2-bromopropane.'),
     p('<b>Preparation.</b> From alcohols with HX, PCl₅, PCl₃ or SOCl₂ (SOCl₂ is best: by-products SO₂ and HCl are gases). From alkenes by adding HX (Markovnikov; peroxide effect for HBr gives anti-Markovnikov). Halogen exchange: Finkelstein (NaI in acetone), Swarts (AgF). Haloarenes: electrophilic substitution with X₂/FeX₃, or from diazonium salts (Sandmeyer).'),
     SN,
     p('<b>SN2.</b> One step, rate = k[RX][Nu⁻], inversion of configuration (Walden inversion). Fastest for CH₃X > 1° > 2° > 3° because bulky groups block back-side attack.'),
     p('<b>SN1.</b> Two steps: RX slowly ionises to a carbocation, then the nucleophile attacks. Rate = k[RX]. Fastest for 3° > 2° > 1° (more stable carbocations), favoured by polar protic solvents. Gives racemisation for chiral substrates.'),
     p('<b>Elimination.</b> With alcoholic KOH, β-elimination gives alkenes. Saytzeff rule: the more substituted alkene is the main product. Substitution versus elimination: strong, bulky bases and heat favour elimination.'),
     p('<b>Reactions with metals.</b> Grignard reagent RMgX forms with Mg in dry ether; Wurtz reaction (2RX + 2Na → R–R) joins two alkyl groups.'),
     p('<b>Haloarenes.</b> Less reactive to nucleophiles because of resonance (partial double bond), sp² carbon and repulsion from the ring electrons. Substitution needs harsh conditions (Dow process) or electron-withdrawing groups (–NO₂) at ortho/para. Halogen is ortho/para directing but deactivating in electrophilic substitution.'),
     p('<b>Uses and concerns.</b> CHCl₃ (anaesthetic once; forms poisonous phosgene in air), CCl₄ and freons (deplete ozone), DDT (persists in food chains).')],
    ['Polar C–X bond: carbon is δ+.', 'SN2: one step, inversion, CH₃X fastest.', 'SN1: carbocation, racemisation, 3° fastest.', 'Saytzeff: more substituted alkene.', 'Haloarenes resist nucleophilic substitution.'],
    box=['SN2 rate = k[RX][Nu⁻]', 'SN1 rate = k[RX]', 'Reactivity of RX: RI > RBr > RCl > RF'],
    example=('Which reacts faster by SN1: (CH₃)₃CBr or CH₃CH₂Br? Why?', 'SN1 goes through a carbocation.', '(CH₃)₃C⁺ is tertiary, stabilised by three alkyl groups (hyperconjugation and +I effect).', 'So (CH₃)₃CBr reacts faster by SN1; CH₃CH₂Br prefers SN2.'),
    mistakes=['SN1 gives racemic mixtures, SN2 gives inversion; do not swap them.', 'Aqueous KOH gives alcohols (substitution); alcoholic KOH gives alkenes (elimination).', 'Halogens deactivate the ring yet direct ortho/para.']))

L12C['alcohols-phenols-and-ethers'] = ('Alcohols and phenols carry –OH groups; ethers have R–O–R. Their preparation, acidity and reactions follow from the polar O–H and C–O bonds.', lesson(
    'The –OH group makes alcohols and phenols hydrogen-bonded and weakly acidic; phenol is more acidic because its anion is stabilised by resonance.',
    [p('<b>Classification and naming.</b> Monohydric, dihydric (glycol), trihydric (glycerol); primary, secondary, tertiary alcohols. Name with -ol: CH₃CH(OH)CH₃ is propan-2-ol. Ethers: methoxyethane (CH₃OC₂H₅).'),
     p('<b>Preparing alcohols.</b> Acid-catalysed hydration of alkenes (Markovnikov); hydroboration–oxidation (anti-Markovnikov); reduction of aldehydes, ketones and acids (LiAlH₄, NaBH₄, H₂/catalyst); Grignard reagents with HCHO (1°), other aldehydes (2°) and ketones (3°).'),
     p('<b>Preparing phenol.</b> From haloarenes (NaOH at high T, P), benzenesulphonic acid (fusion with NaOH), diazonium salts (warm with water), and cumene (oxidise to cumene hydroperoxide, then acid: phenol + acetone).'),
     p('<b>Physical properties.</b> Hydrogen bonding gives high boiling points and solubility in water, which fall as the alkyl chain grows.'),
     p('<b>Acidity.</b> Alcohols react with Na to give H₂; they are weaker acids than water. Phenol is more acidic (pKa ≈ 10) because the phenoxide ion is resonance-stabilised. Electron-withdrawing groups (–NO₂) at ortho/para raise acidity (picric acid is quite strong); electron-donating groups (–CH₃) lower it.'),
     p('<b>Reactions of alcohols.</b> Esterification with acids; with HX (Lucas test: 3° turbid at once, 2° in minutes, 1° not at room temperature); dehydration with conc. H₂SO₄ to alkenes (3° easiest); oxidation: 1° → aldehyde (PCC) → acid; 2° → ketone; 3° resist mild oxidation.'),
     p('<b>Reactions of phenol.</b> –OH activates the ring (ortho/para): bromine water gives a white precipitate of 2,4,6-tribromophenol; dilute HNO₃ gives o- and p-nitrophenol; Kolbe’s reaction (CO₂/NaOH) gives salicylic acid; Reimer–Tiemann (CHCl₃/NaOH) gives salicylaldehyde.'),
     p('<b>Ethers.</b> Williamson synthesis: RONa + R′X → ROR′ (R′X should be primary). Ethers are fairly unreactive; with HI they split (C–O cleavage). Anisole undergoes ortho/para substitution.')],
    ['Hydrogen bonding raises boiling points.', 'Phenol is more acidic than alcohols (resonance).', 'Lucas test distinguishes 1°, 2°, 3° alcohols.', '1° alcohol → aldehyde → acid; 2° → ketone.', 'Williamson synthesis makes ethers.'],
    box=['Acidity: picric acid > phenol > water > alcohols', 'R–OH + PCC → R–CHO (1°)', 'RONa + R′X → R–O–R′ + NaX'],
    example=('Why is o-nitrophenol steam volatile but p-nitrophenol is not?', 'o-Nitrophenol forms an intramolecular hydrogen bond (within one molecule).', 'p-Nitrophenol forms intermolecular hydrogen bonds between molecules, which hold them together.', 'So o-nitrophenol has the lower boiling point and distils with steam.'),
    mistakes=['Phenol does not react with NaHCO₃ (carboxylic acids do).', 'In Williamson synthesis a tertiary halide gives elimination, not ether.', 'Tertiary alcohols react fastest in Lucas test but resist oxidation.']))

L12C['aldehydes-ketones-and-carboxylic-acids'] = ('Compounds with the carbonyl group C=O: aldehydes and ketones undergo nucleophilic addition, and carboxylic acids are acidic and form derivatives.', lesson(
    'The polar C=O bond makes carbon an electrophile, so nucleophiles add to aldehydes and ketones; in –COOH the same group makes the O–H acidic.',
    [p('<b>Structure.</b> The carbonyl carbon is sp², trigonal planar, with a polar C=O bond (Cδ+, Oδ−). Aldehydes have at least one H on the carbonyl carbon; ketones have two carbon groups.'),
     p('<b>Preparation.</b> Oxidation of alcohols (1° → aldehyde, 2° → ketone); ozonolysis of alkenes; Rosenmund reduction (RCOCl + H₂/Pd–BaSO₄ → RCHO); Stephen reaction (nitrile → aldehyde); Etard reaction and Gattermann–Koch for benzaldehyde; Friedel–Crafts acylation for aromatic ketones.'),
     p('<b>Nucleophilic addition.</b> Aldehydes are more reactive than ketones (less crowded, carbon more positive). HCN → cyanohydrin; NaHSO₃ → bisulphite adduct; Grignard → alcohols; alcohols → hemiacetals and acetals; ammonia derivatives (NH₂–Z) → oximes, hydrazones, 2,4-DNP derivatives (used to identify carbonyls).'),
     p('<b>Reduction and oxidation.</b> Reduction: to alcohols (NaBH₄), to hydrocarbons (Clemmensen Zn–Hg/HCl, Wolff–Kishner NH₂NH₂/KOH). Aldehydes are easily oxidised: Tollens’ reagent gives a silver mirror, Fehling’s solution a red precipitate. Ketones do not give these tests. Iodoform test: methyl ketones (and ethanal) give yellow CHI₃.'),
     p('<b>α-Hydrogen reactions.</b> Aldol condensation: aldehydes/ketones with α-H in dilute NaOH give β-hydroxy carbonyls, which lose water to α,β-unsaturated compounds. Cannizzaro: aldehydes without α-H (HCHO, C₆H₅CHO) in conc. NaOH give an alcohol and a carboxylate salt.'),
     p('<b>Carboxylic acids.</b> Made by oxidising 1° alcohols, aldehydes or alkylbenzenes, or hydrolysing nitriles. Strongly hydrogen-bonded (dimers). Acidic because the carboxylate ion is resonance-stabilised; electron-withdrawing groups increase acidity (Cl₃CCOOH > ClCH₂COOH > CH₃COOH). They react with NaHCO₃ releasing CO₂.'),
     p('<b>Reactions of acids.</b> Form acid chlorides (SOCl₂), esters (with alcohol and acid catalyst), anhydrides and amides. Decarboxylation with soda lime gives alkanes; HVZ reaction gives α-haloacids; –COOH is meta directing on a benzene ring.')],
    ['C=O is polar; carbon is attacked by nucleophiles.', 'Aldehydes more reactive than ketones.', 'Tollens’ and Fehling’s tests detect aldehydes.', 'Aldol needs α-H; Cannizzaro needs no α-H.', 'Electron-withdrawing groups raise acid strength.'],
    box=['RCHO + [Ag(NH₃)₂]⁺ → RCOO⁻ + Ag (mirror)', 'Clemmensen: C=O → CH₂ (Zn–Hg/HCl)', 'Acidity: Cl₃CCOOH > Cl₂CHCOOH > ClCH₂COOH > CH₃COOH'],
    example=('How would you tell ethanal from propanone using one test?', 'Tollens’ test.', 'Ethanal (an aldehyde) is oxidised and gives a silver mirror.', 'Propanone (a ketone) gives no mirror. (Both give the iodoform test, so that test does not tell them apart.)'),
    mistakes=['Ketones do not reduce Tollens’ or Fehling’s reagent.', 'Benzaldehyde has no α-H, so it undergoes Cannizzaro, not aldol (alone).', 'Carboxylic acids do not give typical carbonyl addition reactions, because of resonance.']))

L12C['amines'] = ('Amines are organic derivatives of ammonia; their lone pair makes them basic and nucleophilic, and aromatic amines form useful diazonium salts.', lesson(
    'Replacing H atoms of ammonia by alkyl or aryl groups gives amines; the nitrogen lone pair makes them bases, and aniline’s lone pair is partly shared with the ring, so it is a weaker base.',
    [p('<b>Classification.</b> Primary (RNH₂), secondary (R₂NH), tertiary (R₃N). Name as alkanamines: CH₃CH₂NH₂ is ethanamine; C₆H₅NH₂ is aniline (benzenamine).'),
     p('<b>Preparation.</b> Reduction of nitro compounds (Fe/HCl, or H₂/Pd); ammonolysis of alkyl halides (gives a mixture); reduction of nitriles and amides (LiAlH₄); Gabriel phthalimide synthesis (pure 1° aliphatic amines); Hofmann bromamide degradation (RCONH₂ + Br₂ + 4NaOH → RNH₂, one carbon fewer).'),
     p('<b>Basicity.</b> Aliphatic amines are stronger bases than ammonia (+I effect of alkyl groups). In water the order for ethyl amines is 2° > 3° > 1° > NH₃ (hydration and crowding also matter). Aromatic amines are weaker bases than ammonia because the lone pair is delocalised into the ring.'),
     p('<b>Reactions.</b> Alkylation and acylation (acetanilide formation protects –NH₂); carbylamine test: 1° amines with CHCl₃/KOH give foul-smelling isocyanides; with nitrous acid, aliphatic 1° amines give N₂ (and alcohols), aromatic 1° amines give diazonium salts at 0–5 °C. Hinsberg’s reagent (benzenesulphonyl chloride) tells 1°, 2° and 3° amines apart.'),
     p('<b>Aniline and the ring.</b> –NH₂ strongly activates ortho/para: bromine water gives 2,4,6-tribromoaniline at once. To get one substitution, first acetylate. Direct nitration gives some meta product because anilinium ion forms in acid.'),
     p('<b>Diazonium salts.</b> C₆H₅N₂⁺Cl⁻, stable only when cold. N₂ is replaced in Sandmeyer (CuCl, CuBr, CuCN), with KI, with HBF₄ (Balz–Schiemann, F), with water (phenol) or H₃PO₂ (benzene). Coupling with phenol or aniline gives brightly coloured azo dyes (e.g. p-hydroxyazobenzene, orange).')],
    ['Amines are bases because of the N lone pair.', 'Aliphatic amines > NH₃ > aniline in basic strength.', 'Gabriel synthesis gives pure 1° amines; Hofmann loses one carbon.', 'Carbylamine test detects 1° amines.', 'Diazonium salts make many aromatic compounds and azo dyes.'],
    box=['RCONH₂ + Br₂ + 4NaOH → RNH₂ + Na₂CO₃ + 2NaBr + 2H₂O', 'ArNH₂ + NaNO₂ + 2HCl (0–5 °C) → ArN₂⁺Cl⁻', 'ArN₂⁺ + CuCl → ArCl + N₂'],
    example=('Why is aniline a weaker base than methylamine?', 'In methylamine, the CH₃ group pushes electrons onto N (+I), making the lone pair more available.', 'In aniline the lone pair is delocalised into the benzene ring by resonance.', 'So it is less available to accept a proton: aniline is the weaker base.'),
    mistakes=['Gabriel synthesis cannot make aromatic amines.', 'Diazonium salts must be kept at 0–5 °C.', 'Tertiary amines do not react with Hinsberg’s reagent.']))

L12C['biomolecules'] = ('Carbohydrates, proteins, nucleic acids, vitamins and hormones are the molecules of life; their structures explain their roles.', lesson(
    'Carbohydrates store energy, proteins (chains of amino acids) do most cell work, and nucleic acids (DNA, RNA) carry and use genetic information.',
    [p('<b>Carbohydrates.</b> Polyhydroxy aldehydes or ketones. Monosaccharides (glucose, fructose), disaccharides (sucrose = glucose + fructose; maltose; lactose), polysaccharides (starch = amylose + amylopectin, cellulose, glycogen). Reducing sugars (free aldehyde or ketone group) reduce Tollens’ and Fehling’s; sucrose is non-reducing.'),
     p('<b>Glucose.</b> C₆H₁₂O₆, an aldohexose. Evidence: forms an oxime (C=O), pentaacetate (5 –OH), gluconic acid with bromine water (–CHO), n-hexane with HI (straight chain). It exists mostly as a six-membered ring (pyranose) with α and β forms (anomers), which explains mutarotation and why it does not give some aldehyde tests.'),
     p('<b>Proteins.</b> Polymers of α-amino acids joined by peptide bonds (–CO–NH–). Amino acids exist as zwitterions. Essential amino acids must come from food. Structure: primary (sequence), secondary (α-helix, β-pleated sheet, from H-bonds), tertiary (overall folding), quaternary (several chains). Denaturation (heat, pH) destroys higher structure, as when egg white sets; the primary structure stays.'),
     p('<b>Enzymes.</b> Protein catalysts, highly specific, working at body temperature and pH.'),
     p('<b>Nucleic acids.</b> Polymers of nucleotides (base + pentose sugar + phosphate). DNA: deoxyribose; bases A, G, C, T; double helix with A=T and G≡C pairing. RNA: ribose; A, G, C, U; usually single-stranded (mRNA, tRNA, rRNA). DNA stores genetic information and replicates; RNA makes proteins.'),
     p('<b>Vitamins and hormones</b> (for reference). Fat-soluble A, D, E, K are stored in the body; water-soluble B and C must be taken regularly. Deficiencies: A night blindness, D rickets, C scurvy, B₁ beriberi. Hormones are chemical messengers (insulin, thyroxine, adrenaline).')],
    ['Reducing sugars have a free C=O group; sucrose is non-reducing.', 'Glucose exists as α and β pyranose rings.', 'Peptide bond: –CO–NH–.', 'Protein structure: primary to quaternary; denaturation keeps the primary.', 'DNA: A–T, G–C, deoxyribose; RNA: uracil, ribose.'],
    box=['Sucrose → glucose + fructose (invert sugar)', 'Peptide bond: –CO–NH–', 'DNA pairs: A=T, G≡C'],
    example=('Why is sucrose a non-reducing sugar while maltose is reducing?', 'In sucrose the glycosidic bond joins C1 of glucose to C2 of fructose: both reducing groups are used.', 'In maltose the bond joins C1 of one glucose to C4 of the other, leaving a free C1 hemiacetal.', 'That free group can open to an aldehyde, so maltose reduces Fehling’s solution.'),
    mistakes=['Starch and cellulose are both glucose polymers but with α and β links respectively.', 'Denaturation does not break peptide bonds.', 'Uracil is in RNA, thymine in DNA.']))
