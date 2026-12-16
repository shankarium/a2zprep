from _kit import sc, q, summary, facts, GA
TOPIC = 'General Science and Life Science (up to Class 10 CBSE)'; PART = 3; SUBJ = GA
TITLE = 'General Science (part 3): Life Science'
LEAD = 'The cell, nutrition and vitamins, the human body systems, blood and blood groups, and photosynthesis at Class 10 level.'
SCENES = [
 facts('The cell', 'The cell is the basic unit of life.', [
    ('The nucleus controls the cell. Mitochondria release energy, so they are called the powerhouse of the cell.', 'Nucleus: control · mitochondria: powerhouse'),
    ('Plant cells have a cell wall and chloroplasts. Animal cells do not.', 'Plant cells: cell wall + chloroplasts'),
    ('Ribosomes make proteins.', 'Ribosomes → proteins')]),
 q('Which part of the cell is called its powerhouse?', ['Nucleus', 'Mitochondria', 'Ribosome', 'Chloroplast'], 1, 'Mitochondria release energy from food, so they are called the powerhouse of the cell.'),
 facts('Vitamins and deficiency diseases', 'A lack of a vitamin causes a specific disease.', [
    ('Lack of vitamin A causes night blindness.', 'Vitamin A → night blindness'),
    ('Lack of vitamin B1 causes beriberi.', 'Vitamin B1 → beriberi'),
    ('Lack of vitamin C causes scurvy, and lack of vitamin D causes rickets.', 'Vitamin C → scurvy · D → rickets'),
    ('Vitamin K helps blood to clot.', 'Vitamin K → blood clotting')]),
 q('Scurvy is caused by a lack of:', ['Vitamin A', 'Vitamin C', 'Vitamin D', 'Vitamin K'], 1, 'Scurvy is due to a deficiency of vitamin C.'),
 facts('The human body', 'Some body facts are asked again and again.', [
    ('The heart has four chambers: two atria and two ventricles.', 'Heart: 4 chambers'),
    ('The liver is the largest gland. Insulin is made by the pancreas.', 'Largest gland: liver · insulin: pancreas'),
    ('Red blood cells carry oxygen using haemoglobin. White blood cells fight infection.', 'RBC: oxygen · WBC: infection'),
    ('Blood group O negative is called the universal donor, and AB positive the universal recipient.', 'O− universal donor · AB+ universal recipient')]),
 sc('Photosynthesis',
    ('Green plants make food from carbon dioxide and water using sunlight.', 'CO₂ + water + sunlight → food'),
    ('Chlorophyll, the green pigment in chloroplasts, traps the sunlight.', 'Chlorophyll traps light'),
    ('Oxygen is released as a by-product.', 'Oxygen released')),
 q('Which organ makes insulin?', ['Liver', 'Pancreas', 'Kidney', 'Thyroid'], 1, 'Insulin is made by the pancreas.'),
 summary(('Mitochondria are the powerhouse; plant cells have walls and chloroplasts.', 'Cell basics'),
         ('Match each vitamin to its deficiency disease.', 'A, B1, C, D, K'),
         ('The heart has four chambers; the liver is the largest gland.', 'Body facts')),
]
