/* Class 12 Chemistry: one step-by-step animation per chapter (viewBox 360 × 220) */
(function () {
  const { T, L, C, R, P, Ar, G, poly, seg, ease, lerp, cl, INK, MU, BL, OR, GR, PK, PU, TE, RD, YE, LI } = AN;
  const A = window.ANIMS = window.ANIMS || {};
  const atom = (x, y, r, f, s, o = {}) => C(x, y, r, { f, op: o.op }) + T(x, y + 4, s, { c: '#fff', sz: o.sz || 11, op: o.op });
  const beaker = (x, y, w, h, fill, lvl = .7) => R(x, y + h * (1 - lvl), w, h * lvl, { f: fill }) + P(`M${x} ${y}L${x} ${y + h}L${x + w} ${y + h}L${x + w} ${y}`, { w: 2.5 });

  A['solutions'] = { title: 'Osmosis through a membrane', steps: [
    { c: 'Pure water (left) and sugar solution (right) are separated by a membrane that lets only water through.', d: 3500, f: () => osm(0) },
    { c: 'Water moves into the solution side, so its level rises. The extra pressure needed to stop this flow is the osmotic pressure π = CRT.', d: 5500, f: (t) => osm(ease(t)) }] };
  function osm(k) { const hl = 90 - 30 * k, hr = 90 + 30 * k; let o = P('M60 40V190H300V40', { w: 2.5 }) + R(62, 190 - hl, 116, hl, { f: '#d0ebff' }) + R(182, 190 - hr, 116, hr, { f: '#ffe8cc' }) + L(180, 40, 180, 190, { c: PU, w: 3, dash: '4 3' });
    for (let i = 0; i < 6; i++) o += C(205 + (i % 3) * 35, 160 + Math.floor(i / 3) * 18, 7, { f: OR });
    for (let i = 0; i < 4; i++) { const u = (k * 3 + i / 4) % 1; if (k > 0) o += C(lerp(150, 210, u), 120 + i * 14, 3, { f: BL }) }
    return o + T(120, 210, 'water', { sz: 12 }) + T(240, 210, 'sugar solution', { sz: 12 }) + T(180, 24, 'semipermeable membrane', { sz: 11, c: PU }) }

  A['electrochemistry'] = { title: 'Electrons flow in a Daniell cell', steps: [
    { c: 'Zinc atoms lose electrons and go into solution as Zn²⁺: the zinc plate is the anode (oxidation).', d: 4000, f: (t) => dan(t, 0) },
    { c: 'Electrons travel through the wire to copper, where Cu²⁺ ions pick them up and plate out as copper (reduction). The meter reads about 1.10 V.', d: 5500, f: (t) => dan(1, t) }] };
  function dan(a, b) { let o = beaker(30, 80, 110, 110, '#d0ebff') + beaker(220, 80, 110, 110, '#a5d8ff') + R(70, 50, 18, 120, { f: '#868e96' }) + R(260, 50, 18, 120, { f: '#b5651d' }) + P('M100 120V95Q180 55 260 95V120', { c: GR, w: 10, op: .4 }) + P('M79 50V25H269V50', { w: 2 }) + C(174, 25, 12, { f: '#fff', c: INK, w: 2 }) + T(174, 29, 'V', { sz: 11 });
    for (let i = 0; i < 3; i++) { const u = ease(seg(a, i * .2, i * .2 + .5)); o += atom(88 + u * 30, 80 + i * 30, 7, '#868e96', '', { op: 1 }) + (u > .9 ? T(118, 85 + i * 30, '²⁺', { sz: 10 }) : '') }
    if (b) { for (let i = 0; i < 4; i++) { const u = (b * 2 + i / 4) % 1; o += C(lerp(79, 269, u), 25 + (u < .03 || u > .97 ? 10 : 0), 4, { f: OR }) } o += R(255, 120, 4, 50 * b, { f: '#b5651d' }) }
    return o + T(80, 210, 'Zn anode (−)', { sz: 11 }) + T(270, 210, 'Cu cathode (+)', { sz: 11 }) + (b > .5 ? T(174, 10, '1.10 V', { sz: 12, c: GR }) : '') }

  A['chemical-kinetics'] = { title: 'Half-life of a first-order reaction', steps: [
    { c: 'Start with 16 molecules. In a first-order reaction half of whatever is left reacts in each half-life.', d: 3500, f: () => hl(16, 0) },
    { c: 'After one half-life 8 remain, after two 4, after three 2. The half-life stays the same whatever the starting amount: t½ = 0.693/k.', d: 6500, f: (t) => { const n = t < .33 ? 8 : t < .66 ? 4 : 2; return hl(n, Math.floor(t * 3) + 1) } }] };
  function hl(n, k) { let o = ''; for (let i = 0; i < 16; i++) o += C(40 + (i % 8) * 26, 60 + Math.floor(i / 8) * 30, 9, { f: i < n ? BL : LI });
    const pts = [[0, 16], [1, 8], [2, 4], [3, 2]].slice(0, k + 1).map(([x, y]) => [250 + x * 30, 180 - y * 7]);
    return o + P('M250 70V180H350', { c: MU, w: 1 }) + (pts.length > 1 ? P('M' + pts.map((p) => p.join(' ')).join('L'), { c: OR, w: 2.5 }) : '') + pts.map((p) => C(p[0], p[1], 3.5, { f: OR })).join('') + T(110, 140, `${n} left after ${k} half-li${k === 1 ? 'fe' : 'ves'}`, { sz: 13 }) + T(300, 200, 'time →', { sz: 11 }) }

  A['the-d-and-f-block-elements'] = { title: 'Why transition metal ions are coloured', steps: [
    { c: 'In Ti³⁺ (d¹) the d orbitals of a complex split into two levels. The single electron sits in the lower level.', d: 3500, f: () => dd(0) },
    { c: 'White light falls on it. The electron absorbs the green-yellow part and jumps up. The light that is left looks purple: the colour of [Ti(H₂O)₆]³⁺.', d: 5500, f: (t) => dd(ease(t)) }] };
  function dd(k) { let o = ''; [0, 1, 2].forEach((i) => o += L(60 + i * 40, 150, 90 + i * 40, 150, { w: 3 })); [0, 1].forEach((i) => o += L(80 + i * 40, 80, 110 + i * 40, 80, { w: 3 }));
    o += C(lerp(75, 95, k), lerp(140, 70, k), 5, { f: BL }) + T(40, 154, 't₂g', { sz: 12 }) + T(60, 84, 'e_g', { sz: 12 });
    o += P('M200 40L240 110', { c: '#aaa', w: 6 }) + (k > .2 ? P('M245 115L330 115', { c: PU, w: 6, op: k }) + T(290, 140, 'purple seen', { sz: 12, c: PU, op: k }) : '') + (k > .2 ? P('M242 112L120 85', { c: '#a9e34b', w: 3, dash: '5 3', op: k }) : '');
    return o + T(220, 30, 'white light', { sz: 11 }) }

  A['coordination-compounds'] = { title: 'Ligands bind to a metal ion', steps: [
    { c: 'Six NH₃ molecules, each with a lone pair, approach a Co³⁺ ion.', d: 4000, f: (t) => cplx(ease(t) * .7) },
    { c: 'Each lone pair forms a coordinate bond: [Co(NH₃)₆]³⁺, an octahedral complex with coordination number 6.', d: 4500, f: (t) => cplx(.7 + .3 * ease(t)) }] };
  function cplx(k) { const cx = 180, cy = 110, d = lerp(150, 70, k); let o = '';
    [[1, 0], [-1, 0], [0, 1], [0, -1], [.7, -.5], [-.7, .5]].forEach(([dx, dy]) => { const x = cx + dx * d, y = cy + dy * d * .85; if (k > .95) o += L(cx, cy, x, y, { c: GR, w: 2 }); o += atom(x, y, 15, BL, 'NH₃', { sz: 9 }) });
    o += atom(cx, cy, 24, PK, 'Co³⁺', { sz: 12 });
    return o + (k > .95 ? T(180, 212, 'octahedral, coordination number 6', { sz: 12, c: GR }) : '') }

  A['haloalkanes-and-haloarenes'] = { title: 'SN2: attack from the back', steps: [
    { c: 'OH⁻ approaches the carbon from the side opposite the bromine.', d: 3500, f: (t) => sn2(ease(t) * .5) },
    { c: 'For an instant C is half-bonded to both. Then Br⁻ leaves and the other three groups flip over like an umbrella in the wind: inversion of configuration.', d: 5500, f: (t) => sn2(.5 + .5 * ease(t)) }] };
  function sn2(k) { const cx = 180, cy = 110, flip = k < .5 ? 1 : lerp(1, -1, ease(seg(k, .55, .95))); let o = '';
    [[-50, -30, '#adb5bd'], [-50, 30, '#adb5bd'], [-50, 0, '#adb5bd']].forEach(([dx, dy], i) => { const ang = [-.55, .55, 0][i], len = 40; o += L(cx, cy, cx + flip * len * Math.cos(ang) * (i === 2 ? .2 : 1) * -1 + (i === 2 ? 0 : 0), cy + len * Math.sin(ang) * (i === 2 ? 0 : 1) + (i === 2 ? -40 : 0), { w: 2 }) });
    o = ''; const g = [[-0.6, -1], [-0.6, 1], [0.6 * 0, -1.3]];
    g.forEach(([a, b]) => { const x = cx + flip * 30 * (a === 0 ? 0.4 : 1), y = cy + b * 34; o += L(cx, cy, x, y, { w: 2 }) + C(x, y, 8, { f: '#adb5bd' }) });
    const ox = lerp(40, 125, ease(seg(k, 0, .5))), bx = lerp(235, 320, ease(seg(k, .55, 1)));
    o += atom(cx, cy, 15, INK, 'C', { sz: 12 }) + atom(ox, cy, 16, GR, 'OH', { sz: 10 }) + atom(bx, cy, 17, PU, 'Br', { sz: 11 });
    if (k > .4 && k < .7) o += L(ox + 16, cy, cx - 15, cy, { c: GR, dash: '3 3' }) + L(cx + 15, cy, bx - 17, cy, { c: PU, dash: '3 3' });
    else if (k >= .7) o += L(ox + 16, cy, cx - 15, cy, { c: GR, w: 2.5 }); else o += L(cx + 15, cy, bx - 17, cy, { c: PU, w: 2.5 });
    return o + T(180, 205, k > .9 ? 'inverted product + Br⁻' : 'rate = k[RX][OH⁻]', { sz: 12 }) }

  A['alcohols-phenols-and-ethers'] = { title: 'Why phenol is more acidic than ethanol', steps: [
    { c: 'Ethanol loses H⁺: the negative charge on ethoxide stays stuck on one oxygen. It is not stabilised, so ethanol is a very weak acid.', d: 4500, f: (t) => { return T(130, 86, 'CH₃CH₂–O⁻', { sz: 18, a: 'end' }) + C(118, 80, 18 + 3 * Math.sin(t * 20), { c: RD, w: 2 }) + T(180, 150, 'charge on one atom', { sz: 13 }) } },
    { c: 'Phenol loses H⁺: the charge spreads from oxygen around the benzene ring (resonance), which stabilises phenoxide. So phenol gives up H⁺ more easily.', d: 6000, f: (t) => { const k = (t * 3) % 3, pos = [[120, 60], [178, 108], [120, 170], [62, 108]]; let o = P('M120 80L155 100L155 140L120 160L85 140L85 100Z', { w: 2.5 }) + L(120, 80, 120, 50, { w: 2.5 }) + T(120, 44, 'O', { sz: 15 });
      const i = Math.floor(k) % 3, pts = [[120, 32], [158, 96], [82, 96]]; o += C(pts[i][0], pts[i][1], 10, { f: RD, op: .7 }) + T(pts[i][0], pts[i][1] + 4, '−', { c: '#fff', sz: 14 });
      return o + T(260, 100, 'charge spread over', { sz: 12 }) + T(260, 118, 'O, ortho and para C', { sz: 12 }) } }] };

  A['aldehydes-ketones-and-carboxylic-acids'] = { title: 'Nucleophilic addition to C=O and Tollens’ test', steps: [
    { c: 'The C=O bond is polar: carbon is slightly positive. A nucleophile such as CN⁻ attacks the carbon and the π electrons move onto oxygen.', d: 5000, f: (t) => { const k = ease(t); return atom(180, 110, 16, INK, 'C', { sz: 12 }) + atom(250, 110, 16, RD, 'O', { sz: 12 }) + L(196, 104, 234, 104, { w: 2.5 }) + L(196, 116, 234, 116, { w: 2.5, op: 1 - k }) + T(172, 86, 'δ+', { sz: 12, c: BL }) + T(258, 86, 'δ−', { sz: 12, c: RD }) + atom(lerp(60, 145, k), 110, 16, GR, 'CN⁻', { sz: 9 }) + (k > .9 ? T(250, 84, '⁻', { sz: 22, c: RD }) + T(180, 190, 'cyanohydrin forms', { sz: 13 }) : '') } },
    { c: 'Tollens’ test: an aldehyde is oxidised and reduces Ag⁺ to silver metal, which coats the tube as a mirror. Ketones do not do this.', d: 5000, f: (t) => { const k = ease(t); return beaker(90, 40, 70, 150, '#e9ecef') + R(92, 40, 66, 150 * k, { f: '#adb5bd', op: .8 }) + T(125, 210, 'aldehyde', { sz: 12 }) + beaker(210, 40, 70, 150, '#e9ecef') + T(245, 210, 'ketone', { sz: 12 }) + (k > .8 ? T(125, 25, 'silver mirror ✓', { sz: 12, c: GR }) + T(245, 25, 'no change', { sz: 12, c: MU }) : '') } }] };

  A['amines'] = { title: 'Making an azo dye from aniline', steps: [
    { c: 'Aniline + NaNO₂ + HCl in an ice bath (0–5 °C) gives benzenediazonium chloride, C₆H₅N₂⁺Cl⁻.', d: 4500, f: (t) => { const k = ease(t); return beaker(120, 60, 120, 120, mixC('d0ebff', 'fff3bf', k)) + T(180, 40, '❄ 0–5 °C', { sz: 13, c: BL }) + T(180, 125, k < .5 ? 'C₆H₅NH₂' : 'C₆H₅N₂⁺ Cl⁻', { sz: 14 }) } },
    { c: 'Pour in alkaline phenol: the diazonium ion couples to the ring and a bright orange azo dye (–N=N–) appears.', d: 5000, f: (t) => { const k = ease(t); return beaker(120, 60, 120, 120, mixC('fff3bf', 'f76707', k)) + T(180, 125, k < .5 ? '+ phenol (NaOH)' : 'orange azo dye', { sz: 13, c: k < .5 ? INK : '#fff' }) + T(180, 205, 'Ar–N=N–Ar′', { sz: 14, op: k }) } }] };
  function mixC(a, b, t) { const x = a.match(/\w\w/g).map((h) => parseInt(h, 16)), y = b.match(/\w\w/g).map((h) => parseInt(h, 16)); return '#' + x.map((v, i) => Math.round(lerp(v, y[i], t)).toString(16).padStart(2, '0')).join('') }

  A['biomolecules'] = { title: 'DNA base pairing', steps: [
    { c: 'One DNA strand has bases in a sequence. Each base can pair only with its partner: A with T, G with C.', d: 4000, f: (t) => dna(t, 0) },
    { c: 'The partner strand builds up base by base. Hydrogen bonds hold the pairs: two for A=T, three for G≡C. That is how DNA copies itself.', d: 6000, f: (t) => dna(1, t) }] };
  function dna(a, b) { const s = 'ATGCGTAC', pair = { A: 'T', T: 'A', G: 'C', C: 'G' }, col = { A: RD, T: BL, G: GR, C: OR }; let o = L(40, 60, 330, 60, { w: 3 }) + L(40, 160, 330, 160, { w: 3, op: b ? 1 : .15 });
    [...s].forEach((c, i) => { const x = 55 + i * 37; o += R(x - 12, 62, 24, 30, { f: col[c], op: ease(seg(a, i / 10, i / 10 + .3)) }) + T(x, 82, c, { c: '#fff', sz: 13, op: ease(seg(a, i / 10, i / 10 + .3)) });
      const k = ease(seg(b, i / 10, i / 10 + .25)); if (k > 0) { const p = pair[c]; o += R(x - 12, 128, 24, 30, { f: col[p], op: k }) + T(x, 148, p, { c: '#fff', sz: 13, op: k }) + L(x, 94, x, 126, { c: MU, w: 1, dash: '2 3', op: k }) } });
    return o + T(180, 200, 'A = T  ·  G ≡ C', { sz: 14 }) }
})();
