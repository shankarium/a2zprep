"""Course chooser pages: /ca/, /ca-cs-cma/, /jee/, /neet/, /mba-entrance-exams/, /net-exams/, /medical-pg-exams/, /olympiad/.

Each page answers one question, 'which of these exams is mine?': a card per exam with its next date, a plain
'pick this if' list, a comparison table built from the exam's own data, the path or plan, and questions students ask.
Facts come from the exam guides (entrance_data.py, prof_courses.py, prof_cafin.py, engg_medical.py): change them there first.
Row: path, short name, h1, title, description, lead, search names, groups of codes, pick-this-if, sections, FAQs.
"""

CA_SECT = ('How the CA course runs', [
    'Register with ICAI for Foundation. You can register after Class 10, but you must pass Class 12 before you sit the exam.',
    'Pass the four Foundation papers: Accounting, Business Laws, Quantitative Aptitude and Business Economics.',
    'Register for Intermediate and study for at least eight months. It has six papers in two groups, and you can take one group at a time.',
    'After both Intermediate groups, do two years of practical training (articleship) with a practising CA or a firm.',
    'Finish ICAI’s online modules and the Advanced ICITSS course, then write the six CA Final papers.'])

PAGES = [
 ('/ca/', 'CA', 'CA: choose Foundation, Intermediate or Final', 'CA Course: Foundation, Intermediate and Final | A2Z Prep',
  'CA has three levels: Foundation, Intermediate and Final. See who can take each, the papers, the next exam dates, and free notes, practice and mock tests.',
  'CA (Chartered Accountancy) has three levels, and you take them in order. Pick the level you are at.', 'ca|chartered accountant|chartered accountancy|ca course',
  [('', ['CAF', 'CAINT', 'CAFIN'])],
  [('CAF', 'you are in Class 11 or 12, or have just passed Class 12. Any stream can take it. Commerce students will know some of the accounting already.'),
   ('CAINT', 'you have passed CA Foundation. Graduates can skip Foundation: a commerce degree needs 55% and any other degree needs 60%.'),
   ('CAFIN', 'you have passed both Intermediate groups and completed your two years of practical training.')],
  [CA_SECT,
   ('Starting from zero? A sensible first month', [
    'Read the first three Accounting chapters and pass each short practice set before you move on. Accounting takes the longest to get used to.',
    'Do 20 minutes of Quantitative Aptitude a day. It is objective, and a wrong answer costs a quarter mark, so accuracy matters more than speed.',
    'Keep Business Laws for reading time: learn the section, then write one answer by hand. Papers 1 and 2 are written papers.'])],
  [('Can I do CA after Class 12 Science or Arts?', 'Yes. CA Foundation is open to every stream. Accounting and Business Laws will be new to you, so give them more time at the start.'),
   ('Can I join CA after graduation?', 'Yes. Graduates can go straight to CA Intermediate: 55% in a commerce degree, or 60% in any other degree. Final-year students can register provisionally.'),
   ('How often are CA exams held?', 'Foundation and Intermediate are held three times a year, in January, May and September. CA Final is held in May and November.'),
   ('Is there a rank list or a seat limit in CA?', 'No. Everyone who meets the pass marks clears the level. There is no competition for seats as there is in NEET or JEE.')]),

 ('/ca-cs-cma/', 'CA, CS, CMA', 'CA, CS or CMA: which course is for you?', 'CA, CS and CMA: Difference, Levels, Exams | A2Z Prep',
  'CA, CS and CMA compared for commerce students: what each one does, how to enter, the exams and how often they are held, with free notes and tests for each level.',
  'Three professional courses for commerce students, and all three can be studied alongside a degree. Compare them, then pick your level.', 'ca cs cma|commerce professional courses|icai|icsi|icmai|commerce',
  [('CA (Chartered Accountant)', ['CAF', 'CAINT', 'CAFIN']), ('CS (Company Secretary)', ['CSEXE']), ('CMA (Cost and Management Accountant)', ['CMAINT'])],
  [('CA', 'you like accounts, audit and tax. A Chartered Accountant prepares and audits accounts and advises on tax.'),
   ('CS', 'you like law and reading more than numbers. A Company Secretary keeps a company on the right side of company law. Most CS Executive papers are law papers.'),
   ('CMA', 'you like the numbers inside a business: what a product costs to make, how to price it and where money is lost.')],
  [('How you enter each course', [
    'CA: start with CA Foundation after Class 12, or go straight to CA Intermediate after a degree with the required marks.',
    'CS: pass the CS Executive Entrance Test (CSEET), or use one of ICSI’s exemptions, then take CS Executive.',
    'CMA: start with CMA Foundation, or use one of ICMAI’s direct entry routes, then take CMA Intermediate.']),
   ('What they share', [
    'None of them has a seat limit. You pass if you meet the pass marks.',
    'All three have practical training as well as exams, so plan for years and not months.',
    'Accounting, law and tax come up in all three. What you study for one helps in the others.'])],
  [('Can I do CA, CS or CMA with B.Com?', 'Yes, many students do. A B.Com also opens direct entry to CA Intermediate if you score 55% or more.'),
   ('Which is easiest to start after Class 12?', 'CA Foundation, CSEET and CMA Foundation are all first steps for Class 12 students. Pick by the work you want to do later. A2Z Prep has full notes for CA Foundation. It does not have CSEET or CMA Foundation yet.'),
   ('When are the exams held?', 'CA Foundation and Intermediate are held in January, May and September, and CA Final in May and November. CS Executive and CMA Intermediate are held in June and December.'),
   ('I don’t like accounts. What else can a commerce student do?', 'Look at CUET for a university degree, CLAT for law, or bank and SSC jobs after graduation. The quick check on A2Z Prep can help you compare.')]),

 ('/jee/', 'JEE', 'JEE Main or JEE Advanced?', 'JEE Main and JEE Advanced: Difference and Dates | A2Z Prep',
  'JEE Main is for NITs, IIITs and most B.Tech colleges; JEE Advanced is for the IITs. Compare who can take each, the pattern and dates, with free notes and mocks.',
  'Every engineering student starts with JEE Main. JEE Advanced comes after it, for the IITs.', 'jee|iit jee|engineering entrance|iit|engineering|btech entrance',
  [('', ['JEEM', 'JEEA'])],
  [('JEEM', 'you want B.Tech at an NIT, an IIIT, or one of the many state and private colleges that use the JEE Main score. Everyone takes this one first.'),
   ('JEEA', 'you are aiming at an IIT. You can sit it only if you are among the top 2,50,000 in JEE Main.')],
  [('How the two exams connect', [
    'JEE Main is held twice a year, in January and April, and your better score counts.',
    'The top 2,50,000 in JEE Main can register for JEE Advanced.',
    'IIT seats go by the JEE Advanced rank. NIT and IIIT seats go by the JEE Main rank.',
    'Both kinds of seats are filled through JoSAA counselling, from June.']),
   ('How to prepare for both together', [
    'The subjects are the same: Physics, Chemistry and Maths. Finish the Class 11 and 12 NCERT topics first.',
    'Practise for JEE Main speed: 75 questions in 3 hours, with one mark cut for each wrong answer.',
    'Once a chapter feels easy in JEE Main practice, move to JEE Advanced questions in it. They test how deeply you understand and not how fast you are.'])],
  [('Do I need to take both?', 'Only if you want an IIT. JEE Main alone is enough for NITs, IIITs and other colleges.'),
   ('How many times can I take JEE?', 'JEE Main can be taken in three years running, with two sessions each year. JEE Advanced can be taken at most twice, in two years running.'),
   ('Can I take JEE without Maths in Class 12?', 'No. The B.Tech paper needs Physics and Maths in Class 12. Without Maths, look at NEET if you have Biology, or at CUET.'),
   ('What marks do I need in Class 12?', 'For NITs, IIITs and other central institutes you need 75% in Class 12 (65% for SC and ST), or a place in the top 20 percentile of your board.')]),

 ('/neet/', 'NEET', 'NEET UG, NEET PG or NEET MDS?', 'NEET UG, NEET PG and NEET MDS: Which Is Yours? | A2Z Prep',
  'NEET UG is for MBBS and BDS after Class 12, NEET PG for MD and MS after MBBS, and NEET MDS for dentists. Compare eligibility, pattern and dates.',
  'Three different exams share the name NEET. The one you need depends on what you have finished.', 'neet|medical entrance|doctor|mbbs|medical',
  [('', ['NEET', 'NEETPG', 'NEETMDS'])],
  [('NEET', 'you are in Class 11 or 12 with Biology, or have passed Class 12, and want to become a doctor or a dentist.'),
   ('NEETPG', 'you have an MBBS and want to specialise (MD, MS or DNB).'),
   ('NEETMDS', 'you have a BDS and want to specialise in dentistry (MDS).')],
  [('If you are still in school', [
    'You need Physics, Chemistry and Biology in Class 11 and 12. Maths is optional for NEET.',
    'You must turn 17 by 31 December of the year you join. There is no upper age limit and no limit on attempts.',
    'Biology is half of the paper: 90 of the 180 questions. Read the NCERT Biology books line by line before anything else.',
    'Physics needs practice with numericals, so do a few every day from Class 11.']),
   ('What NEET UG can lead to', [
    'MBBS and BDS in every medical and dental college in India.',
    'Ayurveda, homoeopathy, Unani and Siddha degrees (BAMS, BHMS, BUMS, BSMS).',
    'Veterinary science, and B.Sc Nursing in some institutions.'])],
  [('Is NEET compulsory for MBBS?', 'Yes. Admission to MBBS and BDS in every college in India goes through NEET UG, AIIMS and JIPMER included.'),
   ('What marks do I need in Class 12 for NEET?', '50% in Physics, Chemistry and Biology together for the General category, 45% for General candidates with a disability, and 40% for SC, ST and OBC.'),
   ('I have Biology but don’t want to be a doctor. What else is there?', 'CUET opens B.Sc courses in many universities. After a B.Sc you can go on to IIT JAM, CSIR NET or teaching.'),
   ('Do AIIMS and PGIMER use NEET PG?', 'No. For MD and MS seats, AIIMS, PGIMER, JIPMER and NIMHANS use a separate exam, INI-CET.')]),

 ('/mba-entrance-exams/', 'MBA', 'Which MBA entrance exam should you take?', 'MBA Entrance Exams: CAT, XAT, SNAP, CMAT, MAT | A2Z Prep',
  'CAT, XAT, SNAP, CMAT and MAT compared: which colleges accept each, the pattern, negative marking and next dates, with free notes, practice and mock tests.',
  'Five exams with much the same syllabus. CAT and SNAP ask for 50% in your degree, so check that first, then choose by the colleges you want.', 'mba|mba entrance|management entrance|iim|bba after',
  [('', ['CAT', 'XAT', 'SNAP', 'CMAT', 'MAT'])],
  [('CAT', 'you want an IIM. More than 1,000 other business schools accept it too, so most students start here.'),
   ('XAT', 'you want XLRI, or one of the 160 and more schools that accept XAT. It has a Decision Making section that the others don’t.'),
   ('SNAP', 'you want a Symbiosis institute such as SIBM Pune or SCMHRD. It is a 60-minute test, and you can take it up to three times in a cycle.'),
   ('CMAT', 'you want a state government or private college approved by AICTE. It is less competitive than CAT.'),
   ('MAT', 'you want a back-up. It is held several times a year, and several hundred colleges accept it.')],
  [('One preparation, several exams', [
    'Quantitative aptitude, reasoning and English are in all five. Prepare for CAT level and the others become easier.',
    'Add general awareness for CMAT, and decision making for XAT.',
    'Take a timed mock for each exam you will sit. The time and the negative marking differ: SNAP gives you a minute a question.']),
   ('How the year usually goes', [
    'CAT registration opens around August, and the exam is in late November.',
    'SNAP is in December and XAT in early January.',
    'CMAT follows early in the year, and MAT is held in several sessions.',
    'Interviews run from January to April.'])],
  [('Can I take MBA exams in my final year?', 'Yes. All five accept final-year students. Your degree has to be complete by the date the college sets.'),
   ('What marks do I need in graduation?', 'CAT and SNAP ask for 50% (45% for SC and ST). XAT, CMAT and MAT ask for a degree. Colleges can set their own higher limits.'),
   ('Is there an age limit?', 'No. None of the five exams has an upper age limit.'),
   ('I am weak in maths. Can I still do an MBA?', 'Yes, but every exam has a maths section, and most top colleges look at each section’s score. Start with percentages, ratios and averages, since they come up in most data questions.')]),

 ('/net-exams/', 'NET', 'UGC NET or CSIR NET?', 'UGC NET or CSIR NET: Which One Should You Take? | A2Z Prep',
  'UGC NET covers arts, commerce, law and many more subjects; CSIR NET covers five science subjects. Compare eligibility, JRF age limit, pattern and dates.',
  'Both exams make you eligible to teach in a college and can win you a research fellowship. Your master’s subject decides which one is yours.', 'net|lecturer exam|jrf|assistant professor|professor|net exam',
  [('', ['UGCNET', 'CSIRNET'])],
  [('UGCNET', 'your master’s is in arts, languages, social science, commerce, management, law, education or another subject outside the basic sciences.'),
   ('CSIRNET', 'your master’s is in life sciences, chemical sciences, physical sciences, mathematical sciences or earth sciences.')],
  [('What you can qualify for', [
    'Junior Research Fellowship (JRF): a monthly fellowship while you do a PhD. This has an upper age limit.',
    'Assistant Professor: eligibility to apply for college and university teaching posts. No upper age limit.',
    'PhD admission: many universities use the NET score.']),
   ('Where to begin', [
    'For UGC NET, begin with Paper I. It is the same for every subject: teaching aptitude, research, reasoning, data and communication, 50 questions for 100 marks.',
    'For CSIR NET, begin with Part A, the general aptitude part, then your subject.',
    'UGC NET has no negative marking, so answer every question. CSIR NET cuts marks in most parts, so leave out wild guesses.'])],
  [('What marks do I need in my master’s?', '55%, or 50% for reserved categories. Final-year master’s students can apply. A four-year bachelor’s degree with 75% is accepted under the conditions in the notice.'),
   ('How often are they held?', 'Twice a year, in the June and December sessions.'),
   ('Does NET give me a job?', 'No. It makes you eligible. You then apply to colleges and universities when they advertise posts.'),
   ('I only have a bachelor’s degree. What can I do now?', 'Look at CUET PG, IIT JAM for science, or GATE. They take you to a master’s, and NET comes after that.')]),

 ('/medical-pg-exams/', 'Medical PG', 'Which exam after MBBS, BDS or nursing?', 'Medical PG Exams: NEET PG, INI-CET, FMGE, NEET MDS | A2Z Prep',
  'NEET PG, INI-CET, FMGE, NEET MDS and AIIMS NORCET compared for doctors, dentists and nurses: who each is for, the pattern, what it leads to and next dates.',
  'Your degree decides which of these is open to you. Doctors often prepare for two of them together.', 'medical pg|pg medical|md ms entrance|after mbbs|nursing officer|after bds',
  [('For doctors', ['NEETPG', 'INICET', 'FMGE']), ('For dentists', ['NEETMDS']), ('For nurses', ['NORCET'])],
  [('NEETPG', 'you have an MBBS and want MD, MS or DNB in most colleges in India.'),
   ('INICET', 'you want MD, MS or MDS at AIIMS, PGIMER, JIPMER or NIMHANS. These institutes don’t use NEET PG.'),
   ('FMGE', 'you studied medicine in another country. You must pass it to register and practise in India.'),
   ('NEETMDS', 'you have a BDS and want a specialist (MDS) seat.'),
   ('NORCET', 'you are a registered nurse and want a Nursing Officer job at AIIMS. This is a job exam and not a course.')],
  [('Preparing for NEET PG and INI-CET together', [
    'Both cover all the MBBS subjects, so one set of notes is enough.',
    'INI-CET is held twice a year and gives four sections of 45 minutes. You can’t go back to a closed section, so practise with a timer.',
    'NEET PG gives 4 marks for a right answer and takes off 1 for a wrong one. INI-CET gives 1 mark and takes off a third.']),
   ('Check these before you apply', [
    'Internship: it has to be finished by the date in that exam’s bulletin.',
    'Registration: keep your medical, dental or nursing council certificate ready.',
    'Dates: NBEMS and AIIMS announce each session separately. The dates on this page say when they are only expected.'])],
  [('Can I take these exams during my internship?', 'You can apply if your internship ends by the cut-off date in the bulletin. Check that date for each exam, because they differ.'),
   ('Is INI-CET harder than NEET PG?', 'They test the same subjects. INI-CET has far fewer seats, so the rank you need is higher.'),
   ('Can GNM nurses take NORCET?', 'Yes, with two years of experience in a hospital of at least 50 beds after qualifying. B.Sc Nursing graduates don’t need the experience.'),
   ('Does FMGE give me a PG seat?', 'No. It lets you register as a doctor in India. For a PG seat you then take NEET PG or INI-CET.')]),

 ('/olympiad/', 'Olympiad', 'School olympiads: Maths or Science?', 'School Olympiads: SOF Maths and Science Olympiad | A2Z Prep',
  'SOF Maths Olympiad (IMO) and Science Olympiad (ISO, earlier NSO) for Classes 1 to 12: how to enter, what is tested, and free practice for school students.',
  'Two competitions for Classes 1 to 12. You enter through your school, and you can take both.', 'olympiad|imo|nso|iso|sof olympiad|maths olympiad|science olympiad',
  [('', ['IMO', 'ISO'])],
  [('IMO', 'you enjoy number puzzles and reasoning. The questions go a little beyond the school maths book.'),
   ('ISO', 'you like asking how things work. It covers the science you learn in class. It was called NSO earlier.')],
  [('How to take part', [
    'Ask your class teacher or school coordinator whether your school has registered with SOF. Students can’t register on their own.',
    'Level 1 is written in school. Students who do well are called for Level 2.',
    'There are certificates, medals and prizes. No admission or school mark depends on it.']),
   ('How to practise without pressure', [
    'Finish the chapter in your school book first. The olympiad uses the same syllabus.',
    'Do ten questions at a time. Read the solution for each one you miss.',
    'Reasoning questions are the ones school books don’t cover, so do a few of those every week.'])],
  [('Is the olympiad useful for JEE or NEET?', 'It builds the habit of thinking a problem through. It is not needed for either exam, and no college asks for it.'),
   ('Which class can start?', 'Class 1 onwards. Each class has its own paper.'),
   ('What if my school is not registered?', 'Your school can register with SOF. Until then, you can still use the free practice here.'),
   ('Is there an entrance exam for school students?', 'Yes. AISSEE is for admission to Sainik Schools in Class 6 and Class 9.')]),
]
# one short line under each card's name, and the table's 'who can take it'
WHO = {
 'CAF': ('First level', 'Class 12 pass, any stream'), 'CAINT': ('Second level', 'CA Foundation pass, or a graduate with 55% (commerce) or 60%'), 'CAFIN': ('Last level', 'Both Intermediate groups and two years’ training'),
 'CSEXE': ('Second level of CS', 'CSEET pass, or an ICSI exemption'), 'CMAINT': ('Second level of CMA', 'CMA Foundation pass, or direct entry'),
 'JEEM': ('For NITs, IIITs and B.Tech colleges', 'Class 12 with Physics and Maths, passed in the last two years or appearing'), 'JEEA': ('For the IITs', 'Top 2,50,000 in JEE Main'),
 'NEET': ('For MBBS, BDS and AYUSH', 'Class 12 with Physics, Chemistry and Biology'), 'NEETPG': ('For MD, MS and DNB', 'MBBS with internship'), 'NEETMDS': ('For dental PG (MDS)', 'BDS with internship'),
 'CAT': ('For IIMs and 1,000+ colleges', 'Degree with 50% (45% for SC, ST)'), 'XAT': ('For XLRI and 160+ colleges', 'Any three-year degree'), 'SNAP': ('For Symbiosis institutes', 'Degree with 50% (45% for SC, ST)'),
 'CMAT': ('For AICTE-approved colleges', 'Any degree'), 'MAT': ('For many private colleges', 'Any degree'),
 'UGCNET': ('Arts, commerce, law and more', 'Master’s with 55% (50% for reserved categories)'), 'CSIRNET': ('Five science subjects', 'M.Sc with 55% (50% for reserved categories)'),
 'INICET': ('For AIIMS, PGIMER, JIPMER', 'MBBS or BDS with internship'), 'FMGE': ('To practise in India', 'Foreign medical degree'), 'NORCET': ('Nursing Officer jobs', 'B.Sc Nursing, or GNM with two years’ experience'),
 'IMO': ('Maths, Classes 1 to 12', 'Students of a registered school'), 'ISO': ('Science, Classes 1 to 12', 'Students of a registered school'),
}
PATTERN = {
 'CAF': '4 papers of 100 marks: two written, two objective', 'CAINT': '6 papers in two groups: 30 marks MCQ, 70 written', 'CAFIN': '6 papers in two groups; the last is open book',
 'CSEXE': '7 papers in two groups', 'CMAINT': '8 papers in two groups: 30 marks MCQ, 70 written', 'JEEM': '75 questions, 3 hours, −1 for a wrong answer', 'JEEA': 'Two papers of 3 hours each',
 'NEET': '180 questions, 3 hours, −1 for a wrong answer', 'NEETPG': '180 questions, 3½ hours, −1 for a wrong answer', 'NEETMDS': '240 questions, 3 hours, −1 for a wrong answer',
 'CAT': '68 questions, 2 hours, 40 minutes a section', 'XAT': 'About 3 hours, −0.25 for a wrong answer', 'SNAP': '60 questions, 60 minutes, −0.25 for a wrong answer', 'CMAT': '100 questions, 3 hours, −1 for a wrong answer', 'MAT': '150 questions, 2 hours, −0.25 for a wrong answer',
 'UGCNET': '150 questions, 3 hours, no negative marking', 'CSIRNET': 'One subject paper, 3 hours', 'INICET': '200 questions, 3 hours, −⅓ for a wrong answer', 'FMGE': '', 'NORCET': '', 'IMO': '', 'ISO': '',
}


def names(): return {p[0]: p[6] for p in PAGES}


def build(G):
    e, ENT, SHORT, SLUG = G['e'], G['ENT'], G['SHORT'], G['SLUG']
    def pat(k):
        if PATTERN[k]: return PATTERN[k]
        n, t, m, rows = ENT[k]['stages'][0]
        q = sum(r[1] or 0 for r in rows if r[0] != 'Total')
        return (f'{q} questions, ' if q else '') + t[:1].lower() + t[1:]
    for path, short, h1, title, desc, lead, _n, groups, pick, sects, faqs in PAGES:
        codes = [k for _, ks in groups for k in ks]
        cards = ''
        for gname, ks in groups:
            c = ''
            for k in ks:
                wl = ''.join(f'<span class="chw">{e(x)}</span>' for x in G['when_lines'](k))
                acts = f'<a href="/{SLUG[k]}/">Exam guide</a>' + (f'<a href="{G["BOOKS"][k]}">Notes</a>' if k in G['BOOKS'] else '') + (f'<a href="{G["prac_url"](k)}">Practice</a>' if G['qcount'](k) else '') + (f'<a href="{G["MOCK_OF"][k]}">Mock test</a>' if k in G['MOCK_OF'] else '')
                c += f'<div class="chc"><a class="chn" href="/{SLUG[k]}/"><b>{e(SHORT[k])}</b><span>{e(WHO[k][0])}</span></a>{wl}<p class="plinks">{acts}</p></div>'
            cards += (f'<h2>{e(gname)}</h2>' if gname else '') + f'<div class="chgrid">{c}</div>'
        pk = ''.join(f'<li><b>{e(SHORT.get(k, k))}</b> if {e(t)}</li>' for k, t in pick)
        rows = ''.join(f'<tr><th scope="row"><a href="/{SLUG[k]}/">{e(SHORT[k])}</a></th><td>{e(WHO[k][1])}</td><td>{e(ENT[k]["freq"].split(" (")[0])}</td><td>{e(pat(k))}</td></tr>' for k in codes)
        table = f'<div class="panel"><h2>Side by side</h2><div class="tblwrap"><table class="cmp"><thead><tr><th>Exam</th><th>Who can take it</th><th>How often</th><th>The paper</th></tr></thead><tbody>{rows}</tbody></table></div></div>'
        sec = ''.join(f'<div class="panel"><h2>{e(h)}</h2><{"ol" if n == 0 else "ul"}>' + ''.join(f'<li>{e(x)}</li>' for x in xs) + f'</{"ol" if n == 0 else "ul"}></div>' for n, (h, xs) in enumerate(sects))
        fh, fld = G['faq_block'](faqs)
        crumbs = [('/', 'Home')] + ([('/ca-cs-cma/', 'CA, CS, CMA')] if path == '/ca/' else []) + [(path, short)]
        body = (f'<section><div class="wrap stack" style="max-width:860px"><div><p class="eyebrow">Choose your exam</p><h1>{e(h1)}</h1><p class="lead">{e(lead)}</p><p class="updated">Last updated {G["UPDATED"]}</p></div>'
                f'{cards}<div class="panel"><h2>Which one is yours?</h2><ul class="chpick">{pk}</ul></div>{table}{sec}{fh}'
                f'<div class="panel nsure"><h2>Still not sure?</h2><p>Tell us what you have studied, try ten questions, and see which exams fit you.</p><p class="btns" style="margin-top:10px"><a class="btn" href="/my-report/#skill-check">Help me choose</a> <a class="btn ghost" href="{G["FINDER"]}">See every exam I’m eligible for</a></p></div></div></section>')
        G['write'](path, G['page'](path, title, desc, body, crumbs=crumbs, jsonld=[fld], nav='/ca-cs-cma/' if path in ('/ca/', '/ca-cs-cma/') else '/admission-exams/'))
