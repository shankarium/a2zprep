from . import Q
GA, QA, RE, EN = 'General Awareness', 'Quantitative Aptitude', 'Reasoning', 'English'

# ======================================================== UPSC CSE
X = 'UPSC'
G, C = 'Prelims GS Paper I', 'Prelims Paper II (CSAT)'
OPT = ['1 only', '2 only', 'Both 1 and 2', 'Neither 1 nor 2']
Q(X, GA, G, 'Polity', 'E', 'Consider the following statements about the Rajya Sabha:\n1. It is a permanent body and is not subject to dissolution.\n2. One-third of its members retire every second year.\nWhich of the statements given above is/are correct?', OPT, 2,
  'Article 83(1): the Rajya Sabha is not subject to dissolution, and as nearly as possible one-third of members retire every second year.', '', '')
Q(X, GA, G, 'Polity', 'M', 'Consider the following statements about a Money Bill:\n1. It can be introduced only in the Lok Sabha.\n2. The Rajya Sabha can withhold it for at most 14 days.\nWhich of the statements given above is/are correct?', OPT, 2,
  'Article 109: a Money Bill is introduced only in the Lok Sabha; the Rajya Sabha must return it within 14 days, after which it is deemed passed.', '', '')
Q(X, GA, G, 'Ancient history', 'E', 'Which of the following are Harappan sites?\n1. Lothal\n2. Dholavira\n3. Kalibangan\n4. Sanchi\nSelect the correct answer using the code below.',
  ['1, 2 and 3 only', '1 and 4 only', '2, 3 and 4 only', '1, 2, 3 and 4'], 0, 'Lothal and Dholavira (Gujarat) and Kalibangan (Rajasthan) are Harappan. Sanchi is a Mauryan-era Buddhist stupa site.', '', '')
Q(X, GA, G, 'Geography', 'E', 'Consider the following statements:\n1. The Western Ghats are a UNESCO World Heritage Site.\n2. Anamudi is the highest peak of the Western Ghats.\nWhich of the statements given above is/are correct?', OPT, 2,
  'The Western Ghats were inscribed in 2012. Anamudi (2,695 m) is their highest peak.', '', '')
Q(X, GA, G, 'Environment', 'E', 'The Ramsar Convention is concerned with the conservation of:', ['migratory birds', 'wetlands', 'endangered plants', 'the ozone layer'], 1,
  'The 1971 Ramsar Convention covers wetlands of international importance.', '', 'The ozone layer is covered by the Montreal Protocol.')
Q(X, GA, G, 'Polity', 'M', 'Consider the following statements about Fundamental Duties:\n1. They are enforceable by courts in the same way as Fundamental Rights.\n2. They were added on the recommendation of the Swaran Singh Committee.\nWhich of the statements given above is/are correct?', OPT, 1,
  'Fundamental Duties (Article 51A, added by the 42nd Amendment) followed the Swaran Singh Committee\'s report. They are not directly enforceable by courts.', '', '')
Q(X, GA, G, 'Economy', 'M', 'Which of the following actions by the RBI would increase the money supply in the economy?', ['Raising the Cash Reserve Ratio', 'Selling government securities in the open market', 'Buying government securities in the open market', 'Raising the repo rate'], 2,
  'When the RBI buys securities it pays banks, adding liquidity. The other three drain liquidity.', '', '')
Q(X, GA, G, 'Economy', 'M', 'Consider the following statements about GST:\n1. IGST is levied on inter-state supplies.\n2. Decisions of the GST Council need a majority of at least three-fourths of the weighted votes of members present and voting.\nWhich of the statements given above is/are correct?', OPT, 2,
  'IGST applies to inter-state supplies and imports. Under Article 279A, decisions need a three-fourths weighted majority (Centre one-third, states two-thirds of the vote).', '', '')
Q(X, GA, G, 'Environment', 'M', 'Parts of how many of the world\'s recognised biodiversity hotspots lie in India?', ['Two', 'Three', 'Four', 'Five'], 2,
  'The Himalaya, Indo-Burma, the Western Ghats and Sri Lanka, and Sundaland (the Nicobar Islands).', '', '')
Q(X, GA, G, 'Modern history', 'E', 'The Permanent Settlement of land revenue in Bengal (1793) was introduced by:', ['Warren Hastings', 'Lord Cornwallis', 'Lord Wellesley', 'Lord Dalhousie'], 1,
  'Lord Cornwallis fixed revenue permanently with zamindars in 1793.', '', '')
Q(X, GA, G, 'Society and culture', 'M', 'Consider the following pairs (Tribe – State):\n1. Toda – Tamil Nadu\n2. Apatani – Arunachal Pradesh\n3. Khasi – Mizoram\nHow many of the above pairs are correctly matched?', ['Only one', 'Only two', 'All three', 'None'], 1,
  'Toda (Nilgiris, Tamil Nadu) and Apatani (Ziro valley, Arunachal Pradesh) are correct. The Khasi live mainly in Meghalaya.', '', '')
Q(X, QA, C, 'Number system', 'M', 'A number leaves remainder 4 when divided by 6. What remainder does its square leave when divided by 6?', ['2', '4', '0', '1'], 1, 'n = 6k + 4, so n² ≡ 16 ≡ 4 (mod 6).', 'Square the remainder and reduce.', '')
Q(X, RE, C, 'Logical reasoning', 'E', 'If the day after tomorrow is Sunday, what was the day before yesterday?', ['Wednesday', 'Thursday', 'Tuesday', 'Friday'], 0, 'Day after tomorrow Sunday → today Friday → day before yesterday Wednesday.', '', '')
Q(X, QA, C, 'Percentage', 'E', 'A town\'s population of 1,00,000 grows by 10% each year. What will it be after 2 years?', ['1,20,000', '1,21,000', '1,10,000', '1,22,100'], 1, '1,00,000 × 1.1 × 1.1 = 1,21,000.', '', '1,20,000 ignores compounding.')

# ======================================================== CTET
X = 'CTET'
CD, MP, EV, LP = 'Child Development and Pedagogy', 'Mathematics (Pedagogy)', 'Environmental Studies (Pedagogy)', 'Language I and Language II (Pedagogy)'
CDP = 'Child Development & Pedagogy'
Q(X, CDP, CD, 'Piaget', 'E', 'A child can understand that the amount of water stays the same when poured into a taller glass, but cannot yet reason about abstract ideas. According to Piaget, the child is in the:', ['sensorimotor stage', 'pre-operational stage', 'concrete operational stage', 'formal operational stage'], 2,
  'Conservation is achieved in the concrete operational stage (about 7–11 years); abstract reasoning comes in the formal operational stage.', '', '')
Q(X, CDP, CD, 'Vygotsky', 'E', 'The gap between what a learner can do alone and what she can do with help from a more capable person is called:', ['scaffolding', 'zone of proximal development', 'assimilation', 'schema'], 1,
  'Vygotsky called this the zone of proximal development (ZPD). Scaffolding is the support given within it.', '', '')
Q(X, CDP, CD, 'Kohlberg', 'E', 'A child says, "I will not steal because I will be punished." According to Kohlberg, this reasoning is at the:', ['pre-conventional level', 'conventional level', 'post-conventional level', 'formal operational level'], 0,
  'Avoiding punishment is Stage 1 of the pre-conventional level.', '', 'Formal operational is a Piagetian stage, not Kohlberg\'s.')
Q(X, CDP, CD, 'Inclusive education', 'E', 'Inclusive education means:', ['separate schools for children with disabilities', 'educating children with diverse needs together in regular classrooms with suitable support', 'admitting only high achievers', 'teaching only in the mother tongue'], 1,
  'Inclusion adapts the regular classroom so that all children, including those with special needs, learn together.', '', '')
Q(X, CDP, CD, 'Assessment', 'E', 'Formative assessment is best described as:', ['assessment of learning at the end of a term', 'assessment for learning, carried out during teaching to guide it', 'a board examination', 'ranking students by marks'], 1,
  'Formative assessment is ongoing and gives feedback to improve learning.', '', 'Option A describes summative assessment.')
Q(X, CDP, CD, 'RTE Act', 'E', 'The Right of Children to Free and Compulsory Education Act, 2009 covers children aged:', ['3 to 10 years', '5 to 12 years', '6 to 14 years', '6 to 18 years'], 2, 'It gives effect to Article 21A for children aged 6 to 14.', '', '')
Q(X, 'Mathematics', MP, 'Mathematics pedagogy', 'E', 'A Class 1 teacher uses beads and bottle caps to teach addition. This mainly helps children to:', ['memorise addition tables', 'build the concept through concrete experience before symbols', 'finish the syllabus faster', 'prepare for competitive exams'], 1,
  'Young children move from concrete objects to pictures to abstract symbols.', 'Concrete → pictorial → abstract.', '')
Q(X, 'Mathematics', MP, 'Van Hiele levels', 'M', 'According to the van Hiele model of geometric thinking, the first level is:', ['analysis', 'visualisation (recognition)', 'informal deduction', 'rigour'], 1,
  'At level 0 (visualisation) children recognise shapes by their overall appearance.', '', '')
Q(X, GA, EV, 'EVS pedagogy', 'E', 'At the primary level, EVS as recommended by NCF 2005 integrates:', ['only science', 'science, social science and environmental education', 'mathematics and language', 'history and civics only'], 1,
  'EVS for Classes 3–5 combines concepts from science, social science and environmental education around themes from the child\'s life.', '', '')
Q(X, EN, LP, 'Language pedagogy', 'E', 'In a multilingual classroom, the teacher should treat children\'s home languages as:', ['a barrier to learning English', 'a resource for learning', 'something to be banned in class', 'irrelevant'], 1,
  'NCF 2005 recommends using multilingualism as a resource.', '', '')
Q(X, EN, LP, 'Language pedagogy', 'M', 'The whole language approach to teaching reading emphasises:', ['drilling letter sounds in isolation', 'reading for meaning using real texts in context', 'copying sentences from the board', 'memorising spellings'], 1,
  'Whole language treats language as meaningful communication and uses authentic texts.', '', 'Isolated sound drills are a phonics-only approach.')
Q(X, CDP, CD, 'Multiple intelligences', 'E', 'In Gardner\'s theory, a child who understands her own feelings and motives well shows strong:', ['interpersonal intelligence', 'intrapersonal intelligence', 'naturalistic intelligence', 'logical-mathematical intelligence'], 1,
  'Intrapersonal intelligence is self-understanding; interpersonal is understanding others.', '', '')

# ======================================================== SSC CPO
X = 'CPO'
R, G, Qn, E_ = 'General Intelligence & Reasoning', 'General Knowledge & General Awareness', 'Quantitative Aptitude', 'English Comprehension'
Q(X, RE, R, 'Analogy', 'E', '8 : 64 :: 11 : ?', ['111', '121', '132', '88'], 1, 'The second number is the square of the first: 11² = 121.', '', '')
Q(X, RE, R, 'Classification', 'E', 'Find the odd one out: Inspector, Constable, Sub-Inspector, Judge', ['Inspector', 'Constable', 'Sub-Inspector', 'Judge'], 3, 'The other three are police ranks; a judge belongs to the judiciary.', '', '')
Q(X, QA, Qn, 'Algebra', 'E', 'The sum of two numbers is 50 and their difference is 10. What is their product?', ['400', '500', '600', '625'], 2, 'Numbers are 30 and 20; product 600.', '', '')
Q(X, QA, Qn, 'Trigonometry', 'E', 'If tan θ = 3/4 and θ is acute, what is sin θ?', ['3/4', '3/5', '4/5', '5/3'], 1, 'Opposite 3, adjacent 4, hypotenuse 5: sin θ = 3/5.', '', '')
Q(X, QA, Qn, 'Geometry', 'E', 'What is each exterior angle of a regular octagon?', ['36°', '40°', '45°', '135°'], 2, '360° ÷ 8 = 45°.', '', '135° is the interior angle.')
Q(X, GA, G, 'Police and security', 'E', 'The Border Security Force was raised in:', ['1947', '1962', '1965', '1971'], 2, 'The BSF was raised on 1 December 1965 after the 1965 war.', '', '')
Q(X, GA, G, 'Police and security', 'E', 'The Sardar Vallabhbhai Patel National Police Academy, which trains IPS officers, is in:', ['Mussoorie', 'Hyderabad', 'Dehradun', 'New Delhi'], 1, 'It is in Hyderabad.', '', 'Mussoorie has the LBSNAA for IAS officers.')
Q(X, EN, E_, 'Synonyms', 'E', 'Choose the synonym of VIGILANT.', ['Careless', 'Watchful', 'Sleepy', 'Brave'], 1, 'Vigilant means keeping careful watch.', '', '')
Q(X, EN, E_, 'One-word substitution', 'E', 'The killing of one\'s own father is called:', ['matricide', 'patricide', 'homicide', 'genocide'], 1, 'Patricide = killing one\'s father; matricide = mother.', '', '')

# ======================================================== SSC CGL
X = 'CGL'
R, G, Qn, E_ = 'General Intelligence & Reasoning', 'General Awareness', 'Quantitative Aptitude', 'English Comprehension'
Q(X, QA, Qn, 'Algebra', 'M', 'If x = √3 + √2, what is x + 1/x?', ['2√2', '2√3', '2', '√3'], 1, '1/x = √3 − √2 (rationalise). x + 1/x = 2√3.', '', '')
Q(X, QA, Qn, 'Geometry', 'M', 'What is the circumradius of an equilateral triangle of side 6√3 cm?', ['3 cm', '6 cm', '6√3 cm', '9 cm'], 1, 'R = a/√3 = 6√3/√3 = 6 cm.', 'Equilateral triangle: R = a/√3, r = a/(2√3).', '3 cm is the inradius.')
Q(X, QA, Qn, 'Statistics', 'E', 'What is the mean of the first 10 natural numbers?', ['5', '5.5', '6', '55'], 1, '55 ÷ 10 = 5.5.', '', '')
Q(X, RE, R, 'Dictionary order', 'E', 'Arrange in dictionary order: 1. Gaze 2. Gauge 3. Gather 4. Garden', ['4, 3, 2, 1', '3, 4, 2, 1', '4, 2, 3, 1', '2, 4, 3, 1'], 0, 'Garden (gar), Gather (gat), Gauge (gau), Gaze (gaz).', '', '')
Q(X, GA, G, 'Polity', 'E', 'Which Article of the Constitution provides for the Comptroller and Auditor General of India?', ['Article 76', 'Article 148', 'Article 280', 'Article 324'], 1, 'Article 148. (76: Attorney General; 280: Finance Commission; 324: Election Commission.)', '', '')
Q(X, EN, E_, 'Idioms', 'E', 'What does "to beat about the bush" mean?', ['To work hard', 'To avoid coming to the point', 'To search a garden', 'To defeat someone'], 1, 'It means talking around a subject without getting to the point.', '', '')
Q(X, EN, E_, 'Spelling', 'E', 'Choose the correctly spelt word.', ['Concientious', 'Conscientious', 'Conscientous', 'Consciencious'], 1, 'Conscientious (con-sci-en-tious).', '', '')

# ======================================================== UGC NET
X = 'UGCNET'
P1 = 'Paper I: Teaching and Research Aptitude'
TR = 'Teaching & Research Aptitude'
Q(X, TR, P1, 'Research aptitude', 'E', 'A hypothesis stating that there is no relationship between two variables is called a:', ['research hypothesis', 'null hypothesis', 'directional hypothesis', 'alternative hypothesis'], 1, 'The null hypothesis (H₀) assumes no effect or relationship and is what statistical tests try to reject.', '', '')
Q(X, TR, P1, 'Teaching aptitude', 'E', 'Which of these is a learner-centred method of teaching?', ['Lecture method', 'Project method', 'Dictation of notes', 'Demonstration by the teacher only'], 1, 'In the project method learners plan and carry out a task themselves.', '', '')
Q(X, TR, P1, 'Communication', 'E', 'In communication, "noise" refers to:', ['only loud sounds', 'anything that distorts or interferes with the message', 'the sender\'s voice', 'feedback from the receiver'], 1, 'Noise can be physical, psychological, semantic or technical.', '', '')
Q(X, TR, P1, 'Higher education system', 'M', 'NEP 2020 aims to raise the gross enrolment ratio in higher education (including vocational) to:', ['35% by 2030', '50% by 2035', '60% by 2040', '100% by 2030'], 1, 'NEP 2020 targets a GER of 50% by 2035.', '', '100% by 2030 is its target for school education (preschool to secondary).')
Q(X, TR, P1, 'ICT', 'E', 'SWAYAM is:', ['a search engine', 'India\'s national platform for free online courses (MOOCs)', 'a student loan scheme', 'a university ranking'], 1, 'SWAYAM, run by the Ministry of Education, hosts online courses from school to postgraduate level.', '', '')

# ======================================================== Delhi Police Constable
X = 'DPC'
G = 'General Knowledge / Current Affairs'
Q(X, GA, G, 'Delhi GK', 'E', 'The motto of the Delhi Police is:', ['Satyameva Jayate', 'Shanti Seva Nyaya', 'Service Before Self', 'Sham No Varunah'], 1, '"Shanti, Seva, Nyaya" means peace, service, justice.', '', '')
Q(X, GA, G, 'Delhi GK', 'M', 'Delhi was given the status of the National Capital Territory with a Legislative Assembly by the:', ['42nd Amendment', '61st Amendment', '69th Amendment', '73rd Amendment'], 2, 'The 69th Amendment (1991) inserted Article 239AA.', '', '')

X = 'UPSC'
Q(X, GA, 'Prelims GS Paper I', 'Ancient history', 'M', 'Consider the following statements about Ashoka\'s edicts:\n1. Most of them are written in Prakrit in the Brahmi script.\n2. The Kalinga war is described in Major Rock Edict XIII.\nWhich of the statements given above is/are correct?', ['1 only', '2 only', 'Both 1 and 2', 'Neither 1 nor 2'], 2,
  'Most edicts use Prakrit in Brahmi (some in Kharosthi, Greek and Aramaic in the north-west). Rock Edict XIII records Ashoka\'s remorse after Kalinga.', '', '')
