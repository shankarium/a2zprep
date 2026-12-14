/* Class 11 Biology: one step-by-step animation per chapter (viewBox 360 × 220) */
(function () {
  const { T, L, C, R, P, Ar, G, poly, seg, ease, lerp, cl, INK, MU, BL, OR, GR, PK, PU, TE, RD, YE, LI } = AN;
  const A = window.ANIMS = window.ANIMS || {};
  const lab = (x, y, s, c = INK, sz = 12) => T(x, y, s, { sz, c });
  const stack = (items, t, col) => items.map((s, i) => { const k = seg(t, i / (items.length + 1), (i + 1) / (items.length + 1)); return R(40 + i * 8, 15 + i * 27, 280 - i * 16, 22, { rx: 6, f: col[i % col.length], op: .2 + .5 * k }) + T(180, 31 + i * 27, s, { sz: 12, op: k }) }).join('');

  A['the-living-world'] = { title: 'Classifying the mango', steps: [
    { c: 'Each step down the hierarchy is a smaller group sharing more features, ending at one species: Mangifera indica.', d: 7000, f: (t) => stack(['Kingdom: Plantae', 'Division: Angiospermae', 'Class: Dicotyledonae', 'Order: Sapindales', 'Family: Anacardiaceae', 'Genus: Mangifera', 'Species: indica'], t, [BL, OR, GR, PK, PU]) }] };

  A['biological-classification'] = { title: 'Five kingdoms', steps: [
    { c: 'Whittaker’s five kingdoms are separated by cell type (prokaryotic or eukaryotic), body organisation and how they get food.', d: 6000, f: (t) => { const k = [['Monera', 'prokaryotic', BL], ['Protista', '1-celled eukaryote', OR], ['Fungi', 'absorb food', '#868e96'], ['Plantae', 'make food', GR], ['Animalia', 'eat food', RD]]; return k.map(([n, d, c], i) => { const a = seg(t, i / 6, i / 6 + .2); return C(40 + i * 70, 100, 30, { f: c, op: .2 + .6 * a }) + T(40 + i * 70, 104, n, { sz: 11, op: a }) + T(40 + i * 70, 150, d, { sz: 9, op: a }) }).join('') } }] };

  A['plant-kingdom'] = { title: 'From water to land: plant groups', steps: [
    { c: 'Algae live in water; bryophytes on damp land; pteridophytes get xylem and phloem; gymnosperms make naked seeds; angiosperms enclose seeds in fruits.', d: 7000, f: (t) => { const g = [['Algae', BL], ['Bryophytes', TE], ['Pteridophytes', GR], ['Gymnosperms', OR], ['Angiosperms', PK]]; let o = R(0, 150, 360, 70, { f: '#d0ebff' }) + P('M0 150Q120 130 360 140V220H0Z', { f: '#d8c3a5', op: lerp(0, 1, seg(t, .1, .4)) });
      return o + g.map(([n, c], i) => { const a = seg(t, i / 6, i / 6 + .2), x = 40 + i * 70; return P(`M${x} 150V${150 - 20 - i * 18}`, { c, w: 4, op: a }) + C(x, 150 - 20 - i * 18, 8 + i * 2, { f: c, op: a }) + T(x, 205, n, { sz: 10, op: a }) }).join('') } }] };

  A['animal-kingdom'] = { title: 'Body plans: symmetry and coelom', steps: [
    { c: 'Radial symmetry: any cut through the centre gives similar halves (Hydra, starfish adults).', d: 4000, f: (t) => { let o = C(180, 100, 50, { f: PK, op: .2, c: PK }); for (let i = 0; i < 6; i++) { const a = i * Math.PI / 3; o += L(180, 100, 180 + 60 * Math.cos(a), 100 + 60 * Math.sin(a), { c: MU, dash: '3 3', op: ease(t) }) } return o + lab(180, 200, 'radial', PK, 13) } },
    { c: 'Bilateral symmetry: only one cut gives mirror halves (worms, insects, humans). Most bilateral animals also have three germ layers.', d: 4000, f: (t) => P('M180 30C240 60 240 150 180 180C120 150 120 60 180 30Z', { f: OR, op: .25, c: OR }) + L(180, 20, 180, 190, { c: RD, w: 2, dash: '4 3', op: ease(t) }) + lab(180, 205, 'bilateral', OR, 13) },
    { c: 'Coelom: a body cavity lined by mesoderm. Flatworms have none (acoelomate), roundworms a false one (pseudocoelomate), annelids onward a true coelom.', d: 5000, f: (t) => { const xs = [70, 180, 290], n = ['acoelomate', 'pseudocoelomate', 'coelomate']; return xs.map((x, i) => { const a = seg(t, i / 3, i / 3 + .3); let o = C(x, 100, 45, { f: '#e9ecef', c: INK, op: a }) + C(x, 100, 12, { f: OR, op: a }); if (i === 1) o += C(x, 100, 30, { c: BL, w: 2, op: a }); if (i === 2) o += C(x, 100, 30, { c: GR, w: 6, op: a }) + C(x, 100, 18, { c: GR, w: 6, op: a }); return o + T(x, 170, n[i], { sz: 11, op: a }) }).join('') } }] };

  A['morphology-of-flowering-plants'] = { title: 'Parts of a flower open up', steps: [
    { c: 'From outside in: sepals (calyx), petals (corolla), stamens (androecium) and the pistil (gynoecium) in the centre.', d: 6000, f: (t) => { let o = ''; const rings = [[5, 70, GR, 'sepals'], [5, 52, PK, 'petals'], [8, 32, OR, 'stamens']]; rings.forEach(([n, r, c, l], j) => { const a = ease(seg(t, j * .25, j * .25 + .3)); for (let i = 0; i < n; i++) { const an = i * 6.283 / n + j * .3; o += P(`M180 110Q${180 + r * Math.cos(an - .3)} ${110 + r * Math.sin(an - .3)} ${180 + r * a * Math.cos(an)} ${110 + r * a * Math.sin(an)}Q${180 + r * Math.cos(an + .3)} ${110 + r * Math.sin(an + .3)} 180 110`, { f: c, op: .5 * a, c }) } o += T(320, 40 + j * 22, l, { sz: 12, c, op: a }) });
      const a = ease(seg(t, .75, 1)); return o + C(180, 110, 12 * a, { f: PU }) + T(320, 106, 'pistil', { sz: 12, c: PU, op: a }) } }] };

  A['anatomy-of-flowering-plants'] = { title: 'Dicot and monocot stems', steps: [
    { c: 'Dicot stem: vascular bundles in a ring, each with cambium (open).', d: 4000, f: (t) => { let o = C(180, 110, 85, { f: '#ebfbee', c: GR, w: 2 }); for (let i = 0; i < 10; i++) { const a = i * .628, k = seg(t, i / 12, i / 12 + .2); o += C(180 + 55 * Math.cos(a), 110 + 55 * Math.sin(a), 10, { f: OR, op: k }) } return o + lab(180, 210, 'ring of open bundles', OR, 12) } },
    { c: 'Monocot stem: many smaller closed bundles scattered through the ground tissue, no secondary growth.', d: 4000, f: (t) => { let o = C(180, 110, 85, { f: '#ebfbee', c: GR, w: 2 }); const rn = AN.rng(11); for (let i = 0; i < 26; i++) { const r = 75 * Math.sqrt(rn()), a = rn() * 6.283; o += C(180 + r * Math.cos(a), 110 + r * Math.sin(a), 6, { f: BL, op: seg(t, i / 30, i / 30 + .15) }) } return o + lab(180, 210, 'scattered closed bundles', BL, 12) } }] };

  A['structural-organisation-in-animals'] = { title: 'Four kinds of animal tissue', steps: [
    { c: 'Epithelial tissue covers and lines; connective tissue supports and links; muscle tissue contracts; neural tissue carries signals.', d: 6000, f: (t) => { const k = [['Epithelial', BL], ['Connective', OR], ['Muscle', RD], ['Neural', PU]]; return k.map(([n, c], i) => { const a = seg(t, i / 5, i / 5 + .2), x = 50 + i * 87; let o = R(x - 35, 50, 70, 100, { rx: 8, f: c, op: .12 + .2 * a, c });
      if (i === 0) for (let j = 0; j < 4; j++) o += R(x - 30, 55 + j * 24, 60, 22, { c, op: a }); if (i === 1) for (let j = 0; j < 6; j++) o += C(x - 18 + (j % 3) * 18, 80 + Math.floor(j / 3) * 40, 6, { f: c, op: a }); if (i === 2) for (let j = 0; j < 5; j++) o += L(x - 30, 60 + j * 20, x + 30, 60 + j * 20, { c, w: 4, op: a }); if (i === 3) o += C(x, 80, 10, { f: c, op: a }) + L(x, 90, x, 145, { c, w: 2, op: a });
      return o + T(x, 172, n, { sz: 11, op: a }) }).join('') } }] };

  A['cell-the-unit-of-life'] = { title: 'Inside a eukaryotic cell', steps: [
    { c: 'The plasma membrane encloses cytoplasm. The nucleus holds DNA; mitochondria make ATP; ER and Golgi make and package proteins; lysosomes digest.', d: 7000, f: (t) => { let o = P('M60 40Q180 10 300 40Q340 110 300 180Q180 210 60 180Q20 110 60 40Z', { f: '#fff4e6', c: OR, w: 2 }); const parts = [[() => C(180, 110, 30, { f: PU, op: .35, c: PU }), 'nucleus', 180, 112], [() => R(90, 70, 40, 18, { rx: 9, f: RD, op: .5 }), 'mitochondrion', 110, 64], [() => P('M220 60q15 8 30 0t30 0M220 72q15 8 30 0t30 0', { c: BL, w: 2 }), 'Golgi', 250, 52], [() => C(120, 150, 9, { f: GR, op: .6 }), 'lysosome', 120, 172], [() => P('M220 150q10 -10 20 0t20 0t20 0', { c: TE, w: 2 }), 'ER', 250, 140]];
      parts.forEach(([f, n, x, y], i) => { const a = seg(t, i / 6, i / 6 + .2); o += G(f(), { op: a }) + T(x, y, n, { sz: 10, op: a }) }); return o } }] };

  A['biomolecules'] = { title: 'Enzyme and substrate', steps: [
    { c: 'A substrate fits the enzyme’s active site like a key in a lock (induced fit makes the fit tighter).', d: 4000, f: (t) => enz(t, 0) },
    { c: 'The enzyme lowers the activation energy, the bond breaks, products leave, and the enzyme is free to work again.', d: 4500, f: (t) => enz(1, t) }] };
  function enz(a, b) { let o = P('M100 160V90H150L165 110H195L210 90H260V160Z', { f: BL, op: .3, c: BL, w: 2 }) + lab(180, 185, 'enzyme', BL, 12); const y = lerp(30, 95, ease(a));
    if (b < .4) o += P(`M165 ${y}H195L210 ${y - 18}H150Z`.replace(`M165 ${y}H195L210 ${y - 18}H150Z`, `M150 ${y - 18}L165 ${y}H195L210 ${y - 18}Z`), { f: OR, c: OR });
    else { const d = ease(seg(b, .4, 1)) * 60; o += P(`M${150 - d} ${95 - 18 - d}L${165 - d} ${95 - d}H${180 - d}V${77 - d}Z`, { f: GR, c: GR }) + P(`M${180 + d} ${77 - d}V${95 - d}H${195 + d}L${210 + d} ${77 - d}Z`, { f: GR, c: GR }) }
    return o + lab(180, 20, b > .5 ? 'products released' : 'substrate', b > .5 ? GR : OR, 12) }

  A['cell-cycle-and-cell-division'] = { title: 'Mitosis step by step', steps: [
    { c: 'Prophase: chromosomes condense. Metaphase: they line up on the equator.', d: 4500, f: (t) => mit(t * .5) },
    { c: 'Anaphase: sister chromatids are pulled to opposite poles. Telophase and cytokinesis: two identical daughter cells.', d: 5000, f: (t) => mit(.5 + t * .5) }] };
  function mit(k) { const split = ease(seg(k, .55, .85)), pinch = ease(seg(k, .85, 1)); let o = P(`M80 110C80 40 ${180 - 10 * pinch} 40 ${180 - 10 * pinch} 110`.replace('', ''), { c: 'none' });
    o = R(80, 40, 200, 140, { rx: 70 - 30 * pinch, f: '#e7f5ff', c: BL, w: 2 }) + (pinch ? L(180, 40, 180, 180, { c: BL, w: 3 * pinch }) : '');
    const ys = [70, 95, 125, 150]; ys.forEach((y0, i) => { const lineY = lerp(y0, 80 + i * 20, ease(seg(k, .2, .5))), lineX = lerp(130 + i * 25, 180, ease(seg(k, .2, .5))); [-1, 1].forEach((s) => { const x = lineX + s * (4 + 70 * split); o += L(x - 2, lineY - 9, x + 2, lineY + 9, { c: PU, w: 4 }) }) });
    if (k > .3 && k < .9) o += L(100, 110, 260, 110, { c: LI, w: 1 });
    return o + lab(180, 205, k < .2 ? 'prophase' : k < .55 ? 'metaphase' : k < .85 ? 'anaphase' : 'telophase + cytokinesis', INK, 13) }

  A['photosynthesis-in-higher-plants'] = { title: 'Light makes ATP and NADPH, the Calvin cycle makes sugar', steps: [
    { c: 'Light hits the thylakoid: water splits, O₂ is released, and ATP and NADPH are made.', d: 5000, f: (t) => ps(t, 0) },
    { c: 'In the stroma, ATP and NADPH drive the Calvin cycle: CO₂ is fixed by RuBisCO and turned into sugar.', d: 5500, f: (t) => ps(1, t) }] };
  function ps(a, b) { let o = R(30, 60, 120, 100, { rx: 14, f: GR, op: .25, c: GR }) + lab(90, 52, 'thylakoid', GR, 11) + C(260, 110, 50, { c: OR, w: 3 }) + lab(260, 52, 'Calvin cycle', OR, 11);
    for (let i = 0; i < 3; i++) { const u = (a * 2 + i / 3) % 1; o += L(lerp(10, 60, u), lerp(10, 80, u), lerp(10, 60, u) + 8, lerp(10, 80, u) + 10, { c: YE, w: 3, op: a }) }
    o += lab(90, 120, 'H₂O → O₂', BL, 12) + Ar(150, 95, 205, 95, { c: INK, w: 2, op: a }) + lab(178, 88, 'ATP, NADPH', INK, 10);
    if (b) { const ang = b * 6.283; o += C(260 + 50 * Math.cos(ang), 110 + 50 * Math.sin(ang), 6, { f: OR }) + lab(260, 186, 'CO₂ → sugar', OR, 12) + Ar(330, 50, 300, 75, { c: MU, w: 2 }) + lab(340, 42, 'CO₂', MU, 11) }
    return o }

  A['respiration-in-plants'] = { title: 'Where the ATP comes from', steps: [
    { c: 'Glycolysis in the cytoplasm gives just 2 ATP per glucose. Without oxygen, that is all (fermentation).', d: 4500, f: (t) => atp(t, 2) },
    { c: 'With oxygen, the Krebs cycle and electron transport in mitochondria raise the total to about 38 ATP per glucose.', d: 5500, f: (t) => atp(t, 38) }] };
  function atp(t, n) { const shown = Math.round(lerp(n === 2 ? 0 : 2, n, ease(t))); let o = R(20, 40, 120, 120, { rx: 10, f: BL, op: .15, c: BL }) + lab(80, 34, 'cytoplasm', BL, 11) + (n > 2 ? R(160, 40, 180, 120, { rx: 40, f: RD, op: .12, c: RD }) + lab(250, 34, 'mitochondrion', RD, 11) : '');
    for (let i = 0; i < shown; i++) { const x = i < 2 ? 50 + i * 40 : 175 + ((i - 2) % 9) * 18, y = i < 2 ? 100 : 60 + Math.floor((i - 2) / 9) * 24; o += C(x, y, 7, { f: YE, c: OR }) }
    return o + lab(180, 200, `${shown} ATP`, OR, 15) }

  A['plant-growth-and-development'] = { title: 'Phototropism: auxin bends the shoot', steps: [
    { c: 'Light comes from one side. Auxin moves to the shaded side of the shoot tip.', d: 4000, f: (t) => tropo(t, 0) },
    { c: 'Cells on the shaded side elongate more, so the shoot bends towards the light.', d: 4500, f: (t) => tropo(1, ease(t)) }] };
  function tropo(a, b) { const bend = b * 40; let o = R(120, 170, 80, 30, { f: '#d8c3a5' }) + P(`M160 170Q160 110 ${160 + bend} 50`, { c: GR, w: 10 }) + T(320, 60, '☀', { sz: 34, c: YE });
    for (let i = 0; i < 3; i++) o += Ar(300, 50 + i * 15, 220, 50 + i * 15, { c: YE, w: 2 });
    for (let i = 0; i < 4; i++) o += C(lerp(166, 150, ease(a)) + bend * (1 - i / 4) * .6, 70 + i * 22, 3, { f: OR });
    return o + lab(80, 100, 'auxin on shaded side', OR, 11) }

  A['breathing-and-exchange-of-gases'] = { title: 'Breathing in and out', steps: [
    { c: 'Breathing in: the diaphragm contracts and flattens, the ribs lift, the chest gets bigger, pressure falls and air rushes in.', d: 4000, f: (t) => br(ease(t)) },
    { c: 'Breathing out: the diaphragm relaxes and domes up, the chest gets smaller and air is pushed out.', d: 4000, f: (t) => br(1 - ease(t)) }] };
  function br(k) { const w = lerp(70, 90, k), dome = lerp(150, 175, k); let o = P(`M${180 - w} 40Q${180 - w - 10} 120 ${180 - w} ${dome}Q180 ${dome - 40 * (1 - k)} ${180 + w} ${dome}Q${180 + w + 10} 120 ${180 + w} 40`, { c: INK, w: 2, f: '#fff5f5' });
    o += P(`M180 20V60M180 60Q${150 - 15 * k} 80 ${140 - 15 * k} 130M180 60Q${210 + 15 * k} 80 ${220 + 15 * k} 130`, { c: PK, w: 4 }) + C(140 - 15 * k, 130, 25 + 10 * k, { f: PK, op: .3 }) + C(220 + 15 * k, 130, 25 + 10 * k, { f: PK, op: .3 });
    o += P(`M${180 - w} ${dome}Q180 ${dome - 40 * (1 - k)} ${180 + w} ${dome}`, { c: RD, w: 3 }) + lab(320, dome, 'diaphragm', RD, 11);
    return o + Ar(180, k > .5 ? 0 : 30, 180, k > .5 ? 30 : 0, { c: BL, w: 2.5 }) + lab(240, 14, k > .5 ? 'air in' : 'air out', BL, 12) }

  A['body-fluids-and-circulation'] = { title: 'Double circulation', steps: [
    { c: 'Deoxygenated blood (blue) goes from the right ventricle to the lungs and returns oxygenated (red) to the left atrium: pulmonary circulation.', d: 5500, f: (t) => circ(t, 0) },
    { c: 'The left ventricle pumps oxygenated blood to the body; deoxygenated blood returns to the right atrium: systemic circulation. Blood passes the heart twice per round.', d: 5500, f: (t) => circ(t, 1) }] };
  function circ(t, s) { let o = R(140, 80, 40, 60, { f: BL, op: .3, c: BL }) + R(180, 80, 40, 60, { f: RD, op: .3, c: RD }) + lab(180, 160, 'heart', INK, 11) + R(120, 10, 120, 40, { rx: 18, f: PK, op: .2 }) + lab(180, 34, 'lungs', PK, 12) + R(120, 175, 120, 40, { rx: 18, f: OR, op: .2 }) + lab(180, 200, 'body', OR, 12);
    o += P('M150 80V50M210 50V80', { c: s ? LI : MU, w: 3 }) + P('M150 140V175M210 175V140', { c: s ? MU : LI, w: 3 });
    for (let i = 0; i < 4; i++) { const u = (t * 2 + i / 4) % 1; if (!s) { const p = u < .5 ? [150, lerp(80, 30, u * 2)] : [210, lerp(30, 80, (u - .5) * 2)]; o += C(p[0], p[1], 5, { f: u < .5 ? BL : RD }) } else { const p = u < .5 ? [210, lerp(140, 195, u * 2)] : [150, lerp(195, 140, (u - .5) * 2)]; o += C(p[0], p[1], 5, { f: u < .5 ? RD : BL }) } }
    return o }

  A['excretory-products-and-their-elimination'] = { title: 'How a nephron makes urine', steps: [
    { c: 'Filtration: blood pressure pushes water, salts, glucose and urea from the glomerulus into Bowman’s capsule (not blood cells or big proteins).', d: 5000, f: (t) => neph(t, 0) },
    { c: 'Reabsorption: along the tubule, glucose, most water and salts go back into the blood. What is left, with urea, becomes urine.', d: 5500, f: (t) => neph(1, t) }] };
  function neph(a, b) { const pts = [[85, 70], [130, 80], [110, 115], [95, 140], [120, 170], [200, 170], [240, 140], [250, 100], [280, 65], [320, 60], [320, 200]];
    const along = (u) => { let tot = 0; const ls = []; for (let i = 1; i < pts.length; i++) { const l = Math.hypot(pts[i][0] - pts[i - 1][0], pts[i][1] - pts[i - 1][1]); ls.push(l); tot += l } let d = cl(u) * tot; for (let i = 0; i < ls.length; i++) { if (d <= ls[i]) { const f = d / ls[i]; return [lerp(pts[i][0], pts[i + 1][0], f), lerp(pts[i][1], pts[i + 1][1], f)] } d -= ls[i] } return pts[pts.length - 1] };
    let o = C(60, 60, 28, { c: RD, w: 2 }) + C(60, 60, 16, { f: RD, op: .4 }) + P('M' + pts.map((p) => p.join(' ')).join('L'), { c: OR, w: 8, op: .35 });
    [['glucose', GR, .25], ['water', BL, .4], ['urea', '#b08900', 2]].forEach(([n, c, leave], i) => { const u = .12 * ease(a) + .88 * ease(b) - i * .04; let [x, y] = along(Math.max(0, u)); if (u > leave) { const [lx, ly] = along(leave); x = lx; y = ly - 60 * ease(cl((u - leave) * 4)) } o += C(x, y, 6, { f: c }) });
    return o + lab(60, 20, 'glomerulus', RD, 11) + lab(240, 20, b > .4 ? 'glucose, water back to blood ↑' : '', GR, 11) + lab(300, 214, b > .85 ? 'urine (urea)' : '', '#b08900', 11) + [['glucose', GR], ['water', BL], ['urea', '#b08900']].map(([n, c], i) => C(20 + i * 70, 205, 5, { f: c }) + T(30 + i * 70, 209, n, { sz: 10, a: 'start', c: MU })).join('') }

  A['locomotion-and-movement'] = { title: 'Sliding filaments', steps: [
    { c: 'Relaxed sarcomere: thin actin filaments (blue) from each Z line partly overlap thick myosin (red).', d: 3500, f: () => sarc(0) },
    { c: 'Calcium is released, myosin heads pull actin inward using ATP. The Z lines move closer; the I band and H zone shrink, the A band stays the same.', d: 5500, f: (t) => sarc(ease(t)) }] };
  function sarc(k) { const z = lerp(30, 70, k); let o = L(z, 40, z, 180, { w: 4 }) + L(360 - z, 40, 360 - z, 180, { w: 4 });
    [70, 110, 150].forEach((y) => { o += L(z, y, z + 110, y, { c: BL, w: 4 }) + L(360 - z, y, 360 - z - 110, y, { c: BL, w: 4 }) });
    [90, 130].forEach((y) => { o += L(110, y, 250, y, { c: RD, w: 8 }) });
    return o + lab(180, 205, `sarcomere length ${(360 - 2 * z).toFixed(0)}`, INK, 12) + lab(180, 30, 'A band (myosin) unchanged', RD, 11) }

  A['neural-control-and-coordination'] = { title: 'An impulse travels along a neuron', steps: [
    { c: 'At rest the inside is negative (−70 mV). When stimulated, Na⁺ rushes in and that spot becomes positive: an action potential.', d: 4000, f: (t) => imp(t * .2) },
    { c: 'The positive spot triggers the next patch, so the impulse runs along the axon; behind it K⁺ leaves and the membrane resets.', d: 5500, f: (t) => imp(.2 + .8 * t) }] };
  function imp(k) { let o = R(20, 80, 320, 60, { rx: 30, f: '#fff4e6', c: OR, w: 2 }); const x0 = 30 + k * 300;
    for (let x = 30; x <= 330; x += 20) { const near = Math.abs(x - x0) < 20, past = x < x0 - 20; o += T(x, 74, near ? '−' : '+', { sz: 13, c: near ? BL : RD }) + T(x, 102, near ? '+' : '−', { sz: 13, c: near ? RD : BL }) }
    return o + R(x0 - 15, 82, 30, 56, { f: YE, op: .5 }) + lab(x0, 56, 'Na⁺ in', OR, 11) + lab(180, 175, 'top row: outside · lower row: inside', MU, 10) + lab(180, 200, 'impulse →', INK, 13) }

  A['chemical-coordination-and-integration'] = { title: 'Insulin and glucagon keep blood sugar steady', steps: [
    { c: 'After a meal blood glucose rises. β cells release insulin, cells take up glucose, the liver stores it as glycogen, and the level falls back.', d: 5000, f: (t) => glu(t, true) },
    { c: 'When glucose falls (fasting), α cells release glucagon; the liver breaks down glycogen and releases glucose: negative feedback.', d: 5000, f: (t) => glu(t, false) }] };
  function glu(t, high) { const lvl = high ? lerp(150, 90, ease(seg(t, .3, 1))) : lerp(45, 90, ease(seg(t, .3, 1))); let o = L(40, 190, 340, 190, { c: MU }) + L(40, 20, 40, 190, { c: MU }) + L(40, 190 - 90, 340, 190 - 90, { c: GR, dash: '5 4' }) + lab(320, 92, 'normal', GR, 11);
    o += C(190, 190 - lvl, 8, { f: high ? RD : BL }) + lab(110, 30, high ? 'insulin ↓ glucose' : 'glucagon ↑ glucose', high ? RD : BL, 13);
    return o + lab(70, 205, 'blood glucose', MU, 11) }
})();
