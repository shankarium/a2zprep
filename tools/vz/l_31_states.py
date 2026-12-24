from kit import *
from short import K, T, Z

# ================================================ KERALA
S = 'kerala-gk/'
lesson(S + 'ancient-and-medieval-kerala', 'Ancient and Medieval Kerala',
 Z('Old Kerala on the map', 'Kerala', ['Muziris, near Kodungallur, sold pepper to Rome. The Chera kings had their capital there.', 'Venad grew in the south, and later became Travancore.', 'The Zamorin ruled from Kozhikode, and the Kolathiris in the north.'], 'Kodungallur|76.2|10.22|0\nKollam|76.6|8.89|1\nKozhikode|75.78|11.25|2\nKannur|75.37|11.87|2'),
 T('Dates', '825 CE|Kollam Era begins|Kollavarsham\n849 CE|Tharisapalli copper plates|Sthanu Ravi\n9th–12th c.|Kulasekharas|Mahodayapuram\nabout 1000|Jewish copper plates|Bhaskara Ravi, Joseph Rabban'),
 raw('Mamankam: once in 12 years', ['At Thirunavaya, on the Bharathapuzha, a great fair was held every 12 years.', 'The Zamorin sat there as the chief. Brave men of Valluvanad, the chavers, came to fight him.'], [(0, P('M0 150Q90 120 180 150T360 150V190H0Z', BL, 2, mix(BL, .5), draw=False) + em(180, 70, '👑', 44) + tx(180, 110, 'Zamorin', 14, INK)), (1, em(50, 90, '⚔️', 38) + arr(80, 86, 140, 76, RD, 3) + tx(56, 118, 'chavers', 14, RD))], 196),
 quiz('The Kollam Era began in:', ['825 CE', '849 CE', '1498 CE', '1000 CE'], 0, 'It is the Malayalam calendar.'),
 remember('Muziris: pepper to Rome', 'Tharisapalli plates 849', 'Kollam Era 825', 'Mamankam: Thirunavaya, 12 years'))
lesson(S + 'the-coming-of-the-europeans', 'Europeans in Kerala',
 T('Who came when', '1498|Vasco da Gama|Kappad, 20 May\n1503|Fort Manuel, Kochi|first European fort in India\n1663|Dutch take Kochi|from the Portuguese\n1684|English at Anchuthengu|factory\n1721|Attingal Revolt|against the English\n1741|Colachel|Dutch lose to Marthanda Varma'),
 K('Remember with a picture', '⛵|Portuguese|first to come\n🏛️|Dutch Palace|built by the Portuguese, repaired by the Dutch\n🏰|English|Anchuthengu, Thalassery\n🇫🇷|French|Mahe\n⚓|Kunjali Marakkars|sea chiefs of the Zamorin'),
 Z('Where they landed', 'Kerala', ['Gama landed at Kappad, near Kozhikode.', 'The Portuguese and Dutch held Kochi.', 'The English were at Anchuthengu and Thalassery. The French were at Mahe.'], 'Kappad|75.72|11.38|0\nKochi|76.24|9.96|1\nAnchuthengu|76.76|8.67|2|l\nThalassery|75.49|11.75|2\nMahe|75.53|11.7|2|l'),
 quiz('Mattancherry (Dutch) Palace was built by the:', ['Dutch', 'Portuguese', 'English', 'French'], 1, 'The Dutch only repaired it.'),
 remember('Kappad 20 May 1498', 'Fort Manuel 1503', 'Attingal Revolt 1721', 'Mahe: French'))
lesson(S + 'travancore-and-kochi', 'Travancore and Kochi',
 K('Rulers of Travancore', '⚔️|Marthanda Varma|made modern Travancore; Colachel 1741\n⚖️|Dharma Raja|capital to Thiruvananthapuram\n🎵|Swathi Thirunal|composer; observatory 1837\n🏛️|Sree Moolam Thirunal|council 1888, Popular Assembly 1904\n🛕|Sree Chithira Thirunal|Temple Entry 1936'),
 T('Big proclamations', '1750|Thrippadidanam|kingdom given to Sree Padmanabha\n1809|Kundara Proclamation|Velu Thampi\n1812|Slave trade ended|Gowri Lakshmi Bayi\n1865|Pandarappattam|land rights to tenants\n1936|Temple Entry|12 November\n1949|Travancore–Kochi union|1 July'),
 K('Kochi and Malabar', '🐘|Sakthan Thampuran|began Thrissur Pooram\n🏹|Pazhassi Raja|fought from Wayanad; died 1805\n📜|1792|British got Malabar from Tipu'),
 quiz('The Temple Entry Proclamation was issued in:', ['1924', '1931', '1936', '1947'], 2, 'By Sree Chithira Thirunal, on 12 November.'),
 remember('Colachel 1741: De Lannoy caught', 'Kundara 1809: Velu Thampi', 'Magna Carta of ryots: 1865', 'Temple Entry 1936'))
lesson(S + 'renaissance-and-social-reform-movements', 'Reform in Kerala',
 K('People and their groups', '🕉️|Sree Narayana Guru|SNDP Yogam 1903\n🐂|Ayyankali|Sadhu Jana Paripalana Sangham 1907\n🏫|Mannathu Padmanabhan|NSS 1914\n🤝|Vaikunda Swamikal|Samathwa Samajam 1836\n🍛|Sahodaran Ayyappan|Misra Bhojanam 1917\n📖|Chattampi Swamikal|Vedadhikara Nirupanam'),
 raw('The bullock cart of Ayyankali', ['In 1893 Dalits could not use the public road.', 'Ayyankali bought a bullock cart, a villuvandi, and rode on that road. It was a brave act.'], [(0, R(0, 120, 360, 40, MU, 0) + tx(180, 140, 'public road', 14, WH) + tx(70, 60, '🚫', 34)), (1, em(200, 86, '🐂', 50) + em(262, 84, '🧑🏾', 38) + tx(270, 40, '1893', 18, OR))], 170),
 T('Two great satyagrahas', '1924–25|Vaikom|for the temple roads: T. K. Madhavan\n1925|Gandhi comes to Vaikom|Periyar called Vaikom Veeran\n1931–32|Guruvayur|K. Kelappan, A. K. Gopalan\n1936|Temples open|in Travancore'),
 quiz('Who founded the Nair Service Society in 1914?', ['Ayyankali', 'Dr Palpu', 'Mannathu Padmanabhan', 'K. Kelappan'], 2, 'On 31 October 1914.'),
 remember('Aruvippuram 1888, SNDP 1903', 'Villuvandi 1893: Ayyankali', 'Vaikom 1924–25', 'Guruvayur 1931–32: Kelappan'))
lesson(S + 'kerala-after-1956', 'Kerala after 1956',
 T('Milestones', '1956|State is born|1 November\n1957|EMS ministry|education and land bills\n1959|Vimochana Samaram|ministry dismissed, Article 356\n1970|Land reforms in force|landlordism ends\n1990|Ernakulam|first fully literate district\n1991|Kerala fully literate|18 April'),
 K('Power to the people', "🗺️|People's Plan, 1996|a third of plan money to local bodies\n👩|Kudumbashree, 1998|women's groups against poverty\n🏠|Kudikidappukar|hut dwellers got rights"),
 quiz('Kudumbashree began in:', ['1991', '1996', '1998', '2005'], 2, "The People's Plan came in 1996."),
 remember('1957: EMS. 1959: dismissed', 'Land reform: 1 January 1970', 'Literate state: 18 April 1991', 'Kudumbashree 1998'))
lesson(S + 'kerala-governance-and-system-of-administration', 'How Kerala Is Run',
 K('Local bodies', '🏘️|Grama panchayat|941\n🧩|Block panchayat|152\n🏛️|District panchayat|14\n🏙️|Municipality|87\n🌆|Corporation|6'),
 K('Commissions', '📝|Kerala PSC|1 November 1956; head office Pattom\n👩|Women’s Commission|1996\n🤲|Human Rights Commission|1998\n🔍|Lok Ayukta|Act of 1999\n📄|Information Commission|2005'),
 K('Missions and services', '🏠|LIFE|homes\n🌿|Haritha Keralam|waste, water, green\n🏥|Aardram|family health centres\n💻|Akshaya|2002, began in Malappuram\n📡|K-FON|broadband'),
 K('Kerala PSC rank list', '📅|At least 1 year|\n⏳|At most 3 years|\n🖥️|Thulasi|one-time registration'),
 quiz('Akshaya centres first began in which district?', ['Ernakulam', 'Malappuram', 'Thrissur', 'Kannur'], 1, 'In 2002.'),
 remember('941 – 152 – 14', 'LIFE: homes. Aardram: health', 'PSC: Articles 315–323', 'KSDMA: Act of 2005'))
lesson(S + 'public-health-and-welfare-in-kerala', 'Health in Kerala',
 K('Why Kerala stands out', '👶|Few baby deaths|very low infant mortality\n🤱|Safe mothers|low maternal mortality\n👵|Long life|highest life expectancy\n⚠️|New worry|sugar, pressure, cancer'),
 K('Programmes', '🏥|Aardram|PHC → Family Health Centre\n💳|KASP|insurance, linked to Ayushman Bharat\n💊|KMSCL|buys medicines'),
 T('Outbreaks', '2018|Nipah|Kozhikode\n2020|First COVID-19 case in India|30 January, Thrissur\nMonsoon|Rat fever, dengue|every year'),
 quiz('India’s first COVID-19 case was reported from:', ['Delhi', 'Mumbai', 'Kerala', 'Karnataka'], 2, 'On 30 January 2020, in Thrissur.'),
 remember('Aardram: Family Health Centres', 'KASP: insurance', 'Nipah 2018', 'Lifestyle disease is the new worry'))
lesson(S + 'arts-literature-culture-and-sports-of-kerala', 'Arts, Books and Sports of Kerala',
 K('Art forms', '🎭|Kathakali|from Ramanattam\n🏺|Koodiyattam|UNESCO 2001\n🔥|Mudiyettu|UNESCO 2010\n🥁|Ottamthullal|Kunchan Nambiar\n👹|Theyyam|north Malabar\n👏|Oppana|Muslim weddings\n✝️|Margamkali|Syrian Christians\n🏫|Kalamandalam|Vallathol, 1930'),
 K('First in Malayalam', '📖|Novel: Kundalatha|1887, Appu Nedungadi\n💍|Social novel: Indulekha|1889, Chandu Menon\n📰|Newspaper: Rajyasamacharam|1847, Gundert\n🎬|Film: Vigathakumaran|1928, J. C. Daniel\n🔊|Talkie: Balan|1938\n🏅|Gold medal: Chemmeen|1965'),
 T('Jnanpith winners', '1965|G. Sankara Kurup|first in India\n1980|S. K. Pottekkatt|\n1984|Thakazhi|\n1995|M. T. Vasudevan Nair|\n2007|O. N. V. Kurup|\n2019|Akkitham|'),
 K('Sports', '🏃‍♀️|P. T. Usha|fourth in 1984 Olympics\n🦘|Anju Bobby George|bronze, long jump, 2003\n🏑|P. R. Sreejesh|hockey goalkeeper\n🚣|Nehru Trophy|Punnamada Lake, Alappuzha'),
 quiz('Which was the first Malayalam novel?', ['Indulekha', 'Kundalatha', 'Chemmeen', 'Marthandavarma'], 1, 'Indulekha (1889) was the first social novel.'),
 remember('Kalamandalam: Vallathol 1930', 'Modern three: Asan, Ulloor, Vallathol', 'Kundalatha 1887, Indulekha 1889', 'J. C. Daniel: father of Malayalam cinema'))

# ================================================ RAJASTHAN
S = 'rajasthan-gk/'
lesson(S + 'history-of-rajasthan', 'History of Rajasthan',
 Z('Old places', 'Rajasthan', ['Kalibangan: a Harappan town with ploughed fields.', 'Ahar and Ganeshwar: copper age.', 'Bairath: words of Ashoka.', 'Haldighati and Chittorgarh: Mewar.'], 'Kalibangan|74.13|29.47|0\nAhar|73.72|24.59|1|l\nGaneshwar|75.8|27.7|1\nBairath|76.18|27.45|2|b\nChittorgarh|74.64|24.89|3\nHaldighati|73.7|24.9|3|t'),
 T('Battles', '1191|Tarain I|Prithviraj wins\n1192|Tarain II|Ghori wins\n1527|Khanwa|Babur beats Rana Sanga\n1576|Haldighati|Maharana Pratap and Man Singh\n1857|Nasirabad, Auwa|Kushal Singh'),
 K('Families', '☀️|Sisodia|Mewar: Chittor, Udaipur\n🏜️|Rathore|Marwar: Jodhpur, Bikaner\n🏰|Kachhwaha|Amber, Jaipur\n⚔️|Chauhan|Ajmer'),
 K('People rise', '🌾|Bijolia, 1897|Vijay Singh Pathik\n🏹|Mangarh, 1913|Govind Guru\n✊|Eki movement|Motilal Tejawat'),
 quiz('The battle of Haldighati was fought in:', ['1527', '1556', '1576', '1597'], 2, 'Man Singh led the army of Akbar.'),
 remember('Kalibangan: ploughed field', 'Khanwa 1527, Haldighati 1576', 'Jaipur 1727: Sawai Jai Singh', 'Mangarh 1913: Govind Guru'))
lesson(S + 'polity-and-administration-of-rajasthan', 'How Rajasthan Is Run',
 T('Firsts', '1949|Rajasthan High Court|Jodhpur; bench at Jaipur\n1949|Hiralal Shastri|first Chief Minister\n1959|Panchayati Raj begins at Nagaur|2 October, Nehru\n1973|Lokayukta|\n2023|Right to Health Act|first state'),
 K('Who recruits?', '📝|RPSC|Ajmer\n🖊️|RSSB|Jaipur: runs CET\n📜|CET score|valid three years'),
 K('Local government: three steps', '🏘️|Gram panchayat|village\n🧩|Panchayat samiti|block\n🏛️|Zila parishad|district'),
 quiz('Panchayati Raj was first started in India at:', ['Jaipur', 'Nagaur', 'Ajmer', 'Jodhpur'], 1, 'By Nehru, on 2 October 1959.'),
 remember('Nagaur, 2 October 1959', 'High Court: Jodhpur', 'RPSC: Ajmer. RSSB: Jaipur', 'Right to Health: 2023'))
lesson(S + 'art-culture-and-heritage-of-rajasthan', 'Art and Culture of Rajasthan',
 Z('Six hill forts of UNESCO', 'Rajasthan', ['Chittorgarh, Kumbhalgarh and Ranthambore.', 'Gagron, Amber and Jaisalmer.'], 'Chittorgarh|74.64|24.89|0\nKumbhalgarh|73.58|25.15|0|l\nRanthambore|76.45|26.02|0\nGagron|76.18|24.63|1|b\nAmber|75.85|26.99|1\nJaisalmer|70.91|26.91|1'),
 K('Painting', '👩|Kishangarh|Bani Thani\n🪔|Nathdwara|pichhwai\n📜|Phad|Bhilwara: scroll of Pabuji\n🐅|Bundi, Kota|hunt scenes'),
 K('Craft and place', '🏺|Blue pottery|Jaipur\n🧵|Block print|Sanganer, Bagru\n💚|Thewa|Pratapgarh\n🥻|Doria|Kota'),
 K('Fairs, saints, dance', '🐪|Pushkar|camels, Kartik Purnima\n🏹|Baneshwar|Kumbh of tribals\n🌳|Khejarli, 1730|Amrita Devi, 363 Bishnois\n🐍|Kalbeliya|UNESCO list\n💃|Ghoomar|'),
 quiz('“Bani Thani” belongs to which school?', ['Mewar', 'Kishangarh', 'Bundi', 'Jaipur'], 1, 'It is called the Mona Lisa of India.'),
 remember('Six forts: Chittor, Kumbhal, Ranthambore, Gagron, Amber, Jaisalmer', 'Blue pottery: Jaipur', 'Khejarli 1730', 'Kalbeliya: UNESCO'))
lesson(S + 'economy-and-schemes-of-rajasthan', 'Economy of Rajasthan',
 K('Leads India in', '🌾|Bajra|\n🌼|Mustard|\n🫘|Guar, moth|\n🐑|Wool|\n🐪|Camels|\n🥛|Milk: among the top|'),
 Z('Where is what?', 'Rajasthan', ['Bhilwara: cloth. It is the Manchester of Rajasthan.', 'Chanderiya, near Chittorgarh: zinc and cement.', 'Pachpadra: oil refinery.'], 'Bhilwara|74.63|25.35|0\nChittorgarh|74.64|24.89|1\nPachpadra|72.25|25.92|2'),
 K('Schemes', '👧|Lado Protsahan|girls\n🧒|Palanhar|children without parents’ care\n🍛|Cheap canteens|names change with governments'),
 quiz('“Manchester of Rajasthan” is:', ['Kota', 'Bhilwara', 'Pali', 'Jaipur'], 1, 'For its textile mills.'),
 remember('First in bajra, mustard, guar', 'Bhilwara: textiles', 'Refinery: Pachpadra', 'Palanhar: children'))

# ================================================ MAHARASHTRA
S = 'maharashtra-gk/'
lesson(S + 'history-of-maharashtra', 'History of Maharashtra',
 Z('Capitals and caves', 'Maharashtra', ['Satavahanas: Paithan. Yadavas: Devagiri.', 'Ajanta and Ellora: caves.', 'Shivaji: born at Shivneri, crowned at Raigad.', 'Peshwas: Pune.'], 'Paithan|75.38|19.48|0\nDevagiri|75.21|19.94|0|l\nAjanta|75.7|20.55|1\nEllora|75.18|20.15|1|t\nShivneri|73.86|19.2|2\nRaigad|73.44|18.23|2|l\nPune|73.86|18.52|3'),
 T('Maratha story', '1630|Shivaji is born|Shivneri\n1674|Crowned|Raigad\n1761|Third battle of Panipat|great loss\n1817–18|Third Anglo-Maratha War|Peshwa rule ends\n1960|Maharashtra is born|1 May'),
 K('Saints', '📖|Dnyaneshwar|Dnyaneshwari\n🎶|Tukaram|abhangas\n🪕|Namdev|\n✍️|Ramdas|Dasbodh\n🚩|Warkari|walk to Pandharpur'),
 K('Reformers', '📚|Jyotiba Phule|Satyashodhak Samaj 1873\n👩‍🏫|Savitribai Phule|girls’ school, Pune 1848\n⚖️|Ambedkar|Mahad 1927\n📰|Tilak|Kesari, Mahratta\n👑|Shahu Maharaj|reservation 1902, Kolhapur'),
 quiz('Shivaji was crowned at:', ['Shivneri', 'Pratapgad', 'Raigad', 'Sinhagad'], 2, 'In 1674.'),
 remember('Born Shivneri 1630, crowned Raigad 1674', 'Ashtapradhan: eight ministers', 'Satyashodhak 1873', 'State: 1 May 1960'))
lesson(S + 'polity-and-economy-of-maharashtra', 'Polity and Economy of Maharashtra',
 K('Government', '👤|First Chief Minister|Yashwantrao Chavan, 1960\n🏘️|Panchayati Raj 1962|Vasantrao Naik Committee\n🔍|Lokayukta|Act of 1971\n📝|MPSC|Mumbai'),
 K('Money', '💰|Largest state economy|\n📈|BSE, 1875|Asia’s oldest exchange\n🏦|RBI, SEBI, NSE|Mumbai'),
 K('Farm', '🎋|Sugarcane|co-operative mills\n🌿|Cotton|Vidarbha\n🫘|Soybean|\n🍇|Grapes|Nashik\n🍊|Oranges|Nagpur\n🥭|Alphonso|Konkan'),
 quiz('Which city is called the Orange City?', ['Nashik', 'Nagpur', 'Pune', 'Solapur'], 1, 'Nashik is known for grapes.'),
 remember('First CM: Y. B. Chavan', 'Panchayati Raj: 1962', 'BSE 1875', 'Nashik grapes, Nagpur oranges'))

# ================================================ BIHAR
S = 'bihar-gk/'
lesson(S + 'ancient-bihar-magadha-mauryas-and-guptas', 'Ancient Bihar',
 Z('Holy and royal places', 'Bihar', ['Rajgir was the first capital of Magadha. Pataliputra came next.', 'At Bodh Gaya the Buddha got light.', 'Mahavira was born near Vaishali, and died at Pawapuri.', 'Nalanda and Vikramshila were great universities.'], 'Rajgir|85.42|25.03|0|b\nPataliputra|85.14|25.6|0|l\nBodh Gaya|84.99|24.7|1|l\nVaishali|85.13|25.99|2|t\nPawapuri|85.54|25.09|2\nNalanda|85.44|25.2|3|t\nVikramshila|87.28|25.32|3|l'),
 T('Dynasties of Magadha', '6th c. BCE|Haryanka|Bimbisara, Ajatashatru\n5th c. BCE|Shishunaga|Kalashoka\n4th c. BCE|Nanda|Mahapadma, Dhana Nanda\n321 BCE|Maurya|Chandragupta, Ashoka\n4th c. CE|Gupta|Samudragupta, Chandragupta II'),
 K('Buddhist councils in Bihar', '1️⃣|Rajagriha|Ajatashatru\n2️⃣|Vaishali|Kalashoka\n3️⃣|Pataliputra|Ashoka'),
 quiz('The Second Buddhist Council was held at:', ['Rajagriha', 'Vaishali', 'Pataliputra', 'Kashmir'], 1, 'Rajagriha, Vaishali, Pataliputra, Kashmir: in this order.'),
 remember('Rajgir → Pataliputra (Udayin)', 'Councils: Rajagriha, Vaishali, Pataliputra', 'Nalanda: Kumaragupta I', 'Vajji: early republic'))
lesson(S + 'medieval-and-early-modern-bihar', 'Medieval Bihar',
 K('Sher Shah Suri', '🏰|Tomb|Sasaram\n⚔️|Chausa 1539, Kannauj 1540|beat Humayun\n🪙|Rupiya|silver coin\n🛣️|Grand Trunk Road|sarais for travellers'),
 T('Dates', '8th–12th c.|Palas|Vikramshila: Dharmapala\n1666|Guru Gobind Singh|born at Patna\n1764|Battle of Buxar|Hector Munro\n1765|Diwani|Treaty of Allahabad\n1793|Permanent Settlement|Cornwallis'),
 raw('Buxar: three against one', ['Mir Qasim of Bengal, Shuja ud Daula of Awadh and the Emperor Shah Alam joined hands.', 'The English under Hector Munro still won. After this the Company became the ruler.'], [(0, ''.join(C(60, 34 + 50 * i, 20, c) + tx(150, 34 + 50 * i, a, 13, c) for i, (a, c) in enumerate((('Mir Qasim', BL), ('Shuja-ud-Daula', GR), ('Shah Alam II', OR))))), (1, C(300, 84, 36, RD) + tx(300, 78, 'Hector', 13, WH) + tx(300, 94, 'Munro', 13, WH) + arr(222, 84, 258, 84, INK, 3) + tx(300, 140, 'wins, 1764', 14, RD))], 164),
 quiz('Sher Shah’s tomb is at:', ['Patna', 'Sasaram', 'Delhi', 'Gaya'], 1, 'It stands in the middle of a tank.'),
 remember('Chausa 1539: Bihar', 'Rupiya: Sher Shah', 'Patna Sahib: Guru Gobind Singh', 'Buxar 1764 → Diwani 1765'))
lesson(S + 'bihar-in-the-freedom-struggle', 'Bihar and Freedom',
 T('Steps', '1857|Kunwar Singh|Jagdishpur\n1912|Bihar is separate from Bengal|22 March: Bihar Diwas\n1917|Champaran|Gandhi’s first satyagraha in India\n1929|Kisan Sabha|Sahajanand Saraswati\n1942|Seven martyrs|Patna Secretariat, 11 August'),
 raw('Tinkathia: 3 parts of 20', ['A farmer had 20 kathas of land.', 'He was forced to grow indigo on 3 of them. Gandhi fought this at Champaran.'], [(0, ''.join(R(40 + 28 * (i % 10), 30 + 40 * (i // 10), 25, 34, mix(GR, .4), 3) for i in range(20))), (1, ''.join(R(40 + 28 * i, 30, 25, 34, '#3b3fb6', 3) for i in range(3)) + tx(180, 130, '3 of 20: indigo', 15, '#3b3fb6'))], 150),
 K('People', '🧓|Kunwar Singh|fought at about 80\n🧑‍🌾|Raj Kumar Shukla|brought Gandhi\n⚖️|Rajendra Prasad|\n🔦|Jayaprakash Narayan|escaped from Hazaribagh jail'),
 quiz('Who asked Gandhi to come to Champaran?', ['Rajendra Prasad', 'Raj Kumar Shukla', 'J. B. Kripalani', 'Kunwar Singh'], 1, 'He followed Gandhi from Lucknow.'),
 remember('Bihar Diwas: 22 March', 'Champaran 1917: indigo', 'Tinkathia 3/20', 'Saat Murti: seven martyrs, 1942'))
lesson(S + 'economy-of-bihar', 'Economy of Bihar',
 Z('What comes from where', 'Bihar', ['Muzaffarpur: litchi. Mithila: makhana.', 'Bhagalpur: silk and Jardalu mango.', 'Barauni: oil refinery.'], 'Muzaffarpur|85.39|26.12|0|l\nDarbhanga|85.9|26.15|0\nBhagalpur|86.98|25.24|1|b\nBarauni|85.97|25.47|2|b'),
 K('GI products', '🍈|Shahi litchi|Muzaffarpur\n🤍|Mithila makhana|\n🥭|Jardalu mango|Bhagalpur\n🍚|Katarni rice|\n🌿|Magahi paan|\n🎨|Madhubani painting|'),
 K('State programmes', '👭|JEEViKA, 2006|women’s groups\n7️⃣|Saat Nischay, 2015|seven promises\n🚱|Prohibition|since April 2016'),
 quiz('Which Bihar city is called Silk City?', ['Gaya', 'Bhagalpur', 'Patna', 'Purnia'], 1, 'For tussar silk.'),
 remember('Litchi: Muzaffarpur', 'Silk: Bhagalpur', 'First to end zamindari by law: 1950', 'JEEViKA: self-help groups'))
lesson(S + 'polity-and-administration-of-bihar', 'How Bihar Is Run',
 bars('Seats', [('Vidhan Sabha', 243, '243', 'Vidhan Sabha: 243.'), ('Vidhan Parishad', 75, '75', 'Vidhan Parishad: 75.'), ('Lok Sabha', 40, '40', 'Lok Sabha: 40.'), ('Rajya Sabha', 16, '16', 'Rajya Sabha: 16.')]),
 K('Facts', '⚖️|Patna High Court|1916\n👩|50% for women|panchayats, 2006: first state\n🏛️|Two houses|one of few states'),
 K('Symbols', '🐂|Gaur|animal\n🐦|House sparrow|bird\n🌳|Peepal|tree\n🌸|Kachnar|flower'),
 quiz('Bihar was the first state to keep 50% panchayat seats for women, in:', ['1993', '2000', '2006', '2015'], 2, 'Under the Panchayat Raj Act of 2006.'),
 remember('243 – 75 – 40 – 16', 'High Court 1916', 'Women 50%: 2006', 'Animal: gaur. Bird: sparrow'))
lesson(S + 'art-culture-and-heritage-of-bihar', 'Culture of Bihar',
 K('Art', '🎨|Madhubani|Mithila: by women, on walls\n🐍|Manjusha|Bhagalpur: Bihula story\n🖼️|Patna Kalam|Company time\n🧵|Sujini|embroidery'),
 K('Festivals', '☀️|Chhath|sun, on the river bank\n🐦|Sama-Chakeva|brother and sister\n🐘|Sonepur fair|cattle, Kartik Purnima\n🙏|Pitripaksha|Gaya'),
 K('People', '✍️|Vidyapati|Maithili poet\n📖|Dinkar|Rashmirathi, Urvashi\n📚|Renu|Maila Anchal\n🎭|Bhikhari Thakur|Shakespeare of Bhojpuri\n🎺|Bismillah Khan|born at Dumraon'),
 K('Buildings', '🏠|Golghar|Patna, 1786: grain\n🪨|Barabar caves|Mauryan, for Ajivikas\n🕊️|Vishwa Shanti Stupa|Rajgir'),
 quiz('Golghar in Patna was built to:', ['worship', 'store grain', 'keep prisoners', 'watch stars'], 1, 'After the famine of 1770.'),
 remember('Madhubani: Mithila', 'Chhath: sun', 'Maithili: Eighth Schedule, 2003', 'Golghar 1786'))

# ================================================ UTTAR PRADESH IN DEPTH
S = 'uttar-pradesh-in-depth/'
lesson(S + 'uttar-pradesh-under-the-delhi-sultanate-the-mughals-and-the-nawabs-of-awadh', 'UP: Sultans, Mughals, Nawabs',
 Z('Cities and builders', 'Uttar Pradesh', ['Jaunpur: Sharqi kings. It was the Shiraz of India.', 'Agra: Sikandar Lodi founded it. Fatehpur Sikri: Akbar.', 'Lucknow and Faizabad: the Nawabs.'], 'Jaunpur|82.68|25.75|0\nAgra|78.01|27.18|1\nFatehpur Sikri|77.66|27.09|1|b\nLucknow|80.95|26.85|2|l\nFaizabad|82.14|26.78|2'),
 T('Dates', '1394|Sharqi kingdom|Malik Sarwar, Jaunpur\n1540|Kannauj|Sher Shah beats Humayun\n1571|Fatehpur Sikri|Akbar\n1722|Awadh|Saadat Khan\n1784|Bara Imambara|Asaf-ud-Daula\n1856|Awadh taken|Dalhousie; Wajid Ali Shah'),
 K('Who built?', '🚪|Buland Darwaza|Akbar\n🕌|Taj Mahal|Shah Jahan\n⚪|Itimad-ud-Daulah|Nur Jahan\n🪦|Sikandra|tomb of Akbar\n🏛️|Bara Imambara|Asaf-ud-Daula'),
 quiz('“Shiraz of India” was:', ['Agra', 'Lucknow', 'Jaunpur', 'Kannauj'], 2, 'For its learning under the Sharqis.'),
 remember('Sharqi: Jaunpur 1394', 'Agra: Sikandar Lodi', 'Bara Imambara: Asaf-ud-Daula', 'Awadh annexed 1856'))
lesson(S + 'uttar-pradesh-in-the-freedom-struggle-1857-to-quit-india', 'UP in the Freedom Struggle',
 Z('Leaders of 1857', 'Uttar Pradesh', ['Meerut: it began on 10th May.', 'Kanpur: Nana Saheb and Tatya Tope. Lucknow: Begum Hazrat Mahal.', 'Bareilly: Khan Bahadur Khan. Jhansi: Rani Lakshmibai.', 'Ballia: home of Mangal Pandey.'], 'Meerut|77.7|28.98|0\nKanpur|80.33|26.45|1|b\nLucknow|80.95|26.85|1\nBareilly|79.42|28.36|2\nJhansi|78.57|25.45|2\nBallia|84.15|25.76|3|l'),
 T('Later', '1916|Lucknow Pact|Congress and League\n1922|Chauri Chaura|Gorakhpur: movement stopped\n1925|Kakori|train looted: Bismil, Ashfaqullah\n1931|Chandrashekhar Azad dies|Alfred Park, Allahabad\n1942|Ballia free for some days|Chittu Pandey'),
 K('Kakori', '🚂|9 August 1925|\n🎖️|Ram Prasad Bismil|\n🎖️|Ashfaqullah Khan|\n🎖️|Roshan Singh|\n🎖️|Rajendra Lahiri|'),
 quiz('Who led the revolt of 1857 at Lucknow?', ['Nana Saheb', 'Begum Hazrat Mahal', 'Khan Bahadur Khan', 'Kunwar Singh'], 1, 'She made her son Birjis Qadr the ruler.'),
 remember('Meerut 10 May 1857', 'Chauri Chaura 1922', 'Kakori 9 August 1925', 'Ballia 1942: Chittu Pandey'))
lesson(S + 'uttar-pradesh-physical-geography-rivers-relief-soils-climate-and-minerals', 'Land and Rivers of UP',
 raw('From the hills to the south', ['Bhabar: stones at the foot of the hills. Streams go under.', 'Terai: the water comes out again. Wet land and tall grass.', 'Ganga plain: the biggest and most fertile part.', 'Bundelkhand and Vindhya: old hard rock, and little rain.'], [(i, R(20, 14 + 44 * i, 200 if i != 2 else 200, 40, c, 6) + tx(120, 34 + 44 * i, a, 15, WH) + tx(290, 34 + 44 * i, b, 12.5, c, True, 'middle', 124, 2)) for i, (a, b, c) in enumerate((('Bhabar', 'stones', MU), ('Terai', 'marsh, sal', GR), ('Ganga plain', 'fertile soil', OR), ('Southern plateau', 'hard rock', RD)))], 196),
 versus('Two soils of the plain', ('🟤', 'Bangar'), ('🟡', 'Khadar'), [('old, higher', 'new, near the river', 'Bangar is old and higher. Khadar is new, near the river.'), ('flood does not reach', 'flood renews it', 'Flood does not reach bangar. It renews khadar each year.')]),
 Z('Cities on the Ganga', 'Uttar Pradesh', ['The Ganga passes Kannauj, Kanpur, Prayagraj, Mirzapur, Varanasi and Ballia.', 'At Prayagraj it meets the Yamuna.'], 'Kannauj|79.92|27.06|0|l\nKanpur|80.33|26.45|0|l\nMirzapur|82.57|25.15|0|b\nVaranasi|82.97|25.32|0\nBallia|84.15|25.76|0|l\nPrayagraj|81.85|25.44|1|t'),
 quiz('Newer alluvium renewed by floods is called:', ['bangar', 'khadar', 'bhabar', 'terai'], 1, 'Bangar is the older one.'),
 remember('Bhabar → Terai → plain → plateau', 'Tropic of Cancer does not cross UP', 'Doab: Ganga–Yamuna', 'Khadar new, bangar old'))
lesson(S + 'uttar-pradesh-forests-wildlife-protected-areas-and-ramsar-wetlands', 'Wildlife of UP',
 Z('On the map', 'Uttar Pradesh', ['Dudhwa: the only national park. Swamp deer live there.', 'Pilibhit, Amangarh and Ranipur: other tiger reserves.', 'Katarniaghat: gharial and dolphin.'], 'Dudhwa|80.7|28.5|0\nPilibhit|79.95|28.7|1|l\nAmangarh|78.8|29.4|1\nRanipur|81.1|25.05|1|l\nKatarniaghat|81.15|28.2|2'),
 K('State symbols', '🦌|Barasingha|animal\n🦢|Sarus crane|bird\n🌳|Ashok|tree\n🌺|Palash|flower'),
 K('Remember', '🦏|Rhino brought back|Dudhwa, 1984\n🐅|Ranipur, 2022|newest tiger reserve\n🌿|Sal forest|Terai'),
 quiz('The only national park of Uttar Pradesh is:', ['Pilibhit', 'Dudhwa', 'Ranipur', 'Chandraprabha'], 1, 'In Lakhimpur Kheri.'),
 remember('Dudhwa: Lakhimpur Kheri', 'Tiger reserves: Dudhwa, Pilibhit, Amangarh, Ranipur', 'State bird: sarus', 'Rhino returned in 1984'))
lesson(S + 'uttar-pradesh-governance-legislature-courts-local-bodies-and-up-police-organisation', 'How UP Is Run',
 bars('Seats', [('Vidhan Sabha', 403, '403', 'Vidhan Sabha: 403.'), ('Vidhan Parishad', 100, '100', 'Vidhan Parishad: 100.'), ('Lok Sabha', 80, '80', 'Lok Sabha: 80.'), ('Rajya Sabha', 31, '31', 'Rajya Sabha: 31.')]),
 versus('Two houses', ('🏛️', 'Vidhan Sabha'), ('🏦', 'Vidhan Parishad'), [('5 years', 'never ends; 6 years each', 'The Sabha lasts five years. The Parishad never ends.'), ('age 25', 'age 30', 'Minimum age is 25, and 30.')]),
 K('Courts', '⚖️|High Court|Prayagraj; bench at Lucknow\n🏛️|Set up|1866\n👨‍⚖️|Largest|by number of judges'),
 K('Police: who is higher?', '⭐|DGP|head of the state police\n🏙️|Police Commissioner|big cities\n🏢|SP / SSP|district\n🚓|SHO|police station'),
 quiz('How many elected seats has the UP Vidhan Sabha?', ['294', '403', '425', '288'], 1, 'The largest in India.'),
 remember('403 – 100 – 80 – 31', 'Ministers: at most 60 (15%)', 'High Court: Prayagraj, 1866', 'Parishad: one-third retire every 2 years'))

# ================================================ HARYANA
S = 'haryana-gk/'
lesson(S + 'haryana-at-a-glance', 'Haryana at a Glance',
 Z('Haryana', 'Haryana', ['It was cut out of Punjab on 1st November 1966.', 'The capital is Chandigarh, shared with Punjab.', 'It holds Delhi on three sides.'], 'Hisar|75.72|29.15|0\nChandigarh|76.78|30.73|1|l\nGurugram|77.03|28.46|2|l\nPanipat|76.97|29.39|2|l'),
 bars('Seats', [('Vidhan Sabha', 90, '90', 'Vidhan Sabha: 90.'), ('Lok Sabha', 10, '10', 'Lok Sabha: 10.'), ('Rajya Sabha', 5, '5', 'Rajya Sabha: 5.')]),
 K('Symbols', '🦌|Blackbuck|animal\n🐦|Black francolin|bird\n🌳|Peepal|tree\n🪷|Lotus|flower'),
 quiz('Haryana Day is on:', ['1 November', '15 August', '1 May', '26 January'], 0, 'It was formed in 1966.'),
 remember('1 November 1966', 'Shah Commission: border', 'Bird: black francolin', 'Sex ratio 2011: 879'))
lesson(S + 'history-of-haryana', 'History of Haryana',
 Z('Battle land', 'Haryana', ['Rakhigarhi, Banawali and Kunal: Harappan towns.', 'Kurukshetra and Thanesar: Mahabharata, and Harsha.', 'Tarain and Panipat: battles that changed India.'], 'Rakhigarhi|76.11|29.29|0|l\nBanawali|75.39|29.6|0|l\nKurukshetra|76.85|29.97|1|l\nTaraori|76.93|29.8|2\nPanipat|76.97|29.39|2'),
 T('Three battles of Panipat', '1526|Babur beats Ibrahim Lodi|Mughal rule begins\n1556|Akbar beats Hemu|Bairam Khan led\n1761|Abdali beats the Marathas|'),
 T('Others', '606|Harsha|Thanesar, then Kannauj\n1191|Tarain I|Prithviraj wins\n1192|Tarain II|Ghori wins\n1354|Hisar|Firoz Shah Tughlaq'),
 quiz('Second battle of Panipat (1556) was between Akbar and:', ['Ibrahim Lodi', 'Hemu', 'Sher Shah', 'Abdali'], 1, 'Bairam Khan led the Mughal army.'),
 remember('Rakhigarhi: very large Harappan town', 'Panipat 1526, 1556, 1761', 'Harsha: Thanesar', 'Hisar: Firoz Shah'))
lesson(S + 'geography-of-haryana', 'Land of Haryana',
 K('Four parts', '⛰️|Shivalik|north-east\n🌾|Ghaggar–Yamuna plain|the biggest\n🏜️|Sandy plain|south-west\n🪨|Aravalli|south'),
 K('Water', '🌊|Yamuna|flows all year; east border\n🍂|Ghaggar|only in rain\n🚰|Hathnikund|feeds Western Yamuna Canal\n🏞️|Karoh peak|highest, Morni hills'),
 K('Wildlife', '🐦|Sultanpur|national park, Gurugram\n🌳|Kalesar|national park, Yamunanagar\n🦆|Bhindawas|Ramsar site, Jhajjar'),
 quiz('The only river of Haryana that flows all year is:', ['Ghaggar', 'Yamuna', 'Markanda', 'Sahibi'], 1, 'The others depend on rain.'),
 remember('Yamuna: all year', 'Karoh: highest peak', 'Parks: Sultanpur, Kalesar', 'SYL canal: dispute with Punjab'))
lesson(S + 'polity-and-administration-of-haryana', 'How Haryana Is Run',
 K('Facts', '👤|First Chief Minister|Bhagwat Dayal Sharma\n⚖️|High Court|shared, Chandigarh\n🗣️|Second language|Punjabi, 2010\n🏘️|Panchayati Raj Act|1994'),
 K('Who holds which exam?', '📝|HPSC|Panchkula: officers\n🖊️|HSSC|Panchkula: CET\n🏫|BSEH|Bhiwani: HTET'),
 K('Panchayat rule of 2015', '🎓|School pass needed|to contest\n⚖️|Rajbala case|Supreme Court said yes'),
 quiz('HTET is held by the board at:', ['Panchkula', 'Bhiwani', 'Hisar', 'Rohtak'], 1, 'Board of School Education Haryana.'),
 remember('High Court shared at Chandigarh', 'HPSC, HSSC: Panchkula', 'BSEH: Bhiwani', 'SC seats: Ambala, Sirsa'))
lesson(S + 'art-culture-and-heritage-of-haryana', 'Culture of Haryana',
 K('Dance and drama', '🌾|Phag|farmers, after harvest\n💃|Loor|girls, Phalgun\n🎭|Saang|open-air drama: Lakhmi Chand\n🎶|Ragini|folk song'),
 K('Fairs', '🧺|Surajkund Mela|Faridabad, February\n📖|Gita Jayanti|Kurukshetra\n🙏|Kapal Mochan|Yamunanagar'),
 K('Sports and stars', '🥊|Bhiwani|Mini Cuba\n🥇|Neeraj Chopra|Panipat\n🚀|Kalpana Chawla|Karnal'),
 quiz('“Mini Cuba” of India is:', ['Karnal', 'Bhiwani', 'Rohtak', 'Sonipat'], 1, 'For its boxers.'),
 remember('Saang: Pandit Lakhmi Chand', 'Surajkund: February', 'Bhiwani: boxing', 'Kalpana Chawla: Karnal'))
lesson(S + 'economy-and-schemes-of-haryana', 'Economy of Haryana',
 K('City and work', '🚗|Gurugram, Manesar|cars, IT\n🏭|Faridabad|engineering\n🧵|Panipat|weavers; refinery\n🪵|Yamunanagar|plywood\n🔬|Ambala|science tools\n👟|Bahadurgarh|shoes'),
 K('Farm and research', '🌾|Wheat, basmati, mustard|\n🐃|Murrah|buffalo\n🥛|NDRI|Karnal\n🎓|CCS HAU|Hisar'),
 K('Schemes', '👧|Beti Bachao Beti Padhao|Panipat, 22 January 2015\n🪪|Parivar Pehchan Patra|one ID for a family'),
 quiz('National Dairy Research Institute is at:', ['Hisar', 'Karnal', 'Rohtak', 'Panipat'], 1, 'The agricultural university is at Hisar.'),
 remember('Panipat: City of Weavers', 'Murrah buffalo', 'NDRI: Karnal', 'BBBP: Panipat 2015'))

# ================================================ MADHYA PRADESH
S, M2 = 'madhya-pradesh-gk/', 'madhya-pradesh-for-mppsc/'
lesson(S + 'history-of-madhya-pradesh', 'History of Madhya Pradesh',
 Z('Places of history', 'Madhya Pradesh', ['Bhimbetka: paintings of early man.', 'Sanchi: the stupa of Ashoka. Ujjain: Avanti and Kalidasa.', 'Khajuraho: Chandelas. Dhar and Mandu: Raja Bhoj and Baz Bahadur.', 'Maheshwar: Ahilyabai. Gwalior: Scindias, and the last fight of Lakshmibai.'], 'Bhimbetka|77.61|22.94|0\nSanchi|77.74|23.48|1\nUjjain|75.78|23.18|1|t\nKhajuraho|79.92|24.85|2\nDhar|75.3|22.6|2\nMaheshwar|75.59|22.18|3\nGwalior|78.18|26.22|3'),
 T('Dates', '950–1050|Khajuraho|Chandelas\n1564|Rani Durgavati|fights the Mughals\n1858|Lakshmibai falls|Gwalior\n1859|Tatya Tope hanged|Shivpuri\n1923|Jhanda Satyagraha|Jabalpur'),
 K('People', '👑|Ahilyabai Holkar|Maheshwar; built temples\n🏹|Tantya Bhil|rebel of Nimar\n🔫|Chandrashekhar Azad|born at Bhabra'),
 quiz('The flag satyagraha of 1923 began at:', ['Bhopal', 'Jabalpur', 'Indore', 'Gwalior'], 1, 'Then it moved to Nagpur.'),
 remember('Bhimbetka, Sanchi, Khajuraho: World Heritage', 'Durgavati 1564', 'Tatya Tope: Shivpuri', 'Azad: Bhabra, Alirajpur'), also=[M2 + 'ancient-madhya-pradesh-rock-art-avanti-mauryas-and-guptas', M2 + 'medieval-madhya-pradesh-from-the-paramaras-to-the-marathas', M2 + 'madhya-pradesh-in-1857-and-the-freedom-struggle'])
lesson(S + 'economy-and-culture-of-madhya-pradesh', 'Economy and Culture of MP',
 Z('Minerals and mills', 'Madhya Pradesh', ['Panna: diamonds. Only here in India are they mined.', 'Malanjkhand: copper. Singrauli: coal.', 'Dewas: note press. Indore and Pithampur: factories.'], 'Panna|80.19|24.72|0\nMalanjkhand|80.72|22.02|1|l\nSingrauli|82.6|24.1|1|l\nDewas|76.05|22.96|2\nIndore|75.86|22.72|2|b'),
 K('Farm', '🫘|Soybean|Soya State\n🌱|Gram, pulses|\n🧄|Garlic|\n🌾|Wheat|'),
 K('Tribes and fairs', '🏹|Bhil|largest; Bhagoria\n🎨|Gond|painting, karma dance\n🌿|Baiga, Korku, Saharia|\n🛕|Simhastha|Ujjain, next 2028\n🎵|Tansen Samaroh|Gwalior'),
 quiz('Diamonds in India are mined at:', ['Panna', 'Balaghat', 'Kolar', 'Korba'], 0, 'In Madhya Pradesh.'),
 remember('Panna: diamond. Malanjkhand: copper', 'Soya State', 'Bhagoria: Bhil', 'Simhastha: Ujjain, Kshipra'), also=[M2 + 'agriculture-minerals-energy-and-industry-of-madhya-pradesh', M2 + 'tribes-of-madhya-pradesh', M2 + 'art-culture-literature-and-personalities-of-madhya-pradesh'])

# ================================================ KARNATAKA
S = 'karnataka-gk/'
lesson(S + 'karnataka-at-a-glance', 'Karnataka at a Glance',
 T('How it was made', '1956|State is formed|1 November, as Mysore\n1973|New name: Karnataka|Devaraj Urs'),
 bars('Seats', [('Assembly', 224, '224', 'Assembly: 224.'), ('Council', 75, '75', 'Council: 75.'), ('Lok Sabha', 28, '28', 'Lok Sabha: 28.'), ('Rajya Sabha', 12, '12', 'Rajya Sabha: 12.')]),
 K('Symbols', '🐘|Elephant|animal\n🐦|Indian roller|bird\n🪵|Sandalwood|tree\n🪷|Lotus|flower\n🦅|Gandaberunda|two-headed bird, emblem'),
 K('Buildings', '🏛️|Vidhana Soudha|Bengaluru: Kengal Hanumanthaiah\n🏛️|Suvarna Vidhana Soudha|Belagavi'),
 quiz('Mysore State became Karnataka in:', ['1947', '1956', '1973', '1983'], 2, 'On 1 November 1973.'),
 remember('Rajyotsava: 1 November', '1956 formed, 1973 renamed', '224 – 75 – 28 – 12', 'State song: Kuvempu'))
lesson(S + 'history-of-karnataka', 'History of Karnataka',
 Z('Seven capitals', 'Karnataka', ['Kadambas: Banavasi. Gangas: Talakad.', 'Chalukyas: Badami. Rashtrakutas: Manyakheta.', 'Hoysalas: Halebidu. Vijayanagara: Hampi.'], 'Banavasi|75.02|14.53|0\nTalakad|77.03|12.19|0\nBadami|75.68|15.92|1\nManyakheta|77.16|17.2|1|l\nHalebidu|75.99|13.21|2|l\nHampi|76.46|15.33|2'),
 K('Remember one thing each', '📜|Kadamba|first to use Kannada in office\n🗿|Ganga|Gommateshwara, about 981\n⚔️|Chalukya|Pulakeshin II stops Harsha\n📖|Rashtrakuta|Kavirajamarga\n🛕|Hoysala|Belur: Vishnuvardhana\n🏰|Vijayanagara|1336; Krishnadevaraya'),
 T('Later', '1336|Vijayanagara|Harihara, Bukka\n1565|Talikota|it falls\n1799|Tipu Sultan falls|Srirangapatna\n1824|Kittur Chennamma|fights the British\n1956|One state|'),
 quiz('Who built the Chennakeshava temple at Belur?', ['Pulakeshin II', 'Vishnuvardhana', 'Krishnadevaraya', 'Amoghavarsha'], 1, 'He was a Hoysala king.'),
 remember('Banavasi, Badami, Manyakheta, Halebidu, Hampi', 'Halmidi: early Kannada', 'Talikota 1565', 'Kittur Chennamma 1824'))
lesson(S + 'geography-of-karnataka', 'Land of Karnataka',
 K('Three parts', '🌊|Karavali|coast\n⛰️|Malnad|Western Ghats\n🌾|Bayaluseeme|plateau'),
 Z('Rivers, dams, falls', 'Karnataka', ['The Kaveri rises at Talakaveri. Krishnaraja Sagar is on it.', 'Almatti is on the Krishna. The Tungabhadra dam is at Hosapete.', 'Jog Falls is on the Sharavati.', 'Mullayyanagiri is the highest peak.'], 'Talakaveri|75.49|12.38|0|b\nKRS|76.57|12.42|0\nAlmatti|75.89|16.33|1\nHosapete|76.39|15.27|1\nJog Falls|74.81|14.23|2\nMullayyanagiri|75.72|13.39|3'),
 K('Wildlife and ore', '🐅|Bandipur, Nagarahole|tigers, elephants\n🐦|Ranganathittu|birds\n⛏️|Hutti|gold\n🧲|Ballari|iron'),
 quiz('Jog Falls is on the river:', ['Kaveri', 'Sharavati', 'Kali', 'Krishna'], 1, 'In Shivamogga district.'),
 remember('Mullayyanagiri: highest', 'Kaveri: Talakaveri', 'Almatti: Krishna', 'Gold: Hutti'))
lesson(S + 'polity-and-administration-of-karnataka', 'How Karnataka Is Run',
 K('Leaders', '1️⃣|K. C. Reddy|first Chief Minister\n🤝|S. Nijalingappa|at unification, 1956\n🇮🇳|H. D. Deve Gowda|became Prime Minister, 1996\n🎖️|B. D. Jatti|became Vice-President'),
 K('Bodies', '⚖️|High Court|Bengaluru; Dharwad, Kalaburagi\n🔍|Lokayukta|Act of 1984\n📝|KPSC|Udyoga Soudha'),
 raw('Article 371J', ['The north east of the state was behind the rest.', 'In 2012 the 98th Amendment gave it special help. It is now called Kalyana Karnataka.'], [(0, em(80, 60, '🏘️', 50) + tx(80, 108, 'was behind', 14, MU)), (1, arr(140, 60, 210, 60, GR, 4) + em(270, 60, '🏫', 50) + tx(270, 108, 'jobs, seats, money', 14, GR) + tx(180, 142, 'Article 371J', 17, INK))], 160),
 quiz('Article 371J is about:', ['Coorg', 'Kalyana Karnataka', 'the coast', 'Bengaluru'], 1, 'Earlier it was called Hyderabad-Karnataka.'),
 remember('371J: 98th Amendment, 2012', 'Benches: Dharwad, Kalaburagi', 'First CM: K. C. Reddy', 'Deve Gowda: PM 1996'))
lesson(S + 'art-culture-and-literature-of-karnataka', 'Culture of Karnataka',
 K('Art', '🎭|Yakshagana|coast\n🥁|Dollu Kunitha|drum dance\n🐃|Kambala|buffalo race\n🐘|Mysuru Dasara|state festival'),
 K('Craft', '⚫|Bidriware|Bidar\n🪀|Wooden toys|Channapatna\n🥻|Ilkal|saree\n🧼|Sandal soap, silk|Mysuru'),
 K('Books and song', '🕉️|Vachana|Basavanna, Akka Mahadevi\n🎶|Purandara Dasa|father of Carnatic music\n💎|Pampa, Ponna, Ranna|three gems\n🎤|Bhimsen Joshi|Hindustani'),
 K('Jnanpith', '🏅|Kuvempu|first in Kannada\n🏅|Bendre|Naku Tanti\n🏅|Shivaram Karanth|\n🏅|Masti|\n🏅|U. R. Ananthamurthy|\n🏅|Girish Karnad|'),
 quiz('Bidriware comes from:', ['Mysuru', 'Bidar', 'Channapatna', 'Ilkal'], 1, 'Silver is set in black metal.'),
 remember('UNESCO: Hampi, Pattadakal, Hoysala temples', 'Vachana: 12th century', 'Channapatna: toys', 'Kuvempu: first Jnanpith'))
lesson(S + 'economy-of-karnataka', 'Economy of Karnataka',
 K('Leads India in', '☕|Coffee|about 70%\n🧵|Raw silk|\n🌾|Ragi|\n🌻|Sunflower: among the top|'),
 K('Bengaluru', '💻|IT|Electronic City\n🚀|ISRO|\n✈️|HAL|\n🔬|IISc|1909'),
 K('Power', '🔥|Raichur|coal\n☢️|Kaiga|nuclear\n☀️|Pavagada|solar\n⚓|New Mangalore|port'),
 quiz('Kaiga is known for:', ['solar power', 'nuclear power', 'coffee', 'steel'], 1, 'It is in Uttara Kannada.'),
 remember('Coffee: Kodagu, Chikkamagaluru, Hassan', 'Kaiga nuclear, Pavagada solar', 'IISc 1909', 'Raw silk leader'))

# ================================================ WEST BENGAL
S = 'west-bengal-gk/'
lesson(S + 'west-bengal-at-a-glance', 'West Bengal at a Glance',
 raw('From the snow to the sea', ['In the north are the Himalayas.', 'In the south is the sea. No other state has both.'], [(0, poly([(20, 90), (80, 20), (120, 60), (150, 34), (200, 90)], mix(BL, .7), BL, 3) + tx(270, 56, 'Darjeeling', 15, BL)), (1, P('M20 150Q60 130 100 150T180 150T200 150', TE, 6) + tx(270, 148, 'Sundarbans', 15, TE) + arr(110, 98, 110, 132, INK, 3))], 176),
 T('How it was made', '1947|Partition of Bengal|\n1950|Cooch Behar joins|\n1954|Chandannagar joins|was French\n1956|Purulia, Islampur|from Bihar'),
 bars('Seats', [('Assembly', 294, '294', 'Assembly: 294.'), ('Lok Sabha', 42, '42', 'Lok Sabha: 42.'), ('Rajya Sabha', 16, '16', 'Rajya Sabha: 16.')]),
 K('Symbols', '🐱|Fishing cat|animal\n🐦|White-throated kingfisher|bird\n🌳|Chhatim|tree\n🌸|Shiuli|flower'),
 quiz('State animal of West Bengal:', ['Bengal tiger', 'fishing cat', 'elephant', 'rhino'], 1, 'Not the tiger!'),
 remember('Himalaya to sea', 'Chandannagar: 1954', '294 – 42 – 16', 'Fishing cat, kingfisher, chhatim, shiuli'))
lesson(S + 'history-of-bengal', 'History of Bengal',
 T('Dynasties', '7th c.|Shashanka|Karnasuvarna\n750|Palas|Gopala, chosen by leading men\n12th c.|Senas|Ballala, Lakshmana\n1204|Bakhtiyar Khalji|takes Nadia\n1494|Husain Shah|friend of Bengali letters'),
 T('The British', '1757|Plassey|Siraj-ud-Daula loses to Clive\n1764|Buxar|\n1905|Partition|Curzon; ended 1911\n1911|Capital goes to Delhi|\n1943|Great famine|'),
 K('Reformers', '🔥|Rammohun Roy|against sati\n👰|Vidyasagar|widow remarriage\n🏫|Derozio|Young Bengal\n🕉️|Vivekananda|Ramakrishna Mission 1897'),
 K('Fighters', '💣|Khudiram Bose|1908\n🔫|Surya Sen|Chittagong, 1930\n👩|Matangini Hazra|Tamluk, 1942\n🎖️|Subhas Bose|'),
 quiz('Which Pala king was chosen by leading men?', ['Dharmapala', 'Gopala', 'Devapala', 'Mahipala'], 1, 'About 750 CE.'),
 remember('Shashanka: Karnasuvarna', 'Dharmapala: Vikramshila', 'Plassey 1757', 'Surya Sen: Chittagong 1930'))
lesson(S + 'geography-of-west-bengal', 'Land of West Bengal',
 Z('North to south', 'West Bengal', ['Darjeeling: hills. Sandakphu is the highest point.', 'Jaldapara and Gorumara: rhino. Buxa: tiger.', 'Farakka: here the Ganga splits.', 'Sundarbans: mangrove and tiger. Digha: beach.'], 'Darjeeling|88.26|27.04|0|l\nJaldapara|89.35|26.7|1\nFarakka|87.92|24.8|2\nSundarbans|88.75|21.95|3|t\nDigha|87.51|21.63|3|l', pad=.7),
 K('Rivers', '🌊|Teesta|north\n😢|Damodar|once the sorrow of Bengal\n🌊|Hooghly|Kolkata\n🌊|Padma|goes to Bangladesh'),
 K('Words', '🍃|Dooars|doors to Bhutan: tea\n⛈️|Kalbaishakhi|storm of April, May\n🟥|Laterite|dry west: Purulia'),
 quiz('“Sorrow of Bengal” was the river:', ['Teesta', 'Damodar', 'Hooghly', 'Ajay'], 1, 'Dams of the DVC brought it under control.'),
 remember('Sandakphu: highest', 'Farakka 1975', 'Rhino: Jaldapara, Gorumara', 'Sundarbans: World Heritage 1987'))
lesson(S + 'polity-and-administration-of-west-bengal', 'How West Bengal Is Run',
 T('Chief Ministers', '1947|Prafulla Chandra Ghosh|first\n1948–62|Dr B. C. Roy|Doctors’ Day, 1 July\n1977–2000|Jyoti Basu|23 years\n2011|Mamata Banerjee|first woman'),
 K('Facts', '⚖️|Calcutta High Court|1862: oldest in India\n🏝️|Also covers|Andaman and Nicobar\n🏛️|Council|abolished 1969\n🌾|Operation Barga|rights of sharecroppers'),
 K('Panchayat', '🏘️|Gram panchayat|\n🧩|Panchayat samiti|\n🏛️|Zilla parishad|\n🗳️|1978|regular elections since then'),
 quiz('Operation Barga helped:', ['traders', 'sharecroppers', 'weavers', 'miners'], 1, 'Their names were written down, so they could not be removed.'),
 remember('Oldest High Court: 1862', 'B. C. Roy: 1 July', 'Council ended 1969', 'Barga: sharecropper'))
lesson(S + 'art-culture-and-literature-of-west-bengal', 'Culture of West Bengal',
 K('UNESCO', '🪔|Durga Puja|2021\n🎓|Santiniketan|2023\n🚂|Darjeeling railway|\n🐅|Sundarbans|'),
 K('Folk', '🪕|Baul|song\n👺|Chhau|Purulia: mask\n🎭|Gambhira|Malda\n🎵|Bhawaiya|north\n🎬|Jatra|open stage'),
 K('Craft', '🧱|Terracotta temples|Bishnupur\n🥻|Baluchari|Bishnupur\n🏺|Clay dolls|Krishnanagar\n☕|Darjeeling tea|first GI of India'),
 K('Writers', '🙏|Tagore|Gitanjali\n📖|Bankim|Anandamath\n💔|Sarat Chandra|Devdas\n🛤️|Bibhutibhushan|Pather Panchali\n⚔️|Madhusudan Dutt|Meghnad Badh Kavya'),
 quiz('First GI tag in India went to:', ['Banarasi saree', 'Darjeeling tea', 'Basmati', 'Mysore silk'], 1, 'In 2004–05.'),
 remember('Durga Puja 2021, Santiniketan 2023', 'Chhau: Purulia mask', 'Bishnupur: terracotta', 'Pather Panchali: Bibhutibhushan'))
lesson(S + 'economy-of-west-bengal', 'Economy of West Bengal',
 K('Leads in', '🌾|Rice|\n🟫|Jute|\n🥔|Potato: among the top|\n🐟|Inland fish|'),
 Z('Work places', 'West Bengal', ['Raniganj: the first coal mine, 1774. Durgapur and Burnpur: steel.', 'Chittaranjan: rail engines. Rishra: the first jute mill, 1855.', 'Haldia: port and oil.'], 'Raniganj|87.13|23.62|0|l\nDurgapur|87.32|23.52|0\nChittaranjan|86.88|23.86|1|t\nRishra|88.35|22.71|1\nHaldia|88.06|22.06|2|l', pad=.7),
 K('Schemes', '👧|Kanyashree|girls’ school\n🚲|Sabooj Sathi|cycles\n👩|Lakshmir Bhandar|money to women\n🏥|Swasthya Sathi|health'),
 quiz('The first coal mine of India was opened at:', ['Jharia', 'Raniganj', 'Korba', 'Singrauli'], 1, 'In 1774.'),
 remember('Raniganj 1774', 'Rishra jute 1855', 'Metro 1984', 'Kanyashree: UN award 2017'))

# ================================================ ANDHRA, TELANGANA
S = 'andhra-pradesh-gk/'
lesson(S + 'history-of-the-andhra-region', 'History of Andhra',
 T('Dynasties', '1st c. BCE|Satavahanas|Gautamiputra Satakarni\n3rd c.|Ikshvakus|Vijayapuri, Nagarjunakonda\n624|Eastern Chalukyas|Vengi: Kubja Vishnuvardhana\n12th–14th c.|Kakatiyas|Warangal\n16th c.|Krishnadevaraya|Amuktamalyada'),
 T('To a new state', '1920s|Alluri Sitarama Raju|Rampa revolt, 1922–24\n1952|Potti Sriramulu dies|after a fast\n1953|Andhra State|1 October, Kurnool\n1956|Andhra Pradesh|1 November\n2014|Telangana separates|2 June'),
 K('Three great poets', '1️⃣|Nannaya|began the Telugu Mahabharata\n2️⃣|Tikkana|\n3️⃣|Yerrapragada|finished it'),
 quiz('Andhra State was formed in 1953 after the fast of:', ['T. Prakasam', 'Potti Sriramulu', 'Alluri Raju', 'N. Sanjiva Reddy'], 1, 'It was the first state on the basis of language.'),
 remember('Satavahana: Gautamiputra', 'Vengi: Eastern Chalukya', 'Rampa 1922–24', '1953, 1956, 2014'))
lesson(S + 'polity-and-administration-of-andhra-pradesh', 'How Andhra Pradesh Is Run',
 bars('Seats', [('Assembly', 175, '175', 'Assembly: 175.'), ('Lok Sabha', 25, '25', 'Lok Sabha: 25.'), ('Rajya Sabha', 11, '11', 'Rajya Sabha: 11.')]),
 K('AP Reorganisation Act, 2014', '➗|Divides|assets, rivers, institutions\n🏞️|Polavaram|national project\n🏙️|Hyderabad|joint capital for up to 10 years'),
 K('Local', '🏘️|Village secretariats|2019\n⚖️|High Court|Amaravati\n🏛️|Two houses|Assembly and Council'),
 quiz('Which project was given national status by the 2014 Act?', ['Srisailam', 'Polavaram', 'Nagarjuna Sagar', 'Kaleshwaram'], 1, 'It is on the Godavari.'),
 remember('175 – 25 – 11', 'Act of 2014', 'Polavaram: Godavari', 'High Court: Amaravati'))
lesson(S + 'economy-and-infrastructure-of-andhra-pradesh', 'Economy of Andhra Pradesh',
 Z('On the map', 'Andhra Pradesh', ['Visakhapatnam: port, steel and navy.', 'Sriharikota: rockets.', 'Anantapur: cars. Krishnapatnam: port.'], 'Visakhapatnam|83.3|17.7|0|l\nSriharikota|80.23|13.72|1|l\nAnantapur|77.6|14.68|2\nKrishnapatnam|80.12|14.25|2|l'),
 K('Farm and sea', '🦐|Shrimp, fish|leader in aquaculture\n🌶️|Chilli|Guntur\n🍚|Rice|Godavari, Krishna deltas\n🥭|Mango|'),
 K('Corridors', '🛤️|Visakhapatnam–Chennai|\n🛤️|Chennai–Bengaluru|'),
 quiz('India’s main rocket launch site is in:', ['Kerala', 'Andhra Pradesh', 'Odisha', 'Tamil Nadu'], 1, 'Satish Dhawan Space Centre, Sriharikota.'),
 remember('Eastern Naval Command: Visakhapatnam', 'Sriharikota: Tirupati district', 'Guntur: chilli', 'Leader in shrimp'))
lesson(S + 'art-culture-and-heritage-of-andhra-pradesh', 'Culture of Andhra Pradesh',
 K('Dance and drama', '💃|Kuchipudi|Siddhendra Yogi\n🥁|Burra Katha|story with drums\n🎎|Tholu Bommalata|leather puppets\n🪵|Kolatam|sticks\n🏞️|Dhimsa|Araku tribes'),
 K('Craft', '🪆|Kondapalli|toys\n🎨|Etikoppaka|lac toys\n🖌️|Kalamkari|Srikalahasti, Machilipatnam\n🥻|Uppada, Venkatagiri|sarees\n🎸|Bobbili|veena'),
 K('Temples and stupas', '🛕|Tirumala|\n🔱|Srisailam|jyotirlinga\n🐂|Lepakshi|hanging pillar, big Nandi\n☸️|Amaravati, Nagarjunakonda|Buddhist'),
 quiz('Kondapalli is famous for:', ['sarees', 'toys', 'veena', 'puppets'], 1, 'They are made of light wood.'),
 remember('Kuchipudi: Krishna district', 'Kalamkari: two styles', 'Lepakshi: hanging pillar', 'Ugadi: Telugu new year'))
lesson(S + 'quick-revision-facts-most-asked', 'Andhra Pradesh: Quick Revision',
 K('First persons', '👤|T. Prakasam|first CM, Andhra State\n👤|N. Sanjiva Reddy|first CM, Andhra Pradesh; later President\n🔥|Alluri Sitarama Raju|Manyam Veerudu\n🎵|Thyagaraja|composed in Telugu'),
 K('First places', '🚀|Sriharikota|\n⚓|Visakhapatnam|\n🛕|Tirumala|\n🏛️|Amaravati|capital, on the Krishna'),
 K('Symbols', '🦌|Blackbuck|animal\n🦜|Rose-ringed parakeet|bird\n🌳|Neem|tree\n🌼|Jasmine|flower'),
 quiz('First Chief Minister of Andhra Pradesh (1956):', ['T. Prakasam', 'N. Sanjiva Reddy', 'B. Gopala Reddy', 'N. T. Rama Rao'], 1, 'Prakasam led Andhra State in 1953.'),
 remember('Prakasam 1953, Sanjiva Reddy 1956', 'Bird: parakeet. Tree: neem', 'Capital: Amaravati', 'Rampa: Alluri'))

S = 'telangana-gk-notes/'
lesson(S + 'telangana-at-a-glance', 'Telangana at a Glance',
 K('Born 2 June 2014', '🏙️|Hyderabad|capital\n⚖️|High Court|since 1 January 2019\n🗺️|No coast|\n🔢|29th state|at that time'),
 bars('Seats', [('Assembly', 119, '119', 'Assembly: 119.'), ('Lok Sabha', 17, '17', 'Lok Sabha: 17.'), ('Rajya Sabha', 7, '7', 'Rajya Sabha: 7.')]),
 K('Symbols', '🐦|Palapitta|Indian roller\n🦌|Jinka|spotted deer\n🌳|Jammi|tree\n🌼|Tangedu|flower'),
 quiz('State bird of Telangana:', ['peacock', 'parakeet', 'Indian roller', 'kingfisher'], 2, 'Palapitta. People look for it on Dasara.'),
 remember('2 June 2014', '119 – 17 – 7', 'Palapitta, Jinka, Jammi, Tangedu', 'High Court 2019'))
lesson(S + 'history-of-telangana', 'History of Telangana',
 T('Rulers', '12th–14th c.|Kakatiyas|Warangal: Rudrama Devi\n1323|Warangal falls|to Delhi\n1518|Qutb Shahis|Golconda\n1591|Charminar|Muhammad Quli\n1687|Aurangzeb|takes Golconda\n1724|Asaf Jahis|the Nizams\n1948|Operation Polo|17 September'),
 K('Buildings', '🏛️|Thousand Pillar Temple|Rudra Deva\n🛕|Ramappa Temple|UNESCO 2021\n🏰|Golconda|\n4️⃣|Charminar|'),
 K('People', '👸|Rudrama Devi|queen of Warangal\n🎓|Osman Ali Khan|Osmania University 1918\n📜|Salar Jung I|reform'),
 quiz('Ramappa Temple was built in the time of the:', ['Satavahanas', 'Kakatiyas', 'Qutb Shahis', 'Nizams'], 1, 'It joined the World Heritage list in 2021.'),
 remember('Kakatiya: Warangal', 'Charminar 1591', 'Ramappa: UNESCO 2021', 'Operation Polo 1948'))
lesson(S + 'peasant-struggle-and-the-movement-for-statehood', 'The Fight for Telangana',
 T('Peasant struggle', '1940|Komaram Bheem dies|Jodeghat: Jal, Jangal, Zameen\n1946|Doddi Komarayya killed|armed struggle begins\n1951|Struggle ends|'),
 T('Statehood', "1956|Gentlemen's Agreement|promises to Telangana\n1969|Students rise|promises broken\n2001|Demand is back|\n2010|Srikrishna report|\n2014|New state|2 June"),
 K('Words', '⛓️|Vetti|forced, free labour\n💧|Jal, Jangal, Zameen|water, forest, land\n👩|Chakali Ilamma|fought for her land'),
 quiz('“Jal, Jangal, Zameen” was the slogan of:', ['Doddi Komarayya', 'Komaram Bheem', 'Ilamma', 'Srikrishna'], 1, 'He was a Gond leader.'),
 remember('Komaram Bheem: Gond', '1946–51: armed struggle', '1969: students', '2014: state'))
lesson(S + 'geography-of-telangana', 'Land of Telangana',
 Z('Rivers and dams', 'Telangana', ['The Godavari is in the north. Sriram Sagar and Kaleshwaram are on it.', 'The Krishna is in the south. Nagarjuna Sagar is on it.', 'Hyderabad is on the Musi.'], 'Sriram Sagar|78.34|18.97|0\nKaleshwaram|79.9|18.81|0|t\nNagarjuna Sagar|79.31|16.57|1|l\nHyderabad|78.47|17.38|2'),
 K('Soil and tigers', '🟥|Chalka|red soil, most common\n⬛|Black soil|north\n🐅|Kawal, Amrabad|tiger reserves'),
 K('Lakes of the Kakatiyas', '💧|Ramappa|\n💧|Pakhal|\n💧|Laknavaram|'),
 quiz('Hyderabad stands on the river:', ['Krishna', 'Musi', 'Godavari', 'Manjira'], 1, 'It joins the Krishna.'),
 remember('Godavari north, Krishna south', 'Musi: Hyderabad', 'Tigers: Kawal, Amrabad', 'Chalka: red soil'))
lesson(S + 'economy-of-telangana', 'Economy of Telangana',
 K('Main things', '⚫|Singareni|coal: state and Centre\n💻|Hyderabad|IT, medicines, vaccines\n🌾|Rice, cotton, maize|\n🟡|Turmeric|Nizamabad\n🔬|ICRISAT|Patancheru'),
 K('GI products', '🥻|Pochampally|ikat\n🪆|Nirmal|toys\n🎨|Cheriyal|scroll painting\n🥈|Karimnagar|silver filigree'),
 quiz('Pochampally is known for:', ['toys', 'ikat cloth', 'silver', 'turmeric'], 1, 'The yarn is dyed before weaving.'),
 remember('Coal: Singareni', 'ICRISAT: dry-land crops', 'Turmeric: Nizamabad', 'Cheriyal: scrolls'))
lesson(S + 'art-and-culture-of-telangana', 'Culture of Telangana',
 K('Festivals', '🌼|Bathukamma|flowers, women\n🏺|Bonalu|Mahakali: pots\n👭|Medaram Jatara|Sammakka Saralamma, every 2 years'),
 K('Art', '⚔️|Perini|dance of warriors\n🥁|Oggu Katha|story in song'),
 K('Words', '🗣️|9 September|Language Day: Kaloji\n🎵|Jaya Jaya He Telangana|Ande Sri'),
 quiz('Sammakka Saralamma Jatara is held once in:', ['1 year', '2 years', '6 years', '12 years'], 1, 'At Medaram, in Mulugu district.'),
 remember('Bathukamma: flowers', 'Bonalu: Mahakali', 'Medaram: every 2 years', 'Perini: warriors'))
