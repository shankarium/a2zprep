# Engineering Chemistry

Engineering Chemistry is the first-year B.Tech paper that links chemistry to the materials, fuels and processes engineers handle every day: the water that feeds a boiler, the metal that corrodes on a bridge, the coal burnt in a power plant, the polymers in a car and the instruments used to check what a substance is. These notes follow the common core of the AICTE model first-year curriculum in five units. Each unit has short notes with worked numericals, five exam questions with model answers (2, 5 and 10 marks) and a six-question quiz. All numericals are worked step by step; at 25 °C (298 K) the Nernst constant 2.303RT/F is taken as 0.0591 V.

## Unit 1: Water Technology

### Hardness of water

**Hardness** is the property of water that prevents soap from lathering. It is caused mainly by dissolved salts of calcium and magnesium. Soap (sodium stearate) reacts with these ions to form an insoluble scum:

2C₁₇H₃₅COONa + Ca²⁺ → (C₁₇H₃₅COO)₂Ca↓ + 2Na⁺

- **Temporary (carbonate) hardness** is due to bicarbonates of Ca and Mg. It is removed by boiling: Ca(HCO₃)₂ → CaCO₃↓ + H₂O + CO₂; Mg(HCO₃)₂ → Mg(OH)₂↓ + 2CO₂.
- **Permanent (non-carbonate) hardness** is due to chlorides and sulphates of Ca and Mg (CaCl₂, CaSO₄, MgCl₂, MgSO₄). Boiling does not remove it.

### Expressing hardness

Hardness is expressed in terms of **calcium carbonate equivalents** because CaCO₃ has a molar mass of 100 (equivalent weight 50) and is insoluble, which makes calculation easy.

CaCO₃ equivalent = (mass of salt × 100) / molar mass of salt (for salts with one Ca or Mg ion)

| Unit | Meaning | Relation |
|---|---|---|
| ppm | parts of CaCO₃ per 10⁶ parts of water | 1 ppm = 1 mg/L |
| °Fr (French) | parts per 10⁵ | 1 °Fr = 10 ppm |
| °Cl (Clarke) | grains per gallon (parts per 70,000) | 1 °Cl = 14.3 ppm |

BIS drinking-water standard IS 10500 gives an acceptable limit of 200 mg/L total hardness (as CaCO₃).

**Example:** A water sample contains Ca(HCO₃)₂ = 16.2 mg/L, Mg(HCO₃)₂ = 14.6 mg/L, CaSO₄ = 13.6 mg/L and MgCl₂ = 9.5 mg/L. Find temporary and permanent hardness.

**Solution:** CaCO₃ equivalents: Ca(HCO₃)₂ = 16.2 × 100/162 = 10 ppm; Mg(HCO₃)₂ = 14.6 × 100/146 = 10 ppm; CaSO₄ = 13.6 × 100/136 = 10 ppm; MgCl₂ = 9.5 × 100/95 = 10 ppm. Temporary hardness = 10 + 10 = **20 ppm**; permanent hardness = 10 + 10 = **20 ppm**; total = **40 ppm**.

### Determination by EDTA method

EDTA (disodium salt of ethylenediaminetetraacetic acid) forms stable 1:1 complexes with Ca²⁺ and Mg²⁺. The water is buffered at **pH 10** (NH₄Cl–NH₄OH buffer) and **Eriochrome Black T (EBT)** is added. EBT forms a weak **wine-red** complex with the metal ions. As EDTA is added, it takes the metal from EBT, and at the end point the free indicator gives a **steel-blue** colour.

Steps: (1) standardise EDTA with standard hard water (1 mg CaCO₃ per mL); (2) titrate the sample for total hardness; (3) boil the sample, filter and titrate again for permanent hardness; (4) temporary = total − permanent.

**Example:** 50 mL of standard hard water (1 mg CaCO₃/mL) needs 25 mL EDTA. 100 mL of sample needs 12 mL EDTA; after boiling, 100 mL needs 8 mL. Find the hardness.

**Solution:** 25 mL EDTA ≡ 50 mg CaCO₃, so 1 mL EDTA ≡ 2 mg CaCO₃. Total: 12 × 2 = 24 mg in 100 mL = **240 ppm**. Permanent: 8 × 2 = 16 mg in 100 mL = **160 ppm**. Temporary = 240 − 160 = **80 ppm**.

### Boiler troubles

- **Scale and sludge:** sludge is a soft, loose deposit (MgCO₃, MgCl₂) that can be blown down; scale is a hard adherent coating (CaSO₄, CaCO₃, Mg(OH)₂, silicates) that wastes fuel, causes overheating and can lead to explosion.
- **Priming and foaming:** priming is carrying water droplets with steam; foaming is persistent froth caused by oils and dissolved solids.
- **Caustic embrittlement:** NaOH formed from Na₂CO₃ in high-pressure boilers concentrates in cracks and makes the steel brittle.
- **Boiler corrosion:** caused by dissolved O₂, CO₂ and acids from hydrolysis of MgCl₂.

Internal treatment includes phosphate conditioning, carbonate conditioning and calgon (sodium hexametaphosphate) conditioning.

### Softening methods

- **Lime–soda process:** lime Ca(OH)₂ and soda Na₂CO₃ convert hardness salts into insoluble CaCO₃ and Mg(OH)₂. Cold process uses coagulants; hot process (80–150 °C) is faster and gives water of about 15–30 ppm hardness.
- **Zeolite (permutit) process:** Na₂Ze + Ca²⁺ → CaZe + 2Na⁺. Exhausted zeolite is regenerated with 10% NaCl brine. Residual hardness is low (about 10–15 ppm), but the treated water carries extra sodium salts.
- **Ion exchange (demineralisation):** a cation exchanger (RH) replaces metal ions by H⁺ and an anion exchanger (R′OH) replaces anions by OH⁻; H⁺ + OH⁻ → H₂O. Regenerated with dilute acid and NaOH. Gives water of near-zero hardness for high-pressure boilers.

### Desalination

Removal of dissolved salts from sea or brackish water. **Reverse osmosis (RO)** applies pressure greater than the osmotic pressure to push water through a semi-permeable membrane, leaving salts behind. Chennai's large seawater RO plants at Minjur and Nemmeli are examples. **Electrodialysis** uses ion-selective membranes and an electric field.

**Key points to remember**
- Hardness is expressed as CaCO₃ equivalent; 1 ppm = 1 mg/L = 0.1 °Fr = 0.07 °Cl.
- EDTA titration: pH 10 buffer, EBT indicator, wine red → blue.
- Scale is hard and adherent; sludge is soft and loose.
- Zeolite softening leaves sodium salts; ion exchange gives demineralised water.
- RO works against osmotic pressure through a semi-permeable membrane.

### Exam questions

#### Q1 (2 marks): Why is hardness expressed in terms of CaCO₃ equivalents?
Calcium carbonate has a molar mass of 100 and an equivalent weight of 50, which makes calculations simple. It is also the most insoluble salt formed in water treatment and is the common precipitate, so expressing all hardness-causing salts as CaCO₃ gives a single, easily compared figure.

#### Q2 (2 marks): Distinguish between scale and sludge.
Sludge is a soft, loose, slimy deposit formed in cooler parts of the boiler by salts such as MgCO₃ and MgCl₂; it can be removed by blow-down. Scale is a hard, adherent coating on the inner walls, formed by CaSO₄, CaCO₃, Mg(OH)₂ and silicates; it is difficult to remove, reduces heat transfer and can cause boiler explosion.

#### Q3 (5 marks): Describe the EDTA method for estimating the hardness of water. 50 mL of standard hard water (1 mg CaCO₃ per mL) consumed 25 mL of EDTA. 100 mL of a sample consumed 12 mL of EDTA, and 100 mL of the boiled and filtered sample consumed 8 mL. Calculate the hardness.
**Principle:** EDTA forms stable 1:1 complexes with Ca²⁺ and Mg²⁺. At pH 10 (NH₄Cl–NH₄OH buffer), Eriochrome Black T forms a weak wine-red complex with these ions. EDTA removes the metal from the indicator, and at the end point the free dye turns the solution steel blue.

**Procedure:**
1. Standardise EDTA against standard hard water.
2. Titrate the sample with buffer and EBT for total hardness.
3. Boil the sample, filter, make up the volume and titrate for permanent hardness.

**Calculation:**
- 25 mL EDTA ≡ 50 mL × 1 mg = 50 mg CaCO₃, so 1 mL EDTA ≡ 2 mg CaCO₃.
- Total hardness: 12 mL × 2 = 24 mg CaCO₃ in 100 mL = 24 × 1000/100 = **240 ppm**.
- Permanent hardness: 8 × 2 = 16 mg in 100 mL = **160 ppm**.
- Temporary hardness = 240 − 160 = **80 ppm**.

#### Q4 (5 marks): Explain the ion-exchange (demineralisation) process with reactions. State its merits.
**Principle:** Ion-exchange resins are insoluble cross-linked polymers with functional groups that exchange ions with water.

**Cation exchanger** (–SO₃H or –COOH groups, written RH):
2RH + Ca²⁺ → R₂Ca + 2H⁺; 2RH + Mg²⁺ → R₂Mg + 2H⁺

**Anion exchanger** (–NR₃OH groups, written R′OH):
R′OH + Cl⁻ → R′Cl + OH⁻; 2R′OH + SO₄²⁻ → R′₂SO₄ + 2OH⁻

The H⁺ and OH⁻ released combine: H⁺ + OH⁻ → H₂O. Water first passes the cation column, then the anion column, and a degasser removes CO₂.

**Regeneration:** cation resin with dilute HCl or H₂SO₄ (R₂Ca + 2H⁺ → 2RH + Ca²⁺); anion resin with dilute NaOH (R′Cl + OH⁻ → R′OH + Cl⁻).

**Merits:**
- Removes both cations and anions, giving water of near-zero hardness suitable for high-pressure boilers.
- Works for acidic or alkaline water.
- Residual hardness is about 0–2 ppm.

**Limitations:** costly resins and chemicals; turbid water fouls the resin.

#### Q5 (10 marks): Explain the lime–soda process of softening. Calculate the quantity of lime (90% pure) and soda (98% pure) needed to soften 50,000 litres of water containing Ca(HCO₃)₂ = 32.4 mg/L, Mg(HCO₃)₂ = 29.2 mg/L, CaSO₄ = 27.2 mg/L, MgSO₄ = 24.0 mg/L, CO₂ = 4.4 mg/L and NaCl = 58.5 mg/L.
**Introduction:** In the lime–soda process, calculated amounts of lime Ca(OH)₂ and soda Na₂CO₃ are added so that soluble hardness salts are converted into insoluble CaCO₃ and Mg(OH)₂, which settle and are filtered off.

**Reactions of lime:**
- Ca(HCO₃)₂ + Ca(OH)₂ → 2CaCO₃↓ + 2H₂O
- Mg(HCO₃)₂ + 2Ca(OH)₂ → 2CaCO₃↓ + Mg(OH)₂↓ + 2H₂O (so Mg bicarbonate needs lime twice)
- MgSO₄ + Ca(OH)₂ → Mg(OH)₂↓ + CaSO₄ (the CaSO₄ formed then needs soda)
- CO₂ + Ca(OH)₂ → CaCO₃↓ + H₂O

**Reaction of soda:** CaSO₄ + Na₂CO₃ → CaCO₃↓ + Na₂SO₄

**Cold and hot processes:** The cold process works at room temperature with coagulants such as alum and gives water of about 50–60 ppm residual hardness. The hot process (80–150 °C) is faster, needs no coagulant, removes dissolved gases and gives about 15–30 ppm.

**Formulae (values as CaCO₃ equivalents in mg/L):**
- Lime = (74/100) × [Temp Ca + 2 × Temp Mg + Perm Mg + CO₂ + …] × volume
- Soda = (106/100) × [Perm Ca + Perm Mg + …] × volume

**Step 1: CaCO₃ equivalents**

| Salt | mg/L | Molar mass | CaCO₃ eq (mg/L) | Needs |
|---|---|---|---|---|
| Ca(HCO₃)₂ | 32.4 | 162 | 20 | L |
| Mg(HCO₃)₂ | 29.2 | 146 | 20 | 2L |
| CaSO₄ | 27.2 | 136 | 20 | S |
| MgSO₄ | 24.0 | 120 | 20 | L + S |
| CO₂ | 4.4 | 44 | 10 | L |
| NaCl | 58.5 | — | not hardness | — |

**Step 2: Lime per litre** = 0.74 × [20 + 2(20) + 20 + 10] = 0.74 × 90 = 66.6 mg/L
For 50,000 L: 66.6 × 50,000 = 3,330,000 mg = 3.33 kg (pure). At 90% purity: 3.33 × 100/90 = **3.70 kg of lime**.

**Step 3: Soda per litre** = 1.06 × [20 + 20] = 42.4 mg/L
For 50,000 L: 42.4 × 50,000 = 2,120,000 mg = 2.12 kg (pure). At 98% purity: 2.12 × 100/98 = **2.16 kg of soda**.

**Conclusion:** The lime–soda process is cheap and also reduces alkalinity and some iron and manganese, but it leaves residual hardness and produces large amounts of sludge, so it is often followed by zeolite or ion-exchange polishing for boiler feed.

### Quiz

Q: The indicator used in the EDTA titration for hardness is
A) Phenolphthalein
B) Methyl orange
C) Eriochrome Black T
D) Starch
ANS: C
EXP: EBT forms a wine-red complex with Ca²⁺ and Mg²⁺ at pH 10 and turns blue when EDTA takes the metal ions.

Q: 1 degree Clarke is equal to about
A) 14.3 ppm
B) 10 ppm
C) 1 ppm
D) 0.7 ppm
ANS: A
EXP: One degree Clarke is one part per 70,000, which is 10⁶/70,000 ≈ 14.3 ppm.

Q: Water containing 12 mg/L of MgSO₄ has a hardness, as CaCO₃ equivalent, of
A) 12 ppm
B) 20 ppm
C) 6 ppm
D) 10 ppm
ANS: D
EXP: CaCO₃ equivalent = 12 × 100/120 = 10 ppm.

Q: Caustic embrittlement in boilers is caused mainly by
A) Dissolved oxygen
B) Concentrated NaOH in cracks
C) Silica
D) Oil in the feed water
ANS: B
EXP: Na₂CO₃ hydrolyses to NaOH at high pressure, and the concentrated alkali attacks the stressed steel at cracks and joints.

Q: An exhausted zeolite bed was regenerated with 10 L of NaCl solution containing 117 g/L after softening 5,000 L of hard water. The hardness of the water was
A) 100 ppm
B) 234 ppm
C) 200 ppm
D) 117 ppm
ANS: C
EXP: NaCl used = 1,170 g ≡ 1,170 × 50/58.5 = 1,000 g CaCO₃; 1,000 g in 5,000 L = 200 mg/L.

Q: In reverse osmosis, the applied pressure must be
A) Greater than the osmotic pressure
B) Equal to atmospheric pressure
C) Less than the osmotic pressure
D) Zero
ANS: A
EXP: Pressure above the osmotic pressure reverses the natural flow, pushing pure water out of the salt solution through the membrane.

## Unit 2: Electrochemistry and Corrosion

### Electrode potential

When a metal dips into a solution of its own ions, it either loses ions to the solution (oxidation) or gains them (reduction). A potential difference builds up at the interface, called the **electrode potential**. The **standard electrode potential (E°)** is measured at 25 °C, 1 M ion concentration and 1 atm gas pressure, against the **standard hydrogen electrode (SHE)**, whose potential is taken as 0 V. Reduction potentials are now used by convention.

| Electrode | E° (V) |
|---|---|
| Zn²⁺/Zn | −0.76 |
| Fe²⁺/Fe | −0.44 |
| 2H⁺/H₂ | 0.00 |
| Cu²⁺/Cu | +0.34 |
| Ag⁺/Ag | +0.80 |

The arrangement of electrodes in order of E° is the **electrochemical series**. A metal with lower E° displaces one with higher E° from solution and acts as the anode in a cell. Secondary reference electrodes such as the **calomel electrode** (Hg/Hg₂Cl₂/KCl) are used in practice because the SHE is hard to maintain.

### Galvanic cell and EMF

In a galvanic cell, oxidation occurs at the **anode (negative)** and reduction at the **cathode (positive)**. For the Daniell cell, Zn | Zn²⁺ || Cu²⁺ | Cu:

E°cell = E°cathode − E°anode = 0.34 − (−0.76) = 1.10 V

The free-energy change is **ΔG = −nFE**, where F = 96,485 C mol⁻¹. A positive EMF means negative ΔG and a spontaneous reaction.

### Nernst equation

For the reduction Mⁿ⁺ + ne⁻ → M, the electrode potential depends on concentration:

E = E° − (RT/nF) ln (1/[Mⁿ⁺]) = E° + (2.303RT/nF) log [Mⁿ⁺]

At 298 K, 2.303RT/F = 0.0591 V, so **E = E° + (0.0591/n) log [Mⁿ⁺]**. For a full cell, **Ecell = E°cell − (0.0591/n) log Q**, where Q is the reaction quotient.

**Example:** Calculate the EMF of Zn | Zn²⁺ (0.01 M) || Cu²⁺ (1 M) | Cu at 25 °C.

**Solution:** Cell reaction: Zn + Cu²⁺ → Zn²⁺ + Cu, n = 2. E°cell = 1.10 V. Q = [Zn²⁺]/[Cu²⁺] = 0.01/1 = 0.01.
Ecell = 1.10 − (0.0591/2) log 0.01 = 1.10 − 0.02955 × (−2) = 1.10 + 0.0591 = **1.159 V ≈ 1.16 V**.

A **concentration cell** has the same electrode in two solutions of different concentration: E = (0.0591/n) log (C₂/C₁), with C₂ the more concentrated (cathode) side.

### Batteries and fuel cells

- **Primary cells** cannot be recharged (dry Leclanché cell, alkaline cell).
- **Secondary cells** can be recharged. The **lead–acid battery** uses a Pb anode, PbO₂ cathode and dilute H₂SO₄; each cell gives about 2 V, and on discharge both electrodes change to PbSO₄. The **lithium-ion battery** moves Li⁺ between a graphite anode and a lithium metal oxide cathode (for example LiCoO₂ or LiFePO₄), giving about 3.2–3.7 V per cell; it powers phones and electric vehicles.
- **Fuel cells** convert the chemical energy of a fuel directly into electricity as long as fuel is supplied. In the **H₂–O₂ alkaline fuel cell**: anode H₂ + 2OH⁻ → 2H₂O + 2e⁻; cathode ½O₂ + H₂O + 2e⁻ → 2OH⁻; overall H₂ + ½O₂ → H₂O, E° = 1.23 V. Only water is produced, which is why fuel cells feature in India's green hydrogen plans.

### Corrosion

**Corrosion** is the gradual destruction of a metal by chemical or electrochemical reaction with its environment, for example rusting of iron (Fe₂O₃·xH₂O).

- **Dry (chemical) corrosion:** direct attack by gases such as O₂, Cl₂ or H₂S at high temperature. The oxide film decides further attack, judged by the **Pilling–Bedworth ratio** (volume of oxide/volume of metal): a ratio below 1 gives a porous film; a ratio of about 1 to 2 gives a protective film (Al, Cr).
- **Wet (electrochemical) corrosion:** occurs in moist conditions where anodic and cathodic areas form. At the anode, Fe → Fe²⁺ + 2e⁻. At the cathode, either hydrogen evolves (acidic medium, 2H⁺ + 2e⁻ → H₂) or oxygen is absorbed (neutral medium, O₂ + 2H₂O + 4e⁻ → 4OH⁻).
- **Galvanic corrosion:** two dissimilar metals in contact; the more active one corrodes (zinc in contact with copper).
- **Differential aeration corrosion:** the less-oxygenated part becomes anodic, for example iron below a water line, and **pitting** under dirt.
- **Stress corrosion:** stressed regions corrode in a specific medium.

### Prevention

- Proper design: avoid dissimilar-metal contact and crevices.
- **Cathodic protection:** sacrificial anode (Zn, Mg blocks on ship hulls and pipelines) or impressed current.
- **Metallic coatings:** galvanising (zinc on iron, anodic coating) and tinning (tin on iron, cathodic coating).
- Organic coatings (paints), inhibitors and alloying (stainless steel with Cr).

**Key points to remember**
- E°cell = E°cathode − E°anode; ΔG = −nFE.
- Nernst at 298 K: Ecell = E°cell − (0.0591/n) log Q.
- Lead–acid cell ≈ 2 V; H₂–O₂ fuel cell E° = 1.23 V.
- In wet corrosion, the anode corrodes; the cathode reaction is H₂ evolution or O₂ absorption.
- Galvanising protects even when scratched; tinning does not.

### Exam questions

#### Q1 (2 marks): Why is galvanised iron preferred to tinned iron for buckets and roofing?
Zinc has a lower electrode potential than iron, so in galvanised iron zinc acts as the anode and corrodes in preference to iron even if the coating is scratched. Tin has a higher electrode potential than iron, so a break in a tin coating makes iron the anode and speeds up its corrosion.

#### Q2 (2 marks): Calculate the EMF of the cell Ag | Ag⁺ (0.001 M) || Ag⁺ (0.1 M) | Ag at 25 °C.
This is a concentration cell with n = 1. E = (0.0591/1) log (0.1/0.001) = 0.0591 × log 100 = 0.0591 × 2 = 0.118 V. The electrode in the 0.1 M solution is the cathode.

#### Q3 (5 marks): Derive the Nernst equation for a single electrode and calculate the potential of a copper electrode dipped in 0.001 M CuSO₄ at 25 °C (E° Cu²⁺/Cu = +0.34 V).
**Derivation:** For the reduction Mⁿ⁺ + ne⁻ → M, the free-energy change is related to concentration by
ΔG = ΔG° + RT ln Q, where Q = 1/[Mⁿ⁺] (activity of the solid metal is 1).
Since ΔG = −nFE and ΔG° = −nFE°:
−nFE = −nFE° + RT ln (1/[Mⁿ⁺])
Dividing by −nF: E = E° − (RT/nF) ln (1/[Mⁿ⁺]) = E° + (RT/nF) ln [Mⁿ⁺]
Converting to log₁₀: E = E° + (2.303RT/nF) log [Mⁿ⁺]
At 298 K: 2.303 × 8.314 × 298/96,485 = 0.0591 V, so **E = E° + (0.0591/n) log [Mⁿ⁺]**.

**Calculation:** n = 2, [Cu²⁺] = 0.001 M = 10⁻³ M.
E = 0.34 + (0.0591/2) log 10⁻³ = 0.34 + 0.02955 × (−3) = 0.34 − 0.0887 = **0.251 V**.

The potential falls as the ion concentration decreases, which agrees with Le Chatelier's principle.

#### Q4 (5 marks): Describe the construction and working of the H₂–O₂ fuel cell. State its advantages.
**Construction:** Two porous carbon electrodes containing a catalyst (finely divided Pt or Ni) dip into an electrolyte of 25–40% KOH. Hydrogen gas is bubbled through the anode compartment and oxygen through the cathode compartment.

**Reactions (alkaline medium):**
- Anode: H₂ + 2OH⁻ → 2H₂O + 2e⁻
- Cathode: ½O₂ + H₂O + 2e⁻ → 2OH⁻
- Overall: H₂ + ½O₂ → H₂O; E° = 1.23 V

Electrons flow from the anode through the external circuit to the cathode as long as the gases are supplied.

**Advantages:**
- High efficiency, often 50–60%, because chemical energy is converted directly into electricity without a heat-engine step.
- Only product is water, so no pollution at the point of use.
- Silent, with no moving parts.

**Limitations:** high cost of catalyst, storage and safe handling of hydrogen.

**Uses:** spacecraft (water from the cell is used by crew), buses and backup power.

#### Q5 (10 marks): Explain the electrochemical theory of corrosion with the hydrogen-evolution and oxygen-absorption mechanisms. Describe galvanic and differential aeration corrosion, and explain two methods of preventing corrosion.
**Introduction:** Wet or electrochemical corrosion takes place when a metal is in contact with a conducting liquid (moisture or an electrolyte). Separate anodic and cathodic areas form on the metal, and a tiny current flows between them, like a short-circuited galvanic cell.

**Anodic reaction:** The metal is oxidised and dissolves: Fe → Fe²⁺ + 2e⁻. The anode is the part that corrodes.

**Cathodic reactions:**
1. **Hydrogen evolution** (acidic medium, no oxygen needed): 2H⁺ + 2e⁻ → H₂↑. Overall: Fe + 2H⁺ → Fe²⁺ + H₂. A small cathode area and a large anode area give uniform corrosion; this is seen when iron is in contact with acidic industrial waste.
2. **Oxygen absorption** (neutral or basic medium with dissolved O₂): ½O₂ + H₂O + 2e⁻ → 2OH⁻. Fe²⁺ and OH⁻ meet to form Fe(OH)₂, which is oxidised further: 4Fe(OH)₂ + O₂ + 2H₂O → 4Fe(OH)₃, which dehydrates to rust, Fe₂O₃·xH₂O. A scratch in a paint film acts as a small anode surrounded by a large cathode, so attack there is intense.

**Galvanic corrosion:** When two dissimilar metals are joined in an electrolyte, the metal with the lower electrode potential becomes the anode and corrodes. Examples: a steel screw in a brass fitting, zinc corroding when joined to copper. The larger the potential difference and the larger the cathode area, the faster the attack.

**Differential aeration corrosion:** When one part of a metal is exposed to more oxygen than another, the less-oxygenated part becomes the anode and corrodes. Examples: an iron rod partly dipped in water corrodes just below the water line; corrosion under dirt, rivet heads and in crevices; pitting corrosion under a drop of water.

**Prevention methods:**
1. **Cathodic protection:**
   - *Sacrificial anode:* a more active metal such as Zn, Mg or Al is connected to the structure. It corrodes instead of the structure and is replaced periodically. Used for ship hulls, buried pipelines and water tanks.
   - *Impressed current:* a DC source makes the structure the cathode, with an inert anode such as graphite buried nearby. Used for long pipelines and marine structures.
2. **Protective coatings:**
   - *Galvanising:* dipping iron in molten zinc (about 450 °C). Zinc is anodic to iron and protects it even when scratched.
   - *Tinning:* coating iron with tin; tin is cathodic and non-toxic, so it is used for food containers, but a break in the coating accelerates corrosion of iron.
   - Paints, enamels and corrosion inhibitors also act as barriers.

**Conclusion:** Corrosion is an electrochemical process, so prevention aims to remove the anode–cathode–electrolyte circuit, either by changing which metal is the anode or by keeping the electrolyte away from the metal.

### Quiz

Q: The potential of the standard hydrogen electrode is taken as
A) 1.00 V
B) 0.00 V
C) 0.34 V
D) −0.76 V
ANS: B
EXP: By convention the SHE is assigned zero potential at all temperatures, and other electrodes are measured against it.

Q: The EMF of the Daniell cell under standard conditions is
A) 0.42 V
B) 0.76 V
C) 1.10 V
D) 2.00 V
ANS: C
EXP: E°cell = 0.34 − (−0.76) = 1.10 V.

Q: The standard free-energy change of the Daniell cell (n = 2, E° = 1.10 V) is about
A) −212 kJ
B) −106 kJ
C) +212 kJ
D) −424 kJ
ANS: A
EXP: ΔG° = −nFE° = −2 × 96,485 × 1.10 = −212,267 J ≈ −212 kJ.

Q: In oxygen-absorption corrosion, the cathodic reaction is
A) Fe → Fe²⁺ + 2e⁻
B) 2H⁺ + 2e⁻ → H₂
C) Fe²⁺ → Fe³⁺ + e⁻
D) ½O₂ + H₂O + 2e⁻ → 2OH⁻
ANS: D
EXP: In neutral moist conditions, dissolved oxygen is reduced to hydroxide ions at the cathode.

Q: Magnesium blocks fixed to a ship's hull protect it by acting as
A) A cathode
B) A sacrificial anode
C) An inhibitor
D) A cathodic coating
ANS: B
EXP: Mg is more active than iron, so it corrodes in place of the hull.

Q: During discharge of a lead–acid battery, both electrodes are converted to
A) PbSO₄
B) PbO₂
C) Pb
D) PbO
ANS: A
EXP: At the anode Pb and at the cathode PbO₂ both react with H₂SO₄ to give lead sulphate, which is reversed on charging.

## Unit 3: Fuels and Combustion

### Fuels and their quality

A **fuel** is a combustible substance that releases heat on burning in air. Fuels are classified as **primary** (natural: wood, coal, crude petroleum, natural gas) or **secondary** (derived: coke, petrol, diesel, LPG, producer gas), and as solid, liquid or gaseous.

A good fuel should have high calorific value, moderate ignition temperature, low moisture and ash, low sulphur, controlled combustion, easy storage and transport, and low cost.

### Calorific value

**Calorific value (CV)** is the total heat released when unit mass (or volume) of a fuel is burnt completely. Units: kcal/kg, cal/g, kJ/kg (1 kcal = 4.184 kJ).

- **Higher (gross) calorific value, HCV:** heat released when the combustion products are cooled to room temperature, so the steam from hydrogen condenses and gives up its latent heat.
- **Lower (net) calorific value, LCV:** heat actually available when the water escapes as steam. LCV = HCV − latent heat of steam formed. Since 1 part of H gives 9 parts of water and the latent heat of steam is 587 kcal/kg, **LCV = HCV − 0.09 H × 587**, where H is the percentage of hydrogen.

**Dulong's formula** estimates HCV from ultimate analysis (percentages):
**HCV = (1/100) [8080 C + 34500 (H − O/8) + 2240 S] kcal/kg**
The term (H − O/8) is the "available hydrogen", because the oxygen in the fuel is assumed to be already combined with one-eighth of its mass of hydrogen.

**Example:** A coal has C = 80%, H = 5%, O = 6%, S = 1%, N = 2% and the rest ash. Find HCV and LCV.

**Solution:**
HCV = (1/100) [8080 × 80 + 34500 × (5 − 6/8) + 2240 × 1]
= (1/100) [646,400 + 34500 × 4.25 + 2,240]
= (1/100) [646,400 + 146,625 + 2,240] = 795,265/100 = **7,952.65 kcal/kg**
LCV = 7,952.65 − 0.09 × 5 × 587 = 7,952.65 − 264.15 = **7,688.5 kcal/kg**

### Bomb calorimeter

The **bomb calorimeter** measures the HCV of solid and liquid fuels. A weighed sample (about 0.5–1 g) is placed in a crucible inside a strong stainless-steel bomb filled with oxygen at about 25 atm. The bomb sits in a known mass of water in a copper calorimeter, with a stirrer and a Beckmann thermometer. The fuel is ignited electrically through a fuse wire, and the maximum temperature rise is noted.

Heat released = heat taken by water and calorimeter:
**HCV = (W + w)(t₂ − t₁)/x**
where x = mass of fuel, W = mass of water, w = water equivalent of the apparatus, t₂ − t₁ = temperature rise. For accurate work, corrections are applied for fuse wire, acid formation (H₂SO₄, HNO₃), cotton thread and cooling.

### Analysis of coal

Coal ranks, in increasing carbon content and calorific value: **peat → lignite → sub-bituminous → bituminous → anthracite**. Neyveli in Tamil Nadu has large lignite deposits; Jharkhand's Jharia field supplies coking coal. Indian coals are generally high in ash.

**Proximate analysis** (simple, practical):

| Test | Method | Significance |
|---|---|---|
| Moisture | Heat about 1 g at 105–110 °C for 1 hour | Lowers CV, wastes heat |
| Volatile matter | Heat moisture-free sample in covered crucible at about 925–950 °C for 7 minutes | High VM: long smoky flame, low CV |
| Ash | Burn sample in open crucible at 700–750 °C | Lowers CV, causes clinkers and disposal problems |
| Fixed carbon | 100 − (moisture + VM + ash) | Higher FC means higher CV |

**Ultimate analysis** (elemental):
- **C and H:** burn the coal in oxygen; CO₂ is absorbed in KOH and H₂O in anhydrous CaCl₂. %C = (increase in KOH mass × 12 × 100)/(44 × mass of coal); %H = (increase in CaCl₂ mass × 2 × 100)/(18 × mass of coal).
- **N:** Kjeldahl's method; %N = (volume of acid × normality × 1.4)/mass of coal.
- **S:** Eschka method, weighed as BaSO₄; %S = (mass of BaSO₄ × 32 × 100)/(233 × mass of coal).
- **O:** by difference.

### Petroleum and refining

Crude petroleum is a mixture of hydrocarbons. Refining involves removing water (Cottrell's electrical process), removing sulphur compounds and **fractional distillation**:

| Fraction | Approx. boiling range | Use |
|---|---|---|
| Gases (C₁–C₄) | below 30 °C | LPG |
| Gasoline/petrol | 40–120 °C | Motor fuel |
| Naphtha | 120–180 °C | Solvent, petrochemical feed |
| Kerosene | 180–250 °C | Domestic fuel, jet fuel |
| Diesel (gas oil) | 250–320 °C | Diesel engines |
| Heavy oil | 320–400 °C | Lubricants, fuel oil |
| Residue | above 400 °C | Bitumen, asphalt |

**Cracking** breaks heavy fractions into lighter, more useful ones (thermal cracking, or catalytic cracking over zeolite catalysts, which gives higher-octane petrol). **Knocking** in petrol engines is rated by **octane number** (iso-octane = 100, n-heptane = 0); diesel quality by **cetane number** (cetane = 100, α-methylnaphthalene = 0). India moved to BS-VI fuels nationwide in April 2020.

**Key points to remember**
- LCV = HCV − 0.09 H × 587 (kcal/kg).
- Dulong: HCV = (1/100)[8080C + 34500(H − O/8) + 2240S].
- Bomb calorimeter gives HCV = (W + w)Δt/x, with corrections.
- Fixed carbon = 100 − (moisture + VM + ash).
- Octane number for petrol, cetane number for diesel.

### Exam questions

#### Q1 (2 marks): Why is the lower calorific value of a fuel less than its higher calorific value?
Hydrogen in the fuel burns to form water. In the HCV the steam is condensed and its latent heat is counted, but in practice the water escapes as steam with the flue gases. So LCV = HCV − latent heat of the steam formed, which makes it smaller.

#### Q2 (2 marks): Define octane number and cetane number.
Octane number is the percentage by volume of iso-octane in a mixture of iso-octane and n-heptane that knocks like the petrol under test; it measures anti-knock quality of petrol. Cetane number is the percentage of cetane (n-hexadecane) in a mixture with α-methylnaphthalene that has the same ignition quality as the diesel under test.

#### Q3 (5 marks): Explain proximate analysis of coal. 2.0 g of air-dried coal weighed 1.90 g after heating at 110 °C for one hour. This residue weighed 1.30 g after heating in a covered crucible at about 950 °C for 7 minutes. A separate 2.0 g sample left 0.20 g of ash. Calculate the proximate analysis.
**Proximate analysis** finds moisture, volatile matter, ash and fixed carbon, which decide how a coal behaves in a furnace.

**Methods and significance:**
- *Moisture:* loss on heating at 105–110 °C; moisture lowers CV and wastes heat in evaporation.
- *Volatile matter:* loss when moisture-free coal is heated without air at about 925–950 °C for 7 minutes; high VM gives a long smoky flame and lower CV.
- *Ash:* residue after burning in air at 700–750 °C; ash lowers CV and forms clinkers.
- *Fixed carbon:* the remainder; high FC means high CV.

**Calculation:**
- Moisture = (2.00 − 1.90)/2.00 × 100 = 0.10/2.00 × 100 = **5%**
- Volatile matter = (1.90 − 1.30)/2.00 × 100 = 0.60/2.00 × 100 = **30%**
- Ash = 0.20/2.00 × 100 = **10%**
- Fixed carbon = 100 − (5 + 30 + 10) = **55%**

This coal, with moderate VM and 55% fixed carbon, is a bituminous type suitable for boilers.

#### Q4 (5 marks): Calculate the mass of air needed for the complete combustion of 1 kg of coal containing C = 80%, H = 5%, O = 6% and S = 1%. Air contains 23% oxygen by mass.
**Combustion reactions and oxygen needed per kg of element:**
- C + O₂ → CO₂: 12 kg C needs 32 kg O₂, so 1 kg C needs 32/12 kg O₂.
- H₂ + ½O₂ → H₂O: 2 kg H needs 16 kg O₂, so 1 kg H needs 8 kg O₂.
- S + O₂ → SO₂: 32 kg S needs 32 kg O₂, so 1 kg S needs 1 kg O₂.

**Mass of each element in 1 kg coal:** C = 0.80 kg, H = 0.05 kg, S = 0.01 kg, O = 0.06 kg.

**Oxygen needed:**
- For C: 0.80 × 32/12 = 2.1333 kg
- For H: 0.05 × 8 = 0.4000 kg
- For S: 0.01 × 1 = 0.0100 kg
- Total = 2.5433 kg
- Less oxygen already present in coal = 0.06 kg
- Net O₂ required = 2.5433 − 0.06 = **2.4833 kg**

**Air required** = 2.4833 × 100/23 = **10.80 kg** (about 10.8 kg of air per kg of coal).

In practice, excess air (often 20–50% more) is supplied to ensure complete combustion.

#### Q5 (10 marks): Describe the determination of calorific value with a bomb calorimeter. 0.95 g of coal (H = 6%) was burnt in a bomb calorimeter containing 2,200 g of water. The water equivalent of the calorimeter is 600 g. The temperature rose from 25.20 °C to 27.90 °C. Cooling correction = 0.03 °C, acid correction = 52 cal and fuse wire correction = 12 cal. Find the gross and net calorific values (latent heat of steam = 587 cal/g).
**Introduction:** The bomb calorimeter measures the gross (higher) calorific value of solid and liquid fuels by burning a known mass in excess oxygen and measuring the heat absorbed by water.

**Construction:**
- A strong stainless-steel **bomb** with a screw lid, an oxygen inlet valve and two electrodes.
- A nickel or silica **crucible** holding the weighed fuel pellet, with a fine fuse wire touching it.
- The bomb is placed in a **copper calorimeter** with a known mass of water, a **stirrer** and a **Beckmann thermometer** reading to 0.01 °C.
- The calorimeter sits inside an **air jacket and water jacket** to reduce heat exchange with surroundings.

**Working:**
1. Weigh about 0.5–1 g of fuel into the crucible and fix the fuse wire.
2. Fill the bomb with oxygen at about 25 atm and place it in the calorimeter water.
3. Stir and note the initial temperature t₁.
4. Pass current to ignite the fuel, keep stirring and note the maximum temperature t₂.

**Calculation:** Heat released by fuel = heat taken by water and apparatus:
GCV = [(W + w)(t₂ − t₁ + t_c) − (t_a + t_f)]/x
where t_c is cooling correction, t_a acid correction (heat from H₂SO₄ and HNO₃ formation), t_f fuse wire correction.
NCV = GCV − 0.09 H × 587.

**Numerical:**
- W + w = 2,200 + 600 = 2,800 g
- Temperature rise with cooling correction = (27.90 − 25.20) + 0.03 = 2.70 + 0.03 = 2.73 °C
- Heat absorbed = 2,800 × 2.73 = 7,644 cal
- Less corrections = 52 + 12 = 64 cal, giving 7,644 − 64 = 7,580 cal
- **GCV** = 7,580/0.95 = **7,978.9 cal/g** (≈ 7,979 cal/g)
- Latent heat correction = 0.09 × 6 × 587 = 316.98 cal/g
- **NCV** = 7,978.9 − 317.0 = **7,661.9 cal/g** (≈ 7,662 cal/g)

**Significance of corrections:**
- *Acid correction:* S and N in the fuel form H₂SO₄ and HNO₃, whose formation releases extra heat, so it is subtracted.
- *Fuse wire correction:* the burning wire adds heat.
- *Cooling correction:* heat lost to surroundings during the rise is added back.

**Conclusion:** The bomb calorimeter gives the gross calorific value directly; the net value is found by subtracting the latent heat of the water formed from hydrogen. The result helps in pricing coal and in designing furnaces.

### Quiz

Q: In Dulong's formula, the term (H − O/8) represents
A) Total hydrogen
B) Hydrogen in moisture
C) Available hydrogen
D) Hydrogen lost as steam
ANS: C
EXP: Oxygen in the fuel is assumed to be combined with one-eighth of its mass of hydrogen as water, so only H − O/8 is free to burn.

Q: The correct order of increasing carbon content in coal is
A) Anthracite, bituminous, lignite, peat
B) Peat, lignite, bituminous, anthracite
C) Lignite, peat, anthracite, bituminous
D) Bituminous, peat, lignite, anthracite
ANS: B
EXP: As coalification proceeds, moisture and volatile matter fall and carbon rises, from peat to anthracite.

Q: In ultimate analysis, CO₂ from the burning coal is absorbed in
A) Anhydrous CaCl₂
B) Conc. H₂SO₄
C) Water
D) KOH solution
ANS: D
EXP: KOH absorbs CO₂; the increase in its mass gives the carbon content, while CaCl₂ absorbs water.

Q: 0.20 g of coal gave 0.594 g of CO₂ on combustion. The percentage of carbon is
A) 81%
B) 72%
C) 59.4%
D) 88%
ANS: A
EXP: %C = 0.594 × 12 × 100/(44 × 0.20) = 7.128/8.8 × 100 = 81%.

Q: The fuel with octane number 0 is
A) Iso-octane
B) Cetane
C) n-Heptane
D) Benzene
ANS: C
EXP: n-Heptane knocks badly and is given octane number 0, while iso-octane is given 100.

Q: Volatile matter in coal is found by heating the moisture-free sample
A) In an open crucible at 110 °C
B) In a covered crucible at about 925–950 °C for 7 minutes
C) In an open crucible at 750 °C till constant mass
D) In a bomb with oxygen
ANS: B
EXP: Heating without air at high temperature drives off volatile matter without burning the fixed carbon.

## Unit 4: Polymers and Engineering Materials

### Basic terms

A **polymer** is a large molecule (macromolecule) built by joining many small repeating units called **monomers**. The number of repeating units in a chain is the **degree of polymerisation (DP)**:

DP = molar mass of polymer / molar mass of repeating unit

For polythene of molar mass 28,000 g/mol, DP = 28,000/28 = 1,000.

**Functionality** is the number of bonding sites in a monomer. A bifunctional monomer gives a linear chain; a trifunctional one gives a cross-linked network.

### Types of polymerisation

| Feature | Addition (chain-growth) | Condensation (step-growth) |
|---|---|---|
| Monomer | Has a double bond (C=C) | Has two reactive functional groups |
| By-product | None | Small molecule such as H₂O, HCl |
| Polymer composition | Same as monomer | Different from monomer |
| Examples | Polythene, PVC, Teflon, polystyrene | Nylon-6,6, polyester (PET), Bakelite |

Addition polymerisation proceeds by **free radical**, cationic or anionic mechanism through initiation, propagation and termination steps.

### Molecular weight of polymers

Polymer chains have different lengths, so average molar masses are used:
- **Number-average:** Mn = ΣNᵢMᵢ / ΣNᵢ
- **Weight-average:** Mw = ΣNᵢMᵢ² / ΣNᵢMᵢ
- **Polydispersity index (PDI)** = Mw/Mn (equal to 1 for a perfectly uniform polymer).

**Example:** A polymer sample has 10 molecules of molar mass 10,000, 20 of 20,000 and 10 of 40,000. Find Mn, Mw and PDI.

**Solution:**
ΣNᵢMᵢ = 10(10,000) + 20(20,000) + 10(40,000) = 100,000 + 400,000 + 400,000 = 900,000; ΣNᵢ = 40.
Mn = 900,000/40 = **22,500**.
ΣNᵢMᵢ² = 10(10⁸) + 20(4 × 10⁸) + 10(16 × 10⁸) = 25 × 10⁹.
Mw = 25 × 10⁹/900,000 = **27,778**.
PDI = 27,778/22,500 = **1.23**.

### Plastics

**Thermoplastics** are linear or slightly branched polymers that soften on heating and harden on cooling repeatedly; they can be recycled (polythene, PVC, polystyrene). **Thermosets** form a three-dimensional cross-linked network on curing and do not soften again (Bakelite, epoxy resins).

- **PVC:** from vinyl chloride, CH₂=CHCl; rigid PVC for pipes, plasticised PVC for cable insulation.
- **Teflon (PTFE):** from CF₂=CF₂; excellent chemical and heat resistance, very low friction; non-stick coatings, gaskets.
- **Nylon-6,6:** condensation of hexamethylenediamine and adipic acid; strong fibres, gears, ropes.
- **Bakelite:** phenol + formaldehyde, cross-linked; electrical switches, handles.

The **glass transition temperature (Tg)** is the temperature above which an amorphous polymer changes from a hard, glassy state to a soft, rubbery state.

### Rubber and elastomers

**Natural rubber** is cis-1,4-polyisoprene obtained from latex; Kerala produces most of India's natural rubber. Raw rubber is soft and sticky when warm, brittle when cold and has low tensile strength. **Vulcanisation** (heating with about 3–5% sulphur) forms sulphur cross-links between chains, giving higher strength, elasticity and resistance to solvents. Synthetic rubbers include **Buna-S (SBR)** (butadiene + styrene, tyres), **Buna-N (NBR)** (butadiene + acrylonitrile, oil-resistant hoses and seals) and **neoprene** (polychloroprene, belts and gaskets).

### Composites

A **composite** combines two or more materials with different properties to give a better material: a continuous **matrix** (polymer, metal or ceramic) and a **reinforcement** (fibres, particles or flakes). Examples: glass-fibre reinforced plastic (car bodies, boat hulls), carbon-fibre reinforced polymer (aircraft parts, sports goods) and reinforced cement concrete. Composites offer high strength-to-weight ratio and corrosion resistance.

### Lubricants

A **lubricant** is a substance placed between moving surfaces to reduce friction, wear and heat. Mechanisms: **fluid-film (hydrodynamic)** lubrication, where a thick film fully separates surfaces; **boundary (thin-film)** lubrication, where a thin adsorbed layer works under heavy load and low speed; and **extreme-pressure** lubrication, with additives that form protective films. Types: liquid (mineral and vegetable oils), semi-solid (greases), solid (graphite, MoS₂).

**Key points to remember**
- DP = polymer molar mass / repeat-unit molar mass.
- Addition polymers have no by-product; condensation polymers release small molecules.
- Thermoplastics soften on reheating; thermosets do not.
- Vulcanisation introduces sulphur cross-links in rubber.
- PDI = Mw/Mn ≥ 1.

### Exam questions

#### Q1 (2 marks): Define glass transition temperature.
The glass transition temperature (Tg) is the temperature below which an amorphous polymer is hard, rigid and glassy, and above which it becomes soft, flexible and rubbery because chain segments gain freedom to move. For example, polystyrene is glassy at room temperature since its Tg is about 100 °C.

#### Q2 (2 marks): What is a composite material? Give two examples.
A composite is a material made of two or more distinct phases, a matrix and a reinforcement, that together give properties neither has alone, such as high strength with low weight. Examples are glass-fibre reinforced plastic and carbon-fibre reinforced polymer.

#### Q3 (5 marks): Distinguish between thermoplastics and thermosetting plastics.

| Thermoplastics | Thermosetting plastics |
|---|---|
| Linear or slightly branched chains | Three-dimensional cross-linked network |
| Soften on heating and harden on cooling repeatedly | Set permanently on curing; do not soften again |
| Held by weak van der Waals forces between chains | Held by strong covalent cross-links |
| Usually made by addition polymerisation | Usually made by condensation polymerisation |
| Soluble in some organic solvents | Insoluble in common solvents |
| Can be reshaped and recycled | Cannot be remoulded; difficult to recycle |
| Softer and weaker | Harder, stronger and more heat resistant |
| Examples: polythene, PVC, polystyrene, nylon | Examples: Bakelite, epoxy resin, urea-formaldehyde |

**Uses:** Thermoplastics are used for pipes, bottles, films and toys; thermosets for electrical switches, laminates, adhesives and parts that must stay rigid when hot.

#### Q4 (5 marks): What is vulcanisation of rubber? Why is it necessary? Explain with the structure change.
**Need:** Raw natural rubber (cis-1,4-polyisoprene) has serious drawbacks: it becomes soft and sticky in summer and hard and brittle in winter, has low tensile strength, absorbs water, swells in oils and solvents and is easily oxidised.

**Vulcanisation:** It is the process of heating raw rubber with sulphur (about 3–5%) at about 140 °C, often with an accelerator and activator such as zinc oxide. Sulphur forms **cross-links** (–S– or –S–S– bridges) between neighbouring polyisoprene chains at the reactive allylic positions next to the double bonds.

**Structure change:** Before vulcanisation, the long chains slide past one another when stretched and do not return fully. After vulcanisation, the cross-links tie the chains together, so they stretch but spring back when released.

**Benefits:**
- Higher tensile strength and elasticity.
- Useful over a wider temperature range.
- Better resistance to oils, solvents, abrasion and oxidation.
- Lower water absorption.

**Effect of sulphur amount:** a small amount (3–5%) gives soft, elastic rubber for tyres and tubes; about 30% gives hard rubber (ebonite) used for battery cases.

#### Q5 (10 marks): What are lubricants? Explain the mechanisms of lubrication and the important properties of lubricating oils.
**Introduction:** A lubricant is a substance introduced between two surfaces in relative motion to reduce friction, wear and heat. It also cools the parts, carries away debris, seals gaps and protects against corrosion, which saves energy and extends machine life.

**Mechanisms of lubrication:**
1. **Fluid-film (thick-film or hydrodynamic) lubrication:** a continuous film of oil, at least about 1,000 Å thick, separates the surfaces completely, so the only resistance is the internal friction of the oil. It works at high speed and light load, as in shafts and bearings. Hydrocarbon oils of suitable viscosity are used.
2. **Boundary (thin-film) lubrication:** under heavy load, low speed or low viscosity the film thins, and a layer of lubricant molecules is adsorbed on the metal surfaces by physical or chemical forces. Oils with long-chain polar molecules (vegetable and animal oils, fatty acids) and solids like graphite and MoS₂ are used.
3. **Extreme-pressure lubrication:** at very high loads and temperatures, additives containing chlorine, sulphur or phosphorus react with the metal surface to form films of metal chlorides, sulphides or phosphides that resist welding and seizure. Used in gears of heavy vehicles.

**Properties of lubricating oils:**
- **Viscosity:** resistance to flow; must be suited to load and speed. Too low a viscosity breaks the film, too high wastes power.
- **Viscosity index (VI):** shows how little viscosity changes with temperature; a high VI is desirable for engines working over wide temperature ranges.
- **Flash point and fire point:** the lowest temperatures at which vapours flash momentarily and burn continuously for at least 5 seconds; a good lubricant has these well above the working temperature.
- **Cloud point and pour point:** the temperatures at which the oil becomes cloudy and stops flowing on cooling; they should be low for cold conditions.
- **Aniline point:** the lowest temperature at which equal volumes of aniline and oil mix completely; a high aniline point means fewer aromatic hydrocarbons, so less attack on rubber seals.
- **Acid value (neutralisation number):** mg of KOH needed to neutralise free acid in 1 g of oil; should be low (below about 0.1) to avoid corrosion.
- **Saponification value:** mg of KOH needed to saponify 1 g of oil; it indicates whether vegetable or animal oil is present in a blend.
- **Oiliness, carbon residue and mechanical stability** also matter in practice.

**Types (brief):** liquid lubricants (mineral and blended oils), semi-solids (greases made by thickening oil with soaps, used where oil would leak) and solids (graphite, molybdenum disulphide, used at high temperatures or loads).

**Conclusion:** The choice of lubricant depends on load, speed and temperature: hydrodynamic oils for high-speed bearings, polar oils and solids for boundary conditions and additive oils for extreme pressure.

### Quiz

Q: Which of the following is a condensation polymer?
A) Polythene
B) PVC
C) Teflon
D) Nylon-6,6
ANS: D
EXP: Nylon-6,6 forms from hexamethylenediamine and adipic acid with loss of water molecules.

Q: The degree of polymerisation of polythene of molar mass 28,000 g/mol is
A) 1,000
B) 2,800
C) 500
D) 28
ANS: A
EXP: DP = 28,000/28 = 1,000, since the repeat unit –CH₂–CH₂– has molar mass 28.

Q: Natural rubber is
A) Trans-polyisoprene
B) Cis-1,4-polyisoprene
C) Polychloroprene
D) Polybutadiene
ANS: B
EXP: Natural rubber from latex is the cis-1,4 isomer of polyisoprene; the trans form is gutta-percha.

Q: Bakelite is classed as
A) A thermoplastic
B) An elastomer
C) A thermosetting plastic
D) A natural fibre
ANS: C
EXP: Phenol and formaldehyde form a three-dimensional cross-linked network that does not soften on reheating.

Q: A lubricant used at very high temperature where oils would decompose is
A) Graphite
B) Vegetable oil
C) Petroleum jelly
D) Kerosene
ANS: A
EXP: Graphite is a solid layered lubricant that stays stable at high temperatures and heavy loads.

Q: For the sample with Mn = 22,500 and Mw = 27,778, the polydispersity index is about
A) 0.81
B) 1.00
C) 2.23
D) 1.23
ANS: D
EXP: PDI = Mw/Mn = 27,778/22,500 ≈ 1.23.

## Unit 5: Spectroscopy and Instrumental Methods

### Basics of spectroscopy

**Spectroscopy** studies the interaction of electromagnetic radiation with matter. Molecules absorb energy only in definite amounts (quanta), given by **E = hν = hc/λ**, where h is Planck's constant. Wavenumber **ν̄ = 1/λ** (in cm⁻¹) is directly proportional to energy.

| Region | Approx. wavelength | Change caused | Technique |
|---|---|---|---|
| Ultraviolet | 200–400 nm | Electronic transitions | UV spectroscopy |
| Visible | 400–800 nm | Electronic transitions | Colorimetry, visible spectroscopy |
| Infrared | 2.5–25 µm (4000–400 cm⁻¹) | Molecular vibrations | IR spectroscopy |
| Radio waves | metres | Nuclear spin flips in a magnetic field | NMR |

### Beer–Lambert law

When light passes through a solution, the **absorbance** is proportional to concentration and path length:
**A = log (I₀/I) = εcl**
where ε is the molar absorptivity (L mol⁻¹ cm⁻¹), c the concentration (mol/L) and l the path length (cm). **Transmittance** T = I/I₀ and A = −log T. This law is the basis of colorimetric analysis, for example estimating iron or nitrate in water.

**Example:** A solution in a 1 cm cell shows absorbance 0.60 at λmax. If ε = 1.5 × 10⁴ L mol⁻¹ cm⁻¹, find the concentration and percentage transmittance.

**Solution:** c = A/(εl) = 0.60/(1.5 × 10⁴ × 1) = **4.0 × 10⁻⁵ mol/L**. T = 10⁻⁰·⁶⁰ = 0.251, so **%T ≈ 25.1%**.

### UV–visible spectroscopy

Absorption of UV or visible light promotes electrons from lower to higher energy orbitals. Possible transitions, in decreasing energy: **σ → σ\***, **n → σ\***, **π → π\*** and **n → π\***. Only π → π\* and n → π\* fall in the usual 200–800 nm range.

- **Chromophore:** a group that absorbs UV/visible light (C=C, C=O, N=N, NO₂).
- **Auxochrome:** a group that does not absorb by itself but shifts and intensifies absorption when attached to a chromophore (–OH, –NH₂, –OR).
- **Bathochromic (red) shift:** to longer wavelength; **hypsochromic (blue) shift:** to shorter wavelength; **hyperchromic/hypochromic:** increase/decrease in intensity.

Conjugation lowers the energy gap and shifts λmax to longer wavelength. By the Woodward–Fieser rules, an acyclic conjugated diene has a base value of 217 nm, with +5 nm for each alkyl substituent. So 2,3-dimethyl-1,3-butadiene is predicted at 217 + 2 × 5 = 227 nm.

**Instrument:** source (deuterium lamp for UV, tungsten lamp for visible) → monochromator → sample and reference cells (quartz for UV) → detector (photomultiplier or photodiode) → recorder.

### Infrared spectroscopy

IR radiation excites **molecular vibrations**: stretching (symmetric, asymmetric) and bending (scissoring, rocking, wagging, twisting). A vibration is **IR active** only if it changes the dipole moment. A molecule of N atoms has **3N − 6** vibrational modes if non-linear and **3N − 5** if linear (H₂O: 3; CO₂: 4).

Treating a bond as a spring (Hooke's law):
**ν̄ = (1/2πc) √(k/μ)**, where k is the force constant and μ = m₁m₂/(m₁ + m₂) is the reduced mass.
Stronger bonds and lighter atoms vibrate at higher wavenumber.

| Bond | Approx. wavenumber (cm⁻¹) |
|---|---|
| O–H (alcohol, H-bonded) | 3200–3600, broad |
| N–H | 3300–3500 |
| C–H (sp³) | 2850–3000 |
| C≡N, C≡C | 2100–2260 |
| C=O | 1650–1750 (ketone about 1715) |
| C=C | 1620–1680 |

The region below about 1500 cm⁻¹ is the **fingerprint region**, unique for each compound.

### Basics of NMR spectroscopy

Nuclei such as ¹H and ¹³C have spin and behave like tiny magnets. In a strong magnetic field they occupy two energy states; absorption of radio-frequency energy flips the spin. Electrons around a proton **shield** it, so protons in different environments absorb at different frequencies. The **chemical shift (δ)** is measured relative to **tetramethylsilane (TMS)**, set at δ = 0:

**δ (ppm) = (shift from TMS in Hz)/(spectrometer frequency in MHz)**

| Proton type | Approx. δ (ppm) |
|---|---|
| Alkyl C–H | 0.9–1.5 |
| CH next to C=O | 2.0–2.5 |
| CH–O (alcohol, ether) | 3.3–4.0 |
| Aromatic | 6.5–8.0 |
| Aldehyde CHO | 9–10 |

Neighbouring protons split signals by the **n + 1 rule**: in ethanol, CH₃ appears as a triplet (next to CH₂) and CH₂ as a quartet (next to CH₃). The **area** of a signal is proportional to the number of protons. MRI scanners in hospitals use the same principle.

**Key points to remember**
- Beer–Lambert: A = εcl; A = −log T.
- UV-visible: π → π\* and n → π\*; conjugation gives red shift.
- IR active only if the dipole moment changes; modes 3N − 6 or 3N − 5.
- ν̄ = (1/2πc)√(k/μ).
- NMR: δ relative to TMS; n + 1 splitting rule.

### Exam questions

#### Q1 (2 marks): Distinguish between a chromophore and an auxochrome with one example each.
A chromophore is a group with π or non-bonding electrons that itself absorbs UV or visible light, for example C=O or N=N. An auxochrome, such as –OH or –NH₂, does not absorb in that range by itself but, when attached to a chromophore, shifts absorption to longer wavelength and usually increases its intensity.

#### Q2 (2 marks): How many vibrational modes does CO₂ have? Are all of them IR active?
CO₂ is linear with N = 3, so it has 3N − 5 = 4 vibrational modes: symmetric stretch, asymmetric stretch and two degenerate bends. The symmetric stretch does not change the dipole moment, so it is IR inactive; the asymmetric stretch (about 2349 cm⁻¹) and the bend (about 667 cm⁻¹) are IR active.

#### Q3 (5 marks): State and derive the Beer–Lambert law. A solution in a 1 cm cell has absorbance 0.60, and its molar absorptivity is 1.5 × 10⁴ L mol⁻¹ cm⁻¹. Find its concentration and percentage transmittance.
**Statement:** When monochromatic light passes through a solution, the decrease in intensity with thickness is proportional to the intensity of the light and the concentration of the absorbing substance.

**Derivation:** For a thin layer dx, −dI/dx = k′cI. Rearranging: −dI/I = k′c dx. Integrating from I₀ at x = 0 to I at x = l:
−ln (I/I₀) = k′cl, so ln (I₀/I) = k′cl.
Converting to log₁₀: log (I₀/I) = (k′/2.303)cl = εcl.
Hence **A = log (I₀/I) = εcl**, where ε is the molar absorptivity.

**Calculation:**
- c = A/(εl) = 0.60/(1.5 × 10⁴ × 1) = **4.0 × 10⁻⁵ mol/L**
- T = 10⁻ᴬ = 10⁻⁰·⁶⁰ = 0.251
- **%T = 25.1%**

**Limitations:** valid only for dilute solutions and monochromatic light; deviations occur when the solute associates, dissociates or reacts.

**Use:** colorimetric estimation of metal ions, nitrate and fluoride in water.

#### Q4 (5 marks): What is chemical shift in NMR? Explain the n + 1 rule using ethanol. A proton signal appears 630 Hz downfield from TMS in a 300 MHz instrument; find δ.
**Chemical shift:** In a magnetic field, electrons around a nucleus circulate and create a small opposing field that shields the nucleus. Protons in different electronic environments therefore resonate at slightly different frequencies. The chemical shift δ is the position of a signal relative to TMS:
δ (ppm) = (ν_sample − ν_TMS) in Hz / spectrometer frequency in MHz.
Electron-withdrawing groups (O, C=O, halogens) deshield protons and move signals downfield (higher δ).

**Why TMS:** its 12 equivalent protons give one sharp signal, it is inert and volatile, and its protons are more shielded than those of most organic compounds, so it is set at δ = 0.

**n + 1 rule:** a signal from protons with n equivalent neighbouring protons is split into n + 1 lines. In ethanol (CH₃–CH₂–OH):
- CH₃ (δ ≈ 1.2) has 2 neighbours on CH₂, so it appears as a **triplet**.
- CH₂ (δ ≈ 3.7) has 3 neighbours on CH₃, so it appears as a **quartet**.
- OH (δ variable, about 2–5) usually appears as a singlet because of rapid proton exchange.
Peak areas are in the ratio 3 : 2 : 1.

**Calculation:** δ = 630 Hz/300 MHz = **2.1 ppm**, typical of a CH₃ next to C=O, as in acetone.

#### Q5 (10 marks): Explain the principle, types of molecular vibrations, instrumentation and applications of IR spectroscopy. Calculate the vibrational wavenumber of H–³⁵Cl taking the force constant as 516 N/m (atomic masses H = 1.008, Cl = 34.969 u; 1 u = 1.6605 × 10⁻²⁷ kg; c = 2.998 × 10¹⁰ cm/s).
**Principle:** Molecules absorb infrared radiation (about 4000–400 cm⁻¹) when its frequency matches a natural vibrational frequency of a bond. Absorption occurs only if the vibration causes a change in dipole moment, so homonuclear molecules like N₂ and O₂ are IR inactive, while HCl, H₂O and CO₂ (asymmetric stretch and bend) are IR active.

**Types of vibrations:**
- **Stretching:** change in bond length; symmetric (both bonds stretch together) and asymmetric (one stretches while the other shortens).
- **Bending:** change in bond angle; in-plane (scissoring, rocking) and out-of-plane (wagging, twisting).
- Number of modes: 3N − 6 for non-linear and 3N − 5 for linear molecules.

**Hooke's law model:** a bond behaves like a spring joining two masses:
ν̄ = (1/2πc) √(k/μ), μ = m₁m₂/(m₁ + m₂).

**Calculation for H–³⁵Cl:**
- μ = (1.008 × 34.969)/(1.008 + 34.969) = 35.249/35.977 = 0.9798 u
- μ = 0.9798 × 1.6605 × 10⁻²⁷ = 1.627 × 10⁻²⁷ kg
- k/μ = 516/(1.627 × 10⁻²⁷) = 3.172 × 10²⁹ s⁻²
- √(k/μ) = 5.632 × 10¹⁴ s⁻¹
- 2πc = 2 × 3.1416 × 2.998 × 10¹⁰ = 1.8837 × 10¹¹ cm/s
- ν̄ = 5.632 × 10¹⁴/1.8837 × 10¹¹ ≈ **2,990 cm⁻¹**
The observed absorption is near 2,886 cm⁻¹; the small difference arises because real bonds are anharmonic, not perfect springs.

**Instrumentation:**
- *Source:* Nernst glower (rare-earth oxide rod) or globar (silicon carbide rod) heated to give IR radiation.
- *Sample holder:* cells of NaCl or KBr, which are transparent to IR (glass and quartz absorb IR). Solids are ground with KBr and pressed into pellets or made into a Nujol mull.
- *Monochromator or interferometer:* modern FTIR instruments use a Michelson interferometer and Fourier transform for speed and sensitivity.
- *Detector:* thermocouple, bolometer or pyroelectric (DTGS) detector.
- *Recorder:* plots % transmittance against wavenumber.

**Applications:**
- Identifying functional groups: O–H (3200–3600 cm⁻¹, broad), C=O (1650–1750 cm⁻¹), C≡N (about 2250 cm⁻¹).
- Confirming identity of a compound by matching the fingerprint region (below about 1500 cm⁻¹).
- Studying hydrogen bonding, which broadens and lowers the O–H band.
- Following reactions, for example disappearance of C=O when a ketone is reduced to an alcohol.
- Checking purity of drugs and polymers in quality control.

**Conclusion:** IR spectroscopy is a quick, non-destructive way to find which functional groups a molecule contains, and with the fingerprint region, to confirm its identity.

### Quiz

Q: According to the Beer–Lambert law, absorbance is
A) Inversely proportional to concentration
B) Independent of path length
C) Directly proportional to concentration and path length
D) Equal to transmittance
ANS: C
EXP: A = εcl, so absorbance rises linearly with both concentration and path length.

Q: A solution transmits 10% of the incident light. Its absorbance is
A) 0.1
B) 10
C) 2
D) 1
ANS: D
EXP: A = −log T = −log 0.10 = 1.

Q: Cells for IR spectroscopy are made of NaCl or KBr because
A) They are cheap
B) They are transparent to IR radiation
C) They absorb IR strongly
D) They conduct electricity
ANS: B
EXP: Glass and quartz absorb IR, while alkali halides such as NaCl and KBr let IR pass.

Q: The number of vibrational modes of a water molecule is
A) 3
B) 4
C) 6
D) 9
ANS: A
EXP: H₂O is non-linear with N = 3, so it has 3N − 6 = 3 modes.

Q: The predicted λmax of 2,3-dimethyl-1,3-butadiene by Woodward–Fieser rules is
A) 217 nm
B) 232 nm
C) 222 nm
D) 227 nm
ANS: D
EXP: Base value 217 nm plus 5 nm for each of the two alkyl substituents gives 227 nm.

Q: In the ¹H NMR spectrum of ethanol, the CH₂ signal appears as a
A) Singlet
B) Doublet
C) Quartet
D) Triplet
ANS: C
EXP: CH₂ has three neighbouring CH₃ protons, so by the n + 1 rule it splits into four lines.
