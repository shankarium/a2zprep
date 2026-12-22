"""Round 4 study books: exams that had no study material page. Chapters come from the shared library, plus new Karnataka and West Bengal chapters."""
READER = [
    ('karnataka-gk', 'Karnataka: History, Geography, Polity and Culture', 'Karnataka (KPSC)', ['karnataka']),
    ('west-bengal-gk', 'West Bengal: History, Geography, Polity and Culture', 'West Bengal (WBPSC)', ['west_bengal']),
]
_GS = [('Indian History', ['upsc_his1', 'upsc_his2', 'upsc_his3', 'upsc_his4']), ('Indian Polity and Governance', ['upsc_pol1', 'upsc_pol2', 'upsc_pol3', 'upsc_pol4']),
       ('Indian and World Geography', ['upsc_geo1', 'upsc_geo2', 'upsc_geo3']), ('Indian Economy', ['upsc_eco1', 'upsc_eco2']),
       ('Environment, Science and Technology', ['upsc_env1', 'upsc_env2', 'upsc_sci1', 'upsc_sci2']), ('Current Affairs and International Relations', ['current', 'upsc_ir1'])]
_CSAT = ('Aptitude and Reasoning (CSAT)', ['upsc_csat1', 'reasoning', 'maths_a'])
def _state(name, files, csat=True, extra=()):
    L = [(name, files)] + _GS + ([_CSAT] if csat else []) + list(extra)
    return [(f'Part {i + 1}: {t}', f) for i, (t, f) in enumerate(L)]
_B = [  # (book slug, title, exam, parts, scope)
    ('uppsc-pcs', 'UPPSC PCS: Uttar Pradesh and General Studies', 'UPPCS', _state('Uttar Pradesh', ['up', 'up_deep'], extra=[('General Hindi', ['hindi', 'hindi_deep'])]), 'the UPPSC PCS prelims (General Studies and CSAT), with two chapters on Uttar Pradesh and General Hindi for the mains'),
    ('rpsc-ras', 'RPSC RAS: Rajasthan and General Studies', 'RAS', _state('Rajasthan', ['raj', 'rjcet_pyq'], extra=[('General Hindi and English', ['hindi', 'english'])]), 'the RPSC RAS prelims, with Rajasthan first, and language chapters for the mains'),
    ('mpsc-rajyaseva', 'MPSC Rajyaseva: Maharashtra and General Studies', 'MPSCRS', _state('Maharashtra', ['maha', 'mpscc_pyq']), 'the MPSC Rajyaseva prelims (General Studies and CSAT), with Maharashtra first'),
    ('tnpsc-group-1', 'TNPSC Group 1: Tamil Nadu and General Studies', 'TNG1', _state('Tamil Nadu', ['tn_his', 'tn_eco'], extra=[('Tamil Eligibility Test', ['tn_tamil1', 'tn_tamil2'])]), 'the TNPSC Group 1 prelims, with Tamil Nadu first, and Tamil chapters for the eligibility test'),
    ('kerala-kas', 'Kerala KAS: Kerala and General Studies', 'KAS', _state('Kerala', ['kerala'], extra=[('Malayalam and English', ['malayalam', 'english'])]), 'the Kerala KAS prelims, with Kerala first, and Malayalam and English'),
    ('kpsc-kas', 'KPSC KAS: Karnataka and General Studies', 'KPSCGP', _state('Karnataka', ['karnataka']), 'the KPSC KAS (Gazetted Probationers) prelims, with a full chapter on Karnataka'),
    ('wbcs', 'WBCS: West Bengal and General Studies', 'WBCS', _state('West Bengal', ['west_bengal'], extra=[('English Composition', ['english', 'pool_eng1'])]), 'the WBCS prelims, with a full chapter on West Bengal, and English composition'),
    ('clat', 'CLAT UG: Legal, English, Reasoning, GK and Quantitative Techniques', 'CLAT', [('Part 1: Legal Reasoning Basics', ['csx_p1', 'ca_law', 'law']), ('Part 2: The Constitution and Rights', ['polity', 'upsc_pol4']), ('Part 3: English Language', ['cuet_lang', 'english', 'pool_eng1']), ('Part 4: Logical Reasoning', ['mba', 'pool_rsn1', 'reasoning']), ('Part 5: Quantitative Techniques', ['pool_qa1', 'maths_a']), ('Part 6: Current Affairs and General Knowledge', ['current', 'ga2', 'ga3', 'upsc_ir1'])], 'all five sections of CLAT UG. CLAT gives you the legal principle in the passage, so read the law chapters to become quick with legal words, not to learn sections by heart'),
    ('clat-pg', 'CLAT PG: Constitutional Law and Other Law Subjects', 'CLATPG', [('Part 1: Constitutional Law', ['upsc_pol1', 'upsc_pol2', 'upsc_pol3', 'upsc_pol4']), ('Part 2: Jurisprudence, Interpretation, Administrative Law and Torts', ['csx_p1']), ('Part 3: Criminal Law', ['law']), ('Part 4: Contract and Business Laws', ['ca_law', 'cai_p2']), ('Part 5: Company Law', ['csx_p2']), ('Part 6: Labour Laws', ['csx_p3']), ('Part 7: Economic and Intellectual Property Laws', ['csx_p6']), ('Part 8: Tax Law', ['csx_p7']), ('Part 9: Human Rights and Security', ['capf_security'])], 'the main CLAT PG subjects: Constitutional Law and the other law subjects of the LL.B. course. Family law is not covered in these notes yet'),
    ('csir-net', 'CSIR NET: General Aptitude and Subject Basics', 'CSIRNET', [('Part 1: General Aptitude (Part A)', ['gate_ga', 'reasoning', 'maths_a']), ('Part 2: Mathematical Sciences', ['jam_math', 'gate_em']), ('Part 3: Physical Sciences', ['jam_phy']), ('Part 4: Chemical Sciences: the base', ['pcm_che1', 'pcm_che2', 'pcm_che3', 'pcm_che4', 'pcm_che5']), ('Part 5: Life Sciences: the base', ['neet_bio2', 'neet_bio3', 'neet_bio4', 'neet_bio5'])], 'General Aptitude (Part A) in full, B.Sc. level Mathematics and Physics, and the Class 12 base for Chemistry and Life Sciences. Part C needs your M.Sc. books as well'),
    ('sainik-school-aissee', 'Sainik School Entrance (AISSEE): Class 6 and Class 9', 'AISSEE', [('Part 1: Class 6 Mathematics', ['aissee6_maths']), ('Part 2: Class 6 Intelligence, English and GK', ['aissee6_gk']), ('Part 3: Class 9 Mathematics', ['aissee9_maths']), ('Part 4: Class 9 General Science', ['aissee9_science']), ('Part 5: Class 9 Social Science, English and Intelligence', ['aissee9_social'])], 'both AISSEE papers: Class 6 (Mathematics, Intelligence, Language and GK) and Class 9 (Mathematics, Science, Social Science, English and Intelligence)'),
]
WEBBOOKS = [(s, t, [k], None) for s, t, k, p, c in _B]
WEB_PARTS = {s: p for s, t, k, p, c in _B}
WEB_SCOPE = {'uppsc-pcs': 'UPPSC PCS prelims', 'rpsc-ras': 'RPSC RAS prelims', 'mpsc-rajyaseva': 'MPSC Rajyaseva prelims', 'tnpsc-group-1': 'TNPSC Group 1 prelims', 'kerala-kas': 'Kerala KAS prelims',
             'kpsc-kas': 'KPSC KAS prelims', 'wbcs': 'WBCS prelims', 'clat': 'CLAT UG', 'clat-pg': 'CLAT PG', 'csir-net': 'CSIR NET', 'sainik-school-aissee': 'AISSEE Class 6 and Class 9'}
WEBBOOK_OF = {k: s for s, t, k, p, c in _B}
CODES = set(WEBBOOK_OF)
import re
_GEN = [  # syllabus point -> chapters that cover it (first match wins)
    (r'interpersonal|communication skill', ['upsc_csat1']), (r'current (events|affairs)|passages on news', ['current', 'upsc_ir1']), (r'world history|modern world', ['deeper']),
    (r'indian national movement(?! .*history)', ['upsc_his3']), (r'environment|ecology', ['upsc_env1', 'upsc_env2']), (r'general science|science and technology', ['upsc_sci1', 'upsc_sci2']),
    (r'decision making|comprehension(?!.*marathi)', ['upsc_csat1']), (r'reasoning|mental ability|puzzle|arguments', ['reasoning', 'mba']), (r'simplification|percentage|ratio|interest|numeracy|mathematics|aptitude', ['maths_a']),
    (r'general hindi', ['hindi']), (r'malayalam', ['malayalam']), (r'english', ['english']), (r'history of india|indian history|history \(india|humanities', ['upsc_his1', 'upsc_his2', 'upsc_his3']), (r'national movement', ['upsc_his3']),
    (r'econom|planning', ['upsc_eco1', 'upsc_eco2']), (r'polity|constitution|governance', ['upsc_pol1', 'upsc_pol2', 'upsc_pol3']), (r'geography', ['upsc_geo2', 'upsc_geo1']), (r'general studies of national', ['upsc_pol1', 'upsc_his3', 'upsc_geo2'])]
_OWN = {
    'UPPCS': [(r'history of india', ['up', 'upsc_his3']), (r'geography', ['upsc_geo2', 'up_deep'])],
    'RAS': [(r'^history, art.*rajasthan', ['raj']), (r'geography of rajasthan|economy of rajasthan|system of rajasthan', ['raj'])],
    'MPSCRS': [(r'maharashtra', ['maha', 'upsc_his3', 'upsc_geo2'])],
    'TNG1': [(r'tamil nadu.*(movement)|movements in tamil', ['tn_his']), (r'development administration', ['tn_eco'])],
    'KAS': [(r'cultural heritage|history \(india and kerala', ['kerala', 'upsc_his3'])],
    'KPSCGP': [(r'karnataka', ['karnataka'])],
    'WBCS': [(r'west bengal', ['west_bengal', 'upsc_geo2'])],
    'CLAT': [(r'legal', ['csx_p1', 'ca_law']), (r'passages of about', ['cuet_lang']), (r'ratios', ['pool_qa1', 'maths_a']), (r'arguments', ['mba', 'pool_rsn1'])],
    'CLATPG': [(r'constitutional', ['upsc_pol1', 'upsc_pol2', 'upsc_pol3']), (r'jurisprudence|administrative|torts', ['csx_p1']), (r'contract', ['ca_law']), (r'criminal', ['law']), (r'company', ['csx_p2']), (r'tax', ['csx_p7']), (r'environmental', ['upsc_env2']), (r'labour', ['csx_p3'])],
    'CSIRNET': [(r'aptitude', ['gate_ga']), (r'postgraduate', ['jam_math', 'jam_phy'])],
}
_AIS = {'Class 6: Mathematics': ['aissee6_maths'], 'Class 6: ': ['aissee6_gk'], 'Class 9: Mathematics': ['aissee9_maths'], 'Class 9: General Science': ['aissee9_science'], 'Class 9: ': ['aissee9_social']}
_STOP = set('and of the in to a with class for questions marks'.split())


def auto(code, subj, it, chapters):
    """Note headings for a syllabus point of the round-4 books, found by rule."""
    if code not in CODES: return []
    heads = lambda fs: [x['title'] for f in fs for c in chapters if f in c['files'] for x in c['secs']]
    if code == 'AISSEE':
        fs = next((v for k, v in _AIS.items() if subj.startswith(k)), None)
        if not fs: return []
        w = {re.sub(r's$', '', y) for y in re.findall(r'[a-z]{3,}', it.lower())} - _STOP
        sc = []
        for c in chapters:
            if not set(fs) & set(c['files']): continue
            for x in c['secs']:
                t = (x['title'] + ' ' + x['title'] + ' ' + re.sub('<[^>]+>', ' ', x['html'])).lower(); n = sum(min(t.count(y), 6) + 8 * (y in x['title'].lower()) for y in w)
                if n: sc.append((n, x['title']))
        return [max(sc)[1]] if sc else []
    for rx, fs in _OWN.get(code, []) + _GEN:
        if re.search(rx, it, re.I):
            h = heads(fs); return h[:14]
    return []
