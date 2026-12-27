"""Search answers for a student who types a question and not an exam name (27 December 2026).

Each row: title, page, description, order (0 comes first), patterns tested on what was typed, in lower case, with punctuation removed.
Only pages that already exist. English, Hindi (Devanagari and typed in English letters) and a few Malayalam words.
"""
_12 = r'(12th|\\b12\\b|twelfth|plus two|plus 2|\\+2|inter(mediate)? pass|hsc|१२|बारहवीं|12वीं|12वी|इंटर|പ്ലസ് ടു)'
_10 = r'(10th|\\b10\\b|tenth|matric|sslc|दसवीं|10वीं|10वी|मैट्रिक)'
_GR = r'(graduat|degree|\\bba\\b|b ?com|b ?sc|b ?tech|\\bbba\\b|स्नातक|ग्रेजुएशन|डिग्री)'
_AF = r'(after|pass|complet|finish|baad|bad|ke baad|के बाद|पास|kazhinj|what to do|what next|options?|career|jobs?|exams?)'
_JOB = r'(job|naukri|naukari|vacanc|bharti|recruit|नौकरी|भर्ती|जॉब|ജോലി)'
_COM = r'(commerce|कॉमर्स|वाणिज्य|കൊമേഴ്സ്)'


def both(a, b): return f'(?=.*{a})(?=.*{b})'


ROWS = [
    ('Not sure what to prepare for? Help me choose', '/my-report/#skill-check', 'Say what you have studied, try 10 questions and see which exams fit you', 3,
     [r'(which|best|easy|easiest|simple|suitable|right|top) (govt |government |competitive |entrance |sarkari )?(exam|job|course|career)', r'(what|which).*(should|can|to) (i |we )?(do|take|prepare|study|choose|write|give)', r'(confus|not sure|don ?t know|dont know|help me|guide me|suggest|career)', r'(kaun ?sa|kaunsi|konsa|konsi|kya kare|kya karu|कौन सा|कौन सी|कौनसी|कौनसा|क्या करें|क्या करूं)', _12 + '.*' + _AF, _10 + '.*' + _AF]),
    ('Exams you’re eligible for after Class 12', '/eligibility-checker/?q=12', 'Government jobs and entrance exams, with Class 12 already filled in', 0, [both(_12, _AF) + '(?!.*(commerce|कॉमर्स))(?!.*class 12)']),
    ('CA, CS and CMA courses', '/ca-cs-cma/', 'Compare the three professional courses for commerce students', 0, [_COM, r'after b ?com', r'(accountant|accountancy course)']),
    ('Exams you’re eligible for after Class 12', '/eligibility-checker/?q=12', 'Government jobs and entrance exams, with Class 12 already filled in', 1, [both(_COM, _12)]),
    ('Class 12 Commerce lessons', '/school/class-12/commerce/', 'Accountancy, Business Studies, Economics, Maths and Statistics', 2, [_COM]),
    ('Entrance exams after Class 12', '/entrance-exams-after-12th/', 'What you want to study, and the exam that gets you there', 1, [both(_12, _AF), both(_12, r'(college|course|science|arts|entrance|pcm|pcb|biology|maths)')]),
    ('Government jobs after Class 12', '/govt-jobs-after-12th/', 'Every job exam open to 12th pass, with age limits and pay', 1, [both(_12, _JOB), both(_12, r'(govt|government|sarkari|सरकारी)')]),
    ('Exams you’re eligible for after Class 10', '/eligibility-checker/?q=10', 'With Class 10 already filled in', 0, [both(_10, _AF) + '(?!.*class 10)']),
    ('Government jobs after Class 10', '/govt-jobs-after-10th/', 'Every job exam open to 10th pass, with age limits and pay', 1, [both(_10, _AF) + '(?!.*class 10)', both(_10, _JOB)]),
    ('Exams you’re eligible for after graduation', '/eligibility-checker/?q=grad', 'With a degree already filled in', 1, [both(_GR, _AF)]),
    ('Government jobs after graduation', '/govt-jobs-after-graduation/', 'Every job exam open to graduates, with age limits and pay', 2, [both(_GR, _AF)]),
    ('Entrance exams after graduation', '/entrance-exams-after-graduation/', 'MBA, M.Tech, NET, law and medical PG', 3, [both(_GR, _AF) + '(?!.*(job|naukri))']),
    ('Bank exams', '/bank-exams/', 'IBPS, SBI, RBI, NABARD and LIC: all need a degree', 0, [both(r'(bank|बैंक|ബാങ്ക്)', r'(job|naukri|नौकरी|after|exam|po\\b|clerk|ജോലി|graduat)')]),
    ('All government job exams', '/exams/', 'SSC, railway, bank, UPSC, police, teaching and state jobs', 1, [r'^(sarkari |govt |government |सरकारी )?(naukri|naukari|jobs?|नौकरी|नौकरियां|जॉब|exams?|परीक्षा|ജോലി|പരീക്ഷ)$', r'(govt|government|sarkari|सरकारी) (job|exam|naukri|naukari|नौकरी|परीक्षा|जॉब)']),
    ('Latest jobs: apply now, admit cards and results', '/latest-jobs/', 'What is open today, checked every morning', 2, [r'^(sarkari |govt |government |सरकारी )?(naukri|naukari|jobs?|नौकरी|नौकरियां|जॉब|ജോലി)$', r'(apply now|last date|new vacanc|latest (job|vacanc|notif)|open applic|भर्ती|bharti|सरकारी नौकरी|sarkari naukri|sarkari naukari)']),
    ('Which exams am I eligible for?', '/eligibility-checker/', 'Enter your studies, age, category and state', 0, [r'(eligib|qualif|age limit|can i apply|am i|पात्रता|योग्यता|आयु)']),
    ('हिंदी में: सरकारी परीक्षाएँ', '/hi/', 'परीक्षा गाइड, नोट्स और अभ्यास', 4, [r'[\\u0900-\\u097f]+ +[^ ]', r'(in hindi|hindi me|hindi mein)']),
    ('NEET: which exam is yours?', '/neet/', 'NEET UG after Class 12, NEET PG after MBBS, NEET MDS after BDS', 0, [r'(doctor|mbbs|medical college|डॉक्टर|ഡോക്ടർ|become a dentist)', both(r'(biology|pcb|bio)', _12)]),
    ('JEE Main or JEE Advanced?', '/jee/', 'For B.Tech at NITs, IIITs and IITs', 0, [r'(engineer(?!ing (notes|maths))|btech admission|इंजीनियर|എഞ്ചിനീയർ)(?!.*service)', both(r'(pcm)', _12)]),
    ('CLAT', '/clat/', 'For the five-year law course after Class 12', 0, [r'^law( exams?| entrance)?$', r'(lawyer|advocate|law (after|college|course|entrance)|वकील)']),
    ('CUET UG', '/cuet-ug/', 'For a BA, B.Sc or B.Com at central and many other universities', 0, [both(r'(arts|humanities|आर्ट्स|कला)', r'(after|12|stream|student|option|career|exam)'), r'(central university|college admission|du admission|delhi university)']),
    ('Teaching exams', '/teaching-exams/', 'CTET, state TETs, KVS, NVS and more', 0, [r'(teacher|teaching job|शिक्षक|टीचर|adhyapak|അധ്യാപക)']),
    ('Defence exams', '/defence-exams/', 'NDA, CDS, Agniveer, Navy and Air Force', 0, [r'(join (the )?(indian )?(army|navy|air ?force)|army|fauj|soldier|सेना|आर्मी|फौज)']),
    ('Police and state government jobs', '/state-government-exams/', 'Constable, sub-inspector, clerk and more, by state', 1, [r'(police|पुलिस|daroga|constable|പോലീസ്)']),
    ('UPSC Civil Services', '/upsc-civil-services/', 'The exam for IAS, IPS and IFS', 0, [r'(become (an? )?(ias|ips|collector)|collector|district magistrate|कलेक्टर|आईएएस)']),
    ('Railway exams', '/railway-exams/', 'NTPC, Group D, ALP, JE and Technician', 0, [r'(रेलवे|train driver|loco pilot|station master|ticket collector)']),
    ('Which MBA entrance exam should you take?', '/mba-entrance-exams/', 'CAT, XAT, SNAP, CMAT and MAT compared', 0, [r'(\\bmba\\b|management entrance|एमबीए)']),
    ('UGC NET or CSIR NET?', '/net-exams/', 'For college teaching and research fellowships', 0, [r'(professor|lecturer|jrf|phd)']),
]


def rows(exists):
    out = []
    for t, u, d, o, h in ROWS:
        if exists(u): out.append({'t': t, 'u': u, 'k': 'Start here', 'd': d, 'a': '', 'h': [p.replace('\\\\', '\\') for p in h], 'o': o})
        else: print('search_help: page missing, row left out:', u)
    return out
