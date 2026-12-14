/* Class 11 Physics: one step-by-step animation per chapter (viewBox 360 × 220) */
(function () {
  const { T, L, C, R, P, Ar, G, poly, seg, ease, lerp, cl, INK, MU, BL, OR, GR, PK, PU, TE, RD, YE, LI } = AN;
  const A = window.ANIMS = window.ANIMS || {};
  const lab = (x, y, s, c = INK, sz = 12) => T(x, y, s, { sz, c });
  const ground = (y = 190) => L(10, y, 350, y, { c: MU, w: 2 });

  A['units-and-measurement'] = { title: 'Reading a vernier calliper', steps: [
    { c: 'The main scale reads in millimetres. The zero of the sliding vernier is just past 2.3 cm, so the main scale reading is 23 mm.', d: 4500, f: (t) => vern(ease(t), 0) },
    { c: 'Find the vernier mark that lines up exactly with a main-scale mark: the 4th. Least count 0.1 mm, so reading = 23 + 4 × 0.1 = 23.4 mm.', d: 5000, f: (t) => vern(1, ease(t)) }] };
  function vern(a, b) { let o = R(20, 60, 320, 40, { f: '#f1f3f5', c: INK }); for (let i = 0; i <= 30; i++) o += L(30 + i * 10, 100, 30 + i * 10, i % 10 === 0 ? 80 : i % 5 === 0 ? 86 : 90, { w: 1.2 }) + (i % 10 === 0 ? T(30 + i * 10, 76, i / 10, { sz: 11 }) : '');
    const x0 = 30 + 23.4 * 10 * a; o += R(x0 - 10, 100, 110, 34, { f: '#d0ebff', c: BL }); for (let j = 0; j <= 10; j++) o += L(x0 + j * 9, 100, x0 + j * 9, j % 5 === 0 ? 120 : 114, { c: j === 4 && b > .5 ? RD : BL, w: j === 4 && b > .5 ? 2.5 : 1.2 });
    return o + lab(180, 160, b > .9 ? 'reading = 23.4 mm' : 'main scale: 23 mm', b > .9 ? GR : INK, 14) + lab(180, 40, 'main scale (cm)', MU, 11) }

  A['motion-in-a-straight-line'] = { title: 'Uniform acceleration and its v–t graph', steps: [
    { c: 'A car starts from rest and speeds up at a constant rate: it covers more distance in each second.', d: 5000, f: (t) => car(t) },
    { c: 'Its velocity–time graph is a straight line; the area under the line is the distance travelled: s = ½at².', d: 5000, f: (t) => vtg(t) }] };
  function car(t) { const x = 30 + 260 * t * t; let o = ground(150); for (let i = 0; i <= 4; i++) { const tt = i / 4; o += L(30 + 260 * tt * tt, 152, 30 + 260 * tt * tt, 165, { c: OR, w: 2, op: t >= tt ? 1 : .2 }) + T(30 + 260 * tt * tt, 180, i + ' s', { sz: 10, op: t >= tt ? 1 : .2 }) }
    return o + R(x - 20, 120, 44, 22, { rx: 6, f: BL }) + C(x - 10, 144, 6, { f: INK }) + C(x + 14, 144, 6, { f: INK }) + lab(180, 40, 'equal time steps, growing gaps', INK, 13) }
  function vtg(t) { const sx = (x) => 40 + x * 70, sy = (v) => 190 - v * 15; let o = L(40, 190, 340, 190, { c: MU }) + L(40, 20, 40, 190, { c: MU });
    const T1 = 4 * t; o += P(`M${sx(0)} ${sy(0)}L${sx(T1)} ${sy(2.5 * T1)}L${sx(T1)} ${sy(0)}Z`, { f: '#d0ebff', c: 'none' }) + L(sx(0), sy(0), sx(T1), sy(2.5 * T1), { c: BL, w: 3 });
    return o + lab(sx(T1) + 30, sy(2.5 * T1), `s = ${(1.25 * T1 * T1).toFixed(1)} m`, BL, 12) + lab(190, 210, 'time →', MU, 11) + lab(70, 30, 'velocity', MU, 11) }

  A['motion-in-a-plane'] = { title: 'A projectile is two motions at once', steps: [
    { c: 'Launch a ball at 45°. Its shadow on the ground moves at constant speed (no horizontal force).', d: 5000, f: (t) => proj(t, 0) },
    { c: 'Its shadow on the wall moves up and down like a ball thrown straight up. Put the two together and you get a parabola.', d: 5000, f: (t) => proj(t, 1) }] };
  function proj(t, w) { const X = (u) => 40 + 260 * u, Y = (u) => 190 - 600 * (u - u * u) * .25; let o = ground() + L(20, 20, 20, 190, { c: MU, w: 2 }); const pts = []; for (let u = 0; u <= t; u += .02) pts.push([X(u), Y(u)]);
    if (pts.length > 1) o += P('M' + pts.map((p) => p.map((v) => v.toFixed(1)).join(' ')).join('L'), { c: MU, w: 1.5, dash: '4 3' });
    o += C(X(t), Y(t), 8, { f: OR }) + C(X(t), 194, 4, { f: BL }) + Ar(X(t), Y(t), X(t) + 30, Y(t), { c: BL, w: 2 });
    if (w) o += C(20, Y(t), 6, { f: GR }) + Ar(X(t), Y(t), X(t), Y(t) - 40 * (1 - 2 * t), { c: GR, w: 2 });
    return o + lab(260, 40, w ? 'vertical: up then down' : 'horizontal: steady', w ? GR : BL, 13) }

  A['laws-of-motion'] = { title: 'Action and reaction, and friction', steps: [
    { c: 'A skater pushes a wall. The wall pushes back with an equal and opposite force, so the skater moves away (third law).', d: 4500, f: (t) => { const x = lerp(250, 120, ease(seg(t, .3, 1))); return R(290, 40, 20, 150, { f: '#adb5bd' }) + C(x, 120, 14, { f: BL }) + L(x, 134, x, 175, { c: BL, w: 4 }) + (t < .35 ? Ar(x + 14, 120, 290, 120, { c: OR, w: 3 }) + Ar(290, 132, x + 14, 132, { c: RD, w: 3 }) : '') + ground() + lab(180, 30, 'equal and opposite, on different bodies', INK, 12) } },
    { c: 'Push a box gently: static friction matches your push and nothing moves. Push harder than μ_sN and it starts sliding; then a smaller kinetic friction acts.', d: 5500, f: (t) => { const F = lerp(5, 40, ease(t)), moving = F > 28, x = moving ? 160 + (F - 28) * 6 : 160; return ground() + R(x - 30, 140, 60, 50, { f: OR, op: .4, c: OR }) + Ar(x - 80, 165, x - 80 + F * 1.5, 165, { c: BL, w: 3 }) + Ar(x + 30, 185, x + 30 + 0, 185) + Ar(x + 10, 192, x + 10 - Math.min(F, moving ? 22 : F) * 1.5, 192, { c: RD, w: 3 }) + lab(180, 40, moving ? 'sliding: kinetic friction' : 'static friction = push', moving ? RD : GR, 13) + lab(x - 70, 155, 'push', BL, 11) } }] };

  A['work-energy-and-power'] = { title: 'Energy swaps in a pendulum', steps: [
    { c: 'At the ends of the swing the bob stops for a moment: all its energy is potential. At the bottom it is moving fastest: all kinetic. The total stays the same.', d: 6000, f: (t) => { const th = .8 * Math.cos(t * 6.28 * 1.5), x = 180 + 120 * Math.sin(th), y = 30 + 120 * Math.cos(th), pe = 1 - Math.cos(th), pf = pe / (1 - Math.cos(.8));
      return L(180, 30, x, y, { w: 2 }) + C(x, y, 12, { f: OR }) + R(30, 190 - 100 * pf, 30, 100 * pf, { f: BL }) + R(70, 190 - 100 * (1 - pf), 30, 100 * (1 - pf), { f: GR }) + lab(45, 205, 'PE', BL, 11) + lab(85, 205, 'KE', GR, 11) + R(300, 90, 30, 100, { f: PU, op: .6 }) + lab(315, 205, 'total', PU, 11) } }] };

  A['system-of-particles-and-rotational-motion'] = { title: 'Conservation of angular momentum', steps: [
    { c: 'A skater spins with arms out: large moment of inertia, slow spin.', d: 4000, f: (t) => skate(t, 70, 1) },
    { c: 'She pulls her arms in: I gets smaller, so ω must get bigger to keep L = Iω constant. She spins faster.', d: 5000, f: (t) => skate(t, lerp(70, 25, ease(t)), lerp(1, 3, ease(t))) }] };
  function skate(t, r, w) { const a = t * 6.28 * w; return C(180, 110, 14, { f: BL }) + L(180, 124, 180, 180, { c: BL, w: 5 }) + L(180 - r * Math.cos(a), 110 - r * Math.sin(a) * .3, 180 + r * Math.cos(a), 110 + r * Math.sin(a) * .3, { c: OR, w: 4 }) + C(180 - r * Math.cos(a), 110 - r * Math.sin(a) * .3, 6, { f: OR }) + C(180 + r * Math.cos(a), 110 + r * Math.sin(a) * .3, 6, { f: OR }) + lab(180, 205, `I ${r > 50 ? 'large' : 'small'} → ω ${w > 2 ? 'large' : 'small'}`, INK, 13) }

  A['gravitation'] = { title: 'Kepler’s second law', steps: [
    { c: 'The planet moves on an ellipse with the Sun at one focus. Near the Sun it speeds up; far away it slows down.', d: 6000, f: (t) => orbit(t, false) },
    { c: 'In equal times the line to the Sun sweeps equal areas: the short fat sector near the Sun equals the long thin one far away.', d: 5000, f: (t) => orbit(1, true) }] };
  function orbit(t, show) { const a = 140, b = 80, c = Math.sqrt(a * a - b * b), cx = 180, cy = 110, sx = cx + c; let o = P(`M${cx - a} ${cy}A${a} ${b} 0 1 0 ${cx + a} ${cy}A${a} ${b} 0 1 0 ${cx - a} ${cy}`, { c: MU, w: 1.5 }) + C(sx, cy, 12, { f: YE });
    const pos = (M) => { let E = M; for (let i = 0; i < 8; i++) E = M + .79 * Math.sin(E); return [cx + a * Math.cos(E), cy + b * Math.sin(E)] }; const e = c / a;
    const posE = (M) => { let E = M; for (let i = 0; i < 10; i++) E = M + e * Math.sin(E); return [cx + a * Math.cos(E), cy + b * Math.sin(E)] };
    if (show) { [[ -.35, .35, BL], [Math.PI - .35, Math.PI + .35, OR]].forEach(([m1, m2, col]) => { let d = `M${sx} ${cy}`; for (let m = m1; m <= m2 + 1e-6; m += .05) { const p = posE(m); d += `L${p[0].toFixed(1)} ${p[1].toFixed(1)}` } o += P(d + 'Z', { f: col, op: .3, c: col }) }); o += lab(180, 210, 'equal areas, equal times', INK, 13) }
    const p = posE(t * 6.28 * 2); return o + C(p[0], p[1], 7, { f: BL }) }

  A['mechanical-properties-of-solids'] = { title: 'Stretching a wire', steps: [
    { c: 'Hang more weight: within the elastic limit the extension grows in proportion to the load (Hooke’s law). Remove it and the wire returns.', d: 5000, f: (t) => wire(t * .6) },
    { c: 'Beyond the elastic limit the wire stretches a lot for little extra load and stays stretched; finally it breaks.', d: 5000, f: (t) => wire(.6 + .4 * t) }] };
  function wire(k) { const ext = k < .6 ? k * 50 : 30 + (k - .6) * 250, broken = k > .97; let o = L(40, 20, 140, 20, { w: 4 }) + L(90, 20, 90, broken ? 90 : 80 + ext, { c: OR, w: 2 }) + (broken ? '' : R(75, 80 + ext, 30, 24, { f: MU }));
    const sx = (s) => 200 + s * 1.2, sy = (l) => 190 - l * 150; const pts = []; for (let i = 0; i <= 40 * k; i++) { const kk = i / 40, e = kk < .6 ? kk * 50 : 30 + (kk - .6) * 250, l = kk < .6 ? kk / .6 * .8 : .8 + (kk - .6) * .4; pts.push([sx(e), sy(l)]) }
    if (pts.length > 1) o += P('M' + pts.map((p) => p.map((v) => v.toFixed(1)).join(' ')).join('L'), { c: BL, w: 3 });
    return o + L(200, 190, 340, 190, { c: MU }) + L(200, 30, 200, 190, { c: MU }) + lab(270, 208, 'extension', MU, 11) + lab(220, 30, 'load', MU, 11) + (broken ? lab(90, 150, 'snap!', RD, 14) : '') }

  A['mechanical-properties-of-fluids'] = { title: 'Continuity and Bernoulli in a pipe', steps: [
    { c: 'The same volume of water passes every section each second. Where the pipe narrows, the water must move faster (A₁v₁ = A₂v₂).', d: 6000, f: (t) => pipe(t, 0) },
    { c: 'Pressure gauges show lower pressure in the narrow part, where the water is fastest: Bernoulli’s principle.', d: 5000, f: (t) => pipe(t, 1) }] };
  function pipe(t, g) { let o = P('M10 60H130L200 90H350M10 160H130L200 130H350', { w: 2.5 }); for (let i = 0; i < 12; i++) { const u = (t * 2 + i / 12) % 1, x = 10 + u * 340, wide = x < 130, y = 110 + (i % 3 - 1) * (wide ? 30 : 12); o += C(x < 130 ? 10 + u * 340 * .6 : x, y, 4, { f: BL }) }
    if (g) o += R(60, 20, 10, 40, { f: '#d0ebff', c: INK }) + R(60, 20, 10, 40 * 0) + R(60, 60 - 34, 10, 34, { f: BL }) + R(270, 50, 10, 40, { f: '#d0ebff', c: INK }) + R(270, 90 - 12, 10, 12, { f: BL }) + lab(65, 14, 'high P', BL, 11) + lab(275, 44, 'low P', BL, 11);
    return o + lab(70, 200, 'wide: slow', INK, 12) + lab(275, 200, 'narrow: fast', INK, 12) }

  A['thermal-properties-of-matter'] = { title: 'Heating ice to steam', steps: [
    { c: 'Heat ice from −20 °C: its temperature rises, then stays at 0 °C while it melts (latent heat of fusion).', d: 5000, f: (t) => heat(t * .45) },
    { c: 'The water warms to 100 °C, then the temperature stays flat again for a long time while it boils (latent heat of vaporisation is much larger).', d: 6000, f: (t) => heat(.45 + .55 * t) }] };
  function heat(k) { const segs = [[0, -20], [.05, 0], [.17, 0], [.3, 100], [.92, 100], [1, 120]], sx = (u) => 40 + u * 290, sy = (T2) => 180 - (T2 + 20) * 1.1; const pts = [];
    for (let i = 0; i < segs.length - 1; i++) { const [u1, t1] = segs[i], [u2, t2] = segs[i + 1]; if (k <= u1) break; const ue = Math.min(k, u2); pts.push([sx(u1), sy(t1)], [sx(ue), sy(t1 + (t2 - t1) * (ue - u1) / (u2 - u1))]) }
    let o = L(40, 180, 340, 180, { c: MU }) + L(40, 20, 40, 190, { c: MU }) + L(40, sy(0), 340, sy(0), { c: LI, dash: '4 3' }) + L(40, sy(100), 340, sy(100), { c: LI, dash: '4 3' }) + T(28, sy(0) + 4, '0', { sz: 10 }) + T(24, sy(100) + 4, '100', { sz: 10 });
    if (pts.length > 1) o += P('M' + pts.map((p) => p.map((v) => v.toFixed(1)).join(' ')).join('L'), { c: RD, w: 3 });
    return o + lab(110, sy(0) - 8, k > .05 ? 'melting' : '', BL, 11) + lab(240, sy(100) - 8, k > .3 ? 'boiling' : '', OR, 11) + lab(190, 205, 'heat supplied →', MU, 11) }

  A['thermodynamics'] = { title: 'Heat engine', steps: [
    { c: 'An engine takes heat Q₁ from a hot source, turns part of it into work W, and must reject the rest Q₂ to a cold sink.', d: 5500, f: (t) => eng(t, 1000, 600) },
    { c: 'Even the ideal Carnot engine between 500 K and 300 K can turn only 40% of the heat into work: η = 1 − T₂/T₁.', d: 5000, f: (t) => eng(t, 1000, 600, true) }] };
  function eng(t, q1, q2, carnot) { const k = (t * 1.5) % 1; let o = R(110, 10, 140, 34, { rx: 6, f: RD, op: .7 }) + lab(180, 32, carnot ? 'hot source 500 K' : 'hot source', '#fff', 12) + C(180, 110, 34, { f: '#e9ecef', c: INK, w: 2 }) + lab(180, 115, 'engine', INK, 12) + R(110, 176, 140, 34, { rx: 6, f: BL, op: .7 }) + lab(180, 198, carnot ? 'cold sink 300 K' : 'cold sink', '#fff', 12);
    o += Ar(180, 46, 180, 74, { c: RD, w: 10 * q1 / 1000 }) + Ar(180, 146, 180, 174, { c: BL, w: 10 * q2 / 1000 }) + Ar(216, 110, 320, 110, { c: GR, w: 10 * (q1 - q2) / 1000 }) + lab(150, 64, 'Q₁', RD, 12) + lab(150, 164, 'Q₂', BL, 12) + lab(290, 98, 'W', GR, 13);
    return o + C(180 + 30 * Math.cos(k * 6.28), 110 + 30 * Math.sin(k * 6.28), 4, { f: OR }) + (carnot ? lab(60, 110, 'η = 40%', GR, 14) : '') }

  A['kinetic-theory'] = { title: 'Gas molecules and temperature', steps: [
    { c: 'Gas molecules fly about at random and hit the walls; those hits are the pressure.', d: 5000, f: (t) => gas(t, 1) },
    { c: 'Heat the gas: molecules move faster (average KE ∝ T), hit the walls harder and more often, so the pressure rises.', d: 5000, f: (t) => gas(t, 2.2) }] };
  function gas(t, s) { let o = R(70, 30, 220, 160, { c: INK, w: 2.5 }); const rn = AN.rng(5);
    for (let i = 0; i < 14; i++) { const x0 = rn() * 200, y0 = rn() * 140, vx = (rn() - .5) * 400 * s, vy = (rn() - .5) * 400 * s; let x = (x0 + vx * t) % 400, y = (y0 + vy * t) % 280; if (x < 0) x += 400; if (y < 0) y += 280; if (x > 200) x = 400 - x; if (y > 140) y = 280 - y; o += C(80 + x, 40 + y, 5, { f: s > 1.5 ? RD : BL }) }
    return o + lab(180, 212, s > 1.5 ? 'hotter: faster, more pressure' : 'random motion', INK, 13) }

  A['oscillations'] = { title: 'Simple harmonic motion of a spring', steps: [
    { c: 'Pull the mass and let go. The spring force always points back to the centre, so the mass oscillates. Its position traces a sine curve in time.', d: 6000, f: (t) => spring(t) }] };
  function spring(t) { const w = 6.28 * 2, x = 60 * Math.cos(w * t), cx = 120 + x; let d = 'M20 110'; for (let i = 1; i <= 12; i++) d += `L${20 + (cx - 40) * i / 12} ${110 + (i % 2 ? -10 : 10)}`; d += `L${cx - 20} 110`;
    let o = L(20, 70, 20, 150, { w: 4 }) + P(d, { c: MU, w: 2 }) + R(cx - 20, 92, 40, 36, { f: BL, rx: 4 }) + L(20, 135, 230, 135, { c: LI }) + Ar(cx, 145, cx - x * .6, 145, { c: RD, w: 2 });
    const pts = []; for (let s = 0; s <= t; s += .01) pts.push([240 + 60 * Math.cos(w * s) * .6, 20 + s * 180]); if (pts.length > 1) o += P('M' + pts.map((p) => p.map((v) => v.toFixed(1)).join(' ')).join('L'), { c: OR, w: 2 });
    return o + lab(150, 30, 'force toward centre', RD, 12) + lab(300, 210, 'x vs time ↓', OR, 11) }

  A['waves'] = { title: 'Standing wave on a string', steps: [
    { c: 'Two waves travel in opposite directions along a string fixed at both ends.', d: 5000, f: (t) => stand(t, false) },
    { c: 'They add up to a standing wave: nodes never move, antinodes swing the most. The string vibrates in loops, λ/2 long each.', d: 5000, f: (t) => stand(t, true) }] };
  function stand(t, sum) { const k = 2 * Math.PI / 160, w = t * 20; let a = 'M20 110', b = a, s = a; for (let x = 20; x <= 340; x += 4) { const u = x - 20; const y1 = 30 * Math.sin(k * u - w), y2 = 30 * Math.sin(k * u + w); a += `L${x} ${(110 - y1).toFixed(1)}`; b += `L${x} ${(110 - y2).toFixed(1)}`; s += `L${x} ${(110 - y1 - y2).toFixed(1)}` }
    let o = L(20, 110, 340, 110, { c: LI }); if (!sum) o += P(a, { c: BL, w: 2 }) + P(b, { c: OR, w: 2 }); else o += P(s, { c: PU, w: 3 }) + [20, 100, 180, 260, 340].map((x) => C(x, 110, 4, { f: INK }) + T(x, 130, 'N', { sz: 11 })).join('');
    return o + C(20, 110, 5, { f: INK }) + C(340, 110, 5, { f: INK }) }
})();
