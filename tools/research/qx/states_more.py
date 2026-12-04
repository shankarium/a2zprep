from . import Q
GA, QA, RE, EN = 'General Awareness', 'Quantitative Aptitude', 'Reasoning', 'English'

# ======================================================== Kerala PSC LDC
X = 'KLDC'
G, C, A, E_, M = 'General Knowledge', 'General Knowledge', 'Simple Arithmetic & Mental Ability', 'General English', 'Regional Language (Malayalam)'
Q(X, GA, G, 'Kerala', 'E', 'The state of Kerala was formed on:', ['26 January 1950', '1 November 1956', '15 August 1947', '1 May 1960'], 1, 'Kerala was formed under the States Reorganisation Act; 1 November is celebrated as Kerala Piravi.', '', '1 May 1960 is when Maharashtra and Gujarat were formed.')
Q(X, GA, G, 'Kerala', 'E', 'Which is the longest river in Kerala?', ['Bharathapuzha', 'Pamba', 'Periyar', 'Chaliyar'], 2, 'The Periyar (about 244 km) is the longest; Bharathapuzha is the second longest.', '', '')
Q(X, GA, G, 'Kerala', 'E', 'How many districts does Kerala have?', ['12', '13', '14', '15'], 2, 'Kerala has 14 districts; Kasaragod (1984) was the last formed.', '', '')
Q(X, GA, G, 'Kerala', 'E', 'Silent Valley National Park is in which district?', ['Idukki', 'Wayanad', 'Palakkad', 'Kozhikode'], 2, 'Silent Valley, in the Nilgiri Biosphere Reserve, is in Palakkad district.', '', '')
Q(X, GA, G, 'Kerala', 'E', 'Who was the first Chief Minister of Kerala?', ['Pattom Thanu Pillai', 'E. M. S. Namboodiripad', 'C. Achutha Menon', 'R. Sankar'], 1, 'E. M. S. Namboodiripad headed the first ministry in 1957.', '', '')
Q(X, GA, G, 'Life science and public health', 'E', 'Deficiency of which vitamin causes night blindness?', ['Vitamin A', 'Vitamin B₁', 'Vitamin C', 'Vitamin D'], 0, 'Vitamin A is needed for the visual pigment rhodopsin.', '', '')
Q(X, GA, G, 'Life science and public health', 'E', 'The BCG vaccine protects against:', ['Polio', 'Tuberculosis', 'Measles', 'Tetanus'], 1, 'BCG (Bacillus Calmette–Guérin) is given at birth against tuberculosis.', '', '')
Q(X, GA, G, 'Important laws', 'M', 'Under the RTI Act, 2005, information concerning a person\'s life or liberty must be provided within:', ['24 hours', '48 hours', '30 days', '35 days'], 1, 'Normally 30 days; 48 hours where life or liberty is involved.', '', '35 days applies when the request goes through an Assistant PIO.')
Q(X, GA, G, 'Important laws', 'E', 'The Consumer Protection Act now in force was enacted in:', ['1986', '2005', '2019', '2023'], 2, 'The Consumer Protection Act, 2019 replaced the 1986 Act and created the Central Consumer Protection Authority.', '', '')
Q(X, QA, A, 'Decimals', 'E', '0.5 × 0.05 = ?', ['0.25', '0.025', '0.0025', '2.5'], 1, '5 × 5 = 25 with three decimal places: 0.025.', 'Count the total decimal places.', '')
Q(X, QA, A, 'HCF and LCM', 'E', 'What is the LCM of 15 and 20?', ['5', '30', '60', '300'], 2, '15 = 3 × 5, 20 = 2² × 5. LCM = 2² × 3 × 5 = 60.', '', '')
Q(X, QA, A, 'Percentage', 'E', '30% of 150 + 20% of 75 = ?', ['50', '55', '60', '65'], 2, '45 + 15 = 60.', '', '')
Q(X, RE, A, 'Number series', 'E', 'Find the missing number: 1, 4, 9, 16, ?, 36', ['20', '24', '25', '30'], 2, 'Squares of 1 to 6: 5² = 25.', '', '')
Q(X, EN, E_, 'Plurals', 'E', 'What is the plural of "ox"?', ['oxes', 'oxen', 'oxs', 'oxi'], 1, 'Ox → oxen (irregular plural).', '', '')
Q(X, EN, E_, 'Question tags', 'E', 'Choose the correct question tag: "She is a teacher, ______?"', ['is she', 'isn\'t she', 'doesn\'t she', 'wasn\'t she'], 1, 'Positive statement → negative tag with the same auxiliary.', '', '')
Q(X, EN, E_, 'Synonyms', 'E', 'Choose the synonym of COMMENCE.', ['End', 'Begin', 'Delay', 'Repeat'], 1, 'Commence means begin.', '', '')
Q(X, 'Malayalam', M, 'മലയാള സാഹിത്യം', 'E', '"രമണൻ" എന്ന കൃതിയുടെ രചയിതാവ് ആര്?', ['കുമാരനാശാൻ', 'ചങ്ങമ്പുഴ കൃഷ്ണപിള്ള', 'വള്ളത്തോൾ', 'ഉള്ളൂർ'], 1, '"രമണൻ" (1936) ചങ്ങമ്പുഴ കൃഷ്ണപിള്ളയുടെ പ്രശസ്തമായ വിലാപകാവ്യമാണ്.', '', '')
Q(X, 'Malayalam', M, 'മലയാള സാഹിത്യം', 'E', 'ജ്ഞാനപീഠ പുരസ്കാരം നേടിയ ആദ്യ മലയാളി ആര്?', ['എസ്. കെ. പൊറ്റെക്കാട്', 'തകഴി ശിവശങ്കരപ്പിള്ള', 'ജി. ശങ്കരക്കുറുപ്പ്', 'എം. ടി. വാസുദേവൻ നായർ'], 2, 'ജി. ശങ്കരക്കുറുപ്പിന് "ഓടക്കുഴൽ" എന്ന കൃതിക്ക് 1965-ൽ ആദ്യ ജ്ഞാനപീഠം ലഭിച്ചു.', '', '')
Q(X, 'Malayalam', M, 'മലയാള സാഹിത്യം', 'E', '"ആടുജീവിതം" എന്ന നോവൽ എഴുതിയത് ആര്?', ['ബെന്യാമിൻ', 'എം. മുകുന്ദൻ', 'കെ. ആർ. മീര', 'സുഭാഷ് ചന്ദ്രൻ'], 0, '"ആടുജീവിതം" (2008) ബെന്യാമിന്റെ നോവലാണ്.', '', '')

# ======================================================== TNPSC Group 4
X = 'TNG4'
G, A, T = 'Part A: General Studies', 'Part B: Aptitude and Mental Ability', 'Tamil Eligibility-cum-Scoring Test'
Q(X, GA, G, 'Tamil Nadu socio-political movements', 'E', 'The Self-Respect Movement was started in 1925 by:', ['C. N. Annadurai', 'E. V. Ramasamy (Periyar)', 'K. Kamaraj', 'C. Rajagopalachari'], 1, 'Periyar launched the Self-Respect Movement against caste discrimination.', '', '')
Q(X, GA, G, 'Tamil Nadu history and culture', 'E', 'How many couplets (kurals) does the Thirukkural contain?', ['1,000', '1,133', '1,330', '1,500'], 2, '133 chapters × 10 couplets = 1,330.', '', '')
Q(X, GA, G, 'Tamil Nadu history and culture', 'E', 'The Brihadeeswarar Temple at Thanjavur was built by:', ['Rajendra Chola I', 'Rajaraja Chola I', 'Karikala Chola', 'Narasimhavarman I'], 1, 'Rajaraja Chola I completed it around 1010 CE.', '', 'Rajendra Chola I built Gangaikonda Cholapuram.')
Q(X, GA, G, 'Tamil Nadu history and culture', 'M', 'Madras State was renamed Tamil Nadu in 1969 when the Chief Minister was:', ['K. Kamaraj', 'M. Bhaktavatsalam', 'C. N. Annadurai', 'M. Karunanidhi'], 2, 'The change took effect on 14 January 1969 under C. N. Annadurai.', '', '')
Q(X, GA, G, 'Tamil Nadu history and culture', 'E', 'The Keeladi excavation site is in which district?', ['Madurai', 'Sivaganga', 'Thoothukudi', 'Ramanathapuram'], 1, 'Keeladi, on the Vaigai, lies in Sivaganga district near Madurai.', '', '')
Q(X, GA, G, 'Indian polity', 'E', 'How many Lok Sabha seats does Tamil Nadu have?', ['32', '39', '40', '42'], 1, 'Tamil Nadu has 39 seats; Puducherry has 1 more.', '', '')
Q(X, GA, G, 'Indian polity', 'E', 'The 73rd Constitutional Amendment (1992) relates to:', ['municipalities', 'Panchayati Raj', 'anti-defection', 'GST'], 1, 'It gave constitutional status to Panchayati Raj institutions (Part IX).', '', 'The 74th Amendment relates to municipalities.')
Q(X, GA, G, 'Indian polity', 'E', 'The Governor of a state is appointed by:', ['the Chief Minister', 'the President', 'the Prime Minister', 'the state legislature'], 1, 'Article 155: the President appoints the Governor.', '', '')
Q(X, GA, G, 'Indian polity', 'E', 'Which Article guarantees the right to life and personal liberty?', ['Article 14', 'Article 19', 'Article 21', 'Article 32'], 2, 'Article 21.', '', '')
Q(X, GA, G, 'Tamil Nadu administration', 'E', 'The Chief Minister\'s Breakfast Scheme in Tamil Nadu provides:', ['free breakfast to students in government primary schools', 'subsidised meals in Amma canteens', 'midday meals to college students', 'free rice through ration shops'], 0, 'Launched in 2022, it serves breakfast to students of classes 1–5 in government schools.', '', '')
Q(X, GA, G, 'Tamil Nadu administration', 'M', 'Under the Pudhumai Penn scheme, girl students from government schools who join higher education receive:', ['a free laptop', '₹1,000 a month', 'a one-time ₹50,000', 'free hostel only'], 1, 'Eligible girl students receive ₹1,000 a month until they complete their course.', '', '')
Q(X, GA, G, 'Tamil Nadu administration', 'E', 'In which year was the city of Madras officially renamed Chennai?', ['1969', '1986', '1996', '2001'], 2, 'Madras was renamed Chennai in 1996.', '', '1969 is when the state was renamed.')
Q(X, GA, G, 'General science', 'E', 'The SI unit of electric current is:', ['volt', 'ohm', 'ampere', 'watt'], 2, 'Current is measured in amperes.', '', '')
Q(X, QA, A, 'HCF and LCM', 'E', 'What is the HCF of 24 and 36?', ['6', '8', '12', '72'], 2, '24 = 2³·3, 36 = 2²·3². HCF = 2²·3 = 12.', '', '72 is the LCM.')
Q(X, QA, A, 'Area', 'E', 'What is the area of a square of side 12 cm?', ['48 cm²', '124 cm²', '144 cm²', '24 cm²'], 2, '12 × 12 = 144 cm².', '', '48 cm is the perimeter.')
Q(X, QA, A, 'Simple interest', 'E', 'Find the simple interest on ₹2,000 at 6% a year for 2 years.', ['₹120', '₹240', '₹247.20', '₹260'], 1, '2,000 × 6 × 2 / 100 = ₹240.', '', '')
Q(X, QA, A, 'Average', 'E', 'What is the average of 15, 25 and 35?', ['20', '25', '30', '75'], 1, '75 ÷ 3 = 25.', '', '')
Q(X, 'Tamil', T, 'பொது அறிவு – தமிழ்', 'E', 'தமிழ்நாட்டின் மாநில மரம் எது?', ['ஆலமரம்', 'பனைமரம்', 'வேப்பமரம்', 'தென்னைமரம்'], 1, 'பனைமரம் தமிழ்நாட்டின் மாநில மரமாகும்.', '', '')
Q(X, 'Tamil', T, 'தமிழ் இலக்கியம்', 'E', '"தமிழ்த் தாத்தா" என்று அழைக்கப்படுபவர் யார்?', ['பாரதியார்', 'உ. வே. சாமிநாதையர்', 'திரு. வி. க.', 'மறைமலை அடிகள்'], 1, 'சங்க இலக்கியச் சுவடிகளைத் தேடிப் பதிப்பித்த உ. வே. சாமிநாதையர் "தமிழ்த் தாத்தா" எனப்படுகிறார்.', '', '')

# ======================================================== NDA
X = 'NDA'
M, E_, G = 'Paper I: Mathematics', 'Paper II (GAT): English', 'Paper II (GAT): General Knowledge'
MA, PH = 'Mathematics', 'Physics'
Q(X, MA, M, 'Sets and relations', 'M', 'How many relations are possible on the set A = {1, 2, 3}?', ['9', '64', '512', '8'], 2, 'A × A has 9 elements; every subset is a relation: 2⁹ = 512.', '', '8 is the number of subsets of A itself.')
Q(X, MA, M, 'Logarithms', 'E', 'What is log₂ 32?', ['4', '5', '6', '16'], 1, '2⁵ = 32.', '', '')
Q(X, MA, M, 'Complex numbers', 'E', '(1 + i)² = ?', ['2', '2i', '−2i', '0'], 1, '1 + 2i + i² = 2i.', '', '')
Q(X, MA, M, 'Binomial theorem', 'E', 'What is the sum of the binomial coefficients in the expansion of (1 + x)¹⁰?', ['100', '512', '1,024', '2,048'], 2, 'Put x = 1: 2¹⁰ = 1,024.', '', '')
Q(X, MA, M, 'Trigonometry', 'M', 'What is the value of tan 15°?', ['2 − √3', '2 + √3', '√3 − 1', '1/√3'], 0, 'tan(45° − 30°) = (1 − 1/√3)/(1 + 1/√3) = (√3 − 1)/(√3 + 1) = 2 − √3.', '', '2 + √3 is tan 75°.')
Q(X, MA, M, 'Analytical geometry', 'E', 'What is the perpendicular distance of the point (1, 2) from the line 3x + 4y − 1 = 0?', ['1', '2', '2.2', '10'], 1, '|3 + 8 − 1|/√(9 + 16) = 10/5 = 2.', '', '')
Q(X, MA, M, 'Differential calculus', 'E', 'Evaluate the limit of (x² − 4)/(x − 2) as x → 2.', ['0', '2', '4', 'Does not exist'], 2, '(x − 2)(x + 2)/(x − 2) = x + 2 → 4.', '', '')
Q(X, MA, M, 'Integral calculus', 'E', 'Evaluate ∫ eˣ dx from 0 to 1.', ['e', 'e − 1', '1', 'e + 1'], 1, '[eˣ] from 0 to 1 = e − 1.', '', '')
Q(X, MA, M, 'Probability', 'E', 'Three fair coins are tossed. What is the probability of exactly two heads?', ['1/4', '3/8', '1/2', '1/8'], 1, 'HHT, HTH, THH: 3 of 8 outcomes.', '', '')
Q(X, EN, E_, 'Synonyms', 'E', 'Choose the word closest in meaning to VALOUR.', ['Fear', 'Courage', 'Wealth', 'Wisdom'], 1, 'Valour means great courage, especially in battle.', '', '')
Q(X, EN, E_, 'Antonyms', 'E', 'Choose the word opposite in meaning to HOSTILE.', ['Angry', 'Friendly', 'Unkind', 'Rough'], 1, 'Hostile means unfriendly; friendly is the opposite.', '', '')
Q(X, EN, E_, 'Spotting errors', 'E', 'Find the error: "She gave me (a) / many useful advices (b) / before the interview. (c) / No error (d)"', ['(a)', '(b)', '(c)', '(d)'], 1, '"Advice" is uncountable: "much useful advice" or "many useful pieces of advice".', 'Uncountable: advice, information, furniture, luggage, equipment.', '')
Q(X, EN, E_, 'Prepositions', 'E', 'Fill in the blank: "The soldier was awarded a medal ___ his bravery."', ['of', 'for', 'with', 'on'], 1, 'Awarded "for" an achievement.', '', '')
Q(X, PH, G, 'Physics', 'E', 'Newton\'s first law of motion is also called the law of:', ['acceleration', 'inertia', 'gravitation', 'action and reaction'], 1, 'A body stays at rest or in uniform motion unless acted on by a net force: inertia.', '', '')
Q(X, GA, G, 'History', 'E', 'The Revolt of 1857 began at:', ['Delhi', 'Meerut', 'Kanpur', 'Lucknow'], 1, 'Sepoys at Meerut rose on 10 May 1857 and marched to Delhi.', '', '')
Q(X, GA, G, 'Geography', 'E', 'The ozone layer is found mainly in the:', ['troposphere', 'stratosphere', 'mesosphere', 'thermosphere'], 1, 'Most ozone is in the stratosphere, about 15–35 km up.', '', '')
