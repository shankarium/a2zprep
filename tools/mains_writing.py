"""Mains answer-writing practice for MPPSC, BPSC, UPPSC PCS, RPSC RAS, MPSC, WBCS, TNPSC Group 1, KPSC KAS, Kerala KAS and APPSC Group 1 (December 2026).
Text: tools/mains/*.txt, one item a line. V very short, S short, L long (intro | points // points | end), C case study,
Q statistics problem (table rows ~), E essay, N Hindi essay, D Hindi draft. All questions and answers are original."""
import html, os, re
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'mains')
e = html.escape
SUB = 'mains-answer-writing'
SRC = {'MPPSC': ('FreeJobAlert, 27 November 2026, on the MPPSC exam plan of 26 November 2026', 'https://www.freejobalert.com/articles/mppsc-state-service-state-forest-service-syllabus-3085395', 'mppsc.mp.gov.in', 'https://mppsc.mp.gov.in'),
       'BPSC': ('BPSC Pathshala, on the 71st BPSC mains', 'https://bpscpathshala.com/most-important-topics-for-71st-bpsc-mains-exam/', 'bpsc.bihar.gov.in', 'https://bpsc.bihar.gov.in'),
       'UPPCS': ('Answer Writing, in its UPPCS guide', 'https://answerwriting.com/up-pcs-complete-guide-to-exam-syllabus-eligibility-and-preparation', 'uppsc.up.nic.in', 'https://uppsc.up.nic.in'),
       'RAS': ('Answer Writing, on the RPSC scheme of 9 January 2026', 'https://answerwriting.com/rpsc-ras-exam-pattern-syllabus-rajasthan', 'rpsc.rajasthan.gov.in', 'https://rpsc.rajasthan.gov.in'),
       'MPSCRS': ('Answer Writing, in its MPSC guide', 'https://answerwriting.com/mpsc-exam-pattern-syllabus-maharashtra', 'mpsc.gov.in', 'https://mpsc.gov.in'),
       'WBCS': ('ExamDetail, on the scheme under Advt. 08/2024', 'https://www.examdetail.in/articles/wbcs-2026-complete-guide', 'psc.wb.gov.in', 'https://psc.wb.gov.in'),
       'TNG1': ('Answer Writing, in its TNPSC guide', 'https://answerwriting.com/exams/tnpsc', 'tnpsc.gov.in', 'https://www.tnpsc.gov.in'),
       'KPSCGP': ('Career Power, on the KAS syllabus', 'https://www.careerpower.in/blog/kpsc-kas-syllabus', 'kpsc.kar.nic.in', 'https://kpsc.kar.nic.in'),
       'KAS': ('Kerala PSC, in its main examination syllabus', 'https://www.keralapsc.gov.in/sites/default/files/2020-08/syllabus-KAS-MAIN.pdf', 'keralapsc.gov.in', 'https://www.keralapsc.gov.in'),
       'APG1': ('Adda247, on the APPSC Group 1 syllabus for 2026', 'https://www.adda247.com/exams/andhra-pradesh/appsc-group-1-syllabus/', 'portal-psc.ap.gov.in', 'https://portal-psc.ap.gov.in')}
# file, slug, short name, heading, time and marks line
MP = [('mp_1a', 'gs-1-history', 'GS Paper I, Part A: History', 'history of India and Madhya Pradesh, culture and the freedom movement'),
      ('mp_1b', 'gs-1-geography', 'GS Paper I, Part B: Geography', 'geography of India and Madhya Pradesh, water, disasters and mapping'),
      ('mp_2a', 'gs-2-constitution-and-governance', 'GS Paper II, Part A: Constitution and Governance', 'Constitution, federalism, elections, local government and administration'),
      ('mp_2b', 'gs-2-sociology', 'GS Paper II, Part B: Sociology', 'social ideas, family, caste, tribe, cities, population and welfare'),
      ('mp_3a', 'gs-3-economics', 'GS Paper III, Part A: Economics', 'Indian economy, tax, Madhya Pradesh economy and basic statistics'),
      ('mp_3b', 'gs-3-science-and-public-health', 'GS Paper III, Part B: Science, Technology and Public Health', 'science, computers, AYUSH, health programmes and environment'),
      ('mp_4a', 'gs-4-ethics-and-psychology', 'GS Paper IV, Part A: Philosophy, Psychology and Public Administration', 'thinkers, values, behaviour, ethics in office and a case study'),
      ('mp_4b', 'gs-4-entrepreneurship-and-management', 'GS Paper IV, Part B: Entrepreneurship and Management', 'enterprise, management, personality and a case study'),
      ('mp_gh', 'general-hindi', 'Paper V: General Hindi and Grammar', 'Hindi grammar, rasa and chhand, translation, official terms, dialects and an unseen passage'),
      ('mp_hi', 'hindi-essay-and-drafting', 'Paper VI: Hindi Essay and Drafting', 'Hindi essay outlines, official letter, circular and report')]
BR = [('br_his', 'gs-1-history-and-culture', 'GS Paper I, Section 1: History and Culture', 'modern history of India and Bihar, art and culture'),
      ('br_cur', 'gs-1-current-events', 'GS Paper I, Section 2: Current Events', 'national and international issues'),
      ('br_sta', 'gs-1-statistics', 'GS Paper I, Section 3: Statistics', 'tables, graphs, averages and spread, with worked answers'),
      ('br_pol', 'gs-2-polity', 'GS Paper II, Section 1: Indian Polity', 'Constitution, federalism, local government and Bihar’s own laws'),
      ('br_geo', 'gs-2-economy-and-geography', 'GS Paper II, Section 2: Economy and Geography', 'economy and geography of India and Bihar'),
      ('br_sci', 'gs-2-science-and-technology', 'GS Paper II, Section 3: Science and Technology', 'space, energy, digital technology, health and Bihar’s needs'),
      ('br_ess', 'essay', 'Essay Paper', 'essay outlines in three sections, with Bihar proverbs'),
      ('br_gh', 'general-hindi', 'General Hindi (qualifying)', 'Hindi essay, grammar, sentence structure and précis')]
UP = [('up_1', 'gs-1', 'General Studies I: History, Society and Geography', 'Indian culture, modern history, world history, society and geography'),
      ('up_2', 'gs-2', 'General Studies II: Polity, Governance and World Affairs', 'Constitution, governance, social justice and international relations'),
      ('up_3', 'gs-3', 'General Studies III: Economy, Science, Environment and Security', 'economy, farming, technology, environment, disasters and internal security'),
      ('up_4', 'gs-4-ethics', 'General Studies IV: Ethics', 'ethics, attitude, public service values and three case studies'),
      ('up_5', 'gs-5-uttar-pradesh', 'General Studies V: Uttar Pradesh History, Culture and Administration', 'history, culture, administration, law and order and social services of Uttar Pradesh'),
      ('up_6', 'gs-6-uttar-pradesh', 'General Studies VI: Uttar Pradesh Economy, Geography and Environment', 'economy, farming, industry, environment and tourism of Uttar Pradesh'),
      ('up_es', 'essay', 'Essay Paper', 'literature, science, economy and world issues, in three sections'),
      ('up_gh', 'general-hindi', 'General Hindi', 'passage, précis, circular and notification, vocabulary, idioms and proverbs')]
RA = [('ra_1', 'gs-1', 'General Studies I: History, Economics and Sociology', 'history, economics, sociology, management and accounting'),
      ('ra_2', 'gs-2', 'General Studies II: Ethics, Science and Earth Science', 'administrative ethics, science and technology, and earth science'),
      ('ra_3', 'gs-3', 'General Studies III: Polity, Administration and Law', 'polity, current issues, public administration, behaviour and law'),
      ('ra_4', 'hindi-english-essay', 'Paper IV: Hindi, English and Essay', 'Hindi and English grammar, précis, translation, letters and essay outlines')]

MH = [('mh_1', 'gs-1', 'General Studies I: History, Culture, Society and Geography', 'Indian and Maharashtra history, reformers, world history, society and geography'),
      ('mh_2', 'gs-2', 'General Studies II: Constitution, Governance and World Affairs', 'Constitution, governance, social justice, Maharashtra administration and international relations'),
      ('mh_3', 'gs-3', 'General Studies III: Economy, Environment, Technology and Security', 'Indian and Maharashtra economy, farming, science, environment, disasters and security'),
      ('mh_4', 'gs-4-ethics', 'General Studies IV: Ethics', 'ethics, attitude, thinkers and reformers, probity and six case studies'),
      ('mh_es', 'essay', 'Essay Paper', 'society, reform, water, cities, technology and farming, in two sections'),
      ('mh_ma', 'marathi', 'Marathi Language (qualifying)', 'essay, comprehension, summary, translation and grammar in Marathi'),
      ('mh_en', 'english', 'English Language (qualifying)', 'essay, comprehension, précis, usage and vocabulary')]
WB = [('wb_en', 'english', 'Paper II: English', 'letters, reports, précis, composition, translation from Bengali and grammar'),
      ('wb_be', 'bengali', 'Paper I: Bengali', 'letters, report, summary, composition and translation into Bengali')]

TN = [('tn_1', 'gs-history-and-society', 'General Studies: Modern History, Culture, Society and Aptitude', 'modern Indian history, the freedom movement in Tamil Nadu, culture, social issues and aptitude'),
      ('tn_2', 'gs-polity-ethics-and-tamil-society', 'General Studies: Polity, Ethics, Technology and Tamil Society', 'Constitution, politics, ethics, technology, Sangam literature and Tamil culture'),
      ('tn_3', 'gs-geography-environment-and-economy', 'General Studies: Geography, Environment and Economy', 'geography, environment, disasters and the economy of India and Tamil Nadu')]
KA = [('ka_1', 'gs-1', 'General Studies I: History, Culture and Society', 'history and culture of India and Karnataka, unification of the state and society'),
      ('ka_2', 'gs-2', 'General Studies II: Constitution, Governance and World Affairs', 'Constitution, governance, social justice, river disputes and international relations'),
      ('ka_3', 'gs-3', 'General Studies III: Economy, Technology, Environment and Security', 'economy of India and Karnataka, farming, technology, environment, disasters and security'),
      ('ka_4', 'gs-4-ethics', 'General Studies IV: Ethics', 'ethics, values, thinkers, probity and three case studies'),
      ('ka_es', 'essay', 'Essay Paper', 'world and national issues, and issues of Karnataka')]
KL = [('kl_1', 'paper-1', 'Paper I: History and Culture', 'history of India, Kerala and the world, and the cultural heritage of Kerala'),
      ('kl_2', 'paper-2', 'Paper II: Constitution, Governance, Science and Environment', 'Constitution, administration, science, technology, environment and disasters'),
      ('kl_3', 'paper-3', 'Paper III: Economy and Geography', 'Indian economy, Kerala economy and geography')]
AP = [('ap_es', 'general-essay', 'Paper I: General Essay', 'regional, national and world issues'),
      ('ap_2', 'paper-2-history-culture-and-geography', 'Paper II: History, Culture and Geography', 'history, culture and geography of India and Andhra Pradesh'),
      ('ap_3', 'paper-3-polity-governance-law-and-ethics', 'Paper III: Polity, Governance, Law and Ethics', 'Constitution, administration, law and ethics'),
      ('ap_4', 'paper-4-economy-and-development', 'Paper IV: Economy and Development', 'economy and development of India and Andhra Pradesh'),
      ('ap_5', 'paper-5-science-technology-and-environment', 'Paper V: Science, Technology and Environment', 'science, technology, environment, disasters and data')]


NSET = lambda f: next(j for j in (3, 2, 1) if j == 1 or os.path.isfile(os.path.join(D, f'{f}_{j}.txt')))
def _sets(L, three): return [y for f, psl, nm, about in L for y in ([(f + (f'_{j}' if j > 1 else ''), psl + (f'-set-{j}' if j > 1 else ''), nm, about, j) for j in range(1, NSET(f) + 1)] if three(f) else [(f, psl, nm, about, 0)])]
SETS = {'MPPSC': _sets(MP, lambda f: True), 'BPSC': _sets(BR, lambda f: f == 'br_gh'), 'UPPCS': _sets(UP, lambda f: True), 'RAS': _sets(RA, lambda f: True), 'MPSCRS': _sets(MH, lambda f: True), 'WBCS': _sets(WB, lambda f: True), **{k: _sets(L, lambda f: True) for k, L in (('TNG1', TN), ('KPSCGP', KA), ('KAS', KL), ('APG1', AP))}}
SLUG_OF = {'MPPSC': 'mppsc-state-service', 'BPSC': 'bpsc-cce', 'UPPCS': 'uppsc-pcs', 'RAS': 'rpsc-ras', 'MPSCRS': 'mpsc-rajyaseva', 'WBCS': 'wbcs', 'TNG1': 'tnpsc-group-1', 'KPSCGP': 'kpsc-kas', 'KAS': 'kerala-kas', 'APG1': 'appsc-group-1'}
def hub(k): return f'/{SLUG_OF[k]}/{SUB}/'
def rows(f): return [l.split('|') for l in open(os.path.join(D, f + '.txt'), encoding='utf-8').read().strip().split('\n')]
def count(k): return sum(r[0] not in ('H', 'P') for f, *_ in SETS[k] for r in rows(f))
def bar(k): return (hub(k), 'Mains answer writing', f'{count(k)} questions with model answers')


SH = '<p class="small muted">Marks for each part of General Hindi are as listed by <a href="https://www.shiksha.com/exams/bpsc-exam-syllabus" rel="nofollow noopener" target="_blank">Shiksha</a>. The number of questions in each part is ours.</p>'
SH2 = '<p class="small muted">The number of questions and marks for each unit are as listed by <a href="https://tayari24.com/ras-rpsc/syllabus" rel="nofollow noopener" target="_blank">Tayari24</a>. RPSC says the split may change.</p>'
SH_MH = '<p class="small muted">MPSC has fixed the marks for each paper. We did not find an official number of questions or word limits, so this page follows the UPSC mains, which the new MPSC pattern is based on.</p>'
SH_WB = '<p class="small muted">We did not find an official split of marks inside this paper, so none is shown.</p>'

OWN = {'TNG1': 'Reports give 10-mark (150 words) and 15-mark (250 words) questions with a choice in each unit. We give 10 of each for a paper, without the choices. The Tamil eligibility test is not covered.',
       'KPSCGP': 'KPSC has fixed 250 marks for each paper. We did not find an official number of questions or word limits, so the split here is ours. The Kannada and English papers are not covered.',
       'KAS': 'Kerala PSC has fixed 100 marks and 2 hours for each paper. We did not find an official split of questions, so 20 questions of 5 marks each is our choice. Answers here are in English; you may also write in Malayalam.',
       'APG1': 'APPSC has fixed 150 marks and 3 hours for each paper. We did not find an official number of questions, so 15 questions of 10 marks each is our choice. The Telugu and English papers are not covered.'}


def pts(t):
    out = ''
    for x in t.split(' // '):
        x = x.strip(); m = re.match(r'([^:(]{2,46}):\s+(.*)$', x)
        out += f'<li><b>{e(m.group(1))}:</b> {e(m.group(2))}</li>' if m else f'<li>{e(x)}</li>'
    return f'<ul style="margin:6px 0 6px 20px">{out}</ul>'


LAB = {'hi': ('भूमिका', 'मुख्य बिंदु', 'उपसंहार'), 'mr': ('भूमिका', 'मुख्य मुद्दे', 'उपसंहार'), 'bn': ('ভূমিকা', 'মূল বিষয়', 'উপসংহার')}
WORD = {'hi': ('गद्यांश', 'निबंध की रूपरेखा', 'रूपरेखा देखें', 'उत्तर देखें'), 'mr': ('उतारा', 'निबंधाचा आराखडा', 'आराखडा पहा', 'उत्तर पहा'), 'bn': ('অনুচ্ছেদ', 'রচনার রূপরেখা', 'রূপরেখা দেখুন', 'উত্তর দেখুন'), 'en': ('Passage', 'essay outline', 'Show essay outline', 'Show answer')}
def tongue(t, f=''): return 'bn' if re.search('[\u0980-\u09ff]', t) else ('mr' if f.startswith('mh_') else 'hi') if re.search('[\u0900-\u097f]', t) else 'en'


def outline(a, b, c, hi=False):
    A, B, C = LAB['hi' if hi is True else hi] if hi and hi != 'en' else ('Introduction', 'Main points', 'Conclusion')
    a = re.sub(r'^(भूमिका|ভূমিকা):\s*', '', a); c = re.sub(r'^(उपसंहार|উপসংহার|End):\s*', '', c); c = c[0].upper() + c[1:]
    return f'<p style="margin-top:8px"><b>{A}:</b> {e(a)}</p><p style="margin-top:8px"><b>{B}</b></p>{pts(b)}<p><b>{C}:</b> {e(c)}</p>'


def card(n, q, meta, ans, extra='', show='Show model answer', lang=''):
    return (f'<div class="panel" style="margin-top:12px"{lang}><p><b>{n}.</b> {e(q)}{f' <span class="muted small">({meta})</span>' if meta else ''}</p>{extra}'
            f'<details class="sol"><summary>{show}</summary>{ans}</details></div>')


def body_of(k, f):
    R, out, n = rows(f), '', 0
    g = lambda t: [r for r in R if r[0] == t]
    h = lambda t, s: f'<h2 style="margin-top:26px">{t}</h2><p class="small muted">{s}</p>'
    p4 = f.startswith('mp_4')
    para = lambda t: f'<p style="margin-top:8px">{e(t)}</p>'
    if re.fullmatch('up_[1-6](_[23])?', f):
        for t, nm, mk, w, how in (('S', 'Section A', 8, 125, 'Answers here are kept a little shorter than the limit.'), ('L', 'Section B', 12, 200, 'The model gives an outline; write it in full sentences.')):
            out += h(nm, f'{len(g(t))} questions, {mk} marks each. Limit: {w} words. {how}')
            for r in g(t): n += 1; out += card(n, r[1], f'{mk} marks, {w} words', para(r[2]) if t == 'S' else outline(*r[2:5]), show='Show model answer' if t == 'S' else 'Show answer outline')
    elif re.fullmatch('ra_[1-3](_[23])?', f):
        for r in R:
            if r[0] == 'H': out += h(e(r[1]), e(r[2]) + '. Limits: 50 words for 5 marks and 150 words for 10 marks.')
            elif r[0] == 'S': n += 1; out += card(n, r[1], '5 marks, 50 words', para(r[2]))
            else: n += 1; out += card(n, r[1], '10 marks, 150 words', outline(*r[2:5]), show='Show answer outline')
    elif re.fullmatch('mh_[1-4](_[23])?', f):
        out += h('Section A', f'{len(g("S"))} questions, 10 marks each. Limit: 150 words. Answers here are kept shorter than the limit.')
        for r in g('S'): n += 1; out += card(n, r[1], '10 marks, 150 words', para(r[2]))
        if g('L'):
            out += h('Section B', f'{len(g("L"))} questions, 15 marks each. Limit: 250 words. The model gives an outline; write it in full sentences.')
            for r in g('L'): n += 1; out += card(n, r[1], '15 marks, 250 words', outline(*r[2:5]), show='Show answer outline')
        if g('C'):
            out += h('Section B: Case studies', f'{len(g("C"))} questions, 20 marks each. Limit: 250 words. The model gives an outline; more than one answer can be right.')
            for r in g('C'): n += 1; out += card(n, r[1], '20 marks, 250 words', outline(*r[2:5]), show='Show answer outline')
    elif re.fullmatch('(tn|ka|kl|ap)_[1-5](_[23])?', f):
        mk = {'tn': (10, 15), 'ka': (10, 15), 'kl': (5, 5), 'ap': (10, 10)}[f[:2]]; wd = {'tn': (150, 250), 'ka': (150, 250), 'kl': (100, 100), 'ap': (150, 200)}[f[:2]]
        if f[:2] in ('tn', 'ka'):
            for t, nm in (('S', 'Section A'), ('L', 'Section B'), ('C', 'Section C: Case studies')):
                if g(t):
                    m, w = (mk[0], wd[0]) if t == 'S' else (mk[1], wd[1]) if t == 'L' else (20, 250)
                    out += h(nm, f'{len(g(t))} questions, {m} marks each. Aim for {w} words. ' + ('Answers here are kept shorter than the limit.' if t == 'S' else 'The model gives an outline; write it in full sentences.'))
                    for r in g(t): n += 1; out += card(n, r[1], f'{m} marks, {w} words', para(r[2]) if t == 'S' else outline(*r[2:5]), show='Show model answer' if t == 'S' else 'Show answer outline')
        else:
            for r in R:
                if r[0] == 'H': out += h(e(r[1]), e(r[2]) + ('. Some models give an outline; write those in full sentences.' if f[:2] == 'ap' else '. About 6 minutes for each.'))
                elif r[0] == 'S': n += 1; out += card(n, r[1], f'{mk[0]} marks', para(r[2]))
                else: n += 1; out += card(n, r[1], f'{mk[1]} marks', outline(*r[2:5]), show='Show answer outline')
    elif f[:5] in ('ka_es', 'ap_es'):
        for sec, note in ((('1', 'International and national importance'), ('2', 'State and local importance')) if f[:2] == 'ka' else (('1', 'Regional issues'), ('2', 'National issues'), ('3', 'World and social issues'))):
            out += h(f'Section {sec}: {note}', 'Choose 1. 125 marks, about 1,000 to 1,200 words.' if f[:2] == 'ka' else 'Choose 1. We suggest 50 marks and about 800 words for each essay.')
            for r in R:
                if r[1] == sec: n += 1; out += card(n, r[2], '125 marks' if f[:2] == 'ka' else '50 marks', outline(*r[3:6]), show='Show essay outline')
    elif f.startswith('mh_es'):
        for sec, note in (('A', 'Society, history and values'), ('B', 'Resources, cities, technology and farming')):
            out += h(f'Section {sec}: {note}', 'Choose 1. 125 marks, about 1,000 to 1,200 words.')
            for r in R:
                if r[1] == sec: n += 1; out += card(n, r[2], '125 marks', outline(*r[3:6]), show='Show essay outline')
    elif '_gh' in f or re.match('ra_4|mh_ma|mh_en|wb_', f):   # a full Hindi paper: H section, K question, N essay outline, P passage
        box = lambda t: '<div style="margin-top:8px;border:1px solid var(--line);border-radius:10px;padding:12px">' + ''.join(f'<p style="margin:4px 0">{e(x)}</p>' for x in t.split('~')) + '</div>'
        sec = 'hi'
        for r in R:
            if r[0] == 'H': sec = tongue(r[1], f)
            t = tongue(r[1], f) if r[0] == 'N' else sec; W = WORD[t]
            lg = '' if t == 'en' else f' lang="{t}"'
            if r[0] == 'H': out += f'<h2 style="margin-top:26px"{lg}>{e(r[1])}</h2><p class="small muted"{lg}>{e(r[2])}</p>'
            elif r[0] == 'P': out += f'<div class="panel" style="margin-top:12px"{lg}><p><b>{W[0]}</b></p><p style="margin-top:8px">{e(r[1])}</p></div>'
            elif r[0] == 'N': n += 1; out += card(n, r[1], W[1], outline(re.sub('^Introduction: ', '', r[3]), r[4], r[5], t), show=W[2], lang=lg)
            else:
                n += 1; ans = box(r[2]) if '~' in r[2] else ''.join(f'<p style="margin-top:8px">{e(x)}</p>' for x in re.split(r' (?=सार: |सारांश: )', r[2]))
                out += card(n, r[1], r[3] if len(r) > 3 else '', ans, show=W[3], lang=lg)
    elif f.startswith('mp_') and not f.startswith('mp_hi'):
        v, s, l = (32, 56, 44) if p4 else (30, 70, 50)
        out += h('Very short answers', f'{len(g("V"))} questions, 2 marks each ({v} marks). Limit: 20 words.')
        for r in g('V'): n += 1; out += card(n, r[1], '2 marks, 20 words', para(r[2]))
        out += h('Short answers', f'{len(g("S"))} questions, 7 marks each ({s} marks). Limit: 60 words.')
        for r in g('S'): n += 1; out += card(n, r[1], '7 marks, 60 words', para(r[2]))
        lm = 11 if p4 else 10
        out += h('Long answers', f'{len(g("L"))} questions, {lm} marks each ({l} marks). Limit: 200 words. The model gives an outline; write it in full sentences.')
        for r in g('L'): n += 1; out += card(n, r[1], f'{lm} marks, 200 words', outline(*r[2:5]), show='Show answer outline')
        if g('C'):
            out += h('Case study', '1 question, 18 marks.')
            for r in g('C'): n += 1; out += card(n, r[1], '18 marks', outline(*r[2:5]), show='Show answer outline')
    elif f.startswith('mp_hi'):
        lg = ' lang="hi"'
        out += h('निबंध की रूपरेखा', 'पहला निबंध लगभग 1000 शब्द (50 अंक), दूसरा निबंध लगभग 500 शब्द (20 अंक)।')
        for r in g('N'): n += 1; out += card(n, r[1], f'लगभग {r[2]} शब्द', outline(r[3], r[4], r[5], True), show='रूपरेखा देखें', lang=lg)
        out += h('प्रारूप लेखन और प्रतिवेदन', 'प्रत्येक लगभग 250 शब्द, 15 अंक।')
        for r in g('D'):
            n += 1; q = r[1]
            out += card(n, q, '15 अंक', '<div style="margin-top:8px;border:1px solid var(--line);border-radius:10px;padding:12px">' + ''.join(f'<p style="margin:4px 0">{e(x)}</p>' for x in r[2].split('~')) + '</div>', show='प्रारूप देखें', lang=lg)
    elif f == 'br_sta':
        out += h('Worked questions', '36 marks each in the reported pattern; answer 2 of 4. Show every step and state the unit.')
        for r in g('Q'):
            n += 1; T = [x.split(';') for x in r[2].split('~')]
            tb = '<div class="tw"><table><thead><tr>' + ''.join(f'<th>{e(c)}</th>' for c in T[0]) + '</tr></thead><tbody>' + ''.join('<tr>' + ''.join(f'<td>{e(c)}</td>' for c in x) + '</tr>' for x in T[1:]) + '</tbody></table></div>'
            out += card(n, r[1], '36 marks', ''.join(f'<p style="margin-top:8px">{e(x)}</p>' for x in r[4].split(' // ')), extra=tb + f'<p>{e(r[3])}</p>', show='Show working')
    elif f[:5] in ('br_es', 'up_es'):
        br = f == 'br_ess'
        for sec, note in ((('I', 'Thought and values'), ('II', 'Society, science and the world'), ('III', 'Proverbs and sayings')) if br else (('I', 'Literature, culture and politics'), ('II', 'Science, resources and economy'), ('III', 'National and world issues'))):
            out += h(f'Section {sec}: {note}', 'Choose 1. 100 marks, about 700 to 800 words.' if br else 'Choose 1. 50 marks, up to about 700 words.')
            for r in R:
                if r[1] == sec: n += 1; out += card(n, r[2], '100 marks' if br else '50 marks', outline(*r[3:6]), show='Show essay outline')
    else:
        sci = f == 'br_sci'
        out += h('Short notes', 'In the exam, 5 parts together carry ' + ('36' if sci else '38') + ' marks and are compulsory, as reported. Write about 80 to 100 words on each.')
        for r in g('S'): n += 1; out += card(n, r[1], '6 to 8 marks', para(r[2]))
        out += h('Long answers', ('36' if sci else '38') + ' marks each. Write about 400 to 450 words. The model gives an outline; add examples and a small map or diagram.')
        for r in g('L'): n += 1; out += card(n, r[1], ('36' if sci else '38') + ' marks', outline(*r[2:5]), show='Show answer outline')
    return n, out


HOW = {'MPPSC': ['Set a timer. A 300-mark paper gives you 180 minutes, so a 2-mark answer should take about 1 minute, a 7-mark answer 4 minutes and a 10-mark answer 6 to 7 minutes.',
                 'Write by hand. Keep to the word limit: 20, 60 or 200 words.', 'Put the main point in the first line. In a 60-word answer, give 3 or 4 facts and stop.',
                 'Add one example from Madhya Pradesh wherever it fits.', 'Open the model answer only after you finish. Mark what you missed, and write the answer again after a week.'],
       'BPSC': ['Set a timer. Eight answers in 180 minutes means about 22 minutes for each, with a few minutes to read the paper.',
                'Write by hand. Aim for 400 to 450 words in a long answer, with short headings.', 'Open with a definition, date or fact, and close with a way forward.',
                'Add a Bihar example, map or diagram wherever it fits.', 'Open the outline only after you finish. Mark what you missed, and write the answer again after a week.'],
       'UPPCS': ['Set a timer. Twenty answers in 180 minutes means about 7 minutes for an 8-mark answer and 11 minutes for a 12-mark one.',
                 'Write by hand. Keep to the limit: 125 or 200 words.', 'Start with the point the question asks for, then give 3 to 5 points, then one line to close.',
                 'Use Uttar Pradesh examples in every paper, not only in Papers V and VI.', 'Open the model answer only after you finish. Mark what you missed, and write the answer again after a week.'],
       'RAS': ['Set a timer. Thirty-four answers in 180 minutes means about 4 minutes for a 5-mark answer and 10 minutes for a 10-mark one.',
               'Write by hand. Keep to the limit: about 50 or 150 words.', 'In a 50-word answer, write the meaning, two facts and one example, and stop.',
               'Add a Rajasthan example wherever it fits.', 'Open the model answer only after you finish. Mark what you missed, and write the answer again after a week.'],
       'MPSCRS': ['Set a timer. Twenty answers in 180 minutes means about 7 minutes for a 10-mark answer and 10 to 11 minutes for a 15-mark one.',
                  'Choose Marathi or English for your merit papers early, and write every practice answer in that language. Our General Studies answers are in English.',
                  'Start with the point the question asks for, give 4 to 6 points, and close with one line.', 'Add one Maharashtra example, reformer, place or figure in every answer.',
                  'Open the model answer only after you finish. Mark what you missed, and write the answer again after a week.'],
       'WBCS': ['Only Papers I and II are written for everyone. Papers III to VI are objective, so practise those with our WBCS Mains Paper III to VI practice sets, listed under mock tests.',
                'Write one letter, one report, one précis and one translation by hand every week.', 'Learn the layout first: address, subject, greeting, body, closing. Leave a dash where a name should go; do not write your own name.',
                'Count the words of your précis. It should be about one-third of the passage, in your own words.', 'Read one Bengali and one English editorial a day, and translate four lines of each.'],
       'TNG1': ['Set a timer. A 250-mark paper in 180 minutes gives about 7 minutes for a 10-mark answer and 10 to 11 minutes for a 15-mark one.', 'Choose Tamil or English early and write every practice answer in it. Our answers are in English.',
                'Start with the point the question asks for, give 4 to 6 points, and close with one line.', 'Add one Tamil Nadu example, place, poem or figure in every answer.', 'Open the model answer only after you finish. Mark what you missed, and write the answer again after a week.'],
       'KPSCGP': ['Set a timer. A 250-mark paper in 180 minutes gives about 7 minutes for a 10-mark answer and 10 to 11 minutes for a 15-mark one.', 'Choose Kannada or English early and write every practice answer in it. Our answers are in English.',
                  'Start with the point the question asks for, give 4 to 6 points, and close with one line.', 'Use a Karnataka example in every paper, including ethics.', 'Open the model answer only after you finish. Mark what you missed, and write the answer again after a week.'],
       'KAS': ['Set a timer. A 100-mark paper in 120 minutes leaves about 6 minutes for a 5-mark answer.', 'Write by hand and keep to about 100 words. Long answers cost you the last questions.', 'Give the meaning or date first, then 3 or 4 facts, then one line of judgment.',
               'Connect Indian and world topics to Kerala where it fits.', 'Open the model answer only after you finish. Mark what you missed, and write the answer again after a week.'],
       'APG1': ['Set a timer. A 150-mark paper in 180 minutes gives about 12 minutes for a 10-mark answer.', 'Choose Telugu or English early and write every practice answer in it. Our answers are in English.', 'Start with the point the question asks for, give 5 or 6 points, and close with one line.',
                'Add an Andhra Pradesh example, map or figure wherever it fits.', 'Open the model answer only after you finish. Mark what you missed, and write the answer again after a week.']}
PAT = {'MPPSC': [('General Studies I, II and III', 'Each has two parts of 150 marks. Each part: 15 very short (2 marks, 20 words), 10 short (7 marks, 60 words), 5 long (10 marks, 200 words)', '300 each'),
                 ('General Studies IV', 'Two parts of 150 marks. Each part: 16 very short (2 marks), 8 short (7 marks), 4 long (11 marks) and 1 case study (18 marks)', '300'),
                 ('General Hindi and Grammar', '25 short answers (75), rasa and chhand (10), translation (30), official terms (10), sandhi, samas and idioms (20), grammar (20), pallavan (5), dialects (12), passage (18)', '200'), ('Hindi Essay and Drafting', 'Two essays, one draft, one report', '100')],
       'BPSC': [('General Studies I', 'History and culture (114), current events (114), statistics (72)', '300'), ('General Studies II', 'Polity (114), economy and geography (114), science and technology (72)', '300'),
                ('Essay', 'Three essays, one from each section', '300'), ('General Hindi', 'Essay (30), grammar (30), sentence structure (25), précis (15). Qualifying, at least 30%', '100'), ('Optional subject', 'Objective, qualifying', '100')],
       'UPPCS': [('General Hindi', 'Passage, précis, letters and drafts, vocabulary, idioms and proverbs', '150'), ('Essay', 'Three essays, one from each section, up to about 700 words each', '150'),
                 ('General Studies I to IV', 'Each has 20 questions: 10 of 8 marks (125 words) and 10 of 12 marks (200 words)', '200 each'), ('General Studies V and VI', 'Same pattern, on Uttar Pradesh', '200 each')],
       'RAS': [('General Studies I, II and III', 'Each has 28 questions of 5 marks (about 50 words) and 6 questions of 10 marks (about 150 words)', '200 each'), ('Paper IV', 'General Hindi (90), General English (70) and one essay of about 600 words (40)', '200')],
       'MPSCRS': [('Marathi and English', 'Qualifying, at least 25% in each; not counted for merit', '300 each'), ('Essay', 'Two essays, one from each section', '250'),
                  ('General Studies I to IV', 'Written answers in Marathi or English', '250 each'), ('Optional subject', 'Two papers, for the 2026 mains only. MPSC has dropped the optional from the 2027 cycle', '250 each')],
       'WBCS': [('Paper I: Bengali, Hindi, Urdu, Nepali or Santali', 'Written: letter (150 words), report (200 words), précis, composition and translation', '200'), ('Paper II: English', 'Written, with the same parts', '200'),
                ('Papers III to VI', 'Objective: General Studies I and II, Constitution and Economy, Arithmetic and Reasoning', '200 each'), ('Optional subject', 'Two written papers, for Groups A and B only', '200 each')],
       'TNG1': [('Tamil Eligibility Test', 'Qualifying, at least 40 marks: translation, précis, comprehension, expansion, essay and letter in Tamil', '100'), ('General Studies, three papers', '10-mark questions (150 words) and 15-mark questions (250 words), with a choice in each unit', '250 each')],
       'KPSCGP': [('Kannada and English', 'Qualifying, at least 35% in each; 2 hours each', '150 each'), ('Essay', 'Two essays of 125 marks: one of international or national and one of state or local importance', '250'), ('General Studies I to IV', 'Written answers in Kannada or English, 3 hours each', '250 each')],
       'KAS': [('Paper I', 'History of India, Kerala and the world; cultural heritage of Kerala', '100'), ('Paper II', 'Constitution, administration, governance and international relations; science, technology and environment', '100'), ('Paper III', 'Economy and planning; geography', '100')],
       'APG1': [('Telugu and English', 'Qualifying; not counted for merit', '150 each'), ('Paper I', 'General Essay', '150'), ('Paper II', 'History, culture and geography of India and Andhra Pradesh', '150'), ('Paper III', 'Polity, Constitution, governance, law and ethics', '150'),
                ('Paper IV', 'Economy and development of India and Andhra Pradesh', '150'), ('Paper V', 'Science, technology and environmental issues', '150')]}


def build(G):
    page, write = G['page'], G['write']
    for k, L in SETS.items():
        sl, sh = SLUG_OF[k], G['SHORT'][k]; H = hub(k); s = SRC[k]; tot = count(k)
        cr = [('/', 'Home'), (f'/{sl}/', sh)]
        src = (f'<p class="small muted">All questions and answers are original A2Z Prep practice. They are not past-paper questions, and there is more than one right way to answer. '
               f'Pattern as reported by <a href="{s[1]}" rel="nofollow noopener" target="_blank">{e(s[0])}</a>; check the notice on <a href="{s[3]}" rel="nofollow noopener" target="_blank">{s[2]}</a>.</p>')
        cards = ''
        for i, (f, psl, nm, about, st) in enumerate(L):
            n, b = body_of(k, f); path = f'{H}{psl}/'; ns = nm + (f', Set {st}' if st else '')
            full = ' It has as many questions as one part of the real paper.' if k == 'MPPSC' and '_h' not in f and '_gh' not in f else ' It follows the full 200-mark paper, section by section.' if f.startswith('mp_gh') else ' It is one full 100-mark paper.' if f.startswith('br_gh') else ''
            if re.fullmatch('(up_[1-6]|ra_[1-3])(_[23])?', f): full = ' It has as many questions as one real paper.'
            if re.fullmatch('mh_[1-4](_[23])?', f): full = ' It is one full 250-mark paper.'
            if re.match('mh_(ma|en)', f): full = ' It is one full 300-mark paper.'
            if f.startswith('up_gh'): full = ' It is one full 150-mark paper.'
            if re.fullmatch('(tn|ka|kl|ap)_[1-5](_[23])?', f): full = ' ' + {'t': 'The marks add up to one 250-mark paper.', 'k': 'The marks add up to one 250-mark paper.', 'a': 'The marks add up to one 150-mark paper.'}[f[0]] if not f.startswith('kl') else ' The marks add up to one 100-mark paper.'
            if k == 'BPSC' and '_gh' not in f: full = ' That is enough for about three practice papers.'
            if st:   # one line for a part, with its three sets
                if st == 1: cards += f'<li><b>{e(nm)}</b><br><span class="small">{e(about[0].upper() + about[1:])}</span><br><span class="small">'
                cards += f'<a href="{path}">Set {st}</a> ({n})' + (' · ' if st < NSET(f[:-2] if re.search('_[23]$', f) and st > 1 else f) else '</span></li>')
            else:
                cards += f'<li><a href="{path}"><b>{e(nm)}</b></a> <span class="muted small">({n})</span><br><span class="small">{e(about[0].upper() + about[1:])}</span></li>'
            pv, nx = (L[i - 1] if i else None), (L[i + 1] if i + 1 < len(L) else None)
            nav = '<div class="chnav" style="margin-top:20px">' + (f'<a href="{H}{pv[1]}/">← {e(pv[2] + (f", Set {pv[4]}" if pv[4] else ""))}</a>' if pv else '<span></span>') + (f'<a href="{H}{nx[1]}/">{e(nx[2] + (f", Set {nx[4]}" if nx[4] else ""))} →</a>' if nx else f'<a href="{H}">All papers →</a>') + '</div>'
            fresh = '<p class="small"><b>Before you use these answers:</b> news moves on. Facts here were written in December 2026; add the latest figures and events.</p>' if f[:5].rstrip('_') in ('br_cu', 'br_sc', 'br_po', 'br_ge', 'mp_2a', 'mp_2b', 'mp_3a', 'mp_3b', 'up_2', 'up_3', 'up_5', 'up_6', 'ra_1', 'ra_3', 'mh_2', 'mh_3') or f[:3] in ('tn_', 'ka_', 'kl_', 'ap_') else ''
            body = (f'<section><div class="wrap prose" style="max-width:860px"><p class="eyebrow">{e(sh)} mains · Answer writing</p><h1>{e(sh)} Mains {e(ns)}: Practice Questions with Model Answers</h1>'
                    f'<p class="lead">{n} questions to answer in writing on {e(about)}.{full} Write first, then open the model answer.</p>{fresh}{src}{SH if f.startswith('br_gh') else SH.replace('https://www.shiksha.com/exams/bpsc-exam-syllabus', 'https://oracleias.org/uppsc-general-hindi-paper-analysis/').replace('Shiksha', 'Oracle IAS') if f.startswith('up_gh') else SH2 if f.startswith('ra_') else SH_MH if k == 'MPSCRS' else SH_WB if k == 'WBCS' else f'<p class="small muted">{e(OWN[k])}</p>' if k in OWN else ''}{b}{nav}'
                    f'<p class="small" style="margin-top:14px"><a href="{H}">Pattern and how to practise</a> · <a href="{G["BOOKS"].get(k, "/study-material/")}">{e(sh)} study notes</a> · <a href="{G["prac_url"](k)}">Prelims questions</a></p></div></section>')
            write(path, page(path, f'{sh.replace(" State Service", "")} Mains {nm.split(": ")[-1].replace("History, Culture and Administration", "History and Administration").replace("Economy, Environment, Technology and Security", "Economy, Environment and Security").replace("Modern History, Culture, Society and Aptitude", "History, Culture and Society").replace("Constitution, Governance, Science and Environment", "Constitution, Science and Environment") if st > 1 else nm.split(": ")[-1]}{f" Set {st}" if st > 1 else ""}: {n} Questions, Model Answers | A2Z Prep', f'{f"Set {st}: " if st else ""}{n} original {sh} mains questions on {about}, with model answers and outlines within the word limit. Free.', body, crumbs=cr + [(H, 'Mains answer writing'), (path, ns)], nav=f'/{sl}/'))
        pat = ''.join(f'<tr><td>{e(a)}</td><td>{e(b)}</td><td>{e(c)}</td></tr>' for a, b, c in PAT[k])
        how = ''.join(f'<li>{e(x)}</li>' for x in HOW[k])
        body = (f'<section><div class="wrap prose" style="max-width:860px"><p class="eyebrow">{e(sh)} mains</p><h1>{e(sh)} Mains Answer Writing: Practice Questions with Model Answers</h1>'
                f'<p class="lead">{tot} questions for the written papers, with model answers or outlines. Free, with no sign-in.</p>'
                f'<h2>Choose a paper</h2><ul class="clean stack-sm">{cards}</ul><h2>How to practise</h2><ol style="margin-left:20px">{how}</ol>'
                f'<h2>Mains pattern</h2><div class="tw"><table><thead><tr><th>Paper</th><th>Questions</th><th>Marks</th></tr></thead><tbody>{pat}</tbody></table></div>'
                f'{src}{SH_MH.replace("this page follows", "our sets follow") if k == "MPSCRS" else f'<p class="small muted">{e(OWN[k])}</p>' if k in OWN else ""}<p class="small"><a href="/{sl}/syllabus/">{e(sh)} syllabus</a> · <a href="/{sl}/">{e(sh)} exam guide</a> · <a href="/state-psc/">All State PSC exams</a></p></div></section>')
        write(H, page(H, f'{sh} Mains Answer Writing: {tot} Questions with Model Answers | A2Z Prep', f'{tot} original {sh} mains practice questions with model answers and outlines for {"the written English and Bengali papers" if k == "WBCS" else "all three papers" if k == "KAS" else "the three General Studies papers" if k == "TNG1" else "every General Studies paper and the essay"}, plus pattern and time plan.', body, crumbs=cr + [(H, 'Mains answer writing')], nav=f'/{sl}/'))
