/* Class 10 Science: one short animated explainer per chapter */
(function () {
  const { T, L, C, R, P, Ar, G, poly, seg, ease, lerp, cl, INK, MU, BL, OR, GR, PK, PU, TE, RD, YE, LI } = AN;
  const A = window.ANIMS = window.ANIMS || {};
  const f1 = (v, d = 1) => (+v).toFixed(d);
  const atom = (x, y, r, fill, lab, o = {}) => C(x, y, r, { f: fill, c: o.c || 'rgba(0,0,0,.25)', w: 1.5, op: o.op }) + T(x, y + 4.5, lab, { c: '#fff', sz: o.sz || 12, op: o.op });
  const em = (x, y, s, sz = 30, op) => T(x, y, s, { sz, op, w: 400 });
  const beaker = (x, y, w, h, fill, lvl = .7) => R(x, y + h * (1 - lvl), w, h * lvl, { f: fill }) + P(`M${x} ${y}L${x} ${y + h}L${x + w} ${y + h}L${x + w} ${y}`, { w: 2.5 });
  const mix = (c1, c2, t) => { const a = c1.match(/\w\w/g).map((h) => parseInt(h, 16)), b = c2.match(/\w\w/g).map((h) => parseInt(h, 16)); return '#' + a.map((v, i) => Math.round(lerp(v, b[i], t)).toString(16).padStart(2, '0')).join('') };
  // point along a polyline at fraction u
  const along = (pts, u) => { let tot = 0; const ls = []; for (let i = 1; i < pts.length; i++) { const l = Math.hypot(pts[i][0] - pts[i - 1][0], pts[i][1] - pts[i - 1][1]); ls.push(l); tot += l; }
    let d = cl(u) * tot; for (let i = 0; i < ls.length; i++) { if (d <= ls[i] || i === ls.length - 1) { const f = ls[i] ? Math.min(1, d / ls[i]) : 0; return [lerp(pts[i][0], pts[i + 1][0], f), lerp(pts[i][1], pts[i + 1][1], f)]; } d -= ls[i]; } return pts[0] };

  // 1 Chemical reactions
  A['chemical-reactions'] = { title: 'Atoms rearrange in a reaction', steps: [
    { c: 'Magnesium burns in oxygen. No atom is made or destroyed: they just change partners. 2Mg + O₂ → 2MgO', d: 4000, f: (t) => { const e = ease(seg(t, .2, .85));
      return atom(lerp(60, 230, e), lerp(85, 85, e), 18, '#868e96', 'Mg') + atom(lerp(60, 230, e), 150, 18, '#868e96', 'Mg') + atom(lerp(125, 262, e), lerp(108, 85, e), 13, RD, 'O') + atom(lerp(147, 262, e), lerp(122, 150, e), 13, RD, 'O')
        + em(180, 60, '🔥', 26, 1 - Math.abs(t - .5) * 2) + T(90, 200, '2Mg + O₂', { sz: 15, op: 1 - seg(t, .7, .9) }) + T(250, 200, '2MgO (white ash)', { sz: 15, op: seg(t, .8, 1) }) } },
    { c: 'Count the atoms on each side: 2 Mg and 2 O before, 2 Mg and 2 O after. The equation is balanced.', d: 3000, f: (t) => { const tilt = 8 * (1 - ease(t));
      return P('M180 70L170 200L190 200Z', { f: '#adb5bd', c: INK }) + G(L(70, 70, 290, 70, { w: 4 }) + L(90, 70, 70, 110, { w: 1.5 }) + L(90, 70, 110, 110, { w: 1.5 }) + L(270, 70, 250, 110, { w: 1.5 }) + L(270, 70, 290, 110, { w: 1.5 }) + P('M60 110Q90 130 120 110Z', { f: '#fff' }) + P('M240 110Q270 130 300 110Z', { f: '#fff' }) + T(90, 132, '2 Mg + 2 O', { sz: 11 }) + T(270, 132, '2 Mg + 2 O', { sz: 11 }), { tr: `rotate(${tilt.toFixed(1)} 180 70)` }) + T(180, 40, t > .95 ? 'balanced ✓' : 'checking…', { c: t > .95 ? GR : MU, sz: 14 }) } },
    { c: 'Displacement: iron is more reactive than copper, so an iron nail pushes copper out of blue copper sulphate. The solution turns green and the nail turns brown.', d: 5000, f: (t) => { const e = ease(t);
      return beaker(110, 50, 140, 140, mix('4dabf7', '8ce99a', e)) + R(172, 25, 16, 150 * (1), { f: mix('868e96', 'a0522d', e), rx: 3 }) + T(180, 210, e < .5 ? 'CuSO₄ (blue)' : 'FeSO₄ (green) + copper', { sz: 13 }) + T(300, 80, 'Fe + CuSO₄', { sz: 12 }) + T(300, 100, '→ FeSO₄ + Cu', { sz: 12, op: seg(t, .5, .9) }) } },
  ] };

  // 2 Acids, bases, salts
  const pHcol = (i) => ['#e03131', '#f03e3e', '#fd7e14', '#fab005', '#fcc419', '#d8f5a2', '#a9e34b', '#40c057', '#20c997', '#15aabf', '#339af0', '#4c6ef5', '#7048e8', '#862e9c', '#5f3dc4'][i];
  const pHbar = (val, lab) => { let s = ''; for (let i = 0; i < 15; i++) s += R(15 + i * 22, 120, 22, 30, { f: pHcol(i) }) + T(26 + i * 22, 166, i, { sz: 10, c: MU }); const x = 26 + val * 22, lx = Math.max(80, Math.min(280, x));
    return s + P(`M${x} 116L${x - 8} 100L${x + 8} 100Z`, { f: INK, c: INK }) + T(lx, 90, lab, { sz: 13 }) + T(40, 195, 'acid', { c: RD, sz: 13 }) + T(180, 195, 'neutral', { c: GR, sz: 13 }) + T(320, 195, 'base', { c: PU, sz: 13 }) };
  A['acids-bases-salts'] = { title: 'pH and neutralisation', steps: [
    { c: 'The pH scale runs from 0 to 14. Below 7 is acidic, 7 is neutral, above 7 is basic.', d: 5000, f: (t) => { const items = [[2.2, '🍋 lemon juice  pH 2'], [5, '☕ coffee  pH 5'], [7, '💧 pure water  pH 7'], [10, '🧼 soap  pH 10'], [13, '🧪 caustic soda  pH 13']], k = Math.min(4, Math.floor(t * 5)), u = t * 5 - k;
      const v = k > 0 ? lerp(items[k - 1][0], items[k][0], ease(Math.min(1, u * 2))) : items[0][0]; return pHbar(v, items[k][1]) } },
    { c: 'Neutralisation: H⁺ ions from the acid meet OH⁻ ions from the base and join to make water, H₂O.', d: 4500, f: (t) => { let s = ''; for (let i = 0; i < 4; i++) { const e = ease(seg(t, i * .12, .5 + i * .12)), y = 50 + i * 38, xH = lerp(60, 170, e), xO = lerp(300, 190, e);
        s += atom(xH, y, 11, RD, 'H⁺', { sz: 9 }) + atom(xO, y, 14, BL, 'OH⁻', { sz: 9 }) + (e > .98 ? T(212, y + 4, '→ H₂O', { sz: 11, c: TE, a: 'start' }) : ''); }
      return s + T(60, 210, 'from acid', { c: RD, sz: 12 }) + T(300, 210, 'from base', { c: BL, sz: 12 }) } },
    { c: 'Acid + base → salt + water. HCl + NaOH → NaCl (common salt) + H₂O. The leftover solution is neutral, pH 7.', d: 3500, f: (t) => pHbar(lerp(1, 7, ease(seg(t, 0, .6))), t > .6 ? 'NaCl + H₂O  pH 7' : 'adding NaOH…') + T(180, 40, 'HCl + NaOH → NaCl + H₂O', { sz: 15, op: seg(t, .5, .9) }) },
  ] };

  // 3 Metals and non-metals: ionic bond
  const shell = (x, y, n, rr, col, startA = 0, skip = -1) => { let s = C(x, y, rr, { c: '#adb5bd', w: 1.2 }); for (let i = 0; i < n; i++) { if (i === skip) continue; const a = startA + i * 2 * Math.PI / 8; s += C(x + rr * Math.cos(a), y + rr * Math.sin(a), 4, { f: col }); } return s };
  const naAtom = (x, y, out = true, op = 1) => G(C(x, y, 13, { f: '#868e96' }) + T(x, y + 4, 'Na', { c: '#fff', sz: 10 }) + shell(x, y, 2, 24, BL) + shell(x, y, 8, 38, BL, .3) + (out ? C(x + 54, y, 4.5, { f: OR }) + C(x, y, 54, { c: '#adb5bd', w: 1.2 }) : ''), { op });
  const clAtom = (x, y, n = 7) => C(x, y, 13, { f: GR }) + T(x, y + 4, 'Cl', { c: '#fff', sz: 10 }) + shell(x, y, 2, 24, GR) + shell(x, y, 8, 38, GR, .3) + shell(x, y, n, 54, GR, Math.PI + .39);
  A['metals-non-metals'] = { title: 'How an ionic bond forms', steps: [
    { c: 'A sodium atom has 1 electron in its outer shell (orange). A chlorine atom has 7 and wants 8.', d: 3000, f: (t) => naAtom(95, 110) + clAtom(265, 110) + T(95, 200, 'Na: 2, 8, 1', { sz: 13, op: seg(t, .3, .6) }) + T(265, 200, 'Cl: 2, 8, 7', { sz: 13, op: seg(t, .5, .8) }) },
    { c: 'Sodium gives away its outer electron and chlorine takes it. Now both have a full outer shell of 8.', d: 3500, f: (t) => { const e = ease(seg(t, .1, .8)), x = lerp(149, 211, e), y = 110 - 30 * Math.sin(e * Math.PI);
      return G(C(95, 110, 13, { f: '#868e96' }) + T(95, 114, 'Na', { c: '#fff', sz: 10 }) + shell(95, 110, 2, 24, BL) + shell(95, 110, 8, 38, BL, .3) + C(95, 110, 54, { c: '#adb5bd', w: 1.2, op: 1 - e })) + clAtom(265, 110) + C(x, y, 4.5, { f: OR }) + Ar(150, 60, 210, 60, { c: OR, op: seg(t, 0, .3) }) } },
    { c: 'Na⁺ (lost an electron) and Cl⁻ (gained one) have opposite charges, so they pull together: an ionic bond. That is common salt, NaCl.', d: 3500, f: (t) => { const d = lerp(170, 120, ease(t)), xa = 180 - d / 2, xb = 180 + d / 2; return G(C(xa, 110, 13, { f: '#868e96' }) + T(xa, 114, 'Na', { c: '#fff', sz: 10 }) + shell(xa, 110, 2, 24, BL) + shell(xa, 110, 8, 38, BL, .3)) + G(C(xb, 110, 13, { f: GR }) + T(xb, 114, 'Cl', { c: '#fff', sz: 10 }) + shell(xb, 110, 2, 24, GR) + shell(xb, 110, 8, 38, GR, .3) + shell(xb, 110, 8, 54, GR, Math.PI + .39) + C(xb - 54, 110, 4.5, { f: OR })) + T(xa, 50, 'Na⁺', { c: BL, sz: 16 }) + T(xb, 40, 'Cl⁻', { c: GR, sz: 16 }) + T(180, 205, 'opposite charges attract', { c: PK, op: seg(t, .5, .9) }) } },
  ] };

  // 4 Carbon compounds
  const hC = (x, y) => atom(x, y, 15, INK, 'C'), hH = (x, y, op) => atom(x, y, 10, '#74c0fc', 'H', { op, sz: 10 });
  const alkane = (n, op = 1) => { const x0 = 180 - (n - 1) * 30; let s = ''; for (let i = 0; i < n; i++) { const x = x0 + i * 60; s += L(x, 110, x, 70, { op }) + L(x, 110, x, 150, { op }) + hH(x, 62, op) + hH(x, 158, op); if (i) s += L(x - 60, 110, x, 110, { w: 3 }); }
    s += L(x0, 110, x0 - 40, 110, { op }) + hH(x0 - 48, 110, op) + L(x0 + (n - 1) * 60, 110, x0 + (n - 1) * 60 + 40, 110, { op }) + hH(x0 + (n - 1) * 60 + 48, 110, op); for (let i = 0; i < n; i++) s += hC(x0 + i * 60, 110); return s };
  A['carbon-compounds'] = { title: 'Carbon makes four bonds', steps: [
    { c: 'Carbon has 4 outer electrons, so it shares them to make 4 bonds. With 4 hydrogens it forms methane, CH₄.', d: 3000, f: (t) => alkane(1, ease(t)) + T(180, 205, 'methane CH₄', { sz: 15, op: seg(t, .6, 1) }) },
    { c: 'Carbon atoms can also bond to each other to make chains. Each step adds –CH₂–: methane, ethane, propane… a homologous series.', d: 5000, f: (t) => { const n = 1 + Math.min(2, Math.floor(t * 3)); return alkane(n, 1) + T(180, 205, ['methane CH₄', 'ethane C₂H₆', 'propane C₃H₈'][n - 1], { sz: 15 }) + T(180, 25, '+ CH₂ each time', { c: OR, op: n > 1 ? 1 : 0 }) } },
    { c: 'Carbons can share two or three pairs of electrons too: ethene has a double bond (C=C) and ethyne a triple bond (C≡C).', d: 3500, f: (t) => { const dbl = t < .5, e = ease(seg(dbl ? t * 2 : (t - .5) * 2, 0, .4)); const s = L(150, 103, 210, 103, { w: 3 }) + L(150, 117, 210, 117, { w: 3 }) + (dbl ? '' : L(150, 110, 210, 110, { w: 3 }));
      const Hs = dbl ? L(150, 110, 115, 80) + L(150, 110, 115, 140) + L(210, 110, 245, 80) + L(210, 110, 245, 140) + hH(108, 74) + hH(108, 146) + hH(252, 74) + hH(252, 146) : L(150, 110, 110, 110) + L(210, 110, 250, 110) + hH(102, 110) + hH(258, 110);
      return G(Hs + s + hC(150, 110) + hC(210, 110), { op: .3 + .7 * e }) + T(180, 205, dbl ? 'ethene C₂H₄ (double bond)' : 'ethyne C₂H₂ (triple bond)', { sz: 15 }) } },
  ] };

  // 5 Life processes
  const leaf = () => P('M90 110Q180 20 290 110Q180 200 90 110Z', { f: 'rgba(64,192,87,.55)', c: GR, w: 2.5 }) + L(90, 110, 290, 110, { c: GR, w: 2 });
  const loopPt = (cx0, cy0, rx, ry, u) => [cx0 + rx * Math.cos(u * 2 * Math.PI), cy0 + ry * Math.sin(u * 2 * Math.PI)];
  A['life-processes'] = { title: 'Photosynthesis, breathing and circulation', steps: [
    { c: 'Photosynthesis: a leaf takes in carbon dioxide and water and, using sunlight, makes glucose and gives out oxygen.', d: 5000, f: (t) => { let s = leaf() + em(40, 45, '☀️', 34) + L(60, 50, 120, 85, { c: YE, w: 3, dash: '6 5', op: .8 });
      for (let i = 0; i < 3; i++) { const u = (t * 2 + i / 3) % 1; s += T(lerp(10, 150, u), 140 + i * 14, 'CO₂', { sz: 12, c: MU, op: 1 - u }) + T(lerp(200, 340, u), 60 - i * 12, 'O₂', { sz: 13, c: BL, op: u }) + T(180 + i * 18 - 18, lerp(215, 120, u), 'H₂O', { sz: 12, c: TE, op: 1 - u }); }
      return s + T(190, 114 - 8, 'glucose', { c: '#fff', sz: 13, op: seg(t, .5, .8) }) } },
    { c: 'Breathing: in the tiny air sacs of the lungs (alveoli), oxygen passes into the blood and carbon dioxide passes out.', d: 4500, f: (t) => { let s = C(150, 105, 75, { f: 'rgba(255,192,203,.5)', c: PK, w: 2.5 }) + P('M240 30Q215 105 240 190', { c: RD, w: 12, op: .35 }) + T(150, 30, 'air sac', { c: PK, sz: 12 }) + T(285, 205, 'blood', { c: RD, sz: 12 });
      for (let i = 0; i < 4; i++) { const u = (t * 1.5 + i / 4) % 1; s += C(lerp(120, 255, u), 70 + i * 22, 5, { f: RD }) + C(lerp(255, 120, u), 80 + i * 22, 5, { f: '#4c6ef5' }); }
      return s + C(40, 170, 5, { f: RD }) + T(50, 174, 'O₂', { a: 'start', sz: 11 }) + C(40, 190, 5, { f: '#4c6ef5' }) + T(50, 194, 'CO₂', { a: 'start', sz: 11 }) } },
    { c: 'Double circulation: the heart pumps blood to the lungs to pick up oxygen, then back through the heart to the whole body.', d: 5000, f: (t) => { let s = P('M180 110m-90 0a90 40 0 1 0 180 0a90 40 0 1 0 -180 0', { c: 'none' });
      s += `<ellipse cx="180" cy="60" rx="80" ry="38" fill="none" stroke="${BL}" stroke-width="3" stroke-dasharray="7 6"/>` + `<ellipse cx="180" cy="160" rx="120" ry="42" fill="none" stroke="${RD}" stroke-width="3" stroke-dasharray="7 6"/>`;
      for (let i = 0; i < 5; i++) { const a = loopPt(180, 60, 80, 38, t + i / 5), b = loopPt(180, 160, 120, 42, -t * .8 + i / 5); s += C(...a, 5, { f: i % 2 ? BL : RD }) + C(...b, 5, { f: RD }); }
      return s + em(180, 122, '❤️', 34) + em(180, 34, '🫁', 26) + T(310, 60, 'lungs', { c: BL, sz: 13 }) + T(320, 205, 'body', { c: RD, sz: 13 }) } },
  ] };

  // 6 Control and coordination: reflex arc
  const arc = [[70, 150], [150, 150], [270, 105], [290, 105], [270, 125], [150, 120], [80, 120]];
  const reflexBase = (hx = 0) => R(255, 60, 70, 110, { f: 'rgba(112,72,232,.15)', c: PU, w: 2, rx: 14 }) + T(290, 185, 'spinal cord', { c: PU, sz: 12 }) + em(40, 165, '🕯️', 32) + em(85 + hx, 140, '✋', 34) + P('M75 150L150 150L268 108', { c: OR, w: 3 }) + P('M285 116L150 120L95 120', { c: BL, w: 3 }) + T(170, 168, 'sensory nerve', { c: OR, sz: 11 }) + T(190, 110, 'motor nerve', { c: BL, sz: 11 });
  A['control-and-coordination'] = { title: 'A reflex action', steps: [
    { c: 'You touch a flame. Heat receptors in your skin fire a signal along the sensory nerve.', d: 3000, f: (t) => reflexBase() + C(...along(arc.slice(0, 3), ease(t)), 7, { f: YE, c: OR, w: 2 }) },
    { c: 'The spinal cord passes the signal straight to a motor nerve. The brain is not asked first, which saves time.', d: 2500, f: (t) => reflexBase() + C(...along(arc.slice(2, 5), ease(t)), 7, { f: YE, c: PU, w: 2 }) + T(290, 50, 'relay', { c: PU, sz: 12, op: seg(t, .2, .6) }) },
    { c: 'The motor nerve reaches the arm muscle, the muscle contracts, and your hand jerks away before you even feel the pain. That is a reflex action.', d: 3000, f: (t) => reflexBase(lerp(0, 45, ease(seg(t, .6, .9)))) + C(...along(arc.slice(4), ease(seg(t, 0, .6))), 7, { f: YE, c: BL, w: 2 }) + T(180, 30, 'hand pulls away!', { c: GR, sz: 14, op: seg(t, .7, 1) }) },
  ] };

  // 7 Reproduction
  A['reproduction'] = { title: 'How organisms reproduce', steps: [
    { c: 'Binary fission: an amoeba copies its nucleus, then pinches in the middle and splits into two new amoebae.', d: 4500, f: (t) => { const n = ease(seg(t, 0, .4)), d = 55 * ease(seg(t, .4, 1)), r = lerp(55, 40, ease(seg(t, .4, 1)));
      const body = d < 2 ? C(180, 110, r, { f: 'rgba(116,192,252,.45)', c: BL, w: 2.5 }) : C(180 - d, 110, r, { f: 'rgba(116,192,252,.45)', c: BL, w: 2.5 }) + C(180 + d, 110, r, { f: 'rgba(116,192,252,.45)', c: BL, w: 2.5 });
      return body + C(180 - Math.max(12 * n, d), 110, 11, { f: PU }) + C(180 + Math.max(12 * n, d), 110, 11, { f: PU }) + T(180, 205, t > .9 ? '1 → 2' : 'nucleus divides…', { sz: 14 }) } },
    { c: 'Budding: in yeast and Hydra a small bud grows out of the parent and later breaks off as a new individual.', d: 4000, f: (t) => { const g = ease(seg(t, 0, .6)), off = 40 * ease(seg(t, .65, 1)); return C(150, 110, 50, { f: 'rgba(250,176,5,.35)', c: OR, w: 2.5 }) + C(150, 110, 9, { f: OR }) + C(205 + 18 * g + off, 110 - 10 * g, 24 * g, { f: 'rgba(250,176,5,.35)', c: OR, w: 2.5 }) + C(205 + 18 * g + off, 110 - 10 * g, 5 * g, { f: OR }) + T(180, 205, 'bud', { c: OR, sz: 14, op: g }) } },
    { c: 'In flowers, pollen from the anther reaches the stigma. A pollen tube grows down to the ovule, fertilisation happens, and a seed forms.', d: 5000, f: (t) => { const fl = P('M180 200L180 140', { c: GR, w: 4 }) + P('M140 140Q180 175 220 140L210 70Q180 90 150 70Z', { f: 'rgba(214,51,108,.25)', c: PK, w: 2 }) + P('M180 140L180 60', { c: GR, w: 3 }) + C(180, 56, 7, { f: GR }) + L(205, 140, 235, 50, { c: '#e67700', w: 2 }) + C(237, 46, 8, { f: YE }) + C(180, 128, 9, { f: 'rgba(255,255,255,.9)', c: GR, w: 2 });
      const u = ease(seg(t, 0, .4)), px = lerp(237, 180, u), py = lerp(46, 52, u) - 25 * Math.sin(u * Math.PI); const tube = seg(t, .45, .8);
      return fl + C(px, py, 4, { f: '#e67700' }) + L(180, 60, 180, lerp(60, 122, tube), { c: '#e67700', w: 2, op: tube > 0 ? 1 : 0 }) + C(180, 128, 6 * seg(t, .8, 1), { f: '#a0522d' }) + T(280, 46, 'anther', { sz: 11, a: 'start', c: MU }) + T(120, 56, 'stigma', { sz: 11, c: MU }) + T(120, 130, 'ovule', { sz: 11, c: MU }) + T(180, 215, t > .85 ? 'seed forms ✓' : '', { c: GR, sz: 13 }) } },
  ] };

  // 8 Heredity: Punnett square
  const plant = (x, y, tall, op = 1) => { const h = tall ? 46 : 20; return G(L(x, y, x, y - h, { c: GR, w: 3 }) + P(`M${x} ${y - h * .5}q-12 -6 -14 -14q12 2 14 14M${x} ${y - h * .7}q12 -6 14 -14q-12 2 -14 14`, { c: GR, f: 'rgba(64,192,87,.5)', w: 1.5 }) + C(x, y - h - 3, 4, { f: PK }), { op }) };
  const cells = [['TT', 1], ['Tt', 1], ['Tt', 1], ['tt', 0]];
  A['heredity'] = { title: 'Mendel’s cross and the 3 : 1 ratio', steps: [
    { c: 'Tall (T) is dominant and short (t) is recessive. Cross two plants that each carry one of each: Tt × Tt.', d: 3000, f: (t) => plant(100, 160, 1) + plant(260, 160, 1) + T(100, 185, 'Tt', { sz: 16 }) + T(260, 185, 'Tt', { sz: 16 }) + T(180, 120, '×', { sz: 28, op: seg(t, .3, .6) }) + T(180, 40, 'both look tall', { c: MU, op: seg(t, .5, .9) }) },
    { c: 'Each parent passes on one letter. The grid shows all four ways they can combine: TT, Tt, Tt, tt.', d: 4500, f: (t) => { let s = R(130, 45, 140, 140, { c: INK, w: 2 }) + L(200, 45, 200, 185) + L(130, 115, 270, 115) + T(165, 38, 'T', { c: BL, sz: 15 }) + T(235, 38, 't', { c: BL, sz: 15 }) + T(118, 85, 'T', { c: OR, sz: 15 }) + T(118, 155, 't', { c: OR, sz: 15 });
      cells.forEach(([g], k) => { const x = 165 + (k % 2) * 70, y = 86 + Math.floor(k / 2) * 70; s += T(x, y, g, { sz: 18, op: seg(t, .15 + k * .2, .3 + k * .2) }); }); return s } },
    { c: 'Any plant with at least one T is tall. So 3 tall : 1 short, exactly the ratio Mendel counted in his pea plants.', d: 3500, f: (t) => { let s = R(130, 45, 140, 140, { c: INK, w: 2 }) + L(200, 45, 200, 185) + L(130, 115, 270, 115);
      cells.forEach(([g, tall], k) => { const x = 165 + (k % 2) * 70, y = 45 + Math.floor(k / 2) * 70; s += R(x - 35, y, 70, 70, { f: tall ? 'rgba(64,192,87,.15)' : 'rgba(214,51,108,.15)', op: seg(t, k * .15, k * .15 + .2) }) + plant(x + 12, y + 62, tall, seg(t, k * .15, k * .15 + .2)) + T(x - 14, y + 20, g, { sz: 13 }); });
      return s + T(320, 100, '3 tall', { c: GR, sz: 16, op: seg(t, .7, 1) }) + T(320, 125, '1 short', { c: PK, sz: 16, op: seg(t, .75, 1) }) } },
  ] };

  // 9 Light
  A['light'] = { title: 'Reflection, refraction and lenses', steps: [
    { c: 'Reflection: the ray bounces off the mirror so that the angle of incidence equals the angle of reflection (i = r).', d: 5000, f: (t) => { const i = (25 + 30 * Math.sin(t * Math.PI)) * Math.PI / 180, x0 = 180, y0 = 180, len = 150;
      return R(40, 180, 280, 8, { f: '#ced4da', c: INK, w: 1 }) + L(x0, 30, x0, 180, { c: MU, dash: '5 4', w: 1.5 }) + Ar(x0 - len * Math.sin(i), y0 - len * Math.cos(i), x0 - 6 * Math.sin(i), y0 - 6 * Math.cos(i), { c: OR, w: 3 }) + Ar(x0, y0, x0 + len * Math.sin(i), y0 - len * Math.cos(i), { c: OR, w: 3 }) + T(x0 - 20, 140, `i = ${Math.round(i * 180 / Math.PI)}°`, { a: 'end', c: OR, sz: 12 }) + T(x0 + 20, 140, `r = ${Math.round(i * 180 / Math.PI)}°`, { a: 'start', c: OR, sz: 12 }) + T(180, 22, 'normal', { c: MU, sz: 11 }) } },
    { c: 'Refraction: light slows down in glass and bends towards the normal. It bends back when it comes out, so the ray leaves parallel to how it entered.', d: 4000, f: (t) => { const pts = [[60, 20], [130, 80], [165, 150], [235, 210]]; return R(30, 80, 300, 70, { f: 'rgba(116,192,252,.3)', c: BL, w: 1.5 }) + T(300, 120, 'glass', { c: BL, sz: 12 }) + L(130, 40, 130, 120, { c: MU, dash: '4 4', w: 1 }) + L(165, 110, 165, 190, { c: MU, dash: '4 4', w: 1 }) + poly(pts, ease(t), { c: OR, w: 3 }) + T(100, 70, 'bends in', { sz: 11, c: OR, op: seg(t, .35, .6), a: 'end' }) + T(200, 170, 'bends out', { sz: 11, c: OR, op: seg(t, .7, .9), a: 'start' }) } },
    { c: 'A convex lens bends parallel rays inwards so they all meet at one point, the focus F. That is how a magnifying glass can burn paper.', d: 4000, f: (t) => { let s = `<ellipse cx="160" cy="110" rx="14" ry="80" fill="rgba(116,192,252,.35)" stroke="${BL}" stroke-width="2"/>` + L(20, 110, 340, 110, { c: MU, w: 1, dash: '3 4' }) + C(260, 110, 4, { f: PK }) + T(260, 132, 'F', { c: PK, sz: 14 });
      [55, 82, 110, 138, 165].forEach((y) => { const pts = [[20, y], [160, y], [260, 110], [330, 110 + (110 - y) * .7]]; s += poly(pts, ease(t), { c: OR, w: 2.2 }); }); return s } },
  ] };

  // 10 Human eye
  const eye = (img, o = {}) => { let s = C(190, 110, 72, { f: '#fff', c: INK, w: 2.5 }) + P('M258 70Q272 110 258 150', { c: PK, w: 5 }) + T(290, 70, 'retina', { c: PK, sz: 11, a: 'start' }) + `<ellipse cx="135" cy="110" rx="9" ry="30" fill="rgba(116,192,252,.5)" stroke="${BL}" stroke-width="2"/>`;
    if (o.glasses) s += P('M78 72L90 72L84 110L90 148L78 148L84 110Z', { f: 'rgba(116,192,252,.4)', c: BL, w: 2 });
    return s };
  const raysEye = (t, focus, pre) => { let s = ''; [80, 140].forEach((y) => { const pts = pre ? [[10, y], [84, y], [135, y + (y < 110 ? -6 : 6)], [focus, 110], [265, 110 + (110 - y) * .4 * (focus < 255 ? -1 : 0)]] : [[10, y], [135, y], [focus, 110], [265, 110 + (y < 110 ? 1 : -1) * (265 - focus) * .5]]; s += poly(pts, ease(t), { c: OR, w: 2.5 }); }); return s };
  A['human-eye'] = { title: 'How the eye focuses and how glasses help', steps: [
    { c: 'A healthy eye: the eye lens bends light from an object so that a sharp image forms exactly on the retina.', d: 3500, f: (t) => eye() + raysEye(t, 260) + C(260, 110, 5 * seg(t, .8, 1), { f: GR }) + T(190, 205, 'sharp image on the retina ✓', { c: GR, op: seg(t, .85, 1) }) },
    { c: 'Myopia (short-sightedness): the image of a far object forms in front of the retina, so it looks blurry.', d: 3500, f: (t) => eye() + raysEye(t, 225) + C(225, 110, 5 * seg(t, .7, .9), { f: RD }) + T(190, 205, 'image in front of retina ✗', { c: RD, op: seg(t, .85, 1) }) },
    { c: 'A concave lens in the spectacles spreads the rays a little before they enter, so the image moves back onto the retina.', d: 3500, f: (t) => eye(0, { glasses: 1 }) + raysEye(t, 260, true) + C(260, 110, 5 * seg(t, .8, 1), { f: GR }) + T(84, 170, 'concave lens', { c: BL, sz: 11 }) + T(190, 205, 'fixed ✓', { c: GR, op: seg(t, .85, 1) }) },
  ] };

  // 11 Electricity
  const loop = [[60, 50], [300, 50], [300, 180], [60, 180], [60, 50]];
  const circuit = (phase, o = {}) => { const glow = o.glow ?? 1; let s = P('M60 50L300 50L300 180L60 180Z', { w: 3 }) + R(48, 95, 24, 40, { f: '#fff', c: INK }) + L(52, 108, 68, 108, { w: 3 }) + L(56, 122, 64, 122, { w: 3 }) + T(30, 120, `${o.V}V`, { sz: 13, a: 'end' })
      + R(140, 40, 60, 20, { f: '#fff', c: INK, w: 2 }) + T(170, 33, 'R = 3 Ω', { sz: 11 }) + C(300, 115, 20, { f: `rgba(250,176,5,${.15 + .8 * glow})`, c: INK, w: 2 }) + em(300, 121, '💡', 20, .9) + C(300, 115, 34, { f: `rgba(250,176,5,${.25 * glow})` });
    if (o.open) s += R(170, 170, 50, 20, { f: '#fffdf7' }) + L(175, 180, 212, 162, { w: 3 }) + C(175, 180, 3, { f: INK }) + C(215, 180, 3, { f: INK });
    for (let i = 0; i < 12; i++) { const p = along(loop, ((i / 12 + phase) % 1 + 1) % 1); s += C(...p, 4, { f: BL }); }
    return s + T(180, 125, o.open ? 'I = 0 A' : `I = ${f1(o.V / 3)} A`, { sz: 18, c: o.open ? RD : GR }) };
  A['electricity'] = { title: 'Current, voltage and Ohm’s law', steps: [
    { c: 'Current is the flow of charge (blue dots) around a closed circuit. The cell pushes the charges along.', d: 4000, f: (t) => circuit(t * .5, { V: 3, glow: .5 }) },
    { c: 'Double the voltage from 3 V to 6 V: the current doubles too (Ohm’s law, V = IR) and the bulb glows brighter.', d: 4500, f: (t) => { const e = ease(seg(t, 0, .6)), V = Math.round(lerp(3, 6, e) * 10) / 10; return circuit(.5 * (t + .5 * e * t) * 1.6, { V, glow: lerp(.5, 1, e) }) + T(180, 150, 'V = I × R', { c: PU, sz: 13 }) } },
    { c: 'Open the switch and the circuit is broken. No complete path means no current, and the bulb goes off.', d: 3000, f: (t) => { const sl = 1 - ease(seg(t, 0, .4)); return circuit(.4 + .3 * (1 - sl * sl) * .6, { V: 6, glow: sl * .9, open: t > .05 }) } },
  ] };

  // 12 Magnetic effects
  const needle = (x, y, a, op = 1) => G(P('M-11 0L0 -4L11 0L0 4Z', { f: RD, c: 'none' }) + P('M-11 0L0 -4L0 4Z', { f: '#adb5bd', c: 'none' }), { tr: `translate(${x.toFixed(1)} ${y.toFixed(1)}) rotate(${(a * 180 / Math.PI).toFixed(1)})`, op });
  const field = (dir, t) => { let s = ''; [30, 55, 80].forEach((r, k) => { const g = ease(seg(t, k * .2, k * .2 + .4)); s += C(160, 110, r, { c: BL, w: 2, op: g, dash: '8 6' }); const a = -Math.PI / 2; s += Ar(160 + r * Math.cos(a) - 6 * dir, 110 + r * Math.sin(a), 160 + r * Math.cos(a) + 6 * dir * -1 * -1, 110 + r * Math.sin(a), { c: BL, op: g, hs: 6 }); });
    for (let i = 0; i < 8; i++) { const a = i * Math.PI / 4, x = 160 + 100 * Math.cos(a) * .66, y = 110 + 100 * Math.sin(a) * .66; s += needle(160 + 67 * Math.cos(a), 110 + 67 * Math.sin(a), a + dir * Math.PI / 2); } return s };
  A['magnetic-effects'] = { title: 'Magnetic field of a current', steps: [
    { c: 'A current through a straight wire (coming out of the screen at ⊙) makes circular magnetic field lines around it. Compass needles line up along the circles.', d: 4000, f: (t) => field(-1, t) + C(160, 110, 12, { f: '#fff', c: INK, w: 2.5 }) + C(160, 110, 3.5, { f: INK }) + T(300, 60, 'current', { sz: 12, c: MU }) + T(300, 78, 'out of screen', { sz: 12, c: MU }) + T(300, 110, 'anticlockwise', { sz: 13, c: BL, op: seg(t, .7, 1) }) },
    { c: 'Reverse the current (now into the screen at ⊗) and the field and the needles all turn round. Use the right-hand thumb rule to find the direction.', d: 4000, f: (t) => { const k = ease(seg(t, .2, .8)); let s = ''; [30, 55, 80].forEach((r) => s += C(160, 110, r, { c: BL, w: 2, dash: '8 6' }));
      for (let i = 0; i < 8; i++) { const a = i * Math.PI / 4; s += needle(160 + 67 * Math.cos(a), 110 + 67 * Math.sin(a), a - Math.PI / 2 + k * Math.PI); }
      return s + C(160, 110, 12, { f: '#fff', c: INK, w: 2.5 }) + (t < .2 ? C(160, 110, 3.5, { f: INK }) : L(152, 102, 168, 118, { w: 2.5 }) + L(168, 102, 152, 118, { w: 2.5 })) + T(300, 60, 'current', { sz: 12, c: MU }) + T(300, 78, t < .2 ? 'out of screen' : 'into screen', { sz: 12, c: MU }) + T(300, 110, t > .8 ? 'clockwise' : '', { sz: 13, c: BL }) + em(300, 160, '👍', 30, seg(t, .7, 1)) } },
    { c: 'Wind the wire into a coil (a solenoid) and the field looks just like a bar magnet’s, with a N and a S end. Add an iron core and you get an electromagnet.', d: 4000, f: (t) => { let s = ''; [[50, 1], [34, .8], [18, .6]].forEach(([dy, o]) => { s += `<path d="M120 ${110 - dy}C160 ${110 - dy - 40} ${200} ${110 - dy - 40} 240 ${110 - dy}" fill="none" stroke="${BL}" stroke-width="2" stroke-dasharray="7 6" stroke-dashoffset="${(-t * 60).toFixed(1)}" opacity="${o}"/>` + `<path d="M120 ${110 + dy}C160 ${110 + dy + 40} 200 ${110 + dy + 40} 240 ${110 + dy}" fill="none" stroke="${BL}" stroke-width="2" stroke-dasharray="7 6" stroke-dashoffset="${(-t * 60).toFixed(1)}" opacity="${o}"/>`; });
      s += L(80, 110, 280, 110, { c: BL, w: 2, dash: '7 6' }); for (let i = 0; i < 8; i++) s += `<ellipse cx="${130 + i * 14}" cy="110" rx="6" ry="28" fill="none" stroke="${OR}" stroke-width="3"/>`;
      return s + T(260, 115, 'N', { sz: 18, c: RD }) + T(100, 115, 'S', { sz: 18, c: BL }) + R(130, 104, 100, 12, { f: '#868e96', op: seg(t, .6, .9) }) + T(180, 200, 'iron core → electromagnet', { sz: 12, op: seg(t, .7, 1) }) } },
  ] };

  // 13 Our environment
  const chain = [['🌿', 'grass'], ['🦗', 'grasshopper'], ['🐸', 'frog'], ['🐍', 'snake']];
  A['our-environment'] = { title: 'Food chains and the 10% law', steps: [
    { c: 'A food chain shows who eats whom: grass → grasshopper → frog → snake. Energy passes along the arrows.', d: 4000, f: (t) => chain.map(([e, n], i) => { const op = seg(t, i * .22, i * .22 + .15), x = 50 + i * 87; return em(x, 115, e, 38, op) + T(x, 150, n, { sz: 11, op, c: MU }) + (i ? Ar(x - 70, 102, x - 26, 102, { c: OR, op, w: 2.5 }) : '') }).join('') + em(50, 50, '☀️', 30, seg(t, 0, .2)) + Ar(56, 62, 52, 80, { c: YE, w: 2, op: seg(t, 0, .2) }) },
    { c: 'Only about 10% of the energy at each level passes on to the next; the rest is used for living or lost as heat.', d: 5000, f: (t) => { const lv = [[10000, 280, GR], [1000, 200, '#82c91e'], [100, 120, OR], [10, 60, RD]]; return lv.map(([E, w, c], i) => { const op = seg(t, i * .2, i * .2 + .2), y = 175 - i * 40; return R(180 - w / 2, y, w, 34, { f: c, rx: 4, op }) + T(180, y + 22, `${chain[i][0]}  ${E} J`, { sz: 13, c: '#fff', op, w: 700 }) + (i ? T(330, y + 30, '× 10%', { c: MU, sz: 11, op }) : '') }).join('') } },
    { c: 'So very little energy reaches the top. That is why food chains are short, and there are far fewer snakes than grasshoppers.', d: 3000, f: (t) => { const lv = [[10000, 280, GR], [1000, 200, '#82c91e'], [100, 120, OR], [10, 60, RD]]; return lv.map(([E, w, c], i) => { const y = 175 - i * 40, pul = i === 3 ? 1 + .06 * Math.sin(t * 20) : 1; return R(180 - w * pul / 2, y, w * pul, 34, { f: c, rx: 4 }) + T(180, y + 22, `${chain[i][0]}  ${E} J`, { sz: 13, c: '#fff', w: 700 }) }).join('') + T(305, 30, 'only 10 J', { c: RD, sz: 13, op: seg(t, .2, .6) }) + T(305, 48, 'at the top', { c: RD, sz: 13, op: seg(t, .2, .6) }) } },
  ] };
})();
