# Mathematics III: Coordinate Geometry, Vectors and 3D

Coordinate geometry, vectors and three-dimensional geometry together give about a quarter of JEE Main mathematics; 3D geometry alone was the most-asked maths chapter across the 2025 shifts (35 questions) and vector algebra had 22. Many questions combine a line, a plane and a vector product, so learn the formulas side by side.

## Points and Straight Lines

- **Distance** √[(x₂ − x₁)² + (y₂ − y₁)²]; **section formula** (internal, m:n) ((mx₂ + nx₁)/(m + n), …); midpoint; centroid ((x₁ + x₂ + x₃)/3, …); **incentre** (ax₁ + bx₂ + cx₃)/(a + b + c) where a, b, c are opposite sides.
- **Area of a triangle** = ½|x₁(y₂ − y₃) + x₂(y₃ − y₁) + x₃(y₁ − y₂)|.
- **Slope** m = tan θ = (y₂ − y₁)/(x₂ − x₁). Parallel lines m₁ = m₂; perpendicular m₁m₂ = −1. Angle between lines tan θ = |(m₁ − m₂)/(1 + m₁m₂)|.
- **Forms:** slope-intercept y = mx + c; point-slope y − y₁ = m(x − x₁); two-point; intercept x/a + y/b = 1; **normal form** x cos α + y sin α = p; general ax + by + c = 0 (slope −a/b).
- **Distance from a point** to ax + by + c = 0: |ax₁ + by₁ + c|/√(a² + b²). Between parallel lines: |c₁ − c₂|/√(a² + b²).
- **Foot of the perpendicular and image:** (x − x₁)/a = (y − y₁)/b = −(ax₁ + by₁ + c)/(a² + b²) for the foot; replace with −2(…) for the image.
- **Family of lines** through the intersection of L₁ = 0 and L₂ = 0: L₁ + λL₂ = 0. Concurrency of three lines: determinant of coefficients = 0.
- **Angle bisectors:** (a₁x + b₁y + c₁)/√(a₁² + b₁²) = ±(a₂x + b₂y + c₂)/√(a₂² + b₂²).
- **Pair of straight lines** ax² + 2hxy + by² = 0 through the origin; angle tan θ = 2√(h² − ab)/|a + b|; perpendicular if a + b = 0.
- **Locus:** let the moving point be (h, k), write the condition, eliminate the parameter, replace h, k by x, y.

!!! note "Asked in past papers"
    Image of a point in a line, orthocentre or circumcentre from equations of sides, reflection of a ray, area of a triangle formed by lines, and locus questions are standard in JEE Main.

## Circles

- **Standard forms:** (x − h)² + (y − k)² = r²; general x² + y² + 2gx + 2fy + c = 0 with centre (−g, −f) and radius √(g² + f² − c). Diameter form (x − x₁)(x − x₂) + (y − y₁)(y − y₂) = 0.
- **Position of a point:** S₁ = x₁² + y₁² + 2gx₁ + 2fy₁ + c; < 0 inside, = 0 on, > 0 outside. Length of tangent from outside = √S₁.
- **Tangent** at (x₁, y₁): xx₁ + yy₁ + g(x + x₁) + f(y + y₁) + c = 0 (T = 0). Line y = mx + c touches x² + y² = a² if **c² = a²(1 + m²)**.
- **Chord with given midpoint:** T = S₁. **Chord of contact** from an external point: T = 0. **Normal** passes through the centre.
- **Two circles** (centres distance d, radii r₁, r₂): d > r₁ + r₂ separate (4 common tangents); d = r₁ + r₂ touch externally (3); |r₁ − r₂| < d < r₁ + r₂ intersect (2); d = |r₁ − r₂| touch internally (1); d < |r₁ − r₂| one inside the other (0).
- **Radical axis** S₁ − S₂ = 0; **orthogonal circles** 2g₁g₂ + 2f₁f₂ = c₁ + c₂. Family through intersections S₁ + λS₂ = 0 or S + λL = 0.

!!! note "Asked in past papers"
    Tangent and normal conditions, the number of common tangents, the circle through the intersection of a circle and a line meeting a condition, chord length (2√(r² − p²)), and minimum distance from a point to a circle are typical.

## Conic Sections: Parabola, Ellipse and Hyperbola

| | Parabola y² = 4ax | Ellipse x²/a² + y²/b² = 1 (a > b) | Hyperbola x²/a² − y²/b² = 1 |
|---|---|---|---|
| Eccentricity | e = 1 | e < 1, b² = a²(1 − e²) | e > 1, b² = a²(e² − 1) |
| Foci | (a, 0) | (±ae, 0) | (±ae, 0) |
| Directrix | x = −a | x = ±a/e | x = ±a/e |
| Latus rectum | 4a | 2b²/a | 2b²/a |
| Parametric point | (at², 2at) | (a cos θ, b sin θ) | (a sec θ, b tan θ) |
| Tangent with slope m | y = mx + a/m | y = mx ± √(a²m² + b²) | y = mx ± √(a²m² − b²) |
| Tangent at (x₁, y₁) | yy₁ = 2a(x + x₁) | xx₁/a² + yy₁/b² = 1 | xx₁/a² − yy₁/b² = 1 |

- **Focal properties:** for an ellipse, SP + S′P = 2a; for a hyperbola, |SP − S′P| = 2a. Focal distance of a point on a parabola = x + a.
- **Parabola facts:** focal chord with ends t₁, t₂ has t₁t₂ = −1; normal at t: y = −tx + 2at + at³; tangents at the ends of a focal chord meet at right angles on the directrix.
- **Hyperbola:** asymptotes y = ±(b/a)x; **rectangular hyperbola** a = b (e = √2), also xy = c².
- **Director circle** (locus of points from which perpendicular tangents are drawn): x² + y² = a² + b² (ellipse), a² − b² (hyperbola); the directrix for a parabola.
- **Auxiliary circle** of an ellipse x² + y² = a².
- Identify a conic from the general equation by completing squares; shift the origin to the centre or vertex.

!!! note "Asked in past papers"
    JEE Main asks eccentricity from given conditions, the length of a focal chord, tangents common to a parabola and circle, the locus of the midpoint of chords, area of a triangle formed by tangents, and normal-based problems.

## Vector Algebra: Products and Applications

- **Position vectors,** unit vector â = a/|a|; direction cosines l, m, n with l² + m² + n² = 1.
- **Section formula** (m:n internal) (mb + na)/(m + n). Points are collinear if AB = λAC.
- **Dot product** a·b = |a||b| cos θ = a₁b₁ + a₂b₂ + a₃b₃; projection of a on b = a·b/|b|. a·b = 0 ⇔ perpendicular.
- **Cross product** a × b = |a||b| sin θ n̂ (determinant form). Area of a parallelogram |a × b|; triangle ½|a × b|. a × b = 0 ⇔ parallel. b × a = −a × b.
- **Scalar triple product** [a b c] = a·(b × c) = volume of the parallelepiped; zero ⇔ coplanar. Tetrahedron volume = ⅙[a b c]. [a b c] = [b c a] = [c a b].
- **Vector triple product** a × (b × c) = (a·c)b − (a·b)c.
- **Useful results:** |a + b|² = |a|² + |b|² + 2a·b; (a × b)² + (a·b)² = |a|²|b|² (Lagrange's identity).
- **Work** = F·d; **torque** = r × F; moment of a force about a line.

!!! note "Asked in past papers"
    Expect finding a vector perpendicular to two vectors with a given magnitude, triple products with a parameter making vectors coplanar, |a + b| from given magnitudes and angles, and projection questions — often merged with 3D lines and planes.

## Three-Dimensional Geometry: Lines and Planes

- **Distance and section** as in 2D with a z term. Direction ratios a, b, c ∝ direction cosines; angle between lines cos θ = |l₁l₂ + m₁m₂ + n₁n₂|.
- **Line:** vector form r = a + λb; Cartesian (x − x₁)/a = (y − y₁)/b = (z − z₁)/c. Through two points: (x − x₁)/(x₂ − x₁) = …
- **Shortest distance between skew lines** r = a₁ + λb₁ and r = a₂ + μb₂: |(a₂ − a₁)·(b₁ × b₂)|/|b₁ × b₂|. For parallel lines |(a₂ − a₁) × b|/|b|. Lines intersect when the shortest distance is zero (and they are not parallel).
- **Plane:** r·n = d; ax + by + cz + d = 0 with normal (a, b, c); intercept form x/a + y/b + z/c = 1; through three points (determinant = 0); through the intersection of two planes P₁ + λP₂ = 0.
- **Distance from a point to a plane** |ax₁ + by₁ + cz₁ + d|/√(a² + b² + c²); between parallel planes |d₁ − d₂|/√(a² + b² + c²).
- **Angles:** between planes cos θ = |n₁·n₂|/(|n₁||n₂|); between a line and a plane sin φ = |b·n|/(|b||n|). Line ∥ plane when b·n = 0.
- **Foot of the perpendicular and image** of a point in a plane: (x − x₁)/a = (y − y₁)/b = (z − z₁)/c = −(ax₁ + by₁ + cz₁ + d)/(a² + b² + c²) (twice that for the image). For a line, take a general point on it and use perpendicularity.
- **Coplanar lines:** [a₂ − a₁, b₁, b₂] = 0.

!!! note "Asked in past papers"
    The most-asked JEE Main maths chapter in 2025. Standard items: shortest distance between skew lines, image of a point in a line or plane, the plane containing a line and a point, the angle between a line and a plane, and the point where a line meets a plane.
