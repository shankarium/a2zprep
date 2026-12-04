# NDA Mathematics III: Coordinate Geometry and Vectors

## Coordinate Geometry: Points and Straight Lines

- **Distance** between (x₁, y₁) and (x₂, y₂): √[(x₂ − x₁)² + (y₂ − y₁)²].
- **Section formula** (internal, ratio m : n): ((mx₂ + nx₁)/(m + n), (my₂ + ny₁)/(m + n)); external: replace + by − in numerator and denominator. Midpoint: ((x₁ + x₂)/2, (y₁ + y₂)/2).
- **Centroid** of a triangle: ((x₁ + x₂ + x₃)/3, (y₁ + y₂ + y₃)/3).
- **Slope** m = tan θ = (y₂ − y₁)/(x₂ − x₁). Parallel lines: m₁ = m₂. Perpendicular lines: m₁m₂ = −1.
- Angle between two lines: tan θ = |(m₁ − m₂)/(1 + m₁m₂)|.

| Form of a line | Equation |
|---|---|
| Slope–intercept | y = mx + c |
| Point–slope | y − y₁ = m(x − x₁) |
| Two-point | (y − y₁)/(y₂ − y₁) = (x − x₁)/(x₂ − x₁) |
| Intercept | x/a + y/b = 1 |
| Normal | x cos α + y sin α = p |
| General | ax + by + c = 0, slope −a/b |

- **Distance of a point** (x₁, y₁) from ax + by + c = 0: |ax₁ + by₁ + c| / √(a² + b²).
- **Distance between parallel lines** ax + by + c₁ = 0 and ax + by + c₂ = 0: |c₁ − c₂| / √(a² + b²).
- A line parallel to ax + by + c = 0 is ax + by + k = 0; a perpendicular line is bx − ay + k = 0.

!!! note "How NDA asks this"
    Distance and section formulae, the equation of a line through given conditions, angle between lines, distance of a point from a line, and conditions for lines to be parallel or perpendicular.


## Circles and Conic Sections

**Circle.** Centre (h, k), radius r: (x − h)² + (y − k)² = r². General form x² + y² + 2gx + 2fy + c = 0 has centre (−g, −f) and radius √(g² + f² − c).

- Tangent at (x₁, y₁) to x² + y² = a²: xx₁ + yy₁ = a².
- The line y = mx + c touches x² + y² = a² if c² = a²(1 + m²).

**Conics** (eccentricity e: parabola e = 1, ellipse e < 1, hyperbola e > 1):

| Curve | Standard equation | Key facts |
|---|---|---|
| Parabola | y² = 4ax | focus (a, 0); directrix x = −a; latus rectum 4a; axis y = 0 |
| Parabola | x² = 4ay | focus (0, a); directrix y = −a |
| Ellipse | x²/a² + y²/b² = 1 (a > b) | b² = a²(1 − e²); foci (±ae, 0); latus rectum 2b²/a; major axis 2a |
| Hyperbola | x²/a² − y²/b² = 1 | b² = a²(e² − 1); foci (±ae, 0); latus rectum 2b²/a |
| Rectangular hyperbola | x² − y² = a² or xy = c² | e = √2 |

!!! note "How NDA asks this"
    Centre and radius from the general equation, the condition for a line to touch a circle, focus, directrix, latus rectum and eccentricity of a parabola, ellipse or hyperbola. Bring the equation to standard form first by completing the square.


## Three-Dimensional Geometry

- Distance between (x₁, y₁, z₁) and (x₂, y₂, z₂): √[(x₂ − x₁)² + (y₂ − y₁)² + (z₂ − z₁)²].
- **Direction cosines** (l, m, n) of a line are the cosines of the angles it makes with the x, y and z axes; **l² + m² + n² = 1**. Direction ratios (a, b, c) are any numbers proportional to them: l = a/√(a² + b² + c²), and so on.
- Angle between two lines: cos θ = |l₁l₂ + m₁m₂ + n₁n₂|; perpendicular if a₁a₂ + b₁b₂ + c₁c₂ = 0; parallel if a₁/a₂ = b₁/b₂ = c₁/c₂.
- **Line** through (x₁, y₁, z₁) with direction ratios a, b, c: (x − x₁)/a = (y − y₁)/b = (z − z₁)/c.
- **Plane:** ax + by + cz + d = 0, where (a, b, c) are the direction ratios of the normal. Intercept form x/p + y/q + z/r = 1.
- Distance of a point from a plane: |ax₁ + by₁ + cz₁ + d| / √(a² + b² + c²).
- Angle between two planes = angle between their normals.
- **Sphere:** x² + y² + z² + 2ux + 2vy + 2wz + d = 0 has centre (−u, −v, −w) and radius √(u² + v² + w² − d).

!!! note "How NDA asks this"
    Direction cosines from direction ratios, angle between two lines or two planes, distance of a point from a plane, and the centre and radius of a sphere. This area and vector algebra together supply about ten questions a paper.


## Vector Algebra

A vector has magnitude and direction. For **a** = a₁i + a₂j + a₃k: |**a**| = √(a₁² + a₂² + a₃²) and the unit vector is **a**/|**a**|.

**Dot (scalar) product:** **a**·**b** = |**a**||**b**| cos θ = a₁b₁ + a₂b₂ + a₃b₃.

- **a**·**b** = 0 ⇔ perpendicular; i·i = j·j = k·k = 1 and i·j = 0.
- Projection of **a** on **b** = (**a**·**b**)/|**b**|.
- Work done = **F**·**d**.

**Cross (vector) product:** **a** × **b** = |**a**||**b**| sin θ **n̂**, a vector perpendicular to both.

- **a** × **b** = −(**b** × **a**); **a** × **a** = **0**; **a** × **b** = **0** ⇔ parallel.
- i × j = k, j × k = i, k × i = j (cyclic order).
- Computed as the determinant |i j k; a₁ a₂ a₃; b₁ b₂ b₃|.
- **Area of a parallelogram** with sides **a**, **b** = |**a** × **b**|; area of a triangle = ½|**a** × **b**|.
- Moment (torque) = **r** × **F**.

**Scalar triple product** [**a b c**] = **a**·(**b** × **c**) = the determinant of their components = volume of the parallelepiped. Three vectors are **coplanar** ⇔ [**a b c**] = 0.

!!! tip "Quick checks"
    If |**a** + **b**| = |**a** − **b**|, then **a** ⊥ **b**. If **a** + **b** + **c** = **0** for unit vectors, then **a**·**b** + **b**·**c** + **c**·**a** = −3/2.

!!! note "How NDA asks this"
    Unit vectors, angle between two vectors, projection, perpendicularity (dot product 0), area of a triangle or parallelogram by the cross product, and coplanarity by the scalar triple product.
