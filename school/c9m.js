window.SCHM9 = (() => { const { g, MX } = ML; const m = (lv, f) => MX(lv, [f, f, f]);
return {
 'coordinates': m(['Quadrants', 'Distance', 'Midpoint'], g.coords),
 'linear-polynomials': m(['Values', 'Zeroes', 'Slope'], g.linpoly),
 'world-of-numbers': m(['Rational or irrational', 'Decimal expansions', 'Simplifying roots'], g.rational),
 'algebraic-identities': m(['Distributing', 'Standard identities', 'Quick squares'], g.expand),
 'circles': m(['Centre and circumference', 'Angle in a semicircle', 'Cyclic quadrilaterals'], g.circles9),
 'perimeter-and-area': MX(['Rectangles and squares', 'Circles', "Heron's formula"], [g.perim, g.circlearea, g.circlearea]),
 'probability': m(['Dice and coins', 'Complements', 'Experimental probability'], g.prob),
 'sequences': m(['AP terms', 'GP terms', 'Sums'], g.progress)
}; })();
