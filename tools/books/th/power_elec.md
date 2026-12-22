# Electrical Basics for State Power Company Exams

These notes are for Junior Engineer, Assistant Lineman, Linesman, Technician and Plant Attendant exams of state power companies. They cover the parts asked most: circuits, machines, lines, protection, safety and the law. For Assistant Engineer papers, read the GATE Electrical notes after this.

## Power Company Basics: Circuits, Power and Energy

| Idea | Formula or fact |
|---|---|
| Ohm's law | V = IR |
| Series | R = R₁ + R₂ + …; same current |
| Parallel | 1/R = 1/R₁ + 1/R₂ + …; same voltage |
| Resistance of a wire | R = ρl/A |
| Power | P = VI = I²R = V²/R |
| Heat | H = I²Rt |
| Energy in units | kWh = watts × hours ÷ 1,000 |
| AC, single phase | P = VI cos φ |
| AC, three phase | P = √3 × V(line) × I(line) × cos φ |
| Star | Line voltage = √3 × phase voltage; line current = phase current |
| Delta | Line current = √3 × phase current; line voltage = phase voltage |

**Worked example.** Five 40 W lamps and one 1,000 W iron are used 3 hours a day for 30 days at ₹6 a unit. Load = 200 + 1,000 = 1,200 W. Energy = 1.2 × 3 × 30 = 108 units. Bill = **₹648**.

**Power factor.** cos φ = kW ÷ kVA. Motors and transformers make it lagging. A capacitor in parallel improves it. A low power factor means more current, more line loss and a penalty in the bill.

## Power Company Basics: Transformers

- Works on **mutual induction**. It changes voltage and current but not frequency. It does not work on DC.
- V₁/V₂ = N₁/N₂ = I₂/I₁.

| Part | Work |
|---|---|
| Core, laminated silicon steel | Carries flux; laminations cut eddy loss |
| Conservator | Gives space for oil to expand |
| Breather with silica gel | Dries the air going in; blue turns pink when wet |
| Buchholz relay | Finds gas from internal faults |
| Explosion vent | Lets out high pressure |
| Tap changer | Adjusts the output voltage |
| Radiator | Cools the oil |

| Test | Finds |
|---|---|
| Open circuit | Iron loss (constant) |
| Short circuit | Copper loss (changes with the square of load) |

Efficiency is highest when copper loss = iron loss. Distribution transformers run all day, so they are judged by **all-day efficiency**. The common size steps down 11 kV to 433 V, with a delta primary and a star secondary with neutral.

**Example.** Iron loss 400 W and full-load copper loss 1,600 W. Copper loss at half load = 1,600 × ¼ = 400 W, equal to the iron loss. So efficiency is highest at **half load**.

## Power Company Basics: Motors and Generators

| Machine | Main use | Remember |
|---|---|---|
| DC shunt motor | Lathes, fans | Nearly constant speed |
| DC series motor | Cranes, traction | Very high starting torque; never run without load |
| Three-phase induction motor | Pumps, mills | Slip s = (Ns − N) ÷ Ns |
| Single-phase capacitor motor | Fans, small pumps | Capacitor gives the start |
| Synchronous motor | Constant speed; can improve power factor | Not self-starting |
| Alternator | Power stations | f = PN ÷ 120 |

- Synchronous speed Ns = 120f ÷ P. At 50 Hz: 2 poles 3,000; 4 poles 1,500; 6 poles 1,000; 8 poles 750 rpm.
- **Starters:** direct-on-line for small motors, star-delta and auto-transformer for bigger ones, to limit the starting current.
- To reverse a three-phase motor, interchange any two supply lines.

## Power Company Basics: Generation

| Plant | Points |
|---|---|
| Thermal | Boiler, turbine, alternator, condenser, cooling tower. The economiser heats feed water; the air preheater heats air; the electrostatic precipitator removes ash |
| Hydro | Pelton for high head, Francis for medium, Kaplan for low head |
| Nuclear | Fuel, moderator, control rods (boron, cadmium), coolant |
| Solar | Cells give DC; an inverter gives AC |
| Wind | Output rises with the cube of wind speed |

**Load factor** = average load ÷ maximum demand. **Demand factor** = maximum demand ÷ connected load. **Diversity factor** = sum of individual maximum demands ÷ maximum demand of the system; it is 1 or more.

## Power Company Basics: Transmission and Distribution

- Usual levels: 765, 400, 220, 132 kV (transmission); 66, 33 kV (sub-transmission); 11 kV and 400/230 V (distribution).
- A higher voltage means less current, less loss and thinner conductors.

| Item | Points |
|---|---|
| ACSR conductor | Aluminium strands on a steel core; steel gives strength |
| Sag | Rises with span length, conductor weight and heat; falls with tension |
| Pin insulator | Up to about 33 kV |
| Suspension insulator | Higher voltages; discs in a string |
| Strain insulator | At dead ends and sharp turns |
| Shackle insulator | Low voltage lines |
| Stay | Balances the pull on a pole |
| Corona | Violet glow and hissing; cut by bundled conductors and larger diameter |
| Skin effect | AC flows near the surface |

**Substation equipment, in the order a line meets it:** lightning arrester, line isolator with earth switch, current transformer, circuit breaker, bus isolator, bus bar, transformer. The exact layout differs from place to place.

- **Circuit breaker:** opens on load and on fault. Types: SF₆, vacuum, oil, air blast.
- **Isolator:** opens only without load. To switch off: breaker first, then isolator. To switch on: isolator first, then breaker.
- **CT secondary** (1 A or 5 A) must never be left open. **PT secondary** is usually 110 V.

## Power Company Basics: Wiring, Meters and Earthing

| Instrument | Measures |
|---|---|
| Megger | Insulation resistance |
| Earth tester | Earth resistance |
| Tong tester | Current without opening the circuit |
| Energy meter | kWh |
| Hydrometer | Specific gravity of battery acid |

- **Protective devices:** fuse (melts), MCB (overload and short circuit), RCCB (leakage to earth). Switch, fuse and MCB go in the **phase** wire.
- **Colours:** green or green-yellow for earth; black for neutral in the older Indian practice; red, yellow and blue for phases.
- **Earthing:** plate, pipe or strip. Charcoal and salt keep the soil moist and lower the resistance. The body of every metal appliance is earthed.

## Power Company Basics: Safety and First Aid

1. Take a **permit to work**.
2. Switch off, open the isolator, lock it and put a danger board.
3. **Test** that the line is dead.
4. **Discharge and earth** it on both sides of the work.
5. Wear a helmet, tested gloves, safety shoes and a belt at height.
6. After work, remove tools and earths, count the people, and return the permit.

**Electric shock:** switch off the supply first. If that is not possible, free the person with dry wood or other dry insulating material. Never use bare hands. Check breathing; give CPR if you are trained; call for medical help (112 or 108).

**Fire on live equipment:** use carbon dioxide or dry powder. Never use water or foam.

## Power Company Basics: The Law and the Sector

| Topic | Fact |
|---|---|
| Main law | Electricity Act, 2003 |
| Theft of electricity | Section 135 |
| Unauthorised use | Section 126 |
| Central regulator | CERC; each state has an SERC |
| Technical adviser | Central Electricity Authority (CEA) |
| Appeals | Appellate Tribunal for Electricity (APTEL) |
| Star rating of appliances | Bureau of Energy Efficiency, under the Energy Conservation Act, 2001 |
| AT&C loss | Technical loss plus theft, billing and collection loss |

After reforms most state electricity boards were split into a generation company, a transmission company and one or more distribution companies. For example, Chhattisgarh has CSPGCL, CSPTCL and CSPDCL. Kerala has one company, KSEB Limited, for all three.
