"""One-off generator for the KTET and Kerala SET mock pools. Writes ktet_cdp.txt, ktet_mal.txt, kset_gk.txt, kset_ta.txt."""
import os
H = os.path.dirname(os.path.abspath(__file__))
PIA, VYG, KOH, CCE, INC, HOW, COG, KER, EVAL, ADO, MALP = ("Piaget's Theory of Cognitive Development", "Vygotsky's Socio-cultural Theory", "Kohlberg's Theory of Moral Development",
    'Assessment for Learning: CCE and School-Based Assessment', 'Inclusive Education: Concept, Laws and Classroom Practice', 'How Children Think and Learn; Why Children Fail',
    'Cognition, Emotions, Motivation and Factors in Learning', "Kerala's Approach to Teaching: Constructivism, Critical Pedagogy and Issue-Based Learning",
    'Continuous Evaluation, Learning Outcomes and Portfolios in Kerala Schools', 'Adolescent Learners and Teacher Aptitude (Categories III and IV)', 'Teaching Malayalam: Language Pedagogy for KTET')
DEV, HER, SOC, LD = 'Concept and Principles of Development', 'Heredity and Environment', 'Socialisation: Family, Teachers and Peers', 'Children with Learning Difficulties, Impairments and Special Abilities'
# (question, [A, B, C, D], answer letter, explanation, ref)
KTET_CDP = [
 ('Development proceeds from head to toe. This principle is called…', ['proximodistal', 'cephalocaudal', 'general to specific', 'continuity'], 'B', 'Cephalocaudal: head first, then trunk and legs. Proximodistal is centre outwards.', DEV),
 ('Which statement about development is correct?', ['It is continuous and follows a predictable sequence', 'It stops at puberty', 'All children develop at exactly the same rate', 'It depends only on heredity'], 'A', 'The sequence is predictable; the rate differs between children.', DEV),
 ('Identical twins brought up in different homes are studied to understand…', ['the relative roles of heredity and environment', 'only nutrition', 'only intelligence tests', 'school discipline'], 'A', 'Same genes, different environments.', HER),
 ('The first and most important agency of socialisation is the…', ['family', 'school', 'media', 'peer group'], 'A', 'Children learn language, values and habits at home first.', SOC),
 ('A Class 2 child believes a tall thin glass holds more juice than a short wide one with the same amount. She has not yet acquired…', ['conservation', 'object permanence', 'abstract reasoning', 'seriation of words'], 'A', 'Conservation comes in the concrete operational stage.', PIA),
 ('According to Piaget, the process of fitting new information into existing schemas is…', ['assimilation', 'accommodation', 'equilibration', 'adaptation of the teacher'], 'A', 'Accommodation is changing the schema itself.', PIA),
 ('Vygotsky believed that language in young children first develops as…', ['a social tool, later becoming inner speech', 'private thought, later social', 'a purely inborn ability', 'a result of reinforcement only'], 'A', 'Private speech guides thinking and becomes inner speech.', VYG),
 ('Peer tutoring in mixed-ability groups is supported mainly by…', ['Vygotsky’s idea of the more knowledgeable other', 'Pavlov’s conditioning', 'Skinner’s programmed learning', 'Thorndike’s law of exercise'], 'A', 'A more able peer can scaffold learning in the ZPD.', VYG),
 ('“I will follow the rule because everyone expects good children to do so.” This is Kohlberg’s…', ['good boy–good girl orientation (conventional level)', 'punishment orientation', 'social contract orientation', 'universal ethical principles'], 'A', 'Stage 3, at the conventional level.', KOH),
 ('Kerala’s curriculum revision from 1997 was based mainly on…', ['constructivism and activity-based learning', 'behaviourism', 'rote memorisation', 'the lecture method'], 'A', 'Learner-centred, activity-based and process-oriented pedagogy.', KER),
 ('Which statement best fits critical pedagogy?', ['Learners are encouraged to question social practices and beliefs', 'Learners accept the textbook without question', 'Only the teacher asks questions', 'Learning is limited to facts'], 'A', 'It aims at critical consciousness.', KER),
 ('The Kerala Curriculum Framework 2007 drew upon…', ['the National Curriculum Framework 2005', 'NEP 2020', 'the Kothari Commission only', 'the Macaulay Minute'], 'A', 'KCF 2007 built on NCF 2005.', KER),
 ('An issue-based approach to curriculum means that…', ['lessons are connected to social issues faced by the community', 'only exam issues are discussed', 'issues are avoided in class', 'textbooks contain no activities'], 'A', 'Issues are the backbone of learning material.', KER),
 ('In Kerala classrooms, a portfolio is used to…', ['track a learner’s progress through samples of work', 'record fees paid', 'rank students', 'list teachers’ duties'], 'A', 'It shows growth over time.', EVAL),
 ('Which is a tool of continuous assessment?', ['observation of children during group work', 'only the annual exam', 'class rank lists', 'attendance alone'], 'A', 'Assessment is woven into daily learning.', EVAL),
 ('Assessment that tells the teacher where children need help before the next lesson is…', ['formative', 'summative', 'placement', 'external'], 'A', 'It forms the next steps.', CCE),
 ('A child with dyslexia mainly has difficulty in…', ['reading', 'calculating', 'walking', 'hearing'], 'A', 'Dyscalculia is with numbers.', LD),
 ('Inclusive education means…', ['all children learn together, with support for diverse needs', 'separate schools for children with disabilities', 'only gifted children are taught', 'children are grouped by caste'], 'A', 'Adapt the system to the child, not the child to the system.', INC),
 ('A gifted child gets bored in class. The teacher should…', ['give enrichment tasks and challenges', 'make him sit quietly', 'move him to a lower class', 'ignore him'], 'A', 'Enrichment keeps gifted learners engaged.', LD),
 ('Children fail in school mainly when…', ['teaching does not connect with how they think and live', 'they are naturally incapable', 'they come from villages', 'they ask too many questions'], 'A', 'Failure often reflects the system, not the child.', HOW),
 ('Which of these helps children learn most effectively?', ['active engagement and discussion', 'copying notes', 'fear of the teacher', 'long lectures'], 'A', 'Children construct knowledge actively.', HOW),
 ('Emotions and learning are…', ['closely linked: anxiety reduces learning', 'unrelated', 'linked only in adults', 'linked only in sports'], 'A', 'A safe, warm classroom helps learning.', COG),
 ('Learning by observing and imitating a model was studied by…', ['Albert Bandura', 'Ivan Pavlov', 'Jean Piaget', 'Lev Vygotsky'], 'A', 'Social learning theory (the Bobo doll experiment).', COG),
 ('During adolescence, the strongest influence on behaviour often comes from…', ['peers', 'grandparents', 'the textbook', 'the head teacher only'], 'A', 'Peer acceptance matters greatly to adolescents.', ADO),
 ('A Class 9 student keeps disturbing the class. The best first step is to…', ['talk to the student privately to understand the cause', 'send him out of class every day', 'insult him before the class', 'complain to the police'], 'A', 'Address the cause with respect.', ADO),
 ('Discovery learning is associated with…', ['Jerome Bruner', 'Edward Thorndike', 'Ivan Pavlov', 'B. F. Skinner'], 'A', 'Learners find principles through exploration.', ADO),
 ('Skinner’s principle that rewarded behaviour is repeated is called…', ['operant conditioning', 'classical conditioning', 'insight learning', 'imprinting'], 'A', 'Reinforcement strengthens a response.', ADO),
 ('In the discourse-oriented approach to language, a “discourse” is…', ['a meaningful piece of language like a conversation, letter or story', 'a list of spellings', 'a grammar rule', 'a single letter'], 'A', 'Children produce and enjoy whole discourses.', MALP),
 ('The best way to correct a young child’s spoken error is to…', ['repeat the sentence correctly in reply', 'stop the child and scold', 'make the child write it ten times', 'ignore the child completely'], 'A', 'Modelling the correct form keeps the child confident.', MALP),
 ('The mother tongue in the early classes should be treated as…', ['a resource for learning', 'a barrier', 'something to be banned', 'only for home use'], 'A', 'Home language helps children understand concepts and learn other languages.', MALP),
]
MCW, MSY, MGN, MID, MLT = 'Malayalam: Correct Word Forms and Sentence Errors', 'Malayalam: Synonyms and Antonyms', 'Malayalam: Gender, Number and Joining of Words', 'Malayalam: Idioms, Proverbs and Translation', 'Malayalam: Literature Basics'
KTET_MAL = [
 ('ശരിയായ രൂപം ഏത്?', ['പ്രവർത്തി', 'പ്രവ്രത്തി', 'പ്രവൃത്തി', 'പ്രവിർത്തി'], 'C', 'The correct form is പ്രവൃത്തി (work).', MCW),
 ('ശരിയായ പദം ഏത്?', ['അസ്തമനം', 'അസ്തമയം', 'അസ്ഥമയം', 'അസ്തമിയം'], 'B', 'The correct form is അസ്തമയം (sunset).', MCW),
 ('ശരിയായ പദം തിരഞ്ഞെടുക്കുക:', ['ഐകമത്യം', 'ഐക്കമത്യം', 'ഐക്യമത്യം', 'ഏകമത്യം'], 'A', 'The correct form is ഐകമത്യം (unity).', MCW),
 ('ശരിയായ രൂപം ഏത്?', ['അഭിനന്ദനം', 'അഭിനന്തനം', 'അഭിന്ദനം', 'അഭിനന്ദണം'], 'A', 'അഭിനന്ദനം (congratulation) is correct.', MCW),
 ('‘സൂര്യൻ’ എന്ന പദത്തിന്റെ പര്യായം ഏത്?', ['ആദിത്യൻ', 'ചന്ദ്രൻ', 'ഇന്ദു', 'ശശി'], 'A', 'ആദിത്യൻ means the sun; the others mean the moon.', MSY),
 ('‘ജലം’ എന്ന പദത്തിന്റെ പര്യായം അല്ലാത്തത് ഏത്?', ['വാരി', 'നീരം', 'സലിലം', 'അനലൻ'], 'D', 'അനലൻ means fire; the others mean water.', MSY),
 ('‘സന്തോഷം’ എന്നതിന്റെ വിപരീതപദം:', ['ആഹ്ലാദം', 'ദുഃഖം', 'ആനന്ദം', 'ഹർഷം'], 'B', 'ദുഃഖം (sorrow) is the opposite of joy.', MSY),
 ('‘ഉദയം’ എന്നതിന്റെ വിപരീതപദം:', ['അസ്തമയം', 'പ്രഭാതം', 'ഉച്ച', 'ആരംഭം'], 'A', 'Rise vs set.', MSY),
 ('‘അറിവ്’ എന്നതിന്റെ വിപരീതപദം:', ['അജ്ഞത', 'ജ്ഞാനം', 'വിദ്യ', 'ബോധം'], 'A', 'അജ്ഞത means ignorance.', MSY),
 ('‘അധ്യാപകൻ’ എന്ന പദത്തിന്റെ സ്ത്രീലിംഗം:', ['അധ്യാപിക', 'അധ്യാപകി', 'അധ്യാപനി', 'അധ്യാപകത്തി'], 'A', 'അധ്യാപിക is the feminine form.', MGN),
 ('‘കവി’ എന്ന പദത്തിന്റെ സ്ത്രീലിംഗം:', ['കവയിത്രി', 'കവിനി', 'കവിത', 'കവിയത്തി'], 'A', 'കവയിത്രി means a woman poet.', MGN),
 ('‘മരം + കൾ’ ചേർത്തെഴുതുമ്പോൾ:', ['മരങ്ങൾ', 'മരംകൾ', 'മരക്കൾ', 'മരമുകൾ'], 'A', 'The plural is മരങ്ങൾ.', MGN),
 ('‘ചെന്താമര’ പിരിച്ചെഴുതുന്നത്:', ['ചെം + താമര', 'ചെന്ത് + ആമര', 'ചെ + താമര', 'ചെൻ + താമര'], 'A', 'ചെം (red) + താമര (lotus).', MGN),
 ('‘ആദി’ എന്നതിന്റെ വിപരീതപദം:', ['അന്ത്യം', 'ആരംഭം', 'മധ്യം', 'പ്രഥമം'], 'A', 'ആദി (beginning) vs അന്ത്യം (end).', MSY),
 ('‘കാക്കയ്ക്കും തൻകുഞ്ഞ് പൊൻകുഞ്ഞ്’ എന്ന ചൊല്ലിന്റെ അർഥം:', ['എല്ലാവർക്കും സ്വന്തം മക്കൾ ഏറ്റവും പ്രിയപ്പെട്ടവർ', 'കാക്ക സ്വർണം ശേഖരിക്കും', 'കുഞ്ഞുങ്ങൾ എപ്പോഴും സുന്ദരരാണ്', 'പക്ഷികൾ ബുദ്ധിയുള്ളവയാണ്'], 'A', 'Every parent sees their own child as precious.', MID),
 ('‘അണ്ണാൻ കുഞ്ഞും തന്നാലായത്’ എന്ന ചൊല്ല് സൂചിപ്പിക്കുന്നത്:', ['ഓരോരുത്തരും കഴിയുന്ന സഹായം ചെയ്യണം', 'അണ്ണാൻ വേഗം ഓടും', 'ചെറിയവർക്ക് ഒന്നും ചെയ്യാനാവില്ല', 'സഹായം ആവശ്യമില്ല'], 'A', 'Even the small squirrel helps as it can (from the Ramayana bridge story).', MID),
 ('‘Honesty is the best policy’ എന്നതിന്റെ ഉചിതമായ മലയാള പരിഭാഷ:', ['സത്യസന്ധതയാണ് ഏറ്റവും നല്ല നയം', 'നയമാണ് ഏറ്റവും നല്ല സത്യം', 'സത്യം പറഞ്ഞാൽ നയം', 'നല്ല നയം സത്യമല്ല'], 'A', 'A direct, natural rendering.', MID),
 ('‘കാക്ക കുളിച്ചാൽ കൊക്കാകുമോ’ എന്ന ചൊല്ലിന്റെ ആശയം:', ['സ്വഭാവം പുറംമാറ്റത്താൽ മാറില്ല', 'കാക്ക കുളിക്കാറില്ല', 'കൊക്ക് കാക്കയേക്കാൾ വലുതാണ്', 'കുളി ആരോഗ്യത്തിന് നല്ലതാണ്'], 'A', 'Outward change does not change one’s nature.', MID),
 ('‘ആധുനിക മലയാള ഭാഷയുടെ പിതാവ്’ എന്നറിയപ്പെടുന്നത്:', ['തുഞ്ചത്ത് എഴുത്തച്ഛൻ', 'കുഞ്ചൻ നമ്പ്യാർ', 'കുമാരനാശാൻ', 'ചെറുശ്ശേരി'], 'A', 'Thunchath Ezhuthachan (Adhyatma Ramayanam Kilippattu).', MLT),
 ('ഓട്ടൻതുള്ളൽ എന്ന കലാരൂപത്തിന്റെ ഉപജ്ഞാതാവ്:', ['കുഞ്ചൻ നമ്പ്യാർ', 'വള്ളത്തോൾ', 'ഉള്ളൂർ', 'എഴുത്തച്ഛൻ'], 'A', 'Kunchan Nambiar created Ottan Thullal.', MLT),
 ('‘വീണപൂവ്’ എഴുതിയത്:', ['കുമാരനാശാൻ', 'ഉള്ളൂർ', 'വള്ളത്തോൾ', 'ചങ്ങമ്പുഴ'], 'A', 'Kumaran Asan’s Veenapoovu (1907).', MLT),
 ('ആദ്യ ജ്ഞാനപീഠം നേടിയ മലയാള കൃതി ‘ഓടക്കുഴൽ’ എഴുതിയത്:', ['ജി. ശങ്കരക്കുറുപ്പ്', 'എസ്. കെ. പൊറ്റെക്കാട്ട്', 'തകഴി', 'എം. ടി. വാസുദേവൻ നായർ'], 'A', 'G. Sankara Kurup won the first Jnanpith Award (1965).', MLT),
 ('‘രണ്ടിടങ്ങഴി’ എന്ന നോവൽ എഴുതിയത്:', ['തകഴി ശിവശങ്കരപ്പിള്ള', 'വൈക്കം മുഹമ്മദ് ബഷീർ', 'ഒ. വി. വിജയൻ', 'എം. മുകുന്ദൻ'], 'A', 'Thakazhi Sivasankara Pillai.', MLT),
 ('‘ബാല്യകാലസഖി’ എഴുതിയത്:', ['വൈക്കം മുഹമ്മദ് ബഷീർ', 'തകഴി', 'ഉറൂബ്', 'കേശവദേവ്'], 'A', 'Vaikom Muhammad Basheer.', MLT),
 ('കുട്ടികളുടെ ഭാഷാപഠനത്തിൽ ആദ്യം വികസിക്കുന്ന ശേഷി:', ['ശ്രവണം', 'ലേഖനം', 'വായന', 'വ്യാകരണം'], 'A', 'Listening develops first (LSRW).', MALP),
 ('ഭാഷാക്ലാസിൽ കുട്ടി തെറ്റായി ഉച്ചരിച്ചാൽ അധ്യാപിക ചെയ്യേണ്ടത്:', ['ശരിയായ രൂപം സ്വാഭാവികമായി ആവർത്തിച്ച് മാതൃക കാണിക്കുക', 'കുട്ടിയെ ശകാരിക്കുക', 'ക്ലാസിൽ നിന്ന് പുറത്താക്കുക', 'മാർക്ക് കുറയ്ക്കുക'], 'A', 'Modelling the correct form without shaming.', MALP),
 ('വ്യാകരണം പഠിപ്പിക്കാൻ ഏറ്റവും ഉചിതമായ രീതി:', ['സന്ദർഭത്തിലൂടെ, പാഠങ്ങളിൽ നിന്ന്', 'നിയമങ്ങൾ മാത്രം കാണാപ്പാഠമാക്കൽ', 'വായനക്ക് മുമ്പ് നിർവചനങ്ങൾ', 'ഉയർന്ന ക്ലാസുകളിൽ മാത്രം'], 'A', 'Grammar in context.', MALP),
 ('‘സംവാദം, കത്ത്, കഥ, വിവരണം’ എന്നിവ ഭാഷാക്ലാസിൽ അറിയപ്പെടുന്നത്:', ['വ്യവഹാരരൂപങ്ങൾ', 'അക്ഷരങ്ങൾ', 'സന്ധികൾ', 'സമാസങ്ങൾ'], 'A', 'They are discourse forms (വ്യവഹാരരൂപങ്ങൾ).', MALP),
 ('മാതൃഭാഷയിലുള്ള പഠനം കുട്ടികളെ സഹായിക്കുന്നത്:', ['ആശയങ്ങൾ എളുപ്പത്തിൽ മനസ്സിലാക്കാൻ', 'മറ്റു ഭാഷകൾ മറക്കാൻ', 'പരീക്ഷ ഒഴിവാക്കാൻ', 'കൂട്ടുകാരിൽ നിന്ന് അകലാൻ'], 'A', 'The home language helps concepts form.', MALP),
 ('വായനയുടെ പ്രധാന ലക്ഷ്യം:', ['അർഥഗ്രഹണം', 'ഉറക്കെ വേഗത്തിൽ വായിക്കൽ മാത്രം', 'അക്ഷരങ്ങൾ എണ്ണൽ', 'കാണാപ്പാഠം'], 'A', 'Reading is for meaning.', MALP),
]
REN, TRK, GEO, GOV, ART, AFT = 'Renaissance and Social Reform Movements', 'Travancore and Kochi', 'Geography of Kerala', 'Kerala Governance and System of Administration', 'Arts, Literature, Culture and Sports of Kerala', 'Kerala after 1956'
FR, PRE, LG, AM = 'Fundamental Rights (Part III, Articles 12–35)', 'The Preamble', 'Local Government', 'Schedules and Important Amendments'
KSET_GK = [
 ('Who founded the Sree Narayana Dharma Paripalana (SNDP) Yogam in 1903 with Dr. Palpu and Kumaran Asan?', ['Sree Narayana Guru', 'Ayyankali', 'Chattampi Swamikal', 'Pandit K. P. Karuppan'], 'A', 'SNDP Yogam was registered in 1903 with Sree Narayana Guru as its president.', REN),
 ('The Sadhu Jana Paripalana Sangham was founded by…', ['Ayyankali', 'Poikayil Appachan', 'Mannathu Padmanabhan', 'V. T. Bhattathiripad'], 'A', 'Ayyankali founded it in 1907.', REN),
 ('The Nair Service Society (NSS) was founded in 1914 by…', ['Mannathu Padmanabhan', 'Sree Narayana Guru', 'K. Kelappan', 'C. Kesavan'], 'A', 'Mannathu Padmanabhan.', REN),
 ('The Guruvayur Satyagraha (1931–32) was led by…', ['K. Kelappan', 'T. K. Madhavan', 'A. K. Gopalan alone', 'E. M. S. Namboodiripad'], 'A', 'K. Kelappan, the “Kerala Gandhi”.', REN),
 ('The Temple Entry Proclamation of Travancore was issued in…', ['1936', '1924', '1947', '1956'], 'A', 'By Maharaja Chithira Thirunal on 12 November 1936.', TRK),
 ('Who is called the maker of modern Travancore?', ['Marthanda Varma', 'Swathi Thirunal', 'Sakthan Thampuran', 'Velu Thampi Dalawa'], 'A', 'Marthanda Varma consolidated Travancore in the 18th century.', TRK),
 ('The Kundara Proclamation (1809) was made by…', ['Velu Thampi Dalawa', 'Paliath Achan', 'Pazhassi Raja', 'Marthanda Varma'], 'A', 'A call to resist the British.', TRK),
 ('The first Chief Minister of Kerala was…', ['E. M. S. Namboodiripad', 'Pattom A. Thanu Pillai', 'R. Sankar', 'C. Achutha Menon'], 'A', 'In 1957.', AFT),
 ('How many districts does Kerala have?', ['14', '12', '15', '13'], 'A', 'Kasaragod (1984) was the latest to be formed.', GEO),
 ('Which is the largest district of Kerala by area?', ['Idukki', 'Palakkad', 'Malappuram', 'Thiruvananthapuram'], 'A', 'Idukki regained first place in 2023, when about 12,700 hectares of Kuttampuzha (Ernakulam) were added to Edamalakkudy in Idukki; Palakkad is second.', GEO),
 ('Silent Valley National Park is in which district?', ['Palakkad', 'Wayanad', 'Idukki', 'Kollam'], 'A', 'Declared a national park in 1984.', GEO),
 ('The largest freshwater lake in Kerala is…', ['Sasthamkotta', 'Vembanad', 'Ashtamudi', 'Pookode'], 'A', 'Vembanad is the largest backwater lake; Sasthamkotta the largest freshwater lake.', GEO),
 ('The Kerala Legislative Assembly has how many elected members?', ['140', '120', '141', '160'], 'A', 'Earlier there was also one nominated Anglo-Indian member.', GOV),
 ('Kathakali is closely linked with which language of its songs (attakatha)?', ['Manipravalam', 'Pure Tamil', 'Sanskrit only', 'English'], 'A', 'Attakathas are written in Manipravalam, a mix of Malayalam and Sanskrit.', ART),
 ('Which art form is recognised by UNESCO as a Masterpiece of the Oral and Intangible Heritage of Humanity (2001)?', ['Koodiyattam', 'Theyyam', 'Ottan Thullal', 'Margam Kali'], 'A', 'Koodiyattam, the Sanskrit theatre of Kerala.', ART),
 ('The Preamble of the Constitution was amended by the…', ['42nd Amendment, 1976', '44th Amendment, 1978', '73rd Amendment, 1992', '1st Amendment, 1951'], 'A', 'It added “socialist”, “secular” and “integrity”.', PRE),
 ('Abolition of untouchability is provided in…', ['Article 17', 'Article 14', 'Article 19', 'Article 21'], 'A', 'A fundamental right.', FR),
 ('The writ that means “we command” is…', ['mandamus', 'habeas corpus', 'certiorari', 'quo warranto'], 'A', 'It orders a public authority to perform its duty.', FR),
 ('The 74th Amendment deals with…', ['urban local bodies', 'panchayats', 'the anti-defection law', 'the Right to Education'], 'A', 'Municipalities (Part IXA).', LG),
 ('The Tenth Schedule of the Constitution deals with…', ['anti-defection', 'languages', 'panchayats', 'tribal areas'], 'A', 'Added by the 52nd Amendment, 1985.', AM),
 ('Which state was declared India’s first totally literate state in 1991?', ['Kerala', 'Tamil Nadu', 'Goa', 'Mizoram'], 'A', 'Kerala was declared totally literate on 18 April 1991; Kottayam had become the first fully literate town in 1989.', AFT),
 ('The People’s Plan Campaign for decentralised planning in Kerala began in…', ['1996', '1957', '1980', '2005'], 'A', 'Launched with the Ninth Five-Year Plan.', AFT),
 ('Which river is called the “Nila”?', ['Bharathapuzha', 'Periyar', 'Pamba', 'Chaliyar'], 'A', 'The second longest river of Kerala.', GEO),
 ('Eravikulam National Park is famous for…', ['the Nilgiri tahr', 'the lion-tailed macaque only', 'Asiatic lions', 'one-horned rhinoceros'], 'A', 'In Idukki district, near Munnar.', GEO),
 ('The Malayalam calendar (Kollavarsham) began in…', ['825 CE', '1000 CE', '1500 CE', '78 CE'], 'A', 'The Kollam era began in 825 CE.', 'Ancient and Medieval Kerala'),
]
TA = 'Paper I Part B: Teaching Aptitude for Kerala SET'
KSET_TA = [
 ('Micro-teaching practises…', ['one teaching skill at a time with feedback', 'a full lesson to a large class', 'only examination setting', 'school administration'], 'A', 'Plan, teach, feedback, re-plan, re-teach.', TA),
 ('A test that measures what it is meant to measure is…', ['valid', 'reliable', 'objective', 'norm-referenced'], 'A', 'Reliability is consistency.', TA),
 ('Criterion-referenced evaluation compares a student’s performance with…', ['a fixed standard', 'other students', 'last year’s toppers', 'the class average'], 'A', 'Norm-referenced compares with the group.', TA),
 ('Under NEP 2020 the “5” in 5+3+3+4 refers to the…', ['foundational stage (ages 3–8)', 'secondary stage', 'middle stage', 'higher education'], 'A', 'Three years of pre-school plus Classes 1 and 2.', TA),
 ('A student in Class 12 is under heavy exam stress. The teacher should…', ['talk to the student, help plan revision and suggest counselling if needed', 'ignore it', 'increase homework', 'tell the parents the student is weak'], 'A', 'Guidance is part of teaching at this stage.', TA),
 ('In cooperative learning…', ['students work in small groups towards a shared goal', 'students compete for ranks', 'only the teacher speaks', 'students work alone'], 'A', 'Positive interdependence and individual accountability.', TA),
 ('Which method suits a topic where students must solve a real problem over several weeks?', ['project method', 'lecture method', 'dictation', 'memorisation'], 'A', 'Projects integrate knowledge and skills.', TA),
 ('Inquiry-based teaching mainly develops…', ['scientific thinking', 'rote memory', 'handwriting', 'obedience'], 'A', 'Students ask, hypothesise and test.', TA),
 ('In a flipped classroom, class time is mainly used for…', ['discussion, problem-solving and activities', 'the teacher’s lecture', 'silent reading only', 'tests only'], 'A', 'Content is studied before class.', TA),
 ('The teaching skill of “stimulus variation” means…', ['changing voice, movement, gestures and media to keep attention', 'repeating the same activity', 'giving punishments', 'asking only closed questions'], 'A', 'A core micro-teaching skill.', TA),
]


def write(name, title, rows):
    out = [f'# {title}', '']
    for q, o, a, x, r in rows:
        out += [f'Q: {q}'] + [f'{l}) {t}' for l, t in zip('ABCD', o)] + [f'ANS: {a}', f'EXP: {x}', f'REF: {r}', '']
    open(os.path.join(H, name + '.txt'), 'w', encoding='utf-8').write('\n'.join(out))


def rot(rows):
    """spread the correct option across A–D (questions are written with the answer first in most cases)"""
    res = []
    for i, (q, o, a, x, r) in enumerate(rows):
        ai = 'ABCD'.index(a); right = o[ai]; k = i % 4
        o2 = o[k:] + o[:k]; res.append((q, o2, 'ABCD'[o2.index(right)], x, r))
    return res


if __name__ == '__main__':
    write('ktet_cdp', 'KTET Category I mock: Child Development and Pedagogy (30)', rot(KTET_CDP))
    write('ktet_mal', 'KTET Category I mock: Language I Malayalam (30)', rot(KTET_MAL))
    write('kset_gk', 'Kerala SET Paper I Part A: General Knowledge (25 of 60; the rest from the Kerala PSC GK and science pools)', rot(KSET_GK))
    write('kset_ta', 'Kerala SET Paper I Part B: Teaching Aptitude (10 of 60; the rest from the UGC NET Paper I pool)', rot(KSET_TA))
    print('written')
