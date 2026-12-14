"""Class 11 Biology (NCERT): theory lessons. Original explanations by A2Z Prep."""
from schoollib import *

RD = '#e03131'

HIER = fig(320, 190, ''.join(f'<rect x="{20 + i * 12}" y="{10 + i * 24}" width="{280 - i * 24}" height="20" rx="5" fill="{c}" fill-opacity=".35"/><text x="160" y="{25 + i * 24}" text-anchor="middle" font-size="12" font-weight="700">{t}</text>' for i, (t, c) in enumerate([('Kingdom', BL), ('Phylum / Division', OR), ('Class', GR), ('Order', PK), ('Family', PU), ('Genus', BL), ('Species', OR)])),
            'Taxonomic hierarchy from kingdom to species', 'Each level down groups fewer organisms that share more features. Species is the basic unit.')
CELL = fig(330, 200, f'''<rect x="20" y="20" width="140" height="160" rx="10" fill="{GR}" fill-opacity=".12" stroke="{GR}" stroke-width="5"/><circle cx="90" cy="100" r="22" fill="{PU}" fill-opacity=".35" stroke="{PU}"/><rect x="40" y="40" width="80" height="30" rx="14" fill="#a9e34b" fill-opacity=".6"/><ellipse cx="110" cy="150" rx="30" ry="14" fill="{BL}" fill-opacity=".25"/>
<ellipse cx="250" cy="100" rx="70" ry="60" fill="{OR}" fill-opacity=".12" stroke="{OR}" stroke-width="2"/><circle cx="250" cy="100" r="18" fill="{PU}" fill-opacity=".35" stroke="{PU}"/><ellipse cx="220" cy="70" rx="12" ry="6" fill="{RD}" fill-opacity=".5"/><circle cx="285" cy="125" r="6" fill="{PK}" fill-opacity=".6"/>
<g font-size="11" font-weight="700"><text x="40" y="196">plant cell</text><text x="226" y="176">animal cell</text><text x="40" y="34" fill="{GR}">cell wall</text><text x="48" y="60">chloroplast</text><text x="92" y="155" fill="{BL}">vacuole</text><text x="232" y="104" fill="{PU}">nucleus</text><text x="200" y="60" fill="{RD}">mitochondrion</text></g>''',
           'Plant cell and animal cell compared', 'Plant cells have a cell wall, chloroplasts and a large central vacuole; animal cells lack these but have centrioles.')
MITO = fig(340, 120, ''.join(f'<g transform="translate({20 + i * 64} 20)"><ellipse cx="25" cy="40" rx="24" ry="34" fill="{BL}" fill-opacity=".12" stroke="{BL}"/>{s}<text x="25" y="92" text-anchor="middle" font-size="11" font-weight="700">{n}</text></g>' for i, (n, s) in enumerate([
    ('Prophase', f'<path d="M15 30l6 12M30 26l-4 14M20 50l10 6" stroke="{PU}" stroke-width="3"/>'), ('Metaphase', f'<path d="M25 14V66" stroke="#adb5bd"/><path d="M19 30h12M19 40h12M19 50h12" stroke="{PU}" stroke-width="3"/>'),
    ('Anaphase', f'<path d="M10 30h8M10 50h8M32 30h8M32 50h8" stroke="{PU}" stroke-width="3"/>'), ('Telophase', f'<circle cx="25" cy="22" r="10" fill="{PU}" fill-opacity=".3"/><circle cx="25" cy="58" r="10" fill="{PU}" fill-opacity=".3"/>'), ('Cytokinesis', f'<path d="M1 40h48" stroke="{BL}" stroke-width="2"/><circle cx="25" cy="22" r="8" fill="{PU}" fill-opacity=".3"/><circle cx="25" cy="58" r="8" fill="{PU}" fill-opacity=".3"/>')])),
           'Stages of mitosis', 'Chromosomes condense (prophase), line up at the equator (metaphase), separate (anaphase), and two nuclei form (telophase) before the cell divides.')
LEAF = fig(330, 140, f'''<rect x="20" y="30" width="120" height="80" rx="10" fill="{GR}" fill-opacity=".15" stroke="{GR}"/><text x="40" y="54" font-size="12" font-weight="700">Light reactions</text><text x="34" y="72" font-size="11">(thylakoids)</text><text x="30" y="92" font-size="11">H₂O → O₂, ATP, NADPH</text>
<rect x="190" y="30" width="120" height="80" rx="10" fill="{OR}" fill-opacity=".15" stroke="{OR}"/><text x="210" y="54" font-size="12" font-weight="700">Calvin cycle</text><text x="212" y="72" font-size="11">(stroma)</text><text x="204" y="92" font-size="11">CO₂ → sugar</text>
<path d="M142 60H186" stroke="currentColor" stroke-width="2"/><path d="M180 55l6 5-6 5" fill="currentColor"/><text x="146" y="50" font-size="9">ATP, NADPH</text><text x="20" y="130" font-size="12">6CO₂ + 12H₂O → C₆H₁₂O₆ + 6O₂ + 6H₂O</text>''', 'Two stages of photosynthesis', 'Light reactions in the thylakoids split water and make ATP and NADPH; the Calvin cycle in the stroma uses them to fix CO₂ into sugar.')
RESP = fig(340, 110, f'''<g font-size="12" font-weight="700" text-anchor="middle"><rect x="10" y="30" width="90" height="40" rx="8" fill="{BL}" fill-opacity=".2" stroke="{BL}"/><text x="55" y="55">Glycolysis</text><rect x="125" y="30" width="90" height="40" rx="8" fill="{OR}" fill-opacity=".2" stroke="{OR}"/><text x="170" y="55">Krebs cycle</text>
<rect x="240" y="30" width="90" height="40" rx="8" fill="{GR}" fill-opacity=".2" stroke="{GR}"/><text x="285" y="48" font-size="11">ETS +</text><text x="285" y="62" font-size="10">oxidative phos.</text><text x="55" y="90" font-size="10">cytoplasm</text><text x="170" y="90" font-size="10">matrix</text><text x="285" y="90" font-size="10">inner membrane</text></g>
<path d="M100 50H122M215 50H237" stroke="currentColor" stroke-width="2"/>''', 'Stages of aerobic respiration', 'Glucose is split to pyruvate in the cytoplasm, oxidised in the Krebs cycle in the mitochondrial matrix, and most ATP is made by the electron transport system.')
HEART = fig(300, 200, f'''<path d="M150 190C60 140 30 90 50 55C70 20 120 25 150 60C180 25 230 20 250 55C270 90 240 140 150 190Z" fill="{RD}" fill-opacity=".12" stroke="{RD}" stroke-width="2"/><path d="M150 60V185" stroke="{RD}" stroke-width="2"/><path d="M60 95H240" stroke="{RD}" stroke-dasharray="4 3"/>
<g font-size="12" font-weight="700" text-anchor="middle"><text x="100" y="80" fill="{BL}">right atrium</text><text x="200" y="80" fill="{RD}">left atrium</text><text x="105" y="130" fill="{BL}">right ventricle</text><text x="195" y="130" fill="{RD}">left ventricle</text><text x="105" y="150" font-size="10">to lungs</text><text x="195" y="150" font-size="10">to body</text></g>''',
            'Four chambers of the human heart', 'The right side pumps deoxygenated blood to the lungs; the left side pumps oxygenated blood to the body. Valves keep blood flowing one way.')
NEPH = fig(320, 200, f'''<circle cx="60" cy="40" r="22" fill="{RD}" fill-opacity=".2" stroke="{RD}" stroke-width="2"/><path d="M80 50C130 50 120 90 90 100S70 140 110 150L110 180M110 150C150 150 160 120 160 90S200 60 230 60V190" fill="none" stroke="{OR}" stroke-width="4"/>
<g font-size="11" font-weight="700"><text x="20" y="80">Bowman’s capsule</text><text x="20" y="94">(filtration)</text><text x="128" y="78">PCT (reabsorption)</text><text x="64" y="194">loop of Henle</text><text x="176" y="130">DCT</text><text x="238" y="120">collecting duct</text></g>''',
           'Structure of a nephron', 'Blood is filtered in the glomerulus into Bowman’s capsule; useful substances are reabsorbed along the tubule, and urine collects in the collecting duct.')
SARC = fig(330, 110, f'''<path d="M20 20V90M310 20V90" stroke="{INK if False else '#1c2540'}" stroke-width="4"/>{''.join(f'<path d="M20 {y}H120M210 {y}H310" stroke="{BL}" stroke-width="3"/>' for y in (30, 55, 80))}{''.join(f'<path d="M90 {y}H240" stroke="{RD}" stroke-width="6"/>' for y in (42, 68))}
<g font-size="11" font-weight="700"><text x="14" y="104">Z</text><text x="304" y="104">Z</text><text x="130" y="104" fill="{RD}">A band (myosin)</text><text x="22" y="16" fill="{BL}">actin</text></g>''', 'Sarcomere with actin and myosin', 'A sarcomere runs from one Z line to the next. During contraction actin filaments slide over myosin and the Z lines move closer: the sliding filament theory.')
NEURON = fig(330, 120, f'''<circle cx="50" cy="60" r="22" fill="{PU}" fill-opacity=".2" stroke="{PU}" stroke-width="2"/><path d="M30 45L10 30M30 75L10 90M50 38L50 15" stroke="{PU}" stroke-width="2"/><path d="M72 60H270" stroke="{OR}" stroke-width="5"/>{''.join(f'<rect x="{90 + i * 40}" y="52" width="26" height="16" rx="7" fill="#ffe8cc" stroke="{OR}"/>' for i in range(4))}
<path d="M270 60L300 40M270 60L300 80M270 60H305" stroke="{OR}" stroke-width="2"/><g font-size="11" font-weight="700"><text x="20" y="108">cell body + dendrites</text><text x="120" y="44">axon with myelin sheath</text><text x="250" y="108">axon terminals</text></g>''', 'Structure of a neuron', 'Dendrites bring signals to the cell body; the axon carries the nerve impulse away, jumping between nodes of Ranvier on myelinated fibres.')

L11B = {}


def B(slug, summ, one, steps, ideas, box, ex_, mis):
    L11B[slug] = (summ, lesson(one, steps, ideas, box=box, example=ex_, mistakes=mis))


B('the-living-world', 'Living things grow, reproduce, respond and metabolise; taxonomy names and classifies them into a hierarchy.',
  'Biologists identify, name and classify organisms using binomial nomenclature and a hierarchy of taxonomic categories from kingdom to species.',
  [p('<b>What is living?</b> Growth, reproduction, metabolism, cellular organisation and response to surroundings (consciousness). Metabolism and cellular organisation are defining features; growth and reproduction are not (mules and worker bees do not reproduce; crystals grow).'),
   p('<b>Diversity and naming.</b> About 1.7–1.8 million species are described. Binomial nomenclature (Linnaeus): generic name (capital) + specific epithet (small), in italics or underlined, in Latin: Mangifera indica, Homo sapiens. ICBN for plants, ICZN for animals.'),
   HIER,
   p('<b>Taxonomic categories.</b> Kingdom → phylum (animals) or division (plants) → class → order → family → genus → species. Higher categories share fewer features. Example, mango: Plantae, Angiospermae, Dicotyledonae, Sapindales, Anacardiaceae, Mangifera, indica.'),
   p('<b>Taxonomical aids.</b> Herbarium (dried, pressed plant specimens), botanical gardens, museums, zoological parks, keys (based on contrasting characters), flora, manuals, monographs and catalogues.')],
  ['Metabolism and cellular organisation define life.', 'Binomial: Genus species, Latin, italics.', 'Hierarchy: K–P–C–O–F–G–S.', 'Keys use pairs of contrasting characters (couplets).'],
  ['Kingdom > Phylum > Class > Order > Family > Genus > Species'],
  ('Write the scientific name of man correctly and explain each part.', 'Homo sapiens.', 'Homo is the genus (capital H); sapiens is the specific epithet (small s).', 'Both in italics when printed or underlined separately when handwritten.'),
  ['The species name starts with a small letter.', 'Growth alone does not define life.', 'Plants use “division” instead of “phylum”.'])

B('biological-classification', 'Whittaker’s five kingdoms group life by cell type, body organisation and nutrition; viruses, viroids and lichens are special cases.',
  'Whittaker (1969) grouped organisms into Monera, Protista, Fungi, Plantae and Animalia based on cell structure, body organisation, nutrition, reproduction and relationships.',
  [p('<b>Monera (bacteria).</b> Prokaryotic. Shapes: coccus, bacillus, vibrio, spirillum. Archaebacteria live in extreme habitats (halophiles, thermoacidophiles, methanogens in cattle guts making biogas). Eubacteria include cyanobacteria (Nostoc, Anabaena; fix nitrogen), chemosynthetic and heterotrophic bacteria (decomposers, curd making, disease). Mycoplasma has no cell wall and is the smallest living cell.'),
   p('<b>Protista.</b> Single-celled eukaryotes: chrysophytes (diatoms, glass-like walls, diatomaceous earth), dinoflagellates (red tides), euglenoids (photosynthetic in light, heterotrophic in dark), slime moulds, protozoans (amoeboid, flagellated like Trypanosoma, ciliated like Paramecium, sporozoans like Plasmodium).'),
   p('<b>Fungi.</b> Heterotrophic, with chitin cell walls and hyphae forming a mycelium. Classes: Phycomycetes (Rhizopus, Albugo), Ascomycetes (yeast, Penicillium, Neurospora), Basidiomycetes (mushrooms, rusts, smuts), Deuteromycetes (imperfect fungi, Alternaria, Trichoderma).'),
   p('<b>Plantae and Animalia.</b> Multicellular eukaryotes: plants are autotrophic with cellulose cell walls; animals are heterotrophic and lack cell walls.'),
   p('<b>Not in the five kingdoms.</b> Viruses: nucleoprotein particles, crystallisable, alive only inside host cells (TMV, bacteriophages). Viroids: free RNA without a protein coat (potato spindle tuber disease). Prions: abnormally folded proteins (mad cow disease). Lichens: alga + fungus partnership, sensitive pollution indicators.')],
  ['Five kingdoms by Whittaker.', 'Monera are prokaryotic; Mycoplasma lacks a cell wall.', 'Fungal walls contain chitin.', 'Viruses are not cells; viroids are bare RNA.', 'Lichens indicate clean air.'],
  ['Monera · Protista · Fungi · Plantae · Animalia'],
  ('Why are viruses not placed in any kingdom?', 'They are not made of cells and have no metabolism of their own.', 'They can be crystallised outside a host and show life only inside a living cell.', 'So they do not fit the definition used for the five kingdoms.'),
  ['Cyanobacteria are bacteria, not algae.', 'Yeast is an ascomycete fungus.', 'Viroids have RNA but no protein coat.'])

B('plant-kingdom', 'Plants range from algae to flowering plants; each group shows a characteristic body plan and life cycle.',
  'The plant kingdom includes algae, bryophytes, pteridophytes, gymnosperms and angiosperms, with increasing complexity and different balances of haploid and diploid generations.',
  [p('<b>Algae.</b> Simple, mostly aquatic, autotrophic. Green (Chlorophyceae: chlorophyll a and b, starch; Chlamydomonas, Spirogyra), brown (Phaeophyceae: fucoxanthin, laminarin; Laminaria, Sargassum, Fucus), red (Rhodophyceae: r-phycoerythrin, floridean starch; Polysiphonia, Gracilaria). Uses: food, agar, carrageenan, algin.'),
   p('<b>Bryophytes.</b> “Amphibians of the plant kingdom”: liverworts (Marchantia) and mosses (Funaria, Sphagnum). The main plant body is the haploid gametophyte; the sporophyte depends on it. Need water for fertilisation.'),
   p('<b>Pteridophytes.</b> First land plants with vascular tissue (xylem, phloem): ferns, horsetails, Selaginella. The main plant is the diploid sporophyte; the gametophyte (prothallus) is small and free-living. Some are heterosporous (Selaginella, Salvinia), a step towards seeds.'),
   p('<b>Gymnosperms.</b> Naked seeds (no ovary): Cycas, Pinus, Ginkgo. Sporophyte dominant, cones, wind pollination.'),
   p('<b>Angiosperms.</b> Flowering plants with seeds enclosed in fruits: monocots and dicots. Double fertilisation forms a triploid endosperm.'),
   p('<b>Life cycles.</b> Haplontic (most algae: only the zygote is diploid), diplontic (gymnosperms, angiosperms, Fucus), haplo-diplontic (bryophytes, pteridophytes, some algae like Ectocarpus).')],
  ['Algae: green, brown, red, by pigments and stored food.', 'Bryophytes: gametophyte dominant, need water.', 'Pteridophytes: first vascular plants, sporophyte dominant.', 'Gymnosperms: naked seeds; angiosperms: seeds in fruits.', 'Haplontic, diplontic and haplo-diplontic life cycles.'],
  ['Bryophyte: n plant dominant', 'Pteridophyte onwards: 2n plant dominant'],
  ('Why are bryophytes called amphibians of the plant kingdom?', 'They live on land, usually in damp shady places.', 'But their male gametes swim and need water to reach the egg.', 'So they need both land and water to complete their life cycle.'),
  ['The moss plant you see is haploid (gametophyte).', 'Gymnosperms have seeds but no fruits.', 'Red algae store floridean starch, not ordinary starch.'])

B('animal-kingdom', 'Animals are classified by body organisation, symmetry, germ layers, body cavity and segmentation into phyla from Porifera to Chordata.',
  'Animals are grouped by levels of organisation, symmetry, number of germ layers, coelom and segmentation; these features separate the major phyla.',
  [p('<b>Basis of classification.</b> Level of organisation (cellular, tissue, organ, organ system), symmetry (asymmetrical, radial, bilateral), germ layers (diploblastic: 2; triploblastic: 3), coelom (acoelomate, pseudocoelomate, coelomate), segmentation (metamerism) and notochord.'),
   T([['Porifera', 'Sponges; canal system, choanocytes', 'Sycon'], ['Cnidaria', 'Cnidoblasts (stinging cells), radial', 'Hydra, jellyfish'], ['Ctenophora', 'Comb plates, bioluminescence', 'Pleurobrachia'], ['Platyhelminthes', 'Flat, acoelomate, flame cells', 'Tapeworm, liver fluke'], ['Aschelminthes', 'Round, pseudocoelomate', 'Ascaris'], ['Annelida', 'Segmented, coelomate, nephridia', 'Earthworm, leech'], ['Arthropoda', 'Jointed legs, chitin, largest phylum', 'Insects, prawn'], ['Mollusca', 'Soft body, shell, mantle, radula', 'Snail, octopus'], ['Echinodermata', 'Spiny skin, water vascular system', 'Starfish'], ['Hemichordata', 'Proboscis, collar, trunk', 'Balanoglossus'], ['Chordata', 'Notochord, dorsal nerve cord, gill slits', 'Fish to mammals']], ['Phylum', 'Key features', 'Examples']),
   p('<b>Chordates.</b> Notochord, dorsal hollow nerve cord and pharyngeal gill slits at some stage. Vertebrates: Cyclostomata (lamprey), Chondrichthyes (cartilaginous fish: shark), Osteichthyes (bony fish: rohu), Amphibia (frog), Reptilia (lizard, snake), Aves (birds: feathers, hollow bones), Mammalia (hair, mammary glands, external ears).')],
  ['Classify by organisation, symmetry, germ layers, coelom, segmentation.', 'Cnidarians have stinging cnidoblasts.', 'Annelids are segmented; arthropods are the largest phylum.', 'Echinoderms have a water vascular system.', 'Chordates: notochord, dorsal nerve cord, gill slits.'],
  ['Diploblastic: Cnidaria, Ctenophora', 'Pseudocoelomate: Aschelminthes', 'Water vascular system: Echinodermata'],
  ('Why is the earthworm placed in Annelida?', 'Its body is divided into ring-like segments (metamerism).', 'It is triploblastic and has a true coelom.', 'It excretes with nephridia: all key annelid features.'),
  ['Starfish are echinoderms, not fish.', 'Sponges have no true tissues.', 'All vertebrates are chordates, but not all chordates are vertebrates.'])

B('morphology-of-flowering-plants', 'The external form of roots, stems, leaves, flowers, fruits and seeds, with their modifications and the floral formula.',
  'A flowering plant has roots, stems and leaves (vegetative parts) and flowers, fruits and seeds (reproductive parts), each with typical forms and many modifications.',
  [p('<b>Root.</b> Tap root in dicots, fibrous in monocots, adventitious roots from other parts (banyan prop roots, maize stilt roots). Modified for storage (carrot, turnip, sweet potato), support and respiration (pneumatophores in mangroves like Rhizophora).'),
   p('<b>Stem.</b> Has nodes and internodes, bears buds. Modified as tendrils (cucumber), thorns (Citrus, Bougainvillea), underground storage stems (potato tuber, ginger rhizome, onion bulb, Colocasia corm), runners and stolons, flattened phylloclades (Opuntia).'),
   p('<b>Leaf.</b> Lamina, petiole, leaf base, stipules. Venation: reticulate (dicots) or parallel (monocots). Simple or compound (pinnate: neem; palmate: silk cotton). Phyllotaxy: alternate, opposite, whorled. Modifications: spines (cactus), tendrils (pea).'),
   p('<b>Inflorescence and flower.</b> Racemose (main axis keeps growing) or cymose (ends in a flower). Flower parts: calyx, corolla, androecium (stamens), gynoecium (carpels). Symmetry actinomorphic or zygomorphic. Ovary position: superior, half-inferior or inferior. Aestivation: valvate, twisted, imbricate, vexillary (pea). Placentation: marginal, axile, parietal, free central, basal.'),
   p('<b>Fruit and seed.</b> Fruit develops from the ovary: pericarp with epicarp, mesocarp, endocarp (mango is a drupe). Dicot seed (gram): two cotyledons, no endosperm. Monocot seed (maize): one cotyledon (scutellum), endosperm with aleurone layer.'),
   p('<b>Floral formula and families.</b> Symbols: ⊕ actinomorphic, % zygomorphic, ⚥ bisexual, K calyx, C corolla, A androecium, G gynoecium (line under G = superior ovary). Families: Fabaceae (pea; vexillary petals, marginal placentation), Solanaceae (potato, tomato; axile placentation, swollen placenta), Liliaceae (onion, aloe; trimerous flowers, perianth).')],
  ['Tap roots in dicots; fibrous in monocots.', 'Potato is a stem (tuber), sweet potato a root.', 'Reticulate venation dicots; parallel monocots.', 'Racemose vs cymose inflorescence.', 'Placentation types; floral formula symbols.'],
  ['Fabaceae: vexillary aestivation, marginal placentation', 'Solanaceae: axile placentation', 'Liliaceae: trimerous, P(3+3)'],
  ('Why is potato a stem and not a root?', 'Its “eyes” are nodes carrying buds.', 'Buds grow into new shoots, as on any stem.', 'Roots do not have nodes or buds; so potato is a modified underground stem (tuber).'),
  ['Sweet potato is a root, potato is a stem.', 'Onion bulb is a modified stem with fleshy leaves.', 'In a superior ovary other floral parts arise below it.'])

B('anatomy-of-flowering-plants', 'Inside a plant: meristematic and permanent tissues, tissue systems, and the internal structure of dicot and monocot roots, stems and leaves.',
  'Plants are built from meristems that divide and permanent tissues that do specific jobs; dicot and monocot organs differ in how their vascular bundles are arranged.',
  [p('<b>Meristems.</b> Apical (tips of root and shoot: length), intercalary (at internodes of grasses), lateral (vascular cambium and cork cambium: girth).'),
   p('<b>Simple permanent tissues.</b> Parenchyma (living, storage, photosynthesis), collenchyma (living, thickened corners, flexible support in young stems), sclerenchyma (dead, lignified fibres and sclereids, strength).'),
   p('<b>Complex tissues.</b> Xylem conducts water and minerals: tracheids, vessels (absent in most gymnosperms), xylem fibres, xylem parenchyma. Protoxylem and metaxylem: endarch in stems, exarch in roots. Phloem carries food: sieve tubes with companion cells, phloem parenchyma and fibres.'),
   p('<b>Tissue systems.</b> Epidermal (epidermis, cuticle, stomata with guard cells, hairs), ground (cortex, pericycle, pith), vascular (xylem and phloem in bundles: open with cambium in dicots, closed in monocots; radial in roots, conjoint in stems).'),
   p('<b>Dicot vs monocot.</b> Dicot root: 2–4 xylem bundles; monocot root: more than 6, with a large pith. Dicot stem: bundles in a ring, open; monocot stem: many scattered closed bundles with a bundle sheath. Dicot leaf is dorsiventral (palisade above, spongy below); monocot leaf is isobilateral.'),
   p('<b>Secondary growth.</b> In dicot stems the vascular cambium forms secondary xylem inward and phloem outward each year; spring wood (light) and autumn wood (dark) make annual rings, which show a tree’s age. Heartwood is dark and non-conducting; sapwood conducts water. Cork cambium forms periderm; lenticels allow gas exchange.')],
  ['Apical, intercalary, lateral meristems.', 'Parenchyma, collenchyma, sclerenchyma.', 'Xylem: water; phloem: food.', 'Dicot stem: ring of open bundles; monocot: scattered closed bundles.', 'Annual rings from spring and autumn wood.'],
  ['Stem xylem: endarch · Root xylem: exarch', 'Dicot bundles: open · Monocot bundles: closed'],
  ('How can you tell a dicot stem section from a monocot stem section?', 'Dicot: vascular bundles arranged in a ring, each with cambium (open).', 'Monocot: many bundles scattered in the ground tissue, without cambium (closed), each with a sclerenchyma sheath.', 'Monocot stems also lack a clear pith.'),
  ['Sclerenchyma cells are dead at maturity.', 'Monocots usually lack secondary growth.', 'Gymnosperm xylem mostly lacks vessels.'])

B('structural-organisation-in-animals', 'Animal tissues are grouped into epithelial, connective, muscular and neural; the frog shows how they build organ systems.',
  'Cells form tissues, tissues form organs, and organs form organ systems; animals have four basic tissue types.',
  [p('<b>Epithelial tissue.</b> Covers surfaces and lines cavities. Simple (one layer: squamous in blood vessels and air sacs, cuboidal in kidney tubules, columnar in the stomach and intestine, ciliated in the trachea and oviducts) or compound (many layers, protective: skin, mouth). Glandular epithelium forms exocrine and endocrine glands. Cell junctions: tight, adhering, gap.'),
   p('<b>Connective tissue.</b> Loose (areolar, adipose), dense (tendons join muscle to bone; ligaments join bone to bone), specialised (cartilage, bone, blood). Bone matrix is hard because of calcium salts; blood is a fluid connective tissue.'),
   p('<b>Muscle tissue.</b> Skeletal (striated, voluntary), smooth (unstriated, involuntary, in gut walls), cardiac (striated, involuntary, branched with intercalated discs).'),
   p('<b>Neural tissue.</b> Neurons carry impulses; neuroglia support and protect them and make up over half the volume of neural tissue.'),
   p('<b>Frog as a model.</b> Rana tigrina is cold-blooded (poikilothermic), shows camouflage, aestivation and hibernation. Digestive, respiratory (skin in water, lungs on land), circulatory (three-chambered heart), excretory (ureotelic), nervous and reproductive systems. External fertilisation; development through tadpole larva (metamorphosis).')],
  ['Four tissue types: epithelial, connective, muscle, neural.', 'Tendon: muscle to bone; ligament: bone to bone.', 'Cardiac muscle: striated, involuntary, intercalated discs.', 'Frog: three-chambered heart, ureotelic, metamorphosis.'],
  ['Simple squamous: air sacs, blood vessels', 'Ciliated epithelium: trachea, oviduct'],
  ('Which epithelium lines the inner surface of the small intestine and why?', 'Simple columnar epithelium, often with microvilli.', 'Tall cells hold many enzymes and transport proteins.', 'Microvilli greatly increase the surface for absorption.'),
  ['Blood is a connective tissue.', 'Ligaments and tendons are different.', 'Frogs are ureotelic, not ammonotelic as adults.'])

B('cell-the-unit-of-life', 'The cell is the basic unit of life; prokaryotic and eukaryotic cells differ, and organelles divide the eukaryotic cell’s work.',
  'All living things are made of cells, which arise from existing cells; eukaryotic cells have a nucleus and membrane-bound organelles, prokaryotic cells do not.',
  [p('<b>Cell theory.</b> Schleiden and Schwann: all living things are made of cells. Virchow: omnis cellula e cellula (cells come from pre-existing cells).'),
   p('<b>Prokaryotic cells.</b> Bacteria and cyanobacteria: no nuclear membrane (nucleoid), circular DNA, plasmids, 70S ribosomes, cell envelope (glycocalyx, wall, membrane), mesosomes, flagella, pili, fimbriae. Gram-positive bacteria keep the stain; gram-negative do not.'),
   CELL,
   p('<b>Eukaryotic cells.</b> Plasma membrane: fluid mosaic model (Singer and Nicolson), lipid bilayer with proteins; selectively permeable. Cell wall in plants (cellulose; middle lamella of calcium pectate). Endomembrane system: ER (rough with ribosomes makes proteins; smooth makes lipids), Golgi (packaging, glycoproteins), lysosomes (digestive enzymes, “suicide bags”), vacuoles (tonoplast).'),
   p('<b>Energy organelles.</b> Mitochondria: double membrane, cristae, matrix with own DNA and 70S ribosomes, site of aerobic respiration (“powerhouse”). Plastids: chloroplasts (thylakoids stacked in grana, stroma), chromoplasts, leucoplasts.'),
   p('<b>Other structures.</b> Ribosomes (80S in eukaryotes: 60S + 40S), cytoskeleton (microtubules, microfilaments), cilia and flagella (9 + 2 arrangement), centrosome with centrioles (9 triplets, cartwheel), nucleus (double membrane with pores, nucleolus makes rRNA, chromatin). Chromosomes by centromere position: metacentric, submetacentric, acrocentric, telocentric.')],
  ['Cells come from pre-existing cells (Virchow).', 'Prokaryotes: no nucleus, 70S ribosomes.', 'Fluid mosaic model of the membrane.', 'Mitochondria and chloroplasts have their own DNA.', 'Cilia and flagella: 9 + 2; centrioles: 9 triplets.'],
  ['Eukaryotic ribosome 80S = 60S + 40S', 'Prokaryotic ribosome 70S = 50S + 30S'],
  ('Why are mitochondria called semi-autonomous?', 'They have their own circular DNA.', 'They have their own 70S ribosomes and can make some of their proteins.', 'But most of their proteins are coded by nuclear genes, so they are only partly independent.'),
  ['Ribosome sizes do not add arithmetically (60S + 40S = 80S).', 'Prokaryotes have ribosomes but no membrane-bound organelles.', 'Plant cells usually lack centrioles.'])

B('biomolecules', 'Cells are built from carbohydrates, proteins, lipids and nucleic acids; enzymes speed up the reactions of metabolism.',
  'Biomolecules are the chemicals of life: small molecules join into large polymers, and protein enzymes catalyse the reactions that build and break them.',
  [p('<b>Analysis.</b> Grinding tissue in acid separates an acid-soluble pool (small molecules, below 1000 Da: sugars, amino acids, nucleotides) from an acid-insoluble fraction (macromolecules: proteins, nucleic acids, polysaccharides; lipids come here because they form membranes).'),
   p('<b>Carbohydrates.</b> Monosaccharides (glucose, ribose), disaccharides, polysaccharides: starch (plant storage), glycogen (animal storage), cellulose (plant walls), chitin (fungal walls, insect skeletons). Starch gives blue with iodine because its helices hold iodine.'),
   p('<b>Proteins.</b> Polymers of 20 amino acids joined by peptide bonds. Structure: primary (sequence), secondary (helix), tertiary (folding), quaternary (subunits, e.g. haemoglobin with 4 chains). Functions: enzymes, transport, hormones, antibodies, structure (collagen is the most abundant animal protein; RuBisCO the most abundant protein on Earth).'),
   p('<b>Lipids and nucleic acids.</b> Fatty acids (saturated or unsaturated), glycerol, triglycerides, phospholipids (membranes). Nucleotides = base + sugar + phosphate; DNA and RNA are polynucleotides.'),
   p('<b>Enzymes.</b> Mostly proteins (a few RNA ribozymes). They lower activation energy, act at an active site (lock and key, induced fit), and are affected by temperature, pH and substrate concentration. Michaelis constant K_m = substrate concentration at half V_max. Inhibitors: competitive (look like the substrate, e.g. malonate inhibits succinic dehydrogenase). Cofactors: prosthetic groups (haem), coenzymes (NAD, from vitamins), metal ions (Zn²⁺ for carboxypeptidase). Six classes: oxidoreductases, transferases, hydrolases, lyases, isomerases, ligases.')],
  ['Acid-insoluble fraction holds macromolecules (and lipids).', 'Starch–iodine blue.', 'Collagen most abundant animal protein; RuBisCO most abundant overall.', 'Enzymes lower activation energy.', 'Competitive inhibitors resemble the substrate.'],
  ['K_m = [S] at ½ V_max', 'Holoenzyme = apoenzyme + cofactor'],
  ('How does a competitive inhibitor slow an enzyme?', 'It has a shape similar to the substrate.', 'It binds to the active site and blocks the real substrate.', 'Adding more substrate can overcome the inhibition.'),
  ['Lipids are not true polymers, but appear in the acid-insoluble fraction.', 'Enzymes are not used up in reactions.', 'High temperature denatures most enzymes.'])

B('cell-cycle-and-cell-division', 'Cells grow and divide in a cycle; mitosis gives two identical cells, meiosis gives four cells with half the chromosomes.',
  'The cell cycle has interphase (G₁, S, G₂) and M phase; mitosis keeps the chromosome number, while meiosis halves it and creates variation.',
  [p('<b>Cell cycle.</b> Interphase (about 95% of the cycle): G₁ (growth), S (DNA doubles, chromosome number stays the same), G₂ (preparation). M phase: karyokinesis then cytokinesis. G₀: quiescent stage for cells that stop dividing (heart cells).'),
   MITO,
   p('<b>Mitosis.</b> Prophase: chromatin condenses, spindle forms, nuclear envelope breaks down. Metaphase: chromosomes line up at the equator (best stage to count and study them). Anaphase: centromeres split and sister chromatids move to opposite poles. Telophase: nuclear envelopes re-form. Cytokinesis: cleavage furrow in animals, cell plate in plants. Importance: growth, repair, replacing cells; keeps chromosome number.'),
   p('<b>Meiosis I.</b> Long prophase I with leptotene, zygotene (synapsis of homologous chromosomes forming bivalents), pachytene (crossing over at chiasmata, by recombinase), diplotene, diakinesis. Metaphase I: bivalents at the equator. Anaphase I: homologous chromosomes separate (sister chromatids stay together). Result: two haploid cells.'),
   p('<b>Meiosis II.</b> Like mitosis: sister chromatids separate, giving four haploid cells in all.'),
   p('<b>Importance of meiosis.</b> Keeps chromosome number constant across generations in sexually reproducing organisms, and crossing over and independent assortment create genetic variation.')],
  ['Interphase: G₁, S (DNA doubles), G₂.', 'Mitosis: 2 identical diploid cells.', 'Metaphase is best for counting chromosomes.', 'Crossing over in pachytene.', 'Meiosis: 4 haploid cells, variation.'],
  ['Mitosis: 2n → 2n', 'Meiosis: 2n → 4 cells of n', 'Anaphase I separates homologues; anaphase II separates chromatids'],
  ('A cell has 16 chromosomes in G₁. How many chromosomes and DNA amount (C) after S phase?', 'In G₁ the DNA content is 2C.', 'S phase doubles DNA to 4C.', 'Chromosome number stays 16 (each now has two chromatids).'),
  ['DNA doubles in S phase but chromosome number does not.', 'Crossing over happens in prophase I, not metaphase.', 'Homologues separate in anaphase I, chromatids in anaphase II.'])

B('photosynthesis-in-higher-plants', 'Plants use light energy to make sugar from CO₂ and water; light reactions make ATP and NADPH, and the Calvin cycle fixes carbon.',
  'Photosynthesis converts light energy into chemical energy: light reactions split water and make ATP and NADPH, and the dark reactions use them to fix CO₂ into sugar.',
  [p('<b>Early experiments.</b> Priestley (plants restore air), Ingenhousz (needs sunlight and green parts), Sachs (makes glucose, stored as starch), Engelmann (red and blue light work best), van Niel (O₂ comes from water).'),
   p('<b>Where and with what.</b> Chloroplasts: thylakoids stacked as grana (light reactions), stroma (Calvin cycle). Pigments: chlorophyll a (main), chlorophyll b, carotenoids (accessory pigments, broaden absorption and protect from light damage). Action spectrum peaks in blue and red.'),
   LEAF,
   p('<b>Light reactions.</b> Photosystems PS II (P680) and PS I (P700). Water splits at PS II releasing O₂ (photolysis). Electrons pass along a transport chain (Z-scheme) to make NADPH. A proton gradient across the thylakoid drives ATP synthase (chemiosmosis). Non-cyclic photophosphorylation makes ATP and NADPH; cyclic (PS I only) makes ATP only.'),
   p('<b>Calvin cycle (C₃).</b> CO₂ is fixed by RuBisCO onto RuBP, giving 3-PGA (first stable product, 3-carbon). Reduction uses ATP and NADPH; RuBP is regenerated. 6 turns make one glucose: 18 ATP and 12 NADPH.'),
   p('<b>C₄ plants and photorespiration.</b> In C₃ plants RuBisCO also binds O₂ (photorespiration), wasting energy. C₄ plants (maize, sugarcane) fix CO₂ first as oxaloacetate (4-carbon) in mesophyll cells using PEP case, then release it in bundle sheath cells (Kranz anatomy) for the Calvin cycle: no photorespiration, better in hot, bright conditions.'),
   p('<b>Limiting factors.</b> Blackman’s law: the rate is limited by the factor in shortest supply: light, CO₂ (often), temperature, water.')],
  ['O₂ comes from water (van Niel).', 'Light reactions in thylakoids; Calvin cycle in stroma.', 'PS II (P680) splits water; PS I (P700) makes NADPH.', 'RuBisCO fixes CO₂ to RuBP; first product 3-PGA.', 'C₄ plants avoid photorespiration with Kranz anatomy.'],
  ['One glucose: 18 ATP + 12 NADPH', 'C₃ first product: 3-PGA · C₄: oxaloacetate'],
  ('Why do C₄ plants grow better than C₃ plants in hot, bright places?', 'In heat, stomata close and O₂ builds up in leaves, so RuBisCO in C₃ plants wastes energy on photorespiration.', 'C₄ plants concentrate CO₂ in bundle sheath cells, keeping RuBisCO busy with CO₂.', 'So they lose little to photorespiration and fix carbon faster.'),
  ['The O₂ released comes from water, not CO₂.', 'Dark reactions do not need darkness; they just do not use light directly.', 'Cyclic photophosphorylation makes no NADPH.'])

B('respiration-in-plants', 'Cells release energy from food by respiration: glycolysis, the Krebs cycle and the electron transport system make ATP.',
  'Cellular respiration breaks glucose step by step to release energy as ATP: glycolysis in the cytoplasm, then the Krebs cycle and electron transport in mitochondria.',
  [RESP,
   p('<b>Glycolysis (EMP pathway).</b> In the cytoplasm, glucose → 2 pyruvate, with a net gain of 2 ATP and 2 NADH. Common to aerobic and anaerobic respiration.'),
   p('<b>Fermentation.</b> Without oxygen, pyruvate becomes ethanol + CO₂ (yeast) or lactic acid (muscles, some bacteria). Only 2 ATP per glucose; NAD⁺ is regenerated.'),
   p('<b>Aerobic respiration.</b> Pyruvate enters the mitochondrion and is converted to acetyl CoA (releasing CO₂ and NADH). Krebs cycle (citric acid cycle) in the matrix: acetyl CoA + oxaloacetate → citrate; per turn 3 NADH, 1 FADH₂, 1 GTP/ATP and 2 CO₂.'),
   p('<b>Electron transport system.</b> On the inner mitochondrial membrane, NADH and FADH₂ pass electrons to oxygen (the final acceptor, making water). The proton gradient drives ATP synthase (F₀–F₁) to make ATP (oxidative phosphorylation). Each NADH gives about 3 ATP, each FADH₂ about 2: net about 38 ATP per glucose in theory.'),
   p('<b>Amphibolic pathway and RQ.</b> Respiration both breaks down and supplies building blocks (amphibolic). Respiratory quotient RQ = CO₂ released/O₂ used: carbohydrates 1, fats less than 1 (about 0.7), proteins about 0.9, organic acids more than 1.')],
  ['Glycolysis in cytoplasm: net 2 ATP.', 'Krebs cycle in the matrix.', 'ETS on the inner membrane; O₂ is the final electron acceptor.', 'About 38 ATP per glucose (aerobic) vs 2 (fermentation).', 'RQ: carbohydrate 1, fat about 0.7.'],
  ['C₆H₁₂O₆ + 6O₂ → 6CO₂ + 6H₂O + energy', 'RQ = CO₂ evolved / O₂ consumed'],
  ('Find the RQ for tripalmitin: 2C₅₁H₉₈O₆ + 145O₂ → 102CO₂ + 98H₂O.', 'CO₂ released = 102.', 'O₂ consumed = 145.', 'RQ = 102/145 ≈ 0.7.'),
  ['Glycolysis does not need oxygen.', 'Oxygen is used only at the end of the ETS.', 'Fermentation yields far less ATP than aerobic respiration.'])

B('plant-growth-and-development', 'Plants grow throughout life from meristems; growth follows a sigmoid pattern and is controlled by plant hormones and by light.',
  'Plant growth is an increase in size that continues throughout life; it follows phases and is controlled by five main plant growth regulators.',
  [p('<b>Growth.</b> Irreversible increase in size; in plants it is open (meristems keep dividing). Phases: meristematic, elongation, maturation. Rates: arithmetic (L = L₀ + rt) or geometric (W = W₀eʳᵗ). A plotted growth curve is sigmoid (lag, log, stationary).'),
   p('<b>Differentiation.</b> Cells specialise; dedifferentiation (they regain the ability to divide, e.g. cork cambium) and redifferentiation. Development is plastic: heterophylly in cotton and buttercup.'),
   T([['Auxin (IAA)', 'Cell elongation, apical dominance, rooting of cuttings, parthenocarpy; 2,4-D kills dicot weeds'], ['Gibberellin (GA)', 'Stem elongation (bolting), seed germination, bigger grapes, malting'], ['Cytokinin', 'Cell division, delays leaf ageing, breaks apical dominance'], ['Ethylene', 'Fruit ripening, abscission, a gas'], ['Abscisic acid (ABA)', 'Stress hormone: stomatal closure, seed dormancy']], ['Hormone', 'Main effects']),
   p('<b>Photoperiodism and vernalisation.</b> Flowering depends on day length: long-day, short-day and day-neutral plants (the leaf senses it). Vernalisation: some plants (winter wheat) need a cold period before flowering.'),
   p('<b>Seed dormancy.</b> Caused by hard seed coats, inhibitors (ABA) or immature embryos; broken by scarification, gibberellins, chilling or light.')],
  ['Growth curve is sigmoid.', 'Auxin: elongation and apical dominance.', 'Gibberellin: bolting; cytokinin: cell division.', 'Ethylene ripens fruit; ABA closes stomata.', 'Photoperiodism and vernalisation control flowering.'],
  ['W = W₀ eʳᵗ (geometric growth)', 'ABA = stress hormone'],
  ('Why does removing the shoot tip make a plant bushy?', 'The shoot tip makes auxin, which suppresses the lateral buds (apical dominance).', 'Removing it lowers auxin reaching the buds.', 'The lateral buds then grow into branches: a hedge becomes bushy.'),
  ['Ethylene is a gas.', 'Cytokinins delay ageing; ABA promotes dormancy.', 'Photoperiod is sensed by leaves, not the shoot tip.'])

B('breathing-and-exchange-of-gases', 'Breathing moves air in and out of the lungs; oxygen and carbon dioxide are exchanged and carried by the blood.',
  'Air enters the lungs because the diaphragm and rib muscles enlarge the chest; gases diffuse across the alveoli, and blood carries O₂ mainly on haemoglobin.',
  [p('<b>Respiratory system.</b> Nostrils → pharynx → larynx → trachea → bronchi → bronchioles → alveoli. Alveoli give a huge, thin, moist surface for diffusion. Lungs are covered by pleural membranes.'),
   p('<b>Mechanism.</b> Inspiration: diaphragm contracts and flattens, external intercostal muscles lift the ribs, chest volume rises, pressure in the lungs falls below atmospheric and air flows in. Expiration is usually passive (relaxation).'),
   p('<b>Volumes.</b> Tidal volume about 500 mL; inspiratory reserve 2500–3000 mL; expiratory reserve 1000–1100 mL; residual volume 1100–1200 mL. Vital capacity = IRV + TV + ERV; total lung capacity = VC + RV.'),
   p('<b>Gas exchange.</b> By diffusion down partial pressure gradients: pO₂ alveoli 104 mm Hg > deoxygenated blood 40; pCO₂ blood 45 > alveoli 40. CO₂ is 20–25 times more soluble than O₂, so it diffuses easily despite a smaller gradient.'),
   p('<b>Transport.</b> About 97% of O₂ travels as oxyhaemoglobin. The oxygen dissociation curve is sigmoid; high pCO₂, H⁺, temperature push O₂ off haemoglobin in tissues. CO₂: about 70% as bicarbonate (via carbonic anhydrase), 20–25% as carbaminohaemoglobin, 7% dissolved.'),
   p('<b>Control and disorders.</b> The respiratory rhythm centre in the medulla (with the pneumotaxic centre in the pons) controls breathing; chemosensitive areas respond to CO₂ and H⁺. Disorders: asthma (bronchiole spasm), emphysema (damaged alveoli, often from smoking), occupational lung diseases (silicosis, asbestosis).')],
  ['Diaphragm contraction starts inspiration.', 'Vital capacity = IRV + TV + ERV.', 'Gases move down partial pressure gradients.', '97% of O₂ carried as oxyhaemoglobin.', 'Most CO₂ carried as bicarbonate.'],
  ['VC = IRV + TV + ERV', 'TLC = VC + RV', 'pO₂: alveoli 104, tissues 40 mm Hg'],
  ('Why can CO₂ diffuse as fast as O₂ even though its pressure difference is smaller?', 'The pCO₂ gradient (45 → 40 mm Hg) is much smaller than the pO₂ gradient (104 → 40).', 'But CO₂ is 20–25 times more soluble in the membrane fluids.', 'So the amount of CO₂ diffusing per unit gradient is much greater.'),
  ['Normal expiration is passive.', 'Residual volume cannot be breathed out.', 'Breathing is controlled mainly by CO₂ and H⁺ levels, not O₂.'])

B('body-fluids-and-circulation', 'Blood and lymph carry materials around the body; the heart pumps blood through a double circulation.',
  'Blood carries gases, food, hormones and wastes; the four-chambered heart pumps it in a double circulation, with each beat started by the SA node.',
  [p('<b>Blood.</b> Plasma (about 55%: water, proteins like fibrinogen, globulins, albumin, salts) and formed elements: RBCs (haemoglobin, no nucleus, live about 120 days), WBCs (neutrophils most common, lymphocytes for immunity, monocytes, eosinophils, basophils), platelets (clotting). Clotting: thrombokinase → thrombin → fibrin threads (needs Ca²⁺).'),
   p('<b>Blood groups.</b> ABO: A, B, AB (universal recipient), O (universal donor). Rh factor: an Rh⁻ mother carrying an Rh⁺ baby can make antibodies that harm a later Rh⁺ baby (erythroblastosis foetalis); prevented by anti-Rh injection.'),
   p('<b>Lymph.</b> Tissue fluid drains into lymph vessels; lymph carries fats from the intestine (lacteals) and has lymphocytes.'),
   HEART,
   p('<b>Cardiac cycle.</b> About 0.8 s at 72 beats per minute: atrial systole, ventricular systole, joint diastole. Stroke volume about 70 mL; cardiac output = stroke volume × heart rate ≈ 5 L/min. Heart sounds: “lub” (AV valves close) and “dub” (semilunar valves close). The SA node (pacemaker) starts each beat; the AV node, bundle of His and Purkinje fibres spread it. ECG waves: P (atrial depolarisation), QRS (ventricular depolarisation), T (ventricular repolarisation).'),
   p('<b>Double circulation.</b> Pulmonary (right ventricle → lungs → left atrium) and systemic (left ventricle → body → right atrium). Fish have a two-chambered heart (single circulation), amphibians and most reptiles three chambers, birds and mammals four.'),
   p('<b>Disorders.</b> Hypertension (above 140/90 mm Hg), coronary artery disease (atherosclerosis), angina, heart failure.')],
  ['RBCs carry O₂; WBCs defend; platelets clot.', 'O universal donor; AB universal recipient.', 'SA node is the pacemaker.', 'Cardiac output ≈ 5 L/min.', 'P, QRS, T waves in an ECG.'],
  ['Cardiac output = stroke volume × heart rate', 'Normal BP ≈ 120/80 mm Hg'],
  ('Calculate the cardiac output if stroke volume is 70 mL and heart rate is 72 per minute.', 'Cardiac output = stroke volume × heart rate.', '= 70 × 72 = 5040 mL/min.', '≈ 5 L/min.'),
  ['Mammalian RBCs lack a nucleus.', 'Pulmonary veins carry oxygenated blood.', 'The SA node, not the brain, starts each heartbeat.'])

B('excretory-products-and-their-elimination', 'Animals remove nitrogenous wastes as ammonia, urea or uric acid; the human kidney filters blood and makes urine through nephrons.',
  'Kidneys filter blood in nephrons, reabsorb useful substances and secrete wastes, concentrating urine with the help of hormones such as ADH.',
  [p('<b>Nitrogenous wastes.</b> Ammonotelic (ammonia, most toxic, needs much water: bony fish, aquatic amphibians), ureotelic (urea: mammals, many land amphibians), uricotelic (uric acid, least water: birds, reptiles, insects).'),
   NEPH,
   p('<b>Nephron.</b> About a million per kidney. Glomerulus + Bowman’s capsule (Malpighian body), proximal convoluted tubule (PCT), loop of Henle, distal convoluted tubule (DCT), collecting duct.'),
   p('<b>Urine formation.</b> (1) Glomerular filtration: about 125 mL/min (GFR), 180 L/day. (2) Reabsorption: about 99% of the filtrate is taken back; PCT reabsorbs glucose, amino acids and most water. (3) Secretion of H⁺, K⁺ and ammonia keeps pH and ion balance.'),
   p('<b>Concentrating urine.</b> The loop of Henle and vasa recta set up a counter-current system that makes the medulla very salty (up to about 1200 mOsm/L), so water leaves the collecting duct and urine becomes concentrated.'),
   p('<b>Regulation.</b> ADH (vasopressin) increases water reabsorption. Renin–angiotensin–aldosterone raises blood pressure and Na⁺ reabsorption. ANF (from the heart) opposes it. Micturition is a reflex.'),
   p('<b>Disorders.</b> Uraemia (urea builds up; treated by haemodialysis), kidney stones, glomerulonephritis. Kidney transplant is the final treatment for kidney failure. Other excretory organs: lungs (CO₂), liver (bile pigments), skin (sweat, sebum).')],
  ['Ammonotelic, ureotelic, uricotelic animals.', 'GFR ≈ 125 mL/min; 99% reabsorbed.', 'PCT reabsorbs glucose and most water.', 'Counter-current mechanism concentrates urine.', 'ADH increases water reabsorption.'],
  ['GFR ≈ 125 mL/min ≈ 180 L/day', 'Urine ≈ 1.5 L/day'],
  ('Why does a person with diabetes insipidus pass large volumes of dilute urine?', 'Diabetes insipidus means too little ADH.', 'Without ADH the collecting ducts reabsorb little water.', 'So much water is lost in very dilute urine.'),
  ['Uric acid is the least toxic and needs least water.', 'Glucose in urine is not normal.', 'ADH and aldosterone act differently: water versus sodium.'])

B('locomotion-and-movement', 'Movement comes from muscle contraction; muscles pull on bones of the skeleton across joints.',
  'Muscles contract by actin filaments sliding over myosin, powered by ATP and triggered by calcium; they move bones that meet at joints.',
  [p('<b>Types of movement.</b> Amoeboid (macrophages), ciliary (trachea, oviducts), muscular (limbs, jaws).'),
   p('<b>Muscle structure.</b> A skeletal muscle has bundles (fascicles) of muscle fibres; each fibre has many myofibrils with light (I) and dark (A) bands. A sarcomere is the unit between two Z lines. Thin filaments: actin (with troponin and tropomyosin). Thick filaments: myosin with heads that bind actin.'),
   SARC,
   p('<b>Contraction.</b> A nerve impulse releases acetylcholine at the neuromuscular junction; the impulse spreads and the sarcoplasmic reticulum releases Ca²⁺. Ca²⁺ binds troponin, uncovering binding sites on actin. Myosin heads (using ATP) attach, pull actin towards the centre and detach: sliding filament theory. I band and H zone shorten; A band stays the same.'),
   p('<b>Skeleton.</b> 206 bones in adults: axial (80: skull 22, vertebral column 26, sternum, 24 ribs, hyoid) and appendicular (126: limbs and girdles). Ribs: 7 true, 3 false, 2 floating pairs.'),
   p('<b>Joints and disorders.</b> Fibrous (skull sutures, immovable), cartilaginous (between vertebrae), synovial (freely movable: ball and socket at shoulder and hip, hinge at knee and elbow, pivot between atlas and axis, gliding between carpals, saddle at the thumb). Disorders: myasthenia gravis (autoimmune), muscular dystrophy, tetany (low Ca²⁺), arthritis, osteoporosis, gout (uric acid crystals in joints).')],
  ['Sarcomere: Z line to Z line.', 'Ca²⁺ binds troponin; ATP powers myosin.', 'In contraction I band and H zone shorten; A band unchanged.', '206 bones: 80 axial, 126 appendicular.', 'Synovial joints: ball and socket, hinge, pivot, gliding, saddle.'],
  ['Sliding filament theory', 'Ribs: 7 true + 3 false + 2 floating pairs'],
  ('What happens to the A band, I band and H zone during contraction?', 'Actin filaments slide inwards over myosin.', 'The I band and H zone become shorter because actin overlaps more with myosin.', 'The A band (length of myosin) does not change.'),
  ['The A band does not shorten.', 'Calcium binds troponin, not myosin.', 'The knee is a hinge joint, not ball and socket.'])

B('neural-control-and-coordination', 'The nervous system uses electrical impulses and chemical synapses to coordinate the body; the brain and reflex arcs control responses.',
  'Neurons carry impulses as changes in membrane potential; synapses pass the signal on chemically, and the brain and spinal cord coordinate the body.',
  [NEURON,
   p('<b>Nervous system.</b> Central (brain and spinal cord) and peripheral (cranial and spinal nerves); the autonomic system (sympathetic and parasympathetic) controls involuntary organs.'),
   p('<b>Nerve impulse.</b> Resting potential about −70 mV (more Na⁺ outside, K⁺ inside; Na⁺–K⁺ pump). A stimulus opens Na⁺ channels: Na⁺ rushes in and the inside becomes positive (depolarisation, action potential). K⁺ then moves out (repolarisation). The impulse travels along the axon; in myelinated fibres it jumps between nodes of Ranvier (saltatory conduction), which is faster.'),
   p('<b>Synapse.</b> Electrical synapses pass current directly (rare). Chemical synapses release neurotransmitters (e.g. acetylcholine) from vesicles; they cross the synaptic cleft and bind receptors on the next neuron. Transmission is one-way.'),
   p('<b>Brain.</b> Forebrain: cerebrum (two hemispheres joined by the corpus callosum; thinking, memory, senses, voluntary movement), thalamus (relay), hypothalamus (temperature, hunger, thirst, hormones). Midbrain. Hindbrain: pons, cerebellum (balance and coordination), medulla (breathing, heartbeat, swallowing). Brainstem = midbrain + pons + medulla.'),
   p('<b>Reflex arc.</b> Receptor → sensory neuron → spinal cord (interneuron) → motor neuron → effector. The knee jerk is a quick, involuntary reflex.'),
   p('<b>Sense organs</b> (overview). Eye: cornea, lens, retina with rods (dim light) and cones (colour); blind spot has no photoreceptors. Ear: hearing (cochlea, organ of Corti) and balance (vestibular apparatus).')],
  ['Resting potential about −70 mV.', 'Na⁺ in: depolarisation; K⁺ out: repolarisation.', 'Saltatory conduction in myelinated fibres.', 'Cerebellum: balance; medulla: breathing and heartbeat.', 'Reflex arc: receptor → sensory → CNS → motor → effector.'],
  ['Resting potential ≈ −70 mV', 'Brainstem = midbrain + pons + medulla'],
  ('Why does an impulse travel faster in a myelinated neuron?', 'Myelin insulates the axon so current cannot leak out.', 'Action potentials form only at the gaps (nodes of Ranvier).', 'The impulse jumps from node to node (saltatory conduction), which is much faster.'),
  ['During depolarisation Na⁺ enters; it does not leave.', 'The cerebellum, not the cerebrum, mainly controls balance.', 'Chemical synapses work in one direction only.'])

B('chemical-coordination-and-integration', 'Endocrine glands release hormones into the blood that control growth, metabolism and reproduction; most work by feedback.',
  'Hormones are chemical messengers made by endocrine glands; they travel in blood to target cells and are controlled mainly by negative feedback.',
  [T([['Hypothalamus', 'Releasing and inhibiting hormones; makes ADH and oxytocin'], ['Pituitary (anterior)', 'GH, TSH, ACTH, FSH, LH, prolactin, MSH'], ['Pituitary (posterior)', 'Stores and releases ADH and oxytocin'], ['Pineal', 'Melatonin (sleep–wake rhythm)'], ['Thyroid', 'T₃, T₄ (metabolism); calcitonin (lowers blood Ca²⁺)'], ['Parathyroid', 'PTH (raises blood Ca²⁺)'], ['Thymus', 'Thymosins (T-cell maturation)'], ['Adrenal cortex', 'Cortisol, aldosterone, sex steroids'], ['Adrenal medulla', 'Adrenaline, noradrenaline (fight or flight)'], ['Pancreas (islets)', 'Insulin (lowers glucose), glucagon (raises it)'], ['Testis / ovary', 'Testosterone / oestrogen, progesterone']], ['Gland', 'Main hormones and roles']),
   p('<b>Disorders.</b> Excess GH in childhood: gigantism; in adults: acromegaly; too little: dwarfism. Iodine deficiency: goitre; low thyroid hormone in children: cretinism, in adults myxoedema; excess: exophthalmic goitre (Graves’ disease). Too little insulin: diabetes mellitus. Too little ADH: diabetes insipidus. Adrenal cortex underactivity: Addison’s disease.'),
   p('<b>How hormones act.</b> Protein and amine hormones (insulin, adrenaline) bind receptors on the cell membrane and work through second messengers like cAMP or Ca²⁺. Steroid and thyroid hormones enter the cell and bind receptors inside, acting on genes.'),
   p('<b>Feedback.</b> Negative feedback keeps hormone levels steady: high thyroid hormone lowers TSH release, which lowers thyroid output. The hypothalamus–pituitary axis links the nervous and endocrine systems.')],
  ['Hypothalamus controls the pituitary.', 'Posterior pituitary releases ADH and oxytocin made in the hypothalamus.', 'Insulin lowers, glucagon raises blood glucose.', 'Calcitonin lowers, PTH raises blood calcium.', 'Negative feedback controls hormone levels.'],
  ['Insulin ↓ glucose · Glucagon ↑ glucose', 'Calcitonin ↓ Ca²⁺ · PTH ↑ Ca²⁺'],
  ('Why does iodine deficiency cause the thyroid to enlarge (goitre)?', 'Without iodine the thyroid cannot make enough T₃ and T₄.', 'Low thyroid hormone lets the pituitary release more TSH (negative feedback is lost).', 'High TSH keeps stimulating the gland, which grows larger.'),
  ['ADH is made in the hypothalamus, not the posterior pituitary.', 'Diabetes insipidus and diabetes mellitus have different causes.', 'Adrenaline comes from the medulla, cortisol from the cortex.'])
