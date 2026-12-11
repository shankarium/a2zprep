# Chemistry II: Physical Chemistry, Part 2

Equilibrium, solutions, electrochemistry and kinetics together give about a quarter of chemistry marks in JEE Main and NEET. Each is formula-driven, so practise the standard numerical types until they are automatic.

## Chemical Equilibrium

- At equilibrium the forward and backward rates are equal; concentrations stay constant (dynamic equilibrium).
- **Law of mass action:** for aA + bB ⇌ cC + dD, K_c = [C]ᶜ[D]ᵈ/[A]ᵃ[B]ᵇ (pure solids and liquids are left out). **K_p = K_c(RT)^Δn** (Δn = gaseous moles of products − reactants).
- **Manipulating K:** reversing the reaction → 1/K; multiplying the equation by n → Kⁿ; adding reactions → multiply their K values.
- **Reaction quotient Q:** Q < K → forward reaction proceeds; Q > K → backward; Q = K → at equilibrium.
- **Le Chatelier's principle:** a system shifts to oppose a change.
    - Adding reactant or removing product → shifts forward.
    - Increasing pressure → shifts to fewer gas moles (no effect when Δn = 0).
    - Raising temperature favours the **endothermic** direction; K changes only with temperature.
    - A catalyst speeds both directions equally; it does not change K or the position of equilibrium.
    - Adding an inert gas at constant volume: no effect; at constant pressure: shifts towards more gas moles.
- **Haber process** (N₂ + 3H₂ ⇌ 2NH₃, exothermic): high pressure (about 200 atm), moderate temperature (about 700 K), iron catalyst. **Contact process** (2SO₂ + O₂ ⇌ 2SO₃): V₂O₅ catalyst.
- **Degree of dissociation** α from vapour density: α = (D − d)/[(n − 1)d].

!!! note "Asked in past papers"
    Equilibrium is in the JEE Main top ten (27 questions across 2025 shifts) and NEET's top chemistry chapters. Typical questions: K_p–K_c conversion, K for combined or reversed reactions, effect of changes by Le Chatelier's principle, and degree of dissociation from equilibrium pressure.

## Ionic Equilibrium: Acids, Bases and Buffers

- **Acid–base theories:** Arrhenius (H⁺/OH⁻ in water), **Brønsted–Lowry** (proton donor/acceptor; conjugate pairs), **Lewis** (electron-pair acceptor/donor: BF₃, AlCl₃ are Lewis acids; NH₃ a Lewis base).
- **Water:** K_w = [H⁺][OH⁻] = 10⁻¹⁴ at 25 °C (rises with temperature). pH = −log[H⁺]; pH + pOH = 14.
- **Weak acid** HA: degree of ionisation α = √(K_a/C) (Ostwald's dilution law; α rises on dilution); [H⁺] = √(K_aC); pH = ½(pK_a − log C).
- **Salt hydrolysis:**
    - Strong acid + strong base salt (NaCl): neutral, pH 7.
    - Weak acid + strong base (CH₃COONa): basic; pH = 7 + ½(pK_a + log C).
    - Strong acid + weak base (NH₄Cl): acidic; pH = 7 − ½(pK_b + log C).
    - Weak acid + weak base (CH₃COONH₄): pH = 7 + ½(pK_a − pK_b), independent of concentration.
- **Buffers** resist pH change. **Henderson equation:** acidic buffer pH = pK_a + log([salt]/[acid]); basic buffer pOH = pK_b + log([salt]/[base]). Maximum buffer capacity when [salt] = [acid]. Blood is buffered at pH ≈ 7.4 (H₂CO₃/HCO₃⁻).
- **Common ion effect:** adding a common ion suppresses ionisation (NH₄Cl reduces NH₄OH ionisation; used in qualitative analysis).
- **Solubility product** K_sp: for AₓBᵧ with solubility s, K_sp = xˣyʸ s^(x+y) (AgCl: s²; CaF₂: 4s³). Precipitation occurs when the ionic product exceeds K_sp. A common ion lowers solubility.
- **Indicators:** phenolphthalein (pH 8.3–10; strong acid–strong base and weak acid–strong base titrations), methyl orange (3.1–4.4; strong acid–weak base).

!!! note "Asked in past papers"
    Questions ask pH of mixtures of strong acids and bases, pH of a buffer or of a salt solution, solubility from K_sp and its fall in the presence of a common ion, and choosing the right indicator.

## Solutions and Colligative Properties

- **Henry's law:** solubility of a gas ∝ its partial pressure, p = K_H x (soft drinks bottled under pressure; scuba divers' bends; less oxygen at altitude).
- **Raoult's law:** for a solution of volatile liquids, pᵢ = xᵢpᵢ°; total P = x_A p_A° + x_B p_B°. Vapour composition is richer in the more volatile component.
- **Ideal solutions** obey Raoult's law at all compositions: ΔH_mix = 0, ΔV_mix = 0 (benzene + toluene).
    - **Positive deviation** (weaker A–B attractions: ethanol + acetone, CS₂ + acetone, ethanol + water): higher vapour pressure; minimum-boiling azeotropes (ethanol–water, 95.6% ethanol).
    - **Negative deviation** (stronger A–B attractions: chloroform + acetone, HNO₃ + water): lower vapour pressure; maximum-boiling azeotropes.
- **Colligative properties** depend only on the number of solute particles:
    - Relative lowering of vapour pressure (p° − p)/p° = x_solute.
    - Elevation of boiling point ΔT_b = K_b m.
    - Depression of freezing point ΔT_f = K_f m (water K_f = 1.86 K kg/mol; salt on icy roads, antifreeze).
    - **Osmotic pressure** π = CRT (best for macromolecules like proteins). Isotonic solutions have equal π (0.9% saline for blood cells); **reverse osmosis** desalinates water.
- **van 't Hoff factor** i = observed/normal colligative property: dissociation gives i > 1 (NaCl ≈ 2, CaCl₂ ≈ 3, K₄[Fe(CN)₆] ≈ 5); association gives i < 1 (acetic acid dimerises in benzene, i ≈ 0.5). Multiply each formula by i. For dissociation i = 1 + (n − 1)α.

!!! note "Asked in past papers"
    Solutions had 27 questions across the 2025 JEE Main shifts. Expect molar mass from freezing-point depression, comparing boiling points of equimolal solutions (more particles, higher boiling point), van 't Hoff factor with partial dissociation, and Raoult's-law vapour composition.

## Redox Reactions and Electrochemistry

- **Oxidation** = loss of electrons or increase in oxidation number; **reduction** = gain. Oxidising agent gets reduced.
- **Oxidation number rules:** elements 0; O usually −2 (−1 in peroxides, +2 in OF₂); H +1 (−1 in metal hydrides); F always −1; the sum equals the charge. Balance redox equations by the ion-electron (half-reaction) method.
- **Disproportionation:** the same element is oxidised and reduced (Cl₂ + NaOH; H₂O₂ → H₂O + O₂).
- **Galvanic cell:** anode (oxidation, negative) | cathode (reduction, positive); salt bridge keeps neutrality. E°cell = E°cathode − E°anode (reduction potentials). Positive E°cell → spontaneous.
- **Electrochemical series:** more negative E° → stronger reducing agent (Li strongest; F₂ strongest oxidising agent). Metals above hydrogen (negative E°) displace H₂ from acids.
- **Nernst equation:** E = E° − (0.059/n) log Q at 298 K. At equilibrium E = 0: E° = (0.059/n) log K. **ΔG° = −nFE°** (F = 96,500 C/mol).
- **Conductance:** κ (specific conductance; SI unit S/m, but in S cm⁻¹ for the next formula); **molar conductivity** Λ_m = κ × 1000/M (S cm² mol⁻¹), rises with dilution. Strong electrolytes: Λ_m = Λ°_m − A√C (Debye–Hückel–Onsager). **Kohlrausch's law:** Λ°_m = Σ ionic contributions (used for weak electrolytes: α = Λ_m/Λ°_m).
- **Electrolysis (Faraday's laws):** mass deposited m = ZIt = (M/nF)It. Products: at the cathode, the species with higher reduction potential (in aqueous NaCl, H₂ forms, not Na); at the anode, oxidation (Cl₂ from concentrated NaCl, O₂ from dilute).
- **Batteries:** dry cell (Leclanché), mercury cell (constant voltage), **lead storage battery** (rechargeable; H₂SO₄ density falls on discharge), Ni–Cd, **lithium-ion**, **fuel cells** (H₂–O₂, used in Apollo missions; product water). **Corrosion** of iron is electrochemical; prevented by galvanisation (zinc), sacrificial anodes, paint.

!!! note "Asked in past papers"
    Nernst equation calculations, E°cell to K or ΔG°, molar conductivity and Kohlrausch's law, mass deposited in electrolysis, the products of electrolysis of brine, and oxidation numbers in unusual compounds (CrO₅, H₂SO₅) are standard.

## Chemical Kinetics

- **Rate** = −(1/a)d[A]/dt = (1/c)d[C]/dt. **Rate law** rate = k[A]ˣ[B]ʸ; order x + y is found by experiment (may be fractional or zero); **molecularity** is the number of molecules in an elementary step (whole number, never zero).
- **Units of k:** zero order mol L⁻¹ s⁻¹; first order s⁻¹; second order L mol⁻¹ s⁻¹; general (mol L⁻¹)^(1−n) s⁻¹.

| Order | Integrated law | Half-life |
|---|---|---|
| Zero | [A] = [A]₀ − kt | [A]₀/2k (∝ [A]₀) |
| First | k = (2.303/t) log([A]₀/[A]) | 0.693/k (independent of [A]₀) |
| Second (one reactant) | 1/[A] − 1/[A]₀ = kt | 1/k[A]₀ |

- Time for 75% completion of a first-order reaction = 2 half-lives; 99.9% ≈ 10 half-lives. Radioactive decay is first order.
- **Pseudo-first-order:** one reactant in large excess (hydrolysis of an ester in water; inversion of cane sugar).
- **Effect of temperature:** rate roughly doubles for every 10 °C rise. **Arrhenius equation** k = Ae^(−Eₐ/RT); log(k₂/k₁) = (Eₐ/2.303R)(1/T₁ − 1/T₂). A plot of ln k vs 1/T has slope −Eₐ/R.
- **Catalysts** lower activation energy by giving an alternative path; they do not change ΔH or K.
- **Collision theory:** effective collisions need enough energy and the right orientation.

!!! note "Asked in past papers"
    Kinetics had 25 questions across the 2025 JEE Main shifts. Typical: order from initial-rate data, half-life questions, activation energy from rate constants at two temperatures, units of k, and graphs of concentration or ln k.

## Surface Chemistry (Board and Agniveer Level)

JEE Main and NEET have removed surface chemistry from their syllabi, but it is in Class 12 board courses and can appear in Army Technical and Navy papers.

- **Adsorption** (surface) vs absorption (bulk). Physisorption (weak van der Waals, multilayer, reversible, low ΔH) and chemisorption (chemical bonds, monolayer, high ΔH). Adsorption is exothermic and decreases with temperature (physisorption). **Freundlich isotherm** x/m = kP^(1/n).
- **Catalysis:** homogeneous and heterogeneous; enzymes (very specific, work best at body temperature and a particular pH); promoters and poisons.
- **Colloids:** particle size 1–1,000 nm; **Tyndall effect** (scattering of light), **Brownian motion**, electrophoresis, coagulation (Hardy–Schulze rule: higher charge of the opposite ion coagulates more; Al³⁺ > Ba²⁺ > Na⁺). Examples: milk (emulsion), fog (aerosol), butter (gel), smoke (solid in gas).

!!! note "Asked in past papers"
    Navy and Army Technical papers may ask the Tyndall effect, types of colloids with examples, and the difference between physisorption and chemisorption.
