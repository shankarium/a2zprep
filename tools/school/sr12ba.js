/* Class 12 Biology: one step-by-step animation per chapter (viewBox 360 × 220) */
(function () {
  const { T, L, C, R, P, Ar, G, poly, seg, ease, lerp, cl, INK, MU, BL, OR, GR, PK, PU, TE, RD, YE, LI } = AN;
  const A = window.ANIMS = window.ANIMS || {};
  const lab = (x, y, s, c = INK, sz = 12) => T(x, y, s, { sz, c });

  A['sexual-reproduction-in-flowering-plants'] = { title: 'Double fertilisation', steps: [
    { c: 'A pollen grain lands on the stigma and grows a pollen tube down the style towards the ovule.', d: 4500, f: (t) => flower(ease(t), 0) },
    { c: 'The tube enters the embryo sac and releases two male gametes. One fuses with the egg (zygote, 2n); the other fuses with the two polar nuclei (endosperm, 3n).', d: 5500, f: (t) => flower(1, ease(t)) }] };
  function flower(k, f) { let o = P('M180 20V150', { c: PU, w: 14, op: .25 }) + C(180, 20, 14, { f: PU, op: .5 }) + R(120, 140, 120, 70, { rx: 50, f: GR, op: .2, c: GR }) + R(150, 150, 60, 50, { rx: 25, f: '#fff', c: PK, w: 2 });
    o += C(180, 160, 5, { f: PK }) + C(172, 178, 4, { f: OR }) + C(188, 178, 4, { f: OR }) + lab(240, 172, 'egg', PK, 11) + lab(240, 190, 'polar nuclei', OR, 11);
    o += C(186, 12, 6, { f: YE, c: OR }) + P(`M186 18V${lerp(18, 150, k)}`, { c: OR, w: 2.5 });
    if (f > 0) { o += C(lerp(180, 180, f), lerp(150, 160, f), 3, { f: BL }) + C(lerp(184, 180, f), lerp(150, 178, f), 3, { f: BL });
      if (f > .9) o += lab(90, 160, 'zygote 2n', GR, 12) + lab(90, 185, 'endosperm 3n', OR, 12) }
    return o + lab(110, 24, 'stigma', PU, 11) }

  A['human-reproduction'] = { title: 'From fertilisation to implantation', steps: [
    { c: 'Ovulation: the egg is released and enters the oviduct. Sperm meet it in the ampulla and one fertilises it.', d: 4500, f: (t) => tube(t, 0) },
    { c: 'The zygote divides as it travels: 2, 4, 8 cells, a morula, then a hollow blastocyst, which implants in the uterus wall about a week later.', d: 6000, f: (t) => tube(1, t) }] };
  function tube(a, b) { let o = P('M30 60C90 60 120 110 170 110S260 120 300 150', { c: PK, w: 26, op: .15 }) + R(280, 130, 70, 80, { rx: 20, f: PK, op: .12, c: PK }) + lab(60, 40, 'ovary → oviduct', PK, 11) + lab(315, 125, 'uterus', PK, 11);
    if (!b) { const x = lerp(40, 150, ease(a)); o += C(x, 64 + (x - 40) * .35, 8, { f: OR }); for (let i = 0; i < 4; i++) o += C(lerp(320, 160, ease(seg(a, i * .1, .8))), 140 - i * 6, 2.5, { f: BL }) }
    else { const x = lerp(150, 310, ease(b)), y = 105 + (x - 150) * .25, n = Math.min(16, Math.pow(2, Math.floor(b * 5)));
      for (let i = 0; i < n; i++) { const a2 = i / n * 6.28; o += C(x + (n > 1 ? 7 * Math.cos(a2) : 0), y + (n > 1 ? 7 * Math.sin(a2) : 0), n > 8 ? 3 : 5, { f: OR }) }
      o += lab(180, 210, b < .4 ? 'cleavage' : b < .75 ? 'morula' : 'blastocyst implants', GR, 13) }
    return o }

  A['reproductive-health'] = { title: 'How a Copper-T and the pill work', steps: [
    { c: 'A copper-releasing IUD sits in the uterus. Copper ions reduce sperm movement and their ability to fertilise.', d: 4500, f: (t) => { let o = R(110, 60, 140, 110, { rx: 40, f: PK, op: .12, c: PK }) + P('M180 80V150M150 80H210', { c: '#b5651d', w: 4 }); for (let i = 0; i < 5; i++) { const y = 190 - 60 * ease(seg(t, i * .1, .6)); o += C(170 + i * 6, y, 3, { f: BL }) + L(170 + i * 6, y, 170 + i * 6 + 4 * Math.sin(t * 40 * (1 - t)), y + 10, { c: BL, w: 1 }) } return o + lab(180, 40, 'Cu ions slow sperm', '#b5651d', 13) } },
    { c: 'Oral pills contain hormones (progestogen alone or with oestrogen) that stop ovulation, so no egg is released.', d: 4500, f: (t) => C(120, 110, 40, { f: PK, op: .15, c: PK }) + C(120, 110, 10, { f: OR, op: 1 - ease(t) }) + Ar(160, 110, 230, 110, { c: OR, w: 2, op: 1 - ease(t) }) + T(280, 115, '✕', { sz: 30, c: RD, op: ease(t) }) + lab(180, 190, 'no ovulation', RD, 13) }] };

  A['principles-of-inheritance-and-variation'] = { title: 'A monohybrid cross in a Punnett square', steps: [
    { c: 'Each Tt parent makes two kinds of gametes, T and t, in equal numbers (segregation).', d: 3500, f: (t) => pun(t, 0) },
    { c: 'Fill each box by combining one gamete from each parent: TT, Tt, Tt, tt. Three are tall, one is dwarf: 3 : 1.', d: 6000, f: (t) => pun(1, t) }] };
  function pun(a, b) { let o = R(120, 50, 160, 140, { c: INK, w: 2 }) + L(200, 50, 200, 190, { w: 2 }) + L(120, 120, 280, 120, { w: 2 });
    o += T(160, 40, 'T', { sz: 18, op: a }) + T(240, 40, 't', { sz: 18, op: a }) + T(100, 92, 'T', { sz: 18, op: a }) + T(100, 162, 't', { sz: 18, op: a });
    [['TT', 160, 92, GR], ['Tt', 240, 92, GR], ['Tt', 160, 162, GR], ['tt', 240, 162, OR]].forEach(([s, x, y, c], i) => { const k = seg(b, i * .2, i * .2 + .2); o += R(x - 38, y - 30, 76, 66, { f: c, op: .15 * k }) + T(x, y + 4, s, { sz: 18, c, op: k }) });
    return o + T(180, 212, b > .85 ? '3 tall : 1 dwarf' : '', { sz: 14 }) }

  A['molecular-basis-of-inheritance'] = { title: 'Semi-conservative replication', steps: [
    { c: 'Helicase unzips the double helix. Each old strand (blue) will act as a template.', d: 4000, f: (t) => rep(ease(t), 0) },
    { c: 'New nucleotides (orange) pair with each template: A with T, G with C. Each daughter DNA has one old and one new strand.', d: 6000, f: (t) => rep(1, ease(t)) }] };
  function rep(u, n) { const s = 'ATGCCGTA', p = { A: 'T', T: 'A', G: 'C', C: 'G' }; let o = '';
    [...s].forEach((c, i) => { const x = 40 + i * 38, open = u * (i < 8 ? 1 : 0), dy = 18 + 40 * open;
      o += R(x - 14, 110 - dy - 16, 28, 16, { f: BL, op: .8 }) + T(x, 110 - dy - 4, c, { c: '#fff', sz: 11 }) + R(x - 14, 110 + dy, 28, 16, { f: BL, op: .8 }) + T(x, 110 + dy + 12, p[c], { c: '#fff', sz: 11 });
      const k = seg(n, i / 10, i / 10 + .2); if (k > 0) o += R(x - 14, 110 - dy, 28, 16, { f: OR, op: k }) + T(x, 110 - dy + 12, p[c], { c: '#fff', sz: 11, op: k }) + R(x - 14, 110 + dy - 16, 28, 16, { f: OR, op: k }) + T(x, 110 + dy - 4, c, { c: '#fff', sz: 11, op: k }) });
    return o + T(180, 212, n > .9 ? 'each copy = 1 old + 1 new strand' : '', { sz: 13 }) }

  A['evolution'] = { title: 'Natural selection in peppered moths', steps: [
    { c: 'Before industry, tree bark was pale with lichens. Pale moths were hidden; dark moths were easily seen and eaten by birds.', d: 4500, f: (t) => moths('#e9ecef', t, 0) },
    { c: 'Soot darkened the bark. Now dark moths were hidden and survived better, so over generations most moths became dark.', d: 5500, f: (t) => moths('#495057', t, 1) }] };
  function moths(bark, t, sooty) { let o = R(20, 20, 320, 170, { f: bark, rx: 10 }); const rn = AN.rng(sooty ? 9 : 4);
    for (let i = 0; i < 12; i++) { const dark = sooty ? i < lerp(4, 10, ease(t)) : i < 3, x = 40 + rn() * 280, y = 40 + rn() * 130, seen = sooty ? !dark : dark;
      o += G(P(`M${x} ${y}l-12 -6 2 12Z M${x} ${y}l12 -6 -2 12Z`, { c: 'none', f: dark ? '#212529' : '#f1f3f5' }), { op: seen ? 1 - .7 * ease(t) : 1 }) }
    return o + lab(180, 210, sooty ? 'dark form increases' : 'pale form common', sooty ? GR : INK, 13) }

  A['human-health-and-disease'] = { title: 'Primary and secondary immune response', steps: [
    { c: 'First infection: the body takes days to make antibodies, and the response is small. Memory cells are formed.', d: 4500, f: (t) => imm(t, 0) },
    { c: 'Second infection by the same pathogen: memory cells respond fast and strongly, so the illness is mild or absent. Vaccines use this.', d: 5000, f: (t) => imm(1, t) }] };
  function imm(a, b) { const sx = (d) => 30 + d * 5, sy = (v) => 190 - v * 1.5; let o = L(30, 190, 340, 190, { c: MU }) + L(30, 20, 30, 190, { c: MU }) + lab(190, 210, 'days →', MU, 11) + lab(70, 30, 'antibody level', MU, 11);
    const f1 = (d) => 30 * Math.exp(-Math.pow((d - 14) / 5, 2)), f2 = (d) => 100 * Math.exp(-Math.pow((d - 38) / 4, 2));
    const pts1 = [], pts2 = []; for (let d = 0; d <= 60; d++) { pts1.push([sx(d), sy(f1(d))]); pts2.push([sx(d), sy(f1(d) + f2(d))]) }
    o += poly(pts1, a, { c: BL, w: 3 }); if (b) o += poly(pts2.slice(30), b, { c: GR, w: 3 }) + lab(285, 90, 'secondary:', GR, 12) + lab(285, 106, 'fast, strong', GR, 12);
    return o + lab(110, 190 - 30 * 1.5 - 12, 'primary', BL, 12) + L(sx(0), 190, sx(0), 180, { c: RD, w: 3 }) + (b ? L(sx(30), 190, sx(30), 180, { c: RD, w: 3 }) : '') }

  A['microbes-in-human-welfare'] = { title: 'Sewage treatment', steps: [
    { c: 'Primary treatment: grit and large solids settle out. The liquid above goes on.', d: 4000, f: (t) => sew(t, 0) },
    { c: 'Secondary treatment: air is bubbled in; microbes form flocs and eat the organic matter, so BOD falls sharply. The sludge goes to digesters that make biogas.', d: 6000, f: (t) => sew(1, t) }] };
  function sew(a, b) { let o = R(20, 80, 140, 100, { f: '#c0a080', op: .5, c: INK }) + R(200, 80, 140, 100, { f: '#d0ebff', c: INK }) + Ar(160, 110, 198, 110, { w: 2 });
    o += R(22, 180 - 30 * ease(a), 136, 30 * ease(a), { f: '#8d6e63' }) + lab(90, 72, 'primary', INK, 12) + lab(270, 72, 'aeration tank', INK, 12);
    if (b) { for (let i = 0; i < 8; i++) { const y = 175 - ((b * 120 + i * 15) % 90); o += C(215 + i * 16, y, 3, { f: '#fff', c: BL }) } for (let i = 0; i < 5; i++) o += C(225 + i * 24, 130 + 10 * Math.sin(i + b * 8), 7 - 3 * b, { f: GR, op: .7 }); o += lab(270, 205, `BOD ${Math.round(lerp(300, 20, b))} mg/L`, GR, 13) }
    return o }

  A['biotechnology-principles-and-processes'] = { title: 'Making recombinant DNA', steps: [
    { c: 'The same restriction enzyme (EcoRI) cuts the plasmid and the DNA with the gene, leaving matching sticky ends.', d: 4500, f: (t) => rdna(ease(t), 0) },
    { c: 'The gene fits into the opened plasmid and DNA ligase seals the joins: recombinant DNA, ready to be put into a bacterium.', d: 5000, f: (t) => rdna(1, ease(t)) }] };
  function rdna(a, b) { const gap = a * 30 * (1 - b); let o = P(`M${120 - gap * .3} 60A60 60 0 1 0 ${180 + gap * .3} 60`.replace('A60 60 0 1 0', 'A70 70 0 1 0'), { c: BL, w: 6 });
    o = ''; const cx = 120, cy = 120, r = 60, ga = lerp(0, .5, a) * (1 - b); o += P(`M${cx + r * Math.cos(-1.57 + ga)} ${cy + r * Math.sin(-1.57 + ga)}A${r} ${r} 0 1 1 ${cx + r * Math.cos(-1.57 - ga)} ${cy + r * Math.sin(-1.57 - ga)}`, { c: BL, w: 6 });
    const gx = lerp(270, cx, b), gy = lerp(120, cy - r, b); o += L(gx - 20 * (1 - b) - 14 * b, gy, gx + 20 * (1 - b) + 14 * b, gy, { c: OR, w: 7 });
    if (b < .1) o += L(220, 120, 250, 120, { c: MU, w: 4 }) + L(290, 120, 330, 120, { c: MU, w: 4 });
    return o + lab(120, 205, 'plasmid (vector)', BL, 12) + lab(280, 100, b < .5 ? 'gene of interest' : '', OR, 12) + (b > .9 ? lab(250, 60, 'ligase seals ✓', GR, 13) : '') }

  A['biotechnology-and-its-applications'] = { title: 'How Bt toxin protects cotton', steps: [
    { c: 'Bt cotton makes an inactive Cry protein (protoxin). A bollworm eats the leaf.', d: 4000, f: (t) => bt(t, 0) },
    { c: 'In the alkaline gut of the insect the protoxin turns active, binds the gut lining and makes pores. The cells swell and burst, and the insect dies.', d: 5500, f: (t) => bt(1, t) }] };
  function bt(a, b) { let o = P('M40 160Q90 60 160 160Z', { f: GR, op: .5, c: GR }); for (let i = 0; i < 4; i++) o += C(70 + i * 22, 140, 4, { f: PU });
    const x = lerp(260, 140, ease(seg(a, 0, .8))); o += G(R(x, 120, 90, 30, { rx: 15, f: '#a9e34b', c: GR, op: 1 - .5 * b }));
    if (b) for (let i = 0; i < 4; i++) o += C(x + 18 + i * 18, 135, 4 + 4 * b, { f: RD, op: b });
    return o + lab(100, 40, 'Cry protoxin in leaf', PU, 12) + (b > .5 ? lab(240, 190, 'gut pH alkaline → toxin active', RD, 12) : '') }

  A['organisms-and-populations'] = { title: 'Exponential and logistic growth', steps: [
    { c: 'With unlimited food and space a population grows faster and faster: a J-shaped (exponential) curve.', d: 4500, f: (t) => grow(t, 0) },
    { c: 'With limited resources growth slows and levels off at the carrying capacity K: an S-shaped (logistic) curve.', d: 5000, f: (t) => grow(1, t) }] };
  function grow(a, b) { const sx = (x) => 40 + x * 28, sy = (y) => 190 - y * 1.6; let o = L(40, 190, 340, 190, { c: MU }) + L(40, 20, 40, 190, { c: MU }) + lab(190, 210, 'time →', MU, 11);
    const e = [], l = []; for (let x = 0; x <= 10; x += .1) { if (3 * Math.exp(.4 * x) < 105) e.push([sx(x), sy(3 * Math.exp(.4 * x))]); l.push([sx(x), sy(90 / (1 + 29 * Math.exp(-.7 * x)))]) }
    o += poly(e, a, { c: OR, w: 3 }) + lab(250, 30, 'J: exponential', OR, 12);
    if (b) o += L(40, sy(90), 340, sy(90), { c: MU, dash: '5 4' }) + lab(320, sy(90) - 6, 'K', INK, 13) + poly(l, b, { c: GR, w: 3 }) + lab(250, 110, 'S: logistic', GR, 12);
    return o }

  A['ecosystem'] = { title: 'Energy flows up the food chain', steps: [
    { c: 'Plants trap sunlight: say 10 000 J of energy ends up in the grass.', d: 3500, f: (t) => chain(t, 0) },
    { c: 'At each step only about 10% passes on; the rest is used in living or lost as heat. 10 000 → 1000 → 100 → 10 J.', d: 6000, f: (t) => chain(1, t) }] };
  function chain(a, b) { const lv = [['grass', 10000, GR], ['grasshopper', 1000, '#a9e34b'], ['frog', 100, OR], ['snake', 10, RD]]; let o = T(40, 40, '☀', { sz: 34, c: YE, op: a });
    lv.forEach(([n, e, c], i) => { const k = i === 0 ? ease(a) : ease(seg(b, (i - 1) / 3, i / 3)); const w = 60 * Math.pow(e / 10000, .25); o += R(60 + i * 75, 150 - w, 60, w, { f: c, op: .25 + .6 * k, c }) + T(90 + i * 75, 170, n, { sz: 11, op: k }) + T(90 + i * 75, 140 - w, `${e} J`, { sz: 12, op: k });
      if (i && k > .2) o += Ar(90 + (i - 1) * 75 + 30, 100, 90 + i * 75 - 30, 100, { c: MU, w: 1.5, op: k }) });
    return o + (b > .9 ? lab(180, 205, '≈ 10% passes on at each step', INK, 13) : '') }

  A['biodiversity-and-conservation'] = { title: 'Species–area relationship', steps: [
    { c: 'Survey bigger and bigger areas and you find more species, but each extra area adds fewer new ones.', d: 5000, f: (t) => sar(t, 0) },
    { c: 'On log–log axes the points form a straight line: log S = log C + z log A. The slope z is the rate at which species richness grows with area.', d: 5000, f: (t) => sar(1, t) }] };
  function sar(a, b) { let o = L(40, 190, 340, 190, { c: MU }) + L(40, 20, 40, 190, { c: MU }); const pts = [];
    for (let x = 0; x <= 10; x += .25) { const S = b ? lerp(Math.pow(1 + x * 10, .35) * 30, 20 + 12 * x, ease(b)) : Math.pow(1 + x * 10, .35) * 30; pts.push([40 + x * 29, 190 - S]) }
    o += poly(pts, a, { c: b ? PU : BL, w: 3 }); 
    return o + lab(190, 210, b ? 'log A →' : 'area A →', MU, 11) + lab(90, 30, b ? 'log S' : 'species S', MU, 11) }
})();
