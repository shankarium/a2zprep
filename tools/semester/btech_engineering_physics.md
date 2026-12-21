# Engineering Physics

Engineering Physics is the first-year B.Tech paper that links the physics of light, quantum particles, solids and electromagnetic fields to the devices engineers use every day: lasers, optical fibres, semiconductor chips, Hall sensors and wireless links. These notes follow the common core of the AICTE model curriculum in five units: wave optics, lasers and optical fibres, quantum mechanics, solid state and semiconductor physics, and electromagnetic theory. Each unit has compact notes with worked numericals, five exam questions with model answers (2, 5 and 10 marks), and a six-question quiz. All constants are SI values: h = 6.626 × 10⁻³⁴ J s, ħ = h/2π = 1.055 × 10⁻³⁴ J s, e = 1.602 × 10⁻¹⁹ C, c = 3.00 × 10⁸ m/s, mₑ = 9.109 × 10⁻³¹ kg, k = 1.381 × 10⁻²³ J/K, ε₀ = 8.854 × 10⁻¹² F/m and μ₀ = 1.257 × 10⁻⁶ H/m (≈ 4π × 10⁻⁷ H/m).

## Unit 1: Wave Optics: Interference, Diffraction and Polarisation

### Interference

**Interference** is the redistribution of light energy when two or more coherent waves overlap, giving bright and dark regions (fringes). Two sources are **coherent** when they have the same frequency and a constant phase difference. In practice coherent sources are obtained from a single source by:

- **Division of wavefront**: Young's double slit, Fresnel's biprism.
- **Division of amplitude**: thin films, wedge-shaped films, Newton's rings, Michelson interferometer.

If the path difference between two waves is Δ, the phase difference is δ = (2π/λ) Δ.

| Condition | Path difference | Result |
|---|---|---|
| Constructive | Δ = nλ | Bright fringe |
| Destructive | Δ = (2n + 1) λ/2 | Dark fringe |

### Thin films

When light falls on a thin film of refractive index μ and thickness t, part is reflected from the top surface and part from the bottom surface. The optical path difference between the two reflected rays is 2μt cos r, where r is the angle of refraction inside the film. Reflection at a denser medium adds a phase change of π (an extra path of λ/2). So, in **reflected light**:

- Bright: 2μt cos r = (2n − 1) λ/2, n = 1, 2, 3 …
- Dark: 2μt cos r = nλ, n = 0, 1, 2 …

In transmitted light the conditions are reversed. A film much thinner than λ looks dark in reflected light. Soap bubbles and oil on wet roads show colours because different wavelengths satisfy the bright condition at different thicknesses. **Anti-reflection coatings** on spectacle and camera lenses use a layer of thickness λ/(4μ) so that the two reflected rays cancel.

### Newton's rings

A plano-convex lens of large radius of curvature R rests on a flat glass plate, enclosing a thin air film whose thickness grows outward. At distance r from the point of contact, the film thickness is t = r²/(2R). Under normal incidence with monochromatic light, circular fringes of equal thickness appear. In reflected light (air film, μ = 1):

- Dark rings: Dₙ² = 4nλR
- Bright rings: Dₙ² = 2(2n − 1) λR

The centre (t = 0) is dark. The rings get closer together outward because Dₙ ∝ √n. To avoid errors at the contact point, λ is found from two rings: **λ = (Dₙ₊ₚ² − Dₙ²) / (4pR)**. With a liquid of index μ between lens and plate, Dₙ² = 4nλR/μ, so the rings shrink.

**Example:** In a Newton's rings experiment, the diameters of the 5th and 15th dark rings are 0.336 cm and 0.590 cm. The radius of curvature of the lens is 100 cm. Find λ.

**Solution:** p = 10. Dₙ₊ₚ² − Dₙ² = 0.590² − 0.336² = 0.3481 − 0.1129 = 0.2352 cm². λ = 0.2352 / (4 × 10 × 100) = 5.88 × 10⁻⁵ cm = 588 nm (close to the sodium yellow line).

### Diffraction

**Diffraction** is the bending of light around the edges of an obstacle or aperture whose size is comparable to the wavelength. In **Fresnel diffraction** the source or screen is at a finite distance; in **Fraunhofer diffraction** both are effectively at infinity (achieved with lenses), so the wavefronts are plane.

**Single slit (Fraunhofer):** for slit width a, the intensity is I = I₀ (sin β/β)², where β = (πa sin θ)/λ. Minima occur at **a sin θ = mλ** (m = ±1, ±2 …). The central maximum has angular width 2λ/a and linear width 2λD/a on a screen at distance D.

**Example:** For λ = 600 nm, a = 0.2 mm and D = 1 m, central maximum width = 2λD/a = 2 × 600 × 10⁻⁹ × 1/(0.2 × 10⁻³) = 6 mm.

**Diffraction grating:** a plane transmission grating has N lines per unit length, so the grating element is d = (a + b) = 1/N. Principal maxima obey **d sin θ = nλ**. The highest possible order is the largest whole number below d/λ. The **resolving power** is λ/dλ = nN₀, where N₀ is the total number of lines illuminated.

### Polarisation

Polarisation shows that light is a **transverse** wave. In **unpolarised** light the electric vector vibrates in all directions perpendicular to the ray; in **plane-polarised** light it vibrates in one plane. Light can also be circularly or elliptically polarised.

Ways to produce plane-polarised light:

- **Reflection**: at Brewster's angle θ_B, the reflected light is completely plane-polarised. **Brewster's law: tan θ_B = μ.** At this angle, the reflected and refracted rays are perpendicular. For glass (μ = 1.5), θ_B = 56.3°.
- **Double refraction**: calcite and quartz split light into an ordinary (O) ray and an extraordinary (E) ray, polarised at right angles.
- **Selective absorption (dichroism)**: Polaroid sheets used in sunglasses and LCD screens.

**Malus' law:** the intensity transmitted by an analyser is I = I₀ cos² θ, where θ is the angle between the transmission axes. Unpolarised light passing a polariser loses half its intensity. A **quarter-wave plate** has thickness t = λ / [4(μₒ − μₑ)] and turns plane-polarised light at 45° to its axis into circularly polarised light; a half-wave plate has twice this thickness.

**Key points to remember**

- Coherent sources are essential for sustained interference.
- Thin film in reflected light: dark when 2μt cos r = nλ (extra λ/2 from reflection).
- Newton's rings: Dₙ² = 4nλR (dark, reflected); centre dark; λ = (Dₙ₊ₚ² − Dₙ²)/(4pR).
- Single slit minima: a sin θ = mλ; grating maxima: d sin θ = nλ.
- Brewster: tan θ_B = μ; Malus: I = I₀ cos² θ.

### Exam questions

#### Q1 (2 marks): Why is the centre of Newton's rings dark in reflected light?
At the point of contact the air film thickness is zero, so the geometrical path difference between the two reflected rays is zero. However, the ray reflected from the glass plate (a denser medium) suffers a phase change of π, which is an extra path of λ/2. The net path difference is λ/2, the condition for destructive interference, so the centre appears dark.

#### Q2 (2 marks): State Brewster's law and find the polarising angle for glass of refractive index 1.5.
Brewster's law states that the tangent of the polarising angle equals the refractive index of the reflecting medium, tan θ_B = μ; at this angle the reflected light is completely plane-polarised and the reflected and refracted rays are perpendicular. For μ = 1.5, θ_B = tan⁻¹(1.5) = 56.3°.

#### Q3 (5 marks): Derive the conditions for bright and dark fringes in a thin film seen in reflected light.
**Set-up:** A film of thickness t and refractive index μ is in air. A ray incident at angle i is partly reflected at the top surface (ray 1) and partly refracted at angle r, reflected at the bottom surface and emerges as ray 2, parallel to ray 1.

**Path difference:** Let the ray strike the top surface at A, refract to B on the lower surface, reflect and emerge at C. Ray 1 is the part reflected at A. Draw CD perpendicular to ray 1 (D on ray 1); beyond C and D both rays travel equal paths. The optical path difference is Δ = μ(AB + BC) − AD. From the geometry, AB = BC = t/cos r and AD = AC sin i = 2t tan r sin i. Using sin i = μ sin r:

Δ = 2μt/cos r − 2μt sin² r/cos r = 2μt (1 − sin² r)/cos r = 2μt cos r.

**Phase change:** Ray 1 is reflected from a denser medium (air to film), so it suffers a phase change of π, equivalent to λ/2. Effective path difference = 2μt cos r − λ/2.

**Conditions:**

- Bright (constructive): 2μt cos r − λ/2 = nλ, i.e. 2μt cos r = (2n − 1) λ/2.
- Dark (destructive): 2μt cos r = nλ.

**Remarks:** In transmitted light the conditions interchange, so the two patterns are complementary. A very thin film (t → 0) appears dark in reflection, as seen just before a soap film bursts.

#### Q4 (5 marks): A plane transmission grating has 5000 lines per cm. Light of wavelength 589 nm falls normally on it. Find the angles of the first and second order maxima and the highest order visible.
**Formula:** d sin θ = nλ, where d = 1/N.

**Grating element:** N = 5000 lines/cm = 5 × 10⁵ lines/m, so d = 1/(5 × 10⁵) = 2 × 10⁻⁶ m.

**First order (n = 1):** sin θ₁ = λ/d = 589 × 10⁻⁹ / 2 × 10⁻⁶ = 0.2945, so θ₁ = sin⁻¹(0.2945) = 17.1°.

**Second order (n = 2):** sin θ₂ = 2 × 0.2945 = 0.589, so θ₂ = sin⁻¹(0.589) = 36.1°.

**Highest order:** sin θ cannot exceed 1, so n_max < d/λ = 2 × 10⁻⁶ / 589 × 10⁻⁹ = 3.40. The highest order observed is n = 3 (at sin θ₃ = 0.8835, θ₃ = 62.1°).

**Comment:** Higher orders are more spread out, which is why spectrometers often use the second or third order for better dispersion, but the intensity falls with order. The resolving power in order n is nN₀; if 2 cm of this grating is illuminated, N₀ = 10,000 and first-order resolving power is 10,000, enough to separate the sodium D lines (which need about 982).

#### Q5 (10 marks): Describe Newton's rings experiment. Derive the expression for the diameter of dark rings in reflected light and show how it is used to find the wavelength of light and the refractive index of a liquid.
**Introduction:** Newton's rings are circular interference fringes formed by the air film between a plano-convex lens of large radius of curvature and a plane glass plate. They are fringes of equal thickness, produced by division of amplitude.

**Apparatus:** A sodium lamp gives monochromatic light, which a lens makes parallel. A glass plate inclined at 45° reflects it vertically down onto the lens–plate arrangement. A travelling microscope placed above views the reflected light and measures ring diameters.

**Formation:** Light reflected from the lower curved surface of the lens and from the top of the glass plate interferes. The air film thickness is zero at the contact point and increases radially, and the locus of equal thickness is a circle, so the fringes are concentric rings.

**Thickness of film:** Let R be the radius of curvature and t the film thickness at distance r from the centre. From the geometry of the circle, r² = t(2R − t) ≈ 2Rt, because t ≪ R. So t = r²/(2R).

**Condition for dark rings:** For an air film (μ = 1) at normal incidence (cos r = 1), the effective path difference is 2t + λ/2. Dark rings form when 2t = nλ. Substituting t:

2 × r²/(2R) = nλ, so rₙ² = nλR and, with Dₙ = 2rₙ, **Dₙ² = 4nλR**.

So Dₙ ∝ √n: the rings crowd together as n increases. For bright rings, Dₙ² = 2(2n − 1)λR.

**Determination of λ:** Since the exact order at the centre is uncertain (dust, imperfect contact), diameters of the nth and (n + p)th dark rings are measured:

Dₙ₊ₚ² − Dₙ² = 4(n + p)λR − 4nλR = 4pλR, so **λ = (Dₙ₊ₚ² − Dₙ²) / (4pR)**.

A graph of Dₙ² against n is a straight line with slope 4λR. R is measured with a spherometer.

**Worked numerical:** D₅ = 0.336 cm, D₁₅ = 0.590 cm, R = 100 cm, p = 10.
Dₙ₊ₚ² − Dₙ² = 0.3481 − 0.1129 = 0.2352 cm².
λ = 0.2352 / (4 × 10 × 100) = 5.88 × 10⁻⁵ cm = 588 nm.

**Refractive index of a liquid:** When a liquid of refractive index μ fills the gap, the dark-ring condition becomes 2μt = nλ, so (Dₙ₊ₚ² − Dₙ²)_liquid = 4pλR/μ. Dividing the air result by the liquid result:

**μ = (Dₙ₊ₚ² − Dₙ²)_air / (Dₙ₊ₚ² − Dₙ²)_liquid.**

For example, if the 10th dark ring shrinks from 1.40 cm in air to 1.27 cm with a liquid, μ = (1.40/1.27)² = 1.22.

**Conclusion:** Newton's rings give a simple, accurate way to measure wavelength, the refractive index of liquids and the radius of curvature of lenses, and are used in industry to test the flatness of optical surfaces.

### Quiz

Q: Two sources are called coherent when they have
A) the same amplitude only
B) the same frequency and a constant phase difference
C) different frequencies and the same amplitude
D) the same colour but random phase
ANS: B
EXP: Sustained interference needs a fixed phase relation, which requires equal frequency and a constant phase difference.

Q: In Newton's rings seen in reflected light, the diameter of the nth dark ring is proportional to
A) n
B) n²
C) 1/n
D) √n
ANS: D
EXP: Dₙ² = 4nλR, so Dₙ is proportional to √n and the rings get closer outward.

Q: Unpolarised light of intensity I₀ passes through a polariser and then an analyser at 60° to it. The final intensity is
A) I₀/8
B) I₀/4
C) I₀/2
D) 3I₀/8
ANS: A
EXP: The polariser passes I₀/2; Malus' law gives (I₀/2) cos² 60° = (I₀/2)(1/4) = I₀/8.

Q: For Fraunhofer diffraction at a single slit of width a, the first minimum occurs at
A) a sin θ = λ/2
B) a sin θ = 2λ
C) a sin θ = λ
D) a cos θ = λ
ANS: C
EXP: Minima satisfy a sin θ = mλ, so the first minimum (m = 1) is at a sin θ = λ.

Q: A grating has 5000 lines per cm. For light of 589 nm, the highest order spectrum visible is
A) 3
B) 4
C) 2
D) 5
ANS: A
EXP: d/λ = (2 × 10⁻⁶)/(589 × 10⁻⁹) = 3.4, so the highest whole order is 3.

Q: At Brewster's angle, the angle between the reflected and the refracted rays is
A) 45°
B) 60°
C) 180°
D) 90°
ANS: D
EXP: At the polarising angle, tan θ_B = μ, which makes the reflected and refracted rays perpendicular to each other.

## Unit 2: Lasers and Optical Fibres

### Interaction of light with matter

**LASER** stands for Light Amplification by Stimulated Emission of Radiation. Consider two energy levels E₁ (lower) and E₂ (upper) with E₂ − E₁ = hν.

- **Stimulated absorption**: an atom in E₁ absorbs a photon of energy hν and rises to E₂. Rate = B₁₂ ρ(ν) N₁.
- **Spontaneous emission**: an atom in E₂ falls to E₁ on its own, emitting a photon in a random direction and phase. Rate = A₂₁ N₂. Ordinary lamps work this way.
- **Stimulated emission**: an incoming photon of energy hν makes an excited atom fall to E₁, releasing a second photon with the **same frequency, phase, direction and polarisation**. Rate = B₂₁ ρ(ν) N₂. This is the basis of the laser.

A₂₁, B₁₂ and B₂₁ are the **Einstein coefficients**. At thermal equilibrium they satisfy B₁₂ = B₂₁ (for equal degeneracies) and **A₂₁/B₂₁ = 8πhν³/c³**. The ratio of stimulated to spontaneous emission rates is 1/(e^(hν/kT) − 1), which is tiny for visible light at room temperature, so ordinary sources are dominated by spontaneous emission.

### Conditions for laser action

- **Population inversion**: N₂ > N₁. In thermal equilibrium the Boltzmann law gives N₂/N₁ = e^(−(E₂ − E₁)/kT), always less than 1, so inversion must be created by an external energy supply.
- **Pumping**: optical (flash lamp), electrical discharge (gas lasers), current injection (semiconductor lasers) or chemical reaction.
- **Metastable state**: an excited level with a long lifetime (around 10⁻³ s, compared with about 10⁻⁸ s for ordinary levels) where atoms accumulate.
- **Optical resonator**: two parallel mirrors, one fully reflecting and one partly reflecting, bounce photons through the active medium many times, building up the beam and selecting the direction.

**Example:** For the ruby laser line λ = 694.3 nm, find N₂/N₁ at 300 K.

**Solution:** E₂ − E₁ = hc/λ = (6.626 × 10⁻³⁴ × 3.00 × 10⁸)/(694.3 × 10⁻⁹) = 2.86 × 10⁻¹⁹ J = 1.79 eV. kT = 1.381 × 10⁻²³ × 300 = 4.14 × 10⁻²¹ J. (E₂ − E₁)/kT = 69.1, so N₂/N₁ = e^(−69.1) ≈ 1 × 10⁻³⁰. Thermal excitation is hopeless, which is why pumping is essential.

### Types of lasers

| Laser | Active medium | Levels | Pumping | Output |
|---|---|---|---|---|
| Ruby | Cr³⁺ ions (about 0.05%) in Al₂O₃ crystal | Three-level | Xenon flash lamp (optical) | 694.3 nm, pulsed |
| He–Ne | Helium–neon gas mixture (about 10:1) | Four-level | Electrical discharge | 632.8 nm, continuous |
| Semiconductor | Heavily doped GaAs p–n junction | Bands | Forward current (injection) | ≈ 870 nm, continuous or pulsed |

In the **He–Ne laser**, electrons in the discharge excite helium atoms to metastable levels; these transfer energy to neon atoms by resonant collisions because the neon levels lie at almost the same energy. Neon is thus inverted, and lasing gives the familiar red 632.8 nm line. Because the lower laser level empties quickly, a four-level laser runs continuously. In a **semiconductor laser**, electrons and holes recombine at the junction of a direct band gap material, emitting photons of energy close to E_g; the polished or cleaved crystal faces act as mirrors.

**Characteristics:** high monochromaticity, high coherence, high directionality (very small divergence) and high intensity. **Applications:** cutting and welding in industry, LASIK eye surgery, barcode scanners, fibre-optic communication, LiDAR, holography and precise distance measurement.

### Optical fibres

An **optical fibre** guides light by **total internal reflection (TIR)** in a glass or plastic **core** (refractive index n₁) surrounded by a **cladding** (n₂ < n₁) and a protective jacket.

- **Critical angle**: sin θ_c = n₂/n₁.
- **Acceptance angle** θₐ: the largest angle to the fibre axis at which a ray entering from a medium of index n₀ is still guided. n₀ sin θₐ = √(n₁² − n₂²).
- **Numerical aperture**: NA = √(n₁² − n₂²) ≈ n₁√(2Δ), where **Δ = (n₁ − n₂)/n₁** is the relative refractive index difference.
- **V-number**: V = (2πa/λ) × NA, where a is the core radius. The fibre is **single mode** if V < 2.405. A step-index multimode fibre carries about V²/2 modes.

**Types:** step-index single mode, step-index multimode and graded-index multimode (core index falls gradually from the axis, reducing intermodal dispersion).

**Attenuation:** α (dB/km) = (10/L) log₁₀(P_in/P_out). Losses come from absorption by impurities, Rayleigh scattering (∝ 1/λ⁴) and bending. Silica fibres have low-loss windows near 850, 1310 and 1550 nm, with the lowest loss (about 0.2 dB/km) near 1550 nm. **Dispersion** (intermodal, material and waveguide) spreads pulses and limits bandwidth.

**Advantages:** huge bandwidth, low loss, immunity to electromagnetic interference, light weight and security. India's BharatNet project uses optical fibre to connect gram panchayats to broadband; fibres are also used in medical endoscopes and sensors.

**Key points to remember**

- Stimulated emission gives photons identical in frequency, phase, direction and polarisation.
- Laser action needs population inversion, pumping, a metastable state and a resonator.
- Ruby: three-level, pulsed, 694.3 nm; He–Ne: four-level, continuous, 632.8 nm.
- NA = √(n₁² − n₂²); n₀ sin θₐ = NA; single mode when V < 2.405.
- Attenuation in dB/km = (10/L) log₁₀(P_in/P_out).

### Exam questions

#### Q1 (2 marks): Distinguish between spontaneous and stimulated emission.
In spontaneous emission an excited atom falls to a lower level on its own, emitting a photon of random direction, phase and polarisation, so the light is incoherent. In stimulated emission an incoming photon of the right energy triggers the transition, and the emitted photon has the same frequency, phase, direction and polarisation as the incoming one, giving coherent, amplified light.

#### Q2 (2 marks): What is population inversion and why is it needed for laser action?
Population inversion is the condition in which more atoms occupy a higher energy level than a lower one (N₂ > N₁), opposite to the normal Boltzmann distribution. It is needed because only then does stimulated emission outnumber absorption, so that a photon passing through the medium is amplified rather than absorbed.

#### Q3 (5 marks): Explain the construction and working of a ruby laser with an energy level diagram.
**Construction:** The active medium is a ruby rod, which is aluminium oxide (Al₂O₃) with about 0.05% chromium; the Cr³⁺ ions are the active centres. One end of the rod is fully silvered and the other partly silvered, forming the resonator. A helical xenon flash lamp around the rod provides optical pumping, and the rod is cooled.

**Energy levels (described in words):** Cr³⁺ has a ground level E₁, a broad pump band E₃ that absorbs green and blue light from the flash lamp, and a metastable level E₂ lying 1.79 eV above E₁ with a lifetime of a few milliseconds.

**Working:**

1. The flash lamp raises Cr³⁺ ions from E₁ to the band E₃.
2. The ions drop quickly (about 10⁻⁸ s) from E₃ to E₂ without radiation, giving their energy to the crystal lattice.
3. Because E₂ is metastable, ions accumulate there and population inversion between E₂ and E₁ is achieved.
4. A spontaneously emitted photon from E₂ to E₁ stimulates other ions, releasing identical photons of wavelength 694.3 nm (deep red).
5. Reflection between the mirrors builds up the beam, which leaves through the partly silvered end as an intense pulse.

**Limitations:** Being a three-level laser with the lower level as the ground state, more than half the ions must be pumped, so efficiency is low and output is pulsed. It is used in pulsed holography and for drilling and spot welding.

#### Q4 (5 marks): A step-index fibre has core index 1.50 and cladding index 1.47. Find the critical angle, numerical aperture, acceptance angle in air and relative index difference. If the core radius is 25 μm and λ = 1.3 μm, find the V-number and approximate number of modes.
**Critical angle:** sin θ_c = n₂/n₁ = 1.47/1.50 = 0.98, so θ_c = sin⁻¹(0.98) = 78.5°.

**Numerical aperture:** NA = √(n₁² − n₂²) = √(2.2500 − 2.1609) = √0.0891 = 0.2985 ≈ 0.30.

**Acceptance angle (n₀ = 1):** θₐ = sin⁻¹(0.2985) = 17.4°. The full acceptance cone has a half-angle of 17.4°, that is, a total angle of about 34.7°.

**Relative index difference:** Δ = (n₁ − n₂)/n₁ = 0.03/1.50 = 0.02 (2%). Check: n₁√(2Δ) = 1.50 × √0.04 = 0.30, which agrees with the NA above.

**V-number:** V = (2πa/λ) × NA = (2π × 25 × 10⁻⁶ / 1.3 × 10⁻⁶) × 0.2985 = 120.8 × 0.2985 = 36.1.

**Number of modes:** For a step-index fibre, M ≈ V²/2 = 36.1²/2 ≈ 650 modes.

**Comment:** Since V is far above 2.405, this is a multimode fibre. For single-mode operation with the same NA and wavelength, the core radius must be below a = 2.405λ/(2π × NA) = 1.67 μm; practical single-mode fibres instead use a lower NA (about 0.1) with a core diameter near 8–10 μm.

#### Q5 (10 marks): Derive the relation between Einstein's coefficients and explain how it shows the need for population inversion in a laser. Describe the He–Ne laser.
**Introduction:** Einstein (1917) showed that, besides absorption and spontaneous emission, stimulated emission must exist for matter and radiation to reach thermal equilibrium.

**Rates:** For levels E₁ and E₂ with populations N₁ and N₂ in radiation of energy density ρ(ν):

- Absorption rate = B₁₂ ρ N₁
- Spontaneous emission rate = A₂₁ N₂
- Stimulated emission rate = B₂₁ ρ N₂

**Equilibrium:** Upward rate = downward rate: B₁₂ ρ N₁ = A₂₁ N₂ + B₂₁ ρ N₂. Solving,

ρ = A₂₁ / (B₁₂ N₁/N₂ − B₂₁).

By the Boltzmann law, N₁/N₂ = e^(hν/kT). So ρ = (A₂₁/B₂₁) / [(B₁₂/B₂₁) e^(hν/kT) − 1].

**Comparison with Planck's law:** ρ = (8πhν³/c³) × 1/(e^(hν/kT) − 1). Matching the two expressions for all temperatures gives:

- **B₁₂ = B₂₁** (absorption and stimulated emission are equally likely per atom), and
- **A₂₁/B₂₁ = 8πhν³/c³.**

**Significance:**

1. Ratio of stimulated to spontaneous emission = B₂₁ρ/A₂₁ = 1/(e^(hν/kT) − 1). For visible light (hν ≈ 2 eV) at 300 K, hν/kT ≈ 77, so the ratio is about e^(−77): spontaneous emission dominates in ordinary sources.
2. Ratio of stimulated emission to absorption = N₂/N₁ since B₁₂ = B₂₁. Amplification needs N₂ > N₁, that is, **population inversion**.
3. A₂₁/B₂₁ grows as ν³, so lasers at short wavelengths (ultraviolet, X-ray) are much harder to build.

**He–Ne laser:**

- **Construction:** A quartz discharge tube about 50 cm long holds helium and neon at low pressure, roughly 10:1. Electrodes connected to a high-voltage supply produce a discharge. Mirrors at the ends (one partly transmitting) form the resonator; Brewster windows give polarised output.
- **Working:** Electrons in the discharge excite helium atoms to two metastable levels (about 19.8 eV and 20.6 eV). These levels nearly coincide with two excited levels of neon, so in collisions helium transfers its energy to neon atoms, which are raised to these upper levels while helium returns to the ground state. Neon's lower laser levels are nearly empty, so population inversion forms. Transitions between them give the 632.8 nm red line (and infrared lines at 1.15 μm and 3.39 μm, suppressed by mirror choice). The lower levels empty quickly by spontaneous emission, and atoms return to the ground state through collisions with the tube walls.
- **Features:** Four-level scheme, continuous output, a few milliwatts, highly coherent and directional.

**Applications:** alignment in construction, barcode scanners, interferometry and holography.

**Conclusion:** Einstein's relations show that laser action is possible only when population inversion is maintained, and the He–Ne laser achieves this continuously through resonant energy transfer in a four-level system.

### Quiz

Q: The 632.8 nm output of a He–Ne laser comes from transitions in
A) helium atoms
B) hydrogen atoms
C) neon atoms
D) chromium ions
ANS: C
EXP: Helium only transfers energy by collisions; the laser transition occurs between excited levels of neon.

Q: A metastable state is an excited state with
A) a relatively long lifetime, around 10⁻³ s
B) a very short lifetime, around 10⁻¹⁵ s
C) zero energy
D) negative population
ANS: A
EXP: A metastable level lives much longer than ordinary excited levels (about 10⁻⁸ s), allowing atoms to accumulate and create inversion.

Q: Einstein's relation between the coefficients is
A) A₂₁/B₂₁ = 8πhν²/c²
B) A₂₁ = B₂₁
C) B₁₂/B₂₁ = 8πhν³/c³
D) A₂₁/B₂₁ = 8πhν³/c³
ANS: D
EXP: Comparing the equilibrium rate equation with Planck's law gives A₂₁/B₂₁ = 8πhν³/c³ and B₁₂ = B₂₁.

Q: The numerical aperture of a fibre with n₁ = 1.50 and n₂ = 1.47 is about
A) 0.03
B) 0.30
C) 0.98
D) 1.47
ANS: B
EXP: NA = √(1.50² − 1.47²) = √0.0891 = 0.2985 ≈ 0.30.

Q: A step-index fibre supports only one mode when its V-number is
A) greater than 10
B) less than 2.405
C) exactly 5
D) equal to the NA
ANS: B
EXP: Single-mode operation requires V = (2πa/λ) NA < 2.405.

Q: An optical signal loses 5 dB in a fibre. The fraction of input power that remains is about
A) 50%
B) 5%
C) 32%
D) 95%
ANS: C
EXP: P_out/P_in = 10^(−5/10) = 10^(−0.5) = 0.316, about 32%.

## Unit 3: Quantum Mechanics

### Why quantum mechanics

Classical physics failed to explain **black-body radiation**, the **photoelectric effect** and the **Compton effect**. Planck (1900) explained black-body radiation by assuming energy is exchanged in quanta E = hν. Einstein explained the photoelectric effect with photons, and Compton scattering confirmed that photons carry momentum p = h/λ. Light therefore shows both wave and particle behaviour: **wave–particle duality**.

### de Broglie waves

de Broglie (1924) proposed that every moving particle has an associated **matter wave** of wavelength

**λ = h/p = h/(mv)**

In terms of kinetic energy E, λ = h/√(2mE). For an electron accelerated from rest through a potential difference V, E = eV, so

**λ = h/√(2meV) = 1.226/√V nm** (V in volts).

**Example:** Find the de Broglie wavelength of an electron accelerated through 100 V and of a 0.15 kg cricket ball moving at 30 m/s.

**Solution:** Electron: λ = 1.226/√100 = 0.1226 nm, comparable to atomic spacing in crystals, so electron diffraction is observable. Ball: λ = 6.626 × 10⁻³⁴ / (0.15 × 30) = 1.47 × 10⁻³⁴ m, far too small to detect. Wave effects matter only for very light particles.

**Experimental proof:** Davisson and Germer (1927) scattered 54 eV electrons from a nickel crystal and found a diffraction peak at 50°, corresponding to λ ≈ 0.167 nm, matching 1.226/√54 = 0.167 nm.

**Properties of matter waves:** they are not electromagnetic; they are produced by any moving particle, charged or not; λ is smaller for heavier or faster particles. The phase velocity v_p = c²/v exceeds c, but it carries no information; the particle moves with the **group velocity** of the wave packet, which equals v.

### Heisenberg's uncertainty principle

It is impossible to measure simultaneously and exactly both the position and the momentum of a particle:

**Δx · Δp ≥ ħ/2**

Similar relations hold for energy and time: **ΔE · Δt ≥ ħ/2**. The uncertainty is not an instrument defect; it comes from the wave nature of matter. A wave packet localised in a small Δx must be built from a wide range of wavelengths, hence a wide range of momenta.

**Example:** An electron is confined within 0.1 nm. Find the minimum uncertainty in its velocity.

**Solution:** Δp ≥ ħ/(2Δx) = 1.055 × 10⁻³⁴ / (2 × 10⁻¹⁰) = 5.27 × 10⁻²⁵ kg m/s. Δv = Δp/m = 5.27 × 10⁻²⁵ / 9.109 × 10⁻³¹ = 5.79 × 10⁵ m/s. This large spread is why electrons in atoms cannot be pictured as moving in fixed orbits.

### Wave function and Schrödinger equation

The state of a particle is described by a **wave function ψ(x, t)**. By Born's interpretation, **|ψ|² dx** is the probability of finding the particle between x and x + dx. A physically acceptable ψ must be **single-valued, finite and continuous**, with dψ/dx continuous where the potential is finite, and must be **normalised**: ∫|ψ|² dx = 1 over all space.

**Time-dependent Schrödinger equation (1D):**
iħ ∂ψ/∂t = −(ħ²/2m) ∂²ψ/∂x² + V(x)ψ

For a time-independent potential, ψ(x, t) = ψ(x) e^(−iEt/ħ), giving the **time-independent equation**:

**d²ψ/dx² + (2m/ħ²)(E − V)ψ = 0**

The allowed energies E are **eigenvalues** and the corresponding ψ are **eigenfunctions**.

### Particle in a one-dimensional box

A particle of mass m is confined between x = 0 and x = L by infinitely high walls (V = 0 inside, V = ∞ outside). Solving the equation with ψ(0) = ψ(L) = 0 gives:

- Energy: **Eₙ = n²h²/(8mL²)**, n = 1, 2, 3 …
- Wave function: **ψₙ(x) = √(2/L) sin(nπx/L)**

Energy is **quantised** and grows as n². The lowest energy E₁ is not zero: this **zero-point energy** reflects the uncertainty principle.

**Example:** An electron is in a box of width 1 nm. Find the first three energy levels.

**Solution:** E₁ = (6.626 × 10⁻³⁴)² / (8 × 9.109 × 10⁻³¹ × (10⁻⁹)²) = 6.02 × 10⁻²⁰ J = 0.376 eV. E₂ = 4E₁ = 1.50 eV; E₃ = 9E₁ = 3.38 eV.

This model explains why quantum dots of different sizes glow in different colours, as in QLED displays.

**Key points to remember**

- λ = h/p; for electrons, λ = 1.226/√V nm.
- Δx · Δp ≥ ħ/2 and ΔE · Δt ≥ ħ/2.
- |ψ|² is probability density; ψ must be normalised and well-behaved.
- Time-independent equation: d²ψ/dx² + (2m/ħ²)(E − V)ψ = 0.
- Particle in a box: Eₙ = n²h²/(8mL²), ψₙ = √(2/L) sin(nπx/L); zero-point energy E₁ ≠ 0.

### Exam questions

#### Q1 (2 marks): What is the physical significance of the wave function?
The wave function ψ has no direct physical meaning by itself, since it can be complex. Its squared modulus |ψ|² gives the probability density, so |ψ|² dx is the probability of finding the particle between x and x + dx. Because the particle must be somewhere, ψ is normalised so that the total probability over all space is 1.

#### Q2 (2 marks): What is zero-point energy? Why can a particle in a box not have zero energy?
Zero-point energy is the lowest possible energy of a confined quantum system, E₁ = h²/(8mL²) for a particle in a box. Zero energy would mean zero momentum exactly known while the position is known to lie within L, which violates the uncertainty principle; also n = 0 gives ψ = 0 everywhere, meaning no particle at all.

#### Q3 (5 marks): Derive the expression for the de Broglie wavelength of an electron accelerated through a potential difference V. Calculate it for V = 150 V.
**de Broglie hypothesis:** A particle of momentum p has a wavelength λ = h/p.

**Derivation:** An electron (charge e, mass m) starting from rest and accelerated through V gains kinetic energy

eV = ½mv² = p²/(2m), so p = √(2meV).

Therefore **λ = h/√(2meV)**.

**Numerical form:** Substituting h = 6.626 × 10⁻³⁴ J s, m = 9.109 × 10⁻³¹ kg and e = 1.602 × 10⁻¹⁹ C:

√(2me) = √(2 × 9.109 × 10⁻³¹ × 1.602 × 10⁻¹⁹) = √(2.919 × 10⁻⁴⁹) = 5.403 × 10⁻²⁵.

λ = (6.626 × 10⁻³⁴ / 5.403 × 10⁻²⁵) / √V = 1.226 × 10⁻⁹/√V m, that is, **λ = 1.226/√V nm**.

**For V = 150 V:** λ = 1.226/√150 = 1.226/12.25 = 0.100 nm = 1.00 Å.

**Comment:** This wavelength is of the order of interatomic spacing (about 0.1–0.3 nm), so electrons accelerated through a few hundred volts are diffracted by crystals, as in the Davisson–Germer experiment. In an electron microscope, electrons accelerated through tens of kilovolts have wavelengths of about 10 picometres or less (12.3 pm at 10 kV), giving far better resolution than visible light. (At very high voltages, a relativistic correction is needed.)

#### Q4 (5 marks): State Heisenberg's uncertainty principle and illustrate it with diffraction of electrons at a single slit.
**Statement:** The product of the uncertainties in simultaneously measured position and momentum of a particle can never be less than ħ/2: Δx · Δp ≥ ħ/2. Similar relations hold for other conjugate pairs, such as energy and time.

**Illustration by single-slit diffraction:**

- A beam of electrons, each of momentum p, moves along the y-direction towards a slit of width Δx.
- An electron passing through the slit has its x-position known to within Δx, the slit width.
- Because of its wave nature, the electron is diffracted. Most electrons fall within the central maximum, whose first minimum is at angle θ given by Δx sin θ = λ.
- After the slit, an electron may travel anywhere within ±θ, so its x-momentum is uncertain by about Δpₓ ≈ p sin θ.
- Using sin θ = λ/Δx and λ = h/p: Δpₓ ≈ p × λ/Δx = h/Δx, so **Δx · Δpₓ ≈ h**.

This rough estimate agrees with the principle (h > ħ/2). Making the slit narrower improves knowledge of position but widens the diffraction pattern, increasing momentum uncertainty.

**Consequence:** Electrons in an atom cannot follow sharp classical orbits; spectral lines have a natural width because excited states have finite lifetimes (ΔE ≈ ħ/Δt).

#### Q5 (10 marks): Solve the time-independent Schrödinger equation for a particle in a one-dimensional infinite potential well. Obtain the normalised wave functions and energy eigenvalues, and discuss the results. Find the wavelength of the photon emitted when an electron in a 1 nm box drops from n = 2 to n = 1.
**Introduction:** The particle in a box is the simplest quantum system showing energy quantisation, and it models electrons in quantum dots, nanowires and conjugated molecules.

**Potential:** V(x) = 0 for 0 < x < L; V = ∞ for x ≤ 0 and x ≥ L. The particle cannot exist where V is infinite, so ψ = 0 outside the box.

**Equation inside the box:** d²ψ/dx² + (2mE/ħ²)ψ = 0. Let k² = 2mE/ħ². Then d²ψ/dx² + k²ψ = 0.

**General solution:** ψ(x) = A sin kx + B cos kx.

**Boundary conditions:** Since ψ must be continuous, ψ(0) = 0 and ψ(L) = 0.

- ψ(0) = 0 gives B = 0, so ψ = A sin kx.
- ψ(L) = 0 gives A sin kL = 0. A cannot be zero (that means no particle), so kL = nπ, i.e. **k = nπ/L**, n = 1, 2, 3 … (n = 0 gives ψ = 0 everywhere and negative n repeats the same states).

**Energy eigenvalues:** From k² = 2mE/ħ²:

E = ħ²k²/(2m) = ħ²n²π²/(2mL²). Using ħ = h/2π, **Eₙ = n²h²/(8mL²)**.

**Normalisation:** ∫₀ᴸ A² sin²(nπx/L) dx = 1. Since the integral of sin² over the box is L/2, A² L/2 = 1, so A = √(2/L). Thus **ψₙ(x) = √(2/L) sin(nπx/L)**.

**Discussion:**

| n | Energy | Nodes inside box | Most probable position |
|---|---|---|---|
| 1 | E₁ | 0 | x = L/2 |
| 2 | 4E₁ | 1 (at L/2) | x = L/4 and 3L/4 |
| 3 | 9E₁ | 2 | x = L/6, L/2, 5L/6 |

1. Energy is quantised, unlike a classical particle which can have any energy.
2. The lowest energy E₁ is not zero (zero-point energy).
3. The spacing Eₙ₊₁ − Eₙ = (2n + 1)E₁ grows with n, and all energies fall as 1/L²: a smaller box gives larger spacing. For large L or heavy particles, the levels merge into a continuum (correspondence principle).
4. The probability density |ψₙ|² is not uniform; for n = 2 the particle is never found at the centre, unlike the classical uniform probability.

**Numerical:** For an electron with L = 1 nm:
E₁ = (6.626 × 10⁻³⁴)² / (8 × 9.109 × 10⁻³¹ × 10⁻¹⁸) = 4.390 × 10⁻⁶⁷ / 7.287 × 10⁻⁴⁸ = 6.02 × 10⁻²⁰ J = 0.376 eV.
E₂ = 4E₁ = 1.504 eV. ΔE = E₂ − E₁ = 3E₁ = 1.128 eV = 1.807 × 10⁻¹⁹ J.
λ = hc/ΔE = (6.626 × 10⁻³⁴ × 3.00 × 10⁸) / 1.807 × 10⁻¹⁹ = 1.10 × 10⁻⁶ m = 1.10 μm (near infrared).

**Conclusion:** Confinement alone forces discrete energy levels, and the emitted photon's wavelength depends on the box size; this is the principle of size-tuned quantum dots.

### Quiz

Q: The de Broglie wavelength of an electron accelerated through 100 V is about
A) 0.123 nm
B) 1.23 nm
C) 12.3 nm
D) 0.0123 nm
ANS: A
EXP: λ = 1.226/√V nm = 1.226/10 = 0.1226 nm.

Q: The Davisson–Germer experiment confirmed
A) the photoelectric effect
B) the quantisation of charge
C) the wave nature of electrons
D) the existence of the neutron
ANS: C
EXP: Diffraction of electrons by a nickel crystal showed that electrons behave as waves with λ = h/p.

Q: In the particle-in-a-box model, if the box width is doubled, the ground-state energy becomes
A) twice as large
B) one quarter as large
C) half as large
D) four times as large
ANS: B
EXP: Eₙ = n²h²/(8mL²) varies as 1/L², so doubling L reduces E₁ to one quarter.

Q: Which condition is NOT required for an acceptable wave function?
A) It must be single-valued
B) It must be finite
C) It must be continuous
D) It must be real and positive everywhere
ANS: D
EXP: A wave function may be complex and may take negative values; only |ψ|² must be a valid probability density.

Q: For a particle in a box in the state n = 2, the probability of finding it exactly at the centre of the box is
A) maximum
B) one half
C) zero
D) one
ANS: C
EXP: ψ₂ = √(2/L) sin(2πx/L) has a node at x = L/2, so |ψ|² is zero there.

Q: The ratio E₃ : E₂ : E₁ for a particle in a box is
A) 9 : 4 : 1
B) 3 : 2 : 1
C) 1 : 4 : 9
D) 27 : 8 : 1
ANS: A
EXP: Energy is proportional to n², so E₃ : E₂ : E₁ = 9 : 4 : 1.

## Unit 4: Solid State and Semiconductor Physics

### Band theory of solids

In an isolated atom, electrons occupy sharp energy levels. When N atoms come together to form a crystal, the electron wave functions overlap and each level splits into N closely spaced levels. Since N is huge (about 10²⁸ per m³), these levels form practically continuous **energy bands**, separated by **forbidden gaps** where no electron states exist. Electrons moving in the periodic potential of the lattice are described by Bloch waves, and the gaps appear at energies where the electron waves undergo Bragg reflection from the lattice planes.

- **Valence band**: the highest band that is completely filled at 0 K.
- **Conduction band**: the next higher band, empty at 0 K in semiconductors and insulators.
- **Band gap E_g**: the energy gap between the top of the valence band (E_v) and the bottom of the conduction band (E_c).

| Material type | Band gap | Example |
|---|---|---|
| Conductor | Bands overlap or partly filled band | Copper, aluminium |
| Semiconductor | Small, typically below about 3.5 eV | Si 1.12 eV, Ge 0.66 eV, GaAs 1.42 eV |
| Insulator | Large, above about 4–5 eV | Diamond about 5.5 eV |

### Fermi–Dirac distribution

Electrons obey the **Fermi–Dirac distribution**. The probability that a state of energy E is occupied at temperature T is

**f(E) = 1 / [1 + e^((E − E_F)/kT)]**

where E_F is the **Fermi level**. At T = 0 K, all states below E_F are filled and all above are empty. At any temperature, f(E_F) = ½. At room temperature kT ≈ 0.0259 eV.

**Example:** Find the probability of occupation of a level 1 kT above the Fermi level.

**Solution:** f = 1/(1 + e¹) = 1/3.718 = 0.269. A level 1 kT below E_F has f = 1/(1 + e⁻¹) = 0.731.

### Intrinsic semiconductors

A pure semiconductor is **intrinsic**. At 0 K it is an insulator. As temperature rises, some electrons cross the gap to the conduction band, leaving **holes** in the valence band. Electron and hole concentrations are equal: **n = p = nᵢ**, where

nᵢ = 2 (2πkT/h²)^(3/2) (mₑ* m_h*)^(3/4) e^(−E_g/2kT).

nᵢ rises steeply with temperature and falls with band gap. The Fermi level lies at E_F = (E_c + E_v)/2 + (3kT/4) ln(m_h*/mₑ*), very close to the middle of the gap. For silicon at 300 K, nᵢ ≈ 1.5 × 10¹⁶ m⁻³ (the value used in most textbooks; recent measurements give about 1.0 × 10¹⁶ m⁻³).

**Conductivity:** σ = e(nμₑ + pμ_h); for an intrinsic semiconductor, σᵢ = nᵢ e (μₑ + μ_h).

**Example:** Find the intrinsic conductivity of silicon at 300 K, taking nᵢ = 1.5 × 10¹⁶ m⁻³, μₑ = 0.135 m²/V s and μ_h = 0.048 m²/V s.

**Solution:** σᵢ = 1.5 × 10¹⁶ × 1.602 × 10⁻¹⁹ × (0.135 + 0.048) = 2.403 × 10⁻³ × 0.183 = 4.40 × 10⁻⁴ S/m.

### Extrinsic semiconductors

Adding a tiny, controlled amount of impurity (**doping**) gives an **extrinsic** semiconductor.

- **n-type**: doped with pentavalent atoms (P, As, Sb). Four electrons form covalent bonds; the fifth is loosely bound, and its **donor level** lies just below E_c (about 0.01–0.05 eV). Electrons are majority carriers and holes are minority carriers. E_F moves towards E_c.
- **p-type**: doped with trivalent atoms (B, Al, Ga, In). A missing bond creates a hole; the **acceptor level** lies just above E_v. Holes are majority carriers. E_F moves towards E_v.

At high temperature, intrinsic carriers outnumber dopant carriers and E_F moves back towards the middle of the gap. In all cases the **law of mass action** holds: **np = nᵢ²**.

**Example:** Silicon is doped with 10²² donors per m³. Find n, p and σ (μₑ = 0.135 m²/V s, nᵢ = 1.5 × 10¹⁶ m⁻³).

**Solution:** n ≈ N_D = 10²² m⁻³. p = nᵢ²/n = (2.25 × 10³²)/10²² = 2.25 × 10¹⁰ m⁻³. σ ≈ neμₑ = 10²² × 1.602 × 10⁻¹⁹ × 0.135 = 216 S/m, about half a million times the intrinsic value.

### Hall effect

When a current-carrying conductor or semiconductor is placed in a magnetic field perpendicular to the current, a voltage (**Hall voltage**, V_H) develops across the sample, perpendicular to both the current and the field. The magnetic Lorentz force pushes carriers to one side until the resulting Hall field balances it. For a sample of thickness t (along B):

- Hall coefficient: **R_H = 1/(ne)** for holes, **−1/(ne)** for electrons
- **V_H = BI/(net)**, so n = BI/(eV_H t)
- Mobility: **μ = σ |R_H|**

The sign of V_H shows whether the sample is n-type or p-type. **Hall sensors** are used in current sensors, wheel-speed sensors in vehicles, brushless DC motors in ceiling fans and electric scooters, and to measure magnetic fields.

**Key points to remember**

- Band gap decides conductor, semiconductor or insulator.
- f(E) = 1/[1 + e^((E − E_F)/kT)]; f(E_F) = ½ at any temperature.
- Intrinsic: n = p = nᵢ, E_F near mid-gap; σᵢ = nᵢe(μₑ + μ_h).
- n-type: donors, E_F near E_c; p-type: acceptors, E_F near E_v; np = nᵢ².
- Hall effect: R_H = 1/(ne), V_H = BI/(net), μ = σ|R_H|.

### Exam questions

#### Q1 (2 marks): State the law of mass action for semiconductors.
The law of mass action states that, in thermal equilibrium, the product of electron and hole concentrations in a semiconductor is constant at a given temperature and equals the square of the intrinsic carrier concentration: np = nᵢ². It holds for both intrinsic and doped semiconductors, so increasing the majority carriers by doping reduces the minority carriers.

#### Q2 (2 marks): What is the Fermi level? Where does it lie in an intrinsic semiconductor?
The Fermi level is the energy level at which the probability of occupation by an electron is exactly one half at any temperature above 0 K; at 0 K it separates filled states from empty ones. In an intrinsic semiconductor it lies at or very near the middle of the forbidden gap, shifted slightly by the difference in effective masses of holes and electrons.

#### Q3 (5 marks): Explain the classification of solids into conductors, semiconductors and insulators on the basis of band theory.
**Formation of bands:** When atoms form a crystal, each atomic level splits into as many closely spaced levels as there are atoms, forming bands separated by forbidden gaps. Conduction requires electrons to move into empty states with slightly higher energy under an applied field.

**Conductors:** In metals, either the valence band is only partly filled (sodium) or the valence and conduction bands overlap (magnesium, zinc). Plenty of empty states are available just above the filled ones, so even a small field moves electrons freely. Resistivity is low (about 10⁻⁸ Ω m) and increases with temperature because lattice vibrations scatter electrons more.

**Semiconductors:** The valence band is full and the conduction band empty at 0 K, separated by a small gap (Si 1.12 eV, Ge 0.66 eV). At room temperature, thermal energy lifts some electrons across the gap, creating electron–hole pairs. Conductivity is moderate and increases with temperature (negative temperature coefficient of resistance), and can be greatly increased by doping.

**Insulators:** The gap is large (diamond about 5.5 eV). Thermal energy at room temperature (kT ≈ 0.026 eV) cannot lift electrons across, so practically no free carriers exist and resistivity is very high (above 10¹⁰ Ω m).

**Summary (described as a diagram):** three sketches of energy bands: overlapping bands for a conductor, a narrow gap between filled and empty bands for a semiconductor, and a wide gap for an insulator.

#### Q4 (5 marks): A semiconductor sample 1 mm thick carries a current of 10 mA in a magnetic field of 0.5 T applied along its thickness. The Hall voltage is 5 mV. Find the Hall coefficient and carrier concentration. If the conductivity is 10 S/m, find the carrier mobility.
**Given:** t = 1 mm = 1 × 10⁻³ m, I = 10 mA = 1 × 10⁻² A, B = 0.5 T, V_H = 5 mV = 5 × 10⁻³ V, σ = 10 S/m.

**Hall coefficient:** From V_H = R_H BI/t,
R_H = V_H t/(BI) = (5 × 10⁻³ × 1 × 10⁻³)/(0.5 × 1 × 10⁻²) = 5 × 10⁻⁶ / 5 × 10⁻³ = **1.0 × 10⁻³ m³/C** (magnitude).

**Carrier concentration:** n = 1/(R_H e) = 1/(1.0 × 10⁻³ × 1.602 × 10⁻¹⁹) = **6.24 × 10²¹ m⁻³**.

**Mobility:** μ = σ R_H = 10 × 1.0 × 10⁻³ = **1.0 × 10⁻² m²/V s** (100 cm²/V s).

**Type of carrier:** The sign of the Hall voltage (which face becomes positive) tells the carrier type. If the face towards which the Lorentz force pushes carriers becomes negative, the carriers are electrons (n-type) and R_H is negative; if it becomes positive, the sample is p-type.

**Comment:** Compare a copper strip 0.1 mm thick carrying 10 A in 1.5 T: with n = 8.5 × 10²⁸ m⁻³, V_H = BI/(net) = 15/(8.5 × 10²⁸ × 1.602 × 10⁻¹⁹ × 10⁻⁴) ≈ 11 μV. Hall voltages are far larger in semiconductors because n is much smaller, which is why Hall sensors use semiconductors.

#### Q5 (10 marks): What is the Hall effect? Derive expressions for the Hall coefficient and Hall voltage. Explain how the Hall effect is used to find the type, concentration and mobility of charge carriers, and list its applications.
**Introduction:** The Hall effect, discovered by E. H. Hall in 1879, is the development of a transverse voltage across a current-carrying conductor or semiconductor placed in a magnetic field perpendicular to the current.

**Arrangement:** Take a rectangular slab with length along x, width w along y and thickness t along z. Current I flows along x and the magnetic field B is applied along z. The Hall voltage appears across the faces perpendicular to y.

**Derivation:**

1. Let the carriers have charge q, concentration n and drift velocity v along x. Current density J = I/(wt) = nqv.
2. The magnetic Lorentz force F = q(v × B) acts along the y-direction and pushes carriers to one face, which becomes charged; the opposite face acquires the opposite charge.
3. These charges set up a Hall field E_H along y. Charges keep piling up until the electric force balances the magnetic force: qE_H = qvB, so E_H = vB.
4. Substituting v = J/(nq): E_H = JB/(nq).
5. The **Hall coefficient** is defined as R_H = E_H/(JB) = **1/(nq)**. For holes (q = +e), R_H = +1/(ne); for electrons (q = −e), R_H = −1/(ne).
6. **Hall voltage:** V_H = E_H w = (JB/nq) w = (I/(wt)) (B/nq) w = **BI/(nqt)** = R_H BI/t.

**Determination of carrier properties:**

| Quantity | How found |
|---|---|
| Type of carrier | Sign of V_H (or R_H): negative for n-type, positive for p-type |
| Carrier concentration | n = 1/(|R_H| e) = BI/(e V_H t) |
| Mobility | μ = σ|R_H|, with σ measured separately (since σ = neμ) |

**Worked numerical:** t = 1 mm, I = 10 mA, B = 0.5 T, V_H = 5 mV, σ = 10 S/m.
R_H = V_H t/(BI) = (5 × 10⁻³ × 10⁻³)/(0.5 × 10⁻²) = 1.0 × 10⁻³ m³/C.
n = 1/(R_H e) = 1/(1.0 × 10⁻³ × 1.602 × 10⁻¹⁹) = 6.24 × 10²¹ m⁻³.
μ = σR_H = 10 × 10⁻³ = 1.0 × 10⁻² m²/V s.

**Note:** For semiconductors with both electrons and holes, R_H depends on both concentrations and mobilities, and the simple formula holds only when one carrier type dominates. Scattering effects also introduce a small correction factor (often taken as 3π/8 for lattice scattering), which first-year treatments usually set to 1.

**Applications:**

- Determining whether a semiconductor is n-type or p-type, and its carrier concentration and mobility.
- **Hall probes** (gaussmeters) to measure magnetic fields.
- Contactless **current sensors** in inverters, battery management systems of electric vehicles and solar installations.
- **Position and speed sensing**: wheel-speed and crankshaft sensors in vehicles, rotor position sensing in brushless DC motors used in energy-efficient fans.
- Proximity switches and lid-closure detection in phones and laptops.

**Conclusion:** The Hall effect is a simple measurement that reveals the sign, number and mobility of charge carriers and underlies a wide range of rugged, contactless sensors.

### Quiz

Q: The probability of occupation of the Fermi level at any temperature above 0 K is
A) 0
B) 1
C) 0.269
D) 0.5
ANS: D
EXP: f(E_F) = 1/(1 + e⁰) = 1/2 at all temperatures.

Q: Which of the following is a donor impurity for silicon?
A) Boron
B) Phosphorus
C) Gallium
D) Indium
ANS: B
EXP: Phosphorus is pentavalent and gives one extra electron, making silicon n-type; the others are trivalent acceptors.

Q: In a semiconductor, nᵢ = 1.5 × 10¹⁶ m⁻³ and n = 10²² m⁻³. The hole concentration is
A) 1.5 × 10⁶ m⁻³
B) 10²² m⁻³
C) 2.25 × 10¹⁰ m⁻³
D) 1.5 × 10¹⁶ m⁻³
ANS: C
EXP: p = nᵢ²/n = 2.25 × 10³² / 10²² = 2.25 × 10¹⁰ m⁻³.

Q: The Hall coefficient of a sample is negative. The majority carriers are
A) electrons
B) holes
C) protons
D) positive ions
ANS: A
EXP: R_H = −1/(ne) for electrons, so a negative Hall coefficient shows an n-type sample.

Q: The band gap of silicon at room temperature is about
A) 0.66 eV
B) 5.5 eV
C) 3.4 eV
D) 1.12 eV
ANS: D
EXP: Silicon's band gap is about 1.12 eV at 300 K; 0.66 eV is germanium and 5.5 eV is diamond.

Q: The mobility of carriers can be found from Hall measurements using
A) μ = R_H/σ
B) μ = σ|R_H|
C) μ = σ/R_H
D) μ = ne/σ
ANS: B
EXP: Since σ = neμ and |R_H| = 1/(ne), multiplying gives μ = σ|R_H|.

## Unit 5: Electromagnetic Theory

### Vector calculus tools

Electromagnetic theory uses the operator **∇ (del)** = î ∂/∂x + ĵ ∂/∂y + k̂ ∂/∂z.

- **Gradient** of a scalar φ: ∇φ, a vector pointing in the direction of fastest increase. For example, E = −∇V.
- **Divergence** of a vector A: ∇·A, the net outward flux per unit volume, a measure of a "source".
- **Curl** of a vector A: ∇×A, the circulation per unit area, a measure of "rotation".

Two theorems link the integral and differential forms:

- **Gauss's divergence theorem**: ∮ A·dS = ∫ (∇·A) dV
- **Stokes' theorem**: ∮ A·dl = ∫ (∇×A)·dS

Useful identities: ∇·(∇×A) = 0 and ∇×(∇×A) = ∇(∇·A) − ∇²A.

### Fields in matter

- **D = εE = ε₀εᵣE** (electric displacement), **B = μH = μ₀μᵣH**, and **J = σE** (Ohm's law).
- ε₀ = 8.854 × 10⁻¹² F/m; μ₀ = 1.257 × 10⁻⁶ H/m (approximately 4π × 10⁻⁷ H/m).

### Maxwell's equations

| Law | Differential form | Integral form | Meaning in words |
|---|---|---|---|
| Gauss (electric) | ∇·D = ρ | ∮ D·dS = Q_enc | Electric flux out of a closed surface equals the free charge enclosed |
| Gauss (magnetic) | ∇·B = 0 | ∮ B·dS = 0 | No magnetic monopoles; magnetic field lines are closed loops |
| Faraday | ∇×E = −∂B/∂t | ∮ E·dl = −dΦ_B/dt | A changing magnetic flux induces an electric field (emf) |
| Ampère–Maxwell | ∇×H = J + ∂D/∂t | ∮ H·dl = I + d/dt ∫ D·dS | Conduction current and changing electric flux both produce a magnetic field |

The minus sign in Faraday's law expresses **Lenz's law**: the induced emf opposes the change producing it.

### Displacement current

Ampère's original law ∇×H = J fails for changing fields. Taking the divergence of both sides gives ∇·J = 0, because the divergence of a curl is always zero. But the **continuity equation** (charge conservation) says ∇·J = −∂ρ/∂t, which is not zero when charge builds up, as on a charging capacitor plate. Maxwell fixed this by adding the **displacement current density J_d = ∂D/∂t**. Using ∇·D = ρ, ∇·(J + ∂D/∂t) = ∇·J + ∂ρ/∂t = 0, so charge conservation is satisfied.

Between the plates of a charging capacitor no charge flows, yet a magnetic field exists around the gap. The displacement current there, I_d = ε₀A dE/dt = C dV/dt, equals the conduction current in the wires.

**Example:** A 2 μF capacitor is being charged at 1000 V/s. Find the displacement current between the plates.

**Solution:** I_d = C dV/dt = 2 × 10⁻⁶ × 1000 = 2 × 10⁻³ A = 2 mA, equal to the charging current in the leads.

### Electromagnetic waves

In free space (ρ = 0, J = 0), Maxwell's equations give the wave equations

**∇²E = μ₀ε₀ ∂²E/∂t²** and **∇²B = μ₀ε₀ ∂²B/∂t²**

So electromagnetic disturbances travel as waves with speed **c = 1/√(μ₀ε₀) = 3.00 × 10⁸ m/s**, which equals the measured speed of light. This showed that light is an electromagnetic wave. Properties:

- E and B are perpendicular to each other and to the direction of propagation (transverse waves).
- E₀/B₀ = c, and E and B oscillate in phase.
- **Intrinsic impedance of free space**: Z₀ = E/H = √(μ₀/ε₀) ≈ 377 Ω.
- In a medium, v = 1/√(με) = c/√(μᵣεᵣ), and the refractive index is n = √(μᵣεᵣ). For glass with εᵣ = 2.25 at optical frequencies (μᵣ = 1), v = 3.00 × 10⁸/1.5 = 2.0 × 10⁸ m/s.

### Poynting vector

The rate of energy flow per unit area in an electromagnetic wave is the **Poynting vector S = E × H** (unit W/m²). For a plane wave, the time-averaged intensity is **I = E₀²/(2Z₀) = ½cε₀E₀²**. Energy is shared equally between the electric and magnetic fields.

**Example:** Sunlight at the Earth's surface has intensity about 1000 W/m². Find the peak electric and magnetic fields.

**Solution:** E₀ = √(2Z₀I) = √(2 × 376.7 × 1000) = √(7.534 × 10⁵) = 868 V/m. B₀ = E₀/c = 868/(3.00 × 10⁸) = 2.89 × 10⁻⁶ T.

Applications include radio and TV broadcasting, mobile networks (4G and 5G), Wi-Fi, radar, microwave ovens and satellite links such as those operated by ISRO.

**Key points to remember**

- ∇·D = ρ, ∇·B = 0, ∇×E = −∂B/∂t, ∇×H = J + ∂D/∂t.
- Displacement current density ∂D/∂t makes Ampère's law consistent with charge conservation.
- In free space, c = 1/√(μ₀ε₀) = 3 × 10⁸ m/s; in a medium, v = c/√(μᵣεᵣ).
- EM waves are transverse; E₀/B₀ = c; Z₀ ≈ 377 Ω.
- Poynting vector S = E × H; average intensity I = E₀²/(2Z₀).

### Exam questions

#### Q1 (2 marks): State Gauss's law in electrostatics and find the electric flux through a closed surface enclosing a charge of 1 μC in vacuum.
Gauss's law states that the total electric flux through any closed surface equals the net charge enclosed divided by ε₀ (∮ E·dS = Q/ε₀, or ∮ D·dS = Q). For Q = 1 μC, flux = 1 × 10⁻⁶ / 8.854 × 10⁻¹² = 1.13 × 10⁵ N m²/C, independent of the shape and size of the surface.

#### Q2 (2 marks): What is the physical meaning of ∇·B = 0?
The equation ∇·B = 0 means that the net magnetic flux out of any closed surface is zero, so magnetic field lines have no beginning or end and always form closed loops. In other words, isolated magnetic poles (magnetic monopoles) do not exist; cutting a bar magnet always gives two smaller magnets, each with a north and a south pole.

#### Q3 (5 marks): Explain the concept of displacement current. Show how it modifies Ampère's circuital law.
**Problem with Ampère's law:** Ampère's law in differential form is ∇×H = J. Taking divergence of both sides: ∇·(∇×H) = ∇·J. The left side is always zero, so ∇·J = 0. This holds only for steady currents. For time-varying fields, the continuity equation ∇·J + ∂ρ/∂t = 0 gives ∇·J = −∂ρ/∂t ≠ 0. So Ampère's law contradicts charge conservation.

**Maxwell's correction:** Maxwell added a term J_d to the right side: ∇×H = J + J_d. Taking divergence: 0 = ∇·J + ∇·J_d, so ∇·J_d = ∂ρ/∂t. Using Gauss's law, ρ = ∇·D, so ∇·J_d = ∇·(∂D/∂t). Hence **J_d = ∂D/∂t**, the displacement current density.

**Modified law:** **∇×H = J + ∂D/∂t**, or in integral form ∮ H·dl = I + d/dt ∫ D·dS.

**Capacitor example:** While a capacitor charges, current I flows in the wires but no charge crosses the gap. Taking an Amperian loop around the wire, two surfaces bounded by it can be chosen: one cut by the wire (conduction current I) and one passing between the plates (no conduction current). Without displacement current the two would give different answers. Between the plates, D = σ_s = q/A, so I_d = A dD/dt = dq/dt = I, and both surfaces agree.

**Significance:** The displacement current means a changing electric field produces a magnetic field, just as a changing magnetic field produces an electric field. This symmetry is what allows electromagnetic waves to propagate through empty space.

#### Q4 (5 marks): A plane electromagnetic wave in free space has an average intensity of 1000 W/m². Calculate the peak electric field, the peak magnetic field and the intrinsic impedance of free space.
**Intrinsic impedance:** Z₀ = √(μ₀/ε₀) = √(1.257 × 10⁻⁶ / 8.854 × 10⁻¹²) = √(1.419 × 10⁵) = 376.7 Ω ≈ 377 Ω.

**Relation between intensity and field:** For a plane wave, the time-averaged Poynting vector is I = E₀H₀/2 = E₀²/(2Z₀).

**Peak electric field:** E₀ = √(2Z₀I) = √(2 × 376.7 × 1000) = √(7.534 × 10⁵) = 868 V/m.

**Peak magnetic field:** B₀ = E₀/c = 868/(3.00 × 10⁸) = 2.89 × 10⁻⁶ T. Equivalently, H₀ = E₀/Z₀ = 868/376.7 = 2.30 A/m, and B₀ = μ₀H₀ = 1.257 × 10⁻⁶ × 2.30 = 2.89 × 10⁻⁶ T.

**Check with speed of light:** c = 1/√(μ₀ε₀) = 1/√(1.257 × 10⁻⁶ × 8.854 × 10⁻¹²) = 1/√(1.113 × 10⁻¹⁷) = 3.00 × 10⁸ m/s, consistent with the value used.

**Interpretation:** The peak electric field of bright sunlight is under 1 kV/m and its magnetic field is about 3 μT, roughly a tenth of the Earth's magnetic field (about 25–65 μT depending on location). The rms values are E₀/√2 = 614 V/m and B₀/√2 = 2.05 μT. The wave carries equal average energy in its electric and magnetic fields.

#### Q5 (10 marks): Starting from Maxwell's equations, derive the electromagnetic wave equation in free space. Show that electromagnetic waves travel with the speed of light and are transverse in nature.
**Introduction:** Maxwell's equations predict that changing electric and magnetic fields sustain each other and travel through space as waves. Deriving the wave equation shows this and gives the speed of the waves.

**Maxwell's equations in free space** (no charge ρ = 0, no current J = 0, D = ε₀E, B = μ₀H):

1. ∇·E = 0
2. ∇·B = 0
3. ∇×E = −∂B/∂t
4. ∇×B = μ₀ε₀ ∂E/∂t

**Wave equation for E:** Take the curl of equation (3):

∇×(∇×E) = −∂/∂t (∇×B).

Left side, by the vector identity: ∇×(∇×E) = ∇(∇·E) − ∇²E = −∇²E, since ∇·E = 0 from equation (1).

Right side, using equation (4): −∂/∂t (μ₀ε₀ ∂E/∂t) = −μ₀ε₀ ∂²E/∂t².

Equating: **∇²E = μ₀ε₀ ∂²E/∂t²**.

**Wave equation for B:** Taking the curl of equation (4) and using equations (2) and (3) in the same way gives **∇²B = μ₀ε₀ ∂²B/∂t²**.

**Speed of the wave:** The standard wave equation is ∇²ψ = (1/v²) ∂²ψ/∂t². Comparing, 1/v² = μ₀ε₀, so

v = 1/√(μ₀ε₀) = 1/√(1.257 × 10⁻⁶ × 8.854 × 10⁻¹²) = 1/√(1.113 × 10⁻¹⁷) = 1/(3.336 × 10⁻⁹) = **3.00 × 10⁸ m/s**.

This equals the measured speed of light, which led Maxwell to conclude that light is an electromagnetic wave. In a medium, v = 1/√(με) = c/√(μᵣεᵣ).

**Transverse nature:** Take a plane wave travelling along x: E = E₀ sin(kx − ωt), where E₀ is a constant vector. From ∇·E = 0, ∂Eₓ/∂x = 0, so Eₓ cannot vary with x and there is no oscillating component of E along the direction of travel. The same argument with ∇·B = 0 shows B has no component along x. Hence both fields are perpendicular to the direction of propagation.

**Relation between E and B:** Let E = E₀ sin(kx − ωt) ĵ. From equation (3), ∂B_z/∂t = −∂E_y/∂x = −kE₀ cos(kx − ωt). Integrating, B_z = (k/ω)E₀ sin(kx − ωt). So B is along z, perpendicular to E, in phase with it, and **E₀/B₀ = ω/k = c**. E, B and the direction of travel form a right-handed set, with E × B along the direction of propagation.

**Numerical check:** For E₀ = 868 V/m (sunlight), B₀ = 868/(3.00 × 10⁸) = 2.89 μT. The intrinsic impedance E₀/H₀ = √(μ₀/ε₀) = 376.7 Ω.

**Conclusion:** Maxwell's equations, with the displacement current term, predict transverse electromagnetic waves in which E and B are mutually perpendicular, in phase and in the fixed ratio c, travelling at 3.00 × 10⁸ m/s in vacuum. Hertz confirmed these waves experimentally in 1887, opening the way to radio, radar and modern wireless communication.

### Quiz

Q: The Maxwell equation that expresses Faraday's law of induction is
A) ∇·D = ρ
B) ∇×E = −∂B/∂t
C) ∇·B = 0
D) ∇×H = J + ∂D/∂t
ANS: B
EXP: Faraday's law states that a changing magnetic field induces a circulating electric field, written ∇×E = −∂B/∂t.

Q: The displacement current density is given by
A) ∂D/∂t
B) σE
C) ∇·D
D) ∂B/∂t
ANS: A
EXP: Maxwell's added term is J_d = ∂D/∂t, the rate of change of electric displacement.

Q: The speed of electromagnetic waves in a non-magnetic medium of relative permittivity 2.25 is
A) 3.0 × 10⁸ m/s
B) 1.33 × 10⁸ m/s
C) 4.5 × 10⁸ m/s
D) 2.0 × 10⁸ m/s
ANS: D
EXP: v = c/√(μᵣεᵣ) = 3.0 × 10⁸/√2.25 = 3.0 × 10⁸/1.5 = 2.0 × 10⁸ m/s.

Q: The intrinsic impedance of free space is approximately
A) 1 Ω
B) 120 Ω
C) 377 Ω
D) 50 Ω
ANS: C
EXP: Z₀ = √(μ₀/ε₀) ≈ 376.7 Ω, which is also written as 120π Ω.

Q: The unit of the Poynting vector is
A) W/m²
B) J/m³
C) V/m
D) W/m
ANS: A
EXP: S = E × H has units (V/m)(A/m) = W/m², the power flowing per unit area.

Q: A capacitor of 2 μF is charged at a rate of 1000 V/s. The displacement current between its plates is
A) 0.5 mA
B) 20 mA
C) 2 mA
D) 2 A
ANS: C
EXP: I_d = C dV/dt = 2 × 10⁻⁶ × 1000 = 2 × 10⁻³ A = 2 mA.
