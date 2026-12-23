"""IIT JAM Mathematics mock 2: 30 MCQ, 10 MSQ, 20 numerical (original). Writes tools/mocks/jam2_*.txt."""
import os, random
MK = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'mocks'); R = random.Random(77)
A1 = [  # 1 mark MCQ
 ('The limit of the sequence aₙ = (1 + 2/n)³ⁿ as n → ∞ is', 'e⁶', ['e⁵', 'e²', 'e³'], '(1 + 2/n)ⁿ → e², and the cube of this is e⁶.'),
 ('Which of the following series converges?', 'Σ 1/(n (ln n)²), n ≥ 2', ['Σ 1/(n ln n), n ≥ 2', 'Σ 1/√n, n ≥ 1', 'Σ n/(n + 1), n ≥ 1'], 'By the integral test ∫ dx/(x (ln x)²) = −1/ln x is finite. The integral of 1/(x ln x) is ln ln x, which is not. The other two diverge as a p-series and by the nth-term test.'),
 ('The radius of convergence of Σ (n!/nⁿ) xⁿ is', 'e', ['1/e', '1', '∞'], 'aₙ/aₙ₊₁ = (1 + 1/n)ⁿ → e.'),
 ('The number of generators of the cyclic group Z₂₄ is', '8', ['12', '6', '4'], 'It is φ(24) = 24 × 1/2 × 2/3 = 8.'),
 ('The order of the permutation (1 2 3)(4 5 6 7) in S₇ is', '12', ['7', '4', '24'], 'The order of disjoint cycles is the LCM of their lengths: lcm(3, 4) = 12.'),
 ('If T: R⁵ → R³ is a linear map onto R³, the dimension of its kernel is', '2', ['3', '0', '5'], 'Rank + nullity = 5 and the rank is 3.'),
 ('The value of the integral ∫₀¹ ∫ₓ¹ e^(y²) dy dx is', '(e − 1)/2', ['e − 1', 'e/2', '(e + 1)/2'], 'Change the order: ∫₀¹ ∫₀^y e^(y²) dx dy = ∫₀¹ y e^(y²) dy = (e − 1)/2.'),
 ('An integrating factor of the equation dy/dx + (2/x) y = x, x > 0, is', 'x²', ['2x', 'eˣ', '1/x²'], 'The factor is exp(∫ 2/x dx) = x².'),
 ('The divergence of the vector field F = (x²y, y²z, z²x) at (1, 1, 1) is', '6', ['3', '2', '0'], 'div F = 2xy + 2yz + 2zx = 6 at (1, 1, 1).'),
 ('The set {1/n : n = 1, 2, 3, …} as a subset of R is', 'neither open nor closed', ['open but not closed', 'closed but not open', 'both open and closed'], 'Its limit point 0 is missing, so it is not closed. No point has an interval around it inside the set, so it is not open.')]
A2 = [  # 2 mark MCQ
 ('Let aₙ₊₁ = √(6 + aₙ) with a₁ = 1. The limit of (aₙ) is', '3', ['2', '√6', '6'], 'The sequence increases and stays below 3. The limit L satisfies L² = L + 6, so L = 3.'),
 ('The value of lim (n→∞) (1/n) Σ (k from 1 to n) 1/(1 + (k/n)²) is', 'π/4', ['π/2', 'ln 2', '1/2'], 'It is a Riemann sum for ∫₀¹ dx/(1 + x²) = π/4.'),
 ('The sum of the series Σ n/3ⁿ, n from 1 to ∞, is', '3/4', ['1/2', '3/2', '2/3'], 'Σ nxⁿ = x/(1 − x)². With x = 1/3 this is (1/3)/(4/9) = 3/4.'),
 ('Let f(x, y) = x³ + y³ − 3xy. At the point (1, 1) the function has', 'a local minimum', ['a local maximum', 'a saddle point', 'no critical point'], 'Both first derivatives, 3x² − 3y and 3y² − 3x, vanish. fₓₓ = 6, f_yy = 6 and f_xy = −3, so the determinant is 36 − 9 = 27 > 0 with fₓₓ > 0.'),
 ('The rank of the matrix with rows (1, 2, 3), (2, 4, 6) and (1, 1, 1) is', '2', ['1', '3', '0'], 'The second row is twice the first. The first and third rows are independent.'),
 ('If the eigenvalues of a 3 × 3 matrix A are 1, 2 and 3, the trace of A² + A⁻¹ is', '95/6', ['14', '89/6', '101/6'], 'The eigenvalues of A² add to 1 + 4 + 9 = 14 and those of A⁻¹ to 1 + 1/2 + 1/3 = 11/6. The total is 84/6 + 11/6 = 95/6.'),
 ('The general solution of y″ − 4y′ + 4y = 0 is', '(c₁ + c₂x)e²ˣ', ['c₁e²ˣ + c₂e⁻²ˣ', '(c₁ + c₂x)e⁻²ˣ', 'c₁ cos 2x + c₂ sin 2x'], 'The auxiliary equation (m − 2)² = 0 has the double root 2.'),
 ('The orthogonal trajectories of the family y = cx² are', 'x² + 2y² = k', ['2x² + y² = k', 'x² − 2y² = k', 'xy = k'], 'For the family dy/dx = 2y/x. The trajectories satisfy dy/dx = −x/(2y), so 2y dy + x dx = 0 and x²/2 + y² = constant.'),
 ('The line integral of (2xy dx + x² dy) from (0, 0) to (2, 3) is', '12', ['6', '18', '9'], 'The field is the gradient of x²y, so the integral is 4 × 3 = 12 along any path.'),
 ('The surface area of the part of the cone z = √(x² + y²) with 0 ≤ z ≤ 1 is', 'π√2', ['π', '2π', 'π/√2'], 'dS = √(1 + zₓ² + z_y²) dA = √2 dA over the unit disc, which gives π√2.'),
 ('Let G be a group of order 15. Which statement is true?', 'G is cyclic', ['G has a trivial centre', 'G has no element of order 5', 'G has more than one subgroup of order 3'], 'By Sylow’s theorems the subgroups of order 3 and 5 are unique, hence normal, and G is Z₃ × Z₅, which is cyclic.'),
 ('The number of group homomorphisms from Z₁₂ to Z₁₈ is', '6', ['12', '3', '2'], 'The number is gcd(12, 18) = 6.'),
 ('The dimension of the space of 4 × 4 real symmetric matrices with trace zero is', '9', ['10', '6', '15'], 'Symmetric matrices have dimension 4 × 5/2 = 10. The trace condition removes 1.'),
 ('f(x) = x² sin(1/x) for x ≠ 0 and f(0) = 0. Which statement is true?', 'f is differentiable at 0 but f′ is not continuous at 0', ['f is not differentiable at 0', 'f′ is continuous at 0', 'f is not continuous at 0'], 'f′(0) = lim h sin(1/h) = 0. For x ≠ 0, f′(x) = 2x sin(1/x) − cos(1/x), which has no limit at 0.'),
 ('The volume inside x² + y² + z² = 4 and above z = 1 is', '5π/3', ['4π/3', '8π/3', '7π/3'], 'Volume = ∫₁² π(4 − z²) dz = π(4 − 7/3) = 5π/3.'),
 ('The curl of F = (y, z, x) is', '(−1, −1, −1)', ['(1, 1, 1)', '(0, 0, 0)', '(−1, 1, −1)'], 'curl F = (∂x/∂y − ∂z/∂z, ∂y/∂z − ∂x/∂x, ∂z/∂x − ∂y/∂y) with F = (y, z, x) gives (−1, −1, −1).'),
 ('A particular integral of y″ + y = eˣ is', 'eˣ/2', ['eˣ', 'x eˣ/2', '2eˣ'], 'Try Aeˣ: A + A = 1, so A = 1/2.'),
 ('If A is a real 3 × 3 matrix with A³ = I and A ≠ I, then', 'A has the eigenvalue 1', ['A is symmetric', 'det A = −1', 'the trace of A is 3'], 'A real 3 × 3 matrix has a real eigenvalue λ with λ³ = 1, so λ = 1. The other two are the complex cube roots of unity, which makes the trace 0 and det 1. A real symmetric matrix would then be I.'),
 ('The limit of (x²y)/(x⁴ + y²) as (x, y) → (0, 0)', 'does not exist', ['is 0', 'is 1/2', 'is 1'], 'Along y = 0 the value is 0. Along y = x² it is x⁴/(2x⁴) = 1/2. The two differ.'),
 ('The interval of convergence of Σ (x − 2)ⁿ/n, n ≥ 1, is', '[1, 3)', ['(1, 3)', '(1, 3]', '[1, 3]'], 'The radius is 1. At x = 3 the harmonic series diverges. At x = 1 the alternating series converges.')]
B = [  # 2 mark MSQ
 ('Which of the following statements about real sequences are true?', ['Every bounded monotone sequence converges', 'Every Cauchy sequence converges'], ['Every bounded sequence converges', 'If (aₙ²) converges then (aₙ) converges'], 'The first two follow from the completeness of R. The sequence (−1)ⁿ is bounded and its square converges, but it does not converge.'),
 ('Let A be an n × n real matrix. Which of the following always hold?', ['A and its transpose have the same eigenvalues', 'If A is skew-symmetric and n is odd, then det A = 0'], ['If A² = 0 then A = 0', 'If A is invertible then A + I is invertible'], 'det(A − λI) does not change under transpose. For odd n, det A = det(Aᵀ) = −det A. A matrix with a single 1 above the diagonal squares to 0. A = −I gives A + I = 0.'),
 ('Which of the following groups are cyclic?', ['Z₃ × Z₅', 'The group of units modulo 7'], ['Z₂ × Z₂', 'The group of units modulo 8'], 'Zₘ × Zₙ is cyclic only if gcd(m, n) = 1. The units modulo a prime form a cyclic group. The units modulo 8 are 1, 3, 5 and 7, and each has square 1.'),
 ('Which of the following series are convergent but not absolutely convergent?', ['Σ (−1)ⁿ/√n', 'Σ (−1)ⁿ/(n + 1)'], ['Σ (−1)ⁿ/n²', 'Σ (−1)ⁿ n/(n + 1)'], 'The first two satisfy the alternating series test, while Σ 1/√n and Σ 1/(n + 1) diverge. Σ 1/n² converges, so that series converges absolutely. The terms of the last do not tend to 0.'),
 ('For the equation y′ = y^(2/3) with y(0) = 0, which of the following are solutions on R?', ['y = 0', 'y = x³/27'], ['y = x³', 'y = x³/9'], 'For y = x³/27, y′ = x²/9 and y^(2/3) = x²/9. For y = x³, y′ = 3x² but y^(2/3) = x². For y = x³/9, y′ = x²/3 but y^(2/3) = x²/9^(2/3). The solution is not unique.'),
 ('Which of the following functions are uniformly continuous on (0, 1)?', ['√x', 'x sin(1/x)'], ['1/x', 'sin(1/x)'], 'A continuous function on (0, 1) is uniformly continuous exactly when it has finite limits at both ends. √x and x sin(1/x) do. 1/x is unbounded and sin(1/x) has no limit at 0.'),
 ('Let S = {(x, y, z) in R³ : x + y + z = 0}. Which of the following are correct?', ['S is a subspace of dimension 2', '{(1, −1, 0), (0, 1, −1)} is a basis of S', '(1, 1, 1) is orthogonal to every vector of S'], ['S contains the vector (1, 1, −1)'], 'One linear condition on R³ leaves dimension 2. The two listed vectors are independent and satisfy the equation. The dot product with (1, 1, 1) is x + y + z = 0. For (1, 1, −1) the sum is 1.'),
 ('Let f(x, y) = x² − y². Which of the following are correct?', ['(0, 0) is a saddle point', 'f is harmonic', 'The gradient at (1, 1) is (2, −2)'], ['f has a minimum on R²'], 'fₓₓ f_yy − f_xy² = −4 < 0. fₓₓ + f_yy = 2 − 2 = 0. ∇f = (2x, −2y). f takes values as low as we like along the y-axis.'),
 ('Let H be a subgroup of a finite group G. Which of the following are true?', ['The order of H divides the order of G', 'If the index of H in G is 2, H is normal'], ['If n divides |G|, G has a subgroup of order n', 'If H is abelian, H is normal in G'], 'The first is Lagrange’s theorem. For index 2 the left and right cosets agree. A₄ has order 12 but no subgroup of order 6. In S₃ the subgroup {e, (1 2)} is abelian and not normal.'),
 ('Which of the following improper integrals converge?', ['∫₁^∞ dx/x²', '∫₀¹ dx/√x', '∫₀^∞ e⁻ˣ x² dx'], ['∫₁^∞ dx/√x'], 'The values are 1, 2 and Γ(3) = 2. For the last, 2√x grows without limit.')]
C1 = [  # 1 mark numerical
 ('The value of lim (x→0) (sin 6x)/(tan 2x) is', 3, 'Both functions behave like their arguments near 0: 6x/2x = 3.'),
 ('The determinant of the matrix with rows (2, 1, 0), (1, 2, 1) and (0, 1, 2) is', 4, '2(4 − 1) − 1(2 − 0) = 6 − 2 = 4.'),
 ('The number of elements of order 2 in the group S₄ is', 9, 'Transpositions: 6. Products of two disjoint transpositions: 3. Total 9.'),
 ('The number of subgroups of Z₃₀ is', 8, 'A cyclic group has one subgroup for each divisor of its order. 30 has (1 + 1)³ = 8 divisors.'),
 ('The value of the double integral of xy over 0 ≤ x ≤ 2, 0 ≤ y ≤ 2 is', 4, '(∫₀² x dx)(∫₀² y dy) = 2 × 2 = 4.'),
 ('If y′ = 2xy and y(0) = 1, the value of ln y(3) is', 9, 'ln y = x², so ln y(3) = 9.'),
 ('The directional derivative of f = x² + y² + z² at (1, 2, 2) in the direction of (1, 2, 2) is', 6, '∇f = (2, 4, 4). The unit vector is (1, 2, 2)/3. The dot product is (2 + 8 + 8)/3 = 6.'),
 ('The nullity of the matrix with rows (1, 1, 1, 1) and (1, 2, 3, 4) is', 2, 'The rows are independent, so the rank is 2 and the nullity is 4 − 2 = 2.'),
 ('The coefficient of x⁴ in the Maclaurin series of 24 cos x is', 1, 'cos x = 1 − x²/2 + x⁴/24 − …, so the coefficient is 24/24 = 1.'),
 ('The sum of the series Σ 6/(n(n + 1)), n from 1 to ∞, is', 6, '1/(n(n + 1)) = 1/n − 1/(n + 1) has the sum 1, so the total is 6.')]
C2 = [  # 2 mark numerical
 ('Let A have rows (4, 1) and (2, 3). The larger eigenvalue of A is', 5, 'λ² − 7λ + 10 = 0 gives λ = 2 and 5.'),
 ('The maximum value of 3x + 4y on the circle x² + y² = 4 is', 10, 'By the Cauchy–Schwarz inequality the maximum is √(9 + 16) × 2 = 10.'),
 ('If y″ + 3y′ + 2y = 0, y(0) = 0 and y′(0) = 1, the value of 4y(ln 2) is', 1, 'y = e⁻ˣ − e⁻²ˣ. At x = ln 2 it is 1/2 − 1/4 = 1/4, so 4y = 1.'),
 ('The outward flux of F = (x, y, z) through the surface of the cube 0 ≤ x, y, z ≤ 2 is', 24, 'By the divergence theorem the flux is 3 × volume = 3 × 8 = 24.'),
 ('The number of elements of order 6 in Z₆ × Z₂ is', 6, 'Total 12 elements. An element (a, b) has order 6 if a has order 6 (2 choices, any b: 4 elements), or a has order 3 and b = 1 (2 elements). The total is 6.'),
 ('The value of ∫₀^∞ x³ e⁻ˣ dx is', 6, 'It is Γ(4) = 3! = 6.'),
 ('Let T: R³ → R³ be T(x, y, z) = (x + y, y + z, z + x). The determinant of T is', 2, 'The matrix has rows (1, 1, 0), (0, 1, 1) and (1, 0, 1). Its determinant is 1(1 − 0) − 1(0 − 1) = 2.'),
 ('The area enclosed by the curve r = 2 cos θ is kπ. The value of k is', 1, 'The curve is a circle of radius 1 centred at (1, 0), so its area is π.'),
 ('The value of lim (n→∞) n(√(n² + 8) − n) is', 4, 'Multiply by the conjugate: 8n/(√(n² + 8) + n) → 4.'),
 ('The length of the curve y = (2/3)x^(3/2) from x = 0 to x = 3 is L. The value of 3L is', 14, 'y′ = √x, so L = ∫₀³ √(1 + x) dx = (2/3)(8 − 1) = 14/3 and 3L = 14.')]
def mc(L, multi=False):
    out = ''
    for q, a, w, ex in L:
        a_ = a if multi else [a]; o = a_ + w; assert len(set(o)) == 4, q; R.shuffle(o); L_ = ''.join('ABCD'[i] for i, x in enumerate(o) if x in a_)
        out += f'Q: {q}\n' + ''.join(f'{"ABCD"[i]}) {x}\n' for i, x in enumerate(o)) + f'ANS: {"[" + L_ + "]" if multi else L_}\nEXP: {ex}\n\n'
    return out
def nu(L): return ''.join(f'Q: {q} ____.\nANS: {a}\nEXP: {ex}\n\n' for q, a, ex in L)
if __name__ == '__main__':
    for f, t in (('a1', mc(A1)), ('a2', mc(A2)), ('b', mc(B, True)), ('c1', nu(C1)), ('c2', nu(C2))): open(os.path.join(MK, f'jam2_{f}.txt'), 'w', encoding='utf-8').write(f'# IIT JAM Mathematics mock 2: {f}\n\n' + t)
    print('JAM 2:', len(A1), len(A2), len(B), len(C1), len(C2))
