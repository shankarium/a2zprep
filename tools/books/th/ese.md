# UPSC ESE Prelims Paper I: General Studies and Engineering Aptitude

Paper I is common to all four branches (civil, mechanical, electrical, and electronics and telecommunication). It has 100 objective questions for 200 marks in 2 hours, and one-third of the marks for a question is deducted for each wrong answer. The syllabus has ten areas, and each carries roughly 5 to 15 percent of the marks. This chapter covers the engineering topics; current affairs and reasoning are in their own chapters.

## Engineering Mathematics for ESE: Linear Algebra and Calculus

- **Matrices:** a square matrix A is **singular** if det A = 0 and then has no inverse. **Rank** is the number of linearly independent rows (or columns). For n equations in n unknowns, Ax = b has a unique solution when det A ≠ 0; Ax = 0 has a non-trivial solution only when det A = 0.
- **Eigenvalues** λ satisfy det(A − λI) = 0. Their **sum equals the trace** (sum of diagonal elements) and their **product equals det A**. The eigenvalues of a triangular or diagonal matrix are its diagonal entries; a symmetric real matrix has real eigenvalues.
- **Limits and continuity:** use L'Hôpital's rule for 0/0 or ∞/∞ forms: lim f/g = lim f′/g′. Standard limits: sin x/x → 1 and (1 + 1/n)ⁿ → e.
- **Maxima and minima:** at a stationary point f′(x) = 0. If f″(x) < 0 it is a maximum and if f″(x) > 0 a minimum. For two variables, use rt − s² with r = f_xx, s = f_xy, t = f_yy.
- **Integration:** ∫xⁿ dx = xⁿ⁺¹/(n + 1); ∫eˣ dx = eˣ; ∫(1/x) dx = ln|x|. Definite integrals give areas; the integral of an odd function over (−a, a) is zero.
- **Vector calculus:** the **gradient** of a scalar field points in the direction of fastest increase. **Divergence** of a vector field measures outflow (zero for a solenoidal field); **curl** measures rotation (zero for an irrotational field).

## Engineering Mathematics for ESE: Differential Equations, Probability and Numerical Methods

- **Order** of a differential equation is the highest derivative present; **degree** is the power of that highest derivative after removing radicals and fractions.
- First-order linear equation dy/dx + Py = Q has integrating factor e^(∫P dx). For a second-order equation with constant coefficients, solve the auxiliary equation m² + am + b = 0: real distinct roots give e^(m₁x) and e^(m₂x); repeated roots give (C₁ + C₂x)e^(mx); complex roots α ± iβ give e^(αx)(C₁ cos βx + C₂ sin βx).
- **Complex numbers:** |z| = √(x² + y²); e^(iθ) = cos θ + i sin θ (Euler's formula). A function is analytic where it satisfies the **Cauchy–Riemann equations**.
- **Probability:** P(A ∪ B) = P(A) + P(B) − P(A ∩ B). For a **binomial** distribution, mean = np and variance = npq. For a **Poisson** distribution, mean = variance = λ. In a **normal** distribution, about 68%, 95% and 99.7% of values lie within 1, 2 and 3 standard deviations of the mean.
- **Numerical methods:** the **bisection method** halves an interval where the function changes sign (slow but always converges). **Newton–Raphson:** xₙ₊₁ = xₙ − f(xₙ)/f′(xₙ), which converges quadratically near a simple root. **Trapezoidal rule** error is of order h²; **Simpson's 1/3 rule** needs an even number of intervals and is exact for polynomials up to degree 3.

## Engineering Aptitude and Analytical Ability

- Paper I tests reasoning with an engineering flavour: series and patterns, coding, arrangements, syllogisms, data sufficiency, data interpretation from tables and graphs, and simple engineering logic such as gear trains, pulleys, flow and circuits.
- **Gears:** in a simple gear train, adjacent gears turn in opposite directions; with an odd number of gears, the first and last turn the same way. Speed ratio = teeth of driven gear / teeth of driver (larger gear turns slower).
- **Efficiency and units:** efficiency = useful output / input. Check dimensions: power = work/time (watt = J/s); pressure = force/area (pascal = N/m²); energy in kWh = kW × hours.
- **Rates and work:** if a pump fills a tank in a hours and another in b hours, together they take ab/(a + b) hours.
- **Data interpretation:** compute percentage change as (new − old)/old × 100, and watch whether a question asks for a ratio, a share or a growth rate.
- Read **assertion–reason** questions in two steps: decide whether each statement is true, then whether the reason correctly explains the assertion.

## Design, Drawing and Safety

- **Design process:** identify the need, define the problem, research, generate concepts, select, detail, prototype and test, then manufacture; the steps repeat (iterative design). **Design for manufacture and assembly (DFMA)** reduces part count and cost.
- **Factor of safety** = failure stress (or load) / working (allowable) stress; it covers uncertainty in loads, materials and workmanship.
- **Engineering drawing:** India's code is **IS 10711 / SP 46**. In **first-angle projection** (used in India), the top view is drawn below the front view; in **third-angle projection** it is drawn above. **Isometric** views show the three axes at 120° to one another. Line types: thick continuous lines for visible edges, short dashes for hidden edges, and chain (long-dash, short-dash) lines for centre lines.
- **Dimensioning and tolerances:** a **tolerance** is the permitted variation in size. Fits are **clearance**, **transition** or **interference**. Geometric dimensioning and tolerancing (GD&T) controls form, orientation and position.
- **Safety:** the **hierarchy of controls**, from most to least effective, is elimination, substitution, engineering controls, administrative controls and personal protective equipment (PPE). **Hazard** is a potential source of harm; **risk** combines its likelihood and severity.
- Fire classes (Indian standard IS 15683): **A** ordinary solids, **B** flammable liquids, **C** gases, **D** metals; electrical fires need non-conducting extinguishers such as CO₂. **Lockout–tagout** isolates machines before maintenance. Heinrich's accident pyramid links many minor incidents to each serious injury.
- Key laws: the **Factories Act, 1948** (now part of the **Occupational Safety, Health and Working Conditions Code, 2020**) and the **National Building Code of India** for fire and structural safety.

## Standards and Quality Practices

- **Bureau of Indian Standards (BIS)** is India's national standards body under the BIS Act, 2016; the **ISI mark** certifies products, and **hallmarking** certifies gold and silver jewellery. Internationally, **ISO** (Geneva) and **IEC** (electrical) set standards.
- **ISO 9001** covers quality management systems; **ISO 14001** environmental management; **ISO 45001** occupational health and safety; **ISO 50001** energy management; **ISO/IEC 27001** information security.
- **Quality control** inspects products to find defects; **quality assurance** builds quality into processes to prevent them. **Total quality management (TQM)** involves everyone in continuous improvement (**kaizen**).
- **PDCA (Deming) cycle:** plan, do, check, act. **Six Sigma** aims at 3.4 defects per million opportunities using DMAIC (define, measure, analyse, improve, control).
- **Seven basic quality tools:** check sheet, histogram, Pareto chart (80/20 rule), cause-and-effect (Ishikawa or fishbone) diagram, scatter diagram, control chart and flow chart (or stratification).
- **Control charts:** X̄ and R charts monitor variables; p and np charts monitor the fraction or number defective; c charts monitor defects per unit. Points outside the control limits (usually ±3σ) signal an assignable cause.
- **Lean** practices: 5S (sort, set in order, shine, standardise, sustain), just-in-time and kanban, and poka-yoke (mistake-proofing).

## Energy and Environment for Engineers

- **Energy conservation:** India's **Energy Conservation Act, 2001** set up the **Bureau of Energy Efficiency (BEE)**, which runs star labelling of appliances, the Energy Conservation Building Code and the **PAT (Perform, Achieve and Trade)** scheme for industries. The 2022 amendment added a carbon credit trading scheme.
- **Renewable energy:** solar photovoltaic cells convert sunlight directly to electricity; wind power varies with the **cube of wind speed**; the Betz limit caps a turbine's efficiency at about 59%. India's target is **500 GW of non-fossil capacity by 2030** and **net zero by 2070**.
- **Pollution:** major air pollutants are PM₂.₅, PM₁₀, SO₂, NO₂, CO, O₃, NH₃ and lead; the **National Air Quality Index** uses them. **BOD** measures the oxygen needed by microbes to decompose organic matter in water; high BOD means more pollution. **COD** measures chemically oxidisable matter.
- **Climate change:** greenhouse gases include CO₂, methane, nitrous oxide and fluorinated gases. The **Kyoto Protocol (1997)** set binding targets for developed countries; the **Paris Agreement (2015)** aims to keep warming well below 2 °C, with nationally determined contributions (NDCs). The **Montreal Protocol** phases out ozone-depleting substances, and its **Kigali Amendment** phases down HFCs.
- **Environmental impact assessment (EIA):** screening, scoping, baseline study, impact prediction, mitigation, public consultation, decision and monitoring. In India it is governed by the **EIA Notification, 2006** under the Environment (Protection) Act, 1986; category A projects are appraised by the Centre and category B by the states.

## Basics of Project Management

- A **project** is temporary, with a defined start and end, and creates a unique result. The **triple constraint** links scope, time and cost (with quality at the centre).
- **Life cycle:** initiation, planning, execution, monitoring and control, and closure. The **work breakdown structure (WBS)** splits the scope into manageable work packages.
- **CPM (critical path method)** uses fixed activity times; the **critical path** is the longest path through the network and has **zero total float**, so any delay on it delays the project.
- **PERT** uses three time estimates: expected time tₑ = (t₀ + 4tₘ + tₚ)/6, with variance ((tₚ − t₀)/6)². It suits research-type projects with uncertain times.
- **Total float** = latest start − earliest start. **Free float** is the delay possible without delaying the next activity's earliest start.
- **Gantt charts** show activities as bars against time. **Crashing** shortens the project by adding resources to critical activities at the least cost per day saved. **Resource levelling** smooths resource use.
- **Earned value management:** cost variance CV = EV − AC, schedule variance SV = EV − PV; CPI = EV/AC and SPI = EV/PV (a value below 1 means over budget or behind schedule).

## Basics of Material Science and Engineering

- **Classes of materials:** metals, ceramics, polymers, composites and semiconductors. **Crystal structures:** BCC (iron at room temperature, chromium), FCC (aluminium, copper, gold) and HCP (zinc, magnesium, titanium). Atoms per unit cell: BCC 2, FCC 4, HCP 6; packing factor BCC 0.68, FCC and HCP 0.74.
- **Stress–strain curve:** within the elastic limit, stress ∝ strain (Hooke's law); Young's modulus E = stress/strain. Beyond yield, deformation is plastic. **Ductility** is the ability to be drawn into wires; **malleability** to be beaten into sheets; **toughness** is energy absorbed before fracture; **hardness** is resistance to indentation (Brinell, Rockwell, Vickers tests).
- **Fatigue** is failure under repeated loading below the static strength (the S–N curve; steel shows an endurance limit). **Creep** is slow, time-dependent deformation under constant load at high temperature.
- **Iron–carbon:** steel has up to about 2.1% carbon and cast iron more. **Heat treatment:** annealing softens, normalising refines grain, quenching (hardening) forms hard **martensite**, and tempering reduces brittleness after hardening. **Stainless steel** has at least about 10.5% chromium.
- **Polymers:** **thermoplastics** (polyethylene, PVC) soften on heating and can be remoulded; **thermosets** (Bakelite, epoxy) set permanently. **Composites** combine a matrix and a reinforcement (for example glass- or carbon-fibre-reinforced plastic, and reinforced concrete).
- **Semiconductors and superconductors:** doping silicon with a pentavalent element (phosphorus) makes it n-type and with a trivalent element (boron) p-type. A superconductor has zero resistance below its critical temperature and expels magnetic fields (**Meissner effect**). **Nanomaterials** such as graphene and carbon nanotubes have very high strength and conductivity.

## ICT and Its Applications in Engineering

- **Networking:** the **OSI model** has seven layers (physical, data link, network, transport, session, presentation, application); TCP/IP uses four. **IPv4** addresses are 32-bit and **IPv6** 128-bit. **TCP** is connection-oriented and reliable; **UDP** is connectionless and faster.
- **Engineering software:** CAD (computer-aided design), CAM (manufacturing, CNC machining), CAE and **finite element analysis (FEA)**, and **BIM (building information modelling)** for construction. **GIS** and remote sensing support planning and surveys.
- **Industry 4.0:** the **Internet of Things (IoT)**, cyber-physical systems, **digital twins**, cloud computing (IaaS, PaaS and SaaS), big data, AI and machine learning, robotics and additive manufacturing (3D printing).
- **Digital India and e-governance:** Aadhaar, UPI, DigiLocker, **GeM** (Government e-Marketplace) for public procurement, the **Central Public Procurement Portal** for e-tendering, **PM GatiShakti** (a GIS-based national master plan for infrastructure) and **BharatNet** for rural broadband.
- **Technology-based education:** **SWAYAM** (free online courses), **NPTEL** (engineering and science courses by the IITs and IISc), **DIKSHA** (school content) and virtual labs let engineers learn and upskill online.
- **Cyber security:** threats include phishing, malware, ransomware and denial-of-service attacks. India's **IT Act, 2000** governs electronic records and cyber crime; **CERT-In** is the national response agency, and the **Digital Personal Data Protection Act, 2023** governs personal data.

## Ethics and Values in the Engineering Profession

- **Engineering ethics** is about the duties engineers owe to the public, employers, clients and the profession. Most codes put **public safety, health and welfare first** ("hold paramount").
- **Core values:** integrity, honesty, competence (work only within one's expertise), accountability, objectivity, confidentiality of client information, and respect for the environment and sustainable development.
- **Conflicts of interest** must be disclosed or avoided, for example a financial interest in a supplier. **Whistle-blowing** means reporting wrongdoing that endangers the public, usually after internal channels fail; India's **Whistle Blowers Protection Act, 2014** protects disclosures about public servants.
- **Ethical theories:** **utilitarianism** judges actions by the greatest good for the greatest number; **duty (deontological) ethics** by rules and duties (Kant); **rights ethics** by respect for rights; **virtue ethics** by character.
- **Case lessons:** the **Challenger** shuttle disaster (1986; engineers' warnings about O-rings in cold weather were overruled), the **Bhopal gas tragedy** (1984; methyl isocyanate leak, safety systems not maintained) and the **Hyatt Regency walkway collapse** (1981; an unchecked design change) show how ignoring safety and communication leads to disaster.
- **Professional bodies:** the **Institution of Engineers (India)**, founded in 1920, has a code of ethics for its members. Intellectual property (patents, copyright, designs) must be respected, and plagiarism avoided.
- **Corruption and governance:** the **Prevention of Corruption Act, 1988** and the **Central Vigilance Commission** cover public servants, including engineers in government service. Transparency in tendering and procurement is a core value in public works.
