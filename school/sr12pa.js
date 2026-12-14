/* Class 12 Physics: one step-by-step animation per chapter (viewBox 360 × 220) */
(function () {
  const { T, L, C, R, P, Ar, G, poly, seg, ease, lerp, cl, INK, MU, BL, OR, GR, PK, PU, TE, RD, YE, LI } = AN;
  const A = window.ANIMS = window.ANIMS || {};
  const q = (x, y, s, c, r = 13) => C(x, y, r, { f: c }) + T(x, y + 5, s, { c: '#fff', sz: 15 });
  const wave = (x0, x1, y, amp, k, ph, o = {}) => { let d = ''; for (let x = x0; x <= x1; x += 3) d += (d ? 'L' : 'M') + x + ' ' + (y - amp * Math.sin(k * (x - x0) - ph)).toFixed(1); return P(d, o) };
  const xs = (x0, y0, nx, ny, dx, dy, s = '×') => { let o = ''; for (let i = 0; i < nx; i++) for (let j = 0; j < ny; j++) o += T(x0 + i * dx, y0 + j * dy, s, { c: '#adb5bd', sz: 13, w: 400 }); return o };

  A['electric-charges-and-fields'] = { title: 'Force between charges and the field of a dipole', steps: [
    { c: 'Two like charges repel. Move them closer and the force grows as 1/r²: half the distance, four times the force.', d: 4500, f: (t) => { const r = lerp(200, 100, ease(seg(t, .1, .8))), x1 = 180 - r / 2, x2 = 180 + r / 2, F = 22 * (200 / r) ** 2 / 4;
      return q(x1, 110, '+', RD) + q(x2, 110, '+', RD) + Ar(x1 - 16, 110, x1 - 16 - F, 110, { c: OR, w: 3 }) + Ar(x2 + 16, 110, x2 + 16 + F, 110, { c: OR, w: 3 }) + T(180, 170, `r = ${(r / 50).toFixed(1)} units → F ∝ 1/r²`, { sz: 13 }) } },
    { c: 'A test charge near +q is pushed away along the field. The field E = F/q₀ points away from + and towards −.', d: 4000, f: (t) => { const x = lerp(150, 320, ease(t));
      let o = q(110, 110, '+', RD); for (let a = 0; a < 6.28; a += .785) o += Ar(110 + 20 * Math.cos(a), 110 + 20 * Math.sin(a), 110 + 70 * Math.cos(a), 110 + 70 * Math.sin(a), { c: BL, w: 1.6 });
      return o + C(x, 110, 6, { f: PK }) + T(x, 96, 'q₀', { sz: 12, c: PK }) } },
    { c: 'A dipole in a uniform field: equal and opposite forces make a couple, so it turns to line up with E. Torque τ = pE sin θ.', d: 5000, f: (t) => { const th = lerp(1.1, 0, ease(t)), cx = 180, cy = 115, a = 55;
      let o = ''; for (let y = 40; y <= 190; y += 30) o += Ar(30, y, 330, y, { c: LI, w: 1.4 });
      const x1 = cx - a * Math.cos(th), y1 = cy + a * Math.sin(th), x2 = cx + a * Math.cos(th), y2 = cy - a * Math.sin(th);
      return o + L(x1, y1, x2, y2, { w: 3 }) + q(x1, y1, '−', BL, 11) + q(x2, y2, '+', RD, 11) + Ar(x2, y2, x2 + 40, y2, { c: OR, w: 2.5 }) + Ar(x1, y1, x1 - 40, y1, { c: OR, w: 2.5 }) + T(180, 210, `θ = ${(th * 57.3).toFixed(0)}°, τ = pE sin θ`, { sz: 13 }) } }] };

  A['electrostatic-potential-and-capacitance'] = { title: 'Charging a capacitor', steps: [
    { c: 'Close the switch: electrons leave one plate and pile up on the other. Charge builds until the plate voltage equals the battery voltage.', d: 5000, f: (t) => { const k = ease(t), n = Math.round(k * 5);
      let o = R(120, 40, 10, 120, { f: RD }) + R(230, 40, 10, 120, { f: BL }) + P('M125 160V195H60V130M60 110V80H125M235 160V195H300V40H235', { w: 2 }) + L(45, 110, 75, 110, { w: 3 }) + L(52, 126, 68, 126, { w: 3 }) + T(30, 120, 'V', { sz: 13 });
      for (let i = 0; i < n; i++) o += T(110, 60 + i * 22, '+', { c: RD, sz: 16 }) + T(252, 60 + i * 22, '−', { c: BL, sz: 18 });
      for (let i = 0; i < n; i++) o += Ar(134, 60 + i * 22, 226, 60 + i * 22, { c: OR, w: 1.4, op: .8 });
      return o + T(180, 22, `Q = CV builds up: ${Math.round(k * 100)}%`, { sz: 13 }) } },
    { c: 'Move the plates closer: the same voltage now holds more charge, because C = ε₀A/d grows as d shrinks.', d: 4500, f: (t) => { const d = lerp(110, 50, ease(t)), x1 = 180 - d / 2, x2 = 180 + d / 2;
      return R(x1 - 10, 40, 10, 130, { f: RD }) + R(x2, 40, 10, 130, { f: BL }) + P(`M${x1 - 5} 180H${x2 + 5}`, { c: MU, w: 1 }) + T(180, 200, `d = ${(d / 50).toFixed(1)} mm   →   C = ε₀A/d = ${(110 / d).toFixed(1)} × C₀`, { sz: 13 }) } },
    { c: 'Slide in a dielectric: its molecules line up and weaken the field inside, so the capacitor holds K times as much charge.', d: 4500, f: (t) => { const x = lerp(-40, 150, ease(seg(t, 0, .7)));
      let o = R(130, 40, 10, 130, { f: RD }) + R(220, 40, 10, 130, { f: BL }) + R(x, 60, 60, 90, { f: YE, op: .35, c: OR });
      for (let i = 0; i < 3; i++) o += G(C(x + 18, 80 + i * 28, 6, { f: PK, op: .7 }) + C(x + 42, 80 + i * 28, 6, { f: BL, op: .7 }));
      return o + T(180, 205, t > .7 ? 'C becomes K × C₀' : 'dielectric slab', { sz: 13, c: t > .7 ? GR : INK }) } }] };

  A['current-electricity'] = { title: 'Drift of electrons and Kirchhoff’s junction rule', steps: [
    { c: 'Without a field electrons zig-zag at random. Switch on a field and each zig-zag shifts slowly the other way: that slow drift is the current.', d: 6000, f: (t) => { const rn = AN.rng(7); let o = R(20, 60, 320, 100, { rx: 40, f: '#eef2ff', c: BL });
      for (let i = 0; i < 9; i++) { const bx = 40 + rn() * 280, by = 75 + rn() * 70, ph = rn() * 6; const dx = 18 * Math.sin(t * 30 + ph) - 120 * t * (t > .3 ? 1 : 0) * .6, dy = 14 * Math.cos(t * 23 + ph);
        o += C(((bx + dx) % 300 + 300) % 300 + 30, by + dy, 5, { f: OR }); }
      return o + (t > .3 ? Ar(110, 40, 250, 40, { c: RD, w: 2.5 }) + T(180, 30, 'E (and current I)', { c: RD, sz: 12 }) + Ar(250, 185, 110, 185, { c: OR, w: 2.5 }) + T(180, 205, 'electrons drift', { c: OR, sz: 12 }) : T(180, 200, 'no field: no net flow', { sz: 13 })) } },
    { c: 'At a junction, current in = current out. 5 A comes in; 2 A and 3 A leave.', d: 4500, f: (t) => { const k = (t * 3) % 1;
      let o = L(30, 110, 180, 110, { w: 4 }) + L(180, 110, 320, 50, { w: 4 }) + L(180, 110, 320, 170, { w: 4 }) + C(180, 110, 7, { f: INK });
      for (let i = 0; i < 5; i++) o += C(30 + ((k + i / 5) % 1) * 150, 110, 4, { f: OR });
      for (let i = 0; i < 2; i++) { const u = (k + i / 2) % 1; o += C(180 + u * 140, 110 - u * 60, 4, { f: GR }) }
      for (let i = 0; i < 3; i++) { const u = (k + i / 3) % 1; o += C(180 + u * 140, 110 + u * 60, 4, { f: PU }) }
      return o + T(90, 95, '5 A', { sz: 14 }) + T(290, 45, '2 A', { sz: 14, c: GR }) + T(290, 195, '3 A', { sz: 14, c: PU }) + T(180, 210, 'ΣI_in = ΣI_out', { sz: 13 }) } }] };

  A['moving-charges-and-magnetism'] = { title: 'A charge circling in a magnetic field', steps: [
    { c: 'B points into the page. The force qv × B is always at right angles to the velocity, so the proton keeps turning and moves in a circle of radius r = mv/qB.', d: 6000, f: (t) => { const a = t * 6.28, cx = 180, cy = 110, r = 70, x = cx + r * Math.sin(a), y = cy - r * Math.cos(a);
      return xs(25, 25, 10, 7, 35, 30) + C(cx, cy, r, { c: OR, w: 1.5, dash: '4 4' }) + q(x, y, '+', RD, 10) + Ar(x, y, x + 40 * Math.cos(a), y + 40 * Math.sin(a), { c: BL, w: 2.5 }) + Ar(x, y, x + 32 * (cx - x) / r, y + 32 * (cy - y) / r, { c: GR, w: 2.5 }) + T(320, 210, 'v', { c: BL, sz: 13 }) + T(280, 210, 'F', { c: GR, sz: 13 }) } },
    { c: 'Double the speed and the circle doubles in radius, but each turn takes the same time T = 2πm/qB. A cyclotron relies on this.', d: 5000, f: (t) => { const a = t * 6.28; let o = xs(25, 25, 10, 7, 35, 30);
      [[35, BL], [70, PU]].forEach(([r, c]) => { const x = 180 + r * Math.sin(a), y = 110 - r * Math.cos(a); o += C(180, 110, r, { c, w: 1.5, dash: '4 4' }) + C(x, y, 7, { f: c }) });
      return o + T(180, 210, 'slow (blue) and fast (purple): same period', { sz: 12 }) } }] };

  A['magnetism-and-matter'] = { title: 'Domains line up in a ferromagnet', steps: [
    { c: 'Unmagnetised iron: tiny regions (domains) each point a different way, so they cancel.', d: 3500, f: () => { let o = ''; const rn = AN.rng(3); for (let i = 0; i < 5; i++) for (let j = 0; j < 3; j++) { const x = 60 + i * 60, y = 50 + j * 55, a = rn() * 6.28; o += R(x - 28, y - 25, 56, 50, { c: LI }) + Ar(x - 18 * Math.cos(a), y - 18 * Math.sin(a), x + 18 * Math.cos(a), y + 18 * Math.sin(a), { c: BL, w: 2.5 }) } return o + T(180, 212, 'net magnetisation ≈ 0', { sz: 13 }) } },
    { c: 'Apply a field B to the right: domains turn to line up, and the iron becomes a strong magnet. Heat it above the Curie point and the order is lost.', d: 5000, f: (t) => { let o = ''; const rn = AN.rng(3); for (let i = 0; i < 5; i++) for (let j = 0; j < 3; j++) { const x = 60 + i * 60, y = 50 + j * 55, a0 = rn() * 6.28, a = lerp(a0 > 3.14 ? a0 - 6.28 : a0, 0, ease(t)); o += R(x - 28, y - 25, 56, 50, { c: LI }) + Ar(x - 18 * Math.cos(a), y - 18 * Math.sin(a), x + 18 * Math.cos(a), y + 18 * Math.sin(a), { c: BL, w: 2.5 }) }
      return o + Ar(120, 210, 240, 210, { c: OR, w: 3 }) + T(260, 214, 'B', { c: OR, sz: 14 }) } }] };

  A['electromagnetic-induction'] = { title: 'Moving a magnet induces a current', steps: [
    { c: 'Push the magnet into the coil: the flux grows, the meter swings one way. The coil’s near face becomes N to push back (Lenz).', d: 4500, f: (t) => { const x = lerp(20, 140, ease(t));
      return coil() + R(x, 95, 90, 30, { f: RD }) + R(x, 95, 45, 30, { f: BL }) + T(x + 22, 115, 'S', { c: '#fff', sz: 13 }) + T(x + 67, 115, 'N', { c: '#fff', sz: 13 }) + meter(-35 * Math.sin(Math.PI * t)) + T(210, 78, t > .2 && t < .9 ? 'N' : '', { c: RD, sz: 14 }) } },
    { c: 'Hold the magnet still: the flux does not change, so there is no current, however strong the magnet.', d: 3000, f: () => coil() + R(140, 95, 90, 30, { f: RD }) + R(140, 95, 45, 30, { f: BL }) + meter(0) + T(180, 205, 'ΔΦ = 0  →  ε = 0', { sz: 13 }) },
    { c: 'Pull it out: the flux falls and the meter swings the other way. Faster motion, bigger emf: ε = −N dΦ/dt.', d: 4500, f: (t) => { const x = lerp(140, 20, ease(t)); return coil() + R(x, 95, 90, 30, { f: RD }) + R(x, 95, 45, 30, { f: BL }) + meter(35 * Math.sin(Math.PI * t)) } }] };
  function coil() { let o = ''; for (let x = 240; x <= 320; x += 14) o += P(`M${x} 70C${x + 14} 70 ${x + 14} 150 ${x} 150`, { c: OR, w: 3 }); return o }
  function meter(a) { return C(290, 190, 18, { f: '#fff', c: INK }) + L(290, 196, 290 + 14 * Math.sin(a / 57.3), 196 - 14 * Math.cos(a / 57.3), { c: RD, w: 2 }) }

  A['alternating-current'] = { title: 'Phase of current in R, L and C', steps: [
    { c: 'Resistor: current (orange) rises and falls exactly with voltage (blue). They are in phase.', d: 4000, f: (t) => base(t, 0, 'R: in phase') },
    { c: 'Inductor: current lags behind voltage by a quarter cycle (π/2).', d: 4000, f: (t) => base(t, -1.571, 'L: current lags π/2') },
    { c: 'Capacitor: current leads voltage by a quarter cycle. In an LCR circuit, resonance happens when the inductor and capacitor effects cancel.', d: 4000, f: (t) => base(t, 1.571, 'C: current leads π/2') }] };
  function base(t, ph, lab) { const s = t * 6; return L(20, 110, 340, 110, { c: LI }) + wave(20, 340, 110, 60, .04, s, { c: BL, w: 3 }) + wave(20, 340, 110, 38, .04, s - ph, { c: OR, w: 3 }) + T(180, 205, lab, { sz: 14 }) + T(40, 30, 'V', { c: BL, sz: 14 }) + T(70, 30, 'I', { c: OR, sz: 14 }) }

  A['electromagnetic-waves'] = { title: 'E and B travelling together', steps: [
    { c: 'An accelerating charge shakes the electric field. The changing E makes a changing B, which makes E again: the disturbance moves off at c.', d: 6000, f: (t) => { const s = t * 12;
      return L(20, 110, 340, 110, { c: LI }) + wave(20, 340, 110, 60, .045, s, { c: RD, w: 3 }) + wave(20, 340, 110, 22, .045, s, { c: BL, w: 2.5, dash: '5 3' }) + T(60, 30, 'E', { c: RD, sz: 14 }) + T(60, 200, 'B (⟂ to E)', { c: BL, sz: 13 }) + Ar(280, 200, 340, 200, { w: 2 }) + T(300, 190, 'c', { sz: 13 }) } },
    { c: 'The spectrum: the same kind of wave at different wavelengths, from radio (long) to gamma (short).', d: 5000, f: (t) => { const n = ['Radio', 'Micro', 'IR', 'Visible', 'UV', 'X-ray', 'Gamma'], cs = [MU, TE, RD, GR, PU, BL, INK]; let o = '';
      n.forEach((s, i) => { const show = seg(t, i / 8, i / 8 + .12); o += R(10 + i * 49, 80, 46, 50, { f: cs[i], op: .2 + .6 * show, rx: 4 }) + T(33 + i * 49, 110, s, { sz: 10, op: show }) });
      return o + wave(20, 340, 170, 14, 0.02 + 0.2 * t, 0, { c: OR, w: 2 }) + T(180, 210, 'wavelength gets shorter →', { sz: 12 }) } }] };

  A['ray-optics-and-optical-instruments'] = { title: 'Image formed by a convex lens', steps: [
    { c: 'Object beyond 2F: the image is real, inverted and smaller, between F and 2F on the other side.', d: 4500, f: (t) => lensScene(lerp(30, 70, 0), t) },
    { c: 'Move the object towards F: the image moves away and grows. At F the rays go out parallel (image at infinity).', d: 5000, f: (t) => lensScene(lerp(30, 115, ease(t)), 1) },
    { c: 'Inside F: the rays spread out, and tracing them back gives a virtual, upright, magnified image on the same side. That is a magnifying glass.', d: 4500, f: (t) => lensScene(lerp(118, 140, ease(t)), 1, 22) }] };
  function lensScene(ox, t, h = 40) { const f = 60, cx = 180, ay = 120, u = ox - cx, v = 1 / (1 / f + 1 / u), m = v / u, ix = cx + v, ih = h * m;
    let o = L(10, ay, 350, ay, { c: LI }) + P(`M${cx} 40Q${cx + 14} ${ay} ${cx} 200Q${cx - 14} ${ay} ${cx} 40Z`, { f: '#d0ebff', c: BL }) + C(cx - f, ay, 3, { f: INK }) + C(cx + f, ay, 3, { f: INK }) + T(cx - f, ay + 18, 'F', { sz: 11 }) + T(cx + f, ay + 18, 'F', { sz: 11 }) + Ar(ox, ay, ox, ay - h, { c: GR, w: 3 });
    const k = ease(cl(t));
    o += L(ox, ay - h, cx, ay - h, { c: OR, w: 1.6, op: k }) + L(cx, ay - h, 350, ay - h + (350 - cx) * h / f, { c: OR, w: 1.6, op: k }) + L(ox, ay - h, 350, ay - h + (350 - ox) * h / (cx - ox), { c: PK, w: 1.6, op: k });
    if (Math.abs(u) > f + 2 && ix < 400) o += Ar(ix, ay, ix, ay - ih, { c: PU, w: 3, op: k });
    if (Math.abs(u) < f - 2) o += L(cx, ay - h, ix, ay - ih, { c: OR, w: 1, dash: '4 3', op: k }) + L(ox, ay - h, ix, ay - ih, { c: PK, w: 1, dash: '4 3', op: k }) + Ar(ix, ay, ix, ay - ih, { c: PU, w: 3, op: .6 * k });
    return o }

  A['wave-optics'] = { title: 'Interference from two slits', steps: [
    { c: 'Waves spread from two slits. Where crest meets crest the light is bright; where crest meets trough it is dark.', d: 6000, f: (t) => { let o = L(60, 0, 60, 220, { w: 3 }); const ph = t * 40;
      [80, 140].forEach((y) => { for (let r = (ph % 20); r < 280; r += 20) o += P(`M${60 + r * Math.cos(-1.1)} ${y + r * Math.sin(-1.1)}A${r} ${r} 0 0 1 ${60 + r * Math.cos(1.1)} ${y + r * Math.sin(1.1)}`, { c: BL, w: 1.2, op: Math.max(0, .7 - r / 400) }) });
      for (let k = -3; k <= 3; k++) o += R(330, 110 + k * 26 - 6, 20, 12, { f: OR, op: k % 2 === 0 ? 1 : .08 });
      return o + T(240, 214, 'screen: bright and dark fringes', { sz: 12 }) } },
    { c: 'Move the slits closer together and the fringes spread out: fringe width β = λD/d.', d: 5000, f: (t) => { const d = lerp(60, 25, ease(t)), b = 26 * 60 / d; let o = L(60, 0, 60, 220, { w: 3 }) + C(60, 110 - d / 2, 4, { f: '#fff', c: INK }) + C(60, 110 + d / 2, 4, { f: '#fff', c: INK });
      for (let k = -4; k <= 4; k += 2) { const y = 110 + k * b / 2; if (y > 0 && y < 220) o += R(330, y - 6, 20, 12, { f: OR }) }
      return o + T(200, 214, `d smaller → β = ${(60 / d).toFixed(1)} × wider`, { sz: 12 }) } }] };

  A['dual-nature-of-radiation-and-matter'] = { title: 'Photons knock out electrons', steps: [
    { c: 'Red light (low frequency), even very bright: each photon has too little energy. No electrons come out.', d: 4500, f: (t) => photo(t, RD, false, 'below threshold: no emission') },
    { c: 'Blue light (high frequency), even dim: each photon has enough energy, and electrons come out at once with K_max = hν − φ.', d: 4500, f: (t) => photo(t, BL, true, 'above threshold: instant emission') }] };
  function photo(t, c, out, lab) { let o = R(40, 150, 280, 40, { f: '#adb5bd' }) + T(180, 176, 'metal', { sz: 12 });
    for (let i = 0; i < 4; i++) { const u = (t * 2 + i / 4) % 1; o += wave(60 + i * 60 + u * 60, 90 + i * 60 + u * 60, 40 + u * 100, 5, .6, 0, { c, w: 2 }) }
    if (out) for (let i = 0; i < 3; i++) { const u = cl((t * 2 + i / 3) % 1); o += C(120 + i * 60 + u * 30, 150 - u * 120, 5, { f: OR }) }
    return o + T(180, 212, lab, { sz: 13 }) }

  A['atoms'] = { title: 'An electron jumps down and gives out light', steps: [
    { c: 'The electron sits in orbit n = 3 (energy −1.51 eV). Only certain orbits are allowed.', d: 3000, f: () => atom(3, 0) },
    { c: 'It drops to n = 2 (−3.4 eV) and gives out one photon of 1.89 eV: red light at 656 nm (Balmer Hα).', d: 4500, f: (t) => atom(lerp(3, 2, ease(seg(t, 0, .5))), seg(t, .4, 1), RD) },
    { c: 'A drop to n = 1 gives a bigger energy jump (10.2 eV), so the photon is ultraviolet (Lyman series).', d: 4500, f: (t) => atom(lerp(2, 1, ease(seg(t, 0, .5))), seg(t, .4, 1), PU) }] };
  function atom(n, ph, c) { const RR = [0, 22, 52, 92], rr = (k) => { const i = Math.min(2, Math.floor(k)); return lerp(RR[i], RR[i + 1], k - i) }; let o = q(120, 110, '+', RD, 8);
    for (let k = 1; k <= 3; k++) o += C(120, 110, rr(k), { c: LI, w: 1.5 }) + T(120 + rr(k) + 2, 104, 'n=' + k, { sz: 10, c: MU, a: 'start' });
    o += C(120 + rr(n), 110, 6, { f: BL });
    if (ph) o += wave(200, 200 + ph * 140, 60, 8, .25, 0, { c, w: 2.5 });
    return o + T(270, 180, 'Eₙ = −13.6 / n² eV', { sz: 13 }) }

  A['nuclei'] = { title: 'Fission of uranium-235', steps: [
    { c: 'A slow neutron hits a U-235 nucleus and is absorbed. The nucleus wobbles like a liquid drop.', d: 4000, f: (t) => { const x = lerp(20, 150, ease(seg(t, 0, .6))), w = 1 + .15 * Math.sin(t * 30) * seg(t, .6, 1);
      return C(x, 110, 7, { f: MU }) + G(C(0, 0, 40, { f: OR, op: .8 }), { tr: `translate(190 110) scale(${w.toFixed(2)} ${(2 - w).toFixed(2)})` }) + T(190, 115, 'U-235', { c: '#fff', sz: 12 }) } },
    { c: 'It splits into two medium nuclei, gives out 2–3 fast neutrons and about 200 MeV. Those neutrons can split more nuclei: a chain reaction.', d: 5000, f: (t) => { const k = ease(t);
      let o = C(190 - 70 * k, 110 - 20 * k, 28, { f: BL, op: .85 }) + C(190 + 70 * k, 110 + 20 * k, 26, { f: GR, op: .85 }) + T(190 - 70 * k, 114 - 20 * k, 'Ba', { c: '#fff', sz: 12 }) + T(190 + 70 * k, 114 + 20 * k, 'Kr', { c: '#fff', sz: 12 });
      [[-1, 1.4], [1, -1.6], [.2, 2]].forEach(([a, b]) => { o += C(190 + 150 * k * a, 110 + 50 * k * b, 6, { f: MU }) });
      return o + T(180, 205, `energy released ≈ 200 MeV`, { sz: 13, op: k }) } }] };

  A['semiconductor-electronics-materials-devices-and-simple-circuits'] = { title: 'A diode lets current through one way', steps: [
    { c: 'Forward bias (p to +): holes and electrons are pushed towards the junction, the depletion layer shrinks and current flows.', d: 5000, f: (t) => pn(t, true) },
    { c: 'Reverse bias: carriers are pulled away, the depletion layer widens and almost no current flows. This one-way action makes a rectifier.', d: 5000, f: (t) => pn(t, false) }] };
  function pn(t, fwd) { const dw = fwd ? lerp(30, 8, ease(t)) : lerp(30, 70, ease(t)); let o = R(40, 60, 140, 90, { f: RD, op: .12, c: RD }) + R(180, 60, 140, 90, { f: BL, op: .12, c: BL }) + R(180 - dw / 2, 60, dw, 90, { f: YE, op: .4 });
    for (let i = 0; i < 6; i++) { const u = fwd ? (t * 1.5 + i / 6) % 1 : 0; o += C(55 + (i % 3) * 30 + (fwd ? u * 120 : -10 * t), 80 + Math.floor(i / 3) * 45, 5, { c: RD, w: 2, f: '#fff' }) + C(305 - (i % 3) * 30 - (fwd ? u * 120 : -10 * t), 80 + Math.floor(i / 3) * 45, 5, { f: BL }) }
    return o + T(110, 50, 'p', { c: RD, sz: 15 }) + T(250, 50, 'n', { c: BL, sz: 15 }) + T(180, 190, fwd ? 'current flows' : 'blocked', { sz: 15, c: fwd ? GR : RD }) + T(180, 212, fwd ? 'depletion layer narrows' : 'depletion layer widens', { sz: 12 }) }
})();
