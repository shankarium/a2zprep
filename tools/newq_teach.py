"""One-off: new practice questions for KTET, Kerala SET and CTET (merged into data.json by the script at the bottom)."""
CD, MA, EN, GA, TR = 'Child Development & Pedagogy', 'Mathematics', 'English', 'General Awareness', 'Teaching & Research Aptitude'
# (subject, topic, level, question, [options], answer index, explanation)
KTET = [
 (CD, 'KTET pattern', 'E', 'How many questions are there in each KTET category paper?', ['100', '120', '150', '200'], 2, 'Every KTET category has 150 multiple-choice questions for 150 marks in 2 hours 30 minutes, with no negative marking.'),
 (CD, 'KTET pattern', 'E', 'KTET Category I is for teachers of which level?', ['Lower primary', 'Upper primary', 'High school', 'Higher secondary'], 0, 'Category I is lower primary; Category II upper primary; Category III high school; Category IV language and specialist teachers.'),
 (CD, 'KTET pattern', 'E', 'The qualifying mark in KTET for a general category candidate is…', ['50%', '55%', '60%', '40%'], 2, '60% (90 of 150). OBC, SC, ST and differently abled candidates need 55% as per recent notifications.'),
 (CD, 'KTET pattern', 'M', 'Which body conducts KTET?', ['SCERT Kerala', 'Kerala Pareeksha Bhavan', 'Kerala PSC', 'LBS Centre'], 1, 'Kerala Pareeksha Bhavan conducts KTET; the LBS Centre conducts Kerala SET.'),
 (CD, 'Kerala curriculum', 'M', 'The three pillars of the Kerala Curriculum Framework 2007 are social constructivism, critical pedagogy and…', ['the issue-based approach', 'rote learning', 'the behaviourist approach', 'the lecture method'], 0, 'KCF 2007 linked lessons to social issues (issue-based approach) alongside social constructivism and critical pedagogy.'),
 (CD, 'Kerala curriculum', 'M', 'Critical pedagogy is most closely associated with…', ['Paulo Freire', 'B. F. Skinner', 'Ivan Pavlov', 'E. L. Thorndike'], 0, 'Freire’s Pedagogy of the Oppressed asks learners to question beliefs and power.'),
 (CD, 'Kerala curriculum', 'M', 'In a constructivist classroom the teacher mainly acts as a…', ['facilitator', 'dictator of notes', 'silent observer only', 'examiner only'], 0, 'The teacher plans activities, asks open questions and supports children as they build knowledge.'),
 (CD, 'Kerala curriculum', 'H', 'A child answers a question in an unexpected way. The best response of a teacher is to…', ['ask the child to explain how she reached the answer', 'mark it wrong and move on', 'tell the class it is a silly answer', 'ignore the child'], 0, 'Asking for reasons respects the child’s thinking and reveals her understanding, which the teacher can build on.'),
 (CD, 'Assessment', 'E', 'A portfolio in classroom assessment is…', ['a collection of a learner’s work over time', 'a single end-of-term test', 'a list of ranks', 'a teacher’s attendance register'], 0, 'Portfolios show progress across many pieces of work.'),
 (CD, 'Assessment', 'M', 'Assessment carried out during learning to improve it is called…', ['formative assessment', 'summative assessment', 'placement test', 'norm-referenced test'], 0, 'Formative assessment gives feedback while learning is still going on.'),
 (CD, 'Assessment', 'M', 'Kerala schools report performance mainly through…', ['grades', 'class ranks', 'only percentages', 'no reports at all'], 0, 'Grades reduce comparison and fear among children.'),
 (CD, 'Development theories', 'E', 'According to Piaget, abstract and hypothetical thinking develops in the…', ['formal operational stage', 'sensorimotor stage', 'pre-operational stage', 'concrete operational stage'], 0, 'From about 11 years.'),
 (CD, 'Development theories', 'M', 'Erikson’s stage of adolescence is…', ['identity versus role confusion', 'trust versus mistrust', 'industry versus inferiority', 'integrity versus despair'], 0, 'Adolescents search for who they are.'),
 (CD, 'Development theories', 'M', 'The zone of proximal development was proposed by…', ['Vygotsky', 'Piaget', 'Kohlberg', 'Bruner'], 0, 'It is the gap between what a child can do alone and with help.'),
 (CD, 'Learning theories', 'M', 'Learning through sudden understanding of the relationships in a problem is called…', ['insight learning', 'trial and error', 'classical conditioning', 'imitation'], 0, 'Kohler’s chimpanzee experiments showed insight.'),
 (CD, 'Learning theories', 'M', 'The law of effect was given by…', ['Thorndike', 'Pavlov', 'Skinner', 'Kohler'], 0, 'Responses followed by satisfaction are strengthened.'),
 (CD, 'Learning theories', 'H', 'Ausubel’s “advance organiser” is used to…', ['link new learning to what learners already know', 'punish wrong answers', 'test memory at the end', 'replace the textbook'], 0, 'It gives a framework at the start so new material becomes meaningful.'),
 (CD, 'Learning theories', 'M', 'Bruner’s three modes of representation, in order, are…', ['enactive, iconic, symbolic', 'iconic, enactive, symbolic', 'symbolic, iconic, enactive', 'concrete, abstract, formal'], 0, 'Doing, then images, then symbols and language.'),
 (CD, 'Inclusive education', 'M', 'The most suitable way to include a child with low vision is to…', ['seat her near the board and use large print and oral explanation', 'send her to a separate school', 'excuse her from all reading', 'give only oral tests to the whole class'], 0, 'Adapt materials and seating; do not exclude.'),
 (CD, 'Motivation', 'M', 'Which motivation is most lasting for learning?', ['intrinsic motivation', 'fear of punishment', 'cash rewards', 'comparison with others'], 0, 'Interest and curiosity keep learners going without outside pressure.'),
 (CD, 'Language pedagogy', 'M', 'In the discourse-oriented approach used in Kerala, children first meet language as…', ['meaningful wholes such as stories and conversations', 'isolated letters drilled by rote', 'grammar rules to memorise', 'lists of spellings'], 0, 'Meaning first; parts are analysed later.'),
 (CD, 'Language pedagogy', 'M', 'The natural order of developing language skills is…', ['listening, speaking, reading, writing', 'writing, reading, speaking, listening', 'reading, writing, listening, speaking', 'speaking, writing, listening, reading'], 0, 'LSRW.'),
 (CD, 'Language pedagogy', 'H', 'When young children make errors while writing, the teacher should treat the errors as…', ['a natural part of learning', 'signs of laziness', 'reasons for punishment', 'proof of low intelligence'], 0, 'Correct by modelling and more exposure.'),
 (CD, 'Language pedagogy', 'M', 'Grammar is best taught…', ['in the context of real texts', 'only as definitions to learn by heart', 'before any reading', 'only in higher classes'], 0, 'Children notice patterns in meaningful use.'),
 (MA, 'Mathematics pedagogy', 'M', 'Using beads, sticks and blocks to teach place value to Class 2 children is an example of…', ['moving from concrete to abstract', 'rote learning', 'abstract reasoning first', 'drill and practice only'], 0, 'Concrete objects help children form ideas before symbols.'),
 (MA, 'Mathematics pedagogy', 'M', 'A child writes 23 + 19 = 312. The most likely misconception is…', ['not understanding regrouping (carrying)', 'not knowing the numbers', 'poor handwriting', 'not knowing addition is commutative'], 0, '3 + 9 = 12 was written in full instead of carrying 1 ten.'),
 (MA, 'Mathematics', 'E', 'What is the smallest 4-digit number divisible by 9?', ['1008', '1000', '1009', '1017'], 0, '1000 ÷ 9 leaves 1; the next multiple is 1008.'),
 (MA, 'Mathematics', 'M', 'The area of a rectangle is 96 cm² and its length is 12 cm. Its perimeter is…', ['40 cm', '20 cm', '48 cm', '108 cm'], 0, 'Breadth 8 cm; perimeter 2(12 + 8).'),
 (CD, 'EVS pedagogy', 'M', 'The best way to teach Class 4 children about local plants is…', ['a nature walk around the school with observation notes', 'copying definitions from the board', 'a lecture on botany', 'memorising plant names from a list'], 0, 'EVS learning starts from the child’s surroundings and direct observation.'),
 (EN, 'English pedagogy', 'M', 'Asking learners to guess the meaning of a new word from the sentence around it develops…', ['contextual vocabulary skills', 'spelling only', 'handwriting', 'pronunciation only'], 0, 'Using context is a key reading strategy.'),
]
KSET = [
 (TR, 'SET pattern', 'E', 'Kerala SET is conducted by…', ['the LBS Centre for Science and Technology', 'Kerala Pareeksha Bhavan', 'Kerala PSC', 'the University of Kerala'], 0, 'The Government of Kerala entrusted SET to the LBS Centre in 2002.'),
 (TR, 'SET pattern', 'E', 'A pass in Kerala SET is required for appointment as…', ['Higher Secondary School Teacher', 'Lower Primary Teacher', 'University Professor', 'Headmaster of LP schools'], 0, 'SET is the eligibility test for HSST and VHSE teachers.'),
 (TR, 'SET pattern', 'M', 'How many questions are in Kerala SET Paper I?', ['120', '100', '150', '60'], 0, '60 in Part A General Knowledge and 60 in Part B Teaching Aptitude.'),
 (TR, 'SET pattern', 'M', 'A general category candidate must score at least … in each paper and … in aggregate to pass SET.', ['40%, 48%', '35%, 45%', '50%, 50%', '40%, 40%'], 0, 'OBC (NCL): 35% and 45%; SC/ST/differently abled: 35% and 40%.'),
 (TR, 'SET pattern', 'H', 'In SET Paper II for Mathematics, each question carries…', ['1.5 marks (80 questions)', '1 mark (120 questions)', '2 marks (60 questions)', '1 mark (80 questions)'], 0, 'Mathematics and Statistics have 80 questions of 1.5 marks; other subjects 120 of one mark.'),
 (TR, 'Teaching aptitude', 'M', 'Micro-teaching is mainly used to…', ['practise one teaching skill at a time with feedback', 'teach a whole unit in one day', 'test students’ memory', 'reduce class size permanently'], 0, 'Plan, teach, feedback, re-plan, re-teach, re-feedback.'),
 (TR, 'Teaching aptitude', 'M', 'The micro-teaching cycle, in order, is…', ['plan, teach, feedback, re-plan, re-teach, re-feedback', 'teach, plan, test, teach', 'feedback, plan, teach, test', 'plan, test, grade'], 0, 'The cycle repeats until the skill is mastered.'),
 (TR, 'Teaching aptitude', 'M', 'A test that consistently gives the same results when repeated is said to be…', ['reliable', 'valid', 'objective', 'standardised only'], 0, 'Validity is about measuring the right thing; reliability is about consistency.'),
 (TR, 'Teaching aptitude', 'M', 'Comparing a student’s score with the scores of the whole group is…', ['norm-referenced evaluation', 'criterion-referenced evaluation', 'formative evaluation', 'self-evaluation'], 0, 'Criterion-referenced compares with a fixed standard.'),
 (TR, 'Teaching aptitude', 'H', 'In a flipped classroom, students…', ['study the material at home and use class time for activities and discussion', 'only take tests in class', 'teach the teacher', 'never use technology'], 0, 'The lecture moves out of class; practice and problem-solving move in.'),
 (TR, 'Teaching aptitude', 'M', 'The highest level of the revised Bloom’s taxonomy is…', ['create', 'evaluate', 'analyse', 'remember'], 0, 'Remember, understand, apply, analyse, evaluate, create.'),
 (TR, 'Teaching aptitude', 'M', 'A higher secondary student is anxious about career choice. The teacher should first…', ['listen to the student and give guidance or refer to a counsellor', 'tell the student to stop worrying', 'inform the class', 'choose a career for the student'], 0, 'Guidance is part of the teacher’s role at this stage.'),
 (TR, 'Teaching aptitude', 'H', 'Which method best develops scientific thinking in higher secondary students?', ['inquiry and problem-solving', 'dictation of notes', 'memorising definitions', 'reading the textbook aloud'], 0, 'Students form and test hypotheses.'),
 (TR, 'Education policy', 'M', 'The school structure proposed by NEP 2020 is…', ['5+3+3+4', '10+2', '8+4', '6+3+3'], 0, 'Foundational, preparatory, middle and secondary stages.'),
 (TR, 'Education policy', 'E', 'The Right of Children to Free and Compulsory Education Act covers children aged…', ['6 to 14 years', '3 to 10 years', '5 to 15 years', '6 to 18 years'], 0, 'Passed in 2009, in force from 2010.'),
 (TR, 'Educational psychology', 'M', 'Gardner’s theory states that intelligence is…', ['made of several distinct intelligences', 'a single fixed ability', 'measured only by IQ tests', 'inherited completely'], 0, 'Linguistic, logical-mathematical, spatial, musical, bodily-kinaesthetic, interpersonal, intrapersonal, naturalist.'),
 (TR, 'Educational psychology', 'M', 'Negative reinforcement means…', ['removing an unpleasant stimulus to strengthen a behaviour', 'punishing a behaviour', 'giving a reward', 'ignoring a behaviour'], 0, 'It strengthens behaviour, unlike punishment.'),
 (TR, 'Communication', 'M', 'In classroom communication, “noise” refers to…', ['anything that interferes with the message', 'only loud sounds', 'the teacher’s voice', 'the textbook'], 0, 'It can be physical, psychological or semantic.'),
 (GA, 'Kerala history', 'E', 'Who gave the message “One caste, one religion, one God for man”?', ['Sree Narayana Guru', 'Ayyankali', 'Chattampi Swamikal', 'Vaikunda Swamikal'], 0, 'A central idea of the Kerala renaissance.'),
 (GA, 'Kerala history', 'M', 'The Villuvandi Samaram (bullock-cart journey) is associated with…', ['Ayyankali', 'K. Kelappan', 'Mannathu Padmanabhan', 'V. T. Bhattathiripad'], 0, 'Ayyankali rode a cart on a public road in 1893 to assert the right of Dalits to use it.'),
 (GA, 'Kerala history', 'M', 'The Vaikom Satyagraha (1924–25) was for…', ['the right of all castes to use roads around the Vaikom temple', 'temple entry in Guruvayur', 'land reforms', 'Malayalam as official language'], 0, 'Gandhiji visited Vaikom in 1925.'),
 (GA, 'Kerala geography', 'E', 'The longest river in Kerala is…', ['Periyar', 'Bharathapuzha', 'Pamba', 'Chaliyar'], 0, 'About 244 km.'),
 (GA, 'Kerala geography', 'M', 'The highest peak in Kerala is…', ['Anamudi', 'Agasthyakoodam', 'Chembra', 'Meesapulimala'], 0, 'About 2,695 m, in Idukki district.'),
 (GA, 'Kerala', 'E', 'Kerala state was formed on…', ['1 November 1956', '26 January 1950', '15 August 1947', '1 July 1949'], 0, 'Kerala Piravi day.'),
 (GA, 'Polity', 'M', 'Which article of the Constitution deals with the Right to Education?', ['Article 21A', 'Article 14', 'Article 32', 'Article 45 only'], 0, 'Inserted by the 86th Amendment, 2002.'),
 (GA, 'Polity', 'M', 'The Panchayati Raj system got constitutional status through the…', ['73rd Amendment', '42nd Amendment', '44th Amendment', '61st Amendment'], 0, '1992; in force 1993.'),
 (GA, 'Indian history', 'M', 'The Quit India Movement began in…', ['1942', '1930', '1920', '1947'], 0, 'Launched on 8 August 1942.'),
 (GA, 'Science', 'E', 'The SI unit of electric current is…', ['ampere', 'volt', 'ohm', 'watt'], 0, 'Volt is for potential difference.'),
 (GA, 'Science', 'M', 'Which vitamin deficiency causes scurvy?', ['vitamin C', 'vitamin A', 'vitamin D', 'vitamin K'], 0, 'Bleeding gums are a symptom.'),
 (GA, 'Economy', 'M', 'GST in India came into force on…', ['1 July 2017', '1 April 2016', '8 November 2016', '1 January 2018'], 0, 'Through the 101st Constitutional Amendment.'),
]
CTET = [
 (CD, 'Piaget', 'M', 'A child thinks the moon follows her when she walks. According to Piaget this shows…', ['egocentrism and animism of the pre-operational stage', 'formal reasoning', 'conservation', 'object permanence only'], 0, 'Young children see the world from their own point of view and give life to objects.'),
 (CD, 'Vygotsky', 'M', 'Scaffolding means…', ['temporary support that is withdrawn as the learner becomes able', 'permanent help with every task', 'punishing mistakes', 'teaching only gifted children'], 0, 'Support within the zone of proximal development.'),
 (CD, 'Kohlberg', 'M', 'A child obeys rules only to avoid punishment. This is Kohlberg’s…', ['pre-conventional level', 'conventional level', 'post-conventional level', 'formal level'], 0, 'Stage 1: obedience and punishment orientation.'),
 (CD, 'Inclusive education', 'M', 'Dyscalculia is a difficulty with…', ['mathematics', 'reading', 'writing', 'motor coordination'], 0, 'Dyslexia is reading; dysgraphia writing; dyspraxia coordination.'),
 (CD, 'Inclusive education', 'M', 'The Rights of Persons with Disabilities Act was passed in…', ['2016', '1995', '2009', '2005'], 0, 'It replaced the 1995 Act and recognises 21 disabilities.'),
 (CD, 'Learning and teaching', 'M', 'Children’s errors in learning are best seen as…', ['windows into their thinking', 'signs of carelessness', 'reasons to lower marks', 'evidence of poor teaching only'], 0, 'Errors show what a child understands and guide teaching.'),
 (CD, 'Assessment', 'M', 'Assessment as learning means…', ['students reflect on and monitor their own learning', 'only the final exam', 'teachers grading for ranks', 'tests set by the board'], 0, 'Self-assessment builds learner responsibility.'),
 (CD, 'Assessment and policy', 'M', 'NCF 2005 recommends that learning should…', ['shift away from rote methods and connect knowledge to life outside school', 'be strictly textbook-centred', 'focus on exams only', 'avoid local knowledge'], 0, 'One of its guiding principles.'),
 (CD, 'Motivation', 'E', 'Which is an example of intrinsic motivation?', ['reading a book because it is interesting', 'studying for a prize', 'working to avoid punishment', 'doing homework for marks'], 0, 'The activity itself is rewarding.'),
 (CD, 'Multiple intelligences', 'M', 'A child who learns best by moving and doing has strong … intelligence.', ['bodily-kinaesthetic', 'linguistic', 'intrapersonal', 'logical-mathematical'], 0, 'Gardner’s theory.'),
 (CD, 'Language pedagogy', 'M', 'A child mixing two languages while speaking (code-mixing) should be…', ['accepted as a natural stage and resource', 'punished', 'stopped immediately', 'ignored in class'], 0, 'Multilingualism is a resource (NCF 2005).'),
 (CD, 'Language pedagogy', 'M', 'Which activity best develops speaking skill in Class 3?', ['role play and storytelling', 'copying from the board', 'silent reading only', 'dictation'], 0, 'Children speak with purpose.'),
 (MA, 'Mathematics pedagogy', 'M', 'The main aim of teaching mathematics at the primary level is to…', ['develop mathematical thinking and reasoning', 'make children memorise tables only', 'prepare for competitive exams', 'finish the textbook fast'], 0, 'Understanding over memorising.'),
 (MA, 'Mathematics pedagogy', 'H', 'A child says 0.25 is greater than 0.3 because 25 is greater than 3. The best remedial step is…', ['using a place-value chart or grid to compare tenths', 'asking the child to memorise the rule', 'giving more sums of the same kind', 'telling the child the answer'], 0, 'Visual models fix the misconception.'),
 (MA, 'Van Hiele levels', 'M', 'At the first van Hiele level (visualisation), children recognise shapes by…', ['their overall appearance', 'their properties', 'formal proofs', 'definitions'], 0, 'Properties come at the next level (analysis).'),
 (MA, 'Mathematics', 'E', 'How many minutes are there in 2 3/4 hours?', ['165', '155', '175', '120'], 0, '2 × 60 + 45.'),
 (MA, 'Mathematics', 'M', 'The LCM of 12, 18 and 24 is…', ['72', '36', '144', '48'], 0, '2³ × 3² = 72.'),
 (CD, 'EVS pedagogy', 'M', 'In EVS, a project on “water in my locality” mainly helps children to…', ['connect learning with their surroundings', 'memorise facts', 'prepare for exams only', 'compete with each other'], 0, 'EVS is integrated and rooted in the child’s environment.'),
 (CD, 'EVS pedagogy', 'M', 'In Classes 1 and 2, EVS is…', ['integrated with language and mathematics', 'a separate subject with its own textbook', 'not taught', 'taught only through science experiments'], 0, 'A separate EVS textbook starts from Class 3.'),
 (EN, 'Language pedagogy', 'M', 'Reading a text quickly to find a specific detail such as a date is…', ['scanning', 'skimming', 'intensive reading', 'extensive reading'], 0, 'Skimming is for the general idea.'),
]


def merge():
    import json, os
    p = os.path.join(os.path.dirname(__file__), 'data.json')
    d = json.load(open(p, encoding='utf-8'))
    have = {q['id'] for q in d['questions']}
    n = 0
    for code, pre, rows in (('KTET', 'KTET-', KTET), ('KSET', 'KSET-', KSET), ('CTET', 'CTET-', CTET)):
        start = 18 if code == 'CTET' else 1
        for i, (s, t, l, q, o, a, m) in enumerate(rows):
            qid = f'{pre}{start + i:03d}'
            assert qid not in have, qid
            k = i % 4; o2 = o[k:] + o[:k]; a2 = (a - k) % 4
            assert o2[a2] == o[a]
            d['questions'].append(dict(id=qid, s=s, t=t, ex=[code], l=l, q=q, o=o2, a=a2, m=m, x=code)); n += 1
    open(p, 'w', encoding='utf-8').write(json.dumps(d, ensure_ascii=False, separators=(',', ':')) + '\n')
    print('added', n)


if __name__ == '__main__':
    merge()
