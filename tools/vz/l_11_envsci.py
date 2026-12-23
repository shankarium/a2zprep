from kit import *
EE, EC, ST, IR = 'upsc-environment-ecology-biodiversity/', 'upsc-environment-climate-pollution-conventions/', 'upsc-science-technology-in-news/', 'upsc-current-events-international-relations/'
ES = 'upsc-economy-economic-social-development/'

# ------------------------------------------------ ENVIRONMENT
lesson(EE + 'biodiversity-levels-hotspots-and-conservation', 'Biodiversity',
 cards('Three levels', [('🧬', 'Genes', 'many kinds of mango', 'Genes: many kinds of the same mango.'), ('🦜', 'Species', 'tiger, neem, frog', 'Species: tiger, neem, frog.'), ('🏞️', 'Ecosystems', 'forest, desert, reef', 'Ecosystems: forest, desert, reef.')], cols=3),
 india('Four hotspots touch India', ['A hotspot is rich in special life, and in danger.', 'The Himalaya.', 'Indo-Burma, in the north-east.', 'The Western Ghats, with Sri Lanka.', 'Sundaland, which takes in the Nicobar Islands.'], (), [(93.6, 8.2, 'Sundaland (Nicobar)', 4, 'l')], [([(76, 32.6), (79, 30.6), (84, 28.2), (91, 27.8), (95, 28.8)], BL, 1, 'Himalaya', (83, 30)), ([(92.6, 26), (93.4, 24.6), (93, 23)], OR, 2, 'Indo-Burma', (90.6, 21.8)), ([(73.6, 20), (74.4, 15.5), (75.8, 12), (77.1, 8.8)], GR, 3, 'Western Ghats', (71.6, 14.6))]),
 versus('Save it where?', ('🏞️', 'In situ'), ('🏦', 'Ex situ'), [('in its own home', 'outside its home', 'In situ saves it in its own home. Ex situ, outside.'), ('park, sanctuary, biosphere reserve', 'zoo, seed bank, botanical garden', 'Parks and reserves are in situ. Zoos and seed banks are ex situ.')], ca=GR, cb=BL),
 quiz('To be a hotspot, a region must have lost at least:', ['10% of its natural plant cover', '30%', '50%', '70%'], 3, 'And it must have 1,500 or more plant species found nowhere else.'),
 remember('Genes, species, ecosystems', 'Hotspot: 1,500 endemic plants + 70% lost', 'Word “hotspot”: Norman Myers, 1988'))

lesson(EE + 'species-and-iucn-red-list', 'The IUCN Red List',
 layers('Steps of danger', [('Extinct', 'none left: dodo', 'Extinct: none left, like the dodo.'), ('Extinct in the Wild', 'only in zoos', 'Extinct in the wild: only in zoos.'), ('Critically Endangered', 'Great Indian Bustard, gharial', 'Critically endangered: the Great Indian Bustard and the gharial.'), ('Endangered', 'tiger, Ganges river dolphin', 'Endangered: the tiger and the Ganges river dolphin.'), ('Vulnerable', 'one-horned rhino, snow leopard', 'Vulnerable: the one-horned rhino and the snow leopard.'), ('Least Concern', 'many left: blackbuck', 'Least concern: many are left, like the blackbuck.')], up=True),
 raw('Three words asked often', ['Endemic: found only in one place, like the lion-tailed macaque of the Western Ghats.', 'Keystone: remove it, and the whole house falls. Like the fig tree.', 'Flagship: the face of a campaign, like the tiger.'],
  [(0, em(60, 46, '🐒', 40) + tx(60, 92, 'Endemic', 15, BL) + tx(60, 112, 'only here', 12, MU)), (1, em(180, 46, '🌳', 40) + tx(180, 92, 'Keystone', 15, GR) + tx(180, 112, 'holds the rest', 12, MU)), (2, em(300, 46, '🐅', 40) + tx(300, 92, 'Flagship', 15, OR) + tx(300, 112, 'the face', 12, MU))], 130),
 quiz('The Great Indian Bustard is:', ['Vulnerable', 'Endangered', 'Critically Endangered', 'Extinct'], 2, 'Very few are left, mostly in Rajasthan.'),
 remember('Vulnerable < Endangered < Critical', 'IUCN: Gland, Switzerland', 'CITES controls trade in species', 'Status can change: check the latest list'))

lesson(EE + 'wetlands-mangroves-and-coral-reefs', 'Wetlands, Mangroves, Corals',
 cards('Why wetlands matter', [('🧽', 'Sponge', 'soak up floods', 'A wetland is a sponge. It soaks up floods.'), ('🚰', 'Filter', 'clean the water', 'It is a filter. It cleans water.'), ('🦆', 'Home', 'for migrating birds', 'It is a home for birds that come from far.'), ('📜', 'Ramsar', 'treaty of 1971, Iran', 'The Ramsar treaty of 1971 protects wetlands.')]),
 raw('How a mangrove breathes', ['Mangroves stand in salt water and mud. There is no air in this mud.', 'So some roots grow up, out of the mud, to breathe.', 'Their seeds start to grow while still on the tree. And the trees break the force of storms.'],
  [(0, R(0, 108, 360, 52, '#bfe0ff', 0) + R(0, 146, 360, 40, '#c9a26b', 0) + R(104, 66, 12, 82, BR, 3) + C(110, 48, 40, GR) + P('M110 146L78 176M110 146L142 176', BR, 5)), (1, ''.join(R(168 + 18 * i, 96, 6, 62, BR, 3) for i in range(5)) + tx(222, 78, 'breathing roots', 14, OR)), (2, em(134, 60, '🌱', 20) + tx(276, 30, 'wall against storms', 14, BL))], 196),
 raw('Why a coral turns white', ['Coral is a tiny animal. Tiny algae live inside it, give it food, and give it colour.', 'When the sea gets too warm, the coral throws out the algae.', 'It turns white. This is bleaching. If it stays warm, the coral dies.'],
  [(0, C(70, 56, 34, PK, PK, 3) + P('M70 84V50M70 66L54 44M70 62L86 40', WH, 7) + tx(74, 108, 'coral + algae', 14, PK)), (1, em(180, 36, '🌡️', 36) + arr(122, 66, 238, 66, RD, 4) + tx(180, 88, 'warm sea', 13, RD)), (2, C(290, 56, 34, WH, MU, 3) + P('M290 84V50M290 66L274 44M290 62L306 40', LINE, 7) + tx(290, 108, 'bleached', 14, MU))], 128),
 quiz('Which State has the largest mangrove area?', ['Gujarat', 'West Bengal', 'Kerala', 'Odisha'], 1, 'West Bengal, with the Sundarbans. Gujarat is second.'),
 remember('Ramsar: 2 February 1971', 'Reefs: Mannar, Kutch, Lakshadweep, Andaman', 'MISHTI scheme: mangroves, 2023'))

lesson(EC + 'climate-change-science-and-impacts', 'Climate Change',
 raw('The blanket around the earth', ['Sunlight comes in and warms the earth.', 'The earth sends heat back.', 'Some gases hold this heat, like a blanket. This is good. Without it, the earth would freeze.', 'But we burn coal and oil. The blanket gets thicker, and the earth gets hotter.'],
  [(0, em(42, 36, '☀️', 44) + arr(66, 54, 146, 128, YE, 5) + C(180, 190, 74, BL)), (1, arr(196, 114, 222, 74, RD, 4)), (2, P('M70 150A128 128 0 0 1 290 150', MU, 8, op=.6) + P('M224 76Q262 78 244 122', RD, 4) + arr(248, 112, 242, 126, RD, 4) + tx(300, 60, 'CO₂, CH₄, N₂O', 13, MU)), (3, P('M58 142A140 140 0 0 1 302 142', RD, 12, op=.5) + em(180, 186, '🥵', 50) + em(322, 170, '🏭', 34))], 236),
 bars('How strong is each gas?', [('Carbon dioxide', 1, '1 (the base)', 'Carbon dioxide is the base: 1.'), ('Methane', 28, 'about 28 times', 'Methane is about 28 times stronger over 100 years. It comes from rice fields, cattle and waste.'), ('Nitrous oxide', 265, 'about 265', 'Nitrous oxide is about 265 times stronger. It comes from fertilisers.')], note='But there is far more CO₂, so it does the most harm'),
 cards('What happens?', [('🧊', 'Ice melts', 'glaciers shrink', 'Ice melts and glaciers shrink.'), ('🌊', 'Sea rises', 'islands in danger', 'The sea rises. Islands are in danger.'), ('🌪️', 'Strong storms', 'floods and droughts', 'Storms, floods and droughts get stronger.'), ('🌾', 'Less food', 'wheat hates heat', 'Crops like wheat suffer in the heat.')]),
 quiz('Which is NOT a greenhouse gas?', ['Methane', 'Water vapour', 'Nitrogen', 'Carbon dioxide'], 2, 'Nitrogen is most of our air, but does not hold heat.'),
 remember('Blanket is good, thick blanket is bad', 'IPCC: 1988, by WMO and UNEP', 'Mitigation: cut gases', 'Adaptation: learn to live with it'))

lesson(EC + 'the-climate-regime-unfccc-to-paris', 'Climate Talks',
 timeline('From Rio to Paris', [('1992', 'Rio Earth Summit', 'UNFCCC is born', '1992, Rio. The climate treaty is born.'), ('1997', 'Kyoto Protocol', 'only rich countries must cut', '1997, Kyoto. Only rich countries must cut.'), ('2015', 'Paris Agreement', 'every country makes a promise', '2015, Paris. Every country makes its own promise.'), ('2022', 'Loss and Damage Fund', 'agreed at Sharm el-Sheikh', '2022. A fund for countries hit by climate harm is agreed.'), ('2023', 'First global stocktake', 'Dubai', '2023, Dubai. The world checks its progress for the first time.')]),
 raw('The Paris goal', ['Keep warming well below 2 degrees.', 'Try for 1.5 degrees.', 'Every five years, each country gives a new promise. It is called an N D C.'],
  [(0, R(40, 20, 26, 120, '#e8edf8', 13) + C(53, 146, 22, RD) + R(46, 50, 14, 90, RD, 7) + L(66, 46, 130, 46, RD, 3) + tx(140, 47, 'well below 2 °C', 17, RD, True, 'start')), (1, L(66, 84, 130, 84, GR, 3) + tx(140, 85, 'try for 1.5 °C', 17, GR, True, 'start')), (2, tx(140, 128, 'NDC every 5 years', 15, BL, True, 'start'))], 178),
 versus('Kyoto and Paris', ('🏯', 'Kyoto 1997'), ('🗼', 'Paris 2015'), [('rich countries only', 'all countries', 'Kyoto was for rich countries. Paris is for all.'), ('targets fixed from above', 'each country decides its own', 'In Kyoto targets came from above. In Paris each decides its own.')]),
 quiz('India’s net zero target year is:', ['2050', '2060', '2070', '2047'], 2, 'Announced at Glasgow in 2021.'),
 remember('Rio: climate, biodiversity, desert', 'CBDR: common, but different duties', 'India: net zero by 2070'))

lesson(EC + 'pollution-air-water-soil-and-noise', 'Pollution',
 raw('How small is PM 2.5?', ['A human hair is about 70 micrometres thick.', 'P M 10 is dust of 10 micrometres.', 'P M 2.5 is so small that it goes deep into the lungs, and even into the blood.'],
  [(0, C(90, 86, 70, mix(BR, .5), BR, 3) + tx(90, 86, 'hair 70', 15, INK)), (1, C(220, 86, 10, OR) + tx(220, 122, 'PM 10', 14, OR)), (2, C(300, 86, 3, RD) + tx(300, 122, 'PM 2.5', 14, RD) + em(300, 40, '🫁', 34))], 172),
 flow('Too much food kills a lake', [('🌾', 'Fertiliser flows in', 'nitrates, phosphates', 'Fertiliser flows into the lake.'), ('🟢', 'Algae grow fast', 'algal bloom', 'Algae grow fast and cover the water.'), ('🦠', 'Algae die and rot', 'bacteria use up oxygen', 'They die. Bacteria eat them and use up the oxygen.'), ('🐟', 'Fish die', 'eutrophication', 'The fish die. This is eutrophication.')]),
 bars('BOD: how dirty is the water?', [('Clean river', 2, 'low BOD', 'Clean water needs little oxygen. Its B O D is low.'), ('Sewage', 20, 'high BOD', 'Dirty water needs a lot of oxygen. Its B O D is high.')]),
 quiz('High BOD in water means:', ['it is clean', 'it is badly polluted', 'it is salty', 'it is cold'], 1, 'Bacteria need more oxygen to break down the dirt.'),
 remember('Acid rain: SO₂ and NOₓ', 'AQI looks at 8 pollutants', 'Minamata: mercury', 'Itai-itai: cadmium'))

lesson(EC + 'ozone-layer-and-other-atmospheric-agreements', 'The Ozone Layer',
 raw('A sun shade in the sky', ['Ozone in the stratosphere stops harmful ultraviolet rays.', 'C F C gases from old fridges and sprays went up and broke it.', 'A hole opened over Antarctica. More of these rays bring skin cancer and eye disease.'],
  [(0, em(180, 20, '☀️', 30) + P('M40 104Q180 44 320 104', PU, 12, op=.7) + arr(146, 40, 122, 64, YE, 4) + tx(56, 72, 'ozone', 14, PU) + P('M20 190Q180 130 340 190', GR, 5)), (1, em(62, 160, '🧴', 24) + arr(76, 146, 110, 98, OR, 3) + tx(62, 128, 'CFC', 14, OR)), (2, C(236, 78, 17, WH, RD, 2) + arr(238, 62, 262, 146, RD, 4) + em(284, 150, '🧍', 26) + tx(316, 116, 'UV', 15, RD))], 206),
 timeline('The repair', [('1985', 'Vienna Convention', 'let us protect it', '1985, Vienna. Countries agree to protect ozone.'), ('1987', 'Montreal Protocol', 'stop CFCs', '1987, Montreal. They agree to stop C F Cs.'), ('2016', 'Kigali Amendment', 'cut HFCs, which heat the earth', '2016, Kigali. They agree to cut H F Cs, because these heat the earth.')]),
 quiz('World Ozone Day is on:', ['5 June', '16 September', '22 April', '2 February'], 1, 'The Montreal Protocol was signed on 16 September 1987.'),
 remember('Good ozone: up high', 'Bad ozone: near the ground', 'Montreal: CFC, Kigali: HFC', 'Measured in Dobson units'))

lesson(EC + 'international-conventions-and-organisations', 'Environment Treaties',
 cards('Match the city', [('🦆', 'Ramsar', 'wetlands, 1971', 'Ramsar: wetlands.'), ('🐘', 'CITES', 'trade in wild species, 1973', 'C I T E S: trade in wild species.'), ('🐢', 'Bonn (CMS)', 'animals that migrate, 1979', 'Bonn: animals that migrate.'), ('☢️', 'Basel', 'dangerous waste, 1989', 'Basel: moving dangerous waste.'), ('🧪', 'Rotterdam', 'ask before sending chemicals, 1998', 'Rotterdam: ask before sending chemicals.'), ('🧴', 'Stockholm', 'poisons that stay, 2001', 'Stockholm: poisons that stay for years.'), ('🌡️', 'Minamata', 'mercury, 2013', 'Minamata: mercury.'), ('🌱', 'Nagoya', 'share gains from genes, 2010', 'Nagoya: share the gains from genetic resources.')]),
 tree('Three children of Rio 1992', 'Rio Earth Summit', [('🌡️', 'UNFCCC', 'climate', 'The climate treaty.'), ('🦜', 'CBD', 'biodiversity', 'The biodiversity treaty.'), ('🏜️', 'UNCCD', 'desert', 'The desert treaty, signed in 1994.')], e='🌍'),
 quiz('The Basel Convention is about:', ['wetlands', 'hazardous waste', 'mercury', 'whales'], 1, 'It controls dangerous waste moving between countries.'),
 remember('Basel: waste, Stockholm: POPs', 'Rotterdam: prior consent', 'Cartagena: living modified organisms', 'UNEP: Nairobi'))

lesson(EC + 'waste-management', 'Waste Management',
 cards('Four bins', [('🍌', 'Wet', 'food, peels', 'Wet: food and peels.'), ('📦', 'Dry', 'paper, plastic, metal', 'Dry: paper, plastic, metal.'), ('🩹', 'Sanitary', 'diapers, pads', 'Sanitary: diapers and pads.'), ('💡', 'Special care', 'bulbs, paint, medicine', 'Special care: bulbs, paint cans, old medicine.')], 'The Solid Waste Management Rules, 2026, ask every home to keep four kinds of waste apart.'),
 pyramid('What is best?', [('Refuse', 'say no', 'Best of all: refuse. Say no.'), ('Reduce', 'use less', 'Then reduce: use less.'), ('Reuse', 'use it again', 'Then reuse it.'), ('Recycle', 'make a new thing', 'Then recycle.'), ('Landfill', 'last choice', 'Dumping is the last choice.')]),
 raw('The maker must take it back', ['A company sells a phone.', 'When it is old, the company must see that it is collected and recycled.', 'This is Extended Producer Responsibility.'],
  [(0, em(60, 56, '🏭', 40) + arr(92, 46, 262, 46, BL, 4) + em(180, 22, '📱', 26) + em(300, 56, '🧑', 40)), (1, arr(262, 78, 92, 78, GR, 4) + em(180, 100, '♻️', 28)), (2, tx(180, 140, 'EPR', 24, INK))], 162),
 quiz('Old medicines and bulbs go to:', ['wet waste', 'dry waste', 'special care waste', 'sanitary waste'], 2, 'They can harm people and soil.'),
 remember('SWM Rules 2026: from 1 April 2026', 'Wet, dry, sanitary, special care', 'EPR: the maker’s duty'))

lesson(EC + 'energy-and-the-environment', 'Clean Energy',
 cards('Three colours of hydrogen', [('🩶', 'Grey', 'from gas, CO₂ goes out', 'Grey hydrogen: made from gas. Carbon dioxide goes out.'), ('🟦', 'Blue', 'from gas, CO₂ is stored', 'Blue: made from gas, but the carbon dioxide is stored.'), ('🟩', 'Green', 'from water, with sun or wind', 'Green: made from water, with solar or wind power.')], cols=3),
 raw('Making green hydrogen', ['Take water.', 'Pass electricity from the sun through it.', 'It splits into hydrogen and oxygen. No smoke.'],
  [(0, R(130, 60, 100, 90, '#bfe0ff', 10, BL, 3) + tx(180, 110, 'H₂O', 22, BL)), (1, em(46, 40, '☀️', 36) + P('M70 50Q110 40 150 76', YE, 5) + tx(56, 82, 'electricity', 13, OR)), (2, C(270, 50, 24, GR) + tx(270, 50, 'H₂', 17, WH) + C(312, 114, 20, PU) + tx(312, 114, 'O₂', 15, WH) + arr(232, 76, 246, 64, GR, 3) + arr(232, 112, 288, 113, PU, 3))], 170),
 bars('India’s targets', [('Non-fossil power by 2030', 500, '500 GW', 'By 2030, 500 gigawatts from non-fossil sources.'), ('Nuclear power by 2047', 100, '100 GW', 'By 2047, 100 gigawatts of nuclear power.')]),
 quiz('Hydrogen made from natural gas without storing CO₂ is:', ['green', 'blue', 'grey', 'pink'], 2, 'Grey hydrogen.'),
 remember('Green H₂: 5 million tonnes a year by 2030', 'PM-KUSUM: solar pumps', 'PM Surya Ghar: rooftop solar'))

lesson(EC + 'environmental-laws-bodies-and-assessment', 'Environment Laws',
 timeline('The laws', [('1972', 'Wildlife Protection Act', '', '1972, the Wildlife Protection Act.'), ('1974', 'Water Act', 'pollution boards are born', '1974, the Water Act. Pollution boards are born.'), ('1980', 'Forest Conservation Act', '', '1980, the Forest Conservation Act.'), ('1981', 'Air Act', '', '1981, the Air Act.'), ('1986', 'Environment Protection Act', 'after the Bhopal gas tragedy', '1986, the Environment Protection Act, after the Bhopal gas tragedy.'), ('2002', 'Biological Diversity Act', '', '2002, the Biological Diversity Act.'), ('2010', 'National Green Tribunal', 'a court for nature', '2010, the National Green Tribunal, a court for nature.')]),
 flow('Before a big project: EIA', [('🔍', 'Screening', 'is a study needed?', 'Screening: is a study needed?'), ('📋', 'Scoping', 'what to study', 'Scoping: decide what to study.'), ('🙋', 'Public hearing', 'local people speak', 'Public hearing: local people speak.'), ('⚖️', 'Appraisal', 'experts say yes or no', 'Appraisal: experts say yes or no.')]),
 quiz('The Environment (Protection) Act, 1986 followed:', ['the Chernobyl accident', 'the Bhopal gas tragedy', 'the 2004 tsunami', 'the Chipko movement'], 1, 'The gas leak was in December 1984.'),
 remember('Wildlife 72, Water 74, Air 81, EPA 86', 'NGT: 2010', 'EIA: screen, scope, hear, appraise'))

lesson(EE + 'agriculture-forests-and-environment', 'Forests and Farming',
 cards('Farming that saves nature', [('🐄', 'Natural', 'dung, urine, no chemicals', 'Natural farming uses dung and urine, no chemicals.'), ('🌳', 'Agroforestry', 'trees with crops', 'Agroforestry: trees with crops.'), ('💧', 'Drip', 'water at the root', 'Drip: water only at the root.'), ('🫘', 'Pulses', 'put nitrogen back', 'Pulses put nitrogen back into the soil.')]),
 bars('How dense is a forest?', [('Very dense', 100, '70% or more', 'Very dense: trees cover 70% or more.'), ('Moderately dense', 55, '40 to 70%', 'Moderately dense: 40 to 70%.'), ('Open', 25, '10 to 40%', 'Open forest: 10 to 40%.')]),
 raw('Why is the stubble burnt?', ['Rice is cut in October. Wheat must be sown soon after.', 'There is little time, so some farmers burn the straw. The smoke goes to the cities.', 'Machines can mix the straw into the soil, or turn it into fuel.'],
  [(0, em(50, 46, '🌾', 38) + tx(50, 86, 'October', 13, MU) + arr(80, 46, 138, 46, INK, 3)), (1, em(170, 46, '🔥', 38) + tx(174, 86, 'burn: smoke', 13, RD) + em(216, 26, '💨', 26)), (2, em(290, 46, '🚜', 40) + tx(284, 86, 'mix in soil ✓', 13, GR))], 106),
 quiz('Forest with tree cover of 70% and above is called:', ['open', 'very dense', 'scrub', 'moderately dense'], 1, 'In the State of Forest Report.'),
 remember('National goal: 33% under forest and trees', 'State of Forest Report: every two years', 'Pulses fix nitrogen'))

# ------------------------------------------------ SCIENCE IN THE NEWS
lesson(ST + 'space-technology', 'Space Technology',
 raw('Three roads in the sky', ['Low earth orbit: a few hundred kilometres up. Good for photos of the earth.', 'Medium orbit: about 20,000 kilometres. Used for G P S.', 'Geostationary orbit: about 36,000 kilometres. The satellite turns with the earth, so it seems to stand still. Good for T V.'],
  [(0, C(90, 110, 30, BL) + tx(90, 110, 'Earth', 12, WH) + C(90, 110, 44, 'none', GR, 2.5) + move('M90 66A44 44 0 1 1 89.9 66', 3, 5, GR) + tx(280, 40, 'LEO: photos', 14, GR)), (1, C(90, 110, 66, 'none', OR, 2.5) + move('M90 44A66 66 0 1 1 89.9 44', 6, 5, OR) + tx(280, 84, '20,000 km: GPS', 14, OR)), (2, C(90, 110, 86, 'none', PU, 2.5) + move('M90 24A86 86 0 1 1 89.9 24', 11, 6, PU) + tx(280, 128, '36,000 km:', 14, PU) + tx(280, 148, 'TV, weather', 14, PU))], 212),
 cards('ISRO’s vehicles', [('🛵', 'SSLV', 'small satellites', 'S S L V: small satellites.'), ('🚗', 'PSLV', 'the workhorse', 'P S L V: the workhorse. It launched Chandrayaan 1 and Mangalyaan.'), ('🚚', 'GSLV', 'cryogenic engine', 'G S L V: with a cryogenic engine.'), ('🚛', 'LVM3', 'heaviest: Chandrayaan-3', 'L V M 3: the heaviest. It launched Chandrayaan 3.')]),
 timeline('India’s big days', [('2008', 'Chandrayaan-1', 'signs of water on the Moon', '2008, Chandrayaan 1 finds signs of water on the Moon.'), ('2014', 'Mangalyaan reaches Mars', 'at the first try', '2014, Mangalyaan reaches Mars at the first try.'), ('2023', 'Chandrayaan-3', 'near the south pole, 23 August', '2023, Chandrayaan 3 lands near the south pole of the Moon.'), ('2024', 'Aditya-L1 at its place', 'watches the Sun', '2024, Aditya L1 reaches its place to watch the Sun.')]),
 quiz('A geostationary satellite is at about:', ['400 km', '2,000 km', '20,000 km', '36,000 km'], 3, 'It goes round once a day, like the earth.'),
 remember('National Space Day: 23 August', 'Cryogenic: liquid hydrogen + liquid oxygen', 'NavIC: India’s own GPS', 'L1: 15 lakh km from the earth'))

lesson(ST + 'nuclear-technology', 'Nuclear Technology',
 raw('Split one, get heat', ['A slow neutron hits a uranium 235 nucleus.', 'It splits into two, and gives a lot of heat.', 'It also throws out two or three neutrons. They hit others. This is a chain reaction.'],
  [(0, C(40, 90, 8, MU) + arr(52, 90, 116, 90, INK, 3) + C(150, 90, 30, PU) + tx(150, 90, 'U-235', 13, WH)), (1, C(236, 46, 20, OR) + C(236, 134, 20, TE) + arr(180, 76, 212, 56, OR, 3) + arr(180, 104, 212, 124, TE, 3) + em(276, 46, '🔥', 24)), (2, ''.join(C(300, 74 + 18 * i, 6, MU) for i in range(3)) + arr(186, 92, 288, 92, MU, 3) + tx(330, 92, '→ …', 15, MU))], 168),
 flow('India’s three stages', [('1️⃣', 'Natural uranium', 'heavy water reactors; gives plutonium', 'Stage one: natural uranium in heavy water reactors. It leaves plutonium.'), ('2️⃣', 'Plutonium', 'fast breeder: makes more fuel', 'Stage two: plutonium in fast breeder reactors. They make more fuel than they use.'), ('3️⃣', 'Thorium', 'Kerala’s sands have plenty', 'Stage three: thorium. India has plenty in the beach sands of Kerala.')]),
 cards('Inside a reactor', [('⚫', 'Fuel', 'uranium', 'Fuel: uranium.'), ('🐢', 'Moderator', 'slows neutrons: heavy water', 'The moderator slows neutrons.'), ('🛑', 'Control rods', 'eat neutrons: cadmium, boron', 'Control rods eat neutrons and stop the reaction.'), ('💧', 'Coolant', 'carries heat away', 'The coolant carries the heat away.')]),
 quiz('Control rods are made of:', ['graphite', 'cadmium or boron', 'uranium', 'iron'], 1, 'They absorb neutrons.'),
 remember('Fission: split; fusion: join (Sun)', 'Tarapur: first power plant, 1969', 'Pokhran: 1974 and 1998', 'India’s rule: no first use'))

lesson(ST + 'defence-technology', 'Missiles',
 raw('Ball or aeroplane?', ['A ballistic missile is like a ball you throw. The engine pushes at the start, then it falls in a curve.', 'A cruise missile is like a small plane. The engine works all the way, and it flies low.'],
  [(0, P('M30 140Q180 -40 330 140', RD, 4, dash='8 6') + em(180, 46, '🚀', 28) + tx(180, 84, 'Agni, Prithvi', 15, RD)), (1, P('M30 140H120Q150 118 180 128T330 140', BL, 4) + tx(180, 160, 'BrahMos, Nirbhay: low, all the way', 14, BL))], 178),
 cards('Which missile hits what?', [('🏔️', 'Agni', 'land to land, long range', 'Agni: land to land, long range.'), ('✈️', 'Akash', 'land to air', 'Akash: from land, at planes.'), ('🛡️', 'Nag', 'against tanks', 'Nag: against tanks.'), ('🛩️', 'Astra', 'air to air', 'Astra: from plane to plane.'), ('⚡', 'BrahMos', 'supersonic cruise, with Russia', 'BrahMos: a supersonic cruise missile, made with Russia.'), ('🌊', 'K series', 'from a submarine', 'K series: from a submarine.')]),
 bars('How fast?', [('Sound', 1, 'Mach 1', 'Mach 1 is the speed of sound.'), ('BrahMos', 2.8, 'about Mach 2.8', 'BrahMos flies at about 2.8 times that.'), ('Hypersonic', 5, 'above Mach 5', 'Hypersonic means above Mach 5.')]),
 quiz('Which is an anti-tank missile?', ['Agni', 'Akash', 'Nag', 'Astra'], 2, 'Nag means cobra.'),
 remember('Ballistic: thrown, cruise: flown', 'BrahMos = Brahmaputra + Moskva', 'Missile Man: A. P. J. Abdul Kalam', 'INS Vikrant: 2022'))

lesson(ST + 'biotechnology', 'Biotechnology',
 raw('CRISPR: scissors for genes', ['D N A is a long word that tells the body what to do. One letter may be wrong.', 'A guide finds the exact place.', 'Cas 9 cuts there, like scissors. Then the cell repairs it with the right letters.'],
  [(0, ''.join(R(20 + 32 * i, 60, 28, 34, c, 5) + tx(34 + 32 * i, 77, l, 16, WH) for i, (l, c) in enumerate(zip('ATGCXTGACG', [BL, OR, GR, PU, RD, OR, GR, BL, PU, GR])))), (1, arr(162, 26, 162, 54, INK, 3) + tx(162, 14, 'guide', 14, INK)), (2, em(162, 116, '✂️', 32) + tx(262, 118, 'cut and repair ✓', 14, GR))], 142),
 versus('GM or gene-edited?', ('🧬', 'GM crop'), ('✂️', 'Gene-edited'), [('a gene from another living thing', 'its own gene is changed', 'A G M crop gets a gene from another living thing. In gene editing, its own gene is changed.'), ('Bt cotton: gene from a soil bacterium', 'new rice varieties of 2025', 'B T cotton has a gene from a soil bacterium. India announced gene-edited rice in 2025.')]),
 cards('Where is it used?', [('💉', 'Red', 'medicine: insulin, vaccines', 'Red biotechnology: medicine.'), ('🌾', 'Green', 'farming: Bt cotton', 'Green: farming.'), ('🏭', 'White', 'industry: enzymes', 'White: industry.'), ('🌊', 'Blue', 'sea life', 'Blue: the sea.')]),
 quiz('Bt cotton protects itself from:', ['drought', 'bollworm', 'weeds', 'salt'], 1, 'The Bt protein kills the bollworm.'),
 remember('Bt = Bacillus thuringiensis', 'Bt cotton: 2002, India’s first GM crop', 'Dolly the sheep: 1996', 'GEAC clears GM crops'))

lesson(ST + 'information-and-digital-technology', 'Digital Technology',
 raw('Blockchain: a book hard to cheat', ['Many people keep the same account book.', 'Each page is locked to the page before it.', 'If one person changes his copy, the others say: this is wrong.'],
  [(0, ''.join(em(60 + 120 * i, 34, '📒', 36) for i in range(3))), (1, ''.join(R(20 + 116 * i, 76, 88, 40, BL, 8) + tx(64 + 116 * i, 96, f'Block {i + 1}', 14, WH) + (L(110 + 116 * i, 96, 134 + 116 * i, 96, OR, 5) if i < 2 else '') for i in range(3))), (2, em(60, 142, '🚫', 26) + tx(210, 142, 'one cheat ≠ the others', 15, RD))], 166),
 cards('Words you will meet', [('🤖', 'AI', 'learns from examples', 'A I learns from examples.'), ('☁️', 'Cloud', 'someone else’s computer', 'Cloud: you use a computer that is far away.'), ('🔌', 'IoT', 'things on the internet', 'Internet of Things: a fan or a meter on the internet.'), ('📶', '5G', 'fast, small delay', '5 G: fast, with a very small delay.'), ('⚛️', 'Quantum', 'qubit: 0 and 1 together', 'Quantum: a qubit can be 0 and 1 together.'), ('🎭', 'Deepfake', 'false video made by AI', 'Deepfake: a false video made by A I.')]),
 versus('Bit and qubit', ('💡', 'Bit'), ('🪙', 'Qubit'), [('0 or 1', '0 and 1 together', 'A bit is 0 or 1. A qubit can be both.'), ('a lamp: on or off', 'a spinning coin', 'A bit is like a lamp. A qubit is like a spinning coin.')]),
 quiz('Bitcoin works on:', ['5G', 'blockchain', 'IoT', 'GPS'], 1, 'Blockchain is its open account book.'),
 remember('Data Protection Act: 2023', 'e-rupee is made by the RBI', 'UPI, RuPay: NPCI', 'Li-Fi: internet by light'))

lesson(ST + 'health-technology-and-materials', 'Vaccines and Nano',
 raw('How a vaccine teaches', ['A vaccine shows the body a harmless picture of the germ.', 'The body learns, and makes soldiers called antibodies.', 'Later the real germ comes. The soldiers are ready.'],
  [(0, em(50, 50, '💉', 40) + tx(56, 94, 'picture of germ', 13, BL)), (1, arr(84, 50, 134, 50, INK, 3) + ''.join(em(164 + 26 * i, 50, '🛡️', 24) for i in range(3)) + tx(190, 94, 'antibodies', 13, GR)), (2, arr(322, 50, 252, 50, RD, 3) + em(338, 50, '🦠', 28) + tx(306, 94, 'real germ ✗', 13, RD))], 112),
 cards('Kinds of vaccine', [('😴', 'Dead germ', 'Covaxin', 'Dead germ: Covaxin.'), ('📜', 'mRNA', 'only a message', 'M R N A: only a message to the body.'), ('🚚', 'Vector', 'a safe virus carries it: Covishield', 'Vector: a safe virus carries the message. Covishield.'), ('🧩', 'Protein', 'one part of the germ', 'Protein: only one part of the germ.')]),
 raw('How small is nano?', ['One metre has 100 crore nanometres.', 'A hair is about 80,000 nanometres thick.', 'Nano means 1 to 100. At this size, things behave in new ways.'],
  [(0, tx(180, 24, '1 m = 100,00,00,000 nm', 17, INK)), (1, R(20, 50, 320, 26, BR, 6) + tx(180, 63, 'hair: 80,000 nm', 14, WH)), (2, R(20, 92, 4, 26, RD, 1) + tx(34, 105, 'nano: 1–100 nm', 14, RD, True, 'start'))], 136),
 quiz('Graphene is made of:', ['silicon', 'carbon', 'gold', 'iron'], 1, 'One sheet of carbon atoms, very light and very strong.'),
 remember('Antibiotics kill bacteria, not viruses', 'AMR: germs that medicines cannot kill', 'Graphene: one layer of carbon'))

# ------------------------------------------------ WORLD
lesson(IR + 'the-united-nations-system', 'The United Nations',
 hub('Six organs', 'UN 1945', [('🌐', 'General Assembly', 'General Assembly: every country has one vote.'), ('🛡️', 'Security Council', 'Security Council: 15 members, 5 with veto.'), ('🤝', 'Economic, Social Council', 'Economic and Social Council.'), ('⚖️', 'Court of Justice', 'International Court of Justice, at The Hague.'), ('🗂️', 'Secretariat', 'The Secretariat, led by the Secretary General.'), ('😴', 'Trusteeship Council', 'The Trusteeship Council, not at work since 1994.')]),
 raw('One “no” is enough', ['The Security Council has 15 members. Ten are chosen for two years.', 'Five are permanent: the U S A, U K, France, Russia and China.', 'If one of these five says no, the decision fails. This is the veto.'],
  [(0, ''.join(C(30 + 33.3 * i, 100, 13, mix(BL, .4)) for i in range(10)) + tx(180, 130, '10 members, 2 years', 14, BL)), (1, ''.join(C(60 + 60 * i, 28, 22, INK) + tx(60 + 60 * i, 28, c, 13, WH) for i, c in enumerate(['USA', 'UK', 'FRA', 'RUS', 'CHN']))), (2, tx(180, 68, '1 “no” = VETO', 18, RD))], 150),
 cards('Where do they sit?', [('🩺', 'WHO', 'Geneva', 'W H O: Geneva.'), ('👷', 'ILO', 'Geneva, 1919', 'I L O: Geneva, the oldest, 1919.'), ('🌾', 'FAO', 'Rome', 'F A O: Rome.'), ('🏛️', 'UNESCO', 'Paris', 'U N E S C O: Paris.'), ('⚛️', 'IAEA', 'Vienna', 'I A E A: Vienna.'), ('🧒', 'UNICEF', 'New York', 'U N I C E F: New York.')], cols=3),
 quiz('The International Court of Justice is at:', ['Geneva', 'New York', 'The Hague', 'Vienna'], 2, 'In the Netherlands, with 15 judges.'),
 remember('UN Day: 24 October 1945', '193 members', 'G4: India, Japan, Germany, Brazil'), also=[ES + 'international-economic-organisations'])

lesson(IR + 'regional-and-global-groupings', 'World Groups',
 cards('Match by members', [('🧱', 'BRICS', 'Brazil, Russia, India, China, South Africa + new', 'BRICS: Brazil, Russia, India, China, South Africa, and new members.'), ('🌊', 'Quad', 'India, USA, Japan, Australia', 'Quad: India, U S A, Japan, Australia.'), ('🏔️', 'SAARC', 'South Asia, 8', 'SAARC: 8 countries of South Asia.'), ('⛵', 'BIMSTEC', 'Bay of Bengal, 7', 'BIMSTEC: 7 countries around the Bay of Bengal.'), ('🏝️', 'ASEAN', 'South-East Asia', 'ASEAN: South-East Asia.'), ('🐼', 'SCO', 'China, Russia, India, Central Asia', 'S C O: China, Russia, India and Central Asia.')]),
 cards('Where is the office?', [('🏔️', 'SAARC', 'Kathmandu', 'SAARC: Kathmandu.'), ('⛵', 'BIMSTEC', 'Dhaka', 'BIMSTEC: Dhaka.'), ('🏝️', 'ASEAN', 'Jakarta', 'ASEAN: Jakarta.'), ('🐼', 'SCO', 'Beijing', 'S C O: Beijing.'), ('🌊', 'IORA', 'Mauritius', 'I O R A: Mauritius.'), ('🛡️', 'NATO', 'Brussels', 'NATO: Brussels.')], cols=3),
 quiz('Besides Afghanistan, which SAARC countries are NOT in BIMSTEC?', ['Nepal, Bhutan', 'Pakistan, Maldives', 'India, Sri Lanka', 'Bangladesh, Nepal'], 1, 'BIMSTEC has Thailand and Myanmar.'),
 remember('G20: 19 countries + EU + African Union', 'African Union joined at New Delhi, 2023', 'G20 has no permanent office'))

lesson(IR + 'india-and-its-neighbours', 'India’s Neighbours',
 raw('Who shares the longest border?', ['Bangladesh has the longest border with India: 4,096 kilometres.', 'Then China: 3,488.', 'Pakistan: 3,323. Nepal: 1,751. Myanmar: 1,643. Bhutan: 699.', 'The shortest is with Afghanistan: 106 kilometres.'],
  [(k, ''.join(R(110, 8 + 31 * i, 170 * v / 4096 + 3, 23, c, 5) + tx(102, 20 + 31 * i, a, 13, INK, True, 'end') + tx(120 + 170 * v / 4096, 20 + 31 * i, f'{v:,}', 13, c, True, 'start') for i, a, v, c in rows)) for k, rows in enumerate([[(0, 'Bangladesh', 4096, BL)], [(1, 'China', 3488, RD)], [(2, 'Pakistan', 3323, GR), (3, 'Nepal', 1751, OR), (4, 'Myanmar', 1643, PU), (5, 'Bhutan', 699, TE)], [(6, 'Afghanistan', 106, BR)]])], 226),
 cards('Lines on the map', [('✏️', 'Radcliffe', 'India and Pakistan, 1947', 'Radcliffe Line: India and Pakistan.'), ('🏔️', 'McMahon', 'India and China, east', 'McMahon Line: India and China in the east.'), ('⛰️', 'Durand', 'the Afghan border', 'Durand Line: the Afghan border.'), ('🌊', 'Palk Strait', 'India and Sri Lanka', 'Palk Strait: between India and Sri Lanka.')]),
 cards('Agreements to know', [('💧', 'Indus Treaty', '1960; India paused it in 2025', 'Indus Waters Treaty, 1960. India paused it in 2025.'), ('🕊️', 'Panchsheel', '1954, with China', 'Panchsheel, 1954, with China.'), ('🤝', 'Simla', '1972, with Pakistan', 'Simla Agreement, 1972, with Pakistan.'), ('🗺️', 'Land swap', '2015, with Bangladesh', 'Land Boundary Agreement, 2015, with Bangladesh.')]),
 quiz('Which State touches Nepal, Bhutan and Bangladesh?', ['Assam', 'Bihar', 'West Bengal', 'Tripura'], 2, 'West Bengal touches all three.'),
 remember('Longest: Bangladesh', 'Shortest: Afghanistan, 106 km', 'Siliguri Corridor = Chicken’s Neck'))

lesson(IR + 'reports-indices-and-places-in-the-news', 'Who Publishes Which Report?',
 cards('Match the report', [('😊', 'Happiness', 'UN SDSN', 'World Happiness Report: the U N network S D S N.'), ('👫', 'Gender Gap', 'World Economic Forum', 'Global Gender Gap: World Economic Forum.'), ('🎓', 'Human Development', 'UNDP', 'Human Development: U N D P.'), ('💼', 'Corruption', 'Transparency International', 'Corruption Perceptions: Transparency International.'), ('📰', 'Press Freedom', 'Reporters Without Borders', 'Press Freedom: Reporters Without Borders.'), ('💡', 'Innovation', 'WIPO', 'Global Innovation Index: W I P O.')]),
 cards('Four more', [('🌍', 'World Economic Outlook', 'IMF', 'World Economic Outlook: I M F.'), ('🏦', 'World Development Report', 'World Bank', 'World Development Report: World Bank.'), ('🏭', 'Emissions Gap', 'UNEP', 'Emissions Gap: U N E P.'), ('🇮🇳', 'SDG India Index', 'NITI Aayog', 'S D G India Index: NITI Aayog.')]),
 quiz('The Human Development Report is published by:', ['World Bank', 'UNDP', 'IMF', 'WEF'], 1, 'United Nations Development Programme.'),
 remember('HDI: health, education, income', 'World Economic Outlook = IMF', 'Ranks change: learn who publishes'))
