/* Commerce animation helpers (viewBox 360 × 220). Declarative scenes built on AN. */
(function () {
  const { T, L, R, Ar, ease, seg, lerp, cl, INK, MU, BL, OR, GR, PK, PU, TE, RD, YE, LI } = AN;
  const COL = [BL, OR, GR, PK, PU, TE];
  const PA = window.PA = {
    COL,
    // stacked bars: rows = [{l:label, p:[[value, colour, text]]}], max = scale total
    bars(t, rows, max, o = {}) {
      const x0 = o.x0 || 112, W = o.w || 232, h = o.h || 30, gap = o.gap || 22, y0 = o.y0 || 40;
      let s = o.title ? T(180, 22, o.title, { sz: 13 }) : '';
      rows.forEach((r, i) => {
        const y = y0 + i * (h + gap), k = ease(seg(t, i * .5 / rows.length, i * .5 / rows.length + .5));
        s += T(x0 - 8, y + h / 2 + 5, r.l, { a: 'end', sz: 12 }) + R(x0, y, W, h, { f: LI, rx: 4 });
        let x = x0;
        r.p.forEach(([v, c, tx]) => { const w = W * v / max * k; s += R(x, y, w, h, { f: c, rx: 3 }); if (tx && k > .9 && w > tx.length * 6.5) s += T(x + w / 2, y + h / 2 + 5, tx, { c: '#fff', sz: 12 }); x += w; });
      });
      return s;
    },
    // flow chart: items = [label lines joined with '|'], appear one by one, left to right in rows of `per`
    flow(t, items, o = {}) {
      const per = o.per || 3, bw = o.bw || 96, bh = o.bh || 46, gx = (360 - per * bw) / (per + 1), gy = o.gy || 30;
      const rows = Math.ceil(items.length / per), y0 = o.y0 || (220 - rows * bh - (rows - 1) * gy) / 2;
      let s = '';
      items.forEach((it, i) => {
        const r = Math.floor(i / per), c = r % 2 ? per - 1 - (i % per) : i % per;
        const x = gx + c * (bw + gx), y = y0 + r * (bh + gy), k = seg(t, i / items.length, (i + .8) / items.length);
        if (k <= 0) return;
        const col = (o.cols || COL)[i % (o.cols || COL).length];
        s += AN.G(R(x, y, bw, bh, { rx: 8, f: '#fff', c: col, w: 2 }) + it.split('|').map((ln, j, a) => T(x + bw / 2, y + bh / 2 + 4 + (j - (a.length - 1) / 2) * 14, ln, { sz: 11 })).join(''), { op: k });
        if (i + 1 < items.length && seg(t, (i + .8) / items.length, (i + 1) / items.length) > 0) {
          const r2 = Math.floor((i + 1) / per), c2 = r2 % 2 ? per - 1 - ((i + 1) % per) : (i + 1) % per, x2 = gx + c2 * (bw + gx), y2 = y0 + r2 * (bh + gy);
          if (r2 === r) s += Ar(c2 > c ? x + bw + 2 : x - 2, y + bh / 2, c2 > c ? x2 - 4 : x2 + bw + 4, y2 + bh / 2, { c: MU, w: 1.6 });
          else s += Ar(x + bw / 2, y + bh + 2, x2 + bw / 2, y2 - 4, { c: MU, w: 1.6 });
        }
      });
      return s;
    },
    // table: head = [..], rows = [[..]], rows appear in turn; hl = row index to highlight at the end
    table(t, head, rows, o = {}) {
      const n = head.length, W = o.w || 330, x0 = (360 - W) / 2, cw = o.cw || head.map(() => W / n), rh = o.rh || 26, y0 = o.y0 || 20;
      let s = '', x = x0;
      head.forEach((h, j) => { s += R(x, y0, cw[j], rh, { f: '#e7f0ff', c: LI }) + T(x + cw[j] / 2, y0 + 17, h, { sz: 11 }); x += cw[j]; });
      rows.forEach((r, i) => {
        const k = seg(t, i / rows.length, (i + .7) / rows.length); if (k <= 0) return;
        let xx = x0; const y = y0 + (i + 1) * rh, hl = o.hl === i && t > .95;
        r.forEach((v, j) => { s += AN.G(R(xx, y, cw[j], rh, { f: hl ? '#fff4e6' : '#fff', c: LI }) + T(xx + cw[j] / 2, y + 17, v, { sz: 11, c: hl ? OR : INK }), { op: k }); xx += cw[j]; });
      });
      return s;
    },
    // lines of working appearing one by one; the last is the answer
    calc(t, lines, o = {}) {
      const y0 = o.y0 || 40, dy = o.dy || 30;
      let s = o.title ? T(180, 22, o.title, { sz: 13, c: MU }) : '';
      lines.forEach((ln, i) => {
        const k = seg(t, i / lines.length, (i + .7) / lines.length); if (k <= 0) return;
        const last = i === lines.length - 1;
        if (last) s += R(30, y0 + i * dy - 20, 300, 28, { rx: 6, f: '#ebfbee', op: k });
        s += T(180, y0 + i * dy, ln, { sz: last ? 14 : 13, c: last ? GR : INK, op: k });
      });
      return s;
    },
    // two-column T account: dr, cr = [[text, amount]]; totals shown at end
    tacc(t, name, dr, cr, o = {}) {
      let s = T(180, 20, name, { sz: 13 }) + L(30, 30, 330, 30, { w: 2 }) + L(180, 30, 180, 200, { w: 2 }) + T(105, 46, 'Dr', { sz: 11, c: MU }) + T(255, 46, 'Cr', { sz: 11, c: MU });
      const all = dr.length + cr.length; let i = 0;
      const put = (arr, x) => arr.forEach(([a, b], j) => { const k = seg(t, i / all, (i + .8) / all); i++; if (k <= 0) return; s += T(x + 4, 70 + j * 24, a, { a: 'start', sz: 11, op: k }) + T(x + 144, 70 + j * 24, b, { a: 'end', sz: 11, op: k }); });
      put(dr, 30); put(cr, 182);
      if (o.tot && t > .95) s += L(130, 186, 176, 186, { w: 1 }) + L(282, 186, 328, 186, { w: 1 }) + T(174, 204, o.tot, { a: 'end', sz: 11 }) + T(326, 204, o.tot, { a: 'end', sz: 11 });
      return s;
    },
  };
})();
