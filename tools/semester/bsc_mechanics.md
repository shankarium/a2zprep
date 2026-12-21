# Mechanics

Mechanics is the first core paper of B.Sc Physics in most Indian universities under the UGC and NEP 2020 model syllabi. It builds the laws of motion into a working toolkit: vectors and Newton's laws, energy and momentum, rotation of rigid bodies, gravitation and orbits, and finally oscillations and the elastic behaviour of solids. Each unit below gives compact notes with worked examples in SI units, then exam questions with model answers (2, 5 and 10 marks), and a six-question quiz. Take g = 9.8 m/s² unless a question says otherwise.

## Unit 1: Vectors, Newton's Laws and Work–Energy

### Vectors in mechanics

A **scalar** has only magnitude (mass, time, energy). A **vector** has magnitude and direction (displacement, velocity, force). In Cartesian form a vector is written A = Ax i + Ay j + Az k, where i, j, k are unit vectors along x, y and z, and its magnitude is |A| = √(Ax² + Ay² + Az²).

- **Dot (scalar) product:** A·B = |A||B| cos θ = AxBx + AyBy + AzBz. It gives work (W = F·d) and power (P = F·v).
- **Cross (vector) product:** A×B = |A||B| sin θ n, where n is perpendicular to both A and B (right-hand rule). It gives torque (τ = r×F) and angular momentum (L = r×p).
- A×B = −B×A, and A×A = 0.

**Example:** For A = 2i + 3j − k and B = i − 2j + 2k, find A·B, the angle between them, and A×B.

**Solution:** A·B = (2)(1) + (3)(−2) + (−1)(2) = 2 − 6 − 2 = −6. |A| = √(4 + 9 + 1) = √14 and |B| = √(1 + 4 + 4) = 3. So cos θ = −6/(3√14) = −0.5345, giving θ ≈ 122.3°. Expanding the determinant, A×B = i(3×2 − (−1)(−2)) − j(2×2 − (−1)(1)) + k(2×(−2) − 3×1) = 4i − 5j − 7k. Check: A·(A×B) = 8 − 15 + 7 = 0, so the result is perpendicular to A, as it must be.

### Newton's laws of motion

1. **First law (law of inertia):** a body stays at rest or in uniform straight-line motion unless a net external force acts on it. This law defines an inertial frame.
2. **Second law:** net force equals the rate of change of momentum, F = dp/dt. For constant mass, F = ma. The SI unit of force is the newton (1 N = 1 kg m/s²).
3. **Third law:** forces always occur in pairs; if A pushes B with force F, B pushes A with −F. The pair acts on different bodies, so the forces never cancel each other on one body.

### Frames of reference

An **inertial frame** is one in which Newton's first law holds; any frame moving at constant velocity relative to an inertial frame is also inertial. Between two such frames the **Galilean transformation** applies: x′ = x − vt, y′ = y, z′ = z, t′ = t. Accelerations are the same in both frames, so Newton's laws keep the same form.

A **non-inertial frame** accelerates (a lift speeding up, a turning bus, the rotating Earth). To use F = ma there, we add **pseudo (fictitious) forces**: −ma₀ for a frame with linear acceleration a₀; in a rotating frame the **centrifugal force** mω²r outward and the **Coriolis force** −2m(ω×v). The Coriolis force explains why cyclones in the Bay of Bengal rotate anticlockwise (Northern Hemisphere).

**Example:** A 60 kg student stands on a weighing scale in a lift that accelerates upward at 2 m/s². What does the scale read?

**Solution:** In the lift frame the pseudo force ma₀ acts downward along with weight. Normal force N = m(g + a) = 60 × (9.8 + 2) = 708 N, i.e. the scale shows about 72.2 kg-weight instead of 60 kg-weight.

### Work, energy and the work–energy theorem

**Work** done by a force is W = ∫F·dr. For a constant force, W = Fd cos θ. **Kinetic energy** is K = ½mv². The **work–energy theorem** states that the net work done on a particle equals the change in its kinetic energy: W_net = K_f − K_i.

**Example:** A 2 kg body starts from rest at x = 0 and is pushed by F = 3x² N (x in metres) along x. Find its speed at x = 2 m.

**Solution:** W = ∫₀² 3x² dx = [x³]₀² = 8 J. By the theorem, ½(2)v² = 8, so v² = 8 and v = 2.83 m/s.

### Conservative and non-conservative forces

A force is **conservative** if the work it does between two points is independent of the path, or equivalently the work around any closed path is zero. Gravity, the spring force and the electrostatic force are conservative; friction and air drag are not. For a conservative force a **potential energy** U exists with F = −∇U (in one dimension, F = −dU/dx). A force is conservative if its curl is zero: ∇×F = 0.

| Property | Conservative | Non-conservative |
|---|---|---|
| Work on closed path | Zero | Not zero |
| Potential energy | Defined | Not defined |
| Examples | Gravity, spring | Friction, drag |

When only conservative forces act, **mechanical energy** E = K + U stays constant.

**Key points to remember**

- A·B gives work and power; A×B gives torque and angular momentum.
- F = dp/dt is the general second law; F = ma holds only for constant mass.
- Pseudo forces (−ma₀, centrifugal, Coriolis) appear only in non-inertial frames.
- W_net = ΔK holds for all forces, conservative or not.
- F = −∇U and ∇×F = 0 for a conservative force; then K + U is conserved.

### Exam questions

#### Q1 (2 marks): Distinguish between inertial and non-inertial frames of reference.
An inertial frame is one in which Newton's first law holds, so a body with no net force on it moves with constant velocity; frames moving uniformly relative to it are also inertial. A non-inertial frame accelerates relative to an inertial frame, and Newton's laws can be used there only after adding pseudo forces such as −ma₀, centrifugal or Coriolis forces.

#### Q2 (2 marks): Show that the force F = (2xy + 3) i + x² j is conservative and find its potential energy.
The z-component of the curl is ∂Fy/∂x − ∂Fx/∂y = 2x − 2x = 0, and the other components are zero because nothing depends on z, so ∇×F = 0 and the force is conservative. Since F = −∇U, we need −∂U/∂x = 2xy + 3 and −∂U/∂y = x², which gives U = −(x²y + 3x) + constant.

#### Q3 (5 marks): Explain the Galilean transformation and show that acceleration is invariant under it.
**Setting:** Let frame S be inertial and frame S′ move relative to S with constant velocity v along the common x-axis, with origins coinciding at t = 0.

**Transformation equations:** An event with coordinates (x, y, z, t) in S has coordinates in S′ given by
- x′ = x − vt
- y′ = y, z′ = z
- t′ = t (time is absolute in Newtonian mechanics).

**Velocity transformation:** Differentiating with respect to time, u′x = dx′/dt = dx/dt − v = ux − v, while u′y = uy and u′z = uz. So velocities simply subtract.

**Acceleration:** Differentiating once more, a′x = du′x/dt = dux/dt − 0 = ax, because v is constant. Similarly a′y = ay and a′z = az. Hence a′ = a.

**Consequence:** Mass is the same in both frames in Newtonian mechanics, so F′ = ma′ = ma = F. Newton's second law has the same form in every inertial frame. This is Galilean (Newtonian) relativity: no mechanical experiment can tell whether a frame is at rest or moving uniformly. For example, a ball dropped inside a train moving smoothly at constant speed falls straight down for the passenger, just as on the platform.

**Limitation:** The transformation fails at speeds near the speed of light, where the Lorentz transformation of special relativity replaces it.

#### Q4 (5 marks): Define conservative force. Prove that the work done by a conservative force around a closed path is zero, and give two examples of each type of force.
**Definition:** A force is conservative if the work it does in moving a particle between two points depends only on the end points and not on the path taken.

**Proof for a closed path:** Take two points P and Q joined by two different paths 1 and 2. By definition, W(P→Q via 1) = W(P→Q via 2). Reversing the direction of a path changes the sign of the work, so W(Q→P via 2) = −W(P→Q via 2). Going out along path 1 and back along path 2 forms a closed loop, and the total work is W(P→Q via 1) + W(Q→P via 2) = W(P→Q via 2) − W(P→Q via 2) = 0. Hence ∮F·dr = 0.

**Potential energy:** Because the work depends only on end points, we can define U with W(P→Q) = U(P) − U(Q), giving F = −∇U. By Stokes' theorem, ∮F·dr = 0 for every loop is equivalent to ∇×F = 0.

**Examples:**
- Conservative: gravitational force (U = mgh near the Earth), spring force (U = ½kx²), electrostatic force.
- Non-conservative: kinetic friction, air resistance, viscous drag. Pulling a box across a rough floor and back again does negative work in both directions, so the loop total is not zero.

**Use:** Under conservative forces alone, mechanical energy K + U is conserved.

#### Q5 (10 marks): State and prove the work–energy theorem. Show that mechanical energy is conserved when only conservative forces act. A 2 kg block is released from rest at a height of 5 m on a smooth curved track that ends on a rough horizontal floor (μ = 0.25). Find its speed at the bottom of the track and the distance it slides on the floor before stopping.
**Introduction:** The work–energy theorem links the work done by forces on a particle to its change in speed, and often gives answers faster than integrating F = ma.

**Statement:** The work done by the net force on a particle equals the change in its kinetic energy: W_net = ½mv_f² − ½mv_i².

**Proof:** By Newton's second law, F = m dv/dt. The work done in a small displacement dr is
dW = F·dr = m (dv/dt)·dr = m dv·(dr/dt) = m v·dv.
Since v·dv = ½ d(v·v) = ½ d(v²),
dW = d(½mv²).
Integrating from the initial to the final state,
W_net = ∫F·dr = ½mv_f² − ½mv_i² = ΔK.
The proof uses only Newton's second law, so it holds for any force, constant or variable, conservative or not.

**Conservation of mechanical energy:** If only conservative forces act, the work done can be written as a loss of potential energy: W = U_i − U_f. Combining with the theorem,
U_i − U_f = K_f − K_i, so K_i + U_i = K_f + U_f.
Thus E = K + U stays constant. If non-conservative forces such as friction also act, W_nc = ΔK + ΔU = ΔE, so the mechanical energy changes by the work of friction (usually a loss as heat).

**Numerical:**

Given m = 2 kg, h = 5 m, μ = 0.25, g = 9.8 m/s².

Step 1, speed at the bottom (smooth track, energy conserved):
mgh = ½mv², so v = √(2gh) = √(2 × 9.8 × 5) = √98 = 9.90 m/s.

Step 2, kinetic energy at the bottom:
K = mgh = 2 × 9.8 × 5 = 98 J.

Step 3, friction on the floor:
f = μmg = 0.25 × 2 × 9.8 = 4.9 N.

Step 4, distance by the work–energy theorem (final K = 0):
−f d = 0 − 98, so d = 98/4.9 = 20 m.

Check: d = h/μ = 5/0.25 = 20 m, which is independent of mass, as expected.

**Conclusion:** The work–energy theorem follows directly from Newton's second law and leads to the conservation of mechanical energy for conservative forces; friction converts the 98 J of kinetic energy into heat over 20 m.

### Quiz

Q: If A = 2i + 3j − k and B = i − 2j + 2k, what is A·B?
A) 6
B) −2
C) −6
D) 10
ANS: C
EXP: A·B = (2)(1) + (3)(−2) + (−1)(2) = 2 − 6 − 2 = −6.

Q: Which quantity is defined using a cross product?
A) Torque
B) Work
C) Power
D) Kinetic energy
ANS: A
EXP: Torque τ = r × F is a vector product; work and power are dot products and kinetic energy is a scalar.

Q: The Coriolis force on a particle of mass m moving with velocity v in a frame rotating with angular velocity ω is
A) mω²r outward
B) −2m(ω × v)
C) 2mωv along v
D) −ma₀
ANS: B
EXP: In a rotating frame the Coriolis force is −2m(ω × v); mω²r is the centrifugal force.

Q: A force is conservative if
A) it is constant in magnitude
B) it always acts along the velocity
C) it does positive work
D) its curl is zero
ANS: D
EXP: ∇ × F = 0 means the work around any closed path is zero, which defines a conservative force.

Q: A 2 kg body starting from rest has 64 J of net work done on it. Its final speed is
A) 8 m/s
B) 4 m/s
C) 32 m/s
D) 16 m/s
ANS: A
EXP: ½ × 2 × v² = 64 gives v² = 64, so v = 8 m/s.

Q: In a lift moving down with constant velocity, the apparent weight of a person is
A) zero
B) more than the true weight
C) equal to the true weight
D) less than the true weight
ANS: C
EXP: Constant velocity means zero acceleration, so the lift is an inertial frame and the scale reads mg.

## Unit 2: Conservation of Momentum, Collisions and Systems of Particles

### Linear momentum and impulse

**Linear momentum** is p = mv (unit kg m/s). Newton's second law in its general form is F = dp/dt. Integrating over a time interval gives the **impulse–momentum theorem**: J = ∫F dt = Δp. A large force acting for a short time (a bat hitting a ball) is best handled through impulse. Catching a fast ball while pulling the hands back increases the contact time and so reduces the average force.

### Conservation of linear momentum

For a system of particles, internal forces occur in equal and opposite pairs (third law) and cancel in the sum. Hence F_ext = dP/dt, where P = Σmᵢvᵢ is the total momentum. **If the net external force is zero, the total linear momentum of the system remains constant.** Applications: recoil of a gun, explosions, rocket propulsion and all collisions.

### Centre of mass

The **centre of mass** (CM) of a system is the point R_cm = Σmᵢrᵢ / M, where M = Σmᵢ. For a continuous body, R_cm = (1/M)∫r dm. Key results:

- Total momentum P = M v_cm.
- M a_cm = F_ext: the CM moves as if all mass were concentrated there and all external forces acted on it.
- If F_ext = 0, the CM moves with constant velocity. When a shell explodes in mid-air, the fragments fly apart but their CM continues along the original parabola.

**Example:** Masses of 1 kg, 2 kg and 3 kg are placed at (0, 0), (3, 0) and (0, 4) m. Find the centre of mass.

**Solution:** M = 6 kg. x_cm = (1×0 + 2×3 + 3×0)/6 = 6/6 = 1 m. y_cm = (1×0 + 2×0 + 3×4)/6 = 12/6 = 2 m. The CM is at (1 m, 2 m).

### Two-body problem and reduced mass

For two particles interacting only with each other, the motion separates into motion of the CM (uniform) and relative motion. The relative motion behaves like a single particle of **reduced mass** μ = m₁m₂/(m₁ + m₂). If m₂ ≫ m₁, μ ≈ m₁ (for example, the Earth–satellite system).

### Collisions

In every collision momentum is conserved (external forces are negligible during the short contact). Kinetic energy may or may not be conserved.

| Type | Momentum | Kinetic energy | Coefficient of restitution e |
|---|---|---|---|
| Perfectly elastic | Conserved | Conserved | 1 |
| Inelastic | Conserved | Partly lost | 0 < e < 1 |
| Perfectly inelastic | Conserved | Maximum loss (bodies stick) | 0 |

The **coefficient of restitution** is e = (velocity of separation)/(velocity of approach) = (v₂ − v₁)/(u₁ − u₂).

For a one-dimensional elastic collision of m₁ (velocity u₁) with m₂ at rest:
- v₁ = (m₁ − m₂)u₁/(m₁ + m₂)
- v₂ = 2m₁u₁/(m₁ + m₂)

Special cases: equal masses exchange velocities; a light ball hitting a very heavy wall rebounds with nearly the same speed; a heavy body hitting a light one at rest moves on almost unchanged while the light one moves off at nearly 2u₁. In a two-dimensional elastic collision of equal masses with one at rest, the two bodies move off at 90° to each other (familiar from carrom and billiards).

**Example:** A 2 kg ball moving at 6 m/s hits a 4 kg ball at rest. Find the velocities after (a) a perfectly elastic collision and (b) a perfectly inelastic collision, and the kinetic energy lost in (b).

**Solution:** (a) v₁ = (2 − 4)(6)/(6) = −2 m/s (rebounds), v₂ = 2(2)(6)/6 = 4 m/s. Check: momentum 12 = 2(−2) + 4(4) = 12 kg m/s; KE before = ½(2)(36) = 36 J, after = ½(2)(4) + ½(4)(16) = 4 + 32 = 36 J. (b) Common velocity v = 12/6 = 2 m/s; KE after = ½(6)(4) = 12 J, so 24 J (two-thirds) is lost as heat, sound and deformation.

### Variable mass: the rocket

A rocket ejects gas at speed u relative to itself. Momentum conservation gives thrust = u (dm/dt) and, in free space, the **rocket equation** v − v₀ = u ln(m₀/m), where m₀ is the initial and m the final mass. With u = 2 km/s and m₀/m = 4, the gain in speed is 2 × ln 4 = 2.77 km/s. This is why launch vehicles such as ISRO's PSLV use several stages: dropping empty tanks improves the mass ratio of later stages.

**Key points to remember**

- F_ext = dP/dt; with zero external force, total momentum is conserved.
- M a_cm = F_ext; internal forces cannot change the motion of the CM.
- Momentum is conserved in all collisions; KE only in elastic ones (e = 1).
- Equal masses exchange velocities in a head-on elastic collision.
- Reduced mass μ = m₁m₂/(m₁ + m₂); rocket equation Δv = u ln(m₀/m).

### Exam questions

#### Q1 (2 marks): Define coefficient of restitution and state its values for elastic and perfectly inelastic collisions.
The coefficient of restitution e is the ratio of the relative velocity of separation after a collision to the relative velocity of approach before it, e = (v₂ − v₁)/(u₁ − u₂). It is 1 for a perfectly elastic collision and 0 for a perfectly inelastic collision, where the bodies move together.

#### Q2 (2 marks): Why does a gun recoil when a bullet is fired?
Before firing, the gun and bullet are at rest, so their total momentum is zero, and the explosion forces are internal. To keep the total momentum zero, the gun must gain momentum equal and opposite to that of the bullet, so it moves backward with velocity V = −m v/M, where m and v are the bullet's mass and velocity and M is the gun's mass.

#### Q3 (5 marks): Show that the centre of mass of an isolated system moves with constant velocity. Explain with the example of an exploding shell.
**Definition:** For particles of masses mᵢ at positions rᵢ, the centre of mass is R_cm = Σmᵢrᵢ / M, with M = Σmᵢ.

**Proof:** Differentiating, M v_cm = Σmᵢvᵢ = P, the total momentum. Differentiating again, M a_cm = Σmᵢaᵢ = ΣFᵢ, where Fᵢ is the total force on particle i. Each Fᵢ is the sum of an external force and internal forces from the other particles. By Newton's third law the internal forces occur in equal and opposite pairs, so they cancel in the sum. Hence
M a_cm = F_ext.
For an isolated system F_ext = 0, so a_cm = 0 and v_cm is constant. The CM moves in a straight line at constant speed (or stays at rest).

**Exploding shell:** A shell fired from a gun follows a parabola under gravity. If it explodes in mid-air, the explosion forces are internal. The only external force is still gravity, the same as before (ignoring air resistance), so the CM of all the fragments continues along the same parabola that the unexploded shell would have followed, even though the pieces scatter in different directions.

**Other examples:** A person walking on a boat on still water moves the boat backward so that the CM of the person-and-boat system stays fixed; the Earth–Moon system's CM moves smoothly around the Sun.

#### Q4 (5 marks): Derive the rocket equation for motion in free space.
**Set-up:** Let a rocket of mass m move with velocity v at time t in gravity-free space. It ejects gas at a constant speed u relative to itself, backward.

**Momentum balance:** In a short time dt the rocket ejects a small mass δm, so its own mass becomes m − δm and its velocity becomes v + dv. The ejected gas moves with velocity v − u in the ground frame. With no external force, momentum is conserved:
m v = (m − δm)(v + dv) + δm (v − u).
Expanding and dropping the product δm·dv (second order small),
m v = m v + m dv − v δm + v δm − u δm,
so m dv = u δm.

**Integration:** The ejected mass equals the decrease in the rocket's mass, δm = −dm. Hence m dv = −u dm, or dv = −u dm/m. Integrating from (v₀, m₀) to (v, m):
v − v₀ = −u ln(m/m₀) = u ln(m₀/m).

**Thrust:** Dividing m dv = u δm by dt gives m dv/dt = u (δm/dt), so the thrust is u times the rate at which mass is ejected.

**Interpretation:** The gain in speed depends only on the exhaust speed and the mass ratio, not on how fast fuel is burnt. For u = 2 km/s and m₀/m = 4, Δv = 2 × 1.386 = 2.77 km/s. Since the logarithm grows slowly, large mass ratios are hard to reach in one stage, so multi-stage rockets are used.

#### Q5 (10 marks): Discuss a head-on elastic collision of two bodies in one dimension and obtain their final velocities. Discuss the special cases. A 2 kg ball moving at 6 m/s collides elastically with a 4 kg ball at rest; find the final velocities and verify the conservation laws.
**Introduction:** In a perfectly elastic collision both linear momentum and kinetic energy are conserved. A head-on (one-dimensional) collision is one in which the bodies move along the line joining their centres before and after impact.

**Derivation:** Let masses m₁ and m₂ have velocities u₁ and u₂ before and v₁ and v₂ after the collision, all along x.

Momentum conservation:
m₁u₁ + m₂u₂ = m₁v₁ + m₂v₂, so m₁(u₁ − v₁) = m₂(v₂ − u₂) … (1)

Kinetic energy conservation:
½m₁u₁² + ½m₂u₂² = ½m₁v₁² + ½m₂v₂², so m₁(u₁² − v₁²) = m₂(v₂² − u₂²) … (2)

Dividing (2) by (1):
u₁ + v₁ = u₂ + v₂, so u₁ − u₂ = v₂ − v₁ … (3)

Equation (3) says the relative velocity of approach equals the relative velocity of separation, i.e. e = 1. From (3), v₂ = u₁ − u₂ + v₁. Substituting in (1) and solving:

v₁ = [(m₁ − m₂)u₁ + 2m₂u₂] / (m₁ + m₂)
v₂ = [(m₂ − m₁)u₂ + 2m₁u₁] / (m₁ + m₂)

**Special cases (u₂ = 0):**

| Case | v₁ | v₂ | Result |
|---|---|---|---|
| m₁ = m₂ | 0 | u₁ | Bodies exchange velocities |
| m₁ ≪ m₂ | ≈ −u₁ | ≈ 0 | Light body rebounds (ball on a wall) |
| m₁ ≫ m₂ | ≈ u₁ | ≈ 2u₁ | Heavy body continues; light one flies off |

The equal-mass case explains why, in Newton's cradle, one ball in leaves exactly one ball out. The m₁ ≫ m₂ case explains why a light target struck by a heavy body moves at nearly twice the striker's speed. Energy transfer to the target is maximum when m₁ = m₂, which is why hydrogen-rich materials (like water) slow neutrons well in nuclear reactors.

**Numerical:**

Given m₁ = 2 kg, u₁ = 6 m/s, m₂ = 4 kg, u₂ = 0.

v₁ = (m₁ − m₂)u₁/(m₁ + m₂) = (2 − 4)(6)/6 = −2 m/s (the 2 kg ball rebounds at 2 m/s).
v₂ = 2m₁u₁/(m₁ + m₂) = 2 × 2 × 6/6 = 4 m/s.

Verification of momentum: before = 2 × 6 = 12 kg m/s; after = 2(−2) + 4(4) = −4 + 16 = 12 kg m/s.

Verification of kinetic energy: before = ½ × 2 × 6² = 36 J; after = ½ × 2 × 2² + ½ × 4 × 4² = 4 + 32 = 36 J.

Verification of e: (v₂ − v₁)/(u₁ − u₂) = (4 − (−2))/6 = 1.

**Conclusion:** Using conservation of momentum and kinetic energy, the final velocities of an elastic head-on collision are fixed entirely by the masses and initial velocities; the numerical example satisfies all three checks.

### Quiz

Q: The impulse of a force equals
A) the change in kinetic energy
B) force × displacement
C) the change in momentum
D) mass × acceleration
ANS: C
EXP: J = ∫F dt = Δp by the impulse–momentum theorem.

Q: Masses 1 kg, 2 kg and 3 kg are at (0, 0), (3, 0) and (0, 4) m. The y-coordinate of their centre of mass is
A) 4 m
B) 2 m
C) 1 m
D) 1.5 m
ANS: B
EXP: y_cm = (3 × 4)/6 = 2 m.

Q: In a perfectly inelastic collision
A) momentum is conserved and the bodies move together
B) kinetic energy is conserved
C) momentum is not conserved
D) the coefficient of restitution is 1
ANS: A
EXP: Momentum is always conserved; in a perfectly inelastic collision the bodies stick, e = 0 and kinetic energy loss is maximum.

Q: Two equal masses collide head-on elastically, one being at rest. After the collision
A) both move with half the initial speed
B) both come to rest
C) the moving one rebounds with the same speed
D) they exchange velocities
ANS: D
EXP: With m₁ = m₂, v₁ = 0 and v₂ = u₁, so the velocities are exchanged.

Q: The reduced mass of two particles of masses 2 kg and 3 kg is
A) 1.2 kg
B) 5 kg
C) 0.83 kg
D) 6 kg
ANS: A
EXP: μ = m₁m₂/(m₁ + m₂) = 6/5 = 1.2 kg.

Q: A rocket's exhaust speed is 2 km/s. To gain 2 km/s in free space, the ratio of initial to final mass must be
A) 2
B) 4
C) 1
D) e (about 2.72)
ANS: D
EXP: Δv = u ln(m₀/m) gives ln(m₀/m) = 1, so m₀/m = e.

## Unit 3: Rotational Dynamics

### Rotational quantities

For a rigid body rotating about a fixed axis, every particle moves in a circle with the same **angular velocity** ω (rad/s) and **angular acceleration** α = dω/dt. A particle at distance r from the axis has linear speed v = rω. The rotational counterparts of linear quantities are:

| Linear | Rotational |
|---|---|
| Mass m | Moment of inertia I = Σmr² |
| Force F | Torque τ = r × F |
| Momentum p = mv | Angular momentum L = Iω |
| F = ma | τ = Iα |
| KE = ½mv² | KE = ½Iω² |
| Work = ∫F dx | Work = ∫τ dθ |

### Moment of inertia

The **moment of inertia** of a body about an axis is I = Σmᵢrᵢ² (or ∫r² dm), where rᵢ is the perpendicular distance of each particle from the axis. It measures rotational inertia and depends on the mass, its distribution and the choice of axis. Unit: kg m². The **radius of gyration** k is defined by I = Mk².

| Body (mass M) | Axis | I |
|---|---|---|
| Thin rod, length L | Through centre, perpendicular to rod | ML²/12 |
| Thin rod, length L | Through one end, perpendicular | ML²/3 |
| Thin ring, radius R | Through centre, perpendicular to plane | MR² |
| Uniform disc, radius R | Through centre, perpendicular to plane | MR²/2 |
| Solid sphere, radius R | Diameter | 2MR²/5 |
| Thin hollow sphere, radius R | Diameter | 2MR²/3 |

### Theorems of moment of inertia

**Parallel axes theorem:** I = I_cm + Md², where I_cm is about an axis through the centre of mass and d is the distance to a parallel axis. It holds for any body.

**Perpendicular axes theorem:** For a **plane lamina**, I_z = I_x + I_y, where x and y lie in the plane and z is perpendicular to it, all three meeting at one point.

**Example:** A uniform disc has M = 2 kg and R = 0.5 m. Find I about (a) its central perpendicular axis, (b) a diameter, (c) a tangent in its plane, (d) a tangent perpendicular to its plane.

**Solution:** (a) I = MR²/2 = 2 × 0.25/2 = 0.25 kg m². (b) By symmetry I_x = I_y and I_x + I_y = 0.25, so I_diameter = 0.125 kg m² (= MR²/4). (c) Parallel axes from (b): 0.125 + 2 × 0.25 = 0.625 kg m² (= 5MR²/4). (d) Parallel axes from (a): 0.25 + 0.5 = 0.75 kg m² (= 3MR²/2).

### Torque, angular momentum and their conservation

**Torque** τ = r × F, magnitude rF sin θ. **Angular momentum** of a particle is L = r × p; for a rigid body about a fixed axis L = Iω. The rotational second law is τ_ext = dL/dt. **If the net external torque is zero, angular momentum is conserved:** I₁ω₁ = I₂ω₂.

A kathak dancer or ice skater spinning with arms outstretched speeds up when the arms are pulled in, because I decreases. A diver tucks in to rotate faster. If I falls from 4 to 1.6 kg m² while ω rises from 2 to 5 rad/s, kinetic energy rises from ½(4)(4) = 8 J to ½(1.6)(25) = 20 J; the extra 12 J comes from the work done by the muscles.

**Example:** A flywheel with I = 0.5 kg m² starts from rest under a constant torque of 2 N m. Find its angular speed and kinetic energy after 5 s.

**Solution:** α = τ/I = 2/0.5 = 4 rad/s². ω = αt = 20 rad/s. KE = ½Iω² = ½ × 0.5 × 400 = 100 J. Check: angle turned θ = ½αt² = 50 rad, work = τθ = 2 × 50 = 100 J.

### Rolling motion

Rolling without slipping combines translation of the CM with rotation about the CM, linked by v_cm = Rω. The point of contact is momentarily at rest. Total kinetic energy:
K = ½Mv² + ½I_cm ω² = ½Mv²(1 + k²/R²).

For a body rolling down an incline of angle θ from height h:
- acceleration a = g sin θ / (1 + k²/R²)
- speed at the bottom v = √[2gh / (1 + k²/R²)]

Since k²/R² is 2/5 for a solid sphere, 1/2 for a disc and 1 for a ring, the solid sphere reaches the bottom first and the ring last, whatever their masses and radii. Static friction makes rolling possible but does no work when there is no slipping.

**Key points to remember**

- I = Σmr² depends on the axis; I = Mk².
- Parallel axes: I = I_cm + Md² (any body). Perpendicular axes: I_z = I_x + I_y (lamina only).
- τ = Iα and τ = dL/dt; with zero external torque, Iω is constant.
- Rolling: v = Rω, K = ½Mv²(1 + k²/R²).
- Order down an incline: solid sphere, then disc, then hollow sphere, then ring.

### Exam questions

#### Q1 (2 marks): State the parallel axes theorem of moment of inertia.
The moment of inertia of a body about any axis equals its moment of inertia about a parallel axis through its centre of mass plus the product of its mass and the square of the distance between the two axes: I = I_cm + Md². It applies to bodies of any shape.

#### Q2 (2 marks): Define radius of gyration. Find it for a uniform disc about its central perpendicular axis.
The radius of gyration k of a body about an axis is the distance from the axis at which its whole mass could be concentrated to give the same moment of inertia, so I = Mk². For a disc, I = MR²/2 = Mk², giving k = R/√2 ≈ 0.707R.

#### Q3 (5 marks): State and prove the perpendicular axes theorem. Use it to find the moment of inertia of a thin ring about a diameter.
**Statement:** For a plane lamina, the moment of inertia about an axis perpendicular to its plane (z) equals the sum of its moments of inertia about two mutually perpendicular axes (x and y) lying in its plane and meeting the z-axis at the same point: I_z = I_x + I_y.

**Proof:** Let the lamina lie in the xy-plane and consider a particle of mass m at (x, y). Its perpendicular distance from the z-axis is r, with r² = x² + y². Its distance from the x-axis is |y| and from the y-axis is |x|. Therefore
I_z = Σm r² = Σm (x² + y²) = Σm y² + Σm x² = I_x + I_y.
The proof needs every particle to have z = 0, so the theorem holds only for plane (two-dimensional) bodies.

**Application to a ring:** For a thin ring of mass M and radius R, every particle is at distance R from the central perpendicular axis, so I_z = MR². Any two perpendicular diameters are equivalent by symmetry, so I_x = I_y = I_d. Then I_z = 2I_d, giving
I_d = MR²/2.

**Further use:** About a tangent in the plane of the ring, the parallel axes theorem gives I = MR²/2 + MR² = 3MR²/2. For a uniform disc the same reasoning gives I_d = MR²/4.

#### Q4 (5 marks): State the law of conservation of angular momentum and explain it with two everyday examples. Is kinetic energy also conserved in such cases?
**Statement:** If the net external torque on a system about an axis is zero, its total angular momentum about that axis remains constant. For a rigid body, I₁ω₁ = I₂ω₂.

**Origin:** The rotational form of Newton's second law is τ_ext = dL/dt. If τ_ext = 0, dL/dt = 0 and L is constant. Internal forces between particles produce torques that cancel in pairs (when the forces act along the line joining the particles).

**Example 1, spinning dancer or skater:** A dancer spinning on one foot with arms stretched out has a large I. On pulling the arms in, I decreases; since friction torque at the foot is small, Iω stays nearly constant, so ω increases and the dancer spins faster.

**Example 2, diver:** A diver leaves the board with some angular momentum. Tucking the body reduces I and increases the rate of somersaulting; stretching out before entry slows the rotation for a clean entry.

**Other examples:** A planet moves faster near the Sun (Kepler's second law); a person on a rotating stool spins faster when drawing in held dumbbells.

**Kinetic energy:** Rotational KE = L²/(2I). With L constant and I decreasing, KE increases. For instance, if I falls from 4 to 1.6 kg m² while ω rises from 2 to 5 rad/s, KE rises from 8 J to 20 J. The extra energy comes from work done by the muscles, so kinetic energy is not conserved even though angular momentum is.

#### Q5 (10 marks): Obtain expressions for the acceleration and final speed of a body rolling without slipping down an inclined plane. Hence compare a ring, a disc and a solid sphere released together from a height of 1.4 m on a 30° incline.
**Introduction:** Rolling without slipping is a combination of translation of the centre of mass and rotation about it, with the condition v = Rω (and a = Rα). The point of contact is instantaneously at rest, so static friction does no work.

**Energy method (final speed):** Let a body of mass M, radius R and radius of gyration k (I = Mk²) start from rest at height h. Its total kinetic energy at the bottom is
K = ½Mv² + ½Iω² = ½Mv² + ½Mk²(v/R)² = ½Mv²(1 + k²/R²).
Since no work is done by friction, Mgh = ½Mv²(1 + k²/R²), so
v = √[2gh / (1 + k²/R²)].

**Force method (acceleration):** Along the incline, with friction f acting up the slope:
Mg sin θ − f = Ma … (1)
Torque about the CM: fR = Iα = Mk²(a/R), so f = Mk²a/R² … (2)
Substituting (2) in (1): Mg sin θ = Ma(1 + k²/R²), so
a = g sin θ / (1 + k²/R²).
Both results are independent of M and R; they depend only on the shape factor k²/R².

**Comparison:**

| Body | k²/R² | 1 + k²/R² | a on 30° (m/s²) | v from 1.4 m (m/s) |
|---|---|---|---|---|
| Solid sphere | 2/5 | 7/5 | 3.50 | 4.43 |
| Disc | 1/2 | 3/2 | 3.27 | 4.28 |
| Ring | 1 | 2 | 2.45 | 3.70 |

**Working (g = 9.8 m/s², g sin 30° = 4.9 m/s², 2gh = 27.44 m²/s²):**
- Sphere: a = 4.9 × 5/7 = 3.50 m/s²; v = √(27.44 × 5/7) = √19.6 = 4.43 m/s.
- Disc: a = 4.9 × 2/3 = 3.27 m/s²; v = √(27.44 × 2/3) = √18.29 = 4.28 m/s.
- Ring: a = 4.9/2 = 2.45 m/s²; v = √(27.44/2) = √13.72 = 3.70 m/s.

For comparison, a block sliding without friction would have a = 4.9 m/s² and v = √27.44 = 5.24 m/s, since none of its energy goes into rotation.

**Explanation:** Of the same potential energy, the ring stores the largest share as rotational energy (half), the disc one-third and the solid sphere two-sevenths. The less energy locked in rotation, the faster the translation. So the solid sphere reaches the bottom first, then the disc, then the ring.

**Conclusion:** For rolling without slipping, a = g sin θ/(1 + k²/R²) and v = √[2gh/(1 + k²/R²)]; the order of arrival depends only on how the mass is distributed, not on mass or size.

### Quiz

Q: The moment of inertia of a thin uniform rod of mass M and length L about an axis through one end, perpendicular to the rod, is
A) ML²/12
B) ML²/2
C) ML²
D) ML²/3
ANS: D
EXP: I_end = ML²/12 + M(L/2)² = ML²/3 by the parallel axes theorem.

Q: The perpendicular axes theorem applies to
A) any rigid body
B) plane laminae only
C) spheres only
D) bodies rotating about their CM only
ANS: B
EXP: The proof needs all particles to lie in one plane (z = 0).

Q: A skater spinning at 2 rad/s with I = 4 kg m² pulls in the arms so that I becomes 1.6 kg m². The new angular speed is
A) 5 rad/s
B) 0.8 rad/s
C) 3.2 rad/s
D) 6.4 rad/s
ANS: A
EXP: I₁ω₁ = I₂ω₂ gives ω₂ = 4 × 2/1.6 = 5 rad/s.

Q: A solid sphere, a disc and a ring roll down the same incline from rest. Which reaches the bottom first?
A) Ring
B) Disc
C) All together
D) Solid sphere
ANS: D
EXP: The sphere has the smallest k²/R² (2/5), so its acceleration g sin θ/(1 + k²/R²) is largest.

Q: For a disc rolling without slipping, the fraction of total kinetic energy that is rotational is
A) 1/2
B) 1/3
C) 2/7
D) 2/3
ANS: B
EXP: K_rot/K_total = (k²/R²)/(1 + k²/R²) = (1/2)/(3/2) = 1/3.

Q: The SI unit of angular momentum is
A) kg m²/s²
B) N m
C) kg m²/s
D) kg m/s
ANS: C
EXP: L = Iω has units kg m² × rad/s = kg m²/s (equivalently J s).

## Unit 4: Gravitation and Central-Force Motion

### Newton's law of gravitation

Every particle attracts every other particle with a force F = Gm₁m₂/r², directed along the line joining them. The **universal gravitational constant** G = 6.674 × 10⁻¹¹ N m² kg⁻². The force is always attractive, acts at a distance, obeys Newton's third law and follows the principle of superposition. A uniform spherical shell attracts an outside particle as if all its mass were at its centre, and exerts no net force on a particle inside it (Newton's shell theorem).

### Gravitational field and potential

- **Field (intensity):** g = F/m = GM/r² towards the mass. At the Earth's surface, g = GM/R². With M = 5.97 × 10²⁴ kg and R = 6.37 × 10⁶ m, g ≈ 9.8 m/s².
- **Potential:** V = −GM/r (zero at infinity), unit J/kg. Field and potential are related by g = −dV/dr.
- **Potential energy** of mass m: U = −GMm/r. Near the surface, the change in U for a small height h reduces to mgh.

### Variation of g

| Situation | Expression | Behaviour |
|---|---|---|
| Height h (any) | g_h = g R²/(R + h)² | Decreases |
| Height h ≪ R | g_h ≈ g(1 − 2h/R) | Decreases |
| Depth d | g_d = g(1 − d/R) | Decreases, zero at centre |
| Latitude λ (rotation) | g_λ = g − Rω² cos²λ | Least at equator |

### Escape and orbital velocity

**Escape velocity** is the minimum speed needed to leave a planet's gravity for ever. Setting ½mv_e² = GMm/R gives v_e = √(2GM/R) = √(2gR). For the Earth v_e ≈ 11.2 km/s.

**Orbital velocity** of a satellite in a circular orbit of radius r: gravity supplies the centripetal force, GMm/r² = mv²/r, so v_o = √(GM/r). Close to the surface, v_o = √(gR) ≈ 7.9 km/s, and v_e = √2 v_o.

Period T = 2πr/v_o = 2π√(r³/GM). Energies of a satellite: KE = GMm/2r, PE = −GMm/r, total E = −GMm/2r. The negative total energy shows the satellite is bound.

**Example:** Find the orbital speed and period of a satellite at a height of 600 km (G = 6.674 × 10⁻¹¹, M = 5.97 × 10²⁴ kg, R = 6371 km).

**Solution:** r = 6371 + 600 = 6971 km = 6.971 × 10⁶ m. GM = 6.674 × 10⁻¹¹ × 5.97 × 10²⁴ = 3.984 × 10¹⁴ m³/s². v = √(3.984 × 10¹⁴/6.971 × 10⁶) = √(5.715 × 10⁷) ≈ 7.56 × 10³ m/s. T = 2πr/v = 2π × 6.971 × 10⁶/7560 ≈ 5794 s ≈ 96.5 minutes. Earth-observation satellites such as ISRO's Cartosat series fly in low orbits of this kind.

### Geostationary satellites

A **geostationary satellite** orbits above the equator, from west to east, with a period equal to the Earth's rotation period (one sidereal day, 86 164 s), so it appears fixed in the sky. From r³ = GMT²/4π², r ≈ 4.22 × 10⁷ m (about 42 200 km from the centre), i.e. a height of about 35 800 km. Its orbital speed is about 3.07 km/s. India's GSAT communication satellites and the NavIC navigation system use geostationary and geosynchronous orbits.

### Central forces

A **central force** is directed along the line joining a particle to a fixed centre and depends only on the distance r: F = f(r) r̂. Gravity and the electrostatic force are examples. Properties:

1. Torque about the centre is zero (r × F = 0), so **angular momentum is conserved**.
2. Since L is constant in direction, the motion lies in a **plane**.
3. The **areal velocity** is constant: dA/dt = L/2m.
4. A central force is conservative, so total energy is conserved.

Energy in polar form: E = ½mṙ² + L²/(2mr²) + U(r). The term L²/(2mr²) + U(r) is the **effective potential**, which turns the orbit into a one-dimensional problem in r. For an inverse-square force, the orbits are conic sections: E < 0 gives an ellipse (or circle), E = 0 a parabola, E > 0 a hyperbola.

### Kepler's laws

1. **Law of orbits:** each planet moves in an ellipse with the Sun at one focus.
2. **Law of areas:** the line from the Sun to a planet sweeps out equal areas in equal times (a result of angular momentum conservation).
3. **Law of periods:** T² ∝ a³, where a is the semi-major axis; for circular orbits T² = 4π²r³/GM.

**Example:** Mars has a semi-major axis of 1.524 AU. Find its period. **Solution:** By Kepler's third law with the Earth as reference (1 AU, 1 year), T = (1.524)^(3/2) = 1.524 × 1.2345 ≈ 1.88 years.

**Key points to remember**

- G = 6.674 × 10⁻¹¹ N m² kg⁻²; g = GM/R² ≈ 9.8 m/s².
- V = −GM/r; U = −GMm/r; satellite E = −GMm/2r.
- v_e = √(2gR) ≈ 11.2 km/s; v_o (near surface) = √(gR) ≈ 7.9 km/s.
- Geostationary height ≈ 35 800 km, period one sidereal day.
- Central force ⇒ L conserved ⇒ planar motion and constant areal velocity.

### Exam questions

#### Q1 (2 marks): Define escape velocity and write its value for the Earth.
Escape velocity is the minimum speed with which a body must be projected from the surface of a planet so that it escapes the planet's gravitational field and never returns. It is v_e = √(2GM/R) = √(2gR), independent of the body's mass, and is about 11.2 km/s for the Earth.

#### Q2 (2 marks): What is a central force? Give two examples.
A central force is a force that always acts along the line joining the particle to a fixed point (the centre) and whose magnitude depends only on the distance from that point, F = f(r) r̂. Examples are the gravitational force of the Sun on a planet and the electrostatic force of a nucleus on an electron.

#### Q3 (5 marks): Show that angular momentum is conserved under a central force and hence derive Kepler's second law.
**Angular momentum conservation:** For a particle of mass m at position r from the centre, with momentum p, angular momentum is L = r × p. Its rate of change is
dL/dt = (dr/dt × p) + (r × dp/dt) = (v × mv) + (r × F).
The first term is zero because v × v = 0. For a central force F = f(r) r̂, which is parallel to r, the second term r × F is also zero. Hence dL/dt = 0, and L is constant in both magnitude and direction.

**Planar motion:** Since L = r × p is perpendicular to both r and v and its direction is fixed, r and v always lie in the fixed plane perpendicular to L. The orbit is therefore planar.

**Kepler's second law:** In a small time dt the radius vector moves from r to r + dr and sweeps a thin triangle of area
dA = ½ |r × dr|.
Dividing by dt,
dA/dt = ½ |r × v| = |r × mv| / (2m) = L/(2m).
Since L and m are constant, dA/dt is constant: the radius vector sweeps equal areas in equal times. This is Kepler's law of areas.

**Consequence:** Near perihelion r is small, so the planet must move faster to sweep the same area; near aphelion it moves slower. The Earth moves fastest in early January (perihelion) and slowest in early July. The law holds for any central force, not only for inverse-square gravity.

#### Q4 (5 marks): Derive the expressions for orbital velocity, period and total energy of a satellite in a circular orbit.
**Orbital velocity:** Consider a satellite of mass m in a circular orbit of radius r = R + h around the Earth of mass M. The gravitational force provides the centripetal force:
GMm/r² = mv²/r, so v_o = √(GM/r).
Using GM = gR², v_o = R√(g/r). Close to the surface (r ≈ R), v_o = √(gR) = √(9.8 × 6.37 × 10⁶) ≈ 7.9 km/s. The orbital speed does not depend on the satellite's mass, and it decreases with height.

**Period:** T = 2πr/v_o = 2π√(r³/GM). This gives T² = (4π²/GM) r³, which is Kepler's third law for circular orbits. Near the surface T = 2π√(R/g) ≈ 84 minutes.

**Energy:**
- Kinetic energy K = ½mv_o² = GMm/(2r).
- Potential energy U = −GMm/r.
- Total energy E = K + U = −GMm/(2r).

**Interpretation:** E is negative, which shows that the satellite is bound to the Earth. Note that K = −E and U = 2E. The binding energy GMm/2r is the energy that must be supplied to free the satellite completely. As a satellite loses energy because of air drag in a low orbit, E becomes more negative, r decreases and its speed actually increases.

**Example:** At 600 km height, r = 6971 km, v_o ≈ 7.56 km/s and T ≈ 96.5 min.

#### Q5 (10 marks): State Kepler's laws of planetary motion. Derive the third law for a circular orbit from Newton's law of gravitation. What is a geostationary satellite? Calculate the height of such a satellite above the Earth's surface (G = 6.674 × 10⁻¹¹ N m² kg⁻², M = 5.97 × 10²⁴ kg, R = 6.37 × 10⁶ m, T = 86 164 s).
**Introduction:** Johannes Kepler stated three empirical laws of planetary motion from Tycho Brahe's observations. Newton later showed that all three follow from an inverse-square, central gravitational force.

**Kepler's laws:**
1. **Law of orbits:** Every planet moves round the Sun in an elliptical orbit with the Sun at one focus.
2. **Law of areas:** The line joining the Sun and a planet sweeps out equal areas in equal intervals of time; the areal velocity dA/dt = L/2m is constant.
3. **Law of periods:** The square of the period of revolution of a planet is proportional to the cube of the semi-major axis of its orbit: T² ∝ a³.

**Derivation of the third law (circular orbit):** Let a planet of mass m move with speed v in a circle of radius r round the Sun of mass M. Gravity provides the centripetal force:
GMm/r² = mv²/r, so v² = GM/r.
The period is T = 2πr/v, so T² = 4π²r²/v² = 4π²r²·r/(GM), giving
T² = (4π²/GM) r³.
The constant 4π²/GM depends only on the Sun's mass, so it is the same for all planets: T² ∝ r³. For elliptical orbits r is replaced by the semi-major axis a. The same relation holds for satellites of the Earth with M the Earth's mass.

**Geostationary satellite:** A geostationary satellite revolves in a circular orbit in the Earth's equatorial plane, in the same direction as the Earth's rotation (west to east), with a period equal to the Earth's rotation period of one sidereal day (about 23 h 56 min). It therefore stays above the same point on the equator and appears stationary to an observer on the ground. Such satellites are used for communication, television broadcasting and weather monitoring; fixed dish antennas can point at them permanently.

**Calculation:**
From T² = 4π²r³/GM, r = (GMT²/4π²)^(1/3).

Step 1: GM = 6.674 × 10⁻¹¹ × 5.97 × 10²⁴ = 3.984 × 10¹⁴ m³/s².
Step 2: T² = (86 164)² = 7.424 × 10⁹ s².
Step 3: GMT² = 3.984 × 10¹⁴ × 7.424 × 10⁹ = 2.958 × 10²⁴ m³.
Step 4: 4π² = 39.48, so r³ = 2.958 × 10²⁴/39.48 = 7.492 × 10²² m³.
Step 5: r = (7.492 × 10²²)^(1/3) ≈ 4.216 × 10⁷ m ≈ 42 160 km.
Step 6: Height h = r − R = 42 160 − 6370 ≈ 35 790 km ≈ 3.58 × 10⁷ m.

Orbital speed v = 2πr/T = 2π × 4.216 × 10⁷/86 164 ≈ 3.07 km/s.

**Conclusion:** Kepler's third law follows directly from Newton's law of gravitation, and it places a geostationary satellite at a height of about 35 800 km (roughly 36 000 km) above the equator, moving at about 3.07 km/s.

### Quiz

Q: The value of the universal gravitational constant G is
A) 9.8 N m² kg⁻²
B) 6.674 × 10⁻¹¹ N m² kg⁻²
C) 6.674 × 10¹¹ N m² kg⁻²
D) 6.02 × 10²³ N m² kg⁻²
ANS: B
EXP: G = 6.674 × 10⁻¹¹ N m² kg⁻²; 9.8 m/s² is g, a different quantity.

Q: The escape velocity from the Earth's surface is about
A) 7.9 km/s
B) 3.07 km/s
C) 11.2 km/s
D) 15.8 km/s
ANS: C
EXP: v_e = √(2gR) ≈ 11.2 km/s; 7.9 km/s is the orbital speed close to the surface.

Q: Kepler's second law is a consequence of the conservation of
A) linear momentum
B) mechanical energy
C) mass
D) angular momentum
ANS: D
EXP: Areal velocity dA/dt = L/2m is constant because a central force exerts no torque, so L is conserved.

Q: The total energy of a satellite of mass m in a circular orbit of radius r around a planet of mass M is
A) −GMm/2r
B) −GMm/r
C) +GMm/2r
D) zero
ANS: A
EXP: KE = GMm/2r and PE = −GMm/r, so E = −GMm/2r.

Q: At a height equal to half the Earth's radius, the acceleration due to gravity is about
A) 4.9 m/s²
B) 4.36 m/s²
C) 2.45 m/s²
D) 6.53 m/s²
ANS: B
EXP: g_h = g R²/(R + R/2)² = g/2.25 = 9.8/2.25 ≈ 4.36 m/s².

Q: Mars has a semi-major axis of 1.524 AU. Its orbital period is about
A) 1.52 years
B) 2.32 years
C) 1.23 years
D) 1.88 years
ANS: D
EXP: T = (1.524)^(3/2) ≈ 1.88 years by Kepler's third law.

## Unit 5: Oscillations and Elasticity

### Simple harmonic motion

**Simple harmonic motion (SHM)** is periodic motion in which the restoring force is proportional to the displacement and opposite to it: F = −kx. The equation of motion is d²x/dt² + ω²x = 0, with ω = √(k/m). Its solution is x = A sin(ωt + φ), where A is the amplitude and φ the initial phase.

- Velocity v = Aω cos(ωt + φ) = ±ω√(A² − x²); maximum Aω at the mean position.
- Acceleration a = −ω²x; maximum ω²A at the extremes.
- Period T = 2π/ω = 2π√(m/k); frequency ν = 1/T.
- Energy: KE = ½k(A² − x²), PE = ½kx², total E = ½kA² (constant).

| System | Period |
|---|---|
| Mass m on spring k | 2π√(m/k) |
| Simple pendulum, length L (small angles) | 2π√(L/g) |
| Compound pendulum, distance l from pivot to CM, radius of gyration k | 2π√[(k² + l²)/(gl)] |

**Example:** A 0.5 kg mass on a spring of k = 200 N/m oscillates with amplitude 5 cm. Find ω, T, maximum speed and total energy.

**Solution:** ω = √(200/0.5) = √400 = 20 rad/s. T = 2π/20 = 0.314 s. v_max = Aω = 0.05 × 20 = 1 m/s. E = ½kA² = ½ × 200 × 0.0025 = 0.25 J. Check: ½mv_max² = ½ × 0.5 × 1 = 0.25 J.

### Damped oscillations

With a resistive force −bv, the equation is
m d²x/dt² + b dx/dt + kx = 0, or d²x/dt² + 2γ dx/dt + ω₀²x = 0, with γ = b/2m and ω₀ = √(k/m).

| Case | Condition | Motion |
|---|---|---|
| Underdamped | γ < ω₀ | x = A₀e^(−γt) cos(ω′t + φ), ω′ = √(ω₀² − γ²); amplitude decays |
| Critically damped | γ = ω₀ | Returns to rest fastest without oscillating |
| Overdamped | γ > ω₀ | Returns slowly without oscillating |

Measures of damping: **logarithmic decrement** λ = γT′ (natural log of the ratio of successive amplitudes, T′ = 2π/ω′); **relaxation time** τ = 1/(2γ), the time in which energy falls to 1/e; **quality factor** Q = ω₀/(2γ). Vehicle shock absorbers are designed close to critical damping.

### Forced oscillations and resonance

A periodic force F₀ cos ωt drives a damped oscillator; once the transient dies out it oscillates at ω with amplitude
A = (F₀/m) / √[(ω₀² − ω²)² + (2γω)²].
The amplitude is largest when ω is close to ω₀: this is **resonance**. The smaller the damping, the sharper and taller the resonance peak. Examples: tuning a radio, pushing a swing in step, and the sympathetic strings of a sitar.

### Elasticity: stress, strain and Hooke's law

**Stress** is the internal restoring force per unit area (N/m² or Pa). **Strain** is the fractional change in dimension (no unit). **Hooke's law:** within the elastic limit, stress ∝ strain; the constant is the **modulus of elasticity**.

| Modulus | Definition | Steel (approx.) |
|---|---|---|
| Young's modulus Y | Longitudinal stress / longitudinal strain = (F/A)/(ΔL/L) | 2.0 × 10¹¹ Pa |
| Bulk modulus K | Volume stress / volume strain = −P/(ΔV/V) | 1.6 × 10¹¹ Pa |
| Rigidity modulus η | Shear stress / shear angle | 0.8 × 10¹¹ Pa |

**Poisson's ratio** σ = lateral strain / longitudinal strain (with sign so that σ is positive for normal materials). Relations among the constants for an isotropic material:
- Y = 3K(1 − 2σ)
- Y = 2η(1 + σ)
- 9/Y = 1/K + 3/η
- σ = (3K − 2η)/(6K + 2η)

Theoretically −1 < σ < 0.5; for real materials σ usually lies between 0 and 0.5 (about 0.29 for steel, close to 0.5 for rubber). Energy stored per unit volume in a strained wire is ½ × stress × strain.

**Example:** A steel wire 2 m long and 0.5 mm in radius carries a load of 5 kg. Find the extension (Y = 2.0 × 10¹¹ Pa).

**Solution:** F = 5 × 9.8 = 49 N. A = π(0.5 × 10⁻³)² = 7.854 × 10⁻⁷ m². Stress = 49/7.854 × 10⁻⁷ = 6.24 × 10⁷ Pa. Strain = 6.24 × 10⁷/2.0 × 10¹¹ = 3.12 × 10⁻⁴. Extension = 3.12 × 10⁻⁴ × 2 = 6.24 × 10⁻⁴ m ≈ 0.62 mm.

### Bending of beams (basics)

When a beam bends, its upper filaments stretch and the lower ones compress (or the reverse); a **neutral surface** in between keeps its length. The internal **bending moment** is YI_g/R, where R is the radius of curvature and I_g the **geometrical moment of inertia** of the cross-section about the neutral axis: bd³/12 for a rectangle (breadth b, depth d) and πr⁴/4 for a circle of radius r.

- **Cantilever** of length L with load W at the free end: depression δ = WL³/(3YI_g).
- **Beam supported at both ends**, load W at the centre, span L: δ = WL³/(48YI_g).

Because I_g ∝ d³, a beam with its larger dimension vertical is much stiffer, which is why girders are deep and I-sections are used in bridges.

**Key points to remember**

- SHM: a = −ω²x, T = 2π√(m/k), E = ½kA².
- Damping: γ = b/2m; underdamped if γ < ω₀; Q = ω₀/2γ.
- Resonance: maximum amplitude when the driving frequency is near ω₀.
- Y = 2η(1 + σ) = 3K(1 − 2σ); 9/Y = 1/K + 3/η.
- Cantilever δ = WL³/(3YI_g); rectangular I_g = bd³/12.

### Exam questions

#### Q1 (2 marks): Define Poisson's ratio and state its theoretical limits.
Poisson's ratio σ is the ratio of lateral strain to longitudinal strain when a body is stretched within its elastic limit, taken positive for materials that become thinner when stretched. Theoretically σ lies between −1 and 0.5; for most real materials it lies between 0 and 0.5.

#### Q2 (2 marks): What is resonance? Give one example.
Resonance is the condition in which the frequency of a periodic driving force is close to the natural frequency of an oscillating system, so that the system absorbs energy most efficiently and oscillates with the largest amplitude. Tuning a radio receiver to a station, or pushing a swing in step with its motion, are examples.

#### Q3 (5 marks): Show that the total energy of a particle in SHM is constant and draw (describe) the variation of kinetic and potential energy with displacement.
**SHM equations:** For x = A sin(ωt + φ), the velocity is v = Aω cos(ωt + φ), and ω² = k/m, where k is the force constant (F = −kx).

**Potential energy:** The work done against the restoring force in displacing the particle from 0 to x is
U = ∫₀ˣ kx dx = ½kx² = ½kA² sin²(ωt + φ).

**Kinetic energy:**
K = ½mv² = ½mA²ω² cos²(ωt + φ) = ½kA² cos²(ωt + φ), using mω² = k.
In terms of displacement, since v² = ω²(A² − x²), K = ½k(A² − x²).

**Total energy:**
E = K + U = ½kA² [sin²(ωt + φ) + cos²(ωt + φ)] = ½kA² = ½mω²A².
This does not depend on time or position, so the total energy is constant. It is proportional to the square of the amplitude and the square of the frequency.

**Graph (described):** Plotting energy against x from −A to +A, the PE curve is an upward parabola, zero at x = 0 and ½kA² at x = ±A. The KE curve is a downward parabola, ½kA² at x = 0 and zero at the extremes. The total energy is a horizontal line at ½kA². The two curves cross at x = ±A/√2, where K = U = E/2.

**Example:** For m = 0.5 kg, k = 200 N/m and A = 5 cm, E = 0.25 J.

#### Q4 (5 marks): Derive an expression for the depression of a cantilever loaded at its free end. Calculate it for a steel bar 1 m long, 2 cm broad and 1 cm deep under a load of 10 N (Y = 2.0 × 10¹¹ Pa).
**Set-up:** A cantilever is a beam fixed horizontally at one end and loaded at the other. Let its length be L, the load W at the free end, Young's modulus Y and geometrical moment of inertia I_g. Neglect the beam's own weight.

**Bending moment:** At a section P at distance x from the fixed end, the external moment of the load is W(L − x). In equilibrium this equals the internal bending moment YI_g/R, so
YI_g/R = W(L − x).

**Curvature:** For small depressions, 1/R ≈ d²y/dx², where y is the depression at x. Therefore
YI_g d²y/dx² = W(L − x).

**Integration:** Integrating once with dy/dx = 0 at x = 0 (fixed end horizontal):
YI_g dy/dx = W(Lx − x²/2).
Integrating again with y = 0 at x = 0:
YI_g y = W(Lx²/2 − x³/6).
At the free end x = L:
δ = W(L³/2 − L³/6)/(YI_g) = WL³/(3YI_g).

**Numerical:** For a rectangular section I_g = bd³/12 = 0.02 × (0.01)³/12 = 1.667 × 10⁻⁹ m⁴.
δ = 10 × 1³/(3 × 2.0 × 10¹¹ × 1.667 × 10⁻⁹) = 10/1000 = 0.01 m = 1.0 cm.

**Remark:** Since δ ∝ 1/d³, doubling the depth reduces the depression eightfold, which is why beams are used with their larger dimension vertical.

#### Q5 (10 marks): Set up the differential equation of a damped harmonic oscillator and discuss its solutions for underdamped, critically damped and overdamped cases. Define logarithmic decrement, relaxation time and quality factor. A 0.2 kg mass on a spring of k = 80 N/m experiences a damping force −bv with b = 0.4 kg/s; find ω₀, γ, ω′, Q and the logarithmic decrement.
**Introduction:** In any real oscillator the amplitude falls with time because energy is lost to friction or air resistance. Such motion is called damped oscillation. For small speeds the damping force is proportional to velocity: F_d = −bv.

**Equation of motion:** For a mass m on a spring of constant k,
m d²x/dt² = −kx − b dx/dt.
Dividing by m and writing 2γ = b/m and ω₀² = k/m,
d²x/dt² + 2γ dx/dt + ω₀²x = 0.
Trying x = e^(pt) gives the auxiliary equation p² + 2γp + ω₀² = 0, so
p = −γ ± √(γ² − ω₀²).

**Case 1, underdamped (γ < ω₀):** The roots are complex: p = −γ ± iω′, with ω′ = √(ω₀² − γ²). The solution is
x = A₀ e^(−γt) cos(ω′t + φ).
The body oscillates with angular frequency ω′ (slightly less than ω₀), and its amplitude decays exponentially. Example: a simple pendulum in air.

**Case 2, critically damped (γ = ω₀):** The roots are equal, and x = (C₁ + C₂t) e^(−γt). The body returns to equilibrium in the shortest time without oscillating. Used in shock absorbers and dead-beat galvanometers.

**Case 3, overdamped (γ > ω₀):** The roots are real and negative, and x = C₁e^(−(γ − β)t) + C₂e^(−(γ + β)t), with β = √(γ² − ω₀²). The body creeps back slowly without oscillating, e.g. a pendulum in thick oil.

**Measures of damping:**
- **Logarithmic decrement** λ: natural log of the ratio of two successive amplitudes one period apart, λ = ln(Aₙ/Aₙ₊₁) = γT′, where T′ = 2π/ω′.
- **Relaxation time** τ: time in which the energy (proportional to e^(−2γt)) falls to 1/e of its initial value, τ = 1/(2γ). The amplitude falls to 1/e in time 1/γ.
- **Quality factor** Q = ω₀/(2γ) = ω₀τ: a measure of the sharpness of resonance; a high Q means low damping.

**Numerical:**

Given m = 0.2 kg, k = 80 N/m, b = 0.4 kg/s.

ω₀ = √(k/m) = √(80/0.2) = √400 = 20 rad/s.
γ = b/(2m) = 0.4/0.4 = 1 s⁻¹.
Since γ < ω₀, the motion is underdamped.
ω′ = √(ω₀² − γ²) = √(400 − 1) = √399 = 19.97 rad/s.
Q = ω₀/(2γ) = 20/2 = 10.
T′ = 2π/ω′ = 6.283/19.97 = 0.315 s.
λ = γT′ = 1 × 0.315 = 0.315, so each amplitude is e^(−0.315) ≈ 0.73 of the previous one.
Relaxation time τ = 1/(2γ) = 0.5 s; the amplitude falls to 1/e (about 37%) in 1 s.

**Conclusion:** Damping lowers the frequency slightly and makes the amplitude decay exponentially in the underdamped case, while critical and heavy damping prevent oscillation altogether. The given oscillator is lightly damped with Q = 10.

### Quiz

Q: A 0.5 kg mass on a spring of force constant 200 N/m oscillates. Its angular frequency is
A) 400 rad/s
B) 20 rad/s
C) 10 rad/s
D) 100 rad/s
ANS: B
EXP: ω = √(k/m) = √(200/0.5) = √400 = 20 rad/s.

Q: In SHM, kinetic energy equals potential energy at a displacement of
A) A/2
B) A
C) zero
D) A/√2
ANS: D
EXP: ½k(A² − x²) = ½kx² gives x² = A²/2, so x = A/√2.

Q: A damped oscillator returns to equilibrium in the shortest time without oscillating when it is
A) critically damped
B) underdamped
C) overdamped
D) undamped
ANS: A
EXP: Critical damping (γ = ω₀) gives the quickest non-oscillatory return, which is why shock absorbers are designed near it.

Q: For a material with Y = 2.0 × 10¹¹ Pa and η = 0.8 × 10¹¹ Pa, Poisson's ratio is
A) 0.5
B) 0.3
C) 0.25
D) 0.2
ANS: C
EXP: Y = 2η(1 + σ) gives 1 + σ = 2.0/1.6 = 1.25, so σ = 0.25.

Q: The depression of a cantilever loaded at its free end is proportional to
A) L
B) L²
C) L⁴
D) L³
ANS: D
EXP: δ = WL³/(3YI_g), so the depression varies as the cube of the length.

Q: The geometrical moment of inertia of a rectangular beam of breadth b and depth d about its neutral axis is
A) bd³/12
B) b³d/12
C) bd²/6
D) bd/12
ANS: A
EXP: I_g = bd³/12; because depth appears as a cube, deep beams resist bending much better.
