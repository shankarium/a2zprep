# Chemistry I

This first-semester core paper builds the foundation for all later chemistry in B.Sc: how electrons are arranged in atoms, how atoms join to form molecules, how gases, liquids and solids behave, how electrons move inside organic molecules, and how molecules are arranged in three-dimensional space. Each of the five units below has compact notes with worked examples, five exam questions with model answers (2, 5 and 10 marks), and a six-question quiz for quick revision. Numerical values use SI units with common non-SI units (Å, atm, eV) where Indian question papers usually use them.

## Unit 1: Atomic Structure

### Bohr's model of the hydrogen atom

Rutherford's nuclear model could not explain why an orbiting electron does not radiate energy and fall into the nucleus, nor why hydrogen gives a line spectrum. Niels Bohr (1913) proposed these postulates:

- The electron moves round the nucleus in certain circular orbits, called **stationary states**, without radiating energy.
- Only those orbits are allowed in which the **angular momentum is quantised**: mvr = nh/2π, where n = 1, 2, 3 …
- Energy is emitted or absorbed only when an electron jumps between orbits: ΔE = E₂ − E₁ = hν.

These give, for a one-electron species of atomic number Z:

- Radius: rₙ = 0.529 × n²/Z Å
- Energy: Eₙ = −13.6 × Z²/n² eV = −2.18 × 10⁻¹⁸ × Z²/n² J
- Wavenumber of a spectral line: 1/λ = R_H Z² (1/n₁² − 1/n₂²), with R_H = 109677 cm⁻¹

The negative sign of energy means the electron is bound; E = 0 corresponds to a free electron at infinite distance.

| Series | n₁ | n₂ | Region |
|---|---|---|---|
| Lyman | 1 | 2, 3, 4 … | Ultraviolet |
| Balmer | 2 | 3, 4, 5 … | Visible |
| Paschen | 3 | 4, 5, 6 … | Infrared |
| Brackett | 4 | 5, 6 … | Infrared |
| Pfund | 5 | 6, 7 … | Infrared |

**Example:** Calculate the wavelength of the first Balmer line (n = 3 → n = 2) of hydrogen.

**Solution:** 1/λ = 109677 × (1/4 − 1/9) = 109677 × 5/36 = 15233 cm⁻¹. So λ = 1/15233 cm = 6.565 × 10⁻⁵ cm ≈ 656 nm, the red Hα line.

**Limitations of Bohr's model:** it works only for one-electron species (H, He⁺, Li²⁺); it cannot explain the fine structure of lines or the splitting of lines in magnetic (Zeeman) and electric (Stark) fields; it treats the electron as a particle on a fixed path, which contradicts the uncertainty principle; and it says nothing about the shapes of molecules.

### Dual nature and uncertainty

**de Broglie relation:** every moving particle has a wavelength λ = h/mv. For an electron (m = 9.109 × 10⁻³¹ kg) moving at 1.0 × 10⁶ m s⁻¹, λ = 6.626 × 10⁻³⁴ / (9.109 × 10⁻³¹ × 1.0 × 10⁶) = 7.27 × 10⁻¹⁰ m, comparable to atomic sizes.

**Heisenberg's uncertainty principle:** the position and momentum of a particle cannot both be known exactly at the same time: Δx · Δp ≥ h/4π. Hence fixed Bohr orbits are replaced by **orbitals**, regions where the probability of finding the electron (given by ψ², from the Schrödinger equation Ĥψ = Eψ) is high.

### Quantum numbers

| Quantum number | Symbol | Allowed values | Tells us |
|---|---|---|---|
| Principal | n | 1, 2, 3 … | Shell, size and main energy |
| Azimuthal | l | 0 to (n − 1) | Subshell and shape (s, p, d, f for 0, 1, 2, 3) |
| Magnetic | mₗ | −l to +l | Orientation; 2l + 1 orbitals |
| Spin | mₛ | +½ or −½ | Spin of electron |

A shell n has n² orbitals and holds at most 2n² electrons.

### Shapes and nodes

An s orbital is spherical. The three p orbitals (pₓ, p_y, p_z) are dumbbell-shaped along the three axes. Of the five d orbitals, four (d_xy, d_yz, d_xz, d_x²−y²) are four-lobed and d_z² has two lobes along z with a ring (doughnut) in the xy plane. **Radial nodes = n − l − 1** and **angular nodes = l**, so total nodes = n − 1. A 3p orbital has one radial and one angular node.

### Filling of electrons

- **Aufbau principle:** orbitals fill in order of increasing energy, decided by the (n + l) rule; for equal (n + l), the lower n fills first. Order: 1s, 2s, 2p, 3s, 3p, 4s, 3d, 4p, 5s, 4d, 5p, 6s, 4f, 5d, 6p …
- **Pauli exclusion principle:** no two electrons in an atom can have all four quantum numbers the same, so an orbital holds at most two electrons of opposite spin.
- **Hund's rule of maximum multiplicity:** in degenerate orbitals, electrons occupy separate orbitals with parallel spins before pairing begins.

Half-filled and completely filled subshells are extra stable (symmetry and exchange energy), so Cr is [Ar] 3d⁵ 4s¹ and Cu is [Ar] 3d¹⁰ 4s¹.

**Example:** Write the configuration of Fe³⁺ (Z = 26) and find its spin-only magnetic moment.

**Solution:** Fe is [Ar] 3d⁶ 4s². Electrons are removed first from 4s, then 3d, so Fe³⁺ is [Ar] 3d⁵ with 5 unpaired electrons. μ = √(n(n + 2)) = √(5 × 7) = √35 = 5.92 BM.

**Key points to remember**

- rₙ ∝ n²/Z and Eₙ ∝ −Z²/n²; the H ground state energy is −13.6 eV.
- Lyman lines are UV, Balmer visible, Paschen onwards infrared.
- λ = h/mv; Δx · Δp ≥ h/4π.
- l runs from 0 to n − 1; mₗ from −l to +l; a shell has n² orbitals.
- Radial nodes n − l − 1, angular nodes l.
- Cr and Cu are the common exceptions to the Aufbau order.

### Exam questions

#### Q1 (2 marks): State Pauli's exclusion principle and give one consequence of it.
Pauli's exclusion principle states that no two electrons in an atom can have the same set of all four quantum numbers. A consequence is that an orbital can hold a maximum of two electrons, and these must have opposite spins (mₛ = +½ and −½); hence a shell can hold at most 2n² electrons.

#### Q2 (2 marks): Find the number of radial and angular nodes in a 3p and a 4d orbital.
Radial nodes = n − l − 1 and angular nodes = l. For 3p (n = 3, l = 1): radial = 3 − 1 − 1 = 1 and angular = 1. For 4d (n = 4, l = 2): radial = 4 − 2 − 1 = 1 and angular = 2, giving 3 nodes in all.

#### Q3 (5 marks): State the postulates of Bohr's model of the atom. What are its limitations?
**Postulates**

1. Electrons revolve round the nucleus in fixed circular orbits called stationary states; while in such an orbit the electron does not radiate energy.
2. Only those orbits are permitted in which the angular momentum of the electron is a whole-number multiple of h/2π: mvr = nh/2π (n = 1, 2, 3 …). Thus angular momentum is quantised.
3. Each orbit has a definite energy. The energy increases as n increases (becomes less negative).
4. When an electron jumps from a higher orbit (E₂) to a lower orbit (E₁), the difference is emitted as one photon of frequency ν given by ΔE = E₂ − E₁ = hν. Absorption of a photon of the same energy causes the reverse jump.

From these, rₙ = 0.529 n²/Z Å and Eₙ = −13.6 Z²/n² eV, which explain the line spectrum of hydrogen very well.

**Limitations**

- It applies only to one-electron species such as H, He⁺ and Li²⁺, not to multi-electron atoms.
- It cannot explain the fine structure of spectral lines seen with high-resolution instruments.
- It cannot explain the Zeeman effect (splitting in a magnetic field) or the Stark effect (splitting in an electric field).
- A definite path with exact position and velocity contradicts Heisenberg's uncertainty principle and ignores the wave nature of the electron.
- It cannot explain chemical bonding or the shapes of molecules.

#### Q4 (5 marks): Explain the four quantum numbers. Write all the possible values of the quantum numbers for an electron in a 3d orbital.
Quantum numbers are a set of four numbers that fully describe an electron in an atom.

1. **Principal quantum number (n):** takes values 1, 2, 3 … It gives the shell, the average distance from the nucleus and mainly the energy of the electron. A shell has n² orbitals.
2. **Azimuthal quantum number (l):** takes values from 0 to (n − 1). It gives the subshell and the shape of the orbital: l = 0 (s, spherical), 1 (p, dumbbell), 2 (d, mostly four-lobed), 3 (f). It also gives orbital angular momentum, √(l(l + 1)) h/2π.
3. **Magnetic quantum number (mₗ):** takes values from −l to +l including 0, i.e. (2l + 1) values. It gives the orientation of the orbital in space, so a p subshell has 3 orbitals and a d subshell has 5.
4. **Spin quantum number (mₛ):** +½ or −½, showing the two possible spin orientations of the electron about its own axis.

**For a 3d electron:** n = 3; l = 2; mₗ = −2, −1, 0, +1 or +2 (five orbitals); mₛ = +½ or −½. So a 3d subshell can hold 5 × 2 = 10 electrons. One valid set is n = 3, l = 2, mₗ = 0, mₛ = +½.

#### Q5 (10 marks): Derive expressions for the radius and energy of the nth Bohr orbit of a one-electron species. Use them to calculate the wavelength of the line emitted when the electron of a hydrogen atom falls from n = 3 to n = 2.
**Introduction:** Bohr treated the electron (charge e, mass m) as moving in a circular orbit of radius r with speed v round a nucleus of charge Ze.

**Step 1: Balance of forces.** The electrostatic attraction provides the centripetal force:
mv²/r = Ze²/(4πε₀r²) … (i)

**Step 2: Quantisation of angular momentum.**
mvr = nh/2π, so v = nh/(2πmr) … (ii)

**Step 3: Radius.** Substituting (ii) in (i):
m × n²h²/(4π²m²r²) × 1/r = Ze²/(4πε₀r²)
n²h²/(4π²mr³) = Ze²/(4πε₀r²)
r = ε₀n²h²/(πmZe²)

Putting ε₀ = 8.854 × 10⁻¹² C² N⁻¹ m⁻², h = 6.626 × 10⁻³⁴ J s, m = 9.109 × 10⁻³¹ kg and e = 1.602 × 10⁻¹⁹ C gives r = 0.529 × 10⁻¹⁰ × n²/Z m, i.e. **rₙ = 0.529 n²/Z Å**. For hydrogen (Z = 1, n = 1), r = 0.529 Å, the Bohr radius.

**Step 4: Energy.** From (i), kinetic energy KE = ½mv² = Ze²/(8πε₀r). Potential energy PE = −Ze²/(4πε₀r). Total energy:
E = KE + PE = −Ze²/(8πε₀r)

Substituting r from Step 3:
**Eₙ = −mZ²e⁴/(8ε₀²n²h²)**

Numerically, me⁴/(8ε₀²h²) = 2.18 × 10⁻¹⁸ J = 13.6 eV, so **Eₙ = −13.6 Z²/n² eV**. Note that KE = −E and PE = 2E.

**Step 5: Wavelength of the 3 → 2 line in hydrogen.**
E₃ = −13.6/9 = −1.511 eV; E₂ = −13.6/4 = −3.400 eV
ΔE = E₃ − E₂ = 1.889 eV = 1.889 × 1.602 × 10⁻¹⁹ J = 3.026 × 10⁻¹⁹ J
λ = hc/ΔE = (6.626 × 10⁻³⁴ × 3.0 × 10⁸)/(3.026 × 10⁻¹⁹) = 6.57 × 10⁻⁷ m ≈ 657 nm

**Check with the Rydberg equation:** 1/λ = 109677 × (1/4 − 1/9) = 15233 cm⁻¹, λ = 656.5 nm. The small difference is only from rounding the constants.

| Quantity | Formula | H atom, n = 1 |
|---|---|---|
| Radius | 0.529 n²/Z Å | 0.529 Å |
| Energy | −13.6 Z²/n² eV | −13.6 eV |
| Velocity | 2.18 × 10⁶ Z/n m s⁻¹ | 2.18 × 10⁶ m s⁻¹ |

**Conclusion:** The radius grows as n² and the energy levels crowd together as n increases. The 3 → 2 transition gives the red Hα line (about 656 nm), the first line of the Balmer series in the visible region, which matches experiment and was the main success of Bohr's theory.

### Quiz

Q: What is the maximum number of electrons that the shell with n = 3 can hold?
A) 8
B) 18
C) 32
D) 9
ANS: B
EXP: A shell holds 2n² electrons, and 2 × 3² = 18.

Q: Which set of quantum numbers is NOT allowed?
A) n = 3, l = 2, mₗ = −2
B) n = 2, l = 1, mₗ = 0
C) n = 2, l = 2, mₗ = +1
D) n = 4, l = 0, mₗ = 0
ANS: C
EXP: l can only go up to n − 1, so for n = 2 the largest value of l is 1.

Q: In which region of the spectrum do the lines of the Balmer series of hydrogen lie?
A) Ultraviolet
B) Infrared
C) Visible
D) Microwave
ANS: C
EXP: Balmer lines end on n = 2 and fall in the visible region (for example Hα at about 656 nm).

Q: What is the ground-state electronic configuration of chromium (Z = 24)?
A) [Ar] 3d⁴ 4s²
B) [Ar] 3d⁶
C) [Ar] 4s² 4p⁴
D) [Ar] 3d⁵ 4s¹
ANS: D
EXP: A half-filled 3d⁵ subshell is extra stable, so one 4s electron moves into 3d.

Q: How many unpaired electrons does Fe³⁺ have?
A) 5
B) 3
C) 4
D) 6
ANS: A
EXP: Fe³⁺ is [Ar] 3d⁵; by Hund's rule all five d electrons stay unpaired.

Q: What is the energy of the electron in the second orbit of a hydrogen atom?
A) −13.6 eV
B) −6.8 eV
C) −1.51 eV
D) −3.4 eV
ANS: D
EXP: E₂ = −13.6/2² = −3.4 eV.

## Unit 2: Periodic Properties and Chemical Bonding

### Periodic properties

| Property | Across a period (left to right) | Down a group |
|---|---|---|
| Atomic radius | Decreases (nuclear charge rises, same shell) | Increases (new shells) |
| Ionisation enthalpy | Generally increases | Decreases |
| Electron gain enthalpy | Becomes more negative | Becomes less negative |
| Electronegativity | Increases | Decreases |

Two well-known exceptions in ionisation enthalpy: **Be > B** (B loses a 2p electron, which is easier to remove than a 2s electron) and **N > O** (N has a stable half-filled 2p³; O loses a paired electron that feels extra repulsion). Chlorine has the most negative electron gain enthalpy, more negative than fluorine, because the added electron feels strong repulsion in the small 2p subshell of F. On the Pauling scale fluorine is the most electronegative element (4.0).

### Ionic bonding

An **ionic bond** forms by complete transfer of electrons from a metal of low ionisation enthalpy to a non-metal of high (negative) electron gain enthalpy, as in Na⁺Cl⁻. The energy released when gaseous ions form one mole of crystal is the **lattice energy**; it is larger for smaller ions and higher charges (MgO > NaCl). The Born–Haber cycle relates lattice energy to sublimation, ionisation, dissociation and electron gain enthalpies.

**Fajans' rules:** an ionic bond gains covalent character when the cation is small and highly charged, the anion is large and highly charged, or the cation has a pseudo-noble-gas (18-electron) configuration. Hence LiCl is more covalent than NaCl, AlCl₃ more covalent than NaCl, NaI more covalent than NaF, and CuCl more covalent than NaCl.

### Covalent bonding and formal charge

A **covalent bond** is formed by sharing of electron pairs. **Formal charge** = V − L − B/2, where V = valence electrons of the free atom, L = non-bonding electrons, B = bonding electrons.

**Example:** Find the formal charges in ozone, O=O⁺–O⁻.

**Solution:** Central O: 6 − 2 − 6/2 = +1. Double-bonded end O: 6 − 4 − 4/2 = 0. Single-bonded end O: 6 − 6 − 2/2 = −1. The charges add to zero, as they must for a neutral molecule.

### VSEPR theory

Electron pairs round the central atom repel and take positions as far apart as possible. Repulsion order: **lone pair–lone pair > lone pair–bond pair > bond pair–bond pair**, so lone pairs squeeze bond angles.

| Pairs (bond + lone) | Shape | Example | Angle |
|---|---|---|---|
| 2 + 0 | Linear | BeCl₂, CO₂ | 180° |
| 3 + 0 | Trigonal planar | BF₃ | 120° |
| 4 + 0 | Tetrahedral | CH₄ | 109.5° |
| 3 + 1 | Trigonal pyramidal | NH₃ | about 107° |
| 2 + 2 | Bent (V-shaped) | H₂O | about 104.5° |
| 5 + 0 | Trigonal bipyramidal | PCl₅ | 90°, 120° |
| 4 + 1 | See-saw | SF₄ | — |
| 3 + 2 | T-shaped | ClF₃ | about 90° |
| 2 + 3 | Linear | XeF₂ | 180° |
| 6 + 0 | Octahedral | SF₆ | 90° |
| 4 + 2 | Square planar | XeF₄ | 90° |

### Hybridisation

**Hybridisation** is the mixing of atomic orbitals of similar energy on one atom to form an equal number of equivalent hybrid orbitals.

| Type | Geometry | Example |
|---|---|---|
| sp | Linear, 180° | BeCl₂, C₂H₂ |
| sp² | Trigonal planar, 120° | BF₃, C₂H₄ |
| sp³ | Tetrahedral, 109.5° | CH₄, NH₃, H₂O |
| sp³d | Trigonal bipyramidal | PCl₅ |
| sp³d² | Octahedral | SF₆ |

### Molecular orbital theory

Atomic orbitals combine (linear combination of atomic orbitals, LCAO) to give an equal number of **molecular orbitals** spread over the whole molecule: a lower-energy **bonding** MO and a higher-energy **antibonding** MO (marked *). **Bond order = (N_b − N_a)/2.** Higher bond order means shorter, stronger bonds; bond order zero means the molecule does not exist (He₂). Unpaired electrons make a molecule **paramagnetic**.

Energy order:
- For B₂, C₂, N₂ (s–p mixing): σ1s < σ*1s < σ2s < σ*2s < (π2pₓ = π2p_y) < σ2p_z < (π*2pₓ = π*2p_y) < σ*2p_z
- For O₂, F₂: σ2p_z lies below the two π2p orbitals.

| Species | Bond order | Magnetic nature |
|---|---|---|
| N₂ | 3 | Diamagnetic |
| O₂⁺ | 2.5 | Paramagnetic |
| O₂ | 2 | Paramagnetic (2 unpaired) |
| O₂⁻ | 1.5 | Paramagnetic |
| O₂²⁻ | 1 | Diamagnetic |

**Key points to remember**

- Ionisation enthalpy exceptions: Be > B and N > O.
- Fajans' rules: small, highly charged cation and large anion give covalent character.
- Formal charge = V − L − B/2.
- Lone pairs reduce bond angles: CH₄ 109.5°, NH₃ about 107°, H₂O about 104.5°.
- Bond order = (N_b − N_a)/2; O₂ has bond order 2 and is paramagnetic.

### Exam questions

#### Q1 (2 marks): Why is the first ionisation enthalpy of nitrogen higher than that of oxygen?
Nitrogen (1s² 2s² 2p³) has an exactly half-filled 2p subshell, which is extra stable, so more energy is needed to remove an electron. In oxygen (2p⁴) the electron removed is a paired one that suffers extra electron–electron repulsion, so it is removed more easily and the ionisation enthalpy of O is lower.

#### Q2 (2 marks): Calculate the bond order of N₂ and state whether it is paramagnetic or diamagnetic.
N₂ has 10 valence electrons: σ2s² σ*2s² (π2pₓ² = π2p_y²) σ2p_z². Bonding electrons = 8 and antibonding = 2, so bond order = (8 − 2)/2 = 3, a triple bond. All electrons are paired, so N₂ is diamagnetic.

#### Q3 (5 marks): Using VSEPR theory, explain the shapes of NH₃ and H₂O. Why are their bond angles less than 109.5°?
**VSEPR idea:** the shape of a molecule depends on the number of electron pairs (bond pairs and lone pairs) round the central atom. Pairs repel and arrange themselves to be as far apart as possible. Repulsion order: lp–lp > lp–bp > bp–bp.

**NH₃:** nitrogen has 5 valence electrons; three form N–H bonds and two remain as one lone pair. So there are 4 electron pairs (3 bp + 1 lp), arranged roughly tetrahedrally. Since only the atoms are counted in the shape, NH₃ is **trigonal pyramidal**, with N at the apex. The lone pair repels the bond pairs more strongly, pushing them closer, so the H–N–H angle drops from 109.5° to about **107°**.

**H₂O:** oxygen has 6 valence electrons; two form O–H bonds and four remain as two lone pairs. Again 4 electron pairs (2 bp + 2 lp) point to the corners of a tetrahedron, but the shape of the atoms is **bent or V-shaped**. With two lone pairs, the lp–lp and lp–bp repulsions are greater than in NH₃, so the H–O–H angle closes further to about **104.5°**.

| Molecule | bp | lp | Shape | Angle |
|---|---|---|---|---|
| CH₄ | 4 | 0 | Tetrahedral | 109.5° |
| NH₃ | 3 | 1 | Trigonal pyramidal | about 107° |
| H₂O | 2 | 2 | Bent | about 104.5° |

**Conclusion:** all three have sp³ central atoms, and the bond angle falls as the number of lone pairs rises.

#### Q4 (5 marks): Explain sp³d and sp³d² hybridisation with the examples of PCl₅ and SF₆.
**sp³d in PCl₅:** P (ground state 3s² 3p³) promotes one 3s electron to a vacant 3d orbital, giving five unpaired electrons (3s¹ 3p³ 3d¹). One s, three p and one d orbital mix to give five sp³d hybrid orbitals pointing to the corners of a **trigonal bipyramid**. Each overlaps with a 3p orbital of Cl to form five P–Cl σ bonds. Three bonds lie in one plane at 120° (**equatorial**) and two lie above and below this plane at 90° (**axial**). The axial bonds face more repulsion from the equatorial bonds, so they are slightly longer and weaker than the equatorial bonds. This is why PCl₅ readily loses Cl₂ on heating to form PCl₃.

**sp³d² in SF₆:** S (3s² 3p⁴) promotes one 3s and one 3p electron to two vacant 3d orbitals, giving six unpaired electrons (3s¹ 3p³ 3d²). One s, three p and two d orbitals mix to give six equivalent sp³d² hybrid orbitals directed to the corners of a **regular octahedron**. Each overlaps with a 2p orbital of F to form six identical S–F bonds; all F–S–F angles between neighbouring bonds are 90°.

| Feature | PCl₅ | SF₆ |
|---|---|---|
| Hybridisation | sp³d | sp³d² |
| Geometry | Trigonal bipyramidal | Octahedral |
| Bond angles | 120° and 90° | 90° |
| Bond lengths | Axial longer than equatorial | All equal |

#### Q5 (10 marks): Draw (describe) the molecular orbital energy diagram of O₂. Find its bond order and explain its magnetic behaviour. Compare O₂ with O₂⁺, O₂⁻ and O₂²⁻ in bond order, bond length and magnetic nature.
**Introduction:** Molecular orbital (MO) theory treats electrons as belonging to the whole molecule. Atomic orbitals of comparable energy and proper symmetry combine (LCAO) to form bonding MOs (lower energy, electron density between nuclei) and antibonding MOs (higher energy, a node between nuclei). Electrons fill MOs by the Aufbau principle, Pauli principle and Hund's rule.

**MO diagram of O₂ (described in words):** Draw the 2s and 2p levels of one O atom on the left and of the other on the right, with MOs in the middle. Since O is beyond N, there is little s–p mixing and the order is:
σ1s < σ*1s < σ2s < σ*2s < σ2p_z < (π2pₓ = π2p_y) < (π*2pₓ = π*2p_y) < σ*2p_z

O₂ has 16 electrons. Configuration:
KK σ2s² σ*2s² σ2p_z² π2pₓ² π2p_y² π*2pₓ¹ π*2p_y¹
(KK stands for the four inner 1s electrons, which cancel out.)

**Bond order:** Counting the 12 valence electrons, bonding electrons N_b = 2 (σ2s) + 2 (σ2p_z) + 4 (π2p) = 8; antibonding electrons N_a = 2 (σ*2s) + 2 (π*2p) = 4.
Bond order = (8 − 4)/2 = **2**, consistent with the O=O double bond.

**Magnetic behaviour:** the last two electrons enter the two degenerate π* orbitals singly with parallel spins (Hund's rule). O₂ therefore has **two unpaired electrons and is paramagnetic**. Liquid oxygen is in fact attracted into the gap of a strong magnet. The Lewis structure (all electrons paired) cannot explain this, which is a major success of MO theory.

**Related species:** remove or add electrons in the π* level.

| Species | Total electrons | π* electrons | Bond order | Unpaired electrons | Magnetic nature |
|---|---|---|---|---|---|
| O₂⁺ | 15 | 1 | (8 − 3)/2 = 2.5 | 1 | Paramagnetic |
| O₂ | 16 | 2 | (8 − 4)/2 = 2 | 2 | Paramagnetic |
| O₂⁻ (superoxide) | 17 | 3 | (8 − 5)/2 = 1.5 | 1 | Paramagnetic |
| O₂²⁻ (peroxide) | 18 | 4 | (8 − 6)/2 = 1 | 0 | Diamagnetic |

**Bond length and stability:** bond length is inversely related to bond order, and bond strength directly related. So:
- Bond order: O₂⁺ > O₂ > O₂⁻ > O₂²⁻
- Bond length: O₂⁺ < O₂ < O₂⁻ < O₂²⁻
- Bond dissociation energy: O₂⁺ > O₂ > O₂⁻ > O₂²⁻

Removing an electron from O₂ takes it out of an antibonding orbital, so O₂⁺ is more strongly bonded than O₂; adding electrons puts them into antibonding orbitals and weakens the bond.

**Conclusion:** MO theory correctly predicts that O₂ has a double bond and is paramagnetic, and it explains the trend of bond order, bond length and magnetism in the oxygen species, which simple valence bond theory cannot.

### Quiz

Q: What is the shape of the XeF₄ molecule?
A) Square planar
B) Tetrahedral
C) See-saw
D) Square pyramidal
ANS: A
EXP: Xe has 4 bond pairs and 2 lone pairs; the lone pairs sit opposite each other, leaving a square planar shape.

Q: What is the bond order of the superoxide ion, O₂⁻?
A) 2
B) 1.5
C) 2.5
D) 1
ANS: B
EXP: O₂⁻ has 8 bonding and 5 antibonding valence electrons, so bond order = (8 − 5)/2 = 1.5.

Q: What is the hybridisation of each carbon atom in ethyne (C₂H₂)?
A) sp³
B) sp²
C) sp³d
D) sp
ANS: D
EXP: Each carbon forms two σ bonds and two π bonds, using two sp hybrids in a linear arrangement.

Q: Which of these has the highest covalent character according to Fajans' rules?
A) NaCl
B) KCl
C) AlCl₃
D) MgCl₂
ANS: C
EXP: Al³⁺ is small and highly charged, so it polarises the chloride ion most strongly.

Q: Which of these molecules has zero dipole moment?
A) H₂O
B) CO₂
C) NH₃
D) HCl
ANS: B
EXP: CO₂ is linear, so its two equal C=O bond dipoles cancel each other.

Q: Which element has the highest electronegativity on the Pauling scale?
A) Fluorine
B) Oxygen
C) Chlorine
D) Nitrogen
ANS: A
EXP: Fluorine is the most electronegative element, with a Pauling value of 4.0.

## Unit 3: States of Matter

### Gaseous state

An **ideal gas** obeys PV = nRT at all temperatures and pressures, where R = 0.0821 L atm K⁻¹ mol⁻¹ = 8.314 J K⁻¹ mol⁻¹. It combines Boyle's law (V ∝ 1/P at constant T), Charles' law (V ∝ T at constant P) and Avogadro's law (V ∝ n).

**Example:** Find the pressure of 2 mol of an ideal gas in a 10 L vessel at 300 K.

**Solution:** P = nRT/V = (2 × 0.0821 × 300)/10 = 4.93 atm.

**Kinetic theory postulates:** gas molecules are point masses in constant random motion; they exert no forces on each other; collisions are perfectly elastic; average kinetic energy is proportional to absolute temperature (KE = 3/2 kT per molecule).

Molecular speeds:
- Root mean square speed: u_rms = √(3RT/M)
- Average speed: u_avg = √(8RT/πM)
- Most probable speed: u_mp = √(2RT/M)
- u_mp : u_avg : u_rms = 1 : 1.128 : 1.225

**Example:** Calculate u_rms of N₂ at 300 K.

**Solution:** M = 0.028 kg mol⁻¹. u_rms = √(3 × 8.314 × 300 / 0.028) = √267236 = 517 m s⁻¹. (M must be in kg mol⁻¹ when R = 8.314 J K⁻¹ mol⁻¹.)

### Real gases and the van der Waals equation

Real gases deviate from ideal behaviour at **high pressure and low temperature**. The deviation is measured by the **compressibility factor Z = PV/nRT**. For an ideal gas Z = 1; Z < 1 means attractive forces dominate (gas is more compressible); Z > 1 means repulsive forces (finite molecular size) dominate. H₂ and He show Z > 1 at room temperature at all pressures, while CO₂ shows Z < 1 at moderate pressures.

Two postulates of kinetic theory fail for real gases: molecules do have volume, and they do attract each other. **Van der Waals** corrected for both:

**(P + an²/V²)(V − nb) = nRT**

- **a** (L² atm mol⁻²) measures intermolecular attraction; an²/V² is added to the measured pressure because attraction reduces the force of collisions on the wall.
- **b** (L mol⁻¹) is the **excluded volume**, about four times the actual volume of the molecules in one mole.

Constants related to a and b: critical temperature **T_c = 8a/27Rb**, critical pressure **P_c = a/27b²**, critical volume **V_c = 3b**, and Boyle temperature **T_B = a/Rb**. Above T_c a gas cannot be liquefied by pressure alone. Andrews' experiments on CO₂ gave T_c ≈ 31 °C (304 K).

### Liquid state

- **Vapour pressure** rises with temperature; a liquid boils when its vapour pressure equals the external pressure.
- **Surface tension (γ)** is the force per unit length acting along the surface (N m⁻¹). It explains the spherical shape of drops and capillary rise.
- **Viscosity (η)** is internal resistance to flow. SI unit Pa s; CGS unit poise (1 poise = 0.1 Pa s).
- Both surface tension and viscosity of liquids decrease as temperature rises.

### Solid state

| Crystalline solids | Amorphous solids |
|---|---|
| Long-range order of particles | Only short-range order |
| Sharp melting point | Soften over a range |
| Anisotropic | Isotropic |
| Clean cleavage | Irregular cut |
| NaCl, quartz, diamond | Glass, rubber, plastics |

A **unit cell** is the smallest repeating unit of a crystal lattice, described by edge lengths a, b, c and angles α, β, γ.

| Crystal system | Edges | Angles | Bravais lattices | Example |
|---|---|---|---|---|
| Cubic | a = b = c | α = β = γ = 90° | 3 (P, I, F) | NaCl |
| Tetragonal | a = b ≠ c | α = β = γ = 90° | 2 (P, I) | White tin, TiO₂ |
| Orthorhombic | a ≠ b ≠ c | α = β = γ = 90° | 4 (P, C, I, F) | Rhombic sulphur, KNO₃ |
| Hexagonal | a = b ≠ c | α = β = 90°, γ = 120° | 1 (P) | Graphite, ZnO |
| Rhombohedral | a = b = c | α = β = γ ≠ 90° | 1 (P) | Calcite |
| Monoclinic | a ≠ b ≠ c | α = γ = 90°, β ≠ 90° | 2 (P, C) | Monoclinic sulphur |
| Triclinic | a ≠ b ≠ c | α ≠ β ≠ γ ≠ 90° | 1 (P) | K₂Cr₂O₇, CuSO₄·5H₂O |

Seven crystal systems give **14 Bravais lattices**.

| Cubic cell | Atoms per cell | Coordination number | Packing efficiency |
|---|---|---|---|
| Simple | 1 | 6 | 52.4% |
| Body-centred | 2 | 8 | 68% |
| Face-centred | 4 | 12 | 74% |

Density of a cubic crystal: **ρ = ZM/(a³N_A)**.

**Example:** Copper is fcc with a = 361 pm. Find its density (M = 63.55 g mol⁻¹).

**Solution:** a = 3.61 × 10⁻⁸ cm, a³ = 4.705 × 10⁻²³ cm³. ρ = (4 × 63.55)/(4.705 × 10⁻²³ × 6.022 × 10²³) = 254.2/28.33 = 8.97 g cm⁻³.

### Bragg's law

X-rays reflected from successive parallel planes (spacing d) reinforce when the extra path, 2d sin θ, is a whole number of wavelengths: **nλ = 2d sin θ**. For cubic crystals, d_hkl = a/√(h² + k² + l²).

**Key points to remember**

- Z = PV/nRT; Z < 1 attraction dominates, Z > 1 repulsion dominates.
- Van der Waals: (P + an²/V²)(V − nb) = nRT.
- T_c = 8a/27Rb, P_c = a/27b², V_c = 3b, T_B = a/Rb.
- 7 crystal systems, 14 Bravais lattices.
- sc, bcc, fcc: 1, 2, 4 atoms; 52.4%, 68%, 74% packing.
- nλ = 2d sin θ.

### Exam questions

#### Q1 (2 marks): What is the compressibility factor? What does a value of Z less than 1 indicate?
The compressibility factor is Z = PV/nRT, the ratio of the actual molar volume of a gas to the molar volume of an ideal gas at the same temperature and pressure. For an ideal gas Z = 1. A value of Z < 1 shows that attractive forces between molecules dominate, so the gas is more compressible than an ideal gas.

#### Q2 (2 marks): State Bragg's law and explain the terms in it.
Bragg's law is nλ = 2d sin θ. Here n is the order of reflection (1, 2, 3 …), λ is the wavelength of the X-rays, d is the spacing between successive parallel planes of atoms in the crystal, and θ is the glancing angle between the incident X-ray beam and the planes. Reflections reinforce only when this condition holds.

#### Q3 (5 marks): Derive Bragg's equation. X-rays of wavelength 1.54 Å give a first-order reflection from a set of crystal planes at θ = 15°. Find the interplanar spacing and the angle for the second-order reflection.
**Derivation:** Consider two parallel planes of atoms, separated by distance d. A beam of X-rays of wavelength λ strikes them at a glancing angle θ. Ray 1 is reflected by an atom A on the top plane; ray 2 travels deeper and is reflected by atom B directly below A on the next plane. Drop perpendiculars from A onto the incident and reflected parts of ray 2, meeting them at C and D.

The extra distance travelled by ray 2 is CB + BD. In the right-angled triangles ACB and ADB, CB = BD = d sin θ. So the path difference = 2d sin θ.

The two rays emerge in phase, giving a bright reflection, only when this path difference is a whole number of wavelengths:
**nλ = 2d sin θ**

**Numerical:**
First order, n = 1: d = λ/(2 sin θ) = 1.54/(2 × sin 15°) = 1.54/(2 × 0.2588) = 1.54/0.5176 = **2.975 Å** (about 2.98 Å).

Second order, n = 2: sin θ = 2λ/(2d) = λ/d = 1.54/2.975 = 0.5176. θ = sin⁻¹(0.5176) ≈ **31.2°**.

**Use:** measuring θ for known λ gives d values, from which the unit cell size and the type of cubic lattice can be worked out.

#### Q4 (5 marks): Describe the seven crystal systems with their axial lengths and angles. How many Bravais lattices are possible?
A crystal lattice is built from a repeating unit cell described by three edge lengths (a, b, c) and three interaxial angles (α between b and c, β between a and c, γ between a and b). On the basis of these six parameters, all crystals fall into **seven crystal systems**:

| System | Edges | Angles | Possible lattices | Example |
|---|---|---|---|---|
| Cubic | a = b = c | all 90° | Primitive, body-centred, face-centred | NaCl, Cu |
| Tetragonal | a = b ≠ c | all 90° | Primitive, body-centred | White tin, TiO₂ |
| Orthorhombic | a ≠ b ≠ c | all 90° | Primitive, end-centred, body-centred, face-centred | Rhombic sulphur |
| Hexagonal | a = b ≠ c | α = β = 90°, γ = 120° | Primitive | Graphite, ZnO |
| Rhombohedral (trigonal) | a = b = c | α = β = γ ≠ 90° | Primitive | Calcite |
| Monoclinic | a ≠ b ≠ c | α = γ = 90°, β ≠ 90° | Primitive, end-centred | Monoclinic sulphur |
| Triclinic | a ≠ b ≠ c | α ≠ β ≠ γ ≠ 90° | Primitive | K₂Cr₂O₇ |

**Bravais lattices:** Bravais showed that only 14 distinct three-dimensional lattices are possible: cubic 3 + tetragonal 2 + orthorhombic 4 + hexagonal 1 + rhombohedral 1 + monoclinic 2 + triclinic 1 = **14**. Cubic is the most symmetric system and triclinic the least symmetric.

#### Q5 (10 marks): Explain why real gases deviate from ideal behaviour. Derive the van der Waals equation and calculate the pressure exerted by 1 mol of CO₂ in a 1.0 L vessel at 300 K, comparing it with the ideal value (a = 3.59 L² atm mol⁻², b = 0.0427 L mol⁻¹). Also find the critical temperature of CO₂.
**Introduction:** An ideal gas obeys PV = nRT exactly. Real gases follow it closely only at low pressure and high temperature. A plot of Z = PV/nRT against P shows Z dipping below 1 for gases like CO₂ and N₂ at moderate pressures and rising above 1 at high pressures, while H₂ and He stay above 1.

**Causes of deviation:** two assumptions of kinetic theory are wrong for real gases.
1. Molecules have a definite volume, which is significant when the gas is compressed.
2. Molecules attract each other, which matters when they are close together (high P, low T).

**Volume correction:** the space actually free for movement is less than the vessel volume V. If b is the excluded volume per mole, the free volume is (V − nb). The excluded volume is about four times the real volume of the molecules because two molecules cannot come closer than the sum of their radii.

**Pressure correction:** a molecule about to hit the wall is pulled back by the molecules behind it, so it strikes with less force. The observed pressure P is less than the ideal pressure. The reduction depends on the number of molecules striking the wall and the number pulling them back, both proportional to the density n/V, so the reduction = an²/V². Ideal pressure = P + an²/V².

**Van der Waals equation:** replacing ideal pressure and volume in PV = nRT:
**(P + an²/V²)(V − nb) = nRT**

**Numerical (n = 1, V = 1.0 L, T = 300 K):**
Ideal: P = RT/V = 0.0821 × 300/1.0 = **24.6 atm**
Van der Waals: P = RT/(V − b) − a/V²
RT/(V − b) = 24.63/(1.0 − 0.0427) = 24.63/0.9573 = 25.73 atm
a/V² = 3.59/1.0² = 3.59 atm
P = 25.73 − 3.59 = **22.1 atm**

The real pressure is about 2.5 atm (roughly 10%) lower than ideal. The volume term alone would raise the pressure, but the attraction term lowers it more, which matches Z < 1 for CO₂ under these conditions.

**Critical constants:**
T_c = 8a/(27Rb) = (8 × 3.59)/(27 × 0.0821 × 0.0427) = 28.72/0.09465 = **303 K** (about 30 °C)
This is close to the experimental value of about 304 K (31 °C) found by Andrews.
Similarly, P_c = a/(27b²) = 3.59/(27 × 0.0427²) = 72.9 atm and V_c = 3b = 0.128 L mol⁻¹.

**Merits and limits:** the equation explains the shape of real gas isotherms, the existence of a critical point and the Boyle temperature (T_B = a/Rb). It is only approximate at very high pressures because a and b themselves change somewhat with temperature and pressure.

**Conclusion:** Real gases deviate because of molecular volume and intermolecular attraction. Van der Waals corrected the ideal gas equation for both, and with CO₂ it gives a realistic pressure and a good estimate of the critical temperature.

### Quiz

Q: How many atoms are there in one body-centred cubic unit cell?
A) 1
B) 4
C) 2
D) 6
ANS: C
EXP: 8 corners × 1/8 + 1 body centre = 2 atoms.

Q: What is the packing efficiency of a face-centred cubic lattice?
A) 52.4%
B) 68%
C) 32%
D) 74%
ANS: D
EXP: fcc (cubic close packing) fills 74% of space, the highest possible for equal spheres.

Q: What does the van der Waals constant b account for?
A) The volume occupied by the gas molecules
B) Intermolecular attraction
C) The speed of the molecules
D) The temperature of the gas
ANS: A
EXP: b is the excluded volume per mole, about four times the actual volume of the molecules.

Q: How many Bravais lattices are possible in three dimensions?
A) 7
B) 14
C) 12
D) 32
ANS: B
EXP: The seven crystal systems together allow 14 Bravais lattices.

Q: The root mean square speed of a gas is proportional to which quantity?
A) T/M
B) √(M/T)
C) M/T
D) √(T/M)
ANS: D
EXP: u_rms = √(3RT/M), so it varies as the square root of T/M.

Q: Which set of unit cell parameters describes the hexagonal system?
A) a = b = c; α = β = γ = 90°
B) a = b ≠ c; α = β = 90°, γ = 120°
C) a ≠ b ≠ c; α = γ = 90°, β ≠ 90°
D) a = b = c; α = β = γ ≠ 90°
ANS: B
EXP: Hexagonal cells have two equal edges at 120° to each other and a third edge perpendicular to both.

## Unit 4: Basic Organic Chemistry

### Bond fission

- **Homolytic fission:** the shared pair splits equally, each atom keeping one electron, giving **free radicals**. Favoured by heat, light and non-polar solvents. Example: Cl–Cl → 2 Cl• (in sunlight).
- **Heterolytic fission:** the pair goes wholly to the more electronegative atom, giving a **cation and an anion**. Favoured by polar solvents. Example: (CH₃)₃C–Br → (CH₃)₃C⁺ + Br⁻.

A full curved arrow shows movement of an electron pair; a half-headed (fish-hook) arrow shows one electron.

### Electronic effects

**1. Inductive effect (I):** permanent polarisation of a σ bond due to an electronegativity difference, passed along the carbon chain and fading quickly (negligible after about three carbons).

- **−I groups** (pull electrons): –NO₂ > –CN > –COOH > –F > –Cl > –Br > –I > –OH > –C₆H₅
- **+I groups** (push electrons): (CH₃)₃C– > (CH₃)₂CH– > CH₃CH₂– > CH₃–

−I groups stabilise the carboxylate ion and increase acid strength; +I groups decrease it.

**Example:** Arrange CH₃COOH, ClCH₂COOH, Cl₂CHCOOH and Cl₃CCOOH in increasing order of acid strength.

**Solution:** Each Cl pulls electron density away (−I), spreading the negative charge of the carboxylate ion and stabilising it. More Cl atoms give a stronger acid: CH₃COOH < ClCH₂COOH < Cl₂CHCOOH < Cl₃CCOOH. Their pKa values are roughly 4.8, 2.9, 1.3 and 0.7.

**2. Electromeric effect (E):** a temporary, complete shift of a π electron pair to one atom of a multiple bond in the presence of an attacking reagent; it disappears when the reagent is removed.

**3. Resonance (mesomeric) effect (R or M):** delocalisation of π electrons or lone pairs through a conjugated system. The real molecule is a **resonance hybrid** of contributing structures, more stable than any of them; the extra stability is the resonance energy (about 150 kJ mol⁻¹ for benzene). Contributing structures must have the same positions of atoms and the same number of unpaired electrons.

- **+R groups** (give electrons to the ring or chain): –OH, –OR, –NH₂, –NHCOCH₃, halogens
- **−R groups** (take electrons): –NO₂, –CN, –CHO, –COR, –COOH

Applications: phenol is more acidic than ethanol because the phenoxide ion is resonance stabilised; aniline is a weaker base than ammonia because the nitrogen lone pair is delocalised into the ring.

**4. Hyperconjugation:** delocalisation of σ electrons of a C–H bond on a carbon next to (α to) an empty p orbital, a radical centre or a π bond. It is also called "no-bond resonance" (Baker–Nathan effect). More α-hydrogens mean more hyperconjugative structures and greater stability.

| Carbocation | α-H atoms | Relative stability |
|---|---|---|
| (CH₃)₃C⁺ (tertiary) | 9 | Highest |
| (CH₃)₂CH⁺ (secondary) | 6 | |
| CH₃CH₂⁺ (primary) | 3 | |
| CH₃⁺ (methyl) | 0 | Lowest |

### Reaction intermediates

| Intermediate | Charge and electrons on C | Hybridisation and shape | Nature | Stability order |
|---|---|---|---|---|
| Carbocation | +, 6 electrons | sp², planar | Electrophile | 3° > 2° > 1° > CH₃⁺ |
| Carbanion | −, 8 electrons | sp³, pyramidal | Nucleophile | CH₃⁻ > 1° > 2° > 3° |
| Free radical | neutral, 7 electrons | sp², planar or nearly planar | Very reactive | 3° > 2° > 1° > CH₃• |
| Carbene | neutral, 6 electrons (2 non-bonded) | Singlet: sp², bent; triplet: two unpaired electrons | Electrophilic | Short-lived |

Allyl and benzyl carbocations, radicals and carbanions are especially stable because of resonance.

### Reagents

- **Electrophiles** (electron-seeking): H⁺, NO₂⁺, Br⁺, carbocations, and neutral Lewis acids such as BF₃ and AlCl₃.
- **Nucleophiles** (nucleus-seeking, electron-rich): OH⁻, CN⁻, RO⁻, and neutral species with lone pairs such as H₂O, NH₃ and ROH.

### Types of organic reactions

| Type | What happens | Example |
|---|---|---|
| Substitution | One atom or group replaces another | CH₄ + Cl₂ → CH₃Cl + HCl (light); CH₃Br + OH⁻ → CH₃OH + Br⁻ |
| Addition | Atoms add across a multiple bond | CH₂=CH₂ + HBr → CH₃CH₂Br |
| Elimination | Atoms are removed to form a multiple bond | CH₃CH₂Br + alc. KOH → CH₂=CH₂ + KBr + H₂O |
| Rearrangement | Atoms or groups shift within the molecule | 1,2-hydride shift in carbocations |

**Markovnikov's rule:** in addition of HX to an unsymmetrical alkene, H goes to the carbon that already has more hydrogens, because this route forms the more stable carbocation. Propene + HBr gives mainly 2-bromopropane. **Saytzeff's rule:** in elimination, the more substituted alkene is the major product; 2-bromobutane with alcoholic KOH gives mainly but-2-ene.

**Key points to remember**

- Inductive effect is permanent and works through σ bonds; it fades within about three carbons.
- Resonance hybrid is more stable than any contributing structure.
- Hyperconjugation explains 3° > 2° > 1° > methyl for carbocations and radicals.
- Carbocations are planar and sp²; simple carbanions are pyramidal and sp³.
- Electrophiles accept electron pairs; nucleophiles donate them.

### Exam questions

#### Q1 (2 marks): Distinguish between homolytic and heterolytic fission.
In homolytic fission the shared electron pair is divided equally, so each atom takes one electron and free radicals are formed (e.g. Cl₂ → 2Cl• in light). In heterolytic fission both electrons go to the more electronegative atom, forming a cation and an anion (e.g. (CH₃)₃C–Br → (CH₃)₃C⁺ + Br⁻); it is favoured by polar solvents.

#### Q2 (2 marks): What is hyperconjugation? Why is the tert-butyl carbocation more stable than the ethyl carbocation?
Hyperconjugation is the delocalisation of σ electrons of a C–H bond on a carbon adjacent to a positively charged carbon (or a π bond or radical centre) into the empty p orbital. The tert-butyl carbocation has 9 α-hydrogens and the ethyl carbocation only 3, so the positive charge is spread over many more structures in tert-butyl, making it more stable.

#### Q3 (5 marks): What is the inductive effect? Explain how it affects the strength of carboxylic acids, with suitable examples.
**Definition:** the inductive effect is the permanent displacement of σ electrons along a saturated carbon chain caused by an electronegative or electropositive atom or group. It weakens rapidly with distance and is practically zero beyond the third carbon.

**Types:**
- **−I effect:** groups that pull electrons towards themselves, e.g. –NO₂, –CN, –COOH, –F, –Cl, –Br, –I, –OH.
- **+I effect:** groups that push electrons, e.g. alkyl groups: (CH₃)₃C– > (CH₃)₂CH– > CH₃CH₂– > CH₃–.

**Effect on acid strength:** acid strength depends on the stability of the carboxylate ion RCOO⁻.
1. **−I groups increase acidity:** they pull electron density away from the –COO⁻ group, spreading the charge. ClCH₂COOH (pKa ≈ 2.9) is stronger than CH₃COOH (pKa ≈ 4.8).
2. **More −I groups, stronger acid:** CH₃COOH < ClCH₂COOH < Cl₂CHCOOH < Cl₃CCOOH.
3. **More electronegative group, stronger acid:** FCH₂COOH > ClCH₂COOH > BrCH₂COOH > ICH₂COOH.
4. **Distance matters:** 2-chlorobutanoic acid is stronger than 3-chlorobutanoic acid, which is stronger than 4-chlorobutanoic acid.
5. **+I groups decrease acidity:** they intensify the negative charge, so HCOOH > CH₃COOH > CH₃CH₂COOH.

**Conclusion:** the inductive effect explains many trends in acidity and basicity, and the stability of carbocations and carbanions.

#### Q4 (5 marks): Explain the resonance effect. Use it to explain why phenol is more acidic than ethanol and why aniline is a weaker base than ammonia.
**Resonance effect:** when a molecule can be represented by two or more Lewis structures that differ only in the arrangement of π electrons or lone pairs, the true structure is a resonance hybrid of all of them. The flow of electrons through a conjugated system due to this delocalisation is the resonance (mesomeric) effect. Groups that release electrons into the system show +R effect (–OH, –NH₂, –OR); groups that withdraw electrons show −R effect (–NO₂, –CHO, –CN).

**Rules for contributing structures:** same positions of nuclei; same number of paired and unpaired electrons; structures with more covalent bonds, complete octets and less charge separation contribute more. The hybrid is more stable than any single structure.

**Phenol vs ethanol:** when phenol loses H⁺, the phenoxide ion forms. Its negative charge is delocalised over the oxygen and the ortho and para carbons of the ring through resonance, which stabilises it. The ethoxide ion has no such delocalisation; the charge stays on oxygen and the +I effect of the ethyl group even destabilises it. So phenol ionises more readily and is more acidic (pKa about 10) than ethanol (pKa about 16).

**Aniline vs ammonia:** basicity depends on availability of the nitrogen lone pair. In aniline the lone pair is delocalised into the benzene ring (+R effect of –NH₂), so it is less available to accept a proton. In ammonia the lone pair is fully available. Hence aniline is a much weaker base than ammonia.

#### Q5 (10 marks): Discuss the formation, structure and relative stability of carbocations, carbanions, free radicals and carbenes.
**Introduction:** many organic reactions occur in steps through short-lived, highly reactive species called reaction intermediates. They form by fission of covalent bonds and are rarely isolated.

**1. Carbocations**
- **Formation:** heterolytic fission in which the leaving group takes the electron pair, e.g. (CH₃)₃C–Br → (CH₃)₃C⁺ + Br⁻.
- **Structure:** the positive carbon has only six electrons in three bonds. It is sp² hybridised and **planar** with bond angles of 120°; the empty unhybridised p orbital lies perpendicular to the plane.
- **Stability:** 3° > 2° > 1° > CH₃⁺, because alkyl groups release electrons by +I effect and hyperconjugation (9, 6, 3 and 0 α-hydrogens). Allyl and benzyl carbocations are further stabilised by resonance.
- **Behaviour:** electrophiles; they may rearrange (1,2-hydride or methyl shift) to a more stable carbocation.

**2. Carbanions**
- **Formation:** heterolytic fission in which carbon keeps the electron pair, e.g. removal of an acidic α-hydrogen by a base.
- **Structure:** the negative carbon has eight electrons (three bond pairs and one lone pair). A simple alkyl carbanion is sp³ hybridised and **pyramidal**, like NH₃.
- **Stability:** CH₃⁻ > 1° > 2° > 3°, because +I alkyl groups intensify the negative charge. −I and −R groups (–NO₂, –CN, C=O) and resonance (allyl, benzyl) stabilise carbanions.
- **Behaviour:** nucleophiles and strong bases.

**3. Free radicals**
- **Formation:** homolytic fission in light, heat or with peroxides, e.g. Cl₂ → 2Cl•; CH₄ + Cl• → CH₃• + HCl.
- **Structure:** the carbon has seven electrons with one unpaired electron. Alkyl radicals are sp² and planar or nearly planar, with the odd electron in the p orbital.
- **Stability:** 3° > 2° > 1° > CH₃•, explained by hyperconjugation; allyl and benzyl radicals are resonance stabilised.
- **Behaviour:** neutral but very reactive; paramagnetic; take part in chain reactions such as halogenation of alkanes.

**4. Carbenes**
- **Formation:** e.g. from chloroform with a strong base: CHCl₃ + OH⁻ → :CCl₃⁻ + H₂O, then :CCl₃⁻ → :CCl₂ + Cl⁻ (dichlorocarbene).
- **Structure:** a neutral divalent carbon with six electrons (two bonds and two non-bonded electrons). In **singlet** carbene both non-bonded electrons are paired in one orbital (sp², bent). In **triplet** carbene the two electrons are unpaired in different orbitals, with a wider bond angle; triplet methylene is the ground state.
- **Behaviour:** electron-deficient and electrophilic; add to C=C bonds to form cyclopropanes.

**Comparison table**

| Feature | Carbocation | Carbanion | Free radical | Carbene |
|---|---|---|---|---|
| Charge | + | − | 0 | 0 |
| Electrons round C | 6 | 8 | 7 | 6 |
| Hybridisation | sp² | sp³ | sp² (approx.) | sp² (singlet) |
| Shape | Planar | Pyramidal | Planar or nearly so | Bent |
| Nature | Electrophile | Nucleophile | Radical | Electrophile |
| Stability | 3° > 2° > 1° | 1° > 2° > 3° | 3° > 2° > 1° | Very short-lived |

**Conclusion:** the structure and stability of these intermediates decide the course and products of reactions, such as Markovnikov addition (via the more stable carbocation) and the major product of free-radical halogenation.

### Quiz

Q: Which carbocation is the most stable?
A) CH₃⁺
B) CH₃CH₂⁺
C) (CH₃)₂CH⁺
D) (CH₃)₃C⁺
ANS: D
EXP: The tertiary carbocation has the most α-hydrogens (9) for hyperconjugation and three +I methyl groups.

Q: What is the hybridisation of the negatively charged carbon in a simple alkyl carbanion?
A) sp³
B) sp²
C) sp
D) sp³d
ANS: A
EXP: The carbon has three bond pairs and one lone pair, so it is sp³ and pyramidal.

Q: Which of these acids is the strongest?
A) CH₃COOH
B) BrCH₂COOH
C) FCH₂COOH
D) ClCH₂COOH
ANS: C
EXP: Fluorine has the strongest −I effect, so it stabilises the carboxylate ion the most.

Q: Hyperconjugation involves the delocalisation of which electrons?
A) Lone-pair electrons on oxygen
B) σ electrons of a C–H bond on an α-carbon
C) π electrons of a benzene ring
D) Inner-shell electrons
ANS: B
EXP: It is the overlap of an α C–H σ bond with an adjacent empty p orbital, radical centre or π bond.

Q: What is the major product when HBr adds to propene in the absence of peroxide?
A) 1-bromopropane
B) 1,2-dibromopropane
C) 2-bromopropane
D) Propan-2-ol
ANS: C
EXP: By Markovnikov's rule the reaction goes through the more stable secondary carbocation, so Br ends up on C-2.

Q: Which of these is an electrophile?
A) NO₂⁺
B) NH₃
C) OH⁻
D) H₂O
ANS: A
EXP: The nitronium ion is electron-deficient and accepts an electron pair; the others donate lone pairs.

## Unit 5: Stereochemistry

### Classification of isomerism

**Isomers** have the same molecular formula but different arrangements of atoms.

| Type | Basis | Example |
|---|---|---|
| Chain | Different carbon skeleton | Butane and 2-methylpropane (C₄H₁₀) |
| Position | Different position of group | Propan-1-ol and propan-2-ol |
| Functional | Different functional group | Ethanol and methoxymethane (C₂H₆O) |
| Metamerism | Different alkyl groups on a polyvalent group | Ethoxyethane and 1-methoxypropane (C₄H₁₀O) |
| Tautomerism | Rapid equilibrium by proton shift | Keto–enol: CH₃COCH₃ ⇌ CH₂=C(OH)CH₃ |

**Stereoisomers** have the same connectivity but differ in spatial arrangement. They are **configurational** (optical and geometrical; interconversion needs bond breaking) or **conformational** (interconvert by rotation about single bonds).

### Optical isomerism and chirality

Plane-polarised light is rotated by **optically active** compounds: clockwise is dextrorotatory (+), anticlockwise laevorotatory (−). Rotation is measured with a polarimeter.

**Specific rotation:** [α] = α/(l × c), where α is observed rotation in degrees, l is tube length in **decimetres** and c is concentration in g mL⁻¹.

**Example:** A sucrose solution containing 0.050 g mL⁻¹ in a 2 dm tube rotates light by +6.65°. Find [α].

**Solution:** [α] = 6.65/(2 × 0.050) = +66.5°.

A molecule that is not superimposable on its mirror image is **chiral**. The usual cause is a **stereocentre**: a carbon bonded to four different groups (as C-2 of butan-2-ol or lactic acid).

- **Enantiomers:** non-superimposable mirror images; same physical properties except the direction of rotation.
- **Diastereomers:** stereoisomers that are not mirror images; different physical properties.
- **Racemic mixture:** equimolar mixture of enantiomers; optically inactive by external compensation.
- **Meso compound:** has stereocentres but an internal plane of symmetry; optically inactive by internal compensation (meso-tartaric acid).

A compound with n stereocentres has at most **2ⁿ** stereoisomers. Tartaric acid has two stereocentres but only **3** stereoisomers: (+), (−) and meso.

**Enantiomeric excess:** ee (%) = (observed [α]/[α] of pure enantiomer) × 100.

### Fischer projections and R/S nomenclature

In a **Fischer projection**, horizontal lines point towards the viewer and vertical lines away. Swapping any two groups inverts the configuration; rotating the drawing by 180° in the plane keeps it.

**Cahn–Ingold–Prelog (CIP) priority rules:**
1. Higher atomic number of the atom directly attached gets higher priority (Br > Cl > O > N > C > H).
2. For isotopes, higher mass wins (D > H).
3. If the first atoms tie, compare the sets of atoms attached to them, moving outward until a difference appears.
4. Double and triple bonds count as duplicated or triplicated atoms (–CHO counts as C bonded to O, O, H).

**Assigning R/S:** point the lowest priority group (4) away from the viewer and trace 1 → 2 → 3. Clockwise is **R** (rectus); anticlockwise is **S** (sinister). In a Fischer projection, if group 4 lies on a horizontal line, reverse the result.

**Example:** In a Fischer projection of butan-2-ol, CH₃ is at the top, C₂H₅ at the bottom, H on the left and OH on the right. Assign R or S.

**Solution:** Priorities: OH (1) > C₂H₅ (2) > CH₃ (3) > H (4). Going OH (right) → C₂H₅ (bottom) → CH₃ (top) is clockwise. H is on a horizontal line, so the answer is reversed: **(S)-butan-2-ol**.

### Geometrical isomerism and E/Z nomenclature

Restricted rotation about C=C (or in a ring) gives geometrical isomers when **each** doubly bonded carbon carries two different groups. But-2-ene shows it; but-1-ene and 2-methylpropene do not. Cis isomers have the reference groups on the same side; trans isomers on opposite sides. Trans isomers usually have higher melting points (better packing), and cis isomers are more polar; maleic acid (cis) melts at about 135 °C, fumaric acid (trans) at about 287 °C.

The **E/Z system** applies CIP priorities at each carbon: higher priority groups on the same side give **Z** (zusammen); on opposite sides **E** (entgegen). Cis is not always Z. In 2-chlorobut-2-ene, CH₃–CH=C(Cl)–CH₃, the isomer with the two methyl groups cis has the higher priority groups (CH₃ on C-2, Cl on C-3) on opposite sides, so it is **E**.

### Conformations

Rotation about a C–C single bond gives **conformations**, shown by **Newman** or **sawhorse** projections.

- **Ethane:** the **staggered** form (dihedral angle 60°) is more stable than the **eclipsed** form (0°) by about 12 kJ mol⁻¹ of torsional strain. This barrier is small, so rotation is practically free at room temperature.
- **n-Butane** (rotation about C2–C3):

| Conformation | CH₃–CH₃ dihedral | Energy above anti (approx.) |
|---|---|---|
| Anti | 180° | 0 (most stable) |
| Gauche | 60° | 3.8 kJ mol⁻¹ |
| Partly eclipsed | 120° | 16 kJ mol⁻¹ |
| Fully eclipsed (syn) | 0° | 19 kJ mol⁻¹ or more (least stable) |

**Key points to remember**

- [α] = α/(l × c) with l in dm and c in g mL⁻¹.
- Four different groups on a carbon make a stereocentre; maximum stereoisomers = 2ⁿ.
- Tartaric acid has 3 stereoisomers including the meso form.
- Lowest priority away; clockwise R, anticlockwise S; reverse if group 4 is horizontal in a Fischer projection.
- Z = higher priority groups together; E = opposite. Cis is not always Z.
- Butane stability: anti > gauche > partly eclipsed > fully eclipsed.

### Exam questions

#### Q1 (2 marks): What is a meso compound? Give one example.
A meso compound contains two or more stereocentres but also has an internal plane of symmetry, so it is superimposable on its mirror image and is optically inactive. One half of the molecule cancels the rotation of the other half (internal compensation). meso-Tartaric acid is the usual example.

#### Q2 (2 marks): Assign E or Z to the isomer of 2-chlorobut-2-ene in which the two methyl groups are cis.
At C-2 the groups are CH₃ and H, so CH₃ has higher priority; at C-3 the groups are Cl and CH₃, so Cl has higher priority. When the two methyl groups are cis, the higher priority groups (CH₃ on C-2 and Cl on C-3) are on opposite sides, so this isomer is (E)-2-chlorobut-2-ene, even though it is called cis by the methyl groups.

#### Q3 (5 marks): State the Cahn–Ingold–Prelog sequence rules. Assign R or S to butan-2-ol drawn in a Fischer projection with CH₃ at the top, C₂H₅ at the bottom, H on the left and OH on the right.
**CIP sequence rules**
1. Priority is decided by the atomic number of the atom directly attached to the stereocentre: the higher the atomic number, the higher the priority (I > Br > Cl > F > O > N > C > H).
2. Among isotopes, the heavier isotope has higher priority (D > H).
3. If two attached atoms are the same, compare the atoms attached to them (as a set, in decreasing order) and move outwards until the first point of difference. For example, –CH₂CH₃ (C with C, H, H) outranks –CH₃ (C with H, H, H).
4. A multiple bond is treated as if each bonded atom were duplicated: –CH=O counts as C attached to (O, O, H).

**Assigning the configuration:** orient the molecule with the lowest priority group away from the viewer and trace 1 → 2 → 3. Clockwise = R; anticlockwise = S.

**Applying to the given butan-2-ol:**
- Groups on C-2: –OH, –C₂H₅, –CH₃, –H.
- Priorities: –OH (1, O) > –C₂H₅ (2) > –CH₃ (3) > –H (4).
- In the Fischer projection, the path OH (right) → C₂H₅ (bottom) → CH₃ (top) runs clockwise.
- The lowest priority H is on a horizontal line, i.e. pointing towards the viewer, so the true sense is the opposite of what is seen.

**Answer:** the configuration is **S**, so the compound is (S)-butan-2-ol. Swapping H and OH in the drawing would give the R enantiomer.

#### Q4 (5 marks): Discuss the conformations of n-butane with the help of Newman projections and an energy diagram.
**Introduction:** rotation about the C2–C3 single bond of n-butane (CH₃–CH₂–CH₂–CH₃) gives infinitely many conformations. Looking along the C2–C3 bond, the front carbon (C-2) is drawn as a point with three bonds and the back carbon (C-3) as a circle with three bonds. Each carbon carries one CH₃ and two H atoms.

**Main conformations (by the dihedral angle between the two CH₃ groups):**
1. **Anti (180°):** staggered, CH₃ groups as far apart as possible. No torsional or steric strain. Most stable.
2. **Gauche (60°):** staggered but the CH₃ groups are close, giving steric strain of about 3.8 kJ mol⁻¹.
3. **Partly eclipsed (120°):** each CH₃ eclipses an H atom; torsional plus some steric strain, about 16 kJ mol⁻¹ above anti.
4. **Fully eclipsed or syn (0°):** the two CH₃ groups eclipse each other; maximum torsional and steric strain, about 19 kJ mol⁻¹ or more above anti. Least stable.

**Energy diagram (described):** plot potential energy against dihedral angle from 0° to 360°. Starting at 0° (fully eclipsed, highest peak), energy falls to a minimum at 60° (gauche), rises to a smaller peak at 120° (partly eclipsed), falls to the lowest minimum at 180° (anti), then repeats the pattern in reverse through 240° (partly eclipsed), 300° (gauche) and back to 360° (fully eclipsed).

**Order of stability:** anti > gauche > partly eclipsed > fully eclipsed.

At room temperature the barriers are low enough for rapid interconversion, so the conformers cannot be separated; most molecules are in the anti form.

#### Q5 (10 marks): Explain optical isomerism with reference to lactic acid and tartaric acid. Define specific rotation, enantiomers, diastereomers and racemic mixture. A pure enantiomer has [α] = +40°; a sample of it shows [α] = +10°. Find the enantiomeric excess and the percentage of each enantiomer.
**Introduction:** optical isomers are stereoisomers that differ in their effect on plane-polarised light. A compound is optically active if its molecules are chiral, i.e. not superimposable on their mirror images. The commonest source of chirality is a carbon atom attached to four different groups.

**Specific rotation:** the observed rotation depends on the tube length and concentration, so it is standardised as [α] = α/(l × c), where α is the observed rotation (degrees), l the path length in dm and c the concentration in g mL⁻¹, at a stated temperature and wavelength (usually the sodium D line).

**Lactic acid (CH₃–CH(OH)–COOH):** C-2 carries –H, –OH, –CH₃ and –COOH, four different groups, so it is a stereocentre. Lactic acid exists as two enantiomers, (+)-lactic acid and (−)-lactic acid, which are mirror images. They have identical melting points, solubility and density, but rotate plane-polarised light by equal amounts in opposite directions. Their equimolar mixture is (±)-lactic acid, a racemic mixture.

**Tartaric acid (HOOC–CH(OH)–CH(OH)–COOH):** C-2 and C-3 are both stereocentres carrying the same set of groups. The 2ⁿ rule predicts 4 forms, but only **3** exist:
- (+)-tartaric acid and (−)-tartaric acid: a pair of enantiomers, both optically active.
- meso-tartaric acid: has an internal plane of symmetry, so the rotation by one half cancels the other (internal compensation). It is optically inactive and is not chiral.
The meso form is a diastereomer of each of the active forms. A 50:50 mixture of (+) and (−) forms is racemic tartaric acid, inactive by external compensation and separable (resolvable) into its enantiomers, unlike the meso form.

**Definitions**

| Term | Meaning |
|---|---|
| Enantiomers | Non-superimposable mirror-image stereoisomers; same physical properties except sign of rotation |
| Diastereomers | Stereoisomers that are not mirror images; different physical properties |
| Racemic mixture | Equimolar mixture of two enantiomers; optically inactive by external compensation; can be resolved |
| Meso compound | Has stereocentres but an internal plane of symmetry; inactive by internal compensation; cannot be resolved |

**Numerical:**
Enantiomeric excess, ee = (observed [α] / [α] of pure enantiomer) × 100 = (10/40) × 100 = **25%**.
Let the (+) form be x% and the (−) form (100 − x)%. Then ee = x − (100 − x) = 2x − 100 = 25, so x = 62.5.
**(+) enantiomer = 62.5%, (−) enantiomer = 37.5%.**
Check: (62.5 − 37.5)/100 × 40° = 0.25 × 40° = +10°, as observed.

**Conclusion:** chirality caused by asymmetric carbon atoms gives rise to optical isomerism. Lactic acid, with one stereocentre, has two enantiomers; tartaric acid, with two similar stereocentres, has only three stereoisomers because one is meso. Specific rotation and enantiomeric excess let us express optical purity quantitatively.

### Quiz

Q: How many stereoisomers does tartaric acid have?
A) 2
B) 4
C) 3
D) 1
ANS: C
EXP: It has two similar stereocentres, giving (+), (−) and the optically inactive meso form.

Q: Which conformation of n-butane is the most stable?
A) Gauche
B) Anti
C) Fully eclipsed
D) Partly eclipsed
ANS: B
EXP: In the anti form the two methyl groups are 180° apart, so there is no torsional or steric strain.

Q: In the formula [α] = α/(l × c), in what unit is l expressed?
A) Decimetres
B) Centimetres
C) Metres
D) Millimetres
ANS: A
EXP: Specific rotation uses the path length of the polarimeter tube in decimetres.

Q: Which of these compounds shows geometrical isomerism?
A) But-1-ene
B) Propene
C) 2-Methylpropene
D) But-2-ene
ANS: D
EXP: In but-2-ene each doubly bonded carbon carries two different groups (CH₃ and H).

Q: Which group has the highest CIP priority?
A) –COOH
B) –CH₃
C) –OH
D) –NH₂
ANS: C
EXP: The atom directly attached in –OH is oxygen (Z = 8), higher than N (7) and C (6).

Q: Why is a racemic mixture optically inactive?
A) Its molecules have no stereocentre
B) It has an internal plane of symmetry
C) It does not absorb light
D) Equal amounts of the two enantiomers cancel each other's rotation
ANS: D
EXP: A racemic mixture is a 50:50 mixture of enantiomers, so it is inactive by external compensation.
