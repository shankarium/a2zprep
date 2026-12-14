"""Class 11 Chemistry (NCERT): theory lessons. Original explanations by A2Z Prep."""
from schoollib import *

RD = '#e03131'

MOLE = fig(330, 120, f'''<g font-size="12" font-weight="700" text-anchor="middle"><rect x="10" y="40" width="90" height="40" rx="8" fill="{BL}" fill-opacity=".2" stroke="{BL}"/><text x="55" y="65">mass (g)</text>
<rect x="125" y="40" width="80" height="40" rx="8" fill="{OR}" fill-opacity=".2" stroke="{OR}"/><text x="165" y="65">moles</text><rect x="230" y="40" width="90" height="40" rx="8" fill="{GR}" fill-opacity=".2" stroke="{GR}"/><text x="275" y="65">particles</text>
<text x="112" y="30">÷ M</text><text x="217" y="30">× N_A</text><text x="165" y="110">gas at STP: 1 mol = 22.7 L</text></g><path d="M100 60H122M205 60H227" stroke="currentColor" stroke-width="2"/>''', 'Converting between mass, moles and particles', 'Divide mass by molar mass to get moles; multiply moles by Avogadro’s number (6.022 × 10²³) to get particles.')

ORB = fig(330, 120, f'''<circle cx="50" cy="60" r="32" fill="{BL}" fill-opacity=".25" stroke="{BL}" stroke-width="2"/><text x="44" y="110" font-size="12" font-weight="700">s</text>
<ellipse cx="140" cy="38" rx="14" ry="24" fill="{OR}" fill-opacity=".3" stroke="{OR}" stroke-width="2"/><ellipse cx="140" cy="82" rx="14" ry="24" fill="{OR}" fill-opacity=".3" stroke="{OR}" stroke-width="2"/><text x="134" y="114" font-size="12" font-weight="700">p</text>
{''.join(f'<ellipse cx="{250 + 22 * math.cos(a)}" cy="{60 + 22 * math.sin(a)}" rx="16" ry="8" transform="rotate({math.degrees(a)} {250 + 22 * math.cos(a)} {60 + 22 * math.sin(a)})" fill="{GR}" fill-opacity=".3" stroke="{GR}" stroke-width="2"/>' for a in (0.785, 2.356, 3.927, 5.498))}<text x="244" y="114" font-size="12" font-weight="700">d</text>''',
          'Shapes of s, p and d orbitals', 's orbitals are spherical, p orbitals are dumb-bells along an axis, and most d orbitals have four lobes.')

PT = fig(330, 160, ''.join(f'<rect x="{10 + c * 17}" y="{20 + r * 20}" width="16" height="19" fill="{BL if c < 2 else (OR if c < 12 else GR)}" fill-opacity=".5"/>' for r in range(6) for c in range(18) if (r == 0 and c in (0, 17)) or (r in (1, 2) and (c < 2 or c >= 12)) or (r >= 3)) + f'''<g font-size="11" font-weight="700"><text x="12" y="150" fill="{BL}">s-block</text><text x="90" y="150" fill="{OR}">d-block</text><text x="230" y="150" fill="{GR}">p-block</text></g>
<path d="M60 14H300" stroke="{RD}" stroke-width="2"/><path d="M294 9l7 5-7 5" fill="{RD}"/><text x="120" y="10" font-size="10" fill="{RD}">across: radius ↓, IE ↑, EN ↑</text>''',
         'Blocks of the periodic table and trends', 'Across a period atoms get smaller and hold electrons more tightly (ionisation enthalpy and electronegativity rise); down a group atoms get bigger and these fall.')

VSEPR = fig(340, 140, f'''<g stroke="currentColor" stroke-width="2.5" fill="none"><path d="M30 65H90"/><path d="M130 80L160 45L190 80M160 45"/><path d="M240 65L270 40M270 40L300 65M270 40V90"/></g>
<g fill="{BL}"><circle cx="30" cy="65" r="7"/><circle cx="90" cy="65" r="7"/><circle cx="130" cy="80" r="7"/><circle cx="190" cy="80" r="7"/><circle cx="240" cy="65" r="7"/><circle cx="300" cy="65" r="7"/><circle cx="270" cy="90" r="7"/></g>
<g fill="{RD}"><circle cx="60" cy="65" r="9"/><circle cx="160" cy="45" r="9"/><circle cx="270" cy="40" r="9"/></g><ellipse cx="160" cy="28" rx="10" ry="6" fill="{OR}" fill-opacity=".5"/><ellipse cx="148" cy="30" rx="10" ry="6" fill="{OR}" fill-opacity=".5"/>
<g font-size="11" font-weight="700"><text x="20" y="110">linear 180° (CO₂)</text><text x="122" y="110">bent 104.5° (H₂O)</text><text x="236" y="120">pyramidal 107°</text><text x="250" y="134">(NH₃)</text></g>''',
            'Shapes predicted by VSEPR theory', 'Electron pairs around the central atom push apart. Lone pairs push harder than bonding pairs, so water is bent (104.5°) rather than tetrahedral (109.5°).')

ENTH = fig(320, 170, f'''<path d="M30 20V150H300" stroke="currentColor" fill="none"/><path d="M60 50H130" stroke="{BL}" stroke-width="4"/><path d="M190 120H270" stroke="{GR}" stroke-width="4"/><path d="M160 52V118" stroke="{OR}" stroke-width="2"/><path d="M155 110l5 8 5-8" fill="{OR}"/>
<g font-size="12" font-weight="700"><text x="60" y="42" fill="{BL}">reactants</text><text x="190" y="140" fill="{GR}">products</text><text x="168" y="90" fill="{OR}">ΔH < 0 (heat out)</text><text x="10" y="18">H</text></g>''', 'Enthalpy diagram for an exothermic reaction', 'In an exothermic reaction the products have less enthalpy than the reactants; the difference is released as heat, so ΔH is negative.')

EQ = fig(320, 180, f'''<path d="M30 20V160H300" stroke="currentColor" fill="none"/><path d="M30 30C90 40 120 100 300 105" stroke="{BL}" stroke-width="3" fill="none"/><path d="M30 155C90 145 120 95 300 85" stroke="{OR}" stroke-width="3" fill="none"/><path d="M170 20V160" stroke="{MU if False else '#6b7394'}" stroke-dasharray="4 3"/>
<g font-size="12" font-weight="700"><text x="60" y="26" fill="{BL}">reactants</text><text x="60" y="150" fill="{OR}">products</text><text x="176" y="12" font-size="11">equilibrium: concentrations</text><text x="176" y="26" font-size="11">stay constant →</text></g>''', 'Concentrations reaching equilibrium', 'Reactants fall and products rise until the forward and backward rates are equal; after that both concentrations stay constant (dynamic equilibrium).')

HYB = fig(320, 120, f'''<g font-size="13" font-weight="700" text-anchor="middle"><text x="50" y="40">CH₄</text><text x="160" y="40">C₂H₄</text><text x="270" y="40">C₂H₂</text><text x="50" y="70" fill="{BL}">sp³</text><text x="160" y="70" fill="{OR}">sp²</text><text x="270" y="70" fill="{GR}">sp</text>
<text x="50" y="98" font-size="11">109.5°, single</text><text x="160" y="98" font-size="11">120°, one C=C</text><text x="270" y="98" font-size="11">180°, one C≡C</text></g>''', 'Hybridisation of carbon in alkanes, alkenes and alkynes', 'Carbon is sp³ in alkanes (tetrahedral), sp² in alkenes (planar) and sp in alkynes (linear).')

L11C = {}
L11C['some-basic-concepts-of-chemistry'] = ('Chemistry counts atoms using the mole; laws of chemical combination, formulas and stoichiometry let you calculate amounts in reactions.', lesson(
    'One mole contains 6.022 × 10²³ particles and has a mass equal to the molar mass in grams, so balanced equations let you calculate exact amounts of reactants and products.',
    [p('<b>Matter and measurement.</b> SI units, scientific notation and significant figures (as in physics) are used throughout. Precision is closeness of repeated results; accuracy is closeness to the true value.'),
     p('<b>Laws of chemical combination.</b> Conservation of mass (Lavoisier), definite proportions (Proust), multiple proportions (Dalton), Gay-Lussac’s law of gaseous volumes, Avogadro’s law (equal volumes of gases at the same T and P contain equal numbers of molecules). Dalton’s atomic theory explained them.'),
     p('<b>Atomic and molecular mass.</b> Measured in u (1/12 of the mass of a ¹²C atom). Average atomic mass weights isotopes by abundance: Cl = 0.75 × 35 + 0.25 × 37 ≈ 35.5 u. Molecular mass = sum of atomic masses; formula mass for ionic compounds.'),
     MOLE,
     p('<b>The mole.</b> 1 mol = 6.022 × 10²³ particles (Avogadro’s number N_A). Molar mass in g/mol equals the molecular mass in u. Moles = mass/molar mass. One mole of an ideal gas occupies 22.7 L at STP (1 bar, 273.15 K).'),
     p('<b>Formulas.</b> Percentage composition from the formula; empirical formula (simplest whole-number ratio) from percentages: divide by atomic masses, divide by the smallest, round. Molecular formula = n × empirical formula, where n = molar mass/empirical formula mass.'),
     p('<b>Stoichiometry.</b> Balanced equations give mole ratios. The limiting reagent is used up first and decides the amount of product. Concentration terms: mass %, mole fraction, molarity (mol/L of solution) and molality (mol/kg of solvent).')],
    ['Laws of chemical combination explained by Dalton’s theory.', '1 mol = 6.022 × 10²³ particles.', 'moles = mass/molar mass.', 'Empirical → molecular formula with n = M/empirical mass.', 'Limiting reagent decides product amount.'],
    box=['n = m / M', 'N = n × N_A', 'Molarity M = n / V(L)', 'Molality m = n / kg solvent'],
    example=('How many moles and molecules are in 36 g of water?', 'Molar mass of H₂O = 18 g/mol.', 'n = 36/18 = 2 mol.', 'Molecules = 2 × 6.022 × 10²³ = 1.204 × 10²⁴.'),
    mistakes=['Molarity uses litres of solution; molality uses kg of solvent.', 'Not balancing the equation before using mole ratios.', 'The reagent in smaller mass is not always the limiting one: compare moles.']))

L11C['structure-of-atom'] = ('Atoms have a tiny nucleus with electrons arranged in energy levels; quantum numbers and rules for filling orbitals give electronic configurations.', lesson(
    'Electrons occupy orbitals described by quantum numbers; filling follows the Aufbau principle, Pauli’s exclusion principle and Hund’s rule.',
    [p('<b>Subatomic particles.</b> Electron (Thomson’s cathode rays, e/m), proton, neutron (Chadwick). Atomic number Z = protons; mass number A = protons + neutrons. Isotopes, isobars, isotones. Rutherford’s gold foil experiment showed a small dense nucleus.'),
     p('<b>Light and quantum ideas.</b> Electromagnetic radiation c = νλ. Planck: energy comes in quanta E = hν. Photoelectric effect supports photons. Line spectra of hydrogen: Balmer, Lyman, Paschen series.'),
     p('<b>Bohr model for hydrogen.</b> Fixed orbits with Eₙ = −2.18 × 10⁻¹⁸/n² J; transitions emit or absorb ΔE = hν. Works only for one-electron species.'),
     p('<b>Quantum mechanical model.</b> de Broglie: λ = h/mv. Heisenberg: Δx·Δp ≥ h/4π, so exact orbits are impossible. An orbital is a region with high probability of finding an electron (from Schrödinger’s equation).'),
     ORB,
     p('<b>Quantum numbers.</b> n (shell, size, energy), l = 0 to n − 1 (subshell: s, p, d, f; shape), mₗ = −l to +l (orientation), mₛ = ±½ (spin). Number of orbitals in a shell = n²; electrons = 2n². Nodes: radial n − l − 1, angular l.'),
     p('<b>Filling orbitals.</b> Aufbau: fill in order of increasing n + l (1s, 2s, 2p, 3s, 3p, 4s, 3d, 4p, …). Pauli: no two electrons have the same four quantum numbers (max 2 per orbital, opposite spins). Hund: in equal-energy orbitals, fill singly first with parallel spins. Exceptions: Cr 3d⁵4s¹, Cu 3d¹⁰4s¹ (half-filled and full subshells are extra stable).')],
    ['Z = protons; A = protons + neutrons.', 'E = hν; λ = h/mv.', 'Heisenberg uncertainty principle.', 'n, l, mₗ, mₛ quantum numbers.', 'Aufbau (n + l), Pauli, Hund.', 'Cr and Cu exceptions.'],
    box=['E = hν = hc/λ', 'λ = h / mv', 'Δx · Δp ≥ h/4π', 'Max electrons in shell n = 2n²'],
    example=('Write the electronic configuration of iron (Z = 26).', 'Fill by n + l: 1s² 2s² 2p⁶ 3s² 3p⁶ (18 electrons).', 'Then 4s² (20), then 3d⁶ (26).', 'Fe: 1s² 2s² 2p⁶ 3s² 3p⁶ 3d⁶ 4s² or [Ar] 3d⁶ 4s².'),
    mistakes=['4s fills before 3d, but 4s electrons are removed first when ions form.', 'l can only go up to n − 1 (no 2d orbital).', 'An orbital holds at most two electrons.']))

L11C['classification-of-elements-and-periodicity-in-properties'] = ('Elements are arranged by atomic number; properties such as atomic radius, ionisation enthalpy and electronegativity change regularly across periods and down groups.', lesson(
    'The modern periodic law says properties are periodic functions of atomic number; across a period atoms shrink and hold electrons more tightly, down a group they grow and hold them less tightly.',
    [p('<b>History.</b> Döbereiner’s triads, Newlands’ octaves, Mendeleev’s table by atomic mass (with gaps for undiscovered elements such as eka-silicon = germanium). Moseley showed atomic number is more fundamental: modern periodic law.'),
     PT,
     p('<b>Structure of the table.</b> 7 periods (number of shells) and 18 groups. Blocks by the subshell being filled: s-block (groups 1–2, reactive metals), p-block (13–18), d-block (transition metals, 3–12), f-block (lanthanoids and actinoids). IUPAC names for new elements use numerical roots (e.g. 120 = unbinilium, Ubn).'),
     p('<b>Atomic radius.</b> Decreases across a period (nuclear charge rises, same shell) and increases down a group (new shells). Cations are smaller than their atoms; anions larger. Isoelectronic ions: more protons, smaller radius (O²⁻ > F⁻ > Na⁺ > Mg²⁺).'),
     p('<b>Ionisation enthalpy.</b> Energy to remove the outermost electron from a gaseous atom. Increases across a period, decreases down a group. Exceptions: B < Be and O < N (half-filled and full subshells are stable). Successive ionisation enthalpies increase.'),
     p('<b>Electron gain enthalpy and electronegativity.</b> Electron gain enthalpy generally becomes more negative across a period; Cl has the most negative value (F’s small size causes repulsion). Electronegativity (Pauling scale) rises across a period and falls down a group; F is the most electronegative (4.0).'),
     p('<b>Chemical trends.</b> Metallic character falls across a period and rises down a group. Oxides: metal oxides are basic, non-metal oxides acidic, some (Al₂O₃) amphoteric. Diagonal relationship: Li–Mg, Be–Al, B–Si show similar properties.')],
    ['Modern periodic law uses atomic number.', 's, p, d, f blocks.', 'Radius ↓ across, ↑ down.', 'IE ↑ across, ↓ down (Be > B, N > O exceptions).', 'Electronegativity highest for F; Cl has the most negative electron gain enthalpy.'],
    box=['Across a period: radius ↓, IE ↑, EN ↑', 'Down a group: radius ↑, IE ↓, EN ↓', 'Isoelectronic: more Z, smaller size'],
    example=('Arrange N, O, F in increasing first ionisation enthalpy.', 'Across a period IE generally rises: N < O < F expected.', 'But N has a stable half-filled 2p³, so its IE is higher than O’s.', 'Correct order: O < N < F.'),
    mistakes=['F does not have the most negative electron gain enthalpy; Cl does.', 'Cations are smaller than parent atoms.', 'Mendeleev used atomic mass, not atomic number.']))

L11C['chemical-bonding-and-molecular-structure'] = ('Atoms bond by transferring or sharing electrons; Lewis structures, VSEPR, hybridisation and molecular orbital theory explain shapes and properties.', lesson(
    'Atoms bond to reach stable electron arrangements: ionic bonds by transfer, covalent bonds by sharing; VSEPR and hybridisation predict molecular shapes.',
    [p('<b>Octet rule and Lewis structures.</b> Atoms tend to have eight valence electrons. Formal charge = valence electrons − non-bonding electrons − ½ bonding electrons. Exceptions: incomplete octet (BF₃), expanded octet (PCl₅, SF₆), odd electrons (NO).'),
     p('<b>Ionic bonds.</b> Formed by transfer from metal to non-metal; strength measured by lattice enthalpy. Born–Haber cycles relate it to ionisation and electron gain enthalpies.'),
     p('<b>Covalent bonds and parameters.</b> Bond length, bond angle, bond enthalpy, bond order (more bonds, shorter and stronger). Resonance: real structure is a hybrid of canonical forms (O₃, CO₃²⁻). Polar bonds and dipole moment μ = q × d; CO₂ and BF₃ are non-polar despite polar bonds (symmetry); NH₃ and H₂O are polar.'),
     VSEPR,
     p('<b>VSEPR theory.</b> Electron pairs repel; lone pair–lone pair > lone pair–bond pair > bond pair–bond pair. Two pairs: linear; three: trigonal planar; four: tetrahedral (CH₄ 109.5°, NH₃ 107°, H₂O 104.5°); five: trigonal bipyramidal (PCl₅); six: octahedral (SF₆).'),
     p('<b>Valence bond theory and hybridisation.</b> Bonds form by overlap of half-filled orbitals: σ (head-on) and π (sideways, weaker). Hybridisation: sp (linear, BeCl₂, C₂H₂), sp² (trigonal planar, BF₃, C₂H₄), sp³ (tetrahedral, CH₄), sp³d (PCl₅), sp³d² (SF₆).'),
     p('<b>Molecular orbital theory.</b> Atomic orbitals combine into bonding and antibonding MOs. Bond order = ½(N_b − N_a). O₂ has two unpaired electrons in π* orbitals, so it is paramagnetic (VB theory cannot explain this). He₂ has bond order 0 and does not exist.'),
     p('<b>Hydrogen bonding.</b> H bonded to F, O or N attracts a lone pair on another such atom. Intermolecular H-bonds raise boiling points (water, HF); intramolecular ones (o-nitrophenol) lower them.')],
    ['Octet rule and its exceptions.', 'Bond order ↑ ⇒ length ↓, strength ↑.', 'VSEPR: lp–lp > lp–bp > bp–bp.', 'sp 180°, sp² 120°, sp³ 109.5°.', 'Bond order = ½(N_b − N_a); O₂ is paramagnetic.', 'H-bonding raises boiling points.'],
    box=['Bond order = ½(N_b − N_a)', 'μ = q × d', 'Formal charge = V − N − ½B'],
    example=('Predict the shape of NH₃ and explain its angle.', 'N has 3 bond pairs and 1 lone pair: 4 electron pairs, so the arrangement is tetrahedral.', 'The lone pair repels the bond pairs more strongly.', 'Shape is trigonal pyramidal with angle about 107°, less than 109.5°.'),
    mistakes=['A molecule with polar bonds can be non-polar overall (CO₂).', 'π bonds are weaker than σ bonds.', 'Shape describes atom positions; lone pairs affect it but are not counted as “arms”.']))

L11C['thermodynamics'] = ('Chemical thermodynamics tracks energy changes in reactions: enthalpy, Hess’s law, entropy and Gibbs energy decide whether a reaction is spontaneous.', lesson(
    'ΔH measures heat at constant pressure; Hess’s law lets you add reaction enthalpies; a process is spontaneous when ΔG = ΔH − TΔS is negative.',
    [p('<b>Terms.</b> System and surroundings; open, closed and isolated systems. State functions (U, H, S, G) depend only on the state; work and heat depend on the path. Extensive properties depend on the amount (mass, volume, H); intensive ones do not (T, P, density).'),
     p('<b>First law.</b> ΔU = q + w (with w = work done on the system, chemistry convention). At constant pressure q_p = ΔH. ΔH = ΔU + Δn_g RT.'),
     ENTH,
     p('<b>Enthalpy changes.</b> Exothermic ΔH < 0, endothermic ΔH > 0. Standard enthalpies: formation ΔfH° (elements in standard state have 0), combustion, atomisation, bond dissociation, phase changes (fusion, vaporisation, sublimation), solution, lattice.'),
     p('<b>Hess’s law.</b> The total enthalpy change is the same whatever the route. ΔrH° = ΣΔfH°(products) − ΣΔfH°(reactants). Also ΔrH = Σbond enthalpies broken − Σbond enthalpies formed (gas phase).'),
     p('<b>Entropy and spontaneity.</b> Entropy S measures disorder; it increases from solid to liquid to gas and when gas moles increase. For a spontaneous process total entropy increases. Gibbs energy: ΔG = ΔH − TΔS. ΔG < 0 spontaneous, ΔG = 0 equilibrium, ΔG > 0 non-spontaneous. ΔG° = −RT ln K.'),
     T([['−', '+', 'spontaneous at all T'], ['+', '−', 'never spontaneous'], ['−', '−', 'spontaneous at low T'], ['+', '+', 'spontaneous at high T']], ['ΔH', 'ΔS', 'Result'])],
    ['State functions: U, H, S, G.', 'q_p = ΔH; ΔH = ΔU + Δn_gRT.', 'Hess’s law: route does not matter.', 'ΔrH° = ΣΔfH°(products) − ΣΔfH°(reactants).', 'ΔG = ΔH − TΔS; negative means spontaneous.'],
    box=['ΔH = ΔU + Δn_g RT', 'ΔG = ΔH − TΔS', 'ΔG° = −RT ln K', 'ΔrH° = ΣΔfH°(P) − ΣΔfH°(R)'],
    example=('For a reaction ΔH = +40 kJ/mol and ΔS = +100 J/mol K. Above what temperature is it spontaneous?', 'ΔG = ΔH − TΔS < 0 when T > ΔH/ΔS.', 'T > 40 000/100.', 'T > 400 K.'),
    mistakes=['Keep units consistent: ΔH often in kJ, ΔS in J/K.', 'ΔfH° of an element in its standard state is zero.', 'Spontaneous does not mean fast.']))

L11C['equilibrium'] = ('Reversible reactions reach a dynamic equilibrium described by K; Le Chatelier’s principle predicts shifts, and ionic equilibria cover acids, bases, pH and buffers.', lesson(
    'At equilibrium forward and backward rates are equal; K is fixed at a given temperature, and the system shifts to oppose any change (Le Chatelier).',
    [EQ,
     p('<b>Law of mass action.</b> For aA + bB ⇌ cC + dD, K_c = [C]ᶜ[D]ᵈ/([A]ᵃ[B]ᵇ). K_p = K_c(RT)^Δn for gases. Pure solids and liquids are left out. A large K means products are favoured. Reaction quotient Q tells the direction: Q < K forward, Q > K backward.'),
     p('<b>Le Chatelier’s principle.</b> Adding reactant or removing product shifts right; raising pressure favours fewer gas moles; raising temperature favours the endothermic direction and changes K; a catalyst does not shift equilibrium (it only speeds both ways). Haber process: N₂ + 3H₂ ⇌ 2NH₃ (exothermic) favoured by high pressure and moderate temperature.'),
     p('<b>Acids and bases.</b> Arrhenius (H⁺/OH⁻ in water), Brønsted–Lowry (proton donor/acceptor; conjugate pairs), Lewis (electron-pair acceptor/donor: BF₃ is a Lewis acid). Strong acids ionise fully; weak acids partly (Ka).'),
     p('<b>pH.</b> K_w = [H⁺][OH⁻] = 10⁻¹⁴ at 298 K; pH = −log[H⁺]; pH + pOH = 14. For a weak acid [H⁺] ≈ √(K_a C). Ka × Kb = Kw for a conjugate pair.'),
     p('<b>Salt hydrolysis and buffers.</b> Salt of strong acid + weak base is acidic (NH₄Cl); weak acid + strong base is basic (CH₃COONa). Buffers resist pH change: acidic buffer pH = pKa + log([salt]/[acid]) (Henderson equation).'),
     p('<b>Solubility product and common ion effect.</b> For AB(s) ⇌ A⁺ + B⁻, K_sp = [A⁺][B⁻]. Precipitation occurs when the ionic product exceeds K_sp. Adding a common ion lowers solubility (used in salt purification and group analysis).')],
    ['K_c = products/reactants (with powers).', 'Q vs K tells direction.', 'Le Chatelier: system opposes the change.', 'Catalysts do not shift equilibrium.', 'pH = −log[H⁺]; pH + pOH = 14.', 'Buffers: pH = pKa + log([salt]/[acid]).'],
    box=['K_p = K_c (RT)^Δn', 'K_w = [H⁺][OH⁻] = 10⁻¹⁴', 'pH = pKa + log([A⁻]/[HA])', 'K_sp = [A⁺][B⁻]'],
    example=('Find the pH of 0.001 M HCl.', 'HCl is a strong acid, fully ionised: [H⁺] = 10⁻³ M.', 'pH = −log(10⁻³).', 'pH = 3.'),
    mistakes=['Only temperature changes the value of K.', 'Pressure changes affect only gas reactions with Δn ≠ 0.', 'Including solids or pure liquids in K expressions.']))

L11C['redox-reactions'] = ('Redox reactions transfer electrons: one substance is oxidised while another is reduced; oxidation numbers track the change and help balance equations.', lesson(
    'Oxidation is loss of electrons (increase in oxidation number) and reduction is gain (decrease); they always happen together.',
    [p('<b>Definitions.</b> Oxidation: loss of electrons, gain of oxygen or loss of hydrogen. Reduction: gain of electrons. The oxidising agent gets reduced; the reducing agent gets oxidised. Memory aid: OIL RIG (Oxidation Is Loss, Reduction Is Gain).'),
     p('<b>Oxidation number rules.</b> Elements 0; monatomic ions = charge; O usually −2 (−1 in peroxides, +2 in OF₂); H +1 (−1 in metal hydrides); F always −1; sum in a neutral compound is 0 and in an ion equals its charge. Example: Cr in Cr₂O₇²⁻ is +6.'),
     p('<b>Types.</b> Combination, decomposition, displacement (metal or non-metal), and disproportionation (the same element is both oxidised and reduced, e.g. 2H₂O₂ → 2H₂O + O₂).'),
     p('<b>Balancing.</b> <i>Oxidation number method</i>: find the change in oxidation numbers, make the increase equal the decrease, then balance O with H₂O and H with H⁺ (acid) or OH⁻ (base). <i>Half-reaction method</i>: write and balance oxidation and reduction halves separately (atoms, then charge with electrons), multiply to equal electrons, and add.'),
     p('<b>Redox and electrodes.</b> In a Daniell cell zinc is oxidised and copper ions reduced. Standard electrode potentials rank oxidising and reducing strength (more positive E°: stronger oxidising agent). Redox titrations: KMnO₄ (self-indicator) and K₂Cr₂O₇.')],
    ['OIL RIG.', 'Oxidising agent is reduced; reducing agent is oxidised.', 'Oxidation number rules (F always −1).', 'Disproportionation: one element both up and down.', 'Balance electrons lost = electrons gained.'],
    box=['MnO₄⁻ + 8H⁺ + 5e⁻ → Mn²⁺ + 4H₂O', 'Cr₂O₇²⁻ + 14H⁺ + 6e⁻ → 2Cr³⁺ + 7H₂O', 'Zn + Cu²⁺ → Zn²⁺ + Cu'],
    example=('Find the oxidation number of S in H₂SO₄.', 'H: 2 × (+1) = +2; O: 4 × (−2) = −8.', '+2 + x − 8 = 0.', 'x = +6.'),
    mistakes=['O is −1 in peroxides like H₂O₂.', 'Not every reaction with oxygen is shown by oxidation numbers alone; check changes.', 'Electrons must cancel when adding half-reactions.']))

L11C['organic-chemistry-some-basic-principles-and-techniques'] = ('Organic chemistry studies carbon compounds: naming, isomerism, electronic effects that make molecules react, and methods of purification and analysis.', lesson(
    'Carbon forms chains and rings; IUPAC names describe structures, and electronic effects (inductive, resonance, hyperconjugation) explain where and how organic molecules react.',
    [HYB,
     p('<b>Representing molecules.</b> Complete, condensed and bond-line formulas; 3D wedge–dash drawings. Carbon’s hybridisation sets bond angles and shapes.'),
     p('<b>IUPAC naming.</b> Find the longest chain (word root: meth, eth, prop, but, pent…), add the suffix for the main functional group (-ane, -ene, -yne, -ol, -al, -one, -oic acid), number from the end giving the lowest locants, and add prefixes for substituents in alphabetical order. Example: CH₃CH(CH₃)CH₂OH is 2-methylpropan-1-ol.'),
     p('<b>Isomerism.</b> Structural: chain, position, functional group, metamerism. Stereoisomerism: geometrical (cis/trans) and optical (chiral molecules with non-superimposable mirror images).'),
     p('<b>Bond fission and intermediates.</b> Homolytic fission gives free radicals; heterolytic fission gives carbocations and carbanions. Carbocation stability: 3° > 2° > 1° > CH₃⁺. Electrophiles are electron-seeking (H⁺, NO₂⁺); nucleophiles are electron-rich (OH⁻, NH₃).'),
     p('<b>Electronic effects.</b> Inductive effect: σ-bond polarisation (−I: −NO₂, −Cl; +I: alkyl groups). Resonance (mesomeric) effect: delocalisation of π or lone-pair electrons (+R: −OH, −NH₂; −R: −NO₂, −CHO). Electromeric effect: temporary, in the presence of a reagent. Hyperconjugation: σ C–H electrons delocalise into an adjacent empty p orbital or π bond, stabilising carbocations and alkenes.'),
     p('<b>Purification.</b> Sublimation, crystallisation, distillation (simple, fractional, under reduced pressure, steam), differential extraction, chromatography (Rf = distance moved by substance/distance moved by solvent).'),
     p('<b>Analysis.</b> Lassaigne’s test (sodium fusion) detects N (Prussian blue), S (violet with nitroprusside) and halogens (AgX precipitates). Quantitative: Liebig (C, H), Dumas and Kjeldahl (N), Carius (halogens, S).')],
    ['sp³, sp², sp carbon.', 'IUPAC: root + suffix + prefixes, lowest locants.', 'Structural and stereo isomerism.', 'Carbocation stability 3° > 2° > 1°.', '−I/+I, ±R effects and hyperconjugation.', 'Lassaigne’s test for N, S, halogens.'],
    box=['Rf = distance by compound / distance by solvent', 'Carbocations: 3° > 2° > 1° > CH₃⁺', 'Aromatic: cyclic, planar, (4n + 2) π electrons'],
    example=('Give the IUPAC name of CH₃–CH=CH–CH₂–CH₃.', 'Longest chain has 5 carbons: pent-.', 'Double bond: -ene; number from the left gives C2.', 'Name: pent-2-ene.'),
    mistakes=['Numbering should give the main functional group the lowest number, not the substituent.', 'Resonance structures are not real molecules switching back and forth.', 'Kjeldahl’s method does not work for nitro and azo compounds.']))

L11C['hydrocarbons'] = ('Hydrocarbons contain only C and H: alkanes undergo substitution, alkenes and alkynes addition, and aromatic compounds electrophilic substitution.', lesson(
    'Alkanes are saturated and react by free-radical substitution; alkenes and alkynes add reagents across multiple bonds; benzene keeps its stable aromatic ring by substitution.',
    [p('<b>Alkanes (CₙH₂ₙ₊₂).</b> Made by hydrogenating alkenes, Wurtz reaction, decarboxylation and Kolbe’s electrolysis. Free-radical halogenation in light: CH₄ + Cl₂ → CH₃Cl + HCl (initiation, propagation, termination). Combustion gives CO₂ and H₂O. Conformations of ethane: staggered (more stable) and eclipsed.'),
     p('<b>Alkenes (CₙH₂ₙ).</b> Made by dehydration of alcohols, dehydrohalogenation of alkyl halides (alcoholic KOH), and partial hydrogenation of alkynes (Lindlar’s catalyst gives cis). Show geometrical isomerism. Electrophilic addition: H₂, X₂ (bromine water is decolourised: test for unsaturation), HX (Markovnikov’s rule: H goes to the carbon with more H; with peroxide, HBr adds anti-Markovnikov), H₂O. Oxidation with cold dilute KMnO₄ (Baeyer’s test) gives diols; ozonolysis splits the double bond into carbonyl compounds. Polymerisation gives polythene.'),
     p('<b>Alkynes (CₙH₂ₙ₋₂).</b> Ethyne from calcium carbide and water. Terminal alkynes are weakly acidic (sp carbon). Addition of H₂, X₂, HX (two steps); hydration gives carbonyls; cyclic polymerisation of ethyne gives benzene.'),
     p('<b>Benzene and aromaticity.</b> Planar ring, all C–C bonds equal (139 pm) because of resonance. Hückel’s rule: cyclic, planar, conjugated, with (4n + 2) π electrons. Benzene prefers substitution over addition to keep its aromatic stability.'),
     p('<b>Electrophilic substitution.</b> Nitration (conc. HNO₃ + H₂SO₄ → NO₂⁺), halogenation (X₂/FeX₃), sulphonation, Friedel–Crafts alkylation and acylation (AlCl₃). Directing effects: activating groups (–OH, –NH₂, –CH₃) are ortho/para directors; deactivating groups (–NO₂, –CHO, –COOH) are meta directors; halogens deactivate but direct ortho/para.'),
     p('<b>Carcinogenicity.</b> Some polycyclic aromatic hydrocarbons from incomplete burning (in tobacco smoke) cause cancer.')],
    ['Alkanes: free-radical substitution.', 'Alkenes: electrophilic addition; Markovnikov’s rule.', 'Peroxide effect only for HBr.', 'Ozonolysis splits C=C into carbonyls.', 'Aromatic: Hückel 4n + 2 π electrons; substitution.', 'o/p directors activate (except halogens); meta directors deactivate.'],
    box=['CH₄ + Cl₂ →(hν) CH₃Cl + HCl', 'CH₃CH=CH₂ + HBr → CH₃CHBrCH₃', 'C₆H₆ + HNO₃ →(H₂SO₄) C₆H₅NO₂ + H₂O'],
    example=('What is the main product when propene reacts with HBr (no peroxide)?', 'Markovnikov’s rule: H adds to the carbon that already has more H (CH₂ end).', 'Br goes to the middle carbon, giving the more stable secondary carbocation.', 'Product: 2-bromopropane.'),
    mistakes=['The peroxide effect does not happen with HCl or HI.', 'Benzene does not decolourise bromine water at room temperature.', 'Halogens are deactivating yet ortho/para directing.']))
