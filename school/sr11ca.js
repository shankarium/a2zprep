/* Class 11 Chemistry: one step-by-step animation per chapter (viewBox 360 × 220) */
(function () {
  const { T, L, C, R, P, Ar, G, poly, seg, ease, lerp, cl, INK, MU, BL, OR, GR, PK, PU, TE, RD, YE, LI } = AN;
  const A = window.ANIMS = window.ANIMS || {};
  const lab = (x, y, s, c = INK, sz = 12) => T(x, y, s, { sz, c });
  const atom = (x, y, r, f, s, o = {}) => C(x, y, r, { f, op: o.op }) + T(x, y + 4, s, { c: '#fff', sz: o.sz || 11, op: o.op });

  A['some-basic-concepts-of-chemistry'] = { title: 'The limiting reagent', steps: [
    { c: 'Make water: 2H₂ + O₂ → 2H₂O. We start with 4 H₂ molecules and 1 O₂ molecule.', d: 3500, f: () => lim(0) },
    { c: 'One O₂ uses only two H₂ to make two H₂O. O₂ runs out first: it is the limiting reagent, and 2 H₂ are left over.', d: 5000, f: (t) => lim(ease(t)) }] };
  function lim(k) { let o = ''; const h2 = (x, y, op) => atom(x - 8, y, 9, '#adb5bd', 'H', { sz: 9, op }) + atom(x + 8, y, 9, '#adb5bd', 'H', { sz: 9, op });
    for (let i = 0; i < 4; i++) o += h2(50 + i * 45, 80, i < 2 ? 1 - k : 1);
    o += atom(110, 140, 11, RD, 'O', { op: 1 - k }) + atom(132, 140, 11, RD, 'O', { op: 1 - k });
    for (let j = 0; j < 2; j++) { const x = 270, y = 70 + j * 60; o += atom(x, y, 12, RD, 'O', { op: k }) + atom(x - 20, y + 14, 9, '#adb5bd', 'H', { sz: 9, op: k }) + atom(x + 20, y + 14, 9, '#adb5bd', 'H', { sz: 9, op: k }) }
    return o + L(220, 20, 220, 180, { c: LI }) + lab(110, 30, 'reactants', INK, 12) + lab(270, 30, 'products', INK, 12) + lab(180, 205, k > .9 ? 'O₂ was limiting · 2 H₂ left over' : '4 H₂ + 1 O₂', k > .9 ? GR : INK, 13) }

  A['structure-of-atom'] = { title: 'Filling orbitals (Aufbau, Pauli, Hund)', steps: [
    { c: 'Fill oxygen’s 8 electrons in order 1s, 2s, 2p. Each box (orbital) holds at most two electrons with opposite spins (Pauli).', d: 4500, f: (t) => boxes(Math.min(4, Math.floor(t * 5))) },
    { c: 'In 2p the electrons go one per box first with the same spin (Hund’s rule), then pair up. Oxygen: 1s² 2s² 2p⁴ with two unpaired electrons.', d: 5000, f: (t) => boxes(4 + Math.floor(t * 4.99)) }] };
  function boxes(n) { const order = [[0, 0, 1], [0, 0, -1], [1, 0, 1], [1, 0, -1], [2, 0, 1], [2, 1, 1], [2, 2, 1], [2, 0, -1]]; const pos = [[40], [120], [200, 240, 280]], labs = ['1s', '2s', '2p']; let o = '';
    pos.forEach((xs, s) => { xs.forEach((x) => o += R(x, 80, 38, 44, { c: INK, w: 2 })); o += lab(xs[0] + (xs.length * 40) / 2 - 2, 145, labs[s], INK, 13) });
    for (let i = 0; i < n; i++) { const [s, b, sp] = order[i], x = pos[s][b]; o += Ar(x + (sp > 0 ? 13 : 25), sp > 0 ? 116 : 88, x + (sp > 0 ? 13 : 25), sp > 0 ? 88 : 116, { c: sp > 0 ? BL : OR, w: 2.5 }) }
    return o + lab(180, 190, `${n} electron${n === 1 ? '' : 's'} placed`, INK, 13) }

  A['classification-of-elements-and-periodicity-in-properties'] = { title: 'Atomic size across a period and down a group', steps: [
    { c: 'Across period 2 from Li to F the nuclear charge rises while the shell stays the same, so the atoms shrink.', d: 5000, f: (t) => { const els = ['Li', 'Be', 'B', 'C', 'N', 'O', 'F'], r = [152, 112, 85, 77, 75, 73, 71]; let o = ''; els.forEach((e, i) => { const k = seg(t, i / 8, i / 8 + .2); o += C(30 + i * 48, 100, r[i] / 7, { f: BL, op: .3 + .5 * k }) + T(30 + i * 48, 104, e, { sz: 12, op: k }) }); return o + Ar(30, 160, 320, 160, { c: RD, w: 2 }) + lab(180, 185, 'radius decreases →', RD, 13) } },
    { c: 'Down group 1 from Li to Cs, each element adds a new shell, so the atoms get bigger.', d: 5000, f: (t) => { const els = ['Li', 'Na', 'K', 'Rb', 'Cs'], r = [152, 186, 227, 248, 265]; let o = ''; let y = 20; els.forEach((e, i) => { const k = seg(t, i / 6, i / 6 + .2), rr = r[i] / 14; y += rr + 4; o += C(180, y, rr, { f: OR, op: .3 + .5 * k }) + T(180, y + 4, e, { sz: 11, op: k }); y += rr }); return o + lab(280, 120, 'radius', OR, 13) + lab(280, 138, 'increases ↓', OR, 13) } }] };

  A['chemical-bonding-and-molecular-structure'] = { title: 'Lone pairs squeeze bond angles', steps: [
    { c: 'CH₄: four bond pairs spread out evenly, tetrahedral angle 109.5°.', d: 3500, f: (t) => vs(0, t) },
    { c: 'NH₃: one lone pair pushes harder, so the H–N–H angle closes to about 107°.', d: 4000, f: (t) => vs(1, t) },
    { c: 'H₂O: two lone pairs push even harder: the H–O–H angle is 104.5°, a bent molecule.', d: 4000, f: (t) => vs(2, t) }] };
  function vs(lp, t) { const ang = [109.5, 107, 104.5][lp], cx = 180, cy = 90, half = lerp(109.5, ang, ease(t)) / 2 * Math.PI / 180; let o = '';
    const pts = [[cx - 70 * Math.sin(half), cy + 70 * Math.cos(half)], [cx + 70 * Math.sin(half), cy + 70 * Math.cos(half)]];
    pts.forEach(([x, y]) => o += L(cx, cy, x, y, { w: 3 }) + atom(x, y, 11, '#adb5bd', 'H', { sz: 10 }));
    for (let i = 0; i < 2 - lp; i++) { const x = cx + (i ? 40 : -40), y = cy - 50; o += L(cx, cy, x, y, { w: 3, op: .6 }) + atom(x, y, 11, '#adb5bd', 'H', { sz: 10, op: .7 }) }
    for (let i = 0; i < lp; i++) o += P(`M${cx + (lp === 2 ? (i ? 22 : -22) : 0)} ${cy - 22}a12 18 0 1 1 0.1 0`, { c: OR, f: '#ffe8cc' }) + C(cx + (lp === 2 ? (i ? 22 : -22) : 0) - 4, cy - 40, 2.5, { f: OR }) + C(cx + (lp === 2 ? (i ? 22 : -22) : 0) + 4, cy - 40, 2.5, { f: OR });
    return o + atom(cx, cy, 15, lp === 2 ? RD : lp === 1 ? BL : INK, ['C', 'N', 'O'][lp], { sz: 13 }) + lab(180, 200, `${['CH₄', 'NH₃', 'H₂O'][lp]}: ${(2 * half * 180 / Math.PI).toFixed(1)}°`, INK, 14) }

  A['thermodynamics'] = { title: 'Hess’s law: the route does not matter', steps: [
    { c: 'Carbon can burn to CO₂ in one step (ΔH = −393.5 kJ/mol).', d: 4000, f: (t) => hess(t, 0) },
    { c: 'Or in two steps: C → CO (−110.5) then CO → CO₂ (−283.0). The total is the same: −393.5 kJ/mol.', d: 5000, f: (t) => hess(1, t) }] };
  function hess(a, b) { const y = (h) => 40 + (-h) * .38; let o = L(60, y(0), 150, y(0), { w: 3 }) + lab(105, y(0) - 8, 'C + O₂', INK, 12) + L(210, y(-393.5), 300, y(-393.5), { w: 3 }) + lab(255, y(-393.5) + 18, 'CO₂', INK, 12);
    o += Ar(150, y(0), lerp(150, 210, ease(a)), lerp(y(0), y(-393.5), ease(a)), { c: RD, w: 2.5 }) + (a > .8 ? lab(150, 130, '−393.5', RD, 12) : '');
    if (b) { o += L(150, y(-110.5), 210, y(-110.5), { w: 3, op: b }) + lab(180, y(-110.5) - 8, 'CO + ½O₂', INK, 11) + Ar(105, y(0) + 4, 150, y(-110.5), { c: BL, w: 2, op: b }) + Ar(210, y(-110.5), 250, y(-393.5), { c: BL, w: 2, op: b }) + lab(60, 70, '−110.5', BL, 11) + lab(270, 120, '−283.0', BL, 11) }
    return o }

  A['equilibrium'] = { title: 'Le Chatelier’s principle', steps: [
    { c: 'N₂O₄ (colourless) ⇌ 2NO₂ (brown) at equilibrium: both keep forming, so the mixture looks steady.', d: 4000, f: (t) => ncol(.5, 'equilibrium') },
    { c: 'Heat it: the forward reaction is endothermic, so the mixture shifts to make more NO₂ and darkens.', d: 4500, f: (t) => ncol(lerp(.5, .85, ease(t)), 'heated: more NO₂') },
    { c: 'Cool it in ice: it shifts back towards N₂O₄ and turns pale. The system always moves to oppose the change.', d: 4500, f: (t) => ncol(lerp(.85, .15, ease(t)), 'cooled: more N₂O₄') }] };
  function ncol(k, l) { const c = '#' + [255, 255, 255].map((v, i) => Math.round(lerp(v, [140, 60, 20][i], k)).toString(16).padStart(2, '0')).join(''); return R(140, 30, 80, 130, { rx: 30, f: c, c: INK, w: 2 }) + lab(180, 190, l, INK, 13) + lab(70, 90, 'N₂O₄', INK, 12) + lab(290, 90, '2NO₂', '#8c3c14', 12) }

  A['redox-reactions'] = { title: 'Zinc displaces copper', steps: [
    { c: 'A zinc strip in blue copper sulphate solution. Zinc atoms give electrons to Cu²⁺ ions (Zn is oxidised).', d: 4500, f: (t) => zn(t) },
    { c: 'Cu²⁺ ions gain electrons and coat the zinc as copper (reduction); the blue colour fades as Cu²⁺ is used up.', d: 5000, f: (t) => zn(1 + t) }] };
  function zn(k) { const fade = cl(k - 1); let o = R(110, 50, 140, 140, { f: '#' + [77, 171, 247].map((v) => Math.round(lerp(v, 235, fade)).toString(16).padStart(2, '0')).join(''), op: .6 }) + P('M110 50V190H250V50', { w: 2.5 }) + R(170, 20, 20, 150, { f: '#adb5bd' }) + R(170, 80, 20, 90 * fade, { f: '#b5651d', op: .8 });
    for (let i = 0; i < 3; i++) { const u = (k * 2 + i / 3) % 1; o += C(lerp(190, 230, u), 100 + i * 25, 3, { f: OR }) }
    return o + lab(180, 210, k < 1 ? 'Zn → Zn²⁺ + 2e⁻' : 'Cu²⁺ + 2e⁻ → Cu', k < 1 ? OR : '#b5651d', 13) }

  A['organic-chemistry-some-basic-principles-and-techniques'] = { title: 'Paper chromatography', steps: [
    { c: 'A spot of ink is placed on paper above the solvent. The solvent climbs the paper by capillary action.', d: 4500, f: (t) => chrom(t, 0) },
    { c: 'Different dyes travel at different speeds and separate. Rf = distance moved by the dye ÷ distance moved by the solvent.', d: 5000, f: (t) => chrom(1, t) }] };
  function chrom(a, b) { const front = lerp(185, 40, ease(a) * .4 + ease(b) * .6); let o = R(130, 20, 100, 180, { f: '#fff', c: INK }) + R(120, 185, 120, 20, { f: '#d0ebff' }) + R(131, front, 98, 185 - front, { f: '#e7f5ff' }) + L(131, front, 229, front, { c: BL, dash: '4 3' });
    const d = [[PU, .9], [GR, .6], [RD, .3]]; d.forEach(([c, f]) => { const y = lerp(170, 170 - (170 - front) * f, b); o += C(180, y, 7, { f: c, op: .8 }) });
    return o + (b > .9 ? lab(290, 110, 'Rf = dye ÷ solvent', INK, 12) : '') + lab(70, 175, 'solvent', BL, 11) }

  A['hydrocarbons'] = { title: 'Bromine water test for unsaturation', steps: [
    { c: 'Add orange bromine water to hexane (an alkane): nothing happens in the dark, and the colour stays.', d: 4000, f: (t) => brw(t, false) },
    { c: 'Add it to an alkene: Br₂ adds across the C=C bond and the orange colour disappears at once. This shows a double bond.', d: 4500, f: (t) => brw(t, true) }] };
  function brw(t, alk) { const k = alk ? ease(t) : 0, c = '#' + [255, 146, 43].map((v, i) => Math.round(lerp(v, [233, 236, 239][i], k)).toString(16).padStart(2, '0')).join('');
    return R(140, 40, 80, 140, { f: c, op: .8 }) + P('M140 40V180H220V40', { w: 2.5 }) + lab(180, 205, alk ? 'alkene: decolourised' : 'alkane: stays orange', alk ? GR : OR, 13) + lab(80, 110, alk ? 'C=C + Br₂' : 'C–C', INK, 13) }
})();
