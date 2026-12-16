from _kit import sc, q, summary, facts, GA
TOPIC = 'Environmental Issues concerning India and the World'; PART = 1; SUBJ = GA
TITLE = 'Environmental Issues'
LEAD = 'Greenhouse effect and ozone depletion, key international agreements, India\'s environment laws and conservation projects.'
SCENES = [
 sc('Greenhouse effect and ozone',
    ('Gases like carbon dioxide and methane trap heat. This is the greenhouse effect; too much of it causes global warming.', 'CO₂, CH₄ → global warming'),
    ('Chlorofluorocarbons, or CFCs, damage the ozone layer, which protects us from ultraviolet rays.', 'CFCs → ozone damage')),
 facts('International agreements', 'Countries have signed treaties to protect the environment.', [
    ('The Montreal Protocol of 1987 phases out ozone-damaging gases.', 'Montreal Protocol 1987: ozone'),
    ('The Kyoto Protocol of 1997 set targets to cut greenhouse gases.', 'Kyoto Protocol 1997: greenhouse gases'),
    ('The Paris Agreement of 2015 aims to keep warming well below 2 degrees Celsius.', 'Paris Agreement 2015: < 2 °C'),
    ('The Earth Summit was held in Rio de Janeiro in 1992.', 'Earth Summit: Rio 1992')]),
 q('The Montreal Protocol deals with:', ['Climate change', 'Ozone layer protection', 'Biodiversity', 'Plastic waste'], 1, 'The Montreal Protocol (1987) phases out ozone-depleting substances.'),
 facts('India\'s laws and bodies', 'India has laws to protect its environment.', [
    ('The Wildlife Protection Act was passed in 1972.', 'Wildlife Protection Act: 1972'),
    ('The Environment Protection Act was passed in 1986, after the Bhopal gas tragedy of 1984.', 'Environment Protection Act: 1986'),
    ('The National Green Tribunal was set up in 2010 for environment cases.', 'National Green Tribunal: 2010')]),
 facts('Conservation projects', 'Special projects protect key animals.', [
    ('Project Tiger began in 1973.', 'Project Tiger: 1973'),
    ('Project Elephant began in 1992.', 'Project Elephant: 1992'),
    ('World Environment Day is on 5 June.', 'World Environment Day: 5 June')]),
 q('Project Tiger was launched in:', ['1972', '1973', '1986', '1992'], 1, 'Project Tiger was launched in 1973.'),
 q('Which gas is mainly responsible for ozone depletion?', ['Carbon dioxide', 'Chlorofluorocarbons (CFCs)', 'Nitrogen', 'Oxygen'], 1, 'CFCs release chlorine, which breaks down ozone.'),
 summary(('Carbon dioxide and methane cause warming; CFCs harm ozone.', 'Greenhouse · ozone'),
         ('Montreal 1987 for ozone, Kyoto 1997, Paris 2015.', 'Montreal · Kyoto · Paris'),
         ('Wildlife Act 1972, Environment Act 1986, Project Tiger 1973.', 'India\'s laws & projects')),
]
