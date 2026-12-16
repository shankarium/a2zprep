from _kit import sc, q, summary, facts, GA
TOPIC = 'General Science and Life Science (up to Class 10 CBSE)'; PART = 2; SUBJ = GA
TITLE = 'General Science (part 2): Chemistry'
LEAD = 'Atoms and elements, acids, bases and pH, common chemicals with their formulas, and metals and non-metals at Class 10 level.'
SCENES = [
 facts('Atoms and elements', 'Matter is made of atoms.', [
    ('An atom has protons and neutrons in the nucleus, with electrons moving around it.', 'Nucleus: protons + neutrons · electrons outside'),
    ('The atomic number is the number of protons.', 'Atomic number = protons'),
    ('Hydrogen is the lightest element. Its symbol is H.', 'Lightest: hydrogen (H)')]),
 sc('Acids, bases and pH',
    ('The pH scale runs from 0 to 14. Pure water is neutral at pH 7.', 'pH 0–14 · water = 7'),
    ('Below 7 is acidic, like lemon juice and vinegar. Above 7 is basic, like soap solution.', '< 7 acid · > 7 base'),
    ('An acid and a base react to form salt and water. This is called neutralisation.', 'Acid + base → salt + water')),
 q('A solution has pH 3. It is:', ['Basic', 'Acidic', 'Neutral', 'Salty'], 1, 'A pH below 7 means acidic.'),
 facts('Common chemicals', 'These names and formulas are asked often.', [
    ('Common salt is sodium chloride, N a C l.', 'Common salt: NaCl'),
    ('Baking soda is sodium hydrogen carbonate, N a H C O 3. Washing soda is sodium carbonate, with water of crystallisation.', 'Baking soda: NaHCO₃ · washing soda: Na₂CO₃·10H₂O'),
    ('Bleaching powder is calcium oxychloride. Plaster of Paris is calcium sulphate hemihydrate.', 'Bleaching powder: CaOCl₂ · Plaster of Paris: CaSO₄·½H₂O'),
    ('Vinegar contains acetic acid, also called ethanoic acid.', 'Vinegar → acetic (ethanoic) acid')]),
 q('What is the chemical name of baking soda?', ['Sodium carbonate', 'Sodium hydrogen carbonate', 'Calcium carbonate', 'Sodium chloride'], 1, 'Baking soda is sodium hydrogen carbonate (NaHCO₃).'),
 facts('Metals and non-metals', 'Metals and non-metals behave differently.', [
    ('Metals are usually shiny, conduct electricity and can be beaten into sheets.', 'Metals: shiny, conductors, malleable'),
    ('Mercury is the only metal that is liquid at room temperature. Bromine is a liquid non-metal.', 'Liquid metal: mercury · liquid non-metal: bromine'),
    ('Silver is the best conductor of electricity, and copper is the most used for wires.', 'Best conductor: silver · wires: copper')]),
 q('Which metal is liquid at room temperature?', ['Sodium', 'Mercury', 'Gallium', 'Lead'], 1, 'Mercury is the metal that is liquid at room temperature.'),
 summary(('pH 7 is neutral; below is acidic, above is basic.', 'pH 7 neutral'),
         ('Learn salt, baking soda, washing soda, bleaching powder and Plaster of Paris.', 'Common chemicals'),
         ('Mercury is the liquid metal; silver conducts best.', 'Mercury · silver')),
]
