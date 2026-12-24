from kit import *
from short import K, T, Z

# ================================================ TAMIL NADU
S, E_ = 'tamil-nadu-history-culture/', 'tamil-nadu-geography-economy-administration/'
lesson(S + 'sangam-age-kingdoms-society-and-literature', 'The Sangam Age',
 K('Three crowned kings', '🏹|Chera|bow; Vanji, port Muziris\n🐅|Chola|tiger; Uraiyur, port Puhar\n🐟|Pandya|fish; Madurai, port Korkai'),
 K('Famous rulers', '🗿|Senguttuvan|Chera: temple for Kannagi\n🌊|Karikala|Chola: Kallanai on the Kaveri\n⚔️|Nedunjeliyan|Pandya: Talaiyalanganam'),
 K('Five lands (thinai)', '⛰️|Kurinji|hills: hunting\n🌳|Mullai|forest: herding\n🌾|Marutham|fields: farming\n🌊|Neithal|coast: fishing\n🏜️|Palai|dry land'),
 K('Books', '📖|Tholkappiyam|grammar\n💞|Agam|love\n⚔️|Puram|war, kings\n📚|Ettuthogai, Pathupattu|eight and ten collections'),
 quiz('The Kallanai (Grand Anicut) was built by:', ['Senguttuvan', 'Karikala', 'Nedunjeliyan', 'Pari'], 1, 'A Chola king, on the Kaveri.'),
 remember('Bow, tiger, fish', 'Korkai: pearls. Muziris: pepper', 'Kurinji, mullai, marutham, neithal, palai', 'Agam: love. Puram: war'))
lesson(S + 'thirukkural-and-tiruvalluvar', 'Thirukkural',
 raw('1,330 couplets', ['The book has three parts: virtue, wealth and love.', 'They have 38, 70 and 25 chapters. That is 133.', 'Each chapter has ten couplets. So 1,330.'], [(0, ''.join(tx(70 + 110 * i, 24, a, 15, c) for i, (a, c) in enumerate((('virtue', BL), ('wealth', OR), ('love', PK))))), (1, ''.join(R(20 + 110 * i, 118 - h, 100, h, c, 6) + tx(70 + 110 * i, 118 - h / 2, v, 18, WH) for i, (h, v, c) in enumerate(((44, 38, BL), (76, 70, OR), (32, 25, PK))))), (2, tx(180, 148, '133 × 10 = 1,330', 20, INK))], 170),
 K('In Tamil', '1️⃣|Arathuppal|virtue\n2️⃣|Porutpal|wealth\n3️⃣|Kamathuppal|love'),
 K('Who took it to the world?', '🇬🇧|G. U. Pope|English\n📜|Veeramamunivar|Latin\n✍️|Parimelazhagar|best known commentary'),
 K('The statue', '🗿|133 feet|one foot for each chapter\n🌊|Kanyakumari|\n📅|1 January 2000|opened'),
 quiz('How many chapters are in Thirukkural?', ['108', '133', '1330', '38'], 1, 'Each has ten couplets.'),
 remember('133 chapters, 1,330 couplets', '38 + 70 + 25', 'English: G. U. Pope', 'Statue: 133 feet'))
lesson(S + 'bhakti-movement-and-religious-literature-in-tamil-nadu', 'Bhakti in Tamil Nadu',
 versus('Two groups of saints', ('🔱', 'Nayanmars'), ('🪈', 'Alvars'), [('63: Shiva', '12: Vishnu', 'There were 63 Nayanmars, for Shiva, and 12 Alvars, for Vishnu.'), ('Thevaram, Thiruvasagam', 'Divya Prabandham: 4,000', 'One group has Thevaram and Thiruvasagam. The other has the four thousand verses.'), ('Karaikkal Ammaiyar', 'Andal', 'Each has a great woman: Karaikkal Ammaiyar, and Andal.')]),
 K('Names', '1️⃣|Appar|Thevaram\n2️⃣|Sambandar|Thevaram\n3️⃣|Sundarar|Thevaram\n4️⃣|Manikkavasagar|Thiruvasagam\n🌸|Andal|Thiruppavai\n📿|Nammalvar|Thiruvaimozhi'),
 K('Others', '🕉️|Ramanuja|Srirangam; Vishishtadvaita\n🎨|Sittannavasal|Jain paintings\n✝️|Thembavani|Veeramamunivar'),
 quiz('The only woman among the Alvars:', ['Karaikkal Ammaiyar', 'Andal', 'Avvaiyar', 'Kannagi'], 1, 'She wrote Thiruppavai.'),
 remember('Nayanmars 63, Alvars 12', 'Thevaram: Appar, Sambandar, Sundarar', 'Andal: Thiruppavai', 'Panniru Thirumurai: 12 books'))
lesson(S + 'tamil-nadu-in-the-freedom-struggle', 'Tamil Nadu and Freedom',
 T('Early fighters', '1750s|Puli Thevar|Nerkattumseval\n1780|Velu Nachiyar|queen of Sivaganga wins back\n1799|Kattabomman hanged|Kayathar\n1801|Marudhu brothers|\n1806|Vellore Mutiny|10 July'),
 T('Later', '1906|Swadeshi ships|V. O. Chidambaram, Tuticorin\n1911|Vanchinathan|shoots Ashe at Maniyachi\n1930|Vedaranyam salt march|Rajaji\n1932|Tiruppur Kumaran|dies holding the flag'),
 K('Voices', '🎶|Subramania Bharathi|songs of freedom\n🗣️|Subramania Siva|\n🌱|K. Kamaraj|\n👩|Rukmini Lakshmipathi|Vedaranyam'),
 quiz('Who led the salt march to Vedaranyam?', ['Kamaraj', 'Rajaji', 'Bharathi', 'V. O. C.'], 1, 'From Tiruchirappalli, in April 1930.'),
 remember('Vellore: 10 July 1806', 'Kappalottiya Tamilan: V. O. C.', 'Vedaranyam 1930: Rajaji', 'Kodi Katha Kumaran 1932'))
lesson(S + 'social-reform-justice-party-self-respect-and-dravidian-movements', 'Social Reform in Tamil Nadu',
 T('Movements', '1916|Justice Party|Natesan, Theagaraya Chetty, T. M. Nair\n1920|It wins the election|\n1925|Self-Respect Movement|Periyar\n1944|Dravidar Kazhagam|Periyar\n1949|DMK|C. N. Annadurai'),
 K('What the Justice Party did', '📋|Communal orders|1921, 1922: jobs for all groups\n🗳️|Women’s vote|1921\n🛕|HR&CE law|temple money'),
 K('Self-respect', '💍|Marriage without a priest|\n👩|Rights to women|\n🚫|No caste names|\n📰|Kudi Arasu|the paper'),
 K('Women reformers', '🩺|Muthulakshmi Reddy|ended the devadasi system\n🏠|Moovalur Ramamirtham|\n📚|Sister Subbalakshmi|school for widows'),
 quiz('Self-Respect Movement was started in 1925 by:', ['Annadurai', 'Periyar', 'Natesan', 'Rajaji'], 1, 'E. V. Ramasamy.'),
 remember('Justice Party 1916', 'Self-Respect 1925', 'DK 1944, DMK 1949', 'Muthulakshmi Reddy: devadasi'))
lesson(S + 'tamil-literature-scholars-and-cultural-heritage', 'Tamil Writers and Heritage',
 K('Poets', '🔥|Bharathi|Kuyil Pattu, Panchali Sabatham\n💥|Bharathidasan|Pandiyan Parisu\n🕊️|Namakkal Kavignar|Gandhian poet\n🎵|Kannadasan|'),
 K('Scholars', '👴|U. V. Swaminatha Iyer|Tamil Thatha: saved Sangam books\n✝️|Veeramamunivar|first dictionary\n🌿|Maraimalai Adigal|pure Tamil'),
 Z('World Heritage in Tamil Nadu', 'Tamil Nadu', ['Mamallapuram: Pallava temples by the sea.', 'Thanjavur, Gangaikonda Cholapuram and Darasuram: great Chola temples.', 'The Nilgiri mountain railway.'], 'Mamallapuram|80.19|12.62|0|l\nThanjavur|79.13|10.78|1|l\nDarasuram|79.36|10.95|1\nGangaikonda|79.45|11.2|1\nNilgiri rail|76.8|11.35|2'),
 quiz('Who is called “Tamil Thatha”?', ['Bharathi', 'U. V. Swaminatha Iyer', 'Kannadasan', 'Thiru. Vi. Ka.'], 1, 'He found and printed the old Sangam books.'),
 remember('Bharathi: Ettayapuram', 'Bharathidasan: Puratchi Kavignar', 'Tamil Thatha: U. V. S.', 'Great Living Chola Temples: three'))
lesson(E_ + 'tamil-nadu-economy', 'Economy of Tamil Nadu',
 Z('City and work', 'Tamil Nadu', ['Chennai and Sriperumbudur: cars and phones.', 'Tiruppur: knitwear. Coimbatore: pumps and mills. Erode: turmeric.', 'Ambur and Vaniyambadi: leather. Sivakasi: matches and crackers.', 'Thoothukudi: salt and port. Neyveli: lignite.'], 'Chennai|80.27|13.08|0|l\nTiruppur|77.34|11.11|1|b\nCoimbatore|76.96|11.02|1|l\nErode|77.72|11.34|1\nAmbur|78.72|12.79|2|l\nSivakasi|77.8|9.45|2|l\nThoothukudi|78.13|8.76|3\nNeyveli|79.48|11.6|3'),
 K('Facts', '🥈|Second largest state economy|\n🏙️|Very urban|48% in 2011\n🌾|Rice|Kaveri delta\n⚡|Wind power|Muppandal\n☢️|Kudankulam|nuclear'),
 K('Rice seasons', '1️⃣|Kuruvai|June\n2️⃣|Samba|August\n3️⃣|Thaladi|after kuruvai'),
 quiz('Which city is known for knitwear?', ['Erode', 'Tiruppur', 'Karur', 'Salem'], 1, 'It exports to the whole world.'),
 remember('Tiruppur: knitwear', 'Erode: turmeric', 'Sivakasi: matches', 'Neyveli: lignite'))
lesson(E_ + 'welfare-schemes-of-tamil-nadu', 'Welfare Schemes of Tamil Nadu',
 T('Food for school children', '1920s|Madras Corporation|first school meal\n1956|K. Kamaraj|across the state\n1982|M. G. Ramachandran|nutritious noon meal\n1989|Eggs added|\n2022|Breakfast scheme|15 September'),
 K('For women', '👭|Pudhumai Penn|money for college girls\n💰|Magalir Urimai|monthly support, from 2023\n🚌|Vidiyal Payanam|free bus\n🍼|Muthulakshmi Reddy scheme|mother and child'),
 K('For health and learning', '🏥|CM health insurance|2009\n💊|Makkalai Thedi Maruthuvam|medicine at home\n📚|Illam Thedi Kalvi|learning at home\n🔢|Ennum Ezhuthum|read and count'),
 quiz('Who took the mid-day meal across the state in 1956?', ['Annadurai', 'Kamaraj', 'MGR', 'Rajaji'], 1, 'MGR made it bigger in 1982.'),
 remember('Kamaraj 1956, MGR 1982', 'Breakfast: 15 September 2022', 'Names change with governments: check', 'Makkalai Thedi: care at home'))
lesson(E_ + 'social-justice-and-reservation-in-tamil-nadu', 'Reservation in Tamil Nadu',
 bars('69% in five parts', [('Backward Classes', 26.5, '26.5%', 'Backward Classes: 26.5.'), ('BC Muslims', 3.5, '3.5%', 'B C Muslims: 3.5.'), ('MBC and DNC', 20, '20%', 'M B C and D N C: 20.'), ('Scheduled Castes', 18, '18%', 'Scheduled Castes: 18.'), ('Scheduled Tribes', 1, '1%', 'Scheduled Tribes: 1.')]),
 T('How it grew', '1921|First communal order|Justice Party\n1951|Champakam case|Article 15(4) added\n1993|Act for 69%|\n1994|76th Amendment|Ninth Schedule'),
 K('Firsts', '👮‍♀️|All-women police stations|1992\n⚧️|Transgender Welfare Board|2008\n👩|50% for women|local bodies'),
 quiz('The 69% law of Tamil Nadu was put in which Schedule?', ['Seventh', 'Eighth', 'Ninth', 'Tenth'], 2, 'By the 76th Amendment, 1994.'),
 remember('26.5 + 3.5 + 20 + 18 + 1 = 69', 'Champakam → Article 15(4)', 'Ninth Schedule, 1994', 'Transgender Day: 15 April'))
lesson(E_ + 'administration-and-local-government-in-tamil-nadu', 'How Tamil Nadu Is Run',
 bars('Seats', [('Assembly', 234, '234', 'Assembly: 234.'), ('Lok Sabha', 39, '39', 'Lok Sabha: 39.'), ('Rajya Sabha', 18, '18', 'Rajya Sabha: 18.')]),
 flow('From state to village', [('🏛️', 'District', 'Collector', 'A district has a Collector.'), ('🗂️', 'Revenue division', 'RDO or Sub-Collector', 'Then the revenue division.'), ('📋', 'Taluk', 'Tahsildar', 'Then the taluk, with a Tahsildar.'), ('🏘️', 'Village', 'VAO', 'Then the village, with a V A O.')]),
 K('Local bodies', '🏡|Village panchayat|\n🧩|Panchayat union|\n🏛️|District panchayat|\n📜|Act of 1994|'),
 K('Facts', '🏛️|Council|abolished 1986\n⚖️|High Court|Chennai, bench at Madurai\n🏷️|New name, 1969|Madras State → Tamil Nadu'),
 quiz('The head of a taluk is the:', ['Collector', 'Tahsildar', 'VAO', 'RDO'], 1, 'VAO looks after a village.'),
 remember('234 – 39 – 18', 'Collector → RDO → Tahsildar → VAO', 'One house since 1986', 'Panchayats Act 1994'))
lesson(E_ + 'e-governance-and-public-services-in-tamil-nadu', 'e-Governance in Tamil Nadu',
 K('Services', '🖥️|e-Sevai|certificates\n🗺️|Tamil Nilam|land records\n🏠|Patta, chitta|see on the net\n📞|1100|CM helpline\n🚑|108|ambulance'),
 K('Who runs it?', '🏢|TNeGA|e-Governance Agency\n🔌|ELCOT|electronics corporation\n🪪|Makkal ID|one ID for a person'),
 flow('How to get a certificate', [('📝', 'Apply', 'e-Sevai centre or website', 'Apply at an e Sevai centre, or on the website.'), ('🔍', 'Check', 'VAO, then Tahsildar', 'The V A O and the Tahsildar check it.'), ('📄', 'Download', 'with digital sign', 'Download it, with a digital sign.')]),
 quiz('e-Sevai centres in Tamil Nadu give:', ['loans', 'certificates and services', 'only ration', 'jobs'], 1, 'Income, community and other certificates.'),
 remember('e-Sevai: certificates', 'Tamil Nilam: land', 'TNeGA runs it', 'e-governance: SMART — simple, moral, accountable, responsive, transparent'))

# ================================================ ODISHA
S = 'odisha-gk-notes/'
lesson(S + 'history-of-odisha', 'History of Odisha',
 Z('Old places', 'Odisha', ['Dhauli and Jaugada: words of Ashoka after the Kalinga war.', 'Udayagiri: words of King Kharavela.', 'Puri: Jagannath. Konark: the Sun.', 'Khurda: the Paika revolt. Sambalpur: Surendra Sai.'], 'Dhauli|85.84|20.19|0|l\nJaugada|84.83|19.52|0|l\nUdayagiri|85.79|20.4|1|l\nPuri|85.83|19.81|2|l\nKonark|86.09|19.89|2\nSambalpur|83.97|21.47|3'),
 T('Dates', '261 BCE|Kalinga War|Ashoka\n1st c. BCE|Kharavela|Hathigumpha\n12th c.|Jagannath Temple|Chodaganga Deva\n13th c.|Konark|Narasimhadeva I\n1803|British come|from the Marathas\n1817|Paika Rebellion|Buxi Jagabandhu\n1866|Great famine|'),
 quiz('The Paika Rebellion (1817) was led by:', ['Surendra Sai', 'Buxi Jagabandhu', 'Laxman Nayak', 'Kharavela'], 1, 'At Khurda.'),
 remember('Kharavela: Hathigumpha', 'Konark: Narasimhadeva I', 'Paika 1817', 'Surendra Sai: Sambalpur'))
lesson(S + 'making-of-modern-odisha', 'Making of Modern Odisha',
 K('Builders', '🎓|Madhusudan Das|Utkal Gourab; Utkal Sammilani 1903\n📰|Gopabandhu Das|Utkalamani; The Samaja 1919\n📖|Fakir Mohan Senapati|Chha Mana Atha Guntha\n🏹|Laxman Nayak|hanged 1943\n🤝|Harekrushna Mahatab|joined the princely states'),
 T('Steps', '1903|Utkal Sammilani|\n1936|New province|1 April: Utkal Divas\n1948|Bhubaneswar: new capital|before it, Cuttack\n1948–49|Princely states join|\n2011|Orissa → Odisha|'),
 quiz('Utkal Divas is on:', ['1 November', '1 April', '15 August', '26 January'], 1, 'The province was formed on 1 April 1936.'),
 remember('Utkal Gourab: Madhusudan Das', 'Utkalamani: Gopabandhu Das', '1 April 1936', 'First province by language'))
lesson(S + 'economy-of-odisha', 'Economy of Odisha',
 Z('Mines, mills, ports', 'Odisha', ['Keonjhar: iron. Sukinda: chromite. Talcher: coal. Koraput: bauxite.', 'Rourkela: steel. Angul: aluminium.', 'Paradip: port. Chandipur: missile tests.'], 'Keonjhar|85.58|21.63|0|l\nSukinda|85.9|21.0|0\nTalcher|85.23|20.95|0|t\nKoraput|82.71|18.81|0\nRourkela|84.85|22.26|1|l\nAngul|85.1|20.84|1|l\nParadip|86.67|20.27|2|l\nChandipur|87.02|21.45|2|b'),
 K('Remember', '🏭|Rourkela|German help\n⚪|NALCO|aluminium\n🚀|Abdul Kalam Island|missile tests\n🍚|Rice|main crop'),
 quiz('Sukinda valley is known for:', ['coal', 'chromite', 'gold', 'mica'], 1, 'Most of India’s chromite is here.'),
 remember('Sukinda: chromite', 'Rourkela: steel, German help', 'Paradip: major port', 'NALCO: Angul, Damanjodi'))
lesson(S + 'art-culture-and-tribes-of-odisha', 'Culture of Odisha',
 K('Dance', '💃|Odissi|classical\n🤸|Gotipua|boys\n⚔️|Chhau|Mayurbhanj: no mask'),
 K('Craft and place', '🖼️|Pattachitra|Raghurajpur\n🪡|Appliqué|Pipili\n🥈|Silver filigree|Cuttack\n🧵|Ikat|Sambalpur'),
 K('Festivals', '🛕|Rath Yatra|Puri\n🌧️|Raja Parba|\n🌾|Nuakhai|west: new rice\n⛵|Baliyatra|Cuttack: old sea trade'),
 K('Tribes', '🏔️|Kondh|largest\n🎨|Saora|wall painting\n🏞️|Dongria Kondh|Niyamgiri\n🌿|Bonda, Juang, Santhal|'),
 quiz('Pipili is known for:', ['silver', 'appliqué work', 'toys', 'ikat'], 1, 'Coloured cloth pieces are sewn on cloth.'),
 remember('Raghurajpur: Pattachitra', 'Cuttack: tarakasi', 'Kondh: largest tribe', 'Classical language 2014'))

# ================================================ PUNJAB
S = 'punjab-gk-notes/'
lesson(S + 'punjab-at-a-glance', 'Punjab at a Glance',
 raw('Panj + ab', ['Panj means five. Ab means water.', 'The five rivers are the Jhelum, Chenab, Ravi, Beas and Sutlej. Today Indian Punjab has the last three.'], [(0, tx(100, 26, 'panj = 5', 18, OR) + tx(260, 26, 'ab = water', 18, BL)), (1, ''.join(P(f'M{44 + 68 * i} 50Q{58 + 68 * i} 90 {44 + 68 * i} 130', BL if i > 1 else mix(MU, .4), 7) + tx(44 + 68 * i, 148, a, 12.5, INK) for i, a in enumerate(('Jhelum', 'Chenab', 'Ravi', 'Beas', 'Sutlej'))))], 166),
 bars('Seats', [('Assembly', 117, '117', 'Assembly: 117.'), ('Lok Sabha', 13, '13', 'Lok Sabha: 13.'), ('Rajya Sabha', 7, '7', 'Rajya Sabha: 7.')]),
 K('Symbols', '🦌|Blackbuck|animal\n🦅|Baaz|northern goshawk\n🌳|Tahli|sheesham\n🐬|Indus river dolphin|aquatic animal'),
 quiz('The state bird of Punjab is:', ['peacock', 'baaz', 'parrot', 'crane'], 1, 'The northern goshawk.'),
 remember('1 November 1966', 'Capital Chandigarh: Le Corbusier', '117 – 13 – 7', 'Highest SC share: 32%'))
lesson(S + 'sikh-gurus-and-the-khalsa', 'The Ten Sikh Gurus',
 T('First five', '1|Guru Nanak Dev|1469, Talwandi\n2|Guru Angad Dev|Gurmukhi\n3|Guru Amar Das|langar, 22 manjis\n4|Guru Ram Das|founded Amritsar\n5|Guru Arjan Dev|Adi Granth 1604; martyr 1606'),
 T('Next five', '6|Guru Hargobind|Akal Takht; miri, piri\n7|Guru Har Rai|\n8|Guru Har Krishan|\n9|Guru Tegh Bahadur|martyr, Delhi 1675\n10|Guru Gobind Singh|Khalsa 1699'),
 K('Five Ks', '💇|Kesh|uncut hair\n🪮|Kangha|comb\n⭕|Kara|steel band\n🗡️|Kirpan|sword\n🩳|Kachera|short breeches'),
 quiz('Who compiled the Adi Granth in 1604?', ['Guru Nanak', 'Guru Ram Das', 'Guru Arjan Dev', 'Guru Gobind Singh'], 2, 'He was the fifth Guru.'),
 remember('Amritsar: Guru Ram Das', 'Adi Granth: Guru Arjan', 'Akal Takht: Guru Hargobind', 'Khalsa: Anandpur, Baisakhi 1699'))
lesson(S + 'from-banda-bahadur-to-ranjit-singh', 'Banda Bahadur to Ranjit Singh',
 T('Story', '1710|Chappar Chiri|Banda takes Sirhind\n1716|Banda killed|Delhi\n18th c.|Twelve misls|\n1799|Ranjit Singh takes Lahore|\n1801|Maharaja|\n1809|Treaty of Amritsar|Sutlej is the line\n1839|He dies|\n1849|Punjab annexed|Dalhousie'),
 K('Ranjit Singh', '🦁|Sher-e-Punjab|\n🏠|Sukerchakia misl|\n🛕|Gold on Harmandir Sahib|\n💎|Kohinoor|was with him\n⚔️|Hari Singh Nalwa|great general'),
 quiz('By the Treaty of Amritsar (1809) the limit of Ranjit Singh’s kingdom was the:', ['Beas', 'Ravi', 'Sutlej', 'Indus'], 2, 'He could not cross to the south.'),
 remember('Chappar Chiri 1710', 'Lahore 1799, Maharaja 1801', 'Sutlej: 1809', 'Annexed 1849'))
lesson(S + 'punjab-in-the-freedom-movement', 'Punjab and Freedom',
 T('Steps', '1872|Kukas killed|Malerkotla; Ram Singh\n1907|Pagri Sambhal Jatta|Ajit Singh\n1913|Ghadar Party|Sohan Singh Bhakna\n1919|Jallianwala Bagh|13 April\n1920–25|Gurdwara reform|\n1931|Bhagat Singh hanged|23 March\n1940|Udham Singh|shoots O’Dwyer, London'),
 raw('Jallianwala Bagh', ['On Baisakhi day people met in a garden with walls on all sides.', 'There was one narrow way. General Dyer stood there, and gave the order to fire. Hundreds died.'], [(0, R(80, 20, 200, 120, mix(GR, .7), 4, INK, 5) + ''.join(em(110 + 28 * (i % 6), 50 + 30 * (i // 6), '🧑', 18) for i in range(18))), (1, R(76, 66, 10, 30, WH, 0) + arr(20, 81, 74, 81, RD, 5) + tx(42, 60, 'one way', 13, RD) + tx(180, 162, '13 April 1919, Amritsar', 14, INK))], 178),
 quiz('First president of the Ghadar Party:', ['Lala Har Dayal', 'Sohan Singh Bhakna', 'Ajit Singh', 'Kartar Singh Sarabha'], 1, 'Har Dayal was the general secretary.'),
 remember('Kuka: Malerkotla 1872', 'Ghadar 1913', 'Jallianwala 13 April 1919', '23 March 1931'))
lesson(S + 'geography-and-economy-of-punjab', 'Land and Work of Punjab',
 Z('Three regions', 'Punjab', ['Majha: between Ravi and Beas. Amritsar.', 'Doaba: between Beas and Sutlej. Jalandhar makes sports goods.', 'Malwa: south of the Sutlej. Ludhiana makes cycles and hosiery.', 'Harike: here the Beas meets the Sutlej.'], 'Amritsar|74.88|31.62|0\nJalandhar|75.58|31.33|1\nLudhiana|75.86|30.9|2\nMandi Gobindgarh|76.3|30.66|2|b\nHarike|74.95|31.15|3|l'),
 K('Farm', '🌾|Wheat, rice|Green Revolution\n💧|Water going down|too many tube wells\n🔥|Straw burning|smoke in winter'),
 K('Work', '🚲|Ludhiana|cycles, hosiery\n🏏|Jalandhar|sports goods\n⚙️|Mandi Gobindgarh|steel\n🏺|Ropar|Harappan site'),
 quiz('The land between the Beas and the Sutlej is:', ['Majha', 'Doaba', 'Malwa', 'Puadh'], 1, 'Do ab means two waters.'),
 remember('Majha, Doaba, Malwa', 'Harike: Beas + Sutlej', 'Ludhiana: cycles', 'Ranjit Sagar: Ravi'))
lesson(S + 'culture-of-punjab', 'Culture of Punjab',
 K('Life', '💃|Bhangra, Giddha|men, women\n🧵|Phulkari|embroidery\n🍶|Thatheras|Jandiala Guru: UNESCO 2014'),
 K('Fairs', '⚔️|Hola Mohalla|Anandpur Sahib\n🙏|Maghi Mela|Muktsar\n🌾|Baisakhi|harvest, Khalsa'),
 K('Poets', '💔|Waris Shah|Heer\n🕊️|Bulleh Shah|Sufi\n📿|Baba Farid|Sufi\n🖋️|Amrita Pritam|Jnanpith'),
 quiz('“Heer” was written by:', ['Bulleh Shah', 'Waris Shah', 'Baba Farid', 'Shiv Kumar'], 1, 'The love story of Heer and Ranjha.'),
 remember('Phulkari: flower work', 'Hola Mohalla: Anandpur', 'Heer: Waris Shah', 'Thatheras: UNESCO'))

# ================================================ HIMACHAL
S = 'himachal-gk-notes/'
lesson(S + 'himachal-pradesh-at-a-glance', 'Himachal at a Glance',
 T('How it was made', '1948|Himachal Day|15 April: about 30 hill states\n1966|Kangra, Kullu, Shimla|from Punjab\n1971|18th state|25 January'),
 K('Symbols', '🐆|Snow leopard|animal\n🐦|Jujurana|western tragopan\n🌲|Deodar|tree\n🌸|Pink rhododendron|flower'),
 K('Facts', '🏙️|Shimla|capital; Dharamshala second\n📏|Lahaul and Spiti|largest\n👥|Kangra|most people\n👤|Y. S. Parmar|first Chief Minister\n🏘️|90%|in villages, 2011'),
 bars('Seats', [('Assembly', 68, '68', 'Assembly: 68.'), ('Lok Sabha', 4, '4', 'Lok Sabha: 4.'), ('Rajya Sabha', 3, '3', 'Rajya Sabha: 3.')]),
 quiz('Himachal became a full state on:', ['15 April 1948', '1 November 1966', '25 January 1971', '26 January 1950'], 2, 'It was the 18th state.'),
 remember('15 April: Himachal Day', '25 January 1971', '12 districts', 'Parmar: maker of Himachal'))
lesson(S + 'history-of-himachal-pradesh', 'History of Himachal',
 K('Old names', '🏔️|Trigarta|Kangra\n🍎|Kuluta|Kullu\n🌳|Audumbara|\n🪙|Kuninda|'),
 T('Dates', '10th c.|Chamba|Sahil Varman\n1009|Kangra fort looted|Mahmud of Ghazni\n1620|Jahangir takes it|\n1775–1823|Sansar Chand|Kangra painting\n1805–15|Gorkhas|Amar Singh Thapa\n1864|Shimla|summer capital'),
 quiz('Trigarta was the old name of:', ['Kullu', 'Kangra', 'Chamba', 'Mandi'], 1, 'The land of three rivers.'),
 remember('Kangra: Trigarta', 'Chamba: Sahil Varman', 'Sansar Chand: art', 'Gorkhas till 1815'))
lesson(S + 'freedom-movement-in-the-hills', 'Freedom Movement in Himachal',
 T('Steps', '1939|Dhami firing|16 July\n1942|Pajhota movement|Sirmaur\n1945|Simla Conference|Wavell\n1948|Suket Satyagraha|to join India'),
 K('Remember', '🖤|Baba Kanshi Ram|Pahari Gandhi: wore black till freedom\n🏔️|Praja Mandals|people’s rule in hill states\n📜|1972|Simla Agreement: a later event'),
 quiz('“Pahari Gandhi” was:', ['Y. S. Parmar', 'Baba Kanshi Ram', 'Padam Dev', 'Satyanand Stokes'], 1, 'He wrote poems in Pahari.'),
 remember('Dhami 1939', 'Pajhota 1942: Sirmaur', 'Suket 1948', 'Conference 1945, Agreement 1972'))
lesson(S + 'rivers-lakes-and-passes-of-himachal-pradesh', 'Rivers and Lakes of Himachal',
 Z('Look at the map', 'Himachal Pradesh', ['At Tandi the Chandra and the Bhaga join to make the Chenab.', 'The Beas rises near Rohtang. The Ravi flows by Chamba.', 'The Satluj enters at Shipki La.', 'Renuka is the largest natural lake. Bhakra has Gobind Sagar.'], 'Tandi|76.97|32.55|0|t\nRohtang|77.25|32.37|1\nChamba|76.13|32.55|1\nShipki La|78.75|31.82|2|l\nRenuka|77.45|30.61|3\nBhakra|76.43|31.41|3|l'),
 K('Dam and river', '🌊|Bhakra|Satluj\n🌊|Pong|Beas\n🌊|Chamera|Ravi\n⚡|Nathpa Jhakri|Satluj'),
 K('Passes and tunnel', '⛰️|Rohtang|Kullu – Lahaul\n⛰️|Baralacha|to Leh\n⛰️|Kunzum|to Spiti\n🚇|Atal Tunnel|2020'),
 quiz('The Chandra and the Bhaga meet at:', ['Manali', 'Tandi', 'Kaza', 'Rampur'], 1, 'They become the Chenab.'),
 remember('Chandra + Bhaga = Chenab', 'Bhakra: Satluj. Pong: Beas', 'Renuka: largest lake', 'Reo Purgyil: highest peak'))
lesson(S + 'economy-and-environment-of-himachal-pradesh', 'Economy of Himachal',
 K('Place and product', '🍎|Kotgarh|apples: Satyanand Stokes\n🍄|Solan|mushroom city\n🍵|Kangra|tea\n💊|Baddi|medicines\n🥔|Shimla|potato research'),
 K('Nature', '🏞️|Great Himalayan Park|UNESCO 2014\n❄️|Pin Valley|snow leopard\n💧|Ramsar|Pong, Renuka, Chandratal'),
 quiz('Who brought commercial apples to Himachal?', ['Parmar', 'Satyanand Stokes', 'Lord Dane', 'Kanshi Ram'], 1, 'An American who made his home at Kotgarh.'),
 remember('Solan: mushroom', 'Baddi: medicine', 'Nathpa Jhakri 1,500 MW', 'Three Ramsar sites'))
lesson(S + 'fairs-temples-and-art-of-himachal-pradesh', 'Culture of Himachal',
 K('Fairs', '🌽|Minjar|Chamba\n🐑|Lavi|Rampur: wool trade\n🔱|Shivratri|Mandi\n🎪|Dussehra|Kullu\n💧|Renuka|Sirmaur'),
 K('Temples', '🛕|Hadimba|Manali: wood\n🪨|Masrur|rock-cut\n🔥|Jwalamukhi|flame\n☸️|Tabo, Key|monasteries'),
 K('Art', '🖼️|Kangra painting|\n🧣|Chamba rumal|\n🧶|Kullu, Kinnauri|shawls\n💃|Nati|dance\n🚂|Kalka–Shimla|UNESCO 2008'),
 quiz('Minjar fair is held at:', ['Mandi', 'Chamba', 'Kullu', 'Rampur'], 1, 'Minjar means the flower of maize.'),
 remember('Minjar Chamba, Lavi Rampur', 'Tabo: 996 CE', 'Rumal: Chamba', 'Nati: dance'))

# ================================================ JHARKHAND
S = 'jharkhand-gk-notes/'
lesson(S + 'jharkhand-at-a-glance', 'Jharkhand at a Glance',
 K('Born 15 November 2000', '🏹|Birsa’s birthday|\n🏙️|Ranchi|capital; Dumka second\n🔢|28th state|\n🗺️|24 districts|'),
 bars('Seats', [('Assembly', 81, '81', 'Assembly: 81.'), ('Lok Sabha', 14, '14', 'Lok Sabha: 14.'), ('Rajya Sabha', 6, '6', 'Rajya Sabha: 6.')]),
 K('Symbols', '🐘|Elephant|animal\n🐦|Koel|bird\n🌳|Sal|tree\n🌺|Palash|flower'),
 quiz('Jharkhand was formed on the birthday of:', ['Sidhu', 'Birsa Munda', 'Jaipal Singh', 'Tilka Manjhi'], 1, '15 November, now Janjatiya Gaurav Divas.'),
 remember('15 November 2000', '81 – 14 – 6', 'Elephant, koel, sal, palash', 'ST about 26%'))
lesson(S + 'early-history-of-jharkhand', 'Early History of Jharkhand',
 K('Old kings', '🐍|Nagvanshi|Chotanagpur: Phani Mukut Rai\n🏰|Chero|Palamu: Medini Rai\n🦁|Singh|Singhbhum'),
 T('Dates', '1616|Durjan Sal caught|Jahangir’s time\n1765|Diwani|the Company gets Bihar\n1767|British enter Singhbhum|\n1770s|British in Palamu|'),
 quiz('Medini Rai was a king of the:', ['Nagvanshis', 'Cheros', 'Singhs', 'Mundas'], 1, 'He ruled Palamu.'),
 remember('Nagvanshi: Phani Mukut Rai', 'Chero: Palamu', 'Durjan Sal: diamond king', 'British from 1767'))
lesson(S + 'tribal-revolts', 'Tribal Revolts of Jharkhand',
 T('In order', '1784|Tilka Manjhi|\n1831|Kol|Budhu Bhagat\n1832|Bhumij|Ganga Narayan\n1855|Santhal Hul|Sidhu, Kanhu\n1857|Nilambar, Pitambar|Palamu\n1899|Ulgulan|Birsa Munda\n1914|Tana Bhagat|Jatra Bhagat'),
 K('Birsa Munda', '🏠|Ulihatu|born\n🔥|Ulgulan|the great tumult\n🙏|Dharti Aba|father of the earth\n⛓️|June 1900|died in Ranchi jail'),
 raw('Why did they rise?', ['Outsiders, the dikus, came: the money lender, the landlord and the tax man.', 'They took land and forest. So the bow was lifted.'], [(0, ''.join(em(60 + 50 * i, 50, e, 34) for i, e in enumerate('💰🏰📜')) + tx(110, 92, 'dikus', 15, RD)), (1, arr(200, 50, 240, 50, INK, 3) + em(290, 50, '🏹', 46) + tx(290, 96, 'Ulgulan', 15, GR))], 114),
 quiz('Hul Diwas (30 June) recalls the:', ['Kol revolt', 'Santhal revolt', 'Birsa movement', 'Tana Bhagats'], 1, 'They met at Bhognadih in 1855.'),
 remember('Tilka 1784 → Kol 1831 → Hul 1855 → Birsa 1899', 'Bhognadih: 30 June 1855', 'Birsa: Ulihatu', 'Tana Bhagat: Jatra Bhagat'))
lesson(S + 'land-laws-and-tribal-self-rule', 'Land Laws of Jharkhand',
 T('Laws', '1837|Wilkinson Rules|Kolhan: Munda–Manki\n1908|CNT Act|after Birsa\n1949|SPT Act|Santhal Parganas\n1996|PESA|gram sabha'),
 K('Village leaders', '👤|Manjhi|Santhal head\n🙏|Naike|Santhal priest\n👤|Munda|Munda head\n🙏|Pahan|Munda priest\n🧩|Manki|over many villages'),
 raw('What does the CNT Act do?', ['A tribal family has land.', 'An outsider cannot buy it. So the land stays with the tribe.'], [(0, em(80, 60, '🌾', 44) + em(130, 60, '🧑🏾‍🌾', 40)), (1, L(180, 20, 180, 104, RD, 6) + em(260, 60, '🤵', 40) + tx(260, 104, 'cannot buy', 14, RD) + tx(100, 104, 'land is safe', 14, GR))], 122),
 quiz('Chotanagpur Tenancy Act was passed in:', ['1837', '1908', '1949', '1996'], 1, 'It came after the revolt of Birsa.'),
 remember('Wilkinson 1837', 'CNT 1908, SPT 1949', 'PESA 1996', 'Pahan: Munda priest'))
lesson(S + 'movement-for-a-separate-state', 'How Jharkhand Was Won',
 T('Road to a state', '1938|Adivasi Mahasabha|Jaipal Singh leads from 1939\n1950|Jharkhand Party|\n1970s|JMM|Binod Mahato, Shibu Soren, A. K. Roy\n1995|Autonomous Council|\n2000|State|15 November'),
 K('Jaipal Singh Munda', '🏑|Hockey captain|Olympic gold, 1928\n🎓|Oxford|\n📜|Constituent Assembly|spoke for tribes'),
 K('Ramgarh, 1940', '🇮🇳|Congress session|Maulana Azad\n⚔️|Anti-Compromise Conference|Subhas Bose'),
 quiz('Captain of the 1928 Olympic hockey team who led the Jharkhand demand:', ['Dhyan Chand', 'Jaipal Singh Munda', 'Shibu Soren', 'Binod Mahato'], 1, 'He was also in the Constituent Assembly.'),
 remember('Jaipal Singh: Marang Gomke', 'JMM: early 1970s', 'Ramgarh 1940', 'Bihar Reorganisation Act 2000'))
lesson(S + 'geography-of-jharkhand', 'Land of Jharkhand',
 Z('Rivers, falls, peaks', 'Jharkhand', ['Parasnath is the highest peak.', 'Hundru and Dassam are waterfalls near Ranchi.', 'Maithon and Panchet: dams. Betla: tigers.', 'The Ganga touches only Sahibganj.'], 'Parasnath|86.13|23.96|0\nRanchi|85.33|23.35|1|l\nHundru|85.65|23.45|1\nMaithon|86.78|23.78|2|b\nBetla|84.19|23.89|2\nSahibganj|87.64|25.24|3|l'),
 K('River and what is on it', '🌊|Damodar|Panchet, Tenughat\n🌊|Barakar|Maithon\n💦|Subarnarekha|Hundru\n💦|Kanchi|Dassam'),
 K('Animals', '🐅|Palamu|tiger reserve\n🐘|Dalma|elephants'),
 quiz('Hundru Falls is on the river:', ['Damodar', 'Subarnarekha', 'Barakar', 'Koel'], 1, 'Near Ranchi.'),
 remember('Chotanagpur plateau', 'Parasnath: highest', 'DVC 1948', 'Lodh: highest fall'))
lesson(S + 'minerals-industry-and-farming', 'Minerals of Jharkhand',
 Z('What lies where', 'Jharkhand', ['Jharia: coking coal. Koderma: mica.', 'Noamundi: iron. Jaduguda: uranium. Ghatshila: copper.', 'Lohardaga: bauxite.', 'Jamshedpur and Bokaro: steel.'], 'Jharia|86.42|23.75|0\nKoderma|85.6|24.47|0\nNoamundi|85.5|22.16|1|l\nJaduguda|86.35|22.65|1|l\nGhatshila|86.46|22.59|1|b\nLohardaga|84.68|23.43|2|l\nJamshedpur|86.2|22.8|3|t\nBokaro|86.15|23.67|3|l'),
 K('Mills', '🏭|Jamshedpur, 1907|Tata Steel\n🏭|Bokaro|Soviet help\n🌱|Sindri|first public fertiliser plant\n⚙️|HEC|Ranchi'),
 K('Others', '🐛|Tasar silk|leader\n🌾|Rice|main crop\n🎓|IIT (ISM)|Dhanbad'),
 quiz('Uranium is mined at:', ['Koderma', 'Jaduguda', 'Noamundi', 'Jharia'], 1, 'The first uranium mine of India.'),
 remember('Coal Jharia, mica Koderma', 'Uranium Jaduguda, copper Ghatshila', 'Jamshedpur 1907', 'Tasar silk'))
lesson(S + 'tribes-festivals-and-art-of-jharkhand', 'Tribes and Art of Jharkhand',
 K('Largest tribes', '1️⃣|Santhal|\n2️⃣|Oraon|\n3️⃣|Munda|\n4️⃣|Ho|'),
 K('Script', '✍️|Ol Chiki|Santhali: Raghunath Murmu\n✍️|Warang Chiti|Ho: Lako Bodra\n🗣️|Kurukh|Oraon: a Dravidian language'),
 K('Festivals', '🌳|Sarhul|sal flower, spring\n🌿|Karma|branch of a tree\n🐂|Sohrai|cattle\n🎎|Tusu|harvest'),
 K('Art', '🎨|Sohrai, Khovar|wall painting: GI\n📜|Paitkar, Jadopatia|scrolls\n👺|Seraikela Chhau|with masks'),
 quiz('Ol Chiki script was made by:', ['Lako Bodra', 'Raghunath Murmu', 'Jaipal Singh', 'Birsa'], 1, 'For Santhali.'),
 remember('Santhal, Oraon, Munda, Ho', 'Ol Chiki: Raghunath Murmu', 'Sarhul: sal', 'Seraikela Chhau: mask'))

# ================================================ ASSAM
S = 'assam-gk-notes/'
lesson(S + 'assam-at-a-glance', 'Assam at a Glance',
 K('Facts', '🏛️|Dispur|capital\n🗣️|Classical language|October 2024\n🌏|Bhutan, Bangladesh|foreign borders\n🤝|Three councils|Bodoland, Karbi Anglong, Dima Hasao'),
 bars('Seats', [('Assembly', 126, '126', 'Assembly: 126.'), ('Lok Sabha', 14, '14', 'Lok Sabha: 14.'), ('Rajya Sabha', 7, '7', 'Rajya Sabha: 7.')]),
 K('Symbols', '🦏|One-horned rhino|animal\n🦆|White-winged duck|bird\n🌳|Hollong|tree\n🌸|Kopou|foxtail orchid'),
 quiz('The autonomous councils of Assam are under the:', ['Fifth Schedule', 'Sixth Schedule', 'Ninth Schedule', 'Tenth Schedule'], 1, 'Bodoland, Karbi Anglong and Dima Hasao.'),
 remember('Dispur, in Guwahati', '126 – 14 – 7', 'Rhino, white-winged duck', 'Kopou: orchid'))
lesson(S + 'ancient-and-medieval-assam', 'Ancient and Medieval Assam',
 T('Story', '4th c.|Varmans|Pushyavarman\n7th c.|Bhaskaravarman|friend of Harsha; Hiuen Tsang\n1228|Ahoms|Sukaphaa\n16th c.|Koch king Naranarayan|general Chilarai\n1671|Saraighat|Lachit beats the Mughals\n1826|Ahom rule ends|'),
 raw('Saraighat, 1671', ['The Mughals had big boats on the Brahmaputra.', 'Lachit Borphukan was ill, but he came in a small boat. His men took heart and won.'], [(0, R(0, 90, 360, 70, mix(BL, .5), 0) + ''.join(em(230 + 44 * i, 86, '⛵', 40) for i in range(3)) + tx(276, 40, 'Mughals', 14, RD)), (1, em(80, 92, '🛶', 40) + arr(112, 90, 190, 90, GR, 4) + tx(80, 40, 'Lachit', 15, GR))], 162),
 K('Ahom words', '⚒️|Paik|service to the state by turn\n⛰️|Moidam|royal burial mound: UNESCO 2024\n📜|Buranji|history book'),
 quiz('Lachit Borphukan won the battle of:', ['Plassey', 'Saraighat', 'Yandabo', 'Itakhuli'], 1, 'In 1671, on the Brahmaputra.'),
 remember('Kamarupa, Pragjyotisha', 'Sukaphaa 1228', 'Saraighat 1671', 'Moidams: World Heritage 2024'))
lesson(S + 'assam-under-british-rule', 'Assam under the British',
 T('Steps', '1823|Tea found|Robert Bruce\n1826|Treaty of Yandabo|24 February\n1858|Maniram Dewan hanged|\n1861|Phulaguri Dhawa|\n1874|Separate province|\n1894|Patharughat|\n1942|Kanaklata Barua|Gohpur'),
 K('Heroes', '🍵|Maniram Dewan|first Indian tea planter\n👧|Kanaklata|flag in hand\n🎖️|Kushal Konwar|hanged 1943\n🤝|Gopinath Bordoloi|kept Assam in India; Bharat Ratna 1999'),
 quiz('Assam came under the British by the Treaty of:', ['Sugauli', 'Yandabo', 'Allahabad', 'Amritsar'], 1, 'After the First Anglo-Burmese War, 1826.'),
 remember('Yandabo 1826', 'Tea: Bruce 1823', 'Phulaguri 1861, Patharughat 1894', 'Bordoloi: Bharat Ratna'))
lesson(S + 'assam-after-1947', 'Assam after 1947',
 T('Steps', '1947|Sylhet vote|goes to Pakistan\n1963|Nagaland|\n1972|Meghalaya|\n1979|Assam Movement begins|\n1985|Assam Accord|15 August\n2003|Bodoland Council|\n2020|New Bodo accord|'),
 K('Assam Accord', '📅|24 March 1971|the cut-off date\n✍️|AASU, AAGSP, Rajiv Gandhi|\n📋|NRC|list of citizens'),
 quiz('The cut-off date in the Assam Accord is:', ['15 August 1947', '26 January 1950', '24 March 1971', '15 August 1985'], 2, 'Those who came after it are to be found and sent back.'),
 remember('Accord: 15 August 1985', 'Cut-off: 24 March 1971', 'Nagaland 1963, Meghalaya 1972', 'BTC 2003'))
lesson(S + 'geography-of-assam', 'Land of Assam',
 Z('Look at the map', 'Assam', ['The Brahmaputra flows from east to west. Majuli is an island in it.', 'Kaziranga: rhino. Manas: near Bhutan.', 'Silchar is in the Barak valley. Haflong is the hill station.'], 'Majuli|94.2|26.95|0\nKaziranga|93.17|26.58|1|b\nManas|91.0|26.7|1\nSilchar|92.79|24.82|2\nHaflong|93.02|25.17|2'),
 K('Parks', '🦏|Kaziranga|World Heritage 1985\n🐅|Manas|World Heritage 1985\n🐴|Dibru-Saikhowa|wild horses\n💧|Deepor Beel|Ramsar'),
 K('Dangers', '🌊|Flood|each year\n🏝️|Erosion|Majuli gets smaller\n🌋|Earthquakes|1897, 1950'),
 quiz('Majuli is a:', ['hill', 'river island', 'waterfall', 'port'], 1, 'In the Brahmaputra; a district since 2016.'),
 remember('Two valleys: Brahmaputra, Barak', 'Majuli: island district', 'Kaziranga, Manas: UNESCO', 'Deepor Beel: Ramsar'))
lesson(S + 'economy-of-assam', 'Economy of Assam',
 K('Main things', '🍵|Tea|more than half of India\n🛢️|Digboi, 1901|oldest working refinery\n🧵|Muga|golden silk\n🌾|Rice, jute|'),
 K('Refineries', '1️⃣|Digboi|\n2️⃣|Guwahati|\n3️⃣|Bongaigaon|\n4️⃣|Numaligarh|'),
 K('Place', '🔬|Tocklai|tea research, Jorhat\n🧶|Sualkuchi|silk weaving\n🌉|Bogibeel|rail and road bridge\n🌉|Dhola–Sadiya|Bhupen Hazarika Setu'),
 quiz('The golden silk of Assam is:', ['eri', 'pat', 'muga', 'tasar'], 2, 'Its colour is natural.'),
 remember('Tea: over half', 'Digboi 1901', 'Muga, eri, pat', 'Sualkuchi: weaving'))
lesson(S + 'art-and-culture-of-assam', 'Culture of Assam',
 K('Three Bihus', '🌸|Rongali|April: spring\n🪔|Kati|October: lamp\n🔥|Bhogali|January: food'),
 K('Sankardeva', '🙏|One God|neo-Vaishnavism\n🏠|Namghar|prayer house\n🏛️|Satra|monastery\n🎭|Ankiya Naat|plays\n💃|Sattriya|dance'),
 K('Craft and books', '🔔|Sarthebari|bell metal\n🏺|Asharikandi|terracotta\n📖|Lakshminath Bezbaroa|state song\n🎬|Joymoti, 1935|first film'),
 quiz('Bhogali Bihu is in:', ['January', 'April', 'July', 'October'], 0, 'It is the feast after harvest.'),
 remember('Rongali April, Kati October, Bhogali January', 'Sankardeva: Kirtan Ghosha', 'Kamakhya: Ambubachi', 'Sarthebari: bell metal'))

# ================================================ CHHATTISGARH
S = 'chhattisgarh-gk-notes/'
lesson(S + 'history-of-chhattisgarh', 'History of Chhattisgarh',
 Z('Old places', 'Chhattisgarh', ['Sirpur: the brick temple of Lakshmana.', 'Ratanpur and Raipur: Kalachuris.', 'Bhoramdeo: the Khajuraho of Chhattisgarh.', 'Bastar: Nagas and Kakatiyas.'], 'Sirpur|82.18|21.34|0\nRatanpur|82.17|22.28|1\nRaipur|81.63|21.25|1|l\nBhoramdeo|81.15|22.11|2|l\nJagdalpur|82.02|19.08|3|l'),
 T('Dates', '7th c.|Panduvanshis|Sirpur\n11th–18th c.|Kalachuris|Tummana, Ratanpur\n1740s|Marathas|Bhonsles of Nagpur\n1854|British|\n2000|State|1 November'),
 quiz('The Lakshmana Temple of Sirpur is made of:', ['marble', 'brick', 'wood', 'granite'], 1, 'It is one of the best brick temples in India.'),
 remember('Dakshina Kosala', 'Sirpur: Panduvanshi', 'Kalachuri: Ratanpur', '1854: British'))
lesson(S + 'revolts-and-the-freedom-movement', 'Revolts in Chhattisgarh',
 T('Steps', '1825|Paralkot|Gend Singh\n1857|Veer Narayan Singh|Sonakhan: gave grain to the poor\n1858|Hanuman Singh|Raipur\n1910|Bhumkal|Gundadhur, Bastar\n1920|Kandel canal|Dhamtari'),
 K('Leaders', '🕊️|Sundarlal Sharma|Gandhi of Chhattisgarh\n✊|Pyarelal Singh|mill workers\n🏛️|Ravishankar Shukla|\n📖|Khubchand Baghel|'),
 quiz('Bhumkal of 1910 was led by:', ['Gend Singh', 'Gundadhur', 'Veer Narayan Singh', 'Hanuman Singh'], 1, 'In Bastar.'),
 remember('Paralkot 1825', 'Veer Narayan Singh: Sonakhan', 'Bhumkal 1910', 'Kandel 1920'))
lesson(S + 'economy-of-chhattisgarh', 'Economy of Chhattisgarh',
 Z('Mines and mills', 'Chhattisgarh', ['Bailadila and Dalli Rajhara: iron ore.', 'Korba: coal and power.', 'Bhilai: steel, with Soviet help.'], 'Bailadila|81.23|18.7|0\nDalli Rajhara|81.08|20.58|0|l\nKorba|82.7|22.35|1\nBhilai|81.38|21.21|2|l'),
 K('Known as', '🍚|Rice bowl|\n⚡|Korba: power capital|\n🥫|Tin|main producer in India'),
 K('Forest gives', '🍂|Tendu leaf|\n🌳|Sal seed|\n🌼|Mahua|\n🐞|Lac|'),
 quiz('Main producer of tin in India:', ['Jharkhand', 'Odisha', 'Chhattisgarh', 'Goa'], 2, 'From the Bastar region.'),
 remember('Bailadila: iron', 'Korba: power', 'Bhilai: Soviet help', 'Tin: Chhattisgarh'))
lesson(S + 'art-culture-and-tribes-of-chhattisgarh', 'Culture of Chhattisgarh',
 K('Folk', '🎤|Pandwani|Teejan Bai: Mahabharata\n🙏|Panthi|Satnami dance\n🐄|Raut Nacha|cowherds\n🦜|Suwa|women: parrot'),
 K('Tribes', '🏹|Gond|largest\n🏠|Muria|ghotul\n⛰️|Abujhmaria|\n🌿|Baiga, Pahari Korwa|'),
 K('Others', '🔔|Dhokra|Bastar: lost wax\n🎪|Bastar Dussehra|about 75 days\n🌱|Hareli|first festival\n📿|Guru Ghasidas|Girodpuri\n🎭|Habib Tanvir|Charandas Chor'),
 quiz('Teejan Bai is known for:', ['Panthi', 'Pandwani', 'Suwa', 'Nacha'], 1, 'She sings and acts the Mahabharata.'),
 remember('Pandwani: Teejan Bai', 'Ghotul: Muria', 'Bastar Dussehra: 75 days', 'Guru Ghasidas: Satnam'))

# ================================================ GUJARAT
S = 'gujarat-gk-notes/'
lesson(S + 'history-of-gujarat', 'History of Gujarat',
 Z('Old places', 'Gujarat', ['Lothal: a dock. Dholavira: water tanks.', 'Junagadh rock: three kings wrote on it.', 'Vallabhi: learning. Patan: Solanki capital.', 'Champaner: capital of Begada.'], 'Lothal|72.25|22.52|0\nDholavira|70.21|23.89|0\nJunagadh|70.46|21.52|1|l\nVallabhi|71.88|21.89|2|b\nPatan|72.13|23.85|2\nChampaner|73.53|22.49|3|b'),
 K('Junagadh rock', '1️⃣|Ashoka|\n2️⃣|Rudradaman I|repaired Sudarshana lake\n3️⃣|Skandagupta|'),
 T('Dates', '1025|Somnath|Mahmud of Ghazni\n1026|Modhera|Bhima I\n1411|Ahmedabad|Ahmad Shah I\n1484|Champaner|Mahmud Begada\n1572|Akbar takes Gujarat|'),
 quiz('Rani ki Vav was built by:', ['Bhima I', 'Queen Udayamati', 'Siddharaja', 'Kumarapala'], 1, 'In memory of her husband, Bhima I.'),
 remember('Lothal: dockyard', 'Junagadh: Ashoka, Rudradaman, Skandagupta', 'Udayamati: Rani ki Vav', 'Ahmedabad 1411'))
lesson(S + 'gujarat-in-the-freedom-movement', 'Gujarat and Freedom',
 Z('Gandhi’s land', 'Gujarat', ['Porbandar: he was born here in 1869.', 'Sabarmati: his ashram. From here he walked to Dandi.', 'Bardoli: here Patel became Sardar. Kheda: tax fight.'], 'Porbandar|69.61|21.64|0\nAhmedabad|72.58|23.03|1|l\nDandi|72.8|20.89|1|l\nBardoli|73.11|21.12|2\nKheda|72.68|22.75|2'),
 T('Dates', '1918|Ahmedabad mill, Kheda|\n1928|Bardoli|Sardar Patel\n1930|Dandi|12 March to 6 April\n1930|Dharasana|Sarojini Naidu\n1948|Junagadh votes|joins India'),
 quiz('Patel got the title “Sardar” at:', ['Kheda', 'Bardoli', 'Dandi', 'Champaran'], 1, 'The women of Bardoli gave it in 1928.'),
 remember('Dandi: 24 days, about 385 km', 'Bardoli 1928', 'Dharasana: Sarojini Naidu', 'India House: Shyamji Krishna Varma'))
lesson(S + 'economy-of-gujarat', 'Economy of Gujarat',
 Z('City and work', 'Gujarat', ['Anand: milk. Surat: diamond and cloth.', 'Morbi: tiles. Jamnagar: oil and brass.', 'Alang: ships are broken here. Kandla and Mundra: ports.'], 'Anand|72.96|22.56|0\nSurat|72.83|21.17|0\nMorbi|70.83|22.82|1\nJamnagar|70.06|22.47|1|b\nAlang|72.18|21.4|2|l\nKandla|70.22|23.03|2|t\nMundra|69.72|22.84|2|l'),
 K('Leads in', '🧂|Salt|\n🥜|Groundnut|\n🌿|Cotton|\n🌱|Castor|'),
 K('Amul', '🥛|1946|\n👤|Tribhuvandas Patel|\n👤|Verghese Kurien|White Revolution'),
 quiz('Alang is known for:', ['salt', 'ship breaking', 'tiles', 'milk'], 1, 'In Bhavnagar district.'),
 remember('Amul: Anand 1946', 'Surat: diamond', 'Morbi: tiles', 'GIFT City: Gandhinagar'))
lesson(S + 'art-and-culture-of-gujarat', 'Culture of Gujarat',
 K('World Heritage', '🏯|Champaner-Pavagadh|2004\n🪜|Rani ki Vav|2014\n🏙️|Ahmedabad|2017: first Indian city\n🧱|Dholavira|2021\n💃|Garba|intangible, 2023'),
 K('Craft', '🥻|Patola|Patan\n🎨|Rogan|Nirona\n🪑|Lacquer furniture|Sankheda\n🧵|Bandhani|'),
 K('Writers', '🙏|Narsinh Mehta|Vaishnav Jan To\n✍️|Narmad|\n🎶|Meghani|\n🏅|Umashankar Joshi|Jnanpith'),
 quiz('“Vaishnav Jan To” was written by:', ['Narmad', 'Narsinh Mehta', 'Meghani', 'Hemachandra'], 1, 'Gandhi loved this song.'),
 remember('Patola: Patan', 'Rogan: Nirona', 'Ahmedabad: first World Heritage city', 'Tarnetar fair: umbrellas'))

# ================================================ UTTARAKHAND
S = 'uttarakhand-gk-notes/'
lesson(S + 'history-of-uttarakhand', 'History of Uttarakhand',
 versus('Two halves', ('🏔️', 'Garhwal'), ('⛰️', 'Kumaon'), [('Kedarkhand', 'Manaskhand', 'Garhwal was Kedarkhand. Kumaon was Manaskhand.'), ('Parmars: Srinagar, Tehri', 'Chands: Champawat, Almora', 'Parmars ruled one. Chands ruled the other.'), ('Ajay Pal: 52 garhs', 'Gorkhas took it in 1790', 'Ajay Pal joined 52 garhs. The Gorkhas took Kumaon in 1790.')]),
 T('Dates', '3rd c. BCE|Kalsi|edict of Ashoka\n7th c. on|Katyuris|Kartikeyapur\n1790|Gorkhas in Kumaon|\n1804|Gorkhas in Garhwal|Khurbura\n1815|British|\n1816|Treaty of Sugauli|'),
 quiz('Who united the 52 garhs of Garhwal?', ['Kanak Pal', 'Ajay Pal', 'Pradyumna Shah', 'Sudarshan Shah'], 1, 'He moved the capital to Srinagar.'),
 remember('Lakhudiyar: rock paintings', 'Kalsi: Ashoka', 'Ajay Pal: 52 garhs', 'Sugauli 1816'))
lesson(S + 'movements-in-uttarakhand', 'Movements in Uttarakhand',
 T('Steps', '1921|Coolie-Begar ends|Bageshwar: Badri Datt Pandey\n1930|Peshawar|Chandra Singh Garhwali\n1930|Tilari firing|forest rights\n1944|Sridev Suman|84 days fast\n1973|Chipko|Chamoli\n1994|State movement|Rampur Tiraha\n2000|State|9 November'),
 raw('Chipko: hug the tree', ['Men came with axes to cut the forest at Reni.', 'Gaura Devi and the women hugged the trees. Cut us first, they said. The axe men went back.'], [(0, em(300, 70, '🪓', 44) + ''.join(em(60 + 60 * i, 60, '🌳', 60) for i in range(3))), (1, ''.join(em(60 + 60 * i, 104, '👩', 32) for i in range(3)) + tx(120, 144, 'Reni, 1974', 15, GR) + arr(280, 110, 340, 130, RD, 3))], 162),
 quiz('Gaura Devi led the women of:', ['Bageshwar', 'Reni', 'Tilari', 'Almora'], 1, 'In Chamoli, in 1974.'),
 remember('Coolie-Begar 1921: Bageshwar', 'Garhwali: Peshawar 1930', 'Chipko: Gaura Devi, Reni', '9 November 2000'))
lesson(S + 'parks-economy-and-institutes-of-uttarakhand', 'Parks and Institutes of Uttarakhand',
 Z('Look at the map', 'Uttarakhand', ['Corbett: the first national park, 1936.', 'Nanda Devi and Valley of Flowers: World Heritage.', 'Pantnagar: the first agricultural university, 1960.', 'Dehradun: I M A and forest research. Roorkee: engineering since 1847.'], 'Corbett|78.95|29.53|0|l\nNanda Devi|79.97|30.37|1\nValley of Flowers|79.6|30.73|1\nPantnagar|79.5|29.03|2\nDehradun|78.03|30.32|3|t\nRoorkee|77.89|29.87|3|b'),
 K('Food', '🌾|Mandua|ragi\n🌾|Jhangora|barnyard millet\n🫘|Rajma|\n🍚|Basmati|Dehradun'),
 quiz('Corbett National Park was first called:', ['Rajaji', 'Hailey', 'Nehru', 'Govind'], 1, 'Project Tiger also began here, in 1973.'),
 remember('Corbett 1936: Hailey', 'Pantnagar 1960', 'IIT Roorkee: 1847', 'Ramsar: Asan'))
lesson(S + 'culture-of-uttarakhand', 'Culture of Uttarakhand',
 Z('Char Dham', 'Uttarakhand', ['Go from west to east. Yamunotri, Gangotri, Kedarnath and Badrinath.', 'Haridwar has the Kumbh.'], 'Yamunotri|78.46|31.01|0|l\nGangotri|78.94|30.99|0\nKedarnath|79.07|30.73|0|l\nBadrinath|79.49|30.74|0\nHaridwar|78.16|29.95|1|l'),
 K('Festivals', '🌱|Harela|green, monsoon\n🌼|Phool Dei|flowers at the door\n🥾|Nanda Devi Raj Jat|once in about 12 years\n🎭|Ramman|UNESCO'),
 K('Art', '🗡️|Chholiya|sword dance\n🎨|Aipan|Kumaon: floor art\n🖼️|Mola Ram|Garhwal painting\n✍️|Sumitranandan Pant|Kausani'),
 quiz('Aipan is a floor art of:', ['Garhwal', 'Kumaon', 'Kullu', 'Mithila'], 1, 'White rice paste on red earth.'),
 remember('Yamunotri, Gangotri, Kedarnath, Badrinath', 'Harela: green', 'Chholiya: sword', 'Pant: Kausani'))

# ================================================ MP (MPPSC), DELHI
S = 'madhya-pradesh-for-mppsc/'
lesson(S + 'formation-and-administration-of-madhya-pradesh', 'How MP Was Made',
 raw('Four parts became one', ['Madhya Bharat, Vindhya Pradesh and Bhopal joined the old Madhya Pradesh.', 'This was on 1st November 1956. In 2000 Chhattisgarh went out.'], [(0, ''.join(R(20 + 84 * i, 24, 76, 50, c, 8) + tx(58 + 84 * i, 49, a, 12.5, WH, True, 'middle', 70, 2) + arr(58 + 84 * i, 78, 180 - 24 + 16 * i, 112, MU, 2.5) for i, (a, c) in enumerate((('Madhya Bharat', BL), ('Vindhya Pradesh', OR), ('Bhopal', GR), ('old MP', PU))))), (1, R(90, 116, 180, 40, INK, 10) + tx(180, 136, 'Madhya Pradesh, 1956', 14, WH) + tx(180, 178, '2000: Chhattisgarh goes out', 13, RD))], 194),
 K('Facts', '👤|Ravishankar Shukla|first Chief Minister\n🏙️|Bhopal|capital\n⚖️|High Court|Jabalpur; Indore, Gwalior\n📝|MPPSC|Indore'),
 bars('Seats', [('Vidhan Sabha', 230, '230', 'Vidhan Sabha: 230.'), ('Lok Sabha', 29, '29', 'Lok Sabha: 29.'), ('Rajya Sabha', 11, '11', 'Rajya Sabha: 11.')]),
 quiz('The main seat of the MP High Court is at:', ['Bhopal', 'Indore', 'Jabalpur', 'Gwalior'], 2, 'Indore and Gwalior have benches.'),
 remember('1 November 1956', 'Four parts', '230 – 29 – 11', 'High Court: Jabalpur'))
lesson(S + 'rivers-lakes-dams-and-projects-of-madhya-pradesh', 'Rivers of Madhya Pradesh',
 Z('Look at the map', 'Madhya Pradesh', ['The Narmada and the Son rise at Amarkantak.', 'Near Jabalpur the Narmada falls at Dhuandhar. Bargi dam is close by.', 'Indira Sagar and Omkareshwar are also on the Narmada.', 'Gandhi Sagar is on the Chambal.'], 'Amarkantak|81.75|22.68|0|l\nDhuandhar|79.81|23.12|1|l\nBargi|79.93|22.95|1|b\nIndira Sagar|76.47|22.28|2\nGandhi Sagar|75.55|24.7|3'),
 K('West or east?', '⬅️|Narmada, Tapi|west, to the Arabian Sea\n⬆️|Chambal, Betwa|north, to the Yamuna\n➡️|Son|east, to the Ganga'),
 K('City on river', '🛕|Ujjain|Kshipra\n🏰|Orchha|Betwa\n🏘️|Hoshangabad|Narmada'),
 quiz('Gandhi Sagar dam is on the river:', ['Narmada', 'Chambal', 'Betwa', 'Son'], 1, 'In Mandsaur district.'),
 remember('Amarkantak: Narmada, Son', 'Indira Sagar: Narmada', 'Bansagar: Son', 'Ujjain: Kshipra'))
lesson(S + 'forests-national-parks-and-tiger-reserves-of-madhya-pradesh', 'The Tiger State',
 Z('Tiger reserves', 'Madhya Pradesh', ['Kanha: swamp deer. Bandhavgarh: many tigers.', 'Pench: Mowgli’s forest. Satpura: Pachmarhi.', 'Panna: tigers came back.', 'Kuno: cheetahs came in 2022.'], 'Kanha|80.61|22.33|0\nBandhavgarh|81.03|23.7|0\nPench|79.3|21.75|1|l\nSatpura|78.2|22.55|1|l\nPanna|80.0|24.6|2\nKuno|77.2|25.75|3'),
 K('Remember', '🐅|Most tigers in India|census of 2022: 785\n🐆|Cheetah|Kuno, 17 September 2022\n🦌|Barasingha|state animal\n🐦|Dudhraj|paradise flycatcher'),
 quiz('Cheetahs from Namibia were released in 2022 at:', ['Kanha', 'Kuno', 'Pench', 'Panna'], 1, 'In Sheopur district.'),
 remember('Kanha: barasingha', 'Kuno: cheetah', 'Pench: Mowgli', 'Tiger count 2022: 785'))
S = 'delhi-police-ssc-mts-special-topics/'
lesson(S + 'delhi-gk-history-geography-and-administration', 'Delhi GK',
 T('Seven cities and more', '11th c.|Lal Kot|Tomars: Anangpal\n1303|Siri|Alauddin Khalji\n1321|Tughlaqabad|Ghiyasuddin\n1354|Firozabad|Firoz Shah\n1533|Dinpanah|Humayun\n1639|Shahjahanabad|Shah Jahan\n1911|New Delhi|Lutyens, Baker'),
 K('Who built?', '🗼|Qutub Minar|Aibak, Iltutmish\n🏰|Red Fort, Jama Masjid|Shah Jahan\n🪦|Humayun’s Tomb|his widow Bega Begum\n🇮🇳|India Gate|Lutyens\n🔭|Jantar Mantar|Jai Singh'),
 K('How it is run', '📜|69th Amendment, 1991|Article 239AA\n🏛️|70 seats|Assembly\n🗳️|7 seats|Lok Sabha\n👮|Police, land|with the Centre'),
 K('Symbols', '🦌|Nilgai|animal\n🐦|House sparrow|bird'),
 quiz('Delhi got its Assembly by which amendment?', ['61st', '69th', '73rd', '86th'], 1, 'Article 239AA.'),
 remember('Shahjahanabad 1639', 'Capital moved in 1911', '70 Assembly, 7 Lok Sabha', 'Police: under the Centre'))
lesson(S + 'delhi-police-structure-and-facts', 'Delhi Police',
 pyramid('Ranks', [('CP', '', 'At the top is the Commissioner of Police.'), ('Special, Joint CP', '', 'Then Special, Joint and Additional C P.'), ('DCP: district', '', 'The D C P heads a district.'), ('ACP: sub-division', '', 'The A C P heads a sub division.'), ('Inspector, SI, ASI', '', 'Then Inspector, S I and A S I.'), ('Head Constable, Constable', '', 'At the base: Head Constable and Constable.')]),
 K('Facts', '🏛️|Under|Ministry of Home Affairs\n📜|Act|Delhi Police Act, 1978\n🗣️|Motto|Shanti, Sewa, Nyaya\n🏢|Head office|Jai Singh Road\n📅|Raising Day|16 February'),
 K('Numbers to call', '🚨|112|emergency\n👩|1091|women\n🚦|1095|traffic\n💻|1930|cyber fraud'),
 quiz('Motto of Delhi Police:', ['Satyameva Jayate', 'Shanti, Sewa, Nyaya', 'Duty Unto Death', 'Service and Loyalty'], 1, 'Peace, service, justice.'),
 remember('Under the Home Ministry', 'Act of 1978', 'Shanti, Sewa, Nyaya', 'Commissioner at the top'))
