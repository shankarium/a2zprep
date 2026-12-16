#!/usr/bin/env python3
"""A2Z Prep common pool (internal, never published as pages).

One master copy of every question and every study section, filed by subject and topic.
Exam pages (practice, study books, mocks) are built from the exam-wise files that this tool
keeps in step with the pool, so the site's URLs and pages stay the same.

Commands
  python3 tools/pool/pool.py build            Refresh the pool from the site's sources (data.json, mocks, chapters).
  python3 tools/pool/pool.py report           Counts by subject and topic, and which exams use each topic.
  python3 tools/pool/pool.py push PQ123       After editing a pool question, copy the edit to every exam page that uses it.
  python3 tools/pool/pool.py place EXAM TOPIC N [--subject S]
                                              Add N pool questions on TOPIC to EXAM's practice set (questions EXAM does not have yet).
  python3 tools/pool/pool.py add FILE.json    Add new questions to the pool and to every exam whose syllabus covers their topic.
  python3 tools/pool/pool.py mock EXAM OUT 'Subject:Topic=n,...'
                                              Draft a mock section file (tools/mocks/OUT.txt) from unused pool questions.
  python3 tools/pool/pool.py study TOPIC      List the study sections (chapter files and headings) filed under a topic.

Files written (all inside tools/pool/):
  questions.json  every distinct question once: id, subject, topic, subtopic, level, q, o, a, m, sc, uses[]
  study.json      every section of the shared chapters (tools/books/ch/*.md), filed by topic
  topics.json     the topic list per subject, with question counts and the exams that use each topic
"""
import difflib, glob, json, os, re, sys, collections

HERE = os.path.dirname(os.path.abspath(__file__))
TOOLS = os.path.dirname(HERE)
DATA = os.path.join(TOOLS, 'data.json')
MOCKS = os.path.join(TOOLS, 'mocks')
CH = os.path.join(TOOLS, 'books', 'ch')
OUT = lambda n: os.path.join(HERE, n)


def load(p): return json.load(open(p, encoding='utf-8'))


def save(p, v, indent=None):
    tmp = p + '.tmp'
    with open(tmp, 'w', encoding='utf-8') as f:
        json.dump(v, f, ensure_ascii=False, indent=indent)
    os.replace(tmp, p)


def norm(t): return re.sub(r'\s+', ' ', str(t)).strip()


def key(q, o): return (norm(q), tuple(norm(x) for x in o))


# ---------------------------------------------------------------- topic list
# Canonical topics come from data.json "topics". Extra rules file raw topic names under them.
EXTRA = {  # subject -> {canonical topic: [words that file a raw topic or a question under it]}
    'General Awareness': {
        'Ancient, medieval and modern history': ['history', 'mughal', 'maurya', 'gupta', 'freedom', 'national movement', 'renaissance', 'modern india', 'medieval', 'ancient'],
        'Indian polity and Constitution': ['polity', 'constitution', 'governance', 'parliament', 'laws', 'administration', 'article', 'amendment', 'rights'],
        'Indian and world geography': ['geography', 'river', 'environment', 'ecology', 'climate', 'soil', 'mountain', 'national park'],
        'Economy and banking': ['econom', 'bank', 'finance', 'money', 'budget', 'tax', 'gdp', 'inflation', 'trade', 'market', 'demand', 'cost', 'production', 'income', 'business', 'start-up', 'funding', 'rbi', 'insurance'],
        'Physics': ['physics'], 'Chemistry': ['chemistry'], 'Biology': ['biology', 'life science', 'health', 'disease', 'nutrition'],
        'Art and culture': ['culture', 'art', 'dance', 'music', 'festival', 'heritage', 'society'],
        'Sports': ['sport'], 'Books and authors': ['book', 'author'], 'Important days': ['important day', 'days'],
        'Government schemes': ['scheme', 'yojana', 'mission'], 'Current affairs': ['current', 'award', 'appointment', 'summit'],
    },
}

KW = {  # subject -> canonical topic -> words/phrases (regex, matched on lower-case text)
 'Quantitative Aptitude': {
  'Number system': [r'divisib', r'\bremainder', r'unit digit', r'prime', r'factors? of', r'number system', r'\bdigits?\b', r'decimal', r'fraction'],
  'HCF and LCM': [r'\bhcf\b', r'\blcm\b', r'\bgcd\b', r'highest common', r'least common'],
  'Simplification and approximation': [r'simplif', r'approximat', r'\bbodmas', r'value of \d', r'square root', r'cube root', r'√'],
  'Surds and indices': [r'\bsurd', r'\bindices', r'exponent', r'\blog', r'power of'],
  'Percentage': [r'per ?cent(?!.*(profit|loss|interest|discount))', r'%(?!.*(profit|loss|interest|discount|ratio))', r'percentage'],
  'Profit, loss and discount': [r'profit', r'\bloss\b', r'discount', r'cost price', r'selling price', r'marked price', r'\bmarks? (up|an item)'],
  'Simple and compound interest': [r'interest', r'\bamount\b.*years', r'compounded', r'principal'],
  'Ratio, proportion and partnership': [r'\bratio', r'proportion', r'partner', r'divided (among|between|in)', r'shares?\b'],
  'Average and ages': [r'average', r'\bmean\b', r'\bages?\b', r'years? old'],
  'Time and work': [r'can (do|finish|complete|build)', r'\bwork(ers|men)?\b', r'man-days', r'days to (finish|complete)', r'efficien'],
  'Pipes and cisterns': [r'\bpipes?\b', r'cistern', r'\btap\b', r'tank'],
  'Time, speed and distance': [r'\bspeed', r'km/h', r'distance', r'\btrains?\b', r'm/s', r'journey'],
  'Boats and streams': [r'stream', r'upstream', r'downstream', r'\bboat', r'\browing|\brows\b'],
  'Mixture and alligation': [r'mixture', r'alligation', r'\bmilk\b.*water', r'solution of'],
  'Algebra': [r'algebra', r'\bx\s*[+−-]\s*1/x', r'equation', r'identit', r'polynomial', r'\bx²|\bx\^2', r'linear', r'value of x'],
  'Geometry': [r'geometr', r'triangle', r'\bangle', r'circle', r'chord', r'tangent', r'polygon', r'parallel', r'congruen', r'similar'],
  'Mensuration': [r'mensuration', r'\barea\b', r'volume', r'perimeter', r'surface area', r'cylinder', r'\bcone', r'sphere', r'cube\b(?!.*paint)', r'cuboid', r'rectangle', r'square of side'],
  'Trigonometry': [r'trigonometr', r'\bsin\b|\bcos\b|\btan\b|\bsec\b|\bcot\b|\bcosec', r'sin ?θ|cos ?θ|tan ?θ|sin²|cos²'],
  'Heights and distances': [r'elevation', r'depression', r'height of (the|a) (tower|tree|building|pole)'],
  'Data interpretation': [r'\btable\b', r'chart', r'\bgraph', r'data interpretation', r'\bdi\b', r'caselet'],
  'Number series': [r'series', r'next (number|term)', r'missing (number|term)', r'wrong (number|term)'],
  'Quadratic equations': [r'quadratic', r'relation between x and y', r'x² −|x² \+'],
  'Probability': [r'probab', r'\bdice\b|\bdie\b', r'\bcoins?\b', r'cards? (is|are) drawn', r'at random', r'permutation', r'combination', r'arrange(d|ments)?\b', r'how many ways', r'committee'],
  'Statistics': [r'statistic', r'median', r'\bmode\b', r'standard deviation', r'variance', r'dispersion', r'central tendency', r'correlation', r'regression', r'index number', r'sampling', r'distribution'],
 },
 'Reasoning': {
  'Analogy': [r'analog', r' : .* :: ', r'related (word|number|letter)'],
  'Classification': [r'odd one', r'does not belong', r'odd (pair|number|word|letter)', r'classification'],
  'Number and alphabet series': [r'series', r'next (term|number|letter)', r'missing (term|letter)'],
  'Coding-decoding': [r'\bcode', r'coded', r'coding'],
  'Mathematical operations': [r"means '?[×÷+−-]", r'signs? (are|is) interchanged', r"'\+' means", r'mathematical operation'],
  'Missing number': [r'missing number', r'replace the question mark', r'which number (will|should) (replace|come)'],
  'Blood relations': [r'father|mother|brother|sister|son\b|daughter|uncle|aunt|cousin|grand|nephew|niece|husband|wife|related to'],
  'Direction sense': [r'\bnorth|\bsouth|\beast\b|\bwest\b|turns? (left|right)|direction|shadow'],
  'Order and ranking': [r'\brank', r'from the (left|right|top|bottom|front|back|end)', r'\bin a row', r'\bqueue', r'tallest|shortest|heaviest'],
  'Syllogism': [r'statements?:.*conclusions?:', r'syllogism', r'\ball .* are\b.*\bsome\b|\bsome .* are\b.*\bno\b'],
  'Inequality': [r'inequalit', r'[<>≤≥].*[<>≤≥]'],
  'Seating arrangement': [r'seating', r'\bsits?\b|\bsitting|\bseated|circular table|facing (north|south|the centre)'],
  'Puzzles': [r'puzzle', r'floor', r'\bboxes\b', r'scheduling|schedule', r'lives on', r'each of them'],
  'Dictionary order': [r'dictionary', r'alphabetical order'],
  'Venn diagram': [r'venn', r'diagram best represents'],
  'Statement and conclusion': [r'assumption', r'course of action', r'\binference', r'argument', r'strengthen|weaken', r'statement:', r'cause and effect', r'data sufficiency|statements? (i|ii) (alone|together)'],
  'Clock and calendar': [r'\bclock|\bhands of|o.clock|calendar|\bday of the week|monday|tuesday|wednesday|thursday|friday|saturday|sunday|leap year'],
  'Cube and dice': [r'\bcube|\bdice|\bdie\b|painted'],
  'Mirror and water image': [r'mirror|water image'],
  'Paper folding and cutting': [r'paper (is )?fold|punched'],
  'Embedded and counting figures': [r'how many (triangles|squares|rectangles)', r'counting figure', r'embedded'],
 },
 'English': {
  'Synonyms and antonyms': [r'synonym|antonym|similar in meaning|opposite in meaning|nearly the same|most nearly'],
  'One-word substitution': [r'one[- ]word substitut|single word for|one word for'],
  'Idioms and phrases': [r'idiom|phrase .* means|meaning of the (idiom|phrase)|phrasal verb'],
  'Spelling': [r'spell|misspel|mis-spel'],
  'Error spotting': [r'error|incorrect part|has an error|grammatically (in)?correct|subject.verb'],
  'Fill in the blanks': [r'fill in|blank|___|best fits|complete(s)? the sentence|preposition|article'],
  'Sentence improvement': [r'improve|improvement|replace the (underlined|bold)|substitute'],
  'Active and passive voice': [r'passive|active voice'],
  'Direct and indirect speech': [r'indirect|direct speech|narration|reported speech'],
  'Sentence rearrangement': [r'rearrang|logical (sequence|order)|para ?jumble|meaningful paragraph|come(s)? first|arrange the sentences'],
  'Cloze test': [r'cloze'],
  'Reading comprehension': [r'passage|according to the (author|text)|main idea|tone|author'],
  'Word swap and phrase replacement': [r'swap|interchange'],
 },
 'Computer': {
  'Computer basics and history': [r'generation|history|father of|abacus|charles babbage|basic'],
  'Input/output devices': [r'input|output|device|printer|scanner|mouse|keyboard|monitor|trackball'],
  'Memory and storage': [r'memory|ram\b|rom\b|storage|byte|cache|disk'],
  'Operating system and shortcuts': [r'operating system|windows|linux|shortcut|ctrl|software'],
  'MS Word, Excel, PowerPoint': [r'excel|word|powerpoint|spreadsheet|formula|cell'],
  'Internet and email': [r'internet|e-?mail|browser|url|http|www|website'],
  'Networking': [r'network|lan\b|wan\b|router|protocol|ip address|modem'],
  'Cyber security': [r'virus|malware|phishing|security|firewall|password|hack'],
 },
}
KW['Mathematics'] = KW['Quantitative Aptitude']


KW['General Awareness'] = {
  'Ancient, medieval and modern history': [r'histor', r'dynast', r'empire', r'emperor', r'sultan', r'mughal', r'maurya', r'gupta', r'chola', r'battle of', r'revolt', r'movement', r'satyagraha', r'viceroy', r'governor-general', r'congress session', r'freedom', r'independence', r'harappa', r'vedic', r'buddh', r'jain', r'ruler', r'\bking\b', r'founded the', r'samaj', r'mahajanapada', r'regiment', r'national army', r'\bina\b', r'british', r'treaty', r'reform', r'\bact of 1[89]'],
  'Indian polity and Constitution': [r'constitution', r'article \d', r'amendment', r'parliament', r'lok sabha', r'rajya sabha', r'president', r'prime minister', r'\bgovernor\b', r'supreme court', r'high court', r'fundamental', r'directive', r'schedule', r'election commission', r'panchayat', r'speaker', r'judiciary', r'\bwrit', r'\bbill\b', r'act, ?(19|20)\d\d', r'scheduled areas', r'citizenship', r'ordinance'],
  'Indian and world geography': [r'\briver', r'mountain', r'\bpeak', r'\bpass\b', r'plateau', r'desert', r'\blake', r'ocean', r'\bsea\b', r'strait', r'channel', r'island', r'\bsoil', r'climate', r'monsoon', r'latitude', r'tropic', r'national park', r'wildlife', r'sanctuary', r'forest', r'mangrove', r'\bdam\b', r'waterfall', r'\bfalls\b', r'\bcrop', r'mineral', r'western disturbance', r'rainfall', r'cyclone', r'wind', r'coriolis', r'earthquake', r'volcan', r'continent'],
  'Economy and banking': [r'econom', r'\bbank', r'\brbi\b', r'\brepo', r'inflation', r'\bgdp', r'\btax', r'\bgst\b', r'budget', r'fiscal', r'monetary', r'financ', r'market', r'\bsebi', r'nabard', r'insurance', r'currency', r'rupee', r'five-year plan', r'niti', r'\bdemand\b', r'\bsupply\b', r'deposit', r'\bloan', r'\bcredit'],
  'Physics': [r'\bforce of', r'\bmotion', r'velocity', r'accelerat', r'gravit', r'\benergy', r'\bcurrent\b', r'voltage', r'resist', r'magnet', r'\blens', r'mirror', r'\blight\b', r'\bsound', r'\bwave', r'frequency', r'\bheat\b', r'temperature', r'pressure', r'density', r'unit of', r'si unit', r'\bfuse', r'electric'],
  'Chemistry': [r'chemical', r'\bacid', r'\bbase\b', r'\bsalt', r'\bph\b', r'\belement', r'compound', r'\bmetal', r'\bgas\b', r'oxide', r'formula', r'\batom', r'molecul', r'reaction', r'\bore\b', r'alloy'],
  'Biology': [r'vitamin', r'disease', r'\bcells?\b', r'\borgan', r'gland', r'\bblood', r'hormone', r'enzyme', r'\bplant', r'photosynth', r'bacteri', r'virus', r'protein', r'human body', r'digest', r'kidney', r'\bbrain', r'\bheart', r'nutrition', r'deficien', r'genetic', r'\bdna'],
  'Art and culture': [r'\bdance', r'\bmusic', r'festival', r'painting', r'temple', r'monument', r'heritage', r'\bfolk', r'classical', r'architecture', r'sculpture', r'gharana', r'instrument'],
  'Sports': [r'\bcup\b', r'trophy', r'olympic', r'cricket', r'football', r'hockey', r'tennis', r'badminton', r'\bchess', r'athlet', r'\bgames\b', r'\bsport'],
  'Books and authors': [r'\bwrote\b', r'written by', r'\bauthor', r'\bbook\b', r'\bnovel', r'autobiograph'],
  'Important days': [r'day is (celebrated|observed)', r'observed (on|every)', r'celebrated on', r'world [a-z ]+ day', r'national [a-z ]+ day'],
  'Government schemes': [r'scheme', r'yojana', r'\bmission\b', r'abhiyan', r'programme'],
  'Current affairs': [r'\b202[4-7]\b', r'appointed', r'was named', r'announced', r'launched in', r'summit', r'awarded', r'\bprize', r'\bindex\b'],
  'State GK': [r'\b(kerala|tamil nadu|uttar pradesh|bihar|madhya pradesh|rajasthan|maharashtra|west bengal|karnataka|odisha|gujarat|punjab|assam)\b'],
}
KW['General Hindi'] = {'Hindi grammar': [r'संधि|समास|विलोम|पर्याय|मुहावर|लोकोक्ति|वचन|लिंग|कारक|उपसर्ग|प्रत्यय|अलंकार|रस|छंद|वाक्य|शब्द|वर्तनी|तत्सम|तद्भव']}

SEC_NAME_SUBJ = [  # words in a mock section's title -> subject
  (r'general (awareness|knowledge|studies|science)|current|history|polity|geography|economy|static gk|\bgk\b|science|environment|social|evs|state|rajasthan|uttar pradesh|madhya pradesh|kerala|tamil nadu|bihar|governance|art and culture', 'General Awareness'),
  (r'arithmetic|quant|numerical|mathematic|maths|numeric|data interpretation|data analysis', 'Quantitative Aptitude'),
  (r'reasoning|mental ability|intelligence|aptitude|logical|analytical', 'Reasoning'),
  (r'english|verbal|reading comprehension', 'English'),
  (r'hindi|हिन्दी|हिंदी', 'General Hindi'), (r'malayalam|മലയാള', 'Malayalam'), (r'tamil|தமிழ்', 'Tamil'),
  (r'computer|ict|cyber', 'Computer'), (r'child development|pedagogy|psychology', 'Child Development & Pedagogy'),
  (r'teaching|research aptitude', 'Teaching & Research Aptitude'), (r'account|audit|tax|commerce|business|economics|statistics', 'Commerce & Accountancy'),
  (r'law|legal|criminal', 'Legal Reasoning'), (r'physics', 'Physics'), (r'chemistry', 'Chemistry'), (r'botany|zoology|biology', 'Biology'),
  (r'ethic|moral', 'Ethics'), (r'engineering|paper i\b|general studies and engineering', 'General Awareness'),
]


def section_titles():
    src = open(os.path.join(TOOLS, 'build.py'), encoding='utf-8').read()
    return {f: t for t, f in re.findall(r"\('([^']+)', '([a-z0-9_]+)', [\d.]", src)}


def section_subject(fname, titles):
    t = titles.get(fname, '').lower()
    for pat, subj in SEC_NAME_SUBJ:
        if t and re.search(pat, t): return subj
    return mock_subject(fname)


LOW = {'State GK': 0.5, 'Current affairs': 0.6, 'Physics': 0.8}  # weaker evidence: win only when nothing stronger matches


def kw_topic(subject, text):
    """Canonical topic with the most keyword hits in the text (ties go to the earlier topic)."""
    t = ' ' + re.sub(r'<[^>]+>', ' ', text).lower() + ' '
    best, bs = None, 0
    for c, pats in KW.get(subject, {}).items():
        hits = sum(len(re.findall(p, t)) > 0 for p in pats) + sum(min(len(re.findall(p, t)), 3) for p in pats) * 0.1
        hits *= LOW.get(c, 1)
        if hits > bs: best, bs = c, hits
    return best

STATE_GK = ['kerala', 'tamil nadu', 'uttar pradesh', 'bihar', 'madhya pradesh', 'rajasthan', 'maharashtra', 'delhi', 'karnataka', 'andhra', 'telangana', 'gujarat']


def topic_lists(D):
    return {s: [t.strip() for t in v.split('·')] for s, v in D['topics'].items()}


def file_topic(subject, raw, TL, cache={}):
    """Return (canonical topic, subtopic) for a raw topic name. The raw name is kept as the subtopic."""
    k = (subject, raw)
    if k in cache: return cache[k]
    cands = TL.get(subject, [])
    r = raw.lower()
    res = None
    for c in cands:  # exact or contained match
        if r == c.lower() or (len(r) > 3 and (r in c.lower() or c.lower() in r)):
            res = c; break
    if not res and subject == 'General Awareness':
        if any(s in r for s in STATE_GK): res = 'State GK'
        else:
            for c, words in EXTRA['General Awareness'].items():
                if any(w in r for w in words): res = c; break
    if not res:
        res = kw_topic(subject, raw)
    if not res:  # closest canonical name, if reasonably close
        best = difflib.get_close_matches(r, [c.lower() for c in cands], n=1, cutoff=0.55)
        if best: res = next(c for c in cands if c.lower() == best[0])
    if not res:  # word overlap
        rw = set(re.findall(r'[a-z]{4,}', r))
        sc = sorted(((len(rw & set(re.findall(r'[a-z]{4,}', c.lower()))), c) for c in cands), reverse=True)
        res = sc[0][1] if sc and sc[0][0] else 'Other'
    cache[k] = (res, raw)
    return cache[k]


# ---------------------------------------------------------------- mocks
SEC_SUBJ = [('ga', 'General Awareness'), ('gk', 'General Awareness'), ('gs', 'General Awareness'), ('ca', 'General Awareness'), ('sci', 'General Awareness'),
            ('ind', 'General Awareness'), ('eco', 'General Awareness'), ('mat', 'Quantitative Aptitude'), ('qa', 'Quantitative Aptitude'), ('quant', 'Quantitative Aptitude'),
            ('rsn', 'Reasoning'), ('lr', 'Reasoning'), ('en', 'English'), ('eng', 'English'), ('comp', 'Computer'), ('cdp', 'Child Development & Pedagogy'),
            ('hin', 'General Hindi'), ('eth', 'Ethics'), ('law', 'Legal Reasoning'), ('phy', 'Physics'), ('chem', 'Chemistry'), ('bio', 'Biology')]


def mock_subject(name):
    tail = name.split('_', 1)[-1].lower()
    for k, s in SEC_SUBJ:
        if tail == k or tail.startswith(k) or tail.endswith(k): return s
    return 'Other'


def topic_by_text(subject, text, TL, words_cache={}):
    """File a mock question under a topic by the words of the topic names that appear in it."""
    t = text.lower()
    if subject in KW:
        return kw_topic(subject, text) or 'Unsorted'
    if subject == 'General Awareness':
        for c, words in EXTRA['General Awareness'].items():
            if any(re.search(r'\b' + re.escape(w), t) for w in words): return c
    for c in TL.get(subject, []):
        ws = words_cache.setdefault(c, [w for w in re.findall(r'[a-z]{4,}', c.lower()) if w not in ('and', 'with', 'their')])
        if any(re.search(r'\b' + re.escape(w[:6]), t) for w in ws): return c
    return 'Unsorted'


def read_mock(path):
    """Yield (passage, block, parsed) for each question in a mock section file."""
    cur = ''
    for b in open(path, encoding='utf-8').read().split('\n\n'):
        b = b.strip()
        if b.startswith('P:'): cur = '' if b[2:].strip() == '-' else b[2:].strip()
        elif b.startswith('Q:'):
            lines = b.split('\n'); q = []; o = []; a = None; m = ''
            for ln in lines:
                if re.match(r'^[A-E]\) ', ln): o.append(ln[3:])
                elif ln.startswith('ANS:'): a = 'ABCDE'.index(ln[4:].strip()[:1]) if ln[4:].strip()[:1] in 'ABCDE' else None
                elif ln.startswith('EXP:'): m = ln[4:].strip()
                elif not o: q.append(ln[2:].strip() if ln.startswith('Q:') else ln)
            yield cur, b, dict(q='\n'.join(q).strip(), o=o, a=a, m=m)
        elif cur and not b.startswith('#'): cur += '\n\n' + b


# ---------------------------------------------------------------- study
def study_sections(TL):
    out = []
    src = open(os.path.join(TOOLS, 'build.py'), encoding='utf-8').read()
    i = src.index('READER = ['); j = src.index('\n]\n', i)
    reader = eval(src[i + len('READER = '):j + 2])
    ns = os.path.join(HERE, 'new_study.json')
    if os.path.exists(ns):
        reader += [(c['slug'], c['title'], c['group'], [c['file']]) for c in load(ns)]
    GROUP_SUBJ = [('Mathematics', 'Quantitative Aptitude'), ('Reasoning', 'Reasoning'), ('English', 'English'), ('General Knowledge', 'General Awareness'),
                  ('Science and Computers', 'General Awareness'), ('CTET', 'Child Development & Pedagogy'), ('UGC NET', 'Teaching & Research Aptitude'),
                  ('Physics, Chemistry and Mathematics', 'Physics'), ('Biology', 'Biology'), ('Commerce', 'Commerce & Accountancy'), ('CA Foundation', 'Commerce & Accountancy'),
                  ('Law', 'Legal Reasoning')]
    for slug, title, group, files in reader:
        gs = next((v for k, v in GROUP_SUBJ if group.startswith(k)), 'General Awareness')
        for f in files:
            p = os.path.join(TOOLS, 'books', 'th', f + '.md')
            if not os.path.exists(p): continue
            txt = open(p, encoding='utf-8').read()
            parts = re.split(r'^## (.+)$', txt, flags=re.M)
            for k in range(1, len(parts), 2):
                head, body = parts[k].strip(), parts[k + 1]
                subj = gs
                if gs in ('Physics', 'Quantitative Aptitude'):  # mixed groups: decide by the heading
                    for sname in ('Quantitative Aptitude', 'Reasoning'):
                        if kw_topic(sname, head): subj = sname; break
                    if gs == 'Physics' and re.search(r'chem|bond|organic|mole|acid|element', head.lower()): subj = 'Chemistry'
                    elif gs == 'Physics' and re.search(r'matri|integra|differen|limit|vector|probab|function|complex|series|conic|coordinate|binomial|permut|set', head.lower()): subj = 'Mathematics'
                # file by the heading across the main subjects first; fall back to the library group's subject
                topic = None
                for sname in ('Computer', 'English', 'Reasoning', 'Quantitative Aptitude'):
                    tt = kw_topic(sname, head)
                    if tt and (sname != 'Quantitative Aptitude' or gs in ('Quantitative Aptitude', 'Reasoning') or re.search(r'arithmet|quant|math|numer|aptitude', group.lower() + ' ' + title.lower())):
                        if sname == 'Computer' and group.startswith('English'): continue  # e.g. 'One-Word Substitution' is not MS Word
                        if sname == 'Computer' and not re.search(r'computer|internet|e-?mail|software|hardware|network|cyber|memory|excel|word|ms office|operating|input|output dev|storage|keyboard|shortcut', head.lower()): continue
                        subj, topic = sname, tt; break
                topic = topic or kw_topic(subj, head) or kw_topic(subj, body[:600]) or topic_by_text(subj, head + ' ' + body[:400], TL)
                out.append(dict(id=f'{f}#{k // 2 + 1}', file=f'tools/books/th/{f}.md', page=f'/study/{slug}/', library=title, group=group, heading=head,
                                subject=subj, topic=topic, words=len(re.findall(r'\w+', body))))
    subj_of_file = lambda f: ('Quantitative Aptitude' if re.match(r'(maths|quant|arith|di)', f) else 'Reasoning' if f.startswith('reason') else
                              'English' if f.startswith('eng') else 'Computer' if f.startswith('comp') else 'Child Development & Pedagogy' if f.startswith(('cdp', 'ctet')) else
                              'General Awareness')
    for p in sorted(glob.glob(os.path.join(CH, '*.md'))):
        f = os.path.basename(p)[:-3]; txt = open(p, encoding='utf-8').read()
        subj = subj_of_file(f)
        h1 = (re.search(r'^# (.+)$', txt, re.M) or [None, f])[1]
        parts = re.split(r'^## (.+)$', txt, flags=re.M)
        for i in range(1, len(parts), 2):
            head, body = parts[i].strip(), parts[i + 1]
            words = len(re.findall(r'\w+', body))
            topic = topic_by_text(subj, head + ' ' + body[:400], TL)
            out.append(dict(id=f'{f}#{i // 2 + 1}', file=f'tools/books/ch/{f}.md', chapter=h1, heading=head, subject=subj, topic=topic, words=words))
    return out


# ---------------------------------------------------------------- build
def build():
    D = load(DATA); TL = topic_lists(D)
    TL.setdefault('General Awareness', []).append('State GK')
    groups = collections.OrderedDict()
    for q in D['questions']:
        k = key(q['q'], q['o'])
        g = groups.get(k)
        if not g:
            topic, sub = file_topic(q['s'], q['t'], TL)
            if topic == 'Other' and q['s'] in KW:
                topic = kw_topic(q['s'], q['q']) or 'Other'
            g = groups[k] = dict(id=None, subject=q['s'], topic=topic, subtopic=sub, level=q.get('l'), q=q['q'], o=q['o'], a=q['a'],
                                 m=q.get('m', ''), sc=q.get('sc', ''), uses=[])
        g['uses'].append(dict(kind='practice', exam=q['x'], id=q['id']))
    # stable pool ids: keep ids given in an earlier build
    old = {}
    if os.path.exists(OUT('questions.json')):
        for p in load(OUT('questions.json')): old[key(p['q'], p['o'])] = (p['id'], p)
    used_ids = {v[0] for v in old.values()}
    nxt = max([int(i[2:]) for i in used_ids if i.startswith('PQ')] + [0]) + 1
    for k, g in groups.items():
        if k in old:
            g['id'] = old[k][0]
            for f in ('topic', 'subtopic'):  # keep any manual re-filing
                if old[k][1].get('locked'): g[f] = old[k][1][f]
        else:
            g['id'] = f'PQ{nxt}'; nxt += 1
    TITLES = section_titles()
    # mock questions: filed in the same pool, with their mock section as the use
    for path in sorted(glob.glob(os.path.join(MOCKS, '*.txt'))):
        name = os.path.basename(path)[:-4]
        subj = section_subject(name, TITLES)
        for passage, block, p in read_mock(path):
            if not p['o'] or p['a'] is None: continue
            k = key((passage + '\n\n' if passage else '') + p['q'], p['o'])
            g = groups.get(k)
            if not g:
                if k in old: pid = old[k][0]
                else: pid = f'PQ{nxt}'; nxt += 1
                g = groups[k] = dict(id=pid, subject=subj, topic=topic_by_text(subj, p['q'], TL), subtopic='', level=None, q=p['q'], o=p['o'], a=p['a'],
                                     m=p['m'], sc='', passage=passage or None, uses=[])
            g['uses'].append(dict(kind='mock', file=name))
    pool = list(groups.values())
    save(OUT('questions.json'), pool)
    study = study_sections(TL)
    save(OUT('study.json'), study, indent=1)
    # topic summary
    T = collections.OrderedDict()
    for s, ts in TL.items():
        for t in ts: T[(s, t)] = dict(subject=s, topic=t, questions=0, practice=0, mock=0, study_sections=0, exams=set())
    for p in pool:
        r = T.setdefault((p['subject'], p['topic']), dict(subject=p['subject'], topic=p['topic'], questions=0, practice=0, mock=0, study_sections=0, exams=set()))
        r['questions'] += 1
        if any(u['kind'] == 'practice' for u in p['uses']): r['practice'] += 1
        if any(u['kind'] == 'mock' for u in p['uses']): r['mock'] += 1
        r['exams'] |= {u['exam'] for u in p['uses'] if u['kind'] == 'practice'}
    for s in study:
        r = T.setdefault((s['subject'], s['topic']), dict(subject=s['subject'], topic=s['topic'], questions=0, practice=0, mock=0, study_sections=0, exams=set()))
        r['study_sections'] += 1
        r['study_words'] = r.get('study_words', 0) + s['words']
    save(OUT('topics.json'), [dict(v, exams=sorted(v['exams'])) for v in T.values()], indent=1)
    np = sum(1 for p in pool if any(u['kind'] == 'practice' for u in p['uses']))
    nm = sum(1 for p in pool if any(u['kind'] == 'mock' for u in p['uses']))
    print(f'pool: {len(pool)} distinct questions ({np} used in practice, {nm} in mocks), {len(study)} study sections, {len(T)} topics')
    return pool


# ---------------------------------------------------------------- tools that send pool content to exams
def push(pid):
    """Copy an edited pool question into every practice copy (data.json) and mock file that uses it."""
    pool = {p['id']: p for p in load(OUT('questions.json'))}
    p = pool[pid]; D = load(DATA); n = 0
    ids = {u['id'] for u in p['uses'] if u['kind'] == 'practice'}
    for q in D['questions']:
        if q['id'] in ids:
            q.update(q=p['q'], o=p['o'], a=p['a'], m=p['m'], sc=p.get('sc', q.get('sc', ''))); n += 1
    save(DATA, D, indent=None) if n else None
    print(f'{pid}: updated {n} practice copies. Mock files using it: {[u["file"] for u in p["uses"] if u["kind"] == "mock"]} (edit those by hand: mock order and passages are fixed).')


def exam_subjects(D, exam):
    return {q['s'] for q in D['questions'] if q['x'] == exam}


def place(exam, topic, n, subject=None):
    """Give EXAM n more practice questions on TOPIC from the pool (ones it does not have yet)."""
    D = load(DATA); pool = load(OUT('questions.json'))
    have = {key(q['q'], q['o']) for q in D['questions'] if q['x'] == exam}
    subs = {subject} if subject else exam_subjects(D, exam)
    cands = [p for p in pool if p['topic'] == topic and p['subject'] in subs and key(p['q'], p['o']) not in have and not p.get('passage')
             and len(p['o']) >= 2]
    ids = [int(re.sub(r'\D', '', q['id']) or 0) for q in D['questions']]
    nxt = max(ids) + 1
    added = []
    for p in cands[:n]:
        nid = f'P{nxt}'; nxt += 1
        D['questions'].append(dict(id=nid, t=p['subtopic'] or p['topic'], ex=[exam], l=p.get('level') or 'M', q=p['q'], o=p['o'], a=p['a'], m=p['m'], sc=p.get('sc', ''),
                                   s=p['subject'], x=exam))
        p['uses'].append(dict(kind='practice', exam=exam, id=nid)); added.append(nid)
    save(DATA, D); save(OUT('questions.json'), pool)
    print(f'{exam}: added {len(added)} questions on {topic} ({len(cands)} were available)')


def add(path):
    """Add new questions (list of {subject, topic, q, o, a, m, level, exams?}) to the pool and to the exams that need them.
    Without 'exams', every exam whose practice set already covers that subject and topic receives a copy."""
    D = load(DATA); pool = load(OUT('questions.json')); new = load(path)
    have = {key(p['q'], p['o']) for p in pool}
    by_topic = collections.defaultdict(set)
    for p in pool:
        for u in p['uses']:
            if u['kind'] == 'practice': by_topic[(p['subject'], p['topic'])].add(u['exam'])
    nxtp = max(int(p['id'][2:]) for p in pool) + 1
    nxtq = max(int(re.sub(r'\D', '', q['id']) or 0) for q in D['questions']) + 1
    na = nc = 0
    for x in new:
        if key(x['q'], x['o']) in have: print('skip (already in pool):', x['q'][:60]); continue
        exams = x.get('exams') or sorted(by_topic[(x['subject'], x['topic'])])
        p = dict(id=f'PQ{nxtp}', subject=x['subject'], topic=x['topic'], subtopic=x.get('subtopic', ''), level=x.get('level', 'M'), q=x['q'], o=x['o'], a=x['a'],
                 m=x.get('m', ''), sc=x.get('sc', ''), uses=[]); nxtp += 1
        for ex in exams:
            nid = f'P{nxtq}'; nxtq += 1
            D['questions'].append(dict(id=nid, t=p['subtopic'] or p['topic'], ex=[ex], l=p['level'], q=p['q'], o=p['o'], a=p['a'], m=p['m'], sc=p['sc'], s=p['subject'], x=ex))
            p['uses'].append(dict(kind='practice', exam=ex, id=nid)); nc += 1
        pool.append(p); have.add(key(p['q'], p['o'])); na += 1
    save(DATA, D); save(OUT('questions.json'), pool)
    print(f'added {na} questions to the pool, {nc} exam copies')


def mock(exam_label, out, spec):
    """Write tools/mocks/OUT.txt from pool questions not yet used in any mock. spec: 'Subject:Topic=n,...'"""
    pool = load(OUT('questions.json')); lines = [f'# {exam_label}: drafted from the A2Z Prep pool. Check every question before use.\n']
    for part in spec.split(','):
        st, n = part.rsplit('=', 1); s, t = st.split(':', 1)
        c = [p for p in pool if p['subject'] == s.strip() and p['topic'] == t.strip() and not any(u['kind'] == 'mock' for u in p['uses']) and not p.get('passage')
             and 2 <= len(p['o']) <= 5][:int(n)]
        for p in c:
            lines.append('Q: ' + p['q'] + '\n' + '\n'.join(f'{"ABCDE"[i]}) {o}' for i, o in enumerate(p['o'])) + f'\nANS: {"ABCDE"[p["a"]]}\nEXP: {p["m"]}\n')
        print(f'{s}/{t}: {len(c)} of {n}')
    open(os.path.join(MOCKS, out + '.txt'), 'w', encoding='utf-8').write('\n'.join(lines))


def report():
    T = load(OUT('topics.json'))
    for s in dict.fromkeys(r['subject'] for r in T):
        rows = [r for r in T if r['subject'] == s]
        print(f"\n{s}: {sum(r['questions'] for r in rows)} questions, {sum(r['study_sections'] for r in rows)} study sections")
        for r in rows:
            print(f"  {r['topic'][:42]:42} q={r['questions']:4} practice={r['practice']:4} mock={r['mock']:4} study={r['study_sections']:3} exams={len(r['exams'])}")


def study(topic):
    for s in load(OUT('study.json')):
        if s['topic'] == topic: print(f"{s['file']}  ##{s['heading']}  ({s['words']} words)")


if __name__ == '__main__':
    a = sys.argv[1:] or ['build']
    if a[0] == 'build': build()
    elif a[0] == 'report': report()
    elif a[0] == 'push': push(a[1])
    elif a[0] == 'place': place(a[1], a[2], int(a[3]), a[5] if len(a) > 5 and a[4] == '--subject' else None)
    elif a[0] == 'add': add(a[1])
    elif a[0] == 'mock': mock(a[1], a[2], a[3])
    elif a[0] == 'study': study(a[1])
    else: print(__doc__)
