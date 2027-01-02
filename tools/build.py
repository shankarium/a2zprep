#!/usr/bin/env python3
"""Build the A2Z Prep static site from tools/data.json into the repository root.

Run from anywhere:  python3 tools/build.py
Every page is plain HTML with its content built in, so search engines can read it.
"""
import collections
import html
import urllib.parse, json, os, re, shutil
from urllib.parse import quote
from collections import OrderedDict, Counter

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TOOLS = os.path.join(ROOT, 'tools')
# version tag on the shared stylesheet and script, so a phone never pairs a new page with an old cached file
import hashlib as _hl
ASSET_V = _hl.md5(b''.join(open(os.path.join(TOOLS, f), 'rb').read() for f in ('site.css', 'site.js'))).hexdigest()[:8]
SITE = 'https://www.a2zprep.in'
UPDATED_ISO = '2027-01-02'
UPDATED = '2 January 2027'
D = json.load(open(os.path.join(TOOLS, 'data.json'), encoding='utf-8'))
G, S, Q, TOP = D['guide'], D['syllabus'], D['questions'], D['topics']
UPC, AWAIT = D.get('upcoming', []), D.get('awaited', [])
UPD = D.get('updates', {})
# Engineering and medical exams from the December 2026 gap release (see tools/engg_medical.py)
import sys as _s0; _s0.path.insert(0, TOOLS); import engg_medical as EM
Q += EM.QUESTIONS
for _k, _v in EM.JOB_NEW.items():
    G[_k], S[_k], UPD[_k] = _v['guide'], _v['syllabus'], _v['updates']
S['SSCJE']['official'], S['SSCJE']['officialSrc'] = EM.SSCJE_OFFICIAL
AWAIT += EM.AWAIT_NEW
UPD.update(EM.UPD_NEW)
# Date the exam trackers were last really checked: the newest 'updated' date across exams (shown on the jobs page and calendar)
def _fresh():
    ds = []
    for _u in UPD.values():
        try: ds.append(_dt.datetime.strptime(_u.get('updated', ''), '%d %B %Y').date())
        except Exception: pass
    return max(ds).isoformat() if ds else UPDATED_ISO

ORDER = ['CGL', 'CHSL', 'MTS', 'GD', 'SELPOST', 'CPO', 'DPC', 'NTPC', 'GRPD', 'ALP', 'TECH', 'RRBJE',
         'IBPSPO', 'IBPSCL', 'SBIPO', 'SBICL', 'IBPSRRB', 'UPSC', 'CTET', 'KTET', 'KSET', 'NDA', 'CDS', 'AGNI', 'NAVY', 'IAF',
         'KLDC', 'TNG4', 'UPPC', 'BPSC', 'MPPSC', 'UPPET', 'ESE', 'CAPF', 'UPAUD', 'UPTGT', 'RPAPO', 'MPPC', 'RJCET', 'MPSCC', 'KLDEG', 'KLSI']
SLUG = {'CGL': 'ssc-cgl', 'CHSL': 'ssc-chsl', 'MTS': 'ssc-mts', 'GD': 'ssc-gd', 'NTPC': 'rrb-ntpc',
        'GRPD': 'rrb-group-d', 'IBPSCL': 'ibps-clerk', 'IBPSPO': 'ibps-po', 'SELPOST': 'ssc-selection-post',
        'CPO': 'ssc-cpo', 'ALP': 'rrb-alp', 'SBIPO': 'sbi-po', 'SBICL': 'sbi-clerk', 'IBPSRRB': 'ibps-rrb',
        'CTET': 'ctet', 'KTET': 'ktet', 'KSET': 'kerala-set', 'AGNI': 'agniveer', 'KLDC': 'kerala-psc-ldc', 'TNG4': 'tnpsc-group-4', 'UPPC': 'up-police-constable', 'BPSC': 'bpsc-cce', 'MPPSC': 'mppsc-state-service', 'ESE': 'upsc-ese', 'CAPF': 'upsc-capf', 'UPPET': 'upsssc-pet', 'KLSI': 'kerala-psc-si', 'KLDEG': 'kerala-psc-degree-level-assistant', 'MPSCC': 'mpsc-group-c', 'RJCET': 'rajasthan-cet-graduation-level', 'MPPC': 'mp-police-constable', 'RPAPO': 'rpsc-apo', 'UPTGT': 'upessc-tgt', 'UPAUD': 'upsssc-auditor-assistant-accountant',
        'RRBJE': 'rrb-je', 'TECH': 'rrb-technician', 'UPSC': 'upsc-civil-services', 'NDA': 'nda', 'CDS': 'cds',
        'DPC': 'delhi-police-constable', 'NAVY': 'navy-agniveer', 'IAF': 'air-force-agniveer'}
SHORT = {'CGL': 'SSC CGL', 'CHSL': 'SSC CHSL', 'MTS': 'SSC MTS', 'GD': 'SSC GD', 'NTPC': 'RRB NTPC',
         'GRPD': 'RRB Group D', 'IBPSCL': 'IBPS Clerk', 'IBPSPO': 'IBPS PO', 'SELPOST': 'SSC Selection Post',
         'CPO': 'SSC CPO', 'ALP': 'RRB ALP', 'SBIPO': 'SBI PO', 'SBICL': 'SBI Clerk', 'IBPSRRB': 'IBPS RRB',
         'CTET': 'CTET', 'KTET': 'KTET', 'KSET': 'Kerala SET', 'AGNI': 'Army Agniveer', 'KLDC': 'Kerala PSC LDC', 'TNG4': 'TNPSC Group 4', 'UPPC': 'UP Police Constable', 'BPSC': 'BPSC CCE', 'MPPSC': 'MPPSC State Service', 'ESE': 'UPSC ESE', 'CAPF': 'UPSC CAPF AC', 'UPPET': 'UPSSSC PET', 'KLSI': 'Kerala PSC SI', 'KLDEG': 'Kerala PSC Degree Level', 'MPSCC': 'MPSC Group C', 'RJCET': 'Rajasthan CET (Graduate)', 'MPPC': 'MP Police Constable', 'RPAPO': 'RPSC APO', 'UPTGT': 'UPESSC TGT', 'UPAUD': 'UPSSSC Auditor',
         'RRBJE': 'RRB JE', 'TECH': 'RRB Technician', 'UPSC': 'UPSC Civil Services', 'NDA': 'NDA', 'CDS': 'CDS',
         'DPC': 'Delhi Police Constable', 'NAVY': 'Navy Agniveer', 'IAF': 'Air Force Agniveer'}
BODY = {'CGL': 'SSC', 'CHSL': 'SSC', 'MTS': 'SSC', 'GD': 'SSC', 'SELPOST': 'SSC', 'CPO': 'SSC',
        'NTPC': 'Railways', 'GRPD': 'Railways', 'ALP': 'Railways',
        'IBPSCL': 'Banking', 'IBPSPO': 'Banking', 'SBIPO': 'Banking', 'SBICL': 'Banking', 'IBPSRRB': 'Banking',
        'CTET': 'Teaching', 'KTET': 'Teaching', 'KSET': 'Teaching', 'AGNI': 'Defence', 'KLDC': 'State', 'TNG4': 'State', 'UPPC': 'State', 'BPSC': 'State', 'MPPSC': 'State', 'ESE': 'Civil', 'CAPF': 'Civil', 'UPPET': 'State', 'KLSI': 'State', 'KLDEG': 'State', 'MPSCC': 'State', 'RJCET': 'State', 'MPPC': 'State', 'RPAPO': 'State', 'UPTGT': 'Teaching', 'UPAUD': 'State',
        'RRBJE': 'Railways', 'TECH': 'Railways', 'UPSC': 'Civil', 'NDA': 'Defence', 'CDS': 'Defence', 'DPC': 'SSC',
        'NAVY': 'Defence', 'IAF': 'Defence'}
GROUP_NAME = {'SSC': 'SSC exams', 'Railways': 'Railway exams', 'Banking': 'Bank exams', 'Civil': 'Civil services', 'Teaching': 'Teaching exams',
              'Defence': 'Defence exams', 'State': 'State government exams'}
CAT = OrderedDict([
    ('SSC', ('ssc-exams', 'SSC', 'Central government jobs through the Staff Selection Commission, from 10th-pass to graduate level.')),
    ('Railways', ('railway-exams', 'Railways', 'Indian Railways jobs: clerks, station masters, loco pilots, technicians and engineers.')),
    ('Banking', ('bank-exams', 'Banking', 'Clerk and officer jobs in SBI, public sector banks and regional rural banks.')),
    ('Civil', ('civil-services-exams', 'Civil services', 'IAS, IPS, IFS, engineering services and other top services through UPSC.')),
    ('Teaching', ('teaching-exams', 'Teaching', 'Teacher eligibility for Kendriya Vidyalayas, Navodaya Vidyalayas and other schools.')),
    ('Defence', ('defence-exams', 'Defence', 'Officer and Agniveer entries into the Army, Navy and Air Force.')),
    ('State', ('state-government-exams', 'State government', 'State civil services, clerk, police, prosecution and eligibility-test jobs in Uttar Pradesh, Maharashtra, Rajasthan, Madhya Pradesh, Bihar, Tamil Nadu, Kerala, Karnataka, West Bengal and Andhra Pradesh.')),
])
SUBJ = ['Quantitative Aptitude', 'Reasoning', 'English', 'General Awareness', 'Computer', 'Child Development & Pedagogy',
        'Mathematics', 'Physics', 'Chemistry', 'Biology', 'Teaching & Research Aptitude', 'Legal Reasoning', 'Medical Sciences', 'Commerce & Accountancy']
SUBJ_SLUG = {'Quantitative Aptitude': 'quantitative-aptitude', 'Reasoning': 'reasoning', 'English': 'english',
             'General Awareness': 'general-awareness-and-science', 'Computer': 'computer-awareness',
             'Child Development & Pedagogy': 'child-development-and-pedagogy', 'Mathematics': 'mathematics', 'Physics': 'physics',
             'Chemistry': 'chemistry', 'Biology': 'biology', 'Teaching & Research Aptitude': 'teaching-and-research-aptitude',
             'Legal Reasoning': 'legal-reasoning', 'Medical Sciences': 'medical-sciences', 'Commerce & Accountancy': 'commerce-and-accountancy'}
SUBJ_NAME = {'General Awareness': 'General Awareness & Science', 'Computer': 'Computer Awareness'}
QA, RE, EN, GA, CO, CD, MA, PH, CH, BI, TR, LR, MS, CM = SUBJ
EXSUBJ = {'CGL': SUBJ[:5], 'CHSL': SUBJ[:5], 'MTS': SUBJ[:4], 'GD': SUBJ[:4], 'NTPC': [QA, RE, GA],
          'GRPD': [QA, RE, GA], 'IBPSCL': SUBJ[:5], 'IBPSPO': SUBJ[:4], 'SELPOST': SUBJ[:4], 'CPO': SUBJ[:4],
          'ALP': [QA, RE, GA], 'SBIPO': SUBJ[:5], 'SBICL': SUBJ[:5], 'IBPSRRB': SUBJ[:5], 'CTET': [CD, QA, EN], 'KTET': [CD, MA, EN], 'KSET': [TR, GA],
          'AGNI': [QA, RE, GA], 'KLDC': SUBJ[:4], 'TNG4': [QA, RE, GA], 'UPPC': [QA, RE, GA], 'BPSC': [GA, QA, RE], 'MPPSC': [GA, RE, QA, EN], 'ESE': [GA, MA, RE, CO], 'CAPF': [GA, QA, RE, EN], 'UPPET': [GA, QA, RE, EN], 'KLSI': [GA, LR, CO, QA, RE, EN], 'KLDEG': [GA, QA, RE, EN, CO], 'MPSCC': [GA, RE, QA], 'RJCET': [GA, RE, QA, EN, CO], 'MPPC': [GA, RE, QA], 'RPAPO': [LR, EN], 'UPTGT': [GA, EN, MA, PH, CH, BI], 'UPAUD': [CM, CO, GA],
          'RRBJE': [QA, RE, GA], 'TECH': [QA, RE, GA], 'UPSC': [GA, QA, RE, EN], 'NDA': [QA, EN, GA], 'CDS': [EN, GA, QA],
          'DPC': [GA, RE, QA, CO], 'NAVY': [EN, QA, GA], 'IAF': [EN, QA, RE, GA]}
# State civil services exams from the December 2026 content release (see tools/state_psc.py)
from state_psc import NEW as PSC_NEW, SEARCH as PSC_SEARCH
for _k, _v in PSC_NEW.items():
    ORDER.append(_k); SLUG[_k] = _v[0]; SHORT[_k] = _v[1]; BODY[_k] = 'State'; EXSUBJ[_k] = [GA, QA, RE]
# Teacher exams from the December 2026 gap release (see tools/teacher_exams.py)
import teacher_exams as TCH
import focus_pages as FOC   # TNPSC Group 4 and Kerala PSC: titles, test lists and hall ticket panel
import deep as DEEP   # deeper sections for the top 30 exam pages, latest-update box, past-paper tables
for _k in TCH.ORDER:
    _v = TCH.NEW[_k]; ORDER.append(_k); SLUG[_k] = _v[0]; SHORT[_k] = _v[1]; BODY[_k] = 'Teaching'; EXSUBJ[_k] = _v[3]
G.update(TCH.GUIDE); S.update(TCH.SYL); UPD.update(TCH.UPD); Q.extend(TCH.QUESTIONS); UPC.extend(TCH.UPC); AWAIT.extend(TCH.AWAIT)
import state_psu as PSU   # state power companies (December 2026) and the hub /state-psu-exams/
for _k in PSU.ORDER:
    _v = PSU.NEW[_k]; ORDER.append(_k); SLUG[_k] = _v[0]; SHORT[_k] = _v[1]; BODY[_k] = 'State'; EXSUBJ[_k] = _v[3]
G.update(PSU.GUIDE); S.update(PSU.SYL); UPD.update(PSU.UPD); UPC.extend(PSU.UPC); AWAIT.extend(PSU.AWAIT)
import psc_more as PS2   # civil services exams of ten more states and APPSC Group 2 (December 2026)
for _k in PS2.ORDER:
    _v = PS2.NEW[_k]; ORDER.append(_k); SLUG[_k] = _v[0]; SHORT[_k] = _v[1]; BODY[_k] = 'State'; EXSUBJ[_k] = _v[3]
G.update(PS2.GUIDE); S.update(PS2.SYL); UPD.update(PS2.UPD); UPC.extend(PS2.UPC); AWAIT.extend(PS2.AWAIT)
import mains_writing as MW   # MPPSC and BPSC written practice (December 2026)
REPORTED = set(PSU.ORDER) | set(PS2.ORDER)   # exams whose facts come from news reports, not from the official notice
# Round 4 (tools/pool/new/r4_share.py): shared and new questions that bring thin practice sections up to 3x the real paper
_r4 = os.path.join(TOOLS, 'pool', 'new', 'r4.json')
if os.path.exists(_r4): Q.extend(json.load(open(_r4, encoding='utf-8')))
# More questions for the thinnest popular exams (27 December 2026), one file per exam; the numerical and reading sets are in tools/mocks
for _k in ('jeem', 'neet', 'upsc'):
    _f = os.path.join(TOOLS, 'pool', 'new', f'dec27_{_k}.json')
    if os.path.exists(_f): Q.extend(json.load(open(_f, encoding='utf-8')))
# JEE Main questions on topics no longer in its syllabus (27 December 2026); the list and how to bring one back are in the file
_drop = set(json.load(open(os.path.join(TOOLS, 'pool', 'jeem_dropped.json'), encoding='utf-8'))['ids'])
Q[:] = [q for q in Q if q['id'] not in _drop]
for _k, _v in EM.JOB_NEW.items():
    ORDER.insert(ORDER.index(_v['order_after']) + 1, _k); SLUG[_k] = _v['slug']; SHORT[_k] = _v['short']; BODY[_k] = 'SSC'; EXSUBJ[_k] = list(_v['exsubj'])
# exam-specific topic chips on syllabus pages where the generic subject topics do not fit
EXTOP = {('KLSI', 'General Awareness'): 'Human psychology · Indian Constitution · RTI Act · Kerala GK',
         ('KLSI', 'Legal Reasoning'): 'Bharatiya Nyaya Sanhita · Bharatiya Nagarik Suraksha Sanhita · Bharatiya Sakshya Adhiniyam · IT Act 2000',
         ('KLDEG', 'General Awareness'): 'Kerala history and renaissance · Kerala geography · Kerala governance · Important Acts · Arts and culture · Indian Constitution · Public health',
         ('MPSCC', 'General Awareness'): 'History of India and Maharashtra · Geography of Maharashtra and India · Constitution and administration · Economics · General science · Current affairs',
         ('RJCET', 'Computer'): 'Computer basics · Operating systems · MS Office · Internet and email · Cyber security · E-services and AI',
         ('RJCET', 'General Awareness'): 'Rajasthan history, art and culture · Geography of India and Rajasthan · Polity · Economy · Science and technology · Public health · Current affairs',
         ('MPPSC', 'General Awareness'): 'Indian history · Madhya Pradesh history, culture and literature · Indian geography · Madhya Pradesh geography · Indian and MP polity · Indian and MP economy · Science, environment and health · Current events (international, national, MP) · Information and communication technology · Tribes and folk heritage of MP',
         ('MPPSC', 'Reasoning'): 'Logical reasoning and analytical ability · Decision making and problem solving · Communication and interpersonal skills · General mental ability',
         ('MPPSC', 'Quantitative Aptitude'): 'Basic numeracy (Class 10 level) · Data interpretation: tables and charts',
         ('MPPSC', 'English'): 'Comprehension (English passages) · Hindi language comprehension (Class 10 level, Hindi passages only)',
         ('MPPC', 'General Awareness'): 'Madhya Pradesh GK · Indian history · Geography · Polity · Current affairs · General science',
         ('RPAPO', 'Legal Reasoning'): 'Bharatiya Nyaya Sanhita · Bharatiya Nagarik Suraksha Sanhita · Bharatiya Sakshya Adhiniyam · SC/ST Act · POCSO · Juvenile Justice Act · Probation of Offenders Act · Arms Act · Rajasthan Excise Act',
         ('UPTGT', 'General Awareness'): 'Indian history · Geography · Polity and education laws · Economy · Uttar Pradesh GK · Current affairs',
         ('UPAUD', 'General Awareness'): 'History of UP · Geography of UP · Economy and agriculture · Culture and tourism · Administration and schemes · UP current affairs',
         ('UPAUD', 'Computer'): 'Computer fundamentals · MS Office · Internet and email · Cyber security · Digital banking · AI, machine learning and IoT',
         ('CAF', 'Commerce & Accountancy'): 'Theoretical framework · Accounting process · Bank reconciliation · Inventories · Depreciation · Bills of exchange · Final accounts · Not-for-profit organisations · Incomplete records · Partnership and LLP accounts · Company accounts',
         ('CAF', 'Legal Reasoning'): 'Indian regulatory framework · Indian Contract Act · Sale of Goods Act · Partnership Act · LLP Act · Companies Act · Negotiable Instruments Act',
         ('CAF', 'Quantitative Aptitude'): 'Ratio and proportion · Indices and logarithms · Equations and inequalities · Mathematics of finance · Permutations and combinations · Sequences and series · Sets, relations and functions · Basics of calculus · Statistical description of data · Central tendency and dispersion · Probability · Theoretical distributions · Correlation and regression · Index numbers',
         ('CAF', 'General Awareness'): 'Introduction to business economics · Demand and supply · Production and cost · Price determination in markets · National income · Business cycles · Public finance · Money market · International trade · Indian economy',
         ('CAPF', 'General Awareness'): 'General science and technology · History of India and the freedom movement · Indian and world geography · Indian polity and economy · Internal security and human rights · Current events',
         ('CAPF', 'English'): 'Comprehension · Précis writing · Counter-arguments · Grammar and usage',
         ('ESE', 'General Awareness'): 'Current issues of national and international importance · Design, drawing and safety · Standards and quality practices · Energy and environment · Project management · Material science · Ethics and values in engineering',
         ('ESE', 'Mathematics'): 'Linear algebra · Calculus · Differential equations · Complex variables · Probability and statistics · Numerical methods',
         ('ESE', 'Reasoning'): 'Engineering aptitude · Logical reasoning · Analytical ability · Series, coding and arrangements',
         ('ESE', 'Computer'): 'ICT tools in engineering · Networking and the internet · E-governance and digital services · Data, cloud and cyber security'}
EXTOP.update(TCH.EXTOP)
# Google tag (Google Tag Manager container GTM-WDD5PKQQ), placed high in the <head> of every page
GTAG = """<!-- Google tag -->
<script async src="https://www.googletagmanager.com/gtm.js?id=GTM-WDD5PKQQ"></script>
<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){dataLayer.push(arguments);}
  gtag('js', new Date());
</script>"""
EXAM_LIST = 'SSC, Railway, Bank, UPSC, Teaching, Defence and State exams'
# Sign-in: when tools/auth.json exists, books live in a private Supabase bucket (local copies in tools/books/out, not published)
_AP = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'auth.json')
AUTH = json.load(open(_AP)) if os.path.exists(_AP) else None
if not AUTH:   # a fresh clone has no auth.json: reuse the public address and publishable key that every live page already carries
    try:
        _m = re.search(r'window\.A2Z_AUTH=(\{.*?\});', open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'index.html'), encoding='utf-8').read())
        AUTH = json.loads(_m.group(1)) if _m else None
    except OSError: pass
    print('sign-in settings:', 'taken from the live home page' if AUTH else 'MISSING - the Sign in button and login page would be lost; do not publish this build')
BOOKDIR = os.path.join(ROOT, 'study-material')
ACCT = '<a class="acct" href="/login/" data-acct>Sign in free</a>' if AUTH else ''
AUTHHEAD = ("\n<script>try{if(localStorage.getItem('sb-" + AUTH['url'].split('//')[1].split('.')[0] + "-auth-token'))document.documentElement.classList.add('a2z-in')}catch(e){}</script>") if AUTH else ''
AUTHJS = (f'<script>window.A2Z_AUTH={json.dumps({"url": AUTH["url"], "key": AUTH["key"]})};</script>\n'
          f'<script src="/assets/auth.js?v={_hl.md5(open(os.path.join(TOOLS, "auth.js"), "rb").read()).hexdigest()[:8]}" defer></script>\n') if AUTH else ''
# Study books are read online at /study-material/<book>/ (built by build_reader); no PDFs are published.
WEBBOOK_OF = {'MAT': 'mba-entrance', 'GATE': 'gate', 'CUETPG': 'cuet-pg', 'CAPF': 'upsc-capf', 'UPPC': 'up-police-constable', 'RRBJE': 'rrb-je', 'KTET': 'ktet', 'KSET': 'kerala-set', 'KLSI': 'kerala-psc', 'KLDC': 'kerala-psc', 'KLDEG': 'kerala-psc', 'CAT': 'mba-entrance', 'XAT': 'mba-entrance', 'SNAP': 'mba-entrance', 'CMAT': 'mba-entrance', 'MPSCC': 'mpsc-group-c', 'RJCET': 'rajasthan-cet-graduation-level', 'MPPC': 'mp-police-constable', 'RPAPO': 'rpsc-apo', 'UPTGT': 'upessc-tgt', 'UPAUD': 'upsssc-auditor', 'UPPET': 'upsssc-pet', 'ESE': 'upsc-ese', 'CAF': 'ca-foundation', 'BPSC': 'bpsc-cce', 'MPPSC': 'mppsc-state-service', 'CTET': 'ctet', 'UGCNET': 'ugc-net-paper-1', 'CUET': 'cuet-ug', 'GRPD': 'railways-mts-delhi-police', 'ALP': 'railways-mts-delhi-police', 'TECH': 'railways-mts-delhi-police', 'MTS': 'railways-mts-delhi-police', 'DPC': 'railways-mts-delhi-police', 'TNG4': 'tnpsc-group-4', 'CGL': 'ssc-cgl', 'CPO': 'ssc-cgl', 'SELPOST': 'ssc-cgl', 'NEET': 'neet-ug', 'IBPSCL': 'bank-exams', 'IBPSPO': 'bank-exams', 'SBIPO': 'bank-exams', 'SBICL': 'bank-exams', 'IBPSRRB': 'bank-exams', 'AGNI': 'agniveer', 'NAVY': 'agniveer', 'IAF': 'agniveer', 'JEEM': 'jee-main', 'JEEA': 'jee-main', 'UPSC': 'upsc-prelims', 'CHSL': 'ssc-chsl', 'NTPC': 'rrb-ntpc', 'GD': 'ssc-gd', 'NDA': 'nda-cds', 'CDS': 'nda-cds'}
WEBBOOK_OF.update({_k: TCH.NEW[_k][0] for _k in TCH.ORDER})
WEBBOOK_OF.update({_k: PSU.NEW[_k][0] for _k in PSU.ORDER})
WEBBOOK_OF.update({_k: PS2.NEW[_k][0] for _k in PS2.ORDER})
WEBBOOK_OF.update(EM.WEBBOOK_OF_NEW)
import notes_x3 as _N3, notes_x4 as _N4, notes_x5 as _N5
WEBBOOK_OF.update(_N5.WEBBOOK_OF)
WEBBOOK_OF.update(_N4.WEBBOOK_OF)
WEBBOOK_OF.update(_N3.WEBBOOK_OF)
BOOKS = {k: f'/study-material/{v}/' for k, v in WEBBOOK_OF.items()}
BOOKVOLS = {}


def dl(k):
    return ''


def _bname(url):
    return url.split('book=')[-1] if 'book=' in url else url.rsplit('/', 1)[-1]


def book_attrs(url):
    f = _bname(url)
    return ' download'


def book_file(url):
    return os.path.join(BOOKDIR, _bname(url))

import sys as _sys; _sys.path.insert(0, TOOLS)
from entrance_data import ENT, ENT_ORDER, COURSE_MAP, OTHERS, ENT_UPC, PG_ORDER, PG_COURSE_MAP, PG_OTHERS, SCH_ORDER
import finance_exams as FIN  # RBI, NABARD, SEBI, LIC, JAIIB and CAIIB (tools/finance_exams.py)
FIN.apply_early(globals())
FIN.apply_audit(globals())  # papers note, weightage, awaited dates and update pages for the finance exams
ENT.update(EM.ENT_NEW)
PG_ORDER[PG_ORDER.index(EM.PG_AFTER) + 1:PG_ORDER.index(EM.PG_AFTER) + 1] = [k for k in EM.PG_ADD if k not in PG_ORDER]
PG_OTHERS[:] = [x for x in PG_OTHERS if x[0] not in EM.PG_OTHERS_DROP]
PG_COURSE_MAP[[x[1] for x in PG_COURSE_MAP].index('NEET PG (AIIMS etc.: INI-CET)') + 1:[x[1] for x in PG_COURSE_MAP].index('NEET PG (AIIMS etc.: INI-CET)') + 1] = EM.PG_COURSE_ADD
from semester_build import PANEL as _SEM_PANEL  # link card to the college semester notes
import gx_mba_olymp as _GX  # CAT/MBA and SOF olympiad additions (notes, mocks, coverage)
from papers_official import PAPERS as _PAPERS
import prof_courses as _PC; _PC.hook(globals())  # CA Inter, CS Executive, CMA Inter (tools/prof_courses.py)
for _k, (_l, _n) in _PAPERS.items():
    if _k in G: G[_k]['papers'], G[_k]['papersNote'] = list(_l), _n
ENT_HUB = '/entrance-exams-after-12th/'
ENT_HUB_PG = '/entrance-exams-after-graduation/'
HUB = {'12': ENT_HUB, 'pg': ENT_HUB_PG, 'sch': '/admission-exams/#school-entrance'}
HUB_NAME = {'12': 'Entrance exams after 12th', 'pg': 'Exams after graduation', 'sch': 'School entrance exams and olympiads'}
for _k, _v in ENT.items():
    SLUG[_k], SHORT[_k], BODY[_k] = _v['slug'], _v['short'], 'Entrance'
UPC = UPC + ENT_UPC
# keep only events that have not started yet and fall within the next ~7 months of the build date
import datetime as _dt
_TODAY = _dt.date.fromisoformat(UPDATED_ISO)
TODAY_ISO = max(UPDATED_ISO, _dt.date.today().isoformat())
# date the facts on each guide were last checked against official sources (tools/checked.json)
CHECKED = json.load(open(os.path.join(TOOLS, 'checked.json')))
CHECKED.update(TCH.CHECKED)
CHECKED.update(PSU.CHECKED)
CHECKED.update(PS2.CHECKED)
CHECKED.update(_PC.CHECKED)
import official_notices as _ON; _ON.apply(G, CHECKED)   # official notices read for the popular guides


_OFFICIAL = re.compile(r'//[^/]*(\.gov\.in|\.nic\.in|\.gov\.org|ibps\.in|sbi\.co\.in|bank\.in|icai\.org|icsi\.edu|icmai\.in|rbi\.org\.in|nta\.ac\.in|natboard\.edu\.in|consortiumofnlus\.ac\.in|iitk?\w*\.ac\.in|iim\w*\.ac\.in|xatonline\.in|snaptest\.org|aiimsexams\.ac\.in|aima\.in|sofworld\.org|licindia\.in|nabard\.org|sebi\.gov\.in|iibf\.org\.in)(/|$)', re.I)


def checked_against(code):
    """What the 'facts last checked' date really rests on: said the same way on every guide."""
    if code in REPORTED: return 'from the reports listed on this page; the official notice was not read'
    srcs = (ENT[code].get('src') if code in ENT else G[code].get('src')) or []
    if any(_OFFICIAL.search(x[1]) for x in srcs if len(x) > 1): return 'against the official pages and reports listed under Sources'
    return 'against the news and coaching reports listed under Sources; confirm on the official site'


def checked_line(code):
    d = _dt.date.fromisoformat(CHECKED.get(code, UPDATED_ISO))
    return (f'<p class="updated">Facts last checked <time datetime="{d.isoformat()}">{d.day} {d:%B %Y}</time> ' + checked_against(code) + ' · '
            f'<a href="/about/#how-we-check">How we check</a></p>')
# multi-day events (with an 'end' date) stay listed until their last day
# the Upcoming section lists only events that start on or after UPC_FROM; exam pages keep every date
UPC_FROM = max(_TODAY, _dt.date(2026, 12, 15))
UPC_ALL = list(UPC)


def upc_live(lst):
    """An exam that started before UPC_FROM but is still running stays in Upcoming, shown from UPC_FROM to its last day."""
    out = []
    for u in lst:
        if u['d'] < UPC_FROM.isoformat() <= u.get('end', ''):
            _end = _dt.date.fromisoformat(u['end'])
            u = dict(u, d=UPC_FROM.isoformat(), when=f'Under way, until {_end.day} {_end:%b %Y}')
        out.append(u)
    return out


UPC = [u for u in upc_live(UPC) if UPC_FROM <= _dt.date.fromisoformat(u['d']) <= _TODAY + _dt.timedelta(days=200)]
EXSUBJ.update({'NEET': [PH, CH, BI], 'JEEM': [MA, PH, CH], 'JEEA': [MA, PH, CH], 'CUET': [EN, GA, QA, RE, PH, CH, BI, MA],
               'CLAT': [EN, GA, LR, RE, QA], 'CAT': [EN, RE, QA], 'XAT': [EN, RE, QA, GA], 'CAF': [CM, LR, QA, RE, GA], 'SNAP': [EN, RE, QA], 'CMAT': [QA, RE, EN, GA],
               'GATE': [EN, QA, RE, MA], 'UGCNET': [TR, RE, CO], 'CUETPG': [EN, GA, QA, RE, PH, CH, BI, MA], 'NEETPG': [MS],
               'CSIRNET': [RE, QA, PH, CH, BI, MA], 'JAM': [PH, CH, MA, BI], 'CLATPG': [LR], 'AISSEE': [MA, RE, EN, GA, PH, CH, BI]})
EXSUBJ.update({_k: [MS] for _k in EM.EXSUBJ_ENT})
EXSUBJ.update({'MAT': [EN, RE, QA, GA], 'IMO': [MA, RE], 'ISO': [PH, CH, BI, RE]})  # gaps-cat-olympiads
SYEAR = {}
for _k, _x in ENT.items():
    _ex = S.get(_k, {})
    S[_k] = dict(name=_x['short'], level=_x['stream'] + '. ' + _x['elig'][0][1], note=_x['syl_note'],
                 stages=[dict(name=n, time=t, neg=m, rows=[list(r) for r in rows if r[0] != 'Total']) for n, t, m, rows in _x['stages']],
                 weight=_ex.get('weight'), wsrc=_ex.get('wsrc') or _x['pattern_note'], official=_ex.get('official'), officialSrc=_ex.get('officialSrc'))
    G.setdefault(_k, {})
    SYEAR[_k] = _x.get('yr', '2027')
for _k, (_o, _src) in EM.OFFICIAL.items():
    S[_k]['official'], S[_k]['officialSrc'] = _o, _src
for _k, (_w, _ws) in EM.WEIGHT.items():
    S[_k]['weight'], S[_k]['wsrc'] = _w, _ws
for _k, _n in EM.PAPERS_NOTE.items():
    G.setdefault(_k, {}).setdefault('papersNote', _n); G[_k].setdefault('papers', [])


def _job_year(k):
    """Year in a job exam's titles: 2027 once the next dated step on the calendar is itself named 2027 (e.g. 'NDA & NA (I) 2027'), else the running 2026 cycle."""
    us = sorted((u for u in UPC_ALL if u['code'] == k and (u.get('end') or u['d']) >= TODAY_ISO), key=lambda u: u['d'])
    return '2027' if us and re.search(r'(?<![/\d])2027', us[0]['event']) else '2026'


# Exams whose next exam or notice is in 2027 although the calendar entry does not carry the year in its name (Shankar, 31 Dec 2026).
# Later stages of a 2026 cycle (IBPS RRB mains, RRB JE CBT 2, RAS mains ...) and exams with no next date keep 2026.
YEAR_NEXT = {k: '2027' for k in ('TNG4', 'GRPD', 'BPSC', 'APG1', 'APG2', 'MSETCL', 'NAVY', 'IAF', 'DPC')}
# The body's own name says 2026 (or 2026-27), but the first exam or the applications are in 2027: both years.
YEAR_NEXT.update({k: '2026–27' for k in ('UPPC', 'RJCET', 'MPSCC', 'UPTET', 'NABARD', 'SEBIA', 'RVUNL')})
for _k in ORDER:
    SYEAR.setdefault(_k, max(_job_year(_k), YEAR_NEXT.get(_k, '2026')))
# The admit card and result pages: 2027 only where the next hall ticket or notice is for 2027 and no 2026 result is still the main news.
for _k in ('TNG4', 'GRPD', 'BPSC', 'APG1', 'APG2', 'MSETCL', 'GD', 'UPSC', 'KSET', 'MPPSC', 'ESE', 'CAPF', 'AISSEE', 'FMGE', 'NORCET'): UPD[_k]['yr'] = '2027'
for _k in ('UPPC', 'RJCET', 'MPSCC', 'UPTET', 'NABARD', 'SEBIA', 'RVUNL'): UPD[_k]['yr'] = '2026–27'
ALLX = ORDER + ENT_ORDER + PG_ORDER + SCH_ORDER
import hindi as _hindi
HI_KEYS = set(_hindi.HI_EXAMS)
HI_SLUGS = {SLUG[k] for k in HI_KEYS if k in SLUG}
JOB_SLUGS = {SLUG[k] for k in ORDER if k in SLUG}
ENT_SLUGS = {SLUG[k] for k in ENT_ORDER + PG_ORDER + SCH_ORDER if k in SLUG}
QL = {'grad': 'Graduate', '12': '12th pass', '10': '10th pass'}
LEVELS = OrderedDict([('10', ('govt-jobs-after-10th', '10th')), ('12', ('govt-jobs-after-12th', '12th (Plus Two)')),
                      ('grad', ('govt-jobs-after-graduation', 'graduation'))])
RANK = {'10': 1, '12': 2, 'grad': 3}
FIND = [
    dict(code='MTS', label='SSC MTS', q='10', min=18, max=25),
    dict(code='MTS', label='SSC Havaldar (CBIC, CBN)', q='10', min=18, max=27),
    dict(code='GD', label='SSC GD Constable', q='10', min=18, max=23),
    dict(code='GRPD', label='RRB Group D', q='10', min=18, max=33),
    dict(code='CHSL', label='SSC CHSL', q='12', min=18, max=27),
    dict(code='NTPC', label='RRB NTPC – 12th-level posts', q='12', min=18, max=30, posts='12th pass',
         desc='Ticket clerks, accounts clerks, junior clerks and trains clerks for Indian Railways.'),
    dict(code='CGL', label='SSC CGL', q='grad', min=18, max=32),
    dict(code='NTPC', label='RRB NTPC – graduate posts', q='grad', min=18, max=33, posts='Graduate',
         desc='Station masters, goods train managers, ticket supervisors and senior clerks for Indian Railways.'),
    dict(code='IBPSCL', label='IBPS Clerk', q='grad', min=20, max=28),
    dict(code='IBPSPO', label='IBPS PO', q='grad', min=20, max=30),
    dict(code='ALP', label='RRB Assistant Loco Pilot', q='10', min=18, max=30,
         desc='Needs an ITI, apprenticeship or engineering diploma along with Class 10.'),
    dict(code='SELPOST', label='SSC Selection Post', q='10', min=18, max=35,
         desc='Hundreds of central government posts at 10th, 12th and graduate level; age limit varies by post.'),
    dict(code='AGNI', label='Agniveer (Army)', q='10', min=17.5, max=22),
    dict(code='KLDC', label='Kerala PSC LDC (Kerala)', q='10', min=18, max=40),
    dict(code='TNG4', label='TNPSC Group 4 (Tamil Nadu)', q='10', min=18, max=37),
    dict(code='UPPC', label='UP Police Constable (Uttar Pradesh)', q='12', min=18, max=25),
    dict(code='BPSC', label='BPSC CCE: Deputy Collector, DSP and other posts (Bihar)', q='grad', min=20, max=37),
    dict(code='MPPSC', label='MPPSC State Service: Deputy Collector, DSP and other posts (Madhya Pradesh)', q='grad', min=21, max=40),
    dict(code='UPAUD', label='UPSSSC Auditor and Assistant Accountant (Uttar Pradesh)', q='grad', min=18, max=40,
         desc='Needs a B.Com and an O Level computer certificate (or equivalent), and a valid UPSSSC PET 2025 score.'),
    dict(code='UPTGT', label='UPESSC TGT: Assistant Teacher in aided secondary schools (Uttar Pradesh)', q='grad', min=21, max=62,
         desc='Needs a bachelor\'s degree with the relevant subjects and a B.Ed (or equivalent).'),
    dict(code='RPAPO', label='RPSC Assistant Prosecution Officer (Rajasthan)', q='grad', min=21, max=40,
         desc='Needs an LLB (law degree) from a recognised university.'),
    dict(code='MPPC', label='MP Police Constable (Madhya Pradesh)', q='10', min=18, max=33,
         desc='Needs Class 10 (Class 8 for ST candidates of MP for GD posts; Class 12 with science for radio posts).'),
    dict(code='RJCET', label='Rajasthan CET (Graduation Level): eligibility test for Rajasthan Group C jobs', q='grad', min=18, max=40,
         desc='A qualifying test: its score (valid for three years) is used to shortlist graduates for many RSSB recruitments.'),
    dict(code='MPSCC', label='MPSC Group C Combined Prelims (Maharashtra)', q='grad', min=18, max=38,
         desc='Most posts need a degree; some Group C posts accept Class 12 or other qualifications. Check the notification for your post.'),
    dict(code='KLDEG', label='Kerala PSC Degree Level: Assistant posts (Kerala)', q='grad', min=18, max=40,
         desc='Upper age 36 in the 2025 notifications now at the main exam stage; 40 for notifications after February 2026.'),
    dict(code='KLSI', label='Kerala PSC Sub Inspector of Police (Kerala)', q='grad', min=20, max=31,
         desc='Open market age limit in the 2025 notification; graduate constables and ministerial staff have higher limits. Physical standards apply.'),
    dict(code='UPPET', label='UPSSSC PET (Uttar Pradesh): eligibility test for UP Group C jobs', q='10', min=18, max=40,
         desc='A qualifying test: its score (valid for three years) is used to shortlist for UPSSSC Group C mains exams.'),
    dict(code='CAPF', label='UPSC CAPF Assistant Commandant (BSF, CRPF, CISF, ITBP, SSB)', q='grad', min=20, max=25,
         desc='Needs a bachelor’s degree; upper age relaxed by 5 years for SC and ST and 3 years for OBC. Physical standards and physical efficiency tests apply.'),
    dict(code='ESE', label='UPSC Engineering Services (ESE)', q='grad', min=21, max=30,
         desc='Needs a degree in engineering (civil, mechanical, electrical or electronics and telecommunication), or an equivalent.'),
    dict(code='TECH', label='RRB Technician Grade III', q='10', min=18, max=30, posts='Technician Grade III',
         desc='Needs an ITI or apprenticeship in the trade along with Class 10.'),
    dict(code='NAVY', label='Navy Agniveer MR', q='10', min=17.5, max=21, posts='Agniveer MR',
         desc='Chef, steward and hygienist sailors for a 4-year tenure; needs 50% in Class 10.'),
    dict(code='NAVY', label='Navy Agniveer SSR', q='12', min=17.5, max=21, posts='Agniveer SSR',
         desc='Sailors for a 4-year tenure; needs 12th with Physics and Maths.'),
    dict(code='IAF', label='Air Force Agniveer (Agniveervayu)', q='12', min=17.5, max=22),
    dict(code='NDA', label='NDA (Army, Navy, Air Force officer)', q='12', min=16.5, max=19.5),
    dict(code='DPC', label='Delhi Police Constable', q='12', min=18, max=25),
    dict(code='RRBJE', label='RRB Junior Engineer', q='12', min=18, max=33,
         desc='Needs an engineering diploma or degree.'),
    dict(code='TECH', label='RRB Technician Grade I (Signal)', q='12', min=18, max=33, posts='Technician Grade I',
         desc='Needs a B.Sc (Physics, Electronics, CS, IT) or an engineering diploma.'),
    dict(code='UPSC', label='UPSC Civil Services (IAS, IPS)', q='grad', min=21, max=32),
    dict(code='CDS', label='CDS (officer via IMA, OTA, INA, AFA)', q='grad', min=19, max=25,
         desc='Officer entry for graduates. IMA, Naval Academy and Air Force Academy are for men (age up to 24); women can apply only for OTA (19–25).'),
    dict(code='CTET', label='CTET Paper I (teacher, Classes 1–5)', q='12', min=0, max=None,
         desc='Teacher eligibility test with no age limit; needs a D.El.Ed or B.El.Ed along with 12th.'),
    dict(code='KTET', label='KTET (Kerala school teacher eligibility)', q='12', min=0, max=None,
         desc='Kerala teacher eligibility in four categories; needs a teacher-training diploma (D.El.Ed/TTC) or B.Ed for the category.'),
    dict(code='KSET', label='Kerala SET (higher secondary teacher eligibility)', q='grad', min=0, max=None,
         desc='For Kerala HSST posts; needs a Master’s degree with 50% and a B.Ed.'),
    dict(code='CPO', label='SSC CPO (Sub-Inspector)', q='grad', min=20, max=25),
    dict(code='SBICL', label='SBI Clerk', q='grad', min=20, max=28),
    dict(code='SBIPO', label='SBI PO', q='grad', min=21, max=30),
    dict(code='IBPSRRB', label='IBPS RRB Office Assistant', q='grad', min=18, max=28, posts='Office Assistant'),
    dict(code='IBPSRRB', label='IBPS RRB Officer Scale I', q='grad', min=18, max=30, posts='Officer Scale I (',
         desc='Assistant Manager in a Regional Rural Bank.'),
]
FIND += [dict(code=_k, label=_v[4], q='grad', min=_v[5], max=_v[6], desc=_v[7]) for _k, _v in PSC_NEW.items()]
FIND += FIN.FIND
FIND += TCH.FIND
FIND += PSU.FIND
FIND += PS2.FIND
FIND += [_v['find'] for _v in EM.JOB_NEW.values()]

e = lambda s: html.escape(str(s), quote=True)


def slugify(s):
    return re.sub(r'[^a-z0-9]+', '-', s.lower().replace('&', 'and')).strip('-')


def first_sentence(s):
    return re.split(r'(?<=\.)\s', s)[0]


def pay_nums(s):
    return [int(x.replace(',', '')) for x in re.findall(r'[\d,]{4,}', str(s))]


def pay_range(code, only=None):
    posts = [p for p in G[code]['posts'] if not only or p[1] == only or p[0].startswith(only)]
    nums = [n for p in posts for n in pay_nums(p[3]) if n > 1000]
    if not nums:
        return 'As per post'
    lo, hi = min(nums), max(nums)
    f = lambda n: '₹' + f'{n:,}'.replace(',', '_').replace('_', ',') if n < 100000 else '₹' + f'{n:,}'
    fmt = lambda n: '₹' + indian(n)
    return fmt(lo) if lo == hi else f'{fmt(lo)}–{fmt(hi)}'


def indian(n):
    s = str(n)
    if len(s) <= 3:
        return s
    head, tail = s[:-3], s[-3:]
    parts = []
    while len(head) > 2:
        parts.insert(0, head[-2:]); head = head[:-2]
    if head:
        parts.insert(0, head)
    return ','.join(parts) + ',' + tail


def ex_qual(code):
    if G[code].get('qlabel'):
        return G[code]['qlabel']
    return '12th pass or Graduate' if code == 'NTPC' else QL[G[code]['q']]


def num(n):
    if n is None:
        return '–'
    if float(n).is_integer():
        return str(int(n))
    return f'{int(n)}½' if n % 1 == 0.5 and n < 100 else str(n)


def tot(vals):
    v = [x for x in vals if x is not None]
    return num(sum(v)) if v else '–'


def agestr(g):
    a, b = g['age']
    if a is None and b is None:
        return 'No age limit'
    return f'{num(a)}+' if b is None else f'{num(a)}–{num(b)}'


def agefull(g):
    if g['age'] == [None, None]:
        return 'No age limit'
    return 'No upper age limit' if g['age'][1] is None else f'{agestr(g)} years'


def rowage(r):
    if r['max'] is None and not r['min']: return 'No limit'
    return f'{num(r["min"])}+' if r['max'] is None else f'{num(r["min"])}–{num(r["max"])}'


RELAX = 'OBC +3 years, SC/ST +5 years, PwBD +10 years (more for reserved PwBD), ex-servicemen as per rules.'


# ---------------------------------------------------------------- page shell
# Top menu (27 Dec 2026): four buttons, the steps every student takes for any exam, and "More" with everything else, on every page.
NAV_TOP = [('/all-exams/', 'All exams', '🎯'), ('/study-material/', 'Notes', '📖'), ('/practice/', 'Practice', '✏️'), ('/mock-tests/', 'Mock tests', '⏱️')]
NAV_MORE = [('/exams/', 'Govt exams', '💼'), ('/admission-exams/', 'Entrance exams', '🎓'), ('/ca-cs-cma/', 'CA, CS, CMA', '🧾'), ('/school/', 'Class 6–12', '📘'), ('/kids/', 'Class 1–5', '🎈'), ('/semester/', 'College notes', '🏫'),
            ('/latest-jobs/', 'Latest jobs', '🔔'), ('/exam-news/', 'Latest exams', '📅'), ('/current-affairs/', 'Current affairs', '📰'), ('/daily-quiz/', 'Daily quiz', '🧠'),
            ('/previous-year-papers/', 'Previous papers', '📄'), ('/tools/', 'Free tools', '🧰')]


def nav_html(nav):
    """nav = the menu page the current page belongs to. It is marked in the row, or inside More with the More button lit."""
    def a(p, n, ic): return f'<a href="{p}"{" aria-current=page" if p == nav else ""}><span class="ni" aria-hidden="true">{ic}</span>{e(n)}</a>'
    on = any(p == nav for p, _, _ in NAV_MORE)
    return (''.join(a(*x) for x in NAV_TOP)
            + f'<details class="nmore{" on" if on else ""}"><summary><span class="ni" aria-hidden="true">☰</span><span>More</span></summary><div class="nmp">{"".join(a(*x) for x in NAV_MORE)}</div></details>')


ADM = '/admission-exams/'
# breadcrumb trails use the same names as the top menu; the exam calendar sits under Latest exams
CRUMB_NAME = {'/exams/': 'Govt exams', '/school/': 'Class 6–12', '/kids/': 'Class 1–5', '/study-material/': 'Free study material', '/tools/': 'Free tools', '/upcoming-exams/': 'Exam calendar'}


def crumb_names(crumbs):
    out = []
    for p, n in crumbs:
        if p == '/upcoming-exams/' and not any(q == '/exam-news/' for q, _ in out):
            out.append(('/exam-news/', 'Latest exams'))
        out.append((p, CRUMB_NAME.get(p, n)))
    return out


NAV_ALIAS = {'/ca-foundation/': '/ca-cs-cma/', '/eligibility-checker/': '/tools/', '/upcoming-exams/': '/exam-news/', ENT_HUB: ADM, ENT_HUB_PG: ADM}


SEARCH_IDX = {}


def meta_desc(d, n=160):
    """A complete-sentence meta description of at most n characters (no trailing ellipsis)."""
    d = ' '.join(d.split())
    if len(d) <= n:
        return d
    cut = d[:n]
    # 1) end at the last full sentence that fits
    i = max(cut.rfind('. '), cut.rfind('? '), cut.rfind('! '))
    if i >= 70:
        return cut[:i + 1]
    # 2) end at the last clause/list boundary and close the sentence
    for sep in ('; ', ', ', ' and ', ' or ', ' (', ' – ', ': '):
        j = cut.rfind(sep)
        if j >= 90:
            t = cut[:j].rstrip(',;:–( ')
            if t.count('(') > t.count(')'):
                t = t[:t.rfind('(')].rstrip(' ,')
            return t + '.'
    return cut.rsplit(' ', 1)[0].rstrip(',;:–( ') + '.'


IG_URL = 'https://www.instagram.com/a2zprep.in/'
IG_ICON = '<svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r="1" fill="currentColor" stroke="none"/></svg>'
IG_BTN = f'<a class="igbtn" href="{IG_URL}" target="_blank" rel="noopener">{IG_ICON}<span>Follow @a2zprep.in</span></a>'


# State filter: exams that only people of one state can sit (or that are for one state's jobs).
STATE_OF = {'KTET': 'Kerala', 'KSET': 'Kerala', 'KLSI': 'Kerala', 'KLDEG': 'Kerala', 'MPSCC': 'Maharashtra', 'RJCET': 'Rajasthan', 'MPPC': 'Madhya Pradesh', 'MPPSC': 'Madhya Pradesh', 'RPAPO': 'Rajasthan', 'UPTGT': 'Uttar Pradesh', 'TNG4': 'Tamil Nadu', 'KLDC': 'Kerala', 'UPPC': 'Uttar Pradesh', 'BPSC': 'Bihar', 'UPPET': 'Uttar Pradesh', 'UPAUD': 'Uttar Pradesh'}
STATE_OF.update({_k: _v[2] for _k, _v in PSC_NEW.items()})
STATE_OF.update({_k: TCH.NEW[_k][2] for _k in TCH.ORDER if TCH.NEW[_k][2]})
STATE_OF.update({_k: PSU.NEW[_k][2] for _k in PSU.ORDER})
STATE_OF.update({_k: PS2.NEW[_k][2] for _k in PS2.ORDER})
STATE_EXTRA = {'Tamil Nadu': ['/study/tamil-nadu-', '/study/tnpsc-'], 'Bihar': ['/study/bihar-'], 'Uttar Pradesh': ['/study/uttar-pradesh-'], 'Rajasthan': ['/study/rajasthan-'], 'Maharashtra': ['/study/maharashtra-', '/study/marathi-'], 'Madhya Pradesh': ['/study/madhya-pradesh-']}
# Extra pages the state filter on hub pages must place in a state (study topics and state GK practice sets); used by stbar() only
STATE_FILTER_EXTRA = {'Bihar': ['/study/bpsc-'], 'Uttar Pradesh': ['/study/upsssc-', '/study/upessc-', '/study/uppsc-'], 'Rajasthan': ['/study/rpsc-'],
                      'Maharashtra': ['/study/mpsc-'], 'Madhya Pradesh': ['/study/mppsc-'], 'Kerala': ['/study/kerala-', '/study/ktet-', '/study/malayalam-for-kerala-psc/']}
for _st in set(STATE_OF.values()):
    STATE_FILTER_EXTRA.setdefault(_st, []).extend(['/practice/general-awareness-and-science/' + _st.lower().replace(' ', '-') + '-gk/', '/mock-tests/' + _st.lower().replace(' ', '-') + '-gk-practice-set-'])
STATES = ['Andhra Pradesh', 'Arunachal Pradesh', 'Assam', 'Bihar', 'Chhattisgarh', 'Goa', 'Gujarat', 'Haryana', 'Himachal Pradesh',
          'Jharkhand', 'Karnataka', 'Kerala', 'Madhya Pradesh', 'Maharashtra', 'Manipur', 'Meghalaya', 'Mizoram', 'Nagaland', 'Odisha',
          'Punjab', 'Rajasthan', 'Sikkim', 'Tamil Nadu', 'Telangana', 'Tripura', 'Uttar Pradesh', 'Uttarakhand', 'West Bengal']
UTS = ['Andaman and Nicobar Islands', 'Chandigarh', 'Dadra and Nagar Haveli and Daman and Diu', 'Delhi', 'Jammu and Kashmir',
       'Ladakh', 'Lakshadweep', 'Puducherry']


def stbar(default=''):
    """default='all': a visitor who has not picked a filter yet sees every state's exams on this page, not national exams only."""
    pre, n = {}, {}
    for k, st in STATE_OF.items():
        sl = SLUG[k]
        ps = [f'/{sl}/', f'/mock-tests/{sl}-']
        if WEBBOOK_OF.get(k):
            ps.append(f'/study-material/{WEBBOOK_OF[k]}/')
        cur = pre.setdefault(st, [])
        cur.extend(x for x in ps + STATE_EXTRA.get(st, []) + STATE_FILTER_EXTRA.get(st, []) if x not in cur)
        n[st] = n.get(st, 0) + 1
    nat = sorted({f'/mock-tests/{m["slug"]}/' for m in MOCKS if m['code'] not in STATE_OF} |
                 {f'/study-material/{b}/' for b in set(WEBBOOK_OF.values()) if not any(STATE_OF.get(c) for c, bb in WEBBOOK_OF.items() if bb == b)})
    data = html.escape(json.dumps({'pre': pre, 'n': n, 'ex': sorted(set(SLUG.values())), 'nat': nat}), quote=True)
    opt = lambda xs: ''.join(f'<option>{x}</option>' for x in xs)
    return (f'<div class="stbar" data-map="{data}"' + (f' data-default="{default}"' if default else '') + f'><label for="st-sel"><svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="2" '
            f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 21s-7-6.2-7-11a7 7 0 0 1 14 0c0 4.8-7 11-7 11z"/><circle cx="12" cy="10" r="2.5"/></svg>Show exams for</label>'
            f'<select id="st-sel"><option value="">All India (national and every state)</option><option value="national">National exams only</option><optgroup label="Your state first, then national">{opt(STATES)}</optgroup>'
            f'<optgroup label="Union Territories">{opt(UTS)}</optgroup></select>'
            f'<button type="button" class="stloc" hidden><svg viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><circle cx="12" cy="12" r="3"/><path d="M12 2v3M12 19v3M2 12h3M19 12h3"/><circle cx="12" cy="12" r="7"/></svg>Use my location</button>'
            f'<span class="stmsg small" aria-live="polite">Showing national exams only. For state exams like Kerala PSC, TNPSC or BPSC, choose your state, or All India, from the list.</span></div>')



def distinct_q():
    """Number of different practice questions: a question that appears on several exams' pages counts once."""
    return len({(re.sub(r'\s+', ' ', q['q']).strip(), tuple(map(str, q['o']))) for q in Q})

def site_counts():
    """Honest numbers, counted from the site's own data at build time."""
    import glob as _g
    _live = [m for m in MOCKS if all(os.path.exists(os.path.join(TOOLS, 'mocks', x[1] + '.txt')) for x in m['sections'])]
    mocks = sum(1 for m in _live if not m.get('model'))  # same split as /mock-tests/: full mocks and model papers are counted apart
    models = sum(1 for m in _live if m.get('model'))
    _ls = [x for x in _g.glob(os.path.join(ROOT, 'school', 'class-*', '*', '*', 'index.html')) if os.sep + 'commerce' + os.sep not in x and os.sep + 'board-exam' + os.sep not in x]  # chapter lessons only (not subject hubs or board-revision copies)
    _ls += [x for x in _g.glob(os.path.join(ROOT, 'school', 'class-12', 'commerce', '*', '*', 'index.html')) if 'mock-paper' not in x and 'practice-test' not in x]
    _ls += _g.glob(os.path.join(ROOT, 'school', 'kerala-class-10', '*', '*', 'index.html'))
    lessons = len(_ls)
    pools = {x[1] for m in MOCKS if all(os.path.exists(os.path.join(TOOLS, 'mocks', x[1] + '.txt')) for x in m['sections']) for x in m['sections']}  # each question set once, even if several mocks share it
    seen = set()  # count each distinct question once (passage + question + options), even if two sets repeat it
    for p in pools:
        cur = ''
        for b in open(os.path.join(TOOLS, 'mocks', p + '.txt'), encoding='utf-8').read().split('\n\n'):
            b = b.strip()
            if b.startswith('P:'): cur = '' if b[2:].strip() == '-' else b
            elif b.startswith('Q:'): seen.add((cur, re.sub(r'\s+', ' ', b.split('\nANS')[0])))
            elif cur and not b.startswith('#'): cur += b
    mq = len(seen)
    return [(len(ALLX), 'exam guides'), (mocks, 'free full mock tests'), (models, 'model papers'), (mq, 'mock test questions'), (distinct_q(), 'practice questions'), (len(WEBBOOKS), 'study books'), (lessons, 'school lessons')]


def hstats():
    return ''.join(f'<span><b>{n:,}</b> {t}</span>' for n, t in site_counts() if n) + '<span><b>Daily</b> fact checks</span>'


def home_share():
    """Home page: how much is free here, with buttons to pass the site on."""
    c = dict((t, n) for n, t in site_counts())
    li = ''.join(f'<li><b>{indian(n)}</b> {t}</li>' for n, t in site_counts() if n) + '<li><b>Daily</b> quiz and current affairs</li>'
    text = (f"Free preparation for government jobs and entrance exams: {c['exam guides']} exam guides, {c['free full mock tests']} full mock tests, {c['model papers']} model papers, "
            f"{indian(c['practice questions'])} practice questions with solutions, study notes and a daily quiz. All free on A2Z Prep: {SITE}/")
    return (f'<section class="hshare"><div class="wrap"><div class="share-box"><h2 class="sb-h">Free for every student. Pass it on.</h2>'
            f'<p class="hsl">Everything on A2Z Prep is free to use, from <span class="web-only">Class 1</span><span class="app-only">school</span> lessons to full mock tests. Know someone preparing for an exam? Send them the site.</p>'
            f'<div data-share="{e(text)}" data-lead="" data-shc="home"></div></div></div></section>')


def guide_share(name, url, mock):
    """Exam page: a share box that asks visitors to pass the page to a friend preparing for the same exam."""
    what = 'eligibility, syllabus, a full mock test and practice questions with solutions' if mock else 'eligibility, syllabus and practice questions with solutions'
    text = f'Preparing for {name}? This free guide has {what}: {SITE}{url}'
    lead = f'Share with a friend preparing for {name}'
    return f'<div data-share="{e(text)}" data-lead="{e(lead)}" data-shc="exam-page"></div>'


def lang_switch(path):
    """EN/हि switch: Hindi pages link back to English; English guides with a Hindi version link to it; elsewhere to the Hindi hub."""
    if path.startswith('/hi/'):
        rest = path[4:]
        en = '/' + rest if rest and rest != 'daily-quiz/' else ('/daily-quiz/' if rest == 'daily-quiz/' else '/')
        return f'<a class="lswitch" href="{en}" lang="en" title="English">EN</a>'
    seg = path.strip('/').split('/')[0]
    hi = f'/hi/{seg}/' if seg and path == f'/{seg}/' and seg in HI_SLUGS else ('/hi/daily-quiz/' if path == '/daily-quiz/' else '/hi/')
    return f'<a class="lswitch" href="{hi}" lang="hi" title="हिंदी में">हि</a>'


def og_key(path):
    """Which section preview image a page gets."""
    pre = [('/school/class-10/board-exam', 'board'), ('/school/', 'school'), ('/kids/', 'kids'), ('/mock-tests/', 'mock'), ('/study-material/', 'study'), ('/study/', 'study'),
           ('/upcoming-exams/', 'upcoming'), ('/latest-jobs/', 'latest'), ('/exam-analysis/', 'latest'), ('/current-affairs/', 'current'), ('/tools/', 'tools'), ('/eligibility-checker/', 'tools'),
           ('/hi/', 'hindi'), ('/ml/', 'malayalam'), ('/admission-exams/', 'entrance'), ('/entrance-exams', 'entrance'), ('/exams/', 'jobs'), ('/govt-jobs', 'jobs')]
    for pf, k in pre:
        if path.startswith(pf):
            return k
    seg = path.strip('/').split('/')[0]
    if seg in ENT_SLUGS:
        return 'entrance'
    if seg in JOB_SLUGS or seg.endswith('-exams'):
        return 'jobs'
    return 'default'


def place_stbar(body, default=''):
    """Put the state filter just below the page heading and its lead paragraph, not above the title."""
    bar = '<div class="stwrap stin">' + stbar(default) + '</div>'
    i = body.find('</h1>')
    if i < 0:
        return bar + body
    j = i + 5
    m = re.match(r'\s*<p class="(?:lead|muted)[^"]*"[^>]*>.*?</p>', body[j:], re.S)
    if m:
        j += m.end()
    m = re.match(r'\s*<p class="(?:small|muted small)[^"]*"[^>]*>.*?</p>', body[j:], re.S)
    if m:
        j += m.end()
    return body[:j] + bar + body[j:]


_TITLE_TAILS = (' (Free, Timed)', ' (मुफ़्त, टाइम्ड)', ' with Answers')


def fit_title(t, n=70):
    """Search results cut titles at about 60 characters: drop the middle parts, then the brand, then end at a natural break."""
    if len(t) <= n:
        return t
    parts = t.split(' | ')
    brand = ' | A2Z Prep' if len(parts) > 1 and parts[-1] == 'A2Z Prep' else ''
    core = parts[0]
    if len(parts) > 2 and 'Study Material' in parts[1] and len(core + ' Notes' + brand) <= n:
        return core + ' Notes' + brand
    if len(core + brand) <= n:
        return core + brand
    if len(core) <= n:
        return core
    for tail in _TITLE_TAILS:  # keep what tells a timed mock test from the same paper with answers
        if core.endswith(tail) and len(core) > len(tail) + 20:
            head = core[:-len(tail)]
            while len(head + tail) > n and re.search(r' \([^()]*\)', head):  # drop '(2026 Pattern)', then the longest bracketed part
                m = max(re.finditer(r' \([^()]*\)', head), key=lambda x: (bool(re.search(r'\d{4}|Pattern', x.group(0))), len(x.group(0))))
                head = head[:m.start()] + head[m.end():]
            if len(head + tail) <= n:
                return head + tail
            if len(head) <= n:  # better no tail than half of one, e.g. '... (Free'
                return head
    cuts = [m.start() for m in re.finditer(r': |, | \(| – | and ', core) if 35 <= m.start() <= n]
    cut = core[:max(cuts)] if cuts else core[:n + 1].rsplit(' ', 1)[0]
    cut = re.sub(r'\s+(and|or|the|of|in|to|for|with|a|an|&)$', '', cut.rstrip(',;:–-( '), flags=re.I).rstrip(',;:–-( ')
    return cut


def hreflang(path):
    """English and Hindi versions of the same guide point at each other."""
    if path.startswith('/hi/'):
        seg = path[4:].strip('/')
        if not (seg == 'daily-quiz' or (seg in HI_SLUGS and '/' not in seg)):
            return ''
        en, hi = f'/{seg}/', path
    else:
        seg = path.strip('/')
        if not (seg == 'daily-quiz' or (seg in HI_SLUGS and '/' not in seg)):
            return ''
        en, hi = path, f'/hi/{seg}/'
    return (f'<link rel="alternate" hreflang="en-IN" href="{SITE}{en}"><link rel="alternate" hreflang="hi-IN" href="{SITE}{hi}">'
            f'<link rel="alternate" hreflang="x-default" href="{SITE}{en}">\n')


# Hindi wording for the header, menu, breadcrumbs, request strip and footer on Hindi pages (the page body is written in Hindi by its own builder).
HI_CHROME = [
    ('>Skip to content<', '>मुख्य सामग्री पर जाएँ<'),
    ('>All exams</a>', '>सभी परीक्षाएँ</a>'), ('>Notes</a>', '>नोट्स</a>'), ('>Mock tests</a>', '>मॉक टेस्ट</a>'), ('<span>More</span></summary>', '<span>और</span></summary>'),
    ('>Entrance exams</a>', '>प्रवेश परीक्षा</a>'), ('>College notes</a>', '>कॉलेज नोट्स</a>'), ('>Daily quiz</a>', '>डेली क्विज़</a>'),
    ('>Job exams</a>', '>नौकरी परीक्षा</a>'),
    ('<span class="nlg">Entrance</span><span class="nsm">Entrance</span>', '<span class="nlg">प्रवेश परीक्षा</span><span class="nsm">प्रवेश</span>'),
    ('>Latest jobs</a>', '>लेटेस्ट जॉब्स</a>'), ('>Latest exams</a>', '>लेटेस्ट परीक्षाएँ</a>'),
    ('>Govt exams</a>', '>सरकारी परीक्षा</a>'), ('>Exam calendar</a>', '>परीक्षा कैलेंडर</a>'), ('>Class 6–12</a>', '>कक्षा 6–12</a>'), ('>Class 1–5</a>', '>कक्षा 1–5</a>'),
    ('>Free study material</a>', '>मुफ़्त स्टडी मटेरियल</a>'), ('>Free tools</a>', '>मुफ़्त टूल्स</a>'),
    ('<span class="nlg">Upcoming</span><span class="nsm">Upcoming</span>', '<span class="nlg">आगामी परीक्षाएँ</span><span class="nsm">आगामी</span>'),
    ('>Current affairs</a>', '>करंट अफेयर्स</a>'),
    ('>School</a>', '>स्कूल</a>'), ('>Kids</a>', '>बच्चे</a>'),
    ('<span class="nlg">Study</span><span class="nsm">Study</span>', '<span class="nlg">स्टडी मटेरियल</span><span class="nsm">स्टडी</span>'),
    ('>Practice</a>', '>अभ्यास</a>'),
    ('<span class="nlg">Mock tests</span><span class="nsm">Mock tests</span>', '<span class="nlg">मॉक टेस्ट</span><span class="nsm">मॉक टेस्ट</span>'),
    ('>Previous papers</a>', '>पिछले पेपर</a>'), ('>Tools</a>', '>टूल्स</a>'),
    ('>Search A2Z Prep</label>', '>A2Z Prep में खोजें</label>'),
    ('placeholder="Search exams, syllabus, results…"', 'placeholder="परीक्षा, सिलेबस, रिज़ल्ट खोजें…"'),
    ('data-acct>Sign in free</a>', 'data-acct>मुफ़्त साइन इन</a>'),
    ('<li><a href="/">Home</a></li>', '<li><a href="/">होम</a></li>'),
    ('<li><a href="/mock-tests/">Mock tests</a></li>', '<li><a href="/mock-tests/">मॉक टेस्ट</a></li>'),
    ('<b>Missing an exam, a topic or more questions?</b> <span class="muted">Tell us and we will add it.</span>', '<b>कोई परीक्षा, टॉपिक या और प्रश्न चाहिए?</b> <span class="muted">हमें बताइए, हम जोड़ देंगे।</span>'),
    ('>Request it</a>', '>अनुरोध भेजें</a>'),
    ('Free notes, practice and mock tests.', 'मुफ़्त नोट्स, अभ्यास और मॉक टेस्ट।'),
    (f'Guides, syllabus and questions for {EXAM_LIST}. Each exam guide lists its sources.', 'SSC, रेलवे, बैंक, UPSC, शिक्षक, रक्षा और राज्य परीक्षाओं के गाइड, सिलेबस और प्रश्न। हर परीक्षा गाइड में उसके स्रोत दिए हैं।'),
    ('<span>Follow @a2zprep.in</span>', '<span>@a2zprep.in फ़ॉलो करें</span>'),
    ('On Instagram: a quiz Reel every evening at 7 pm.', 'Instagram पर: हर शाम 7 बजे एक क्विज़ रील।'),
    ('<h2>Govt exams</h2>', '<h2>सरकारी परीक्षाएँ</h2>'), ('>All govt exams</a>', '>सभी सरकारी परीक्षाएँ</a>'),
    ('>Latest exams: calendar, admit cards, answer keys, results</a>', '>लेटेस्ट परीक्षाएँ: कैलेंडर, एडमिट कार्ड, आंसर की, रिज़ल्ट</a>'),
    ('>Class 6–12: maths and science</a>', '>कक्षा 6–12: गणित और विज्ञान</a>'), ('>Class 1–5: maths and science games</a>', '>कक्षा 1–5: गणित और विज्ञान के खेल</a>'),
    ('>SSC exams</a>', '>SSC परीक्षाएँ</a>'), ('>Railways exams</a>', '>रेलवे परीक्षाएँ</a>'), ('>Banking exams</a>', '>बैंक परीक्षाएँ</a>'),
    ('>Civil services exams</a>', '>सिविल सेवा परीक्षाएँ</a>'), ('>Teaching exams</a>', '>शिक्षक परीक्षाएँ</a>'), ('>Defence exams</a>', '>रक्षा परीक्षाएँ</a>'),
    ('>State government exams</a>', '>राज्य सरकार परीक्षाएँ</a>'), ('>All job exams</a>', '>सभी नौकरी परीक्षाएँ</a>'),
    ('<h2>Find your exam</h2>', '<h2>अपनी परीक्षा खोजें</h2>'),
    ('>Career &amp; exam finder</a>', '>करियर और परीक्षा फ़ाइंडर</a>'), ('>My preparation</a>', '>मेरी तैयारी</a>'),
    ('>Jobs after 10th</a>', '>10वीं के बाद सरकारी नौकरी</a>'), ('>Jobs after 12th</a>', '>12वीं के बाद सरकारी नौकरी</a>'),
    ('>Jobs after graduation</a>', '>स्नातक के बाद सरकारी नौकरी</a>'), ('>All admission exams</a>', '>सभी प्रवेश परीक्षाएँ</a>'),
    ('>Entrance exams after 12th</a>', '>12वीं के बाद प्रवेश परीक्षाएँ</a>'), ('>Exams after graduation</a>', '>स्नातक के बाद प्रवेश परीक्षाएँ</a>'),
    ('<h2>Prepare</h2>', '<h2>तैयारी</h2>'),
    ('>Upcoming exams</a>', '>आगामी परीक्षाएँ</a>'), ('>Latest jobs and results</a>', '>लेटेस्ट जॉब्स और रिज़ल्ट</a>'), ('>Latest exams: admit cards, answer keys, results</a>', '>परीक्षा समाचार: एडमिट कार्ड, आंसर की, रिज़ल्ट</a>'),
    ('>Previous cut-offs</a>', '>पिछले कट-ऑफ़</a>'), ('>Exam analysis</a>', '>परीक्षा विश्लेषण</a>'),
    ('>A2Z Prep Kids: Class 1–5 maths and science games</a>', '>A2Z Prep Kids: कक्षा 1–5 गणित और विज्ञान के खेल</a>'),
    ('>School: Class 6–10 Maths and Science</a>', '>स्कूल: कक्षा 6–10 गणित और विज्ञान</a>'),
    ('>Free study material</a>', '>मुफ़्त स्टडी मटेरियल</a>'), ('>Syllabus and exam pattern</a>', '>सिलेबस और परीक्षा पैटर्न</a>'),
    ('>Practice questions</a>', '>अभ्यास प्रश्न</a>'), ('>Previous year papers</a>', '>पिछले वर्ष के पेपर</a>'), ('>Free mock tests</a>', '>मुफ़्त मॉक टेस्ट</a>'), ('>Free tools</a>', '>मुफ़्त टूल्स</a>'),
    ('>Request an exam</a>', '>परीक्षा जोड़ने का अनुरोध</a>'), ('>Photo and signature resizer</a>', '>फ़ोटो और हस्ताक्षर रिसाइज़र</a>'),
    ('>About A2Z Prep</a>', '>A2Z Prep के बारे में</a>'),
    ('title="Clears your saved progress on this device and reloads the latest version of the site">↻ Reset saved data and refresh</button>',
     'title="इस डिवाइस पर सेव की गई प्रगति हटाता है और साइट का नया संस्करण लोड करता है">↻ सेव किया डेटा हटाएँ और रिफ़्रेश करें</button>'),
    ('A2Z Prep is an independent free resource, not affiliated with SSC, RRB, IBPS, SBI, UPSC, NTA, CBSE, any PSC or any government body. Exam details are summarised from official notifications and, where a page says so, from news reports, and can change; always confirm on the official website before applying. Practice questions are original, written to match previous-year patterns.',
     'A2Z Prep एक स्वतंत्र, मुफ़्त संसाधन है। इसका SSC, RRB, IBPS, SBI, UPSC, NTA, CBSE, किसी PSC या किसी सरकारी संस्था से कोई संबंध नहीं है। परीक्षा की जानकारी आधिकारिक अधिसूचनाओं से संक्षेप में ली गई है और बदल सकती है, इसलिए आवेदन से पहले आधिकारिक वेबसाइट पर ज़रूर जाँचें। अभ्यास प्रश्न मौलिक हैं और पिछले वर्षों के पैटर्न पर लिखे गए हैं।'),
]


def hindi_chrome(h):
    """Put the shared page frame (everything outside <main>) into Hindi and mark the page as Hindi."""
    a, rest = h.split('<main id="main">', 1)
    mid, b = rest.split('</main>', 1)
    for en, hi in HI_CHROME:
        a, b = a.replace(en, hi), b.replace(en, hi)
    a = a.replace('<html lang="en">', '<html lang="hi">', 1).replace('<meta property="og:locale" content="en_IN">', '<meta property="og:locale" content="hi_IN">', 1)
    return a + '<main id="main">' + mid + '</main>' + b


import urllib.parse
import html as html_lib


def _more_kind(path):
    if path.startswith('/mock-tests/') and path != '/mock-tests/':
        return 'mock tests'
    if path.startswith(('/study-material/', '/study/')) and path.count('/') > 2:
        return 'study material'
    if path.startswith('/school/') and path.count('/') > 3:
        return 'lessons and practice'
    if path.startswith('/kids/') and path.count('/') > 3:
        return 'games and practice'
    if '/practice/' in path:
        return 'practice questions'
    return None


# Pages open to Google that no other open page led to (31 Dec 2026): each is linked from the open page a student would come from.
_CH = [('Class 6 to 9', [('/school/class-6/maths/data-handling/', 'Class 6 Maths: Data Handling'), ('/school/class-7/science/light/', 'Class 7 Science: Light, Shadows and Reflections'),
                         ('/school/class-8/maths/geometric-themes/', 'Class 8 Maths: Geometric Themes'), ('/school/class-9/maths/quadrilaterals/', 'Class 9 Maths: Quadrilaterals')]),
       ('Class 10', [('/school/class-10/board-exam/cbse-class-10-science-model-paper-1/', 'CBSE Science Model Paper 1 with answers'), ('/school/class-10/board-exam/our-environment/', 'CBSE Science: Our Environment, important questions'),
                     ('/school/kerala-class-10/maths/polynomials-and-equations/', 'Kerala Maths: Polynomials and Equations'), ('/school/kerala-class-10/physics/electromagnetic-induction/', 'Kerala Physics: Electromagnetic Induction'),
                     ('/school/kerala-class-10/sslc-exam/kerala-sslc-physics-model-paper-1/', 'Kerala SSLC Physics Model Paper 1'), ('/school/kerala-class-10/sslc-exam/kerala-sslc-biology-model-paper-1/', 'Kerala SSLC Biology Model Paper 1')]),
       ('Class 11 Science', [('/school/class-11/physics/system-of-particles-and-rotational-motion/', 'Physics: Rotational Motion'), ('/school/class-11/chemistry/equilibrium/', 'Chemistry: Equilibrium'),
                             ('/school/class-11/biology/plant-kingdom/', 'Biology: Plant Kingdom'), ('/school/class-11/biology/anatomy-of-flowering-plants/', 'Biology: Anatomy of Flowering Plants')]),
       ('Class 12 Science', [('/school/class-12/maths/application-of-integrals/', 'Maths: Application of Integrals'), ('/school/class-12/physics/dual-nature-of-radiation-and-matter/', 'Physics: Dual Nature of Radiation and Matter'),
                             ('/school/class-12/chemistry/biomolecules/', 'Chemistry: Biomolecules'), ('/school/class-12/biology/organisms-and-populations/', 'Biology: Organisms and Populations')]),
       ('Class 12 Commerce', [('/school/class-12/commerce/accountancy/cash-flow-statement/', 'Accountancy: Cash Flow Statement'), ('/school/class-12/commerce/business-studies/principles-of-management/', 'Business Studies: Principles of Management'),
                              ('/school/class-12/commerce/business-studies/consumer-protection/', 'Business Studies: Consumer Protection'), ('/school/class-12/commerce/economics/national-income-accounting/', 'Economics: National Income Accounting'),
                              ('/school/class-12/commerce/basic-mathematics/definite-integrals-and-its-application-to-areas/', 'Basic Maths: Definite Integrals and Areas')])]
_CW = '/ca-foundation/written-practice/'
READ_NEXT = {
    '/school/': ('Popular chapters and papers', _CH),
    '/ca-foundation/': ('Written questions with model answers', [('', [(_CW + 'paper-1-accounting/theoretical-framework/', 'Accounting: Theoretical Framework'), (_CW + 'paper-2-business-laws/indian-regulatory-framework/', 'Business Laws: Indian Regulatory Framework'),
        (_CW + 'paper-2-business-laws/the-sale-of-goods-act-1930/', 'Business Laws: The Sale of Goods Act, 1930'), (_CW + 'paper-3-quantitative-aptitude/sequences-and-series/', 'Quantitative Aptitude: Sequences and Series'), (_CW + 'paper-3-quantitative-aptitude/basics-of-calculus/', 'Quantitative Aptitude: Basics of Calculus')])]),
    '/bpsc-cce/': ('Read next', [('', [('/study/bpsc-prelims-past-papers-2027/bpsc-cce-prelims-current-affairs-and-mental-ability-the-35-40-marks-to-bank/', 'BPSC prelims: current affairs and mental ability')])]),
    '/jee-main/': ('Read next', [('', [('/study/jee-main-past-papers-2027/jee-main-final-two-week-revision-plan/', 'JEE Main: final two-week revision plan')])]),
    '/upsc-capf/': ('Read next', [('', [('/study/upsc-capf-paper-2-essay-comprehension/capf-developing-counter-arguments-method-and-worked-illustration/', 'CAPF Paper 2: how to write counter-arguments')])]),
    '/all-exams/': ('More on A2Z Prep', [('', [('/syllabus/', 'Syllabus and pattern of every exam'), ('/tools/', 'Free tools'), ('/my-prep/', 'My preparation'), ('/hi/', 'हिंदी में परीक्षा गाइड')])]),
    '/about/': ('', [('', [('/terms/', 'Terms and disclaimer')])]),
}


def read_next(path):
    if path not in READ_NEXT: return ''
    head, groups = READ_NEXT[path]
    out = ''.join((f'<h3>{e(g)}</h3>' if g else '') + '<div class="chips rn">' + ''.join(f'<a class="chip" href="{u}"{" lang=hi" if u == "/hi/" else ""}>{e(t)}</a>' for u, t in L) + '</div>' for g, L in groups)
    return f'<section class="rnsec"><div class="wrap"><div class="panel">{f"<h2>{e(head)}</h2>" if head else ""}{out}</div></div></section>'


def more_box(path, title):
    kind = _more_kind(path)
    if not kind or path.startswith(('/hi/', '/ml/')):
        return ''
    t = title.replace(' | A2Z Prep', '')
    need = urllib.parse.quote(f'More {kind}: {t}'[:80])
    return (f'<section><div class="wrap"><div class="panel morebox"><p>Found a mistake or want more {e(kind)}? '
            f'<a href="/request/#from={urllib.parse.quote(path)}&amp;need={need}">Send a request</a> or <a href="{IG_URL}" target="_blank" rel="noopener">message @a2zprep.in</a>.</p></div></div></section>')


def share_box(path, title, body):
    """'Share with a friend' on every study, practice, mock and school page that has no share box of its own."""
    if 'data-share' in body or path.startswith(('/hi/', '/ml/')):
        return ''
    if not (_more_kind(path) or path.startswith(('/current-affairs/', '/daily-quiz/', '/exam-analysis/', '/previous-year-papers/')) or path.rstrip('/').count('/') == 1 and '/syllabus' in path):
        return ''
    t = title.replace(' | A2Z Prep', '')
    return (f'<section><div class="wrap"><div data-share="{e(t)} (free on A2Z Prep): {SITE}{path}" '
            f'data-lead="Found this useful? Share it with a friend who is preparing too."></div></div></section>')


def EXAM_OF_PATH(path):
    """The exam an inner page belongs to: /<exam>/<anything>/ or /previous-year-papers/<exam>/."""
    a = path.strip('/').split('/')
    if len(a) < 2 or 'visual-lessons' in a: return None
    s_ = a[1] if a[0] == 'previous-year-papers' else a[0]
    return next((k for k, v in SLUG.items() if v == s_), None)


ADS_JS = '<script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=ca-pub-5738682782440843" crossorigin="anonymous"></script>'
NO_ADS = ('/login/', '/my-prep/')   # plus every timed test under /mock-tests/ (not the list page): an ad there can cover an option mid-test


def page(path, title, desc, body, crumbs=None, jsonld=None, nav=None, h1_in_body=True, lang=None):
    url = SITE + path
    ads = not (path in NO_ADS or (path.startswith('/mock-tests/') and path != '/mock-tests/'))
    _pk = EXAM_OF_PATH(path)
    if _pk and '<nav class="prep' not in body:
        _pm = re.search(r'<p class="lead"[^>]*>.*?</p>(?:\s*<p class="updated">.*?</p>)?', body, re.S) or re.search(r'</h1>', body)
        if _pm:
            body = body[:_pm.end()] + prep_bar(_pk, path) + body[_pm.end():]
            if 'prep-s' in body: body = re.sub(r'<span class="plinks">.*?</span>', '', body, count=1, flags=re.S)
    body = body + read_next(path) + share_box(path, title, body) + more_box(path, title)
    if path not in ('/404.html', '/search/'):
        SEARCH_IDX[path] = (title.replace(' | A2Z Prep', ''), desc)
    title = fit_title(title)
    desc = meta_desc(desc)
    ld = list(jsonld or [])
    if crumbs:
        crumbs = crumb_names(crumbs)
        ld.append({'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': [
            {'@type': 'ListItem', 'position': i + 1, 'name': n, 'item': SITE + p} for i, (p, n) in enumerate(crumbs)]})
    ld_html = ''.join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>\n' for x in ld)
    nav = NAV_ALIAS.get(nav, nav)
    navh = nav_html(nav)
    crumbh = ''
    if crumbs:
        items = ''.join(f'<li><a href="{p}">{e(n)}</a></li>' if i < len(crumbs) - 1 else f'<li aria-current="page">{e(n)}</li>'
                        for i, (p, n) in enumerate(crumbs))
        crumbh = f'<nav class="crumbs wrap" aria-label="Breadcrumb"><ol>{items}</ol></nav>'
    foot_ex = ''.join(f'<li><a href="/{v[0]}/">{e(v[1])} exams</a></li>' for v in CAT.values()) + '<li><a href="/exams/">All govt exams</a></li>'
    html_ = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
{GTAG}
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{url}">
{hreflang(path)}<meta name="theme-color" content="#1d2a6b">
<link rel="icon" href="/favicon.png" type="image/png"><link rel="apple-touch-icon" href="/apple-touch-icon.png">
<meta property="og:site_name" content="A2Z Prep">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:type" content="website">
<meta property="og:locale" content="en_IN">
<meta property="og:image" content="{SITE}/assets/og/{og_key(path)}.jpg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<link rel="manifest" href="/manifest.webmanifest">
<link rel="stylesheet" href="/assets/site.css?v={ASSET_V}">{AUTHHEAD}
{ld_html}{ADS_JS if ads else ''}</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="site"><div class="wrap bar">
<a class="logo" href="/" aria-label="A2Z Prep home"><img src="/assets/logo-h120.jpg" alt="A2Z Prep" width="110" height="40"></a>
<nav class="main nav5" aria-label="Main">{navh}</nav>
<form class="hsearch" role="search" action="/search/" data-search><label class="vh" for="hs-q">Search A2Z Prep</label><input id="hs-q" name="q" type="search" placeholder="Search exams, syllabus, results…" autocomplete="off" role="combobox" aria-expanded="false" aria-controls="hs-list" aria-autocomplete="list"><ul class="sres" id="hs-list" role="listbox" hidden></ul></form>
{lang_switch(path)}{ACCT}</div></header>
{crumbh}
<main id="main">
{place_stbar(body, 'all' if path == '/mock-tests/' else '') if path in STBAR_PAGES else body}
</main>
{'' if path in ('/', '/request/') else f'<aside class="fbstrip"><div class="wrap"><p><b>Missing an exam, a topic or more questions?</b> <span class="muted">Tell us and we will add it.</span></p><a class="btn ghost" href="/request/#from={quote(path)}">Request it</a></div></aside>'}
<footer class="site"><div class="wrap cols">
<div><a class="logo" href="/"><img src="/assets/logo-h120.jpg" alt="A2Z Prep" width="110" height="40"></a>
<p style="margin-top:10px;font-weight:700">Free notes, practice and mock tests.</p>
<p class="muted small" style="margin-top:4px">Guides, syllabus and questions for {EXAM_LIST}. Each exam guide lists its sources.</p>
<p style="margin-top:12px">{IG_BTN}</p><p class="muted small" style="margin-top:4px">On Instagram: a quiz Reel every evening at 7 pm.</p></div>
<div><h2>Govt exams</h2><ul>{foot_ex}</ul></div>
<div><h2>Find your exam</h2><ul><li><a href="/eligibility-checker/">Career &amp; exam finder</a></li><li><a href="/my-prep/">My preparation</a></li><li><a href="/govt-jobs-after-10th/">Jobs after 10th</a></li><li><a href="/govt-jobs-after-12th/">Jobs after 12th</a></li><li><a href="/govt-jobs-after-graduation/">Jobs after graduation</a></li><li><a href="/admission-exams/">All admission exams</a></li><li><a href="/entrance-exams-after-12th/">Entrance exams after 12th</a></li><li><a href="/entrance-exams-after-graduation/">Exams after graduation</a></li></ul></div>
<div><h2>Prepare</h2><ul><li><a href="/latest-jobs/">Latest jobs and results</a></li><li><a href="/exam-news/">Latest exams: calendar, admit cards, answer keys, results</a></li><li><a href="/current-affairs/">Current affairs</a></li><li><a href="/cut-off/">Previous cut-offs</a></li><li><a href="/exam-analysis/">Exam analysis</a></li><li><a href="/hi/" lang="hi">हिंदी में परीक्षा गाइड</a></li><li><a href="/ml/" lang="ml">കേരള PSC മലയാളം</a></li><li><a href="/school/">Class 6–12: maths and science</a></li><li><a href="/kids/">Class 1–5: maths and science games</a></li><li><a href="/study-material/">Free study material</a></li><li><a href="/syllabus/">Syllabus and exam pattern</a></li><li><a href="/practice/">Practice questions</a></li><li><a href="/previous-year-papers/">Previous year papers</a></li><li><a href="/model-papers/">Model papers with answers</a></li><li><a href="/mock-tests/">Free mock tests</a></li><li><a href="/tools/">Free tools</a></li><li><a href="/request/">Request an exam</a></li><li><a href="/tools/photo-signature-resizer/">Photo and signature resizer</a></li><li><a href="/about/">About A2Z Prep</a></li></ul></div>
</div>
<div class="wrap" style="padding-bottom:24px"><p class="small" style="margin-bottom:8px"><a href="/privacy-policy/">Privacy policy</a> · <a href="/terms/">Terms and disclaimer</a> · <a href="/contact/">Contact</a> · <a href="/delete-account/">Delete account</a> · <a href="/about/">About</a></p><p class="small" style="margin-bottom:8px"><button type="button" class="resetbtn" data-reset title="Clears your saved progress on this device and reloads the latest version of the site">↻ Reset saved data and refresh</button></p><p class="muted small" style="margin-bottom:8px">© 2026 A2Z Prep. All questions, notes and guides are original. Please do not copy or republish them; share a link instead.</p><p class="muted small">A2Z Prep is an independent free resource, not affiliated with SSC, RRB, IBPS, SBI, UPSC, NTA, CBSE, any PSC or any government body. Exam details are summarised from official notifications and, where a page says so, from news reports, and can change; always confirm on the official website before applying. Practice questions are original, written to match previous-year patterns.</p></div>
</footer>
<script src="/assets/site.js?v={ASSET_V}" defer></script>
{AUTHJS}</body>
</html>
'''
    return hindi_chrome(html_) if (lang == 'hi' or path.startswith('/hi/')) else html_


def faq_block(faqs):
    items = ''.join(f'<details><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q, a in faqs)
    ld = {'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': [
        {'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in faqs]}
    return f'<div class="panel faq"><h2>Frequently asked questions</h2>{items}</div>', ld


_POW = re.compile(r'(?:(?<=\S)|^(?=\^[({]))(?<!\^)\^(?:\(((?:[^()]|\([^()]*\))*)\)|\{([^{}]*)\}|([−-]?(?:\d+|Δ?[A-Za-zα-ω∞])))')


def pow_html(h):
    """x^2, e^(−2t), ∫₀^{π/2} in page text -> raised powers. Code, scripts and tag attributes are left alone."""
    f = lambda m: m[1] if m[1] else _POW.sub(lambda q: f'<sup>{q[1] or q[2] or q[3]}</sup>', m[3])
    return re.sub(r'(<(script|style|pre|code|title|textarea|svg)\b.*?</\2>|<!--.*?-->|<[^>]+>)|([^<]+)', f, h, flags=re.S | re.I)


def write(path, content):
    if re.search(r'\S\^', content): content = pow_html(content)
    out = os.path.join(ROOT, path.strip('/'), 'index.html') if not path.endswith('.html') else os.path.join(ROOT, path.strip('/'))
    os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out, 'w', encoding='utf-8').write(content)
    if not path.endswith('.html'):
        PAGES.append(path)
        import hashlib
        PAGE_HASH[path] = hashlib.md5(re.sub(r'<script type="application/ld\+json">.*?</script>', '', content.replace('?v=' + ASSET_V, '').replace(UPDATED, '').replace(UPDATED_ISO, '').replace(TODAY_ISO, ''), flags=re.S).encode()).hexdigest()[:12]


PAGE_HASH = {}


PAGES = []
PLAN = {}

def same_key(s):
    return re.sub(r'\s+', ' ', re.sub(r'[“”"‘’\'`.,:;?!]+', ' ', str(s).replace(' - ', ' '))).strip().lower() or str(s)


def _once_per_exam(L):
    """An exam's practice page shows a question once."""
    seen, out = set(), []
    for q in L:
        k = None if q.get('set') or not q.get('o') else (q.get('x'), q.get('sec'), same_key(q['q']), tuple(sorted(same_key(o) for o in q['o'])))
        if k and k in seen:
            continue
        seen.add(k); out.append(q)
    return out


_nq = len(Q)
Q[:] = _once_per_exam(Q)
print('repeated questions left out of exam practice pages:', _nq - len(Q))

# ---------------------------------------------------------------- practice index structures
def qcount(code):
    return sum(code in q['ex'] for q in Q)


ACTIVE = [s for s in SUBJ if any(q['s'] == s for q in Q)]

# ---------------------------------------------------------------- topic-wise practice (tools/topics.py)
import topics as TP
_TP_RX = [(t, [(subs, re.compile(rx, re.I)) for subs, rx in t['tags']]) for t in TP.TOPICS]


def _topic_match(q):
    for t, rules in _TP_RX:
        for subs, rx in rules:
            if (subs is None or q['s'] in subs) and rx.fullmatch(q['t'].strip()):
                return t['slug']
    return None


_tp_q = OrderedDict((t['slug'], []) for t in TP.TOPICS)
_set_tp = {}
_tp_seen = {}  # a topic page shows each question once, even when several exam sets carry the same question (options may be in another order)
TOPIC_DUP = {}  # id of a dropped copy -> id of the question that is kept


for q in Q:
    if q.get('set') and q['set'] in _set_tp:
        sl = _set_tp[q['set']]  # a passage set stays together on the topic of its first question
    else:
        sl = _topic_match(q)
        if q.get('set'):
            _set_tp[q['set']] = sl
    if sl:
        _k = None if q.get('set') else (sl, same_key(q['q']), tuple(sorted(same_key(o) for o in q['o'])), same_key(q['o'][q['a']]) if isinstance(q['a'], int) and q['o'] else str(q['a']))
        if _k in _tp_seen:
            TOPIC_DUP[q['id']] = _tp_seen[_k]
            continue
        if _k:
            _tp_seen[_k] = q['id']
        _tp_q[sl].append(q)
TOPIC = OrderedDict((t['slug'], dict(t, qs=_tp_q[t['slug']], url=f"/practice/{SUBJ_SLUG[t['subj']]}/{t['slug']}/"))
                    for t in TP.TOPICS if len(_tp_q[t['slug']]) >= TP.MIN_QS)
TOPIC_OF_Q = {q['id']: sl for sl, t in TOPIC.items() for q in t['qs']}
TOPIC_OF_Q.update({d: TOPIC_OF_Q[k] for d, k in TOPIC_DUP.items() if k in TOPIC_OF_Q})


def topics_for_exam(k):
    """Topic pages that hold this exam's practice questions, most questions first."""
    c = Counter(TOPIC_OF_Q[q['id']] for q in Q if q.get('x') == k and q['id'] in TOPIC_OF_Q)
    return [(TOPIC[sl], n) for sl, n in c.most_common()]


def subj_url(s):
    return f'/practice/{SUBJ_SLUG[s]}/'


def prac_url(k):
    return f'/{SLUG[k]}/practice/'


def prac_sec(q):
    return q.get('sec') or SUBJ_NAME.get(q['s'], q['s'])


def render_questions(qs, start=1, meta=None):
    """Questions as HTML. Questions sharing a 'set' show their passage once."""
    out, i, n = [], 0, start
    while i < len(qs):
        q = qs[i]
        if q.get('set'):
            grp = [x for x in qs[i:] if x.get('set') == q['set']]
            # only consecutive members
            j = i
            grp = []
            while j < len(qs) and qs[j].get('set') == q['set']:
                grp.append(qs[j]); j += 1
            passage = q['q'].split('\n\n')[0] if '\n\n' in q['q'] else ''
            inner = ''.join(one_q(x, n + k, strip_passage=bool(passage), meta=meta and meta(x)) for k, x in enumerate(grp))
            out.append(f'<div class="setwrap"><div class="passage">{e(passage)}</div>{inner}</div>')
            n += len(grp); i = j
        else:
            out.append(one_q(q, n, meta=meta and meta(q))); n += 1; i += 1
    return ''.join(out)


_NOMIX_OPT = re.compile(r"\b(both|neither|either|all of|none of|only|all the|none|all three|all four|not given|can ?not be determined|data inadequate|insufficient)\b|\b(I|II|III|IV)\b|\b[A-E]\s*(and|&|,|or)\s*[A-E]\b|^\(?[A-Ea-e1-5]\)?$|\bno (error|improvement|substitution|correction|change|article)\b|\b(above|below)\b", re.I)
_NOMIX_EXP = re.compile(r"\boptions? \(?[A-E]\b|\([A-E]\)|\b[A-E]\)|\b[A-E] is (correct|wrong|incorrect|right)\b|\bstatements? [A-E]\b", re.I)


def mixable(opts, expl):
    """True when the options can be shown in any order without changing the question."""
    if len(opts) < 3 or any(_NOMIX_OPT.search(o) for o in opts) or _NOMIX_EXP.search(expl or ''):
        return False
    if all(re.fullmatch(r"[\s\d₹.,:/%×−\-+()√²³π°]+[a-zA-Z²³ ]{0,8}\.?", o) for o in opts):
        return False  # numeric answers stay in ascending/original order
    return True


def one_q(q, n, strip_passage=False, meta=None):
    text = q['q'].split('\n\n')[-1] if strip_passage else q['q']
    text = _mhtml(text)
    qp = 'div' if '<table' in text or 'mk-bars' in text else 'p'
    letters = 'ABCDE'
    opts = ''.join(f'<li><button class="opt" type="button"><span class="k">{letters[i]}</span>{_mhtml(o)}</button></li>'
                   for i, o in enumerate(q['o']))
    lv = {'E': 'Easy', 'M': 'Moderate', 'H': 'Hard'}[q['l']]
    sc = f'<div class="blk"><h4>Shortcut / remember</h4><p>{_mhtml(q["sc"])}</p></div>' if q.get('sc') else ''
    tr = f'<div class="blk t"><h4>Common trap</h4><p>{_mhtml(q["tr"])}</p></div>' if q.get('tr') else ''
    mx = ' data-mix="1"' if mixable(q['o'], q['m']) else ''
    return f'''<article class="q" id="{e(q['id'].lower())}" data-a="{q['a']}"{mx}>
<div class="qmeta"><span class="tag">{e(meta or q['t'])}</span><span class="lv">{lv}</span></div>
<{qp} class="qtext"><span class="qno">Q{n}.</span>{text}</{qp}>
<ol class="opts">{opts}</ol>
<details class="sol"><summary>Show answer and solution</summary>
<p class="ans">Answer: {letters[q['a']]}. {_mhtml(q['o'][q['a']])}</p>
<div class="blk s"><h4>Solution</h4><p>{_mhtml(q['m'])}</p></div>{sc}{tr}</details>
</article>'''


TIMED = ('<div class="timed" id="timed"><div><b>Timed mode</b><span class="small muted">Answer against the clock. Solutions stay hidden until you finish, like the real exam.</span></div>'
         '<div class="timed-c"><label class="vh" for="tm-n">Number of questions</label><select id="tm-n"><option value="10">10 questions · 8 min</option><option value="20" selected>20 questions · 15 min</option><option value="30">30 questions · 23 min</option></select>'
         '<button class="btn" id="tm-go" type="button">Start timed test</button></div></div>')

SCORE = ('<div class="score" id="score" aria-live="polite"><span>Attempted <b id="sc-att">0</b></span>'
         '<span>Correct <b id="sc-cor">0</b></span><span>Accuracy <b id="sc-acc">–</b></span>'
         '<button class="btn ghost" id="sc-reset" type="button" style="padding:2px 10px">Reset</button></div>')

# ---------------------------------------------------------------- exam card
# Posts that share an exam code but have no mock of their own yet: no mock link beside their dates.
# IBPS RRB's mocks are Office Assistant mains and prelims-pattern sets; Officer Scale I/II/III have none.
NO_MOCK_FOR = {'IBPSRRB': re.compile(r'Officer|Scale I', re.I)}


# A line under an exam's group on /mock-tests/ saying which post each test fits (HTML, written here, not from data).
def _caf(t):  # 'May 2026' -> the question file of that month's current affairs test
    m, y = t.split()
    return f"ca_{y}_{'January February March April May June July August September October November December'.split().index(m) + 1:02d}.txt"
MOCK_NOTE = {'KLSI': 'Which test to take now: the prelims of this round is over. For the main exam on 23 January 2027, take the Mains tests. Question Bank Sets 1 to 3 follow the prelims pattern and are only for extra practice.', 'IBPSRRB': 'Which test fits which post: Full Mock Test 1 is set to the Office Assistant mains pattern. Question Bank Sets 1 to 3 follow the prelims pattern. '
                        'There is no Officer Scale I mains mock yet, so for that exam use the <a href="/ibps-rrb/syllabus/">syllabus and practice questions</a>.'}


def mock_for(k, ev=''):
    """The exam's mock link, or None when the event belongs to a post with no mock yet (NO_MOCK_FOR)."""
    if k not in MOCK_OF or (ev and k in NO_MOCK_FOR and NO_MOCK_FOR[k].search(ev)): return None
    return MOCK_OF[k]


def prep_links(k, cls='plinks', ev=''):
    """Mock test and study material links for an exam, shown wherever the exam is listed (only those that exist).
    With ev (an upcoming event), the mock link is left out when that post has no mock."""
    m = mock_for(k, ev)
    a = (f'<a href="{m}">📝 Free mock test</a>' if m else '') + (f'<a href="{BOOKS[k]}">📖 Study material</a>' if k in BOOKS else '')
    return f'<span class="{cls}">{a}</span>' if a else ''


def exam_card(k):
    g = G[k]
    badge = 'badge' if g['q'] == 'grad' else 'badge t12'
    vac = g['vac'].split(' (')[0]
    return f'''<article class="card"><div class="top"><h3><a href="/{SLUG[k]}/">{SHORT[k]}</a></h3><span class="{badge}">{ex_qual(k)}</span></div>
<p>{e(first_sentence(g['about']))}</p>
<dl class="kv"><div><dt>Age</dt><dd>{agestr(g)}</dd></div><div><dt>Starting pay</dt><dd>{pay_range(k).split('–')[0] + ('+' if pay_nums(pay_range(k)) else '')}</dd></div><div><dt>Vacancies</dt><dd>{e(vac)}</dd></div></dl>
<div class="links"><a class="pri" href="/{SLUG[k]}/">Exam guide</a><a href="/{SLUG[k]}/syllabus/">Syllabus &amp; practice</a>{''.join(re.findall(r'<a [^>]*>.*?</a>', prep_links(k)))}</div></article>'''


# ---------------------------------------------------------------- UPCOMING
ST_LABEL = {'official': ('Official date', 'up-o'), 'tentative': ('Announced, tentative', 'up-t'), 'expected': ('Expected (past pattern)', 'up-e')}


def cal_link(u, cls='remind'):
    """Google Calendar 'add event' link for an upcoming date (all-day, end exclusive). For applications the reminder is the last date."""
    from urllib.parse import quote
    app = up_kind(u['event']) == 'app'
    d0 = _dt.date.fromisoformat(u.get('end') or u['d']) if app else _dt.date.fromisoformat(u['d'])
    d1 = d0 + _dt.timedelta(days=1) if app else _dt.date.fromisoformat(u.get('end') or u['d']) + _dt.timedelta(days=1)
    title = ('Last date: ' if app and u.get('end') else '') + u['event']
    det = f"{u['when']}. Confirm on the official website. Free notes and mock tests: https://www.a2zprep.in/{SLUG[u['code']]}/"
    url = f"https://calendar.google.com/calendar/render?action=TEMPLATE&text={quote(title)}&dates={d0:%Y%m%d}/{d1:%Y%m%d}&details={quote(det)}"
    return f'<a class="{cls}" href="{e(url)}" target="_blank" rel="noopener" title="Add to Google Calendar">🔔 Remind me</a>'


def up_row(u, show_exam=True, links=False):
    lab, cls = ST_LABEL[u['st']]
    ex = f'<a href="/{SLUG[u["code"]]}/">{SHORT[u["code"]]}</a> · ' if show_exam else ''
    return (f'<li class="uprow"{fattr(u["code"], u)}><div class="upwhen num">{e(u["when"])}</div><div class="upwhat">{ex}{e(u["event"])}'
            f'<span class="upst {cls}">{lab}</span> <a class="upsrc" href="{e(u["src"][1])}" rel="nofollow noopener" target="_blank">source</a> {cal_link(u) if (u.get("end") or u["d"]) >= TODAY_ISO else ""}'
            f'{uplinks(u["code"], u["event"]) if links else prep_links(u["code"], ev=u["event"])}</div></li>')


def uplinks(k, ev=''):
    mk = mock_for(k, ev)
    act = [x for x in EXSUBJ[k] if x in ACTIVE]
    return (f'<div class="uplinks"><a href="/{SLUG[k]}/">Exam guide</a><a href="/{SLUG[k]}/syllabus/">Syllabus &amp; pattern</a>'
            + (f'<a href="/{SLUG[k]}/{UPD_SLUG}/">Admit card &amp; result</a>' if k in UPD else '') + (f'<a href="{prac_url(k)}">Practice questions</a>' if qcount(k) else '') + (f'<a href="{mk}">Free mock test</a>' if mk else '') + (f'<a href="{BOOKS[k]}"{dl(k)}>Free study material</a>' if k in BOOKS else '') + ('<a href="/eligibility-checker/">Am I eligible?</a>' if k not in ENT else f'<a href="{HUB[ENT[k]["level"]]}">{HUB_NAME[ENT[k]["level"]]}</a>') + '</div>')


UPSEC = [('ssc', 'SSC'), ('rail', 'Railways'), ('bank', 'Banking'), ('civil', 'Civil services'), ('teach', 'Teaching'),
         ('def', 'Defence'), ('state', 'State govt'), ('ug', 'Entrance after 12th'), ('pg', 'After graduation')]
_SECK = {'SSC': 'ssc', 'Railways': 'rail', 'Banking': 'bank', 'Civil': 'civil', 'Teaching': 'teach', 'Defence': 'def', 'State': 'state'}


def up_sec(k):
    return ('ug' if ENT[k]['level'] in ('12', 'sch') else 'pg') if k in ENT else _SECK.get(BODY[k], 'state')


def up_kind(ev):
    t = ev.lower()
    if 'result' in t or 'admit' in t: return 'res'
    if any(w in t for w in ('application', 'notification', 'registration', 'apply')): return 'app'
    return 'exam'


def fattr(k, u=None):
    a = f' data-sec="{up_sec(k)}" data-mock="{1 if k in MOCK_OF else 0}"'
    if u: a += f' data-kind="{up_kind(u["event"])}" data-d="{u["d"]}"'
    return a


def up_filters():
    def grp(name, key, opts):
        return (f'<div class="ufg" role="group" aria-label="{name}"><span class="ufl">{name}</span>'
                + ''.join(f'<button type="button" class="chip" data-f="{key}" data-v="{v}" aria-pressed="{"true" if not v else "false"}">{e(l)}</button>' for v, l in opts) + '</div>')
    return ('<div class="panel upf" id="upf"><h2 style="font-size:1.1rem">Filter exams</h2>'
            + grp('Sector', 'sec', [('', 'All')] + UPSEC)
            + grp('What', 'kind', [('', 'All'), ('exam', 'Exam dates'), ('app', 'Applications and notifications')])
            + grp('When', 'win', [('', 'Any time'), ('30', 'Next 30 days'), ('90', 'Next 3 months')])
            + '<label class="ufm"><input type="checkbox" id="uf-mock"> Only exams with a free mock test</label>'
            + '<p class="small muted" id="uf-sum" aria-live="polite"></p></div>')


import other_exams as OX   # big exams of the next six months without a guide yet (tools/other_exams.py)


def cal_parts():
    """The month-by-month exam calendar (filters, months, dates awaited), shared by /upcoming-exams/ and the top of /exam-news/."""
    import datetime
    months = OrderedDict()
    for u in sorted(UPC, key=lambda u: u['d']):
        m = datetime.date.fromisoformat(u['d']).strftime('%B %Y')
        months.setdefault(m, []).append(u)
    mk = list(months)
    RANGE = f"{mk[0].split()[0]} {mk[0].split()[1]} to {mk[-1].split()[0]} {mk[-1].split()[1]}" if mk else 'Next Few Months'
    blocks = ''.join(f'<div class="panel"><h2>{m}</h2><ul class="uplist">{"".join(up_row(u, links=True) for u in us)}</ul></div>' for m, us in months.items())
    aw = ''.join(f'<li class="uprow aw"{fattr(a["code"])} data-kind="app"><div class="upwhat"><a href="/{SLUG[a["code"]]}/">{SHORT[a["code"]]}</a> · {e(a["note"])} <a class="upsrc" href="{e(a["src"][1])}" rel="nofollow noopener" target="_blank">source</a>{uplinks(a["code"])}</div></li>' for a in AWAIT)
    legend = '<p class="small" style="margin-top:8px"><span class="upst up-o">Official date</span> announced by the exam body · <span class="upst up-t">Announced, tentative</span> may still change · <span class="upst up-e">Expected (past pattern)</span> our estimate until the notice is out</p>'
    cal = (f'{up_filters()}\n<div id="upf-none" class="panel" hidden><p>No dates match these filters. <button type="button" class="stclr" id="uf-reset">Clear filters</button></p></div>\n'
           f'{blocks}\n<div class="panel"><h2>Dates awaited</h2><ul class="uplist">{aw}</ul></div>')
    return mk, RANGE, legend, cal


CAL_FAQ = ('How reliable are the calendar dates?', 'Dates marked "Official date" come from the exam body\'s calendar or notice. "Announced, tentative" dates were published but may still move. "Expected" dates are our estimate from previous years and are replaced once the notice is out.')


def build_upcoming():
    mk, RANGE, legend, cal = cal_parts()
    faqs = [('Which government exams are coming up in the next few months?', '; '.join(f'{SHORT[u["code"]]}: {u["event"]} ({u["when"]})' for u in sorted(UPC, key=lambda u: u['d'])[:8]) + '.'),
            CAL_FAQ]
    faq_html, faq_ld = faq_block(faqs)
    body = f'''<section><div class="wrap stack">
<div><p class="eyebrow">Exam calendar</p><h1>Upcoming Government and Entrance Exams: {RANGE}</h1>
<p class="lead">Exam dates, application deadlines and expected notifications for the next six months, for every exam on A2Z Prep, including NEET, JEE, CUET and CLAT. Each entry links to its source and to our free guide.</p>
<p class="updated">Exam dates last checked {_dnice(_fresh())}</p>
<p class="small" style="margin-top:8px">This calendar also opens the <a href="/exam-news/">Latest exams</a> page, followed by admit card, answer key and result updates for each exam.</p>
{legend}</div>
{cal}
{OX.panel(globals(), 'Other big exams, January to June 2027', 'We have no full guide for these yet. Here are the dates, the official site and the free notes on this site that cover the same topics.')}
{faq_html}
<p class="muted small">Exam bodies often revise dates. Always confirm on the official website before you plan travel or leave.</p>
</div></section>'''
    write('/upcoming-exams/', page('/upcoming-exams/', f'Upcoming Govt & Entrance Exams {mk[0][:3]} {mk[0][-4:]} – {mk[-1][:3]} {mk[-1][-4:]} | A2Z Prep',
                                   f'Exam dates and last dates to apply, {RANGE}: SSC, railway, bank, UPSC and state PSC exams, JEE Main, NEET, CUET, MHT CET, KCET and more, each with its source.',
                                   body, crumbs=[('/', 'Home'), ('/upcoming-exams/', 'Upcoming exam prep')], jsonld=[faq_ld], nav='/upcoming-exams/'))


# ---------------------------------------------------------------- EXAM UPDATES (admit card, answer key, result)
UPD_SLUG = 'admit-card-answer-key-result'
ST_UPD = {'done': ('Done', 'up-o'), 'live': ('Happening now', 'up-t'), 'next': ('Coming up', 'up-e'), 'wait': ('Awaited', 'up-e')}


HELP = '/admit-card-answer-key-result-help/'


def score_rows(k):
    """The exam's own marking, stage by stage, so a candidate can turn the answer key into a score."""
    out = ''
    for st in S[k]['stages']:
        rows = [r for r in st.get('rows', []) if len(r) > 2 and r[1] and r[2]]
        neg = st.get('neg')
        if not rows and not neg: continue
        out += f'<h3 style="margin-top:12px">{e(st["name"])}</h3>'
        if rows: out += ('<div class="tscroll"><table><thead><tr><th>Section</th><th class="r">Questions</th><th class="r">Marks</th></tr></thead><tbody>'
                         + ''.join(f'<tr><td>{e(str(r[0]))}</td><td class="r num">{e(str(r[1]))}</td><td class="r num">{e(str(r[2]))}</td></tr>' for r in rows) + '</tbody></table></div>')
        if neg: out += f'<p class="small" style="margin-top:4px"><b>Marking:</b> {e(str(neg))}</p>'
    return out or f'<p style="margin-top:8px">Match your responses with the key, then apply the marking given on the <a href="/{SLUG[k]}/syllabus/">syllabus and pattern page</a>.</p>'


def next_steps(k):
    if k in ENT:
        it = ENT[k].get('admit') or []
        li = ''.join(f'<li><b>{e(a)}:</b> {e(b)}</li>' for a, b in it)
        return f'<p style="margin-top:8px">Where the score is used:</p><ul class="clean" style="margin-top:6px">{li}</ul>' if li else ''
    li = ''.join(f'<li>{e(x)}</li>' for x in G[k].get('select', []))
    return f'<p style="margin-top:8px">Selection for {SHORT[k]} goes in this order:</p><ol class="clean" style="margin-top:6px">{li}</ol>' if li else ''


def build_help():
    P = lambda i, h, li, x='': f'<div class="panel" id="{i}"><h2>{h}</h2><ol class="clean" style="margin-top:8px">{"".join(f"<li>{y}</li>" for y in li)}</ol>{x}</div>'
    faqs = [('Do I have to pay for an admit card, answer key or result?', 'No. Exam bodies give them free on their own websites. An objection to an answer usually has a fee for each question, paid only on the official website.'),
            ('My admit card has a mistake. What should I do?', 'Contact the exam body through the helpline or email printed on its website or on the admit card, before the exam day, and carry the ID that matches your application form.'),
            ('Why is my roll number missing from the result PDF?', 'A result PDF normally lists only the candidates who qualified for the next stage. Your own marks come later in the scorecard, after you log in.')]
    fh, fl = faq_block(faqs)
    body = f'''<section><div class="wrap stack"><div><p class="eyebrow">Exam help</p><h1>How to Download an Admit Card, Check an Answer Key and Find Your Result</h1>
<p class="lead">The steps are nearly the same for every government and entrance exam. For dates, open your exam's status page from the <a href="{NEWS_HUB}">latest exams</a> list.</p></div>
{P('admit-card', 'How to download the admit card', ["Open the exam body's official website. Type the address yourself; do not use a link from a message.", 'Find the admit card, hall ticket or call letter link for your exam and year.', 'Log in with your registration number and your password or date of birth.', 'Download and print it. Check your name, photo, exam centre, date, shift and reporting time.', 'Carry the printed admit card and the original photo ID named in it. Read its list of things that are not allowed.'], '<p class="small muted" style="margin-top:8px">Forgot the registration number? Look for the email or SMS you got when you applied, or use the "forgot registration number" link on the login page.</p>')}
{P('answer-key', 'How to check the answer key and raise an objection', ['Open the answer key link on the official website and log in while the window is open.', 'Compare your response sheet with the official answers. Count the right and wrong ones.', 'Work out your score with the marking of your exam. For example, with 2 marks for a right answer and 0.50 cut for a wrong one, 60 right and 20 wrong gives 120 − 10 = 110.', 'If an official answer looks wrong, raise an objection before the last date, with proof such as a page of a standard textbook. There is usually a fee for each question.', 'The final answer key, after the objections are checked, is the one used for the result.'], '<p class="small" style="margin-top:8px"><a href="/tools/score-calculator/">Work it out with the free score calculator →</a></p>')}
{P('result', 'How to find your result', ['Open the result section of the official website.', 'A result often comes first as a PDF list of roll numbers. Search it: Ctrl+F on a computer, "Find in page" on a phone.', 'Check the cut-off for your category, given with the result or soon after.', 'Download your scorecard when it is released and keep a copy; the login may close after some weeks.', 'If you have qualified, note the dates of the next stage and keep your original documents ready.'])}
{fh}</div></section>'''
    write(HELP, page(HELP, 'How to Download Admit Card, Check Answer Key and Result | A2Z Prep',
                     'Steps to download an exam admit card, check the answer key, work out your score, raise an objection and find your roll number in the result.', body,
                     crumbs=[('/', 'Home'), (NEWS_HUB, 'Latest exams'), (HELP, 'Admit card and result help')], jsonld=[fl], nav=NEWS_HUB))


def build_updates():
    for k, u in UPD.items():
        slug = SLUG[k]
        rows = ''.join(f'<li class="uprow"><div class="upwhen">{e(a)}</div><div class="upwhat">{e(b)} <span class="upst {ST_UPD[c][1]}">{ST_UPD[c][0]}</span></div></li>' for a, b, c in u['stages'])
        cut = ''
        if u.get('cutoff'):
            c = u['cutoff']
            cut = (f'<div class="panel" id="cut-off"><h2>{e(c["title"])}</h2><div class="tscroll"><table><thead><tr><th>Category</th><th class="r">Cut-off</th></tr></thead><tbody>'
                   + ''.join(f'<tr><td>{e(a)}</td><td class="r num">{e(b)}</td></tr>' for a, b in c['rows'])
                   + f'</tbody></table></div><p class="muted small" style="margin-top:6px">{e(c["note"])} Source: <a href="{e(c["src"][1])}" rel="nofollow noopener" target="_blank">{e(c["src"][0])}</a></p></div>')
        srcs = ''.join(f'<li><a href="{e(b)}" rel="nofollow noopener" target="_blank">{e(a)}</a></li>' for a, b in u['src'])
        off = e(u["official"][1].replace("https://", "").rstrip('/'))
        book = f'<a class="btn ghost" href="{BOOKS[k]}"{dl(k)}>Free study material</a>' if k in BOOKS else ''
        faqs = [(f'When will the {SHORT[k]} admit card be released?', next((b for a, b, c in u['stages'] if 'dmit' in a or 'call letter' in a.lower() or ('all ticket' in a and 'admit' in u)), NEWS[k]['stages']['admit-card'][1] if k in NEWS else 'Not announced yet.')),
                (f'Where do I download the {SHORT[k]} admit card and answer key?', f'Only from the official website, {u["official"][1].replace("https://", "")}. Log in with your registration number and password or date of birth. Never pay any site for an admit card.'),
                (f'When will the {SHORT[k]} result come?', next((b for a, b, c in u['stages'] if 'esult' in a), 'Not announced yet.'))]
        if u.get('admit'): faqs[1] = (faqs[1][0], f'Only from the official websites. {u["admit"]["steps"][0]} Never pay any site for a hall ticket.')
        faq_html, faq_ld = faq_block(faqs)
        fs = FOC.live(FOC.STATUS.get(k), TODAY_ISO)
        body = f'''<section><div class="wrap stack"><div><p class="eyebrow">Exam updates</p><h1>{e(fs["h1"]) if fs else f'{SHORT[k]} Admit Card {u.get("yr", "2026")}, Answer Key, Result and Cut-off'}</h1>
<p class="lead">{e(u["intro"])}</p><p class="updated">Last updated {e(u["updated"])}</p>
<div class="btns" style="margin-top:12px"><a class="btn" href="{e(u["official"][1])}" rel="nofollow noopener" target="_blank">Go to {e(u["official"][0])}</a>{book}</div></div>
<div class="panel"><h2>Status: every stage at a glance</h2><ul class="uplist">{rows}</ul></div>
{notices_panel(k)}
{cut}
{FOC.admit_panel(k, u, globals()) or f'<div class="panel" id="admit-card"><h2>{SHORT[k]} admit card</h2><p style="margin-top:8px">It comes only from {off}: log in with your registration number and password or date of birth, then check the photo, centre and reporting time. <a href="{HELP}#admit-card">Steps with what to carry</a></p></div>'}
<div class="panel" id="answer-key"><h2>{SHORT[k]} answer key: work out your score</h2>{score_rows(k)}<p class="small" style="margin-top:8px"><a href="/tools/score-calculator/">Free score calculator</a> · <a href="{HELP}#answer-key">How to raise an objection</a></p></div>
<div class="panel" id="result"><h2>{SHORT[k]} result and what comes next</h2>{next_steps(k)}<p class="small" style="margin-top:8px"><a href="{HELP}#result">How to find your roll number in the result</a> · <a href="/cut-off/">Previous cut-offs</a></p></div>
<div class="panel"><h2>Prepare for {SHORT[k]}</h2><div class="btns" style="margin-top:8px"><a class="btn ghost" href="/{slug}/">Exam guide</a><a class="btn ghost" href="/{slug}/syllabus/">Syllabus and pattern</a><a class="btn ghost" href="/upcoming-exams/">All upcoming exams</a></div></div>
{faq_html}
<div class="panel"><h2>Sources</h2><ul class="clean" style="margin-top:8px">{srcs}</ul><p class="muted small" style="margin-top:6px">Dates can change. Always confirm on the official website. This page is updated as notices come out.</p></div>
</div></section>'''
        if LEAN.on(k):
            i, j = body.index('<div class="panel" id="admit-card">'), body.rindex('<div class="panel"><h2>Sources</h2>')
            body = body[:i] + LEAN.status_tail(k, globals(), off, FOC.admit_panel(k, u, globals()), None) + '\n' + body[j:]
        write(f'/{slug}/{UPD_SLUG}/', page(f'/{slug}/{UPD_SLUG}/', fs['title'] + ' | A2Z Prep' if fs else f'{SHORT[k]} Admit Card {u.get("yr", "2026")}, Answer Key, Result & Cut Off | A2Z Prep',
                                          f'{SHORT[k]} {u.get("yr", "2026")} admit card date, exam dates, answer key, result and previous cut-off, with official download links. Updated {u["updated"]}.',
                                          body, crumbs=[('/', 'Home'), (f'/{slug}/', SHORT[k]), (f'/{slug}/{UPD_SLUG}/', 'Admit card and result')], jsonld=[] if LEAN.on(k) else [faq_ld], nav='/upcoming-exams/'))

# ---------------------------------------------------------------- EXAM NEWS (one page per exam stage, official sources only)
import exam_news as XN
NEWS = {k: v for k, v in XN.NEWS.items() if k in SLUG}
NEWS_HUB = '/exam-news/'
NEWS_ST = {'out': ('Released', 'up-o'), 'soon': ('Date announced', 'up-t'), 'none': ('Not announced yet', 'up-e'), 'ref': ('In the result notice', 'up-o')}
NEWS_LABEL = dict(XN.STAGES)
NEWS_CYC = {('GD', 'notification'): '2027', ('MTS', 'notification'): '2026', ('UPSC', 'result'): '2026', ('UPSC', 'cut-off'): '2026'}


def news_date(iso):
    y, m, dd = iso.split('-')
    return f'{int(dd)} {_dt.date(int(y), int(m), 1).strftime("%B")} {y}'


def news_old(k, st):
    return f'/{SLUG[k]}/{st}/'


def news_url(k, st):
    """Dec 2026: the five stage pages of an exam were merged into its one status page (they repeated it and went out of date)."""
    return f'/{SLUG[k]}/{UPD_SLUG}/#' + ({'notification': 'notices', 'cut-off': 'cut-off' if UPD[k].get('cutoff') else 'result'}.get(st, st))


def notices_panel(k):
    """Every dated notice of the exam, newest first, each linked to the exam body's page."""
    if k not in NEWS: return ''
    seen, out = set(), []
    for s, lab in XN.STAGES:
        for ev in NEWS[k]['stages'][s][2]:
            if (ev[0], ev[1]) not in seen: seen.add((ev[0], ev[1])); out.append(ev)
    if not out: return ''
    return (f'<div class="panel" id="notices"><h2>Official notices and dates for {SHORT[k]}</h2><ul class="uplist">{"".join(reversed(re.findall(r"<li class=.uprow.*?</li>", news_ev_rows(out), re.S)))}</ul></div>')


def news_cyc(k, st):
    return NEWS_CYC.get((k, st), NEWS[k]['cycle'])


def news_links(k, cur=None):
    return '<div class="uplinks">' + ''.join(
        (f'<a href="{news_url(k, s)}" aria-current="page">' if s == cur else f'<a href="{news_url(k, s)}">') + f'{SHORT[k]} {e(lab.lower() if s != "cut-off" else "cut-off")}</a>'
        for s, lab in XN.STAGES) + '</div>'


def news_ev_rows(evs):
    return ''.join(f'<li class="uprow"><div class="upwhen">{news_date(d)}' + (' <span class="upst up-t">Coming up</span>' if d >= TODAY_ISO else '')
                   + f'</div><div class="upwhat">{e(t)} <span class="muted small">Source: <a href="{e(u)}" rel="nofollow noopener" target="_blank">{e(sn)}</a></span></div></li>'
                   for d, t, sn, u in sorted(evs))


NEWS_HOW_X = {
    'notification': lambda k, n: [f'Read the official notice on {n["portal"][1].split("/")[2]} for eligibility, age limit, fee, vacancies and the exam pattern.',
                                  'Apply only on the official website named in the notice, before the last date and time.',
                                  'Keep your registration number and password safe; you need them for the admit card, answer key and result.'],
    'cut-off': lambda k, n: ['The cut-off is the lowest mark at which candidates of a category qualify for the next stage.',
                             'It is set after the exam, from the number of vacancies, the number of candidates and the difficulty of the paper.',
                             f'Previous cut-offs, where available, are on the <a href="/{SLUG[k]}/{UPD_SLUG}/">{SHORT[k]} admit card and result page</a> and the <a href="/cut-off/">cut-off hub</a>.'],
}
NEWS_FAQ3 = {
    'notification': ('What does the {x} notification contain?', 'Eligibility, age limit, fee, number of vacancies, the exam pattern, the syllabus and the important dates. Read the official notice itself before you apply.'),
    'admit-card': ('What should I carry with the {x} admit card?', 'A printed copy of the admit card and an original photo ID (the one named in the admit card). Read the instructions printed on it for items that are not allowed.'),
    'answer-key': ('Can I challenge the {x} answer key?', 'Where the exam body opens a challenge window, you can challenge an answer within the dates in its notice, usually with a fee per question. Challenges outside that window are not accepted.'),
    'result': ('How will I know if I qualified in {x}?', 'The exam body publishes the result on its official website, either as a PDF list of roll numbers or as a login score card. Nobody else can give you an official result.'),
    'cut-off': ('What is a cut-off in {x}?', 'The cut-off is the lowest mark at which a category qualifies for the next stage. It is fixed after the exam and published with the result or soon after.'),
}


def news_chk_line():
    """'20 December 2026' or '20 December 2026 (SSC CGL, CHSL ...: 15 December 2026)' when some exams could not be re-checked."""
    top = max(XN.checked(k) for k in NEWS)
    old = {}
    for k in NEWS:
        if XN.checked(k) != top: old.setdefault(XN.checked(k), []).append(SHORT[k])
    return news_date(top) + ''.join(f' ({", ".join(v)}: {news_date(d)})' for d, v in sorted(old.items()))


def build_news():
    feed = []
    for k, n in NEWS.items():
        slug = SLUG[k]
        srcs = {}
        for s, _ in XN.STAGES:
            for d, t, sn, u in n['stages'][s][2]:
                srcs.setdefault(u, sn)
                feed.append((d, k, s, t, sn, u))
        for s, lab in XN.STAGES:   # old stage pages forward to the exam's status page
            to = news_url(k, s)
            write(news_old(k, s), f'<!doctype html><html lang="en"><head><meta charset="utf-8"><title>{SHORT[k]} {lab}</title><link rel="canonical" href="{SITE}{to.split("#")[0]}"><meta http-equiv="refresh" content="0;url={to}"></head><body><p>Moved: <a href="{to}">{SHORT[k]} {lab}</a></p></body></html>')
    # hub
    ahead = sorted([f for f in feed if f[0] >= max(TODAY_ISO, UPC_FROM.isoformat())])
    past = sorted([f for f in feed if f[0] < TODAY_ISO], reverse=True)[:40]
    row = lambda f: (f'<li class="uprow"><div class="upwhen">{news_date(f[0])}</div><div class="upwhat"><a href="{news_url(f[1], f[2])}"><b>{SHORT[f[1]]}</b></a>: {e(f[3])} '
                     f'<span class="muted small">Source: <a href="{e(f[5])}" rel="nofollow noopener" target="_blank">{e(f[4])}</a></span></div></li>')
    def _cell(k, last):
        st = [x for x in UPD[k]['stages'] if (x[2] in ('done', 'live')) == last]
        if not st: return '—'
        x = st[-1] if last else st[0]
        return f'<b>{e(x[0])}:</b> {e(x[1])}'
    grid = ''.join(f'<tr><td><a href="/{SLUG[k]}/{UPD_SLUG}/"><b>{SHORT[k]}</b></a></td><td>{_cell(k, True)}</td><td>{_cell(k, False)}</td></tr>' for k in NEWS)
    faqs = [('Where does A2Z Prep get exam news from?', 'Only from the exam bodies themselves: SSC, UPSC, NTA, CBSE, the Consortium of NLUs and the IIT that runs GATE. Each item links to the official notice it came from.'),
            ('What does "Not announced yet" mean?', 'The official website did not show that stage when we last checked. The date of the last update is on each exam\'s status page.'),
            ('Why is my exam not listed?', 'The exam calendar at the top of this page covers every exam on A2Z Prep. The stage-by-stage updates below it cover exams whose official website and notices we can read, and more are being added.'),
            CAL_FAQ]
    faq_html, faq_ld = faq_block(faqs)
    mk, RANGE, legend, cal = cal_parts()
    body = f'''<section><div class="wrap stack"><div><p class="eyebrow">Latest exams</p><h1>Latest Exams: Calendar, Dates, Admit Cards, Answer Keys and Results</h1>
<p class="lead">Start with the exam calendar for {RANGE}, then open any exam's status page for its admit card, answer key, result and cut-off. Notices link to the exam body's own website.</p>
<p class="updated">Calendar updated {_dnice(_fresh())} · notices checked against official websites on {news_chk_line()}</p>
<div class="btns" style="margin-top:12px"><a class="btn ghost" href="#calendar">Exam calendar</a><a class="btn ghost" href="#stages">Admit cards, answer keys, results</a><a class="btn ghost" href="/latest-jobs/">Latest jobs</a><a class="btn ghost" href="/cut-off/">Previous cut-offs</a></div></div>
<div id="calendar" class="stack"><div><h2>Exam calendar: {RANGE}</h2>{legend}</div>
{cal}</div>
<div class="panel" id="stages"><h2>Official dates coming up</h2><ul class="uplist">{''.join(row(f) for f in ahead) or '<li class="uprow aw">No announced dates ahead.</li>'}</ul></div>
<div class="panel"><h2>Where each exam stands now</h2><div class="tscroll"><table><thead><tr><th>Exam</th><th>Latest</th><th>Next</th></tr></thead><tbody>{grid}</tbody></table></div></div>
<div class="panel"><h2>Latest official notices</h2><ul class="uplist">{''.join(row(f) for f in past)}</ul></div>
{faq_html}
</div></section>'''
    write(NEWS_HUB, page(NEWS_HUB, 'Latest Exams: Calendar, Admit Card, Answer Key, Result | A2Z Prep',
                         f'Official exam news for {len(NEWS)} exams: notification, admit card, answer key, result and cut-off status for SSC CGL, CHSL, GD, UPSC, NDA, CDS, JEE Main, NEET, UGC NET, CTET, CLAT and GATE, checked on official websites.',
                         body, crumbs=[('/', 'Home'), (NEWS_HUB, 'Latest exams')], jsonld=[faq_ld], nav=NEWS_HUB))


# ---------------------------------------------------------------- HOME
def exam_row(k):
    g = G[k]
    book = f'<a href="{BOOKS[k]}"{dl(k)}>Study material</a>' if k in BOOKS else ''
    return (f'<li class="xrow"><div class="xmain"><a class="xname" href="/{SLUG[k]}/">{SHORT[k]}</a>'
            f'<span class="xmeta">{e(ex_qual(k))} · Age {agestr(g)} · From {pay_range(k).split("–")[0]}</span></div>'
            f'<div class="xlinks"><a href="/{SLUG[k]}/">Guide</a><a href="/{SLUG[k]}/syllabus/">Syllabus</a>{book}</div></li>')


def cat_tabs():
    tabs = ''.join(f'<button type="button" role="tab" class="ctab" id="tab-{CAT[c][0]}" aria-controls="pane-{CAT[c][0]}" aria-selected="{"true" if i == 0 else "false"}">'
                   f'{e(CAT[c][1])}<span>{sum(BODY[k] == c for k in ORDER)}</span></button>' for i, c in enumerate(CAT))
    panes = ''.join(f'<div class="cpane" role="tabpanel" id="pane-{CAT[c][0]}" aria-labelledby="tab-{CAT[c][0]}"><h3 class="cpane-h">{e(CAT[c][1])} exams</h3><p class="muted small">{e(CAT[c][2])}</p>'
                    f'<ul class="xlist">{"".join(exam_row(k) for k in ORDER if BODY[k] == c)}</ul>'
                    f'<p class="small" style="margin-top:10px"><a href="/{CAT[c][0]}/">All {e(CAT[c][1])} exams in detail →</a></p></div>' for c in CAT)
    return f'<div class="cats" data-tabs><div class="ctabs" role="tablist" aria-label="Exam categories">{tabs}</div>{panes}</div>'



# ---------------------------------------------------------------- HOME: interactive chooser
SECTOR = {'SSC': 'SSC', 'Railways': 'Railway', 'Banking': 'Bank', 'Civil': 'Civil services', 'Teaching': 'Teaching', 'Defence': 'Defence', 'State': 'State govt'}


def chooser_data():
    rows = []
    for k in ALLX:
        if k in ENT and ENT[k]['level'] == 'sch':
            continue
        if k in ENT:
            x = ENT[k]; lv = x['level']
            need = '12' if lv == '12' else ('pg' if k in ('UGCNET', 'CSIRNET') else 'grad')
            goals = ['college'] if lv == '12' else ['pg']
            if k in ('UGCNET', 'CSIRNET'): goals = ['teach', 'pg']
            sector = 'Entrance after 12th' if lv == '12' else 'After graduation'
            desc = first_sentence(x['forwhat']); nxt = ent_next(k)
        else:
            g = G[k]; need = g['q']; sector = SECTOR[BODY[k]]
            goals = ['job']
            if BODY[k] == 'Banking': goals.append('bank')
            if BODY[k] == 'Defence' or k in ('CPO', 'DPC', 'GD', 'UPPC'): goals.append('defence')
            if BODY[k] == 'Teaching': goals.append('teach')
            if k == 'NDA': goals.append('college')
            desc = first_sentence(g['about'])
            ups = sorted([u for u in UPC if u['code'] == k], key=lambda u: u['d'])
            nxt = ups[0]['when'] if ups else ''
        rows.append({'n': SHORT[k], 'u': f'/{SLUG[k]}/', 'd': desc, 'q': need, 'g': goals, 's': sector, 'x': nxt})
    return json.dumps(rows, ensure_ascii=False).replace('</', '<\\/')


def chooser_html():
    sectors = [(f'/{CAT[c][0]}/', CAT[c][1], sum(BODY[k] == c for k in ORDER)) for c in CAT] + [(ENT_HUB, 'Entrance after 12th', len(ENT_ORDER)), (ENT_HUB_PG, 'After graduation', len(PG_ORDER))]
    tiles = ''.join(f'<a class="stile" href="{u}"><b>{e(n)}</b><span>{c} exam{"s" if c != 1 else ""}</span></a>' for u, n, c in sectors)
    quals = [('any', 'Any'), ('10', '10th pass'), ('12', '12th pass / appearing'), ('grad', 'Graduate'), ('pg', 'Postgraduate')]
    goals = [('all', 'Show everything'), ('job', 'Government job'), ('bank', 'Bank job'), ('defence', 'Defence & police'), ('teach', 'Teaching & research'), ('college', 'College after 12th'), ('pg', "Master's, MBA, MD/MS")]
    qb = ''.join(f'<button type="button" class="pick" data-q="{v}" aria-pressed="{"true" if v == "any" else "false"}">{e(l)}</button>' for v, l in quals)
    gb = ''.join(f'<button type="button" class="pick" data-g="{v}" aria-pressed="{"true" if v == "all" else "false"}">{e(l)}</button>' for v, l in goals)
    return ('<section class="chooser-sec" id="find"><div class="wrap">'
            '<div class="sec-head"><div><p class="eyebrow">Find your path</p><h2>What are you looking for?</h2></div><p class="muted">Tap what you have studied and what you want. The list updates instantly.</p></div>'
            '<div class="chooser panel" data-chooser>'
            f'<div class="cstep"><span class="cnum">1</span><div><h3>I have passed</h3><div class="picks" role="group" aria-label="Qualification">{qb}</div></div></div>'
            f'<div class="cstep"><span class="cnum">2</span><div><h3>I want</h3><div class="picks" role="group" aria-label="Goal">{gb}</div></div></div>'
            f'<p class="cres-sum" aria-live="polite" id="cres-sum">All {len(ALLX)} exams on A2Z Prep</p><div class="cres" id="cres"></div>'
            '<noscript><p><a href="/exams/">Browse all exam guides</a></p></noscript>'
            f'<script type="application/json" id="chooser-data">{chooser_data()}</script></div>'
            f'<h3 style="margin-top:24px">Or browse by sector</h3><div class="stiles">{tiles}</div></div></section>')


# "New on A2Z Prep" items for the home highlight band: (date added, text, link). Items older than 45 days drop off.
WHATSNEW = [
    ('2026-12-21', 'Semester notes for first-year B.Com/BBA, B.Tech and B.Sc: unit notes, model answers and quizzes', '/semester/'),
    ('2026-12-21', 'SOF maths and science olympiads: practice tests for Classes 1–10', '/sof-imo-maths-olympiad/'),
    ('2026-12-21', 'CAT, CMAT and MAT full mock tests, and 160 new CAT practice questions', '/mock-tests/cat-2027-mock-test-1/'),
    ('2026-12-20', 'NEET MDS, INI-CET and FMGE: new pages and full mocks; NEET PG mock and notes', '/neet-mds/'),
    ('2026-12-20', 'AIIMS NORCET nursing officer: notes, practice and Stage I mock', '/aiims-norcet/'),
    ('2026-12-20', 'SSC JE Paper 2 mocks for civil, electrical and mechanical', '/ssc-je/'),
    ('2026-12-20', 'RBI Assistant, RBI Grade B, NABARD, SEBI and LIC AAO: guides, practice and mocks', '/bank-exams/'),
    ('2026-12-20', 'JAIIB and CAIIB notes and practice for all four papers', '/study-material/jaiib-caiib/'),
    ('2026-12-20', 'Teacher exams: HTET, REET, UPTET, MAHA TET, Bihar STET, KVS/NVS and DSSSB pages with practice and mocks', '/teaching-exams/'),
    ('2026-12-20', 'CA Intermediate: notes for all six papers, 120 questions and MCQ tests', '/ca-intermediate/'),
    ('2026-12-20', 'CMA Intermediate: notes for all eight papers, 160 questions and MCQ tests', '/cma-intermediate/'),
    ('2026-12-20', 'CS Executive: notes for all seven papers and 140 practice questions', '/cs-executive/'),
    ('2026-12-20', 'CLAT 2027 result, final answer key and counselling dates', '/clat/admit-card-answer-key-result/#result'),
    ('2026-12-20', 'Latest exams re-checked on official sites (20 Dec)', '/exam-news/'),
    ('2026-12-19', 'RRB NTPC CBT 1 exam-week guide', '/rrb-ntpc/exam-week/'),
    ('2026-12-19', 'UGC NET and CTET score calculators', '/tools/score-calculator/ugc-net/'),
    ('2026-12-19', 'IBPS Clerk mains last-week revision plan', '/ibps-clerk/mains-revision/'),
    ('2026-12-16', 'GATE 2027 full mocks for CS, EE, ME, CE and EC', '/mock-tests/#gate'),
    ('2026-12-16', 'CUET PG 2027 mocks for 6 papers', '/mock-tests/#cuetpg'),
    ('2026-12-16', 'UPSC Prelims GS mock 2 and CSAT mock', '/mock-tests/#upsc'),
    ('2026-12-16', 'GATE study notes', '/study-material/gate/'),
    ('2026-12-15', 'Latest exams page: dates and updates from official sites', '/exam-news/'),
    ('2026-12-15', 'Model papers for SSC, RRB and banks', '/model-papers/'),
]


def home_highlight():
    """Band under the home hero: what's new on the site, then the next exam dates as cards with days left (counted in the browser)."""
    cut = (_dt.date.fromisoformat(TODAY_ISO) - _dt.timedelta(days=7)).isoformat()
    _cad = sorted(d['date'] for d in json.load(open(os.path.join(ROOT, 'tools', 'current_affairs.json'), encoding='utf-8'))['days'])[-1]
    news = ([(_cad, f'Current affairs for {_dnice(_cad)}, with a quiz', f'/current-affairs/{_cad}/')] if _cad >= cut else []) + [x for x in WHATSNEW if x[0] >= cut]
    news = news[:3]
    new_html = ('<div class="hl-new"><span class="hl-tag">New</span><div class="hl-newl">' + ''.join(f'<a href="{u}">{e(t)}</a>' for d, t, u in news) + '</div></div>') if news else ''
    seen, cards = set(), []
    for u in sorted(UPC, key=lambda u: u['d']):
        k = u['code']
        if k in seen or k not in SLUG: continue
        seen.add(k)
        ev = re.sub(r'\s*\(.*?\)', '', u['event']).strip()
        if ev.startswith(SHORT[k]):
            rest = ev[len(SHORT[k]):].strip(' ·:-,')
            if rest and (rest[0].isupper() or rest[0].isdigit()): ev = rest
        live = u['when'].startswith('Under way')
        when = u['when'].replace('Under way, until', 'Until') if live else u['when']
        mk = mock_for(k, u['event'])
        acts = (f'<a href="{mk}">Mock test</a>' if mk else '') + (f'<a href="{BOOKS[k]}">Notes</a>' if k in BOOKS else '') + (f'<a href="{prac_url(k)}">Practice</a>' if k in SLUG and qcount(k) and not mk else '')
        cards.append(f'<div class="hl-card{" hl-live" if live else ""}" data-d="{u["d"]}"{" data-live=\"1\"" if live else ""}><span class="hl-left">{"Under way" if live else ""}</span>'
                     f'<a class="hl-ex" href="/{SLUG[k]}/">{e(SHORT[k])}</a><span class="hl-ev">{e(ev)}</span><span class="hl-when">{e(when)}</span>'
                     + (f'<span class="hl-acts">{acts}</span>' if acts else '') + '</div>')
        if len(cards) == 8: break
    if not cards and not new_html: return ''
    js = ('<script>(function(){var t=new Date();t.setHours(0,0,0,0);document.querySelectorAll(".hl-card[data-d]").forEach(function(c){if(c.getAttribute("data-live"))return;'
          'var p=c.getAttribute("data-d").split("-"),d=new Date(+p[0],p[1]-1,+p[2]),n=Math.round((d-t)/864e5),s=c.querySelector(".hl-left");'
          'if(n<0){c.classList.add("hl-live");s.textContent="Under way"}else{s.textContent=n===0?"Today":n===1?"Tomorrow":"In "+n+" days";if(n<=7)c.classList.add("hl-soon")}})})();</script>')
    return (f'<section class="hl-sec"><div class="wrap">{new_html}<div class="hl-head"><h2>Coming up next</h2><a href="/upcoming-exams/">Full exam calendar →</a></div>'
            f'<div class="hl-row">{"".join(cards)}</div></div></section>{js}')


# "Choose your course": exam-name cards on the home page, each opening a list or a chooser (Shankar, 25 Dec 2026)
COURSES = [
    ('🧾', [('CA', '/ca/'), ('CS', '/cs-executive/'), ('CMA', '/cma-intermediate/')], 'Chartered, company and cost accountant courses'),
    ('📝', [('SSC', '/ssc-exams/')], 'CGL, CHSL, MTS, GD, CPO'),
    ('🚆', [('Railway', '/railway-exams/')], 'NTPC, Group D, ALP, JE'),
    ('🏦', [('Bank, Insurance', '/bank-exams/')], 'SBI, IBPS, RBI, NABARD, LIC'),
    ('🏛️', [('UPSC', '/civil-services-exams/')], 'IAS, IPS, ESE, CAPF'),
    ('🗺️', [('State PSC', '/state-psc/'), ('State jobs', '/state-government-exams/'), ('State PSU', '/state-psu-exams/')], 'Kerala, TN, UP, Bihar, MP and more; police, clerk and power companies'),
    ('🧑‍🏫', [('Teaching', '/teaching-exams/')], 'CTET, state TETs, KVS, NVS, Kerala SET'),
    ('🎖️', [('Defence', '/defence-exams/')], 'NDA, CDS, Agniveer, Navy, Air Force'),
    ('🎓', [('NEET', '/neet/'), ('JEE', '/jee/'), ('CUET', '/cuet-ug/'), ('CLAT', '/clat/')], 'After Class 12', '/entrance-exams-after-12th/'),
    ('📚', [('MBA', '/mba-entrance-exams/'), ('GATE', '/gate/'), ('NET', '/net-exams/'), ('Medical PG', '/medical-pg-exams/')], 'After graduation', '/entrance-exams-after-graduation/'),
    ('🎒', [('Class 1–5', '/kids/'), ('Class 6–12', '/school/'), ('Olympiad', '/olympiad/'), ('Sainik School', '/sainik-school-entrance-exam-aissee/')], 'School lessons, games and tests'),
    ('🧑‍🎓', [('B.Com, BBA', '/semester/bcom-bba/'), ('B.Tech', '/semester/btech/'), ('B.Sc', '/semester/bsc/')], 'College first-year notes'),
]


# the six choices on the front page: each opens a list that already exists
# Front page, 27 Dec 2026. Popular: the eight exams with the most applicants in the latest published counts, plus UPSC and a bank exam from the earlier popular list.
HOME_POP = ['CGL', 'GRPD', 'NTPC', 'JEEM', 'NEET', 'UPSC', 'GD', 'IBPSCL', 'CTET', 'UPPC']
# The exams with the most different questions on the site (exam_total), after CA, which has its own wide tile with its three levels.
# Each has at least 7.5 lakh applicants in its latest cycle (2026) and one of the site's largest question banks; the numbers are in the notes of 27 December 2026
HOME_RICH = ['CUET', 'CHSL', 'SBICL', 'UPTGT', 'ALP', 'UGCNET']
HOME_NAME = {'UPTGT': 'UP TGT'}
# States shown first in the home page's state row: the ones with the most guides here; the rest open under "More states"
HOME_STATES = ['Kerala', 'Tamil Nadu', 'Uttar Pradesh', 'Bihar', 'Maharashtra', 'Rajasthan', 'Madhya Pradesh', 'West Bengal']


def exam_total(k):
    """Different questions with answers for one exam: practice, mock tests, model papers and mains answer writing. A repeated question counts once."""
    nz = lambda t: re.sub(r'\W+', '', t.lower())
    got = {nz(q['q']) for q in Q if k in q['ex']}
    for m in MOCKS:
        ps = [os.path.join(TOOLS, 'mocks', x[1] + '.txt') for x in m['sections']]
        if m['code'] != k or m.get('lang') == 'hi' or not all(map(os.path.exists, ps)): continue
        for p in ps:
            got |= {nz(l[2:]) for l in open(p, encoding='utf-8') if l.startswith('Q:')}
    return len(got) + (MW.count(k) if k in MW.SETS else 0)


HOME_SIX = [('/school/', '🎒', 'School', 'Class 1 to 12'), (ENT_HUB, '🎓', 'After 12th', 'NEET, JEE, CUET, CLAT'),
            ('/exams/', '💼', 'Government jobs', 'SSC, Railway, Bank, UPSC, State PSC, Police, Teaching, Defence'), (ENT_HUB_PG, '📚', 'After graduation', 'MBA, GATE, NET, Medical PG'),
            ('/ca-cs-cma/', '🧾', 'CS and CMA', 'Company secretary, cost accountant'), ('/semester/', '🏫', 'College notes', 'B.Com, BBA, B.Tech, B.Sc')]


def course_grid():
    out = ''
    for c in COURSES:
        ic, names, sub = c[0], c[1], c[2]
        more = f' · <a href="{c[3]}">all exams →</a>' if len(c) > 3 else ''
        if len(names) == 1 and not more:
            out += f'<a class="tcard crd" href="{names[0][1]}"><b><span aria-hidden="true">{ic}</span> {e(names[0][0])}</b><span>{e(sub)}</span></a>'
        else:
            nm = ' · '.join(f'<a href="{u}">{e(n)}</a>' for n, u in names)
            out += f'<div class="tcard crd"><b><span aria-hidden="true">{ic}</span> {nm}</b><span>{e(sub)}{more}</span></div>'
    return (f'<div class="crs" aria-label="Choose your course"><div class="tgrid crgrid">{out}</div>'
            '<p class="gmore"><a href="/exams/">All govt exams →</a> <a href="/admission-exams/">All entrance exams →</a> <a href="/eligibility-checker/">Which exams am I eligible for? →</a></p></div>')


import choosers as CHO   # chooser pages for names that cover more than one exam (tools/choosers.py)
CHOOSER_NAMES = CHO.names()


def build_choosers(): CHO.build(globals())


HOME_SIGN = ('<section class="signnote" data-signhome><div class="wrap"><div class="sn-in"><p><b>Free sign in: track your progress.</b> Save your scores, see your strong and weak topics, and carry on from any phone.</p>'
             '<span class="sn-b"><a class="btn" href="/login/#next=/my-prep/">Free sign in</a></span></div></div></section>\n') if AUTH else ''


def build_home():
    _cad = sorted(d['date'] for d in json.load(open(os.path.join(ROOT, 'tools', 'current_affairs.json'), encoding='utf-8'))['days'])[-1]
    CA_LATEST, CA_LATEST_D = f'/current-affairs/{_cad}/', _dnice(_cad)
    _wk = [('/rrb-ntpc/exam-week/', '🚆 RRB NTPC exam week', 'CBT 1 from 23 December: plan and status', '2026-12-31'),
           ('/ibps-clerk/mains-revision/', '🏦 IBPS Clerk mains', '27 December: last-week revision plan', '2026-12-27'),
           ('/tools/score-calculator/ugc-net/', '🧮 UGC NET score', 'Calculate marks from the answer key', '2027-01-31'),
           ('/tools/score-calculator/ctet/', '🧮 CTET score', 'Calculate marks from the answer key', '2027-01-31')]
    WEEK_CARDS = ''.join(f'<a class="tcard tw" href="{u}"><b>{t}</b><span>{d}</span></a>' for u, t, d, till in _wk if TODAY_ISO <= till)
    nm = sum(all(os.path.exists(os.path.join(TOOLS, 'mocks', x[1] + '.txt')) for x in m['sections']) for m in MOCKS)
    nent = len(ENT_ORDER) + len(PG_ORDER) + len(SCH_ORDER)
    def tile(k):
        if k in ENT: nm_, sl = ENT[k]['short'], ENT[k]['slug']
        elif k in SLUG: nm_, sl = SHORT[k], SLUG[k]
        else: return ''
        up = next((u for u in sorted(UPC, key=lambda u: u['d']) if u['code'] == k and (u.get('end') or u['d']) >= TODAY_ISO), None)
        when = ''.join(f'<span class="gt-when{" gt-nx" if n else ""}">{e(x)}</span>' for n, x in enumerate(when_lines(k)))
        acts = []
        if mock_for(k, up['event'] if up else ''): acts.append(f'<a href="{MOCK_OF[k]}">Mock test</a>')
        if k in SLUG and qcount(k): acts.append(f'<a href="{prac_url(k)}">Practice</a>')
        if k in BOOKS: acts.append(f'<a href="{BOOKS[k]}">Notes</a>')
        return f'<div class="gtile"><a class="gt-name" href="/{sl}/">{e(nm_)}</a>{when}<div class="gt-acts">{"".join(acts)}</div></div>'
    def tiles(ks): return '<div class="gtiles">' + ''.join(tile(k) for k in ks) + '</div>'
    _hx = {}
    for _k in SLUG:
        _up = next((u for u in sorted(UPC, key=lambda u: u['d']) if u['code'] == _k and (u.get('end') or u['d']) >= TODAY_ISO), None)
        _mk = mock_for(_k, _up['event'] if _up else '')
        _hx[SLUG[_k]] = {'n': SHORT[_k], 'u': f'/{SLUG[_k]}/', 'w': ' · '.join(when_lines(_k)), 'd': next((u['d'] for u in sorted(UPC, key=lambda u: u['d']) if u['code'] == _k and WHEN.is_exam(u) and u['d'] > TODAY_ISO), ''), 'e': _up['event'] if _up else '',
                         'm': _mk or '', 'p': prac_url(_k) if qcount(_k) else '', 'b': BOOKS.get(_k, '')}
    _code2slug = {k: SLUG[k] for k in SLUG}
    MYEX_JS = ('<script>(function(){var X=' + json.dumps(_hx, ensure_ascii=False).replace('<', '\\u003c') + ',C=' + json.dumps(_code2slug) + ';'
      'function g(k){try{return JSON.parse(localStorage.getItem(k)||"null")}catch(e){return null}}'
      'var s=null,th=g("a2z-thist")||{},best=0;Object.keys(th).forEach(function(c){var h=th[c];Object.keys(h).forEach(function(t){var l=h[t];if(l.length&&l[l.length-1][0]>best&&C[c]){best=l[l.length-1][0];s=C[c]}})});'
      'if(!s){(g("a2z-recent")||[]).some(function(r){var m=(r.p||"").split("/")[1];if(X[m]){s=m;return true}})}'
      'var x=s&&X[s],box=document.getElementById("myex");if(!x||!box)return;'
      'var n="",q="";if(x.d){var p=x.d.split("-"),t=new Date();t.setHours(0,0,0,0);var dd=Math.round((new Date(+p[0],p[1]-1,+p[2])-t)/864e5);n=dd>1?"in "+dd+" days":dd===1?"tomorrow":dd===0?"today":""}'
      'function a(u,l,c){return u?\'<a class="\'+(c||"")+\'" href="\'+u+\'">\'+l+"</a>":""}'
      'var esc=function(v){var d=document.createElement("div");d.textContent=v;return d.innerHTML};'
      'box.innerHTML=\'<div class="myex"><p class="mx-k">Your exam</p><a class="mx-n" href="\'+x.u+\'">\'+esc(x.n)+"</a>"+(x.w?\'<p class="mx-w">\'+esc(x.w)+(n?" <b>(exam "+n+")</b>":"")+"</p>":"")+\'<div class="mx-a">\'+a(x.m,"Mock test","btn")+a(x.p,"Practice","btn ghost")+a(x.b,"Notes","btn ghost")+"</div></div>"})();</script>')
    # "Exams in the next few weeks": exams being held now, then the next ones, with days left and the exam's test and notes.
    # Twelve are written and the browser shows the first five that are not over. State power-company tests stay on the calendar.
    nx, had = [], set()
    for u in sorted(UPC, key=lambda u: (max(u['d'], TODAY_ISO), u.get('end') or u['d'])):
        k = u['code']; end = u.get('end') or u['d']
        if k in had or k not in SLUG or end <= TODAY_ISO or k in PSU.ORDER or u['st'] == 'expected' or 'Section Officer' in u['event'] or not WHEN.is_exam(u): continue
        had.add(k)
        d0 = _dt.date.fromisoformat(u['d'])
        st = '12th-level exam' if k == 'NTPC' and 'Undergraduate' in u['event'] else WHEN._stage(u['event'])
        d1 = _dt.date.fromisoformat(end)
        t = (f'{st} until {d1.day} {d1:%b}' if u['d'] <= TODAY_ISO else f"{st} {'from ' if u.get('end') else 'on '}{d0.day} {d0:%b}") + (' (as reported)' if u['st'] == 'tentative' else '')
        mk = mock_for(k, u['event'])
        acts = (f'<a href="{mk}" aria-label="{e(SHORT[k])} mock test">Mock test</a>' if mk else '') + (f'<a href="{BOOKS[k]}" aria-label="{e(SHORT[k])} notes">Notes</a>' if k in BOOKS else '')
        nx.append((u['d'], end, k, t, acts))
        if len(nx) == 14: break
    next5 = ''.join(f'<li data-d="{d}" data-e="{en}"{" hidden" if n > 4 else ""}><a class="nx-n" href="/{SLUG[k]}/">{e(HOME_NAME.get(k, SHORT[k]))}</a><b class="nx-l"></b><span class="nx-w">{e(t)}</span><span class="nx-a">{acts}</span></li>' for n, (d, en, k, t, acts) in enumerate(nx))
    NEXT_JS = ('<script>(function(){var t=new Date(),s=t.getFullYear()+"-"+("0"+(t.getMonth()+1)).slice(-2)+"-"+("0"+t.getDate()).slice(-2),n=0;'
               'function days(d){var p=d.split("-");return Math.round((new Date(+p[0],p[1]-1,+p[2])-new Date(t.getFullYear(),t.getMonth(),t.getDate()))/864e5)}'
               'document.querySelectorAll(".nx5 li").forEach(function(l){var on=l.getAttribute("data-e")>=s&&n<5,k=days(l.getAttribute("data-d")),b=l.querySelector(".nx-l");l.hidden=!on;if(!on)return;n++;'
               'b.textContent=k<0?"On now":k===0?"Today":k===1?"Tomorrow":k+" days left";if(k<=7)b.className="nx-l nx-s"});if(!n)document.querySelector(".hsoon").hidden=true;'
               'document.querySelectorAll("[data-ed]").forEach(function(x){if(x.getAttribute("data-ed")<s)x.hidden=true})})();</script>')
    six = ''.join(f'<a class="tcard crd" href="{u}"><b><span aria-hidden="true">{ic}</span> {e(t)}</b><span>{e(d)}</span></a>' for u, ic, t, d in HOME_SIX)
    def soon(k, lead=True):
        """The exam's next confirmed or reported start date within 45 days; the browser hides it once it has passed."""
        u = next((u for u in sorted(UPC, key=lambda u: u['d']) if u['code'] == k and u['d'] > TODAY_ISO and WHEN.is_exam(u)), None)
        if not u or u['st'] == 'expected' or re.match(r'\d|[A-Z][a-z]+ [IV]+:|(Sun|Mon|Tue|Wed|Thu|Fri|Sat) \d|From', u['when']) is None: return ''
        d = _dt.date.fromisoformat(u['d'])
        if (d - _dt.date.fromisoformat(TODAY_ISO)).days > 45: return ''
        what = '12th-level exam' if k == 'NTPC' and 'Undergraduate' in u['event'] else re.sub(r' exam$', '', WHEN._stage(u['event'])) if lead else ''
        t = f"{what} {'from ' if u.get('end') else ''}{d.day} {d:%b}" + (' (as reported)' if u['st'] == 'tentative' else '')
        return f'<small class="xd" data-ed="{u["d"]}">{e(t.strip())}</small>'
    _tests = Counter(m['code'] for m in MOCKS if all(os.path.exists(os.path.join(TOOLS, 'mocks', x[1] + '.txt')) for x in m['sections']))
    def xt(k):
        n = _tests[k]
        return (f'<a class="tcard crd xt" href="/{SLUG[k]}/"><b>{e(HOME_NAME.get(k, SHORT[k]))}</b><span>' + (f'{n} test{"s" * (n > 1)}, ' if n else '')
                + f'{exam_total(k):,} questions</span>{soon(k)}</a>')
    pop10, rich4 = ''.join(map(xt, HOME_POP)), ''.join(map(xt, HOME_RICH))
    import glob as _gl
    ca_pages = len(_gl.glob(os.path.join(ROOT, 'study', 'ca-*', '**', 'index.html'), recursive=True))
    ca_q = sum(exam_total(k) for k in ('CAF', 'CAINT', 'CAFIN')) + len(json.load(open(os.path.join(TOOLS, 'caf', 'written.json'), encoding='utf-8')))  # the last: written questions with model answers
    ca_tile = ('<div class="tcard crd cawide"><b><a href="/ca/">CA (Chartered Accountancy)</a></b>'
               f'<span>{ca_pages} pages of notes, {ca_q:,} questions</span><div class="capl">'
               + ''.join(f'<a href="/{SLUG[k]}/"><b>{n}</b>{soon(k, False)}</a>' for k, n in (('CAF', 'Foundation'), ('CAINT', 'Intermediate'), ('CAFIN', 'Final'))) + '</div></div>')
    _day = next(d for d in json.load(open(os.path.join(ROOT, 'tools', 'current_affairs.json'), encoding='utf-8'))['days'] if d['date'] == _cad)
    def _head(t, most=88):  # the start of a news item, cut at a word
        t = re.split(r'(?<=[a-z)])[.;] ', t)[0].rstrip('.')
        return t if len(t) <= most else t[:most].rsplit(' ', 1)[0].rstrip(',;:( ') + '…'
    ca_news = ''.join(f'<li><b>{e(x["cat"])}</b> {e(_head(x["text"]))}</li>' for x in _day['items'][:3])
    _nq = len(_day.get('quiz') or [])
    _slug = lambda st: re.sub(r'[^a-z0-9]+', '-', st.lower()).strip('-')
    _sts = sorted(set(STATE_OF.values()))
    chip = lambda st: f'<a class="chip" href="/state-government-exams/{_slug(st)}/">{e(st)}</a>'
    top_st = [x for x in HOME_STATES if x in _sts]
    states = ''.join(map(chip, top_st)) + '<details class="morest"><summary class="chip">More states</summary><div>' + ''.join(chip(x) for x in _sts if x not in top_st) + '</div></details>'
    # The front page (31 Dec 2026): what the site gives, one search, popular exams, exams close by, then today's news and quiz, states, and the rest.
    # On a phone the parts follow this order; on a computer the exams close by sit beside the search (.hgrid in site.css).
    body = f'''<section class="hero hband hsmall hgoal"><div class="wrap hgrid">
<div class="h-in"><p class="eyebrow">Govt jobs, entrance exams, CA and school</p>
<h1>Free mock tests, notes and practice for <em>your exam</em></h1>
<form class="bigsearch" role="search" action="/search/" data-search><label for="home-q">What are you preparing for?</label><input id="home-q" name="q" type="search" placeholder="Type your exam: SSC CGL, NEET, CA…" autocomplete="off" role="combobox" aria-expanded="false" aria-controls="home-list" aria-autocomplete="list"><ul class="sres" id="home-list" role="listbox" hidden></ul></form>
<a class="nsbtn" href="/my-report/#skill-check"><span class="ns-i" aria-hidden="true">🧭</span><span class="ns-t"><b>Not sure? Help me choose</b><small>Answer a few questions and see which exams fit you</small></span><span class="ns-go" aria-hidden="true">→</span></a></div>
<div class="crs pops h-pop"><h2 class="sixh">Popular exams</h2><div class="tgrid pop10">{pop10}</div></div>
<div class="hsoon"><h2 class="sixh">Exams in the next few weeks</h2><ul class="nx5">{next5}</ul>{NEXT_JS}<p class="gmore"><a href="/upcoming-exams/">All exam dates →</a> <a href="/latest-jobs/">Jobs open now →</a></p></div>
<div class="crs pops h-rich"><h2 class="sixh">Extensive coverage</h2><div class="tgrid rich">{ca_tile}{rich4}</div>
<p class="gmore"><a href="/all-exams/">See all {len(ALLX)} exams →</a></p></div>
</div></section>
<section class="todaysec daynews"><div class="wrap"><h2 class="sech">Every day</h2><div class="dn">
<div class="tcard dn-ca"><h3><a href="{CA_LATEST}">Current affairs, {CA_LATEST_D}</a></h3><ul>{ca_news}</ul><p><a class="btn" href="{CA_LATEST}">Read all {len(_day['items'])}{f' and take the {_nq}-question quiz' if _nq else ''}</a> <a class="dn-m" href="/current-affairs/">Earlier days →</a></p></div>
<a class="tcard" href="/daily-quiz/"><b><span aria-hidden="true">🎯</span> Daily quiz</b><span>10 fresh questions <span class="act-x" id="hd-streak"></span></span></a>
<a class="tcard" href="/mock-tests/"><b><span aria-hidden="true">⏱️</span> Mock tests</b><span>{nm} timed tests with solutions</span></a>
</div></div></section>
<section class="todaysec stsec"><div class="wrap"><h2 class="sech">State exams</h2><p class="small muted">PSC, police, teaching and clerk exams in your state</p><div class="chips stchips">{states}</div></div></section>
<section class="todaysec whr"><div class="wrap"><h2 class="sech">Or pick where you are</h2><div class="tgrid">{six}</div></div></section>
{HOME_SIGN}<section class="aboutline"><div class="wrap"><p class="homeline"><b>Who runs A2Z Prep?</b> A small independent team led by Dr Kavya M J (MDS) and Shankar M S (MBA, IIM Bangalore). We sell no courses. <a href="/about/">How we write and check the pages →</a></p></div></section>'''
    allb = f'''<section><div class="wrap stack alx"><div><p class="eyebrow">Everything on A2Z Prep</p><h1>All exams and courses</h1>
<p class="lead">Pick a course, or go to the popular exams, the next dates or the daily practice.</p></div>
<nav class="ctoc" aria-label="Sections"><a href="#courses">Courses</a><a href="#popular">Popular exams</a><a href="#dates">Next dates</a><a href="#daily">Daily and tools</a></nav>
<div id="courses">{course_grid()}</div><div id="myex"></div></div></section>{MYEX_JS}
<section id="resume" class="resume-sec" hidden></section>
<section class="popsec" id="popular"><div class="wrap"><h2 class="sech">Most popular exams</h2>{tiles(['CGL', 'NTPC', 'GRPD', 'GD', 'CHSL', 'IBPSPO', 'IBPSCL', 'SBIPO', 'UPSC', 'NEET', 'JEEM', 'CUET', 'CTET', 'UPPC', 'KLDEG', 'BPSC'])}<p class="gmore"><a href="/exams/">All {len(ORDER)} job exams →</a> <a href="/admission-exams/">All {nent} entrance and course exams →</a></p></div></section>
<div id="dates">{home_highlight()}</div>
<section class="todaysec" id="daily"><div class="wrap"><h2 class="sech">Daily practice and tools</h2><div class="tgrid">
<a class="tcard" href="/daily-quiz/"><b>🎯 Daily quiz</b><span>10 fresh questions</span></a>
<a class="tcard" href="/current-affairs/"><b>📰 Current affairs</b><span>Updated daily, with a quiz</span></a>
<a class="tcard" href="/question-of-the-day/"><b>❓ Question of the day</b><span>One question, full explanation, keep your streak</span></a>
<a class="tcard" href="/weekly-challenge/"><b>🏆 Weekly mock challenge</b><span>This week's full timed test</span></a>
<a class="tcard" href="/today/"><b>📅 Your plan for today</b><span>Revise, fix weak topics, practise</span></a>
<a class="tcard" href="/mock-tests/"><b>⏱️ Mock tests</b><span>{nm} timed tests</span></a>
<a class="tcard" href="/practice/"><b>✏️ Practice</b><span>{indian(distinct_q())} solved questions</span></a>
<a class="tcard" href="/my-report/"><b>📊 My report</b><span>Your strong and weak topics</span></a>
{WEEK_CARDS}</div></div></section>
<section class="asked"><div class="wrap"><div class="askbox"><div><p class="eyebrow">You asked, we added</p><h2>We are building A2Z Prep with you</h2><p>We add new content to A2Z Prep every day, and your suggestions help us improve it. Here are some things we added recently:</p>
<ul class="asklist"><li><a href="{prac_url('UGCNET')}">UGC NET Paper I</a>: 84 more practice questions</li><li><a href="/school/class-12/commerce/">Class 12 Commerce</a>: all five subjects</li><li><a href="/ktet/">KTET</a>, <a href="/kerala-set/">Kerala SET</a> and <a href="/ctet/">CTET</a> guides</li><li><a href="/study-material/ca-foundation/">CA Foundation</a> study material</li></ul></div>
<div class="askcta"><p><b>Have a suggestion?</b></p><p class="small">Tell us which exam, topic or questions you need, or what we could do better. Follow <b>@a2zprep.in</b> on Instagram and send us a message. We read every message and add the most-asked ones first.</p><a class="btn" href="{IG_URL}" target="_blank" rel="noopener">Follow and message on Instagram</a></div></div></div></section>
{home_share()}'''
    write('/all-exams/', page('/all-exams/', 'All Exams and Courses: SSC, Bank, NEET, JEE, CA, School | A2Z Prep',
                              'Every exam and course on A2Z Prep in one place: government jobs, entrance exams, CA, CS and CMA, State PSC, teaching, college notes and Class 1 to 12, with the next exam dates.',
                              allb, crumbs=[('/', 'Home'), ('/all-exams/', 'All exams')], nav='/all-exams/'))
    ld = [{'@context': 'https://schema.org', '@type': 'WebSite', 'name': 'A2Z Prep', 'alternateName': ['a2zprep', 'a2zprep.in', 'A2Z Prep India'], 'url': SITE + '/'},
          {'@context': 'https://schema.org', '@type': 'Organization', 'name': 'A2Z Prep', 'url': SITE + '/', 'logo': SITE + '/assets/icon-512.png', 'sameAs': [IG_URL]}]
    write('/', page('/', 'A2Z Prep – Free Mock Tests and Notes: Govt, Entrance and School Exams',
                    'Free mock tests, notes and practice for govt and bank jobs (SSC, Railway, Bank, UPSC, State), entrance exams (NEET, JEE, CUET, CAT, GATE) and Class 1–12.',
                    body, jsonld=ld, nav='/'))


STBAR_PAGES = {'/exams/', '/upcoming-exams/', '/mock-tests/', '/practice/', '/study-material/', '/syllabus/'} \
    | {f'/{v[0]}/' for v in CAT.values()} | {f'/{v[0]}/' for v in LEVELS.values()}


def state_chips(title='Exams by state'):
    sts = sorted(set(STATE_OF.values()))
    ch = ''.join(f'<a class="chip" href="/state-government-exams/{re.sub(r"[^a-z0-9]+", "-", st.lower()).strip("-")}/">{e(st)}</a>' for st in sts)
    return f'<div class="panel"><h2>{e(title)}</h2><div class="chips" style="margin-top:8px">{ch}</div></div>'


def build_categories():
    for c, (slug, name, desc) in CAT.items():
        ks = [k for k in ORDER if BODY[k] == c]
        ups = sorted([u for u in UPC if BODY[u['code']] == c], key=lambda u: u['d'])
        upc = f'<div class="panel"><h2>Upcoming {e(name)} exam dates</h2><ul class="uplist">{"".join(up_row(u) for u in ups)}</ul></div>' if ups else ''
        others = ''.join(f'<a class="chip" href="/{CAT[o][0]}/">{e(CAT[o][1])}</a>' for o in CAT if o != c)
        body = f'''<section><div class="wrap stack"><div><p class="eyebrow">Exam category</p><h1>{e(name)} Exams: Eligibility, Salary and Free Preparation</h1>
<p class="lead">{e(desc)} Pick an exam for its full guide, syllabus and free study material.</p><p class="updated">Last updated {UPDATED}</p></div>
<div class="grid3">{"".join(exam_card(k) for k in ks)}</div>
{state_chips() if c == 'State' else ''}{upc}
<div class="panel"><h2>Other categories</h2><div class="chips" style="margin-top:8px">{others}</div></div>
</div></section>'''
        write(f'/{slug}/', page(f'/{slug}/', f'{name} Exams: Eligibility, Salary & Syllabus | A2Z Prep',
                                f'{name} exams explained: ' + ', '.join(SHORT[k] for k in ks) + '. Eligibility, age limit, salary, syllabus and free study material.',
                                body, crumbs=[('/', 'Home'), ('/exams/', 'Job exams'), (f'/{slug}/', f'{name} exams')], nav='/exams/'))


# ---------------------------------------------------------------- EXAMS INDEX
def build_exams_index():
    groups = OrderedDict((g, []) for g in GROUP_NAME)
    for k in ORDER:
        groups[BODY[k]].append(k)
    sec = ''.join(f'<section id="{CAT[g][0]}"><div class="wrap"><h2 style="margin-bottom:14px"><a href="/{CAT[g][0]}/" style="color:inherit">{GROUP_NAME[g]}</a></h2><div class="grid3">{"".join(exam_card(k) for k in ks)}</div></div></section>' for g, ks in groups.items())
    body = (f'<section style="padding-bottom:0"><div class="wrap"><h1>Job Exams: Government and Bank Jobs</h1><p class="lead">{len(ORDER)} major {EXAM_LIST}, each explained: what it is for, who can apply, posts and salary, career path and selection process.</p><p class="updated">Last updated {UPDATED}</p>'
            + '<div class="panel" style="margin-top:16px"><h2 style="font-size:1.1rem">By sector</h2><div class="chips" style="margin-top:8px">' + ''.join(f'<a class="chip" href="#{CAT[c][0]}">{e(CAT[c][1])}</a>' for c in CAT) + '<a class="chip" href="/state-psc/">State PSC</a></div>'
            + '<h2 style="font-size:1.1rem;margin-top:14px">By what you have passed</h2><div class="chips" style="margin-top:8px">' + ''.join(f'<a class="chip" href="/{LEVELS[lv][0]}/">Jobs after {LEVELS[lv][1]}</a>' for lv in LEVELS)
            + '<a class="chip" href="/eligibility-checker/">Eligibility checker (age and category)</a></div>'
            + f'<p class="small" style="margin-top:12px">Looking for college admission instead? <a href="/admission-exams/">See admission exams →</a></p></div></div></section>{sec}')
    write('/exams/', page('/exams/', 'Government Job Exams: SSC, Railway, Bank, UPSC & More | A2Z Prep',
                          'Guides to SSC CGL, CHSL, CPO, RRB NTPC, ALP, SBI and IBPS PO and Clerk, IBPS RRB, CTET, Agniveer, Kerala PSC LDC, TNPSC Group 4 and UP Police: eligibility, salary and selection.',
                          body, crumbs=[('/', 'Home'), ('/exams/', 'Job exams')], nav='/exams/'))


# ---------------------------------------------------------------- GUIDES
AGNIVEER = ('AGNI', 'NAVY', 'IAF')


def salary_answer(k):
    pr = str(pay_range(k))
    if k in AGNIVEER:
        return 'A fixed package: ₹30,000 a month in the first year, rising to ₹40,000 in the fourth. Of this, 30% goes into the Seva Nidhi fund, which the government matches, so the first year pays ₹21,000 in hand. DA and HRA are not added. Risk, dress and travel allowances apply where notified.'
    if not re.search(r'\d', pr):
        return f'The pay depends on the post, and the notification gives the pay level of each one. DA, HRA and other allowances are added to the basic pay.'
    many = len(G[k].get('posts', [])) > 1
    return f'Starting basic pay is {pr}{" depending on the post" if many and "–" in pr else ""}. Take-home pay is higher once DA, HRA and other allowances are added.'


def guide_faqs(k):
    g = G[k]
    posts = ', '.join(p[0] for p in g['posts'][:6]) + (' and more' if len(g['posts']) > 6 else '')
    return [
        (f'What is the age limit for {SHORT[k]}?', (f'{agestr(g)} years for the General category. ' if g['age'][1] is not None else '') + f'{g["ageNote"]} Relaxation: {g.get("relax") or RELAX}'),
        (f'What qualification is needed for {SHORT[k]}?', g['qual']),
        (f'What is the salary in {SHORT[k]}?', salary_answer(k)),
        (f'Which posts are filled through {SHORT[k]}?', posts + '.'),
        (f'How is the selection done in {SHORT[k]}?', ' → '.join(g['select']) + '.'),
        (f'Who conducts {SHORT[k]} and how often?', f'{g["body"]}. {g["freq"]}. Official website: {g["site"]}.'),
    ]


SCORE_CODES = {'CGL', 'CHSL', 'GD', 'IBPSPO', 'UPSC'}


def imp_links(k):
    """Sarkari-style 'important links' table for a guide: official site, apply, notice, and every A2Z page for the exam."""
    if k in ENT:
        x = ENT[k]; site, site_url, short = x['site'], x['site_url'], x['short']; slug = x['slug']
    else:
        g = G[k]; site, site_url, short = g['site'], 'https://' + (re.search(r'[a-z0-9.-]+\.[a-z]{2,}', g['site'].lower()).group(0)), SHORT[k]; slug = SLUG[k]
    ups = sorted([u for u in UPC if u['code'] == k], key=lambda u: u['d'])
    off = UPD.get(k, {}).get('official')
    notice = next((u for u in reversed(ups) if u['st'] == 'official'), None)
    rows = [('Official website', f'<a href="{e(site_url)}" rel="nofollow noopener" target="_blank">{e(site)}</a>')]
    if off and off[1] != site_url:
        rows.append((e(off[0]), f'<a href="{e(off[1])}" rel="nofollow noopener" target="_blank">{e(re.sub(r"^https?://(www[.])?", "", off[1]).split("/")[0])}</a>'))
    if notice:
        rows.append(('Official dates notice', f'<a href="{e(notice["src"][1])}" rel="nofollow noopener" target="_blank">{e(notice["src"][0])}</a>'))
    rows.append(('Syllabus and exam pattern', f'<a href="/{slug}/syllabus/">{e(short)} syllabus and pattern</a>' if k not in ENT else f'<a href="/{slug}/#pattern">{e(short)} exam pattern</a>'))
    if k in UPD: rows.append(('Admit card, answer key, result', f'<a href="/{slug}/{UPD_SLUG}/">{e(short)} admit card and result</a>'))
    if k in NEWS: rows.append(('Exam updates (official)', ' · '.join(f'<a href="/{slug}/{s_}/">{l_}</a>' for s_, l_ in XN.STAGES)))
    if k in MOCK_OF: rows.append(('Free full mock test', f'<a href="{MOCK_OF[k]}">Start the mock</a>'))
    if k in BOOKS: rows.append(('Free study material', f'<a href="{BOOKS[k]}">{e(short)} notes, read online</a>'))
    if qcount(k): rows.append(('Practice questions', f'<a href="{prac_url(k)}">{qcount(k)} questions with solutions</a>'))
    if G.get(k, {}).get('papers') or G.get(k, {}).get('papersNote'): rows.append(('Previous year papers', f'<a href="/previous-year-papers/{slug}/">{e(short)} previous year papers</a>'))
    if k in MODEL_OF: rows.append(('Model papers with answers', model_links(k) if len(MODEL_OF[k]) < 3 else f'<details class="mpl"><summary>See all {len(MODEL_OF[k])} papers</summary>{model_links(k)}</details>'))
    if k in MW.SETS: rows.append(('Mains answer writing', f'<a href="{MW.hub(k)}">{MW.count(k)} questions with model answers</a>'))
    if k in {x for _, _, xs, _ in WEBBOOKS for x in xs}: rows.append(('Study plan', f'<a href="/tools/study-planner/#exam={k}">Make a day-by-day timetable</a>'))
    if k in ANA_OF: rows.append(('Exam analysis (shift-wise)', f'<a href="{ANA_OF[k]}">Difficulty and good attempts</a>'))
    if UPD.get(k, {}).get('cutoff') or k in DEEP.CUTS: rows.append(('Previous cut-off', f'<a href="/cut-off/#{slug}">{e(short)} cut-off</a>'))
    if k in MOCK_OF or k in SCORE_CODES: rows.append(('Score calculator', '<a href="/tools/score-calculator/">Check your score</a>'))
    if k in HI_KEYS: rows.append(('हिंदी में गाइड', f'<a href="/hi/{slug}/" lang="hi">पढ़ें</a>'))
    if k not in ENT: rows.append(('Am I eligible?', '<a href="/eligibility-checker/">Eligibility checker</a>'))
    lk = lambda b: '<div class="lk">' + b.replace('</a> · <a', '</a><a') + '</div>'
    tr = ''.join(f'<tr><th scope="row">{a}</th><td>{lk(b)}</td></tr>' for a, b in rows)
    return f'<div class="panel implinks"><h2>{e(short)}: important links</h2><div class="tscroll" style="margin-top:8px"><table class="kvt"><tbody>{tr}</tbody></table></div></div>'


def upbox(k):
    us = sorted([u for u in UPC if u['code'] == k], key=lambda u: u['d'])
    aw = [a for a in AWAIT if a['code'] == k]
    if not us and not aw:
        return ''
    rows = ''.join(up_row(u, False) for u in us) + ''.join(f'<li class="uprow aw"><div class="upwhat">{e(a["note"])}</div></li>' for a in aw)
    nx = [u for u in us if (u.get('end') or u['d']) >= TODAY_ISO and firm(u)]
    cd = f'<p class="cdwrap"><span class="cdown" data-d="{nx[0]["d"]}" data-end="{nx[0].get("end") or nx[0]["d"]}" data-ev="{e(nx[0]["event"].split(" (")[0])}"></span></p>' if nx else ''
    upd = f'<a href="/{SLUG[k]}/{UPD_SLUG}/">{SHORT[k]} admit card, answer key and result →</a> · ' if k in UPD else ''
    return f'<div class="panel uphi"><h2>{SHORT[k]}: upcoming dates</h2>{cd}<ul class="uplist">{rows}</ul><p class="small" style="margin-top:6px">{upd}<a href="/upcoming-exams/">All upcoming exams →</a></p></div>'


def study_links(k):
    """The study links of an exam, in the order a student uses them: (kind, url, icon, label, detail).
    kind sets the colour everywhere on the site: s = study notes, p = practice, m = mock tests, q = question papers."""
    slug, L = SLUG[k], []
    if k in BOOKS: L.append(('s', BOOKS[k], '📖', 'Study notes', 'Full syllabus, read online'))
    if qcount(k): L.append(('p', prac_url(k), '✏️', 'Practice', f'{qcount(k):,} solved questions'))
    if k in MOCK_OF:
        n = sum(m['code'] == k for m in MOCKS)
        L.append(('m', f'/mock-tests/#{k.lower()}' if n > 1 else MOCK_OF[k], '⏱️', 'Mock tests' if n > 1 else 'Mock test', f'{n} timed tests' if n > 1 else 'Timed, with solutions'))
    if G.get(k, {}).get('papers') or G.get(k, {}).get('papersNote'): L.append(('q', f'/previous-year-papers/{slug}/', '📄', 'Past papers', 'And model papers' if k in MODEL_OF else 'Where to find them'))
    elif k in MODEL_OF: L.append(('q', f'/model-papers/{MODEL_OF[k][0]["slug"]}/', '📄', 'Model papers', 'With answers'))
    if k in MW.SETS: L.append(('w', MW.hub(k), '🖊️', 'Mains answer writing', f'{MW.count(k)} questions with model answers'))
    return L


def prep_bar(k, path=''):
    """Coloured buttons to notes, practice, mocks and papers. On an exam's inner pages the page's own button is left out."""
    L = [x for x in study_links(k) if x[1].split('#')[0] != path and not (x[0] == 'w' and path.startswith(x[1]))]
    if len(L) < 2: return ''
    small = ' prep-s' if path else ''
    return (f'<nav class="prep{small}" aria-label="Prepare for {SHORT[k]}"><p class="prep-h">{"Prepare for " + e(SHORT[k]) if path else "Start preparing, free"}</p><div class="prep-g">'
            + ''.join(f'<a class="pb pb-{c}" href="{u}"><span class="pi" aria-hidden="true">{i}</span><span class="pt"><b>{t}</b><small>{d}</small></span></a>' for c, u, i, t, d in L) + '</div></nav>')


def start_bar(k):
    """Under the study buttons: the information links for this exam."""
    slug, items = SLUG[k], [(f'/{SLUG[k]}/syllabus/', 'Syllabus and pattern', 'Topic-wise, with weightage')]
    if k in NEWS: items.append((news_url(k, 'admit-card'), 'Admit card and result', 'Status from the official site'))
    elif k in UPD: items.append((f'/{slug}/{UPD_SLUG}/', 'Admit card and result', 'Status from news reports' if k in REPORTED else 'Status from the official site'))
    if UPD.get(k, {}).get('cutoff') or k in DEEP.CUTS: items.append((f'/cut-off/#{slug}', 'Previous cut-offs', 'Year by year'))
    items.append(('/current-affairs/', 'Current affairs', 'Daily, with a quiz'))
    cards = ''.join(f'<a class="sbar-i" href="{u}"><b>{t}</b><span>{d}</span></a>' for u, t, d in items)
    return f'<nav class="sbar" aria-label="{SHORT[k]} information">{cards}</nav>'


def author_line(k):
    d = _dt.date.fromisoformat(CHECKED.get(k, UPDATED_ISO))
    return (f'<div class="byline"><span><b>Prepared by the A2Z Prep team</b> · Dr Kavya M J (MDS) and Shankar M S (MBA, IIM Bangalore)</span>'
            f'<span>Facts last checked <time datetime="{d.isoformat()}">{d.day} {d:%B %Y}</time> ' + checked_against(k) + ' · '
            f'<a href="#sources">Sources</a> · <a href="/about/#how-we-check">How we check</a></span></div>')


def related_exams(k, n=4):
    """Exams a student of this one can also take: the same state's first, then the same body or qualification; never another state's."""
    st = STATE_OF.get(k)
    def score(x): return 4 * bool(st and STATE_OF.get(x) == st) + 2 * (BODY[x] == BODY[k]) + (G[x]['q'] == G[k]['q'])
    L = [x for x in ORDER if x != k and STATE_OF.get(x) in (None, st) and score(x)]
    return sorted(L, key=lambda x: -score(x))[:n]


def build_guides():
    for k in ORDER:
        g, slug = G[k], SLUG[k]
        posts = ''.join(f'<tr><td>{e(p[0])}</td><td>{e(p[1])}</td><td class="r">{e(p[2])}</td><td class="r">{e(p[3])}</td></tr>' for p in g['posts'])
        career = ''.join(f'<div class="step"><div class="box"><b>{e(a)}</b><span>{e(b)}</span></div><span class="arr" aria-hidden="true">→</span></div>' for a, b in g['career'])
        role = ''.join(f'<li>{e(r)}</li>' for r in g['role'])
        sel = ''.join(f'<li>{e(s)}</li>' for s in g['select'])
        phys = f'<p style="margin-top:12px"><b>Physical standards:</b> {e(g["phys"])}</p>' if g.get('phys') else ''
        srcs = ''.join(f'<li><a href="{e(u)}" rel="nofollow noopener" target="_blank">{e(t)}</a></li>' for t, u in g['src'])
        faqs = guide_faqs(k) + DEEP.job(k, globals())[3]
        if LEAN.on(k): faqs = LEAN.guide_faqs(faqs)
        faq_html, faq_ld = faq_block(faqs)
        faq_html = faq_html.replace('<div class="panel faq">', '<div class="panel faq" id="faq">', 1)
        subj_links = f'<a class="chip" href="{prac_url(k)}">{qcount(k)} {SHORT[k]} practice questions</a>' if qcount(k) else ''
        related = related_exams(k)
        d_top, d_pay, d_more, _ = DEEP.job(k, globals())
        rel = ''.join(f'<li><a href="/{SLUG[x]}/">{SHORT[x]}</a> <span class="muted small">– {e(first_sentence(G[x]["about"]))}</span></li>' for x in related)
        rel_html = f'<div class="panel"><h2>Related exams</h2><ul class="clean" style="margin-top:8px">{rel}</ul></div>'
        if LEAN.on(k): rel_html = '' if 'id="compare"' in d_more else f'<p class="small">Related exams: ' + ' · '.join(f'<a href="/{SLUG[x]}/">{SHORT[x]}</a>' for x in related) + '</p>'
        d_toc = DEEP.toc(d_top + d_pay + d_more + 'id="posts"id="faq"') if d_top else ''
        fz, f_tests = FOC.live(FOC.GUIDE.get(k), TODAY_ISO), ''
        if k in FOC.GUIDE:   # the free tests come near the top on these guides
            _m = re.search(r'<div class="panel" id="papers">.*?</table></div></div>', d_more, re.S)
            if _m: f_tests, d_more = _m.group(0), d_more.replace(_m.group(0), '', 1)
        body = f'''<section style="padding-bottom:0"><div class="wrap">
<p class="eyebrow">{e(g['body'])}</p>
<h1>{e(fz['h1']) if fz else SHORT[k] + ': Eligibility, Age Limit, Salary, Posts and Career Path'}</h1>
<p class="lead">{e(g['full'])}. {e(g['about'])}</p>
{prep_bar(k)}{DEEP.update_box(k, globals())}{start_bar(k)}{author_line(k)}{('<p class="small hilink"><a href="/hi/' + SLUG[k] + '/" lang="hi">यह गाइड हिंदी में पढ़ें →</a></p>') if k in HI_KEYS else ''}{('<p class="small hilink"><a href="/ml/kerala-psc-quiz/" lang="ml">മലയാളം ഡെയ്‌ലി ക്വിസും കുറിപ്പുകളും →</a></p>') if k in ('KLDC', 'KLDEG', 'KLSI') else ''}
<div class="facts">
<div class="fact"><small>Qualification</small><b>{ex_qual(k)}</b></div>
<div class="fact"><small>Age (General)</small><b class="num">{agefull(g)}</b></div>
<div class="fact"><small>Starting basic pay</small><b class="num">{pay_range(k)}</b></div>
<div class="fact"><small>Vacancies</small><b class="num">{e(g['vac'])}</b></div></div>
<div class="layout"><div class="stack">
{d_toc}{FOC.last_days(k, globals())}{upbox(k)}{f_tests}{imp_links(k)}{d_top}<div class="panel"><h2>Who should apply for {SHORT[k]}</h2><p style="margin-top:8px">{e(g['who'])}</p></div>
<div class="panel" id="posts"><h2>{SHORT[k]} posts, departments and salary</h2>
<div class="tscroll" style="margin-top:8px"><table><thead><tr><th>Post</th><th>Where you work</th><th class="r">Pay level</th><th class="r">Starting basic pay</th></tr></thead><tbody>{posts}</tbody></table></div>
<p class="muted small" style="margin-top:8px">{'The Agniveer package is fixed. DA and HRA are not added to it, and 30% goes into the exit fund.' if k in AGNIVEER else 'Basic pay at entry on the state government pay scale. Take-home pay is higher once DA, HRA and other allowances are added.' if k in FOC.GUIDE else 'Basic pay at entry: 7th Pay Commission for central jobs, the bipartite settlement for banks, state pay scales for state jobs. Take-home pay is higher once DA, HRA and other allowances are added.'}</p></div>
{d_pay}<div class="panel"><h2>What the job involves</h2><ul class="clean" style="margin-top:8px">{role}</ul></div>
<div class="panel"><h2>{SHORT[k]} career path and promotions</h2><div class="path" style="margin-top:10px">{career}</div><p class="muted" style="margin-top:12px">{e(g['careerNote'])}</p></div>
<div class="panel"><h2>{SHORT[k]} selection process</h2><ol class="clean" style="margin-top:8px">{sel}</ol>{phys}<p style="margin-top:10px"><a href="/{slug}/syllabus/">{SHORT[k]} syllabus, exam pattern and previous year papers →</a></p></div>
{d_more}{guide_share(SHORT[k], f'/{slug}/', k in MOCK_OF)}
{faq_html}
{rel_html}
</div>
<aside class="side">
<div class="panel"><h2 style="font-size:1.1rem;margin-bottom:10px">Eligibility</h2><dl class="list">
<div><dt>Education</dt><dd>{e(g['qual'])}</dd></div>
<div><dt>Age</dt><dd>{(agefull(g) + ' (General). ') if g['age'][1] is not None else ''}{e(g['ageNote'])}</dd></div>
<div><dt>Age relaxation</dt><dd>{e(g.get('relax') or RELAX)}</dd></div>
<div><dt>Nationality</dt><dd>{'Indian citizen, as per the notification.' if k in STATE_OF or k in AGNIVEER else 'Indian citizen (some posts also accept citizens of Nepal or Bhutan, as per the notification).'}</dd></div></dl>
<p style="margin-top:10px"><a href="/eligibility-checker/">Check your eligibility for all exams →</a></p></div>
<div class="panel"><h2 style="font-size:1.1rem">Prepare for free</h2><div class="btns">{f'<a class="btn alt" href="{MOCK_OF[k]}">Free {SHORT[k]} mock test</a>' if k in MOCK_OF else ''}{f'<a class="btn" href="{BOOKS[k]}"{dl(k)}>Free study material</a>' if k in BOOKS else ''}<a class="btn{' ghost' if k in BOOKS else ''}" href="/{slug}/syllabus/">{SHORT[k]} syllabus &amp; pattern</a></div>
<p class="small" style="margin-top:12px">Free tools: <a href="/tools/photo-signature-resizer/">photo and signature resizer</a> · <a href="/tools/negative-marking-calculator/">score calculator</a> · <a href="/tools/cgpa-to-percentage/">CGPA to percentage</a></p>
<p class="muted small" style="margin-top:12px">{qcount(k)} practice questions for {SHORT[k]}, by subject:</p><div class="chips" style="margin-top:8px">{subj_links}</div>{exam_topic_chips(k)}</div>
<div class="panel"><h2 style="font-size:1.1rem">Official information</h2><dl class="list" style="margin-top:8px">
<div><dt>Conducted by</dt><dd>{e(g['body'])}</dd></div><div><dt>How often</dt><dd>{e(g['freq'])}</dd></div><div><dt>Official website</dt><dd class="num">{e(g['site'])}</dd></div></dl>
<p class="muted small" style="margin-top:10px" id="sources">Sources used for this guide:</p><ul class="srcs">{srcs}</ul></div>
</aside></div></div></section>'''
        title = f'{SHORT[k]} {SYEAR.get(k, "2026")}: Eligibility, Age Limit, Salary, Posts | A2Z Prep'
        desc = f'{SHORT[k]} guide: {ex_qual(k)} eligibility, age {agestr(g)}, starting pay {pay_range(k)}, posts, job role, promotions and selection process. Free and updated.'
        if fz: title, desc = fz['title'] + ' | A2Z Prep', fz.get('desc', desc)
        write(f'/{slug}/', page(f'/{slug}/', title, desc, body,
                                crumbs=[('/', 'Home'), ('/exams/', 'Job exams'), (f'/{slug}/', SHORT[k])],
                                jsonld=[faq_ld], nav='/exams/'))


# ---------------------------------------------------------------- SYLLABUS
def official_html(k):
    off = S[k].get('official')
    if not off:
        return ''
    cols = ''.join(f'<div><h3>{e(sj)}</h3><ul class="clean">' + ''.join(f'<li>{e(it)}</li>' for it in its) + '</ul></div>' for sj, its in off.items())
    book = f'<p style="margin-top:10px"><a href="{BOOKS[k]}"{dl(k)}>Every point is covered in the free {SHORT[k]} study material →</a></p>' if k in BOOKS else ''
    return (f'<div class="panel"><h2>{SHORT[k] + " syllabus (as reported)" if k in REPORTED else "Official " + SHORT[k] + " syllabus (as in the notification)"}</h2><div class="grid3" style="margin-top:8px">{cols}</div>{book}'
            f'<p class="muted small" style="margin-top:6px">Source: <a href="{e(S[k]["officialSrc"][1])}" rel="nofollow noopener" target="_blank">{e(S[k]["officialSrc"][0])}</a></p></div>')


def papers_html(k):
    ps, note = G[k].get('papers') or [], G[k].get('papersNote')
    if not ps and not note and k not in MODEL_OF:
        return ''
    li = ''.join(f'<li><a href="{e(u)}" rel="nofollow noopener" target="_blank">{e(t)}</a></li>' for t, u in ps)
    return (f'<div class="panel"><h2>{SHORT[k]} previous year question papers</h2>'
            + (f'<p style="margin-top:6px">Official past papers from the exam body. Solve them under exam conditions to learn which topics repeat.</p><ul class="clean" style="margin-top:8px">{li}</ul>' if ps else '')
            + (f'<p class="small{" muted" if ps else ""}" style="margin-top:6px">{e(note)}</p>' if note else '')
            + (f'<p class="small" style="margin-top:6px"><b>Model papers with answers:</b> {model_links(k)}. These are our own original papers on the {"reported" if k in REPORTED else "official"} pattern, not previous-year papers.</p>' if k in MODEL_OF else '')
            + ('' if ps or k in MODEL_OF else (f'<p class="small" style="margin-top:6px">Practise with the <a href="{MOCK_OF[k]}">free {e(SHORT[k])} mock test</a> instead, set to the real pattern.</p>' if k in MOCK_OF else ''))
            + '</div>')


import lean as LEAN


def build_syllabus():
    for k in ALLX:
        x, slug = S[k], SLUG[k]
        stages = ''
        for st in x['stages']:
            tq, tm = tot(r[1] for r in st['rows']), tot(r[2] for r in st['rows'])
            rows = ''.join(f'<tr><td>{e(r[0])}</td><td class="r">{num(r[1])}</td><td class="r">{num(r[2])}</td></tr>' for r in st['rows'])
            stages += f'''<div class="panel"><h3>{e(st['name'])}</h3><div class="meta"><span>Time: <b>{e(st['time'])}</b></span><span>Negative marking: <b>{e(st['neg'])}</b></span></div>
<div class="tscroll"><table><thead><tr><th>Section</th><th class="r">Questions</th><th class="r">Marks</th></tr></thead><tbody>{rows}</tbody><tfoot><tr><td>Total</td><td class="r">{tq}</td><td class="r">{tm}</td></tr></tfoot></table></div></div>'''
        if x.get('weight'):
            mx = max(r[2] for rows in x['weight'].values() for r in rows)
            w = ''
            for sname, rows in x['weight'].items():
                w += f'<h3 style="margin:14px 0 6px">{e(sname)}</h3><div class="wt">' + ''.join(
                    f'<div class="wrow"><span>{e(r[0])}</span><div class="wtrack"><div class="wfill hi" style="width:{r[2] / mx * 100:.0f}%"></div><div class="wfill" style="width:{r[1] / mx * 100:.0f}%"></div></div><span class="num">{r[1] if r[1] == r[2] else f"{r[1]}–{r[2]}"}</span></div>'
                    for r in rows) + '</div>'
            weight = f'<div class="panel"><h2>How many questions each topic gets</h2><p class="muted small" style="margin-top:4px">{"" if LEAN.on(k) else "Dark bar = usual minimum, light extension = maximum seen in recent papers. "}{e(x["wsrc"])}</p>{LEAN.first_half(k, S) if LEAN.on(k) else ""}{w}</div>'
        else:
            weight = f'<div class="panel"><h2>What the papers focus on</h2><p style="margin-top:8px">{e(x["wsrc"])}</p></div>'
        subs, labels = '', []
        for s in EXSUBJ[k]:
            n = sum(1 for q in Q if q['s'] == s and k in q['ex'])
            tops = ''.join(f'<span>{e(t)}</span>' for t in EXTOP.get((k, s), TOP[s]).split(' · '))
            label = SUBJ_NAME.get(s, s)
            if k in ('GRPD', 'ALP', 'AGNI', 'TECH', 'RRBJE', 'NAVY') and s == 'General Awareness':
                label = 'General Science and General Awareness'
            if k == 'UPAUD':
                label = {'General Awareness': 'Uttar Pradesh General Knowledge', 'Computer': 'Computer and Information Technology'}.get(s, label)
            if k == 'UPTGT':
                label = {'General Awareness': 'General Knowledge and Social Science', 'Physics': 'Science (Physics)', 'Chemistry': 'Science (Chemistry)', 'Biology': 'Biology'}.get(s, label)
            if k == 'RPAPO':
                label = {'Legal Reasoning': 'Criminal Law', 'English': 'General English'}.get(s, label)
            if k == 'MPPC':
                label = {'General Awareness': 'General Knowledge and Science', 'Reasoning': 'Reasoning and Mental Ability', 'Quantitative Aptitude': 'Simple Arithmetic'}.get(s, label)
            if k == 'MPPSC':
                label = {'General Awareness': 'Paper 1: General Studies (India and Madhya Pradesh)', 'Reasoning': 'Paper 2 (GAT): Reasoning, Decision Making and Communication', 'Quantitative Aptitude': 'Paper 2 (GAT): Basic Numeracy and Data Interpretation', 'English': 'Paper 2 (GAT): Comprehension, English and Hindi'}.get(s, label)
            if k == 'RJCET':
                label = {'General Awareness': 'General Knowledge, Rajasthan and Science', 'Reasoning': 'Logical Reasoning', 'Quantitative Aptitude': 'Mathematics', 'English': 'General English', 'Computer': 'Computer Knowledge'}.get(s, label)
            if k == 'MPSCC':
                label = {'General Awareness': 'General Knowledge (History, Geography, Polity, Economy, Science, Current Affairs)', 'Reasoning': 'Intelligence Test', 'Quantitative Aptitude': 'Arithmetic'}.get(s, label)
            if k == 'KLDEG':
                label = {'General Awareness': 'General Knowledge, Kerala GK and Important Acts', 'Reasoning': 'Mental Ability and Reasoning', 'Quantitative Aptitude': 'Simple Arithmetic', 'Computer': 'Basics of Computer', 'English': 'General English'}.get(s, label)
            if k == 'KLSI':
                label = {'Legal Reasoning': 'Special Topic: BNS, BNSS, BSA and IT Act', 'General Awareness': 'General Knowledge, Constitution, RTI and Psychology', 'Computer': 'Special Topic: IT and Cyber Crime', 'Quantitative Aptitude': 'Simple Arithmetic', 'Reasoning': 'Mental Ability and Reasoning', 'English': 'General English'}.get(s, label)
            if k == 'UPPET':
                label = {'Quantitative Aptitude': 'Elementary Arithmetic, Graph and Table Interpretation', 'Reasoning': 'Logic and Reasoning', 'English': 'General English'}.get(s, label)
            if k == 'ESE':
                label = {'General Awareness': 'Current issues and engineering topics', 'Mathematics': 'Engineering Mathematics and Numerical Analysis', 'Reasoning': 'Engineering Aptitude and Logical Reasoning', 'Computer': 'ICT tools in engineering'}.get(s, label)
            if k == 'CAPF':
                label = {'General Awareness': 'Paper I: General Studies (science, history, geography, polity, economy, current events)', 'Quantitative Aptitude': 'Paper I: General Mental Ability (quantitative aptitude)', 'Reasoning': 'Paper I: General Mental Ability (reasoning)', 'English': 'Paper II Part B: comprehension, précis and grammar'}.get(s, label)
            if k in _PC.LABELS:
                label = _PC.LABELS[k].get(s, label)
            if k == 'CAF':
                label = {'Commerce & Accountancy': 'Paper 1: Accounting (concept checks)', 'Legal Reasoning': 'Paper 2: Business Laws (concept checks)', 'General Awareness': 'Paper 4: Business Economics', 'Quantitative Aptitude': 'Paper 3: Business Mathematics and Statistics', 'Reasoning': 'Paper 3: Logical Reasoning'}.get(s, label)
            if k in ('KLDC', 'TNG4', 'BPSC') and s == 'General Awareness':
                label = 'General Knowledge and ' + {'KLDC': 'Kerala', 'TNG4': 'Tamil Nadu', 'BPSC': 'Bihar'}[k] + ' GK'
            if k in PSC_NEW and s == 'General Awareness':
                label = 'General Studies and ' + PSC_NEW[k][3]
            labels.append((label, n))
            subs += f'<div style="margin-top:16px"><h3>{e(label)}</h3><div class="topics">{tops}</div>' + (f'<p style="margin-top:8px"><a href="{prac_url(k)}">Practise {SHORT[k]} {e(label.split(" (")[0] if k == "CAF" else SUBJ_NAME.get(s, s))} questions ({n}) →</a></p>' if n else '') + '</div>'
        first = x['stages'][0]
        faqs = [
            (f'What is the exam pattern of {SHORT[k]}?', '; '.join(f'{st["name"]}: ' + ', '.join(f'{r[0]} ({r[1]} questions)' if r[1] else r[0] for r in st['rows']) for st in x['stages']) + '.'),
            (f'Is there negative marking in {SHORT[k]}?', f'{first["name"]}: {first["neg"]}.' + (f' {x["stages"][1]["name"]}: {x["stages"][1]["neg"]}.' if len(x['stages']) > 1 else '')),
            (f'How long is the {SHORT[k]} exam?', f'{first["name"]}: {first["time"]}.'),
        ]
        faq_html, faq_ld = faq_block(faqs)
        body = f'''<section><div class="wrap stack">
<div><p class="eyebrow">Syllabus and exam pattern</p><h1>{SHORT[k]} Syllabus and Exam Pattern</h1>
<p class="lead">Sections, marks, time, negative marking and the full topic list for {SHORT[k]}, with how many questions each topic usually gets. Eligibility: {e(x['level'])}. <a href="/{slug}/">Read the full {SHORT[k]} guide →</a>{f' · <a href="/{slug}/{UPD_SLUG}/">Admit card, answer key and result →</a>' if k in UPD else ''}</p>
<p class="updated">Last updated {UPDATED}</p></div>
<div class="grid2">{stages}</div>
{weight}
{official_html(k)}{papers_html(k)}<div class="panel"><h2>Complete {SHORT[k]} syllabus by subject</h2>{subs}{f'<p class="muted small" style="margin-top:14px">{e(x["note"])}</p>' if x.get('note') else ''}{f'<p style="margin-top:10px"><a href="{MW.hub(k)}">{SHORT[k]} mains answer writing: {MW.count(k)} questions with model answers →</a></p>' if k in MW.SETS else ''}</div>
{faq_html}
<p class="muted small">Patterns are from the latest notifications and published exam analyses. Always confirm with the official notice before the exam.</p>
</div></section>'''
        if LEAN.on(k):
            _upd = f' · <a href="/{slug}/{UPD_SLUG}/">Admit card, answer key and result →</a>' if k in UPD else ''
            _mw = f'<p style="margin-top:10px"><a href="{MW.hub(k)}">{SHORT[k]} mains answer writing: {MW.count(k)} questions with model answers →</a></p>' if k in MW.SETS else ''
            _pr = LEAN.practice_line(k, globals(), labels) + _mw
            body = f'''<section><div class="wrap stack">
<div><p class="eyebrow">Syllabus and exam pattern</p><h1>{SHORT[k]} Syllabus and Exam Pattern</h1>
<p class="lead">{LEAN.syllabus_lead(k, S, SHORT[k], slug, _upd)}</p>
<p class="updated">Last updated {UPDATED}</p></div>
<div class="grid2">{stages}</div>
{weight}
{official_html(k)}{LEAN.papers(k, globals())}{f'<div class="panel"><h2>Practise {SHORT[k]} by subject</h2>{_pr}</div>' if _pr else ''}
<p class="muted small">Confirm the pattern with the official notice before the exam.</p>
</div></section>'''
        write(f'/{slug}/syllabus/', page(f'/{slug}/syllabus/', f'{SHORT[k]} Syllabus {SYEAR.get(k, "2026")} & Exam Pattern | A2Z Prep',
                                         f'{SHORT[k]} syllabus and exam pattern: questions and marks per section, time, negative marking, full topic list and topic-wise weightage from recent papers. Free practice questions.',
                                         body, crumbs=[('/', 'Home'), ('/syllabus/', 'Syllabus'), (f'/{slug}/syllabus/', f'{SHORT[k]} syllabus')],
                                         jsonld=[] if LEAN.on(k) else [faq_ld], nav='/syllabus/'))
    def _items(ks):
        return ''.join(f'<a href="/{SLUG[k]}/syllabus/">{SHORT[k]} syllabus<span>{sum(len(st["rows"]) for st in S[k]["stages"])} sections</span></a>' for k in ks)
    body = (f'<section><div class="wrap"><h1>Syllabus and Exam Pattern for Every Exam</h1><p class="lead">Pick an exam to see sections, marks, negative marking, the official syllabus, topic weightage and previous papers.</p><p class="updated">Last updated {UPDATED}</p>'
            f'<h2 style="margin-top:24px">Government job exams</h2><div class="toc" style="margin-top:12px">{_items(ORDER)}</div>'
            f'<h2 style="margin-top:24px">Entrance exams after 12th</h2><div class="toc" style="margin-top:12px">{_items(ENT_ORDER)}</div>'
            f'<h2 style="margin-top:24px">Exams after graduation</h2><div class="toc" style="margin-top:12px">{_items(PG_ORDER)}</div>'
            f'<h2 style="margin-top:24px">School entrance exams and olympiads</h2><div class="toc" style="margin-top:12px">{_items(SCH_ORDER)}</div></div></section>')
    write('/syllabus/', page('/syllabus/', 'Syllabus & Exam Pattern for All Exams | A2Z Prep',
                             'Latest syllabus and exam pattern for SSC, RRB, bank, UPSC, CTET, defence and state exams, NEET, JEE, CUET, CLAT, CAT, GATE, UGC NET and more.',
                             body, crumbs=[('/', 'Home'), ('/syllabus/', 'Syllabus')], nav='/syllabus/'))



# ---------------------------------------------------------------- STUDY NOTES (read online)
READER = [  # library chapters: (slug, title, group, source files in tools/books/th)
    ('mathematics', 'Mathematics: Arithmetic and Elementary Maths', 'Mathematics', ['maths_a', 'maths_b']),
    ('advanced-mathematics', 'Advanced Mathematics: Geometry, Mensuration and Trigonometry', 'Mathematics', ['maths_c']),
    ('nda-algebra', 'NDA Mathematics: Algebra', 'Mathematics', ['nda_m1']),
    ('nda-matrices-trigonometry', 'NDA Mathematics: Matrices and Trigonometry', 'Mathematics', ['nda_m2']),
    ('nda-coordinate-geometry-vectors', 'NDA Mathematics: Coordinate Geometry and Vectors', 'Mathematics', ['nda_m3']),
    ('nda-calculus', 'NDA Mathematics: Calculus', 'Mathematics', ['nda_m4']),
    ('nda-statistics-probability', 'NDA Mathematics: Statistics and Probability', 'Mathematics', ['nda_m5']),
    ('ssc-cgl-advanced-maths-tier-2', 'SSC CGL Advanced Mathematics and Tier 2 Additions', 'Mathematics', ['cgl_adv']),
    ('ssc-cgl-statistics-paper-2', 'SSC CGL Paper II: Statistics (JSO)', 'Mathematics', ['cgl_stat']),
    ('ssc-cgl-finance-economics-paper-3', 'SSC CGL Paper III: Finance and Economics (AAO)', 'General Knowledge', ['cgl_fin']),
    ('reasoning', 'General Intelligence and Reasoning', 'Reasoning', ['reasoning']),
    ('non-verbal-reasoning', 'Non-Verbal and Intelligence Reasoning', 'Reasoning', ['reasoning_nv']),
    ('english-language', 'English Language', 'English and Hindi', ['english']),
    ('general-hindi', 'सामान्य हिंदी (General Hindi)', 'English and Hindi', ['hindi']),
    ('history', 'History of India', 'General Knowledge', ['history']),
    ('polity', 'Indian Polity and Governance', 'General Knowledge', ['polity']),
    ('economy', 'Indian Economy', 'General Knowledge', ['economy']),
    ('geography', 'Geography of India and the World', 'General Knowledge', ['ga1', 'ga5']),
    ('neighbours', "India's Neighbouring Countries", 'General Knowledge', ['neighbours']),
    ('static-gk', 'Static GK: Culture, Sports, Awards and Reference', 'General Knowledge', ['ga2', 'ga3', 'ga4', 'ga6']),
    ('current-affairs', 'Current Affairs: A Framework for the Exam', 'General Knowledge', ['current']),
    ('defence', 'Defence Awareness and the SSB Interview', 'General Knowledge', ['defence']),
    ('ssc-gd-special-topics', 'SSC GD Special Topics: Visual Memory and CAPFs', 'General Knowledge', ['gd_extra']),
    ('upsc-polity-constitutional-framework', 'UPSC Polity I: Constitutional Framework', 'UPSC Prelims', ['upsc_pol1']),
    ('upsc-polity-political-system', 'UPSC Polity II: Political System and Government', 'UPSC Prelims', ['upsc_pol2']),
    ('upsc-polity-judiciary-local-government-bodies', 'UPSC Polity III: Judiciary, Local Government and Constitutional Bodies', 'UPSC Prelims', ['upsc_pol3']),
    ('upsc-governance-rights-issues', 'UPSC Polity IV: Governance, Public Policy and Rights Issues', 'UPSC Prelims', ['upsc_pol4']),
    ('upsc-history-ancient-india', 'UPSC History I: Ancient India', 'UPSC Prelims', ['upsc_his1']),
    ('upsc-history-medieval-india', 'UPSC History II: Medieval India', 'UPSC Prelims', ['upsc_his2']),
    ('upsc-history-modern-india-national-movement', 'UPSC History III: Modern India and the National Movement', 'UPSC Prelims', ['upsc_his3']),
    ('upsc-art-and-culture', 'UPSC History IV: Art and Culture', 'UPSC Prelims', ['upsc_his4']),
    ('upsc-geography-physical', 'UPSC Geography I: Physical Geography', 'UPSC Prelims', ['upsc_geo1']),
    ('upsc-geography-of-india', 'UPSC Geography II: Geography of India', 'UPSC Prelims', ['upsc_geo2']),
    ('upsc-geography-world-economic-social', 'UPSC Geography III: World, Economic and Social Geography', 'UPSC Prelims', ['upsc_geo3']),
    ('upsc-economy-macro-money-public-finance', 'UPSC Economy I: Macroeconomics, Money and Public Finance', 'UPSC Prelims', ['upsc_eco1']),
    ('upsc-economy-economic-social-development', 'UPSC Economy II: Economic and Social Development', 'UPSC Prelims', ['upsc_eco2']),
    ('upsc-environment-ecology-biodiversity', 'UPSC Environment I: Ecology and Biodiversity', 'UPSC Prelims', ['upsc_env1']),
    ('upsc-environment-climate-pollution-conventions', 'UPSC Environment II: Climate Change, Pollution and Conventions', 'UPSC Prelims', ['upsc_env2']),
    ('upsc-science-basics', 'UPSC Science I: Physics, Chemistry and Biology Basics', 'UPSC Prelims', ['upsc_sci1']),
    ('upsc-science-technology-in-news', 'UPSC Science II: Science and Technology in the News', 'UPSC Prelims', ['upsc_sci2']),
    ('upsc-current-events-international-relations', 'UPSC Current Events I: International Relations and Organisations', 'UPSC Prelims', ['upsc_ir1']),
    ('upsc-csat-paper-2', 'UPSC CSAT: General Studies Paper II', 'UPSC Prelims', ['upsc_csat1']),
    ('physics-mechanics', 'Physics I: Mechanics', 'Physics, Chemistry and Mathematics (Class 11–12)', ['pcm_phy1']),
    ('physics-matter-heat-waves', 'Physics II: Properties of Matter, Heat, Oscillations and Waves', 'Physics, Chemistry and Mathematics (Class 11–12)', ['pcm_phy2']),
    ('physics-electricity-magnetism', 'Physics III: Electricity and Magnetism', 'Physics, Chemistry and Mathematics (Class 11–12)', ['pcm_phy3']),
    ('physics-optics-modern-electronics', 'Physics IV: Optics, Modern Physics and Electronics', 'Physics, Chemistry and Mathematics (Class 11–12)', ['pcm_phy4']),
    ('chemistry-physical-1', 'Chemistry I: Physical Chemistry, Part 1', 'Physics, Chemistry and Mathematics (Class 11–12)', ['pcm_che1']),
    ('chemistry-physical-2', 'Chemistry II: Physical Chemistry, Part 2', 'Physics, Chemistry and Mathematics (Class 11–12)', ['pcm_che2']),
    ('chemistry-inorganic', 'Chemistry III: Inorganic Chemistry', 'Physics, Chemistry and Mathematics (Class 11–12)', ['pcm_che3']),
    ('chemistry-organic-1', 'Chemistry IV: Organic Chemistry', 'Physics, Chemistry and Mathematics (Class 11–12)', ['pcm_che4']),
    ('chemistry-organic-2', 'Chemistry V: Organic Functional Groups, Biomolecules and Practical Chemistry', 'Physics, Chemistry and Mathematics (Class 11–12)', ['pcm_che5']),
    ('biology-diversity', 'Biology I: Diversity in the Living World', 'Biology (Class 11–12)', ['neet_bio1']),
    ('biology-structure-cell', 'Biology II: Structural Organisation and the Cell', 'Biology (Class 11–12)', ['neet_bio2']),
    ('biology-plant-human-physiology', 'Biology III: Plant Physiology and Human Physiology', 'Biology (Class 11–12)', ['neet_bio3']),
    ('biology-reproduction-genetics-evolution', 'Biology IV: Reproduction, Genetics and Evolution', 'Biology (Class 11–12)', ['neet_bio4']),
    ('biology-human-welfare-biotech-ecology', 'Biology V: Biology in Human Welfare, Biotechnology and Ecology', 'Biology (Class 11–12)', ['neet_bio5']),
    ('maths-algebra', 'Mathematics I: Algebra', 'Physics, Chemistry and Mathematics (Class 11–12)', ['pcm_mat1']),
    ('maths-calculus', 'Mathematics II: Calculus', 'Physics, Chemistry and Mathematics (Class 11–12)', ['pcm_mat2']),
    ('maths-coordinate-geometry-vectors-3d', 'Mathematics III: Coordinate Geometry, Vectors and 3D', 'Physics, Chemistry and Mathematics (Class 11–12)', ['pcm_mat3']),
    ('maths-trigonometry-statistics-probability', 'Mathematics IV: Trigonometry, Statistics and Probability', 'Physics, Chemistry and Mathematics (Class 11–12)', ['pcm_mat4']),
    ('cuet-english-language-test', 'CUET UG English Language Test', 'CUET UG (Class 12 Humanities and Commerce)', ['cuet_lang']),
    ('cuet-general-aptitude-test', 'CUET UG General Aptitude Test', 'CUET UG (Class 12 Humanities and Commerce)', ['cuet_gat']),
    ('economics-microeconomics', 'Economics I: Introductory Microeconomics', 'CUET UG (Class 12 Humanities and Commerce)', ['cuet_eco1']),
    ('economics-macroeconomics-indian-economic-development', 'Economics II: Macroeconomics and Indian Economic Development', 'CUET UG (Class 12 Humanities and Commerce)', ['cuet_eco2']),
    ('business-studies-class-12', 'Business Studies (Class 12)', 'CUET UG (Class 12 Humanities and Commerce)', ['cuet_bst']),
    ('accountancy-class-12', 'Accountancy (Class 12)', 'CUET UG (Class 12 Humanities and Commerce)', ['cuet_acc']),
    ('political-science-contemporary-world-politics', 'Political Science I: Contemporary World Politics', 'CUET UG (Class 12 Humanities and Commerce)', ['cuet_pol1']),
    ('political-science-politics-in-india', 'Political Science II: Politics in India since Independence', 'CUET UG (Class 12 Humanities and Commerce)', ['cuet_pol2']),
    ('history-themes-indian-history-1-2', 'History I: Themes in Indian History, Parts I and II', 'CUET UG (Class 12 Humanities and Commerce)', ['cuet_his1']),
    ('history-themes-indian-history-3', 'History II: Themes in Indian History, Part III', 'CUET UG (Class 12 Humanities and Commerce)', ['cuet_his2']),
    ('geography-human-economic', 'Geography: Human and Economic Geography', 'CUET UG (Class 12 Humanities and Commerce)', ['cuet_geo']),
    ('sociology-class-12', 'Sociology (Class 12)', 'CUET UG (Class 12 Humanities and Commerce)', ['cuet_soc']),
    ('psychology-class-12', 'Psychology (Class 12)', 'CUET UG (Class 12 Humanities and Commerce)', ['cuet_psy']),
    ('ugc-net-paper-1-teaching-research-communication', 'UGC NET Paper I: Teaching, Research, Comprehension, Communication and Mathematical Aptitude', 'UGC NET Paper I (Teaching and Research Aptitude)', ['ugc_p1a']),
    ('ugc-net-paper-1-logic-data-ict-environment-higher-education', 'UGC NET Paper I: Logic, Data, ICT, Environment and Higher Education', 'UGC NET Paper I (Teaching and Research Aptitude)', ['ugc_p1b']),
    ('ctet-child-development', 'CTET Child Development and Pedagogy I: Child Development', 'CTET (Teacher Eligibility)', ['ctet_cdp1']),
    ('ctet-inclusive-education-learning-pedagogy', 'CTET Child Development and Pedagogy II: Inclusive Education, Learning and Pedagogy', 'CTET (Teacher Eligibility)', ['ctet_cdp2']),
    ('ctet-language-pedagogy', 'CTET Language I and II: Comprehension and Pedagogy', 'CTET (Teacher Eligibility)', ['ctet_lang']),
    ('ctet-mathematics-pedagogy', 'CTET Mathematics: Content and Pedagogy', 'CTET (Teacher Eligibility)', ['ctet_math']),
    ('ctet-evs-content-pedagogy', 'CTET Environmental Studies (Paper I): Content and Pedagogy', 'CTET (Teacher Eligibility)', ['ctet_evs']),
    ('ktet-pattern-kerala-pedagogy', 'KTET: Pattern, Categories and Kerala’s Approach to Teaching', 'CTET (Teacher Eligibility)', ['ktet']),
    ('kerala-set-pattern-paper-1', 'Kerala SET: Pattern, Qualifying Marks and Paper I', 'CTET (Teacher Eligibility)', ['kset']),
    ('ctet-science-social-studies-pedagogy', 'CTET Paper II: Science and Social Studies Content and Pedagogy', 'CTET (Teacher Eligibility)', ['ctet_scisst']),
    ('agniveer-special-topics', 'Agniveer Special Topics', 'General Knowledge', ['agn_extra']),
    ('railway-basic-science-engineering', 'Railway ALP and Technician: Basic Science and Engineering', 'Science and Computers', ['rly_eng']),
    ('delhi-police-ssc-mts-special-topics', 'Delhi Police Constable and SSC MTS: Special Topics', 'General Knowledge', ['delhi_gk']),
    ('tamil-nadu-history-culture', 'Tamil Nadu: History, Culture, Heritage and Socio-Political Movements', 'Tamil Nadu (TNPSC)', ['tn_his']),
    ('accounting-auditing-taxation', 'Accounting, Auditing and Taxation', 'Commerce', ['accounts']),
    ('uttar-pradesh-gk', 'Uttar Pradesh: History, Geography, Economy and Culture', 'Uttar Pradesh (UPSSSC, UP Police, UPESSC)', ['up']),
    ('criminal-law-bns-bnss-bsa', 'Criminal Law: BNS, BNSS, BSA and Special Acts', 'Law', ['law']),
    ('madhya-pradesh-gk', 'Madhya Pradesh: History, Geography, Economy and Culture', 'Madhya Pradesh (MP Police, MPESB, MPPSC)', ['mp']),
    ('madhya-pradesh-for-mppsc', 'Madhya Pradesh for MPPSC: History, Geography, Polity, Economy, Tribes and Culture', 'Madhya Pradesh (MP Police, MPESB, MPPSC)', ['mp_psc']),
    ('rajasthan-gk', 'Rajasthan: History, Geography, Polity and Culture', 'Rajasthan (RSSB, RPSC)', ['raj']),
    ('maharashtra-gk', 'Maharashtra: History, Geography, Polity and Economy', 'Maharashtra (MPSC)', ['maha']),
    ('mba-entrance-verbal-reasoning-decision-making', 'MBA Entrance: Verbal Ability, Reasoning Sets, Decision Making and Entrepreneurship', 'MBA Entrance (CAT, XAT, SNAP, CMAT)', ['mba']),
    ('kerala-gk', 'Kerala: History, Renaissance, Geography, Governance and Culture', 'Kerala PSC', ['kerala']),
    ('kerala-psc-si-special-topics', 'Police SI Special Topics: Cyber Law, Cyber Crime and Psychology', 'Kerala PSC', ['police']),
    ('malayalam-for-kerala-psc', 'Malayalam for Kerala PSC', 'Kerala PSC', ['malayalam']),
    ('upsssc-pet-data-interpretation-hindi-passage', 'UPSSSC PET: Graph and Table Interpretation, Hindi Passage and Hindi Authors', 'UPSSSC PET (Uttar Pradesh)', ['pet']),
    ('ese-general-studies-engineering-aptitude', 'UPSC ESE Paper I: General Studies and Engineering Aptitude', 'UPSC ESE', ['ese']),
    ('gate-general-aptitude', 'GATE General Aptitude: Verbal, Quantitative, Analytical and Spatial', 'GATE', ['gate_ga']),
    ('gate-engineering-mathematics', 'GATE Engineering Mathematics: Complete Revision', 'GATE', ['gate_em']),
    ('gate-computer-science-it', 'GATE CS: Computer Science and IT Revision Notes', 'GATE', ['gate_cs']),
    ('gate-electrical-engineering', 'GATE EE: Electrical Engineering Revision Notes', 'GATE', ['gate_ee']),
    ('gate-mechanical-engineering', 'GATE ME: Mechanical Engineering Revision Notes', 'GATE', ['gate_me']),
    ('gate-civil-engineering', 'GATE CE: Civil Engineering Revision Notes', 'GATE', ['gate_ce']),
    ('gate-electronics-communication', 'GATE EC: Electronics and Communication Revision Notes', 'GATE', ['gate_ec']),
    ('cuet-pg-general-paper-coqp11', 'CUET PG General Paper (COQP11)', 'CUET PG', ['cuetpg_gen']),
    ('cuet-pg-management-coqp12', 'CUET PG Management Paper (COQP12)', 'CUET PG', ['cuetpg_mgt']),
    ('cuet-pg-english-laqp01', 'CUET PG English (LAQP01): Literature, Criticism and Language', 'CUET PG', ['cuetpg_eng']),
    ('cuet-pg-commerce-coqp08', 'CUET PG Commerce (COQP08)', 'CUET PG', ['cuetpg_com']),
    ('cuet-pg-mathematics-scqp19', 'CUET PG Mathematics (SCQP19)', 'CUET PG', ['cuetpg_math']),
    ('cuet-pg-computer-science-scqp09', 'CUET PG Computer Science (SCQP09)', 'CUET PG', ['cuetpg_cs']),
    ('bihar-gk', 'Bihar: History, Geography, Economy and Culture', 'Bihar (BPSC)', ['bihar']),
    ('ca-foundation-accounting', 'CA Foundation Paper 1: Accounting', 'CA Foundation', ['ca_acc']),
    ('ca-foundation-business-laws', 'CA Foundation Paper 2: Business Laws', 'CA Foundation', ['ca_law']),
    ('ca-foundation-quantitative-aptitude', 'CA Foundation Paper 3: Quantitative Aptitude', 'CA Foundation', ['ca_qa']),
    ('ca-foundation-business-economics', 'CA Foundation Paper 4: Business Economics', 'CA Foundation', ['ca_eco']),
    ('ca-foundation-business-economics-detailed-notes', 'CA Foundation Paper 4: Business Economics, Detailed Chapter Notes', 'CA Foundation', ['ca_eco_detail']),
    ('ca-foundation-accounting-detailed-notes', 'CA Foundation Paper 1: Accounting, Detailed Chapter Notes', 'CA Foundation', ['ca_acc_detail']),
    ('ca-foundation-business-laws-detailed-notes', 'CA Foundation Paper 2: Business Laws, Detailed Chapter Notes', 'CA Foundation', ['ca_law_detail']),
    ('ca-foundation-quantitative-aptitude-detailed-notes', 'CA Foundation Paper 3: Quantitative Aptitude, Detailed Chapter Notes', 'CA Foundation', ['ca_qa_detail']),
    ('ca-foundation-business-economics-more-units', 'CA Foundation Paper 4: Business Economics, More Units in Depth', 'CA Foundation', ['ca_eco_more']),
    ('ca-foundation-business-laws-model-papers', 'CA Foundation Paper 2: Business Laws Model Papers with Suggested Answers', 'CA Foundation', ['caf_mock_law1', 'caf_mock_law2', 'caf_mock_law3']),
    ('ca-foundation-accounting-mock-test-6', 'CA Foundation Paper 1: Accounting Mock Test 6 with Suggested Answers', 'CA Foundation', ['caf_mock_acc6']),
    ('tamil-nadu-geography-economy-administration', 'Tamil Nadu: Geography, Economy and Administration', 'Tamil Nadu (TNPSC)', ['tn_eco']),
    ('tnpsc-tamil-grammar-vocabulary', 'தமிழ்த் தேர்வு I: இலக்கணம், சொல்வளம், கலைச்சொற்கள் (Tamil Test I)', 'Tamil Nadu (TNPSC)', ['tn_tamil1']),
    ('tnpsc-tamil-writing-literature', 'தமிழ்த் தேர்வு II: எழுதும் திறன், புரிதல், இலக்கியம் (Tamil Test II)', 'Tamil Nadu (TNPSC)', ['tn_tamil2']),
    ('bank-reasoning-puzzles', 'Bank Reasoning I: Puzzles and Seating Arrangement', 'Bank Exams', ['bank_rsn1']),
    ('bank-reasoning-other-types', 'Bank Reasoning II: Inequality, Syllogism, Coding and Other Types', 'Bank Exams', ['bank_rsn2']),
    ('bank-quant-data-interpretation', 'Bank Quantitative Aptitude: Speed Topics and Data Interpretation', 'Bank Exams', ['bank_qnt']),
    ('bank-english', 'Bank English Language', 'Bank Exams', ['bank_eng']),
    ('banking-awareness-system-rbi', 'Banking and Financial Awareness I: The Banking System and the RBI', 'Bank Exams', ['bank_ga1']),
    ('banking-awareness-inclusion-markets', 'Banking and Financial Awareness II: Inclusion, Markets and Institutions', 'Bank Exams', ['bank_ga2']),
    ('bank-static-gk-computer-descriptive', 'Bank Exams: Static GK, Computer Aptitude and Descriptive Writing', 'Bank Exams', ['bank_misc']),
    ('general-science', 'General Science', 'Science and Computers', ['science']),
    ('physics-everyday-devices', 'Physics Behind Everyday Devices', 'Science and Computers', ['physics_plus']),
    ('going-deeper', 'Going Deeper: Concepts Behind the Harder Questions', 'Science and Computers', ['deeper']),
    ('computer-knowledge', 'Computer Knowledge', 'Science and Computers', ['computer']),
    ('uttar-pradesh-in-depth', 'Uttar Pradesh in Depth: History, Culture, Geography and Governance', 'Uttar Pradesh (UPSSSC, UP Police, UPESSC)', ['up_deep']),
    ('hindi-ras-chhand-alankar-sahitya', 'सामान्य हिंदी: रस, छंद, अलंकार और हिंदी साहित्य', 'English and Hindi', ['hindi_deep']),
    ('rrb-je-civil-engineering', 'RRB JE Civil Engineering: Core Concepts', 'RRB JE (Railway Junior Engineer)', ['rrbje_civil']),
    ('rrb-je-mechanical-engineering', 'RRB JE Mechanical Engineering: Core Concepts', 'RRB JE (Railway Junior Engineer)', ['rrbje_mech']),
    ('rrb-je-electrical-engineering', 'RRB JE Electrical Engineering: Core Concepts', 'RRB JE (Railway Junior Engineer)', ['rrbje_elec']),
    ('rrb-je-electronics-engineering', 'RRB JE Electronics Engineering: Core Concepts', 'RRB JE (Railway Junior Engineer)', ['rrbje_ece']),
    ('rrb-je-computer-science-it', 'RRB JE Computer Science and IT: Core Concepts', 'RRB JE (Railway Junior Engineer)', ['rrbje_cs']),
    ('rrb-je-chemical-metallurgical', 'RRB JE Chemical and Metallurgical: Core Concepts', 'RRB JE (Railway Junior Engineer)', ['rrbje_chem']),
    ('rrb-je-environment-pollution-control', 'RRB JE CBT 2: Environment and Pollution Control', 'RRB JE (Railway Junior Engineer)', ['rrbje_env']),
    ('upsc-capf-internal-security-human-rights', 'UPSC CAPF: Internal Security, Human Rights and the Armed Police Forces', 'UPSC CAPF (Assistant Commandants)', ['capf_security']),
    ('upsc-capf-paper-2-essay-comprehension', 'UPSC CAPF Paper II: Essay, Comprehension and Language Skills', 'UPSC CAPF (Assistant Commandants)', ['capf_paper2']),
    ('sainik-school-class-6-mathematics', 'Sainik School Entrance (AISSEE) Class 6: Mathematics', 'Sainik School Entrance (AISSEE), Class 6 and Class 9', ['aissee6_maths']),
    ('sainik-school-class-6-intelligence-english-gk', 'Sainik School Entrance (AISSEE) Class 6: Intelligence, English and General Knowledge', 'Sainik School Entrance (AISSEE), Class 6 and Class 9', ['aissee6_gk']),
    ('sainik-school-class-9-mathematics', 'Sainik School Entrance (AISSEE) Class 9: Mathematics', 'Sainik School Entrance (AISSEE), Class 6 and Class 9', ['aissee9_maths']),
    ('sainik-school-class-9-science', 'Sainik School Entrance (AISSEE) Class 9: General Science', 'Sainik School Entrance (AISSEE), Class 6 and Class 9', ['aissee9_science']),
    ('sainik-school-class-9-social-science-english-intelligence', 'Sainik School Entrance (AISSEE) Class 9: Social Science, English and Intelligence', 'Sainik School Entrance (AISSEE), Class 6 and Class 9', ['aissee9_social']),
    ('rrb-ntpc-past-papers-2027', 'RRB NTPC CBT 1: Past-Paper Trends and Likely Questions', 'Exam Countdown 2027: Past-Paper Trends and Likely Questions', ['ntpc_pyq']),
    ('ssc-gd-past-papers-2027', 'SSC GD Constable: Past-Paper Trends and Likely Questions', 'Exam Countdown 2027: Past-Paper Trends and Likely Questions', ['gd_pyq']),
    ('tnpsc-group-4-past-papers-2027', 'TNPSC Group 4: Past-Paper Trends and Likely Questions', 'Exam Countdown 2027: Past-Paper Trends and Likely Questions', ['tng4_pyq']),
    ('rajasthan-cet-past-papers-2027', 'Rajasthan CET Graduation Level: Past-Paper Trends and Likely Questions', 'Exam Countdown 2027: Past-Paper Trends and Likely Questions', ['rjcet_pyq']),
    ('bpsc-prelims-past-papers-2027', 'BPSC CCE Prelims: Past-Paper Trends and Likely Questions', 'Exam Countdown 2027: Past-Paper Trends and Likely Questions', ['bpsc_pyq']),
    ('jee-main-past-papers-2027', 'JEE Main: Past-Paper Trends and Likely Questions', 'Exam Countdown 2027: Past-Paper Trends and Likely Questions', ['jeem_pyq']),
    ('kerala-psc-si-past-papers-2027', 'Kerala PSC SI Main: Past-Paper Trends and Likely Questions', 'Exam Countdown 2027: Past-Paper Trends and Likely Questions', ['klsi_pyq']),
    ('mpsc-group-c-past-papers-2027', 'MPSC Group C Prelims: Past-Paper Trends and Likely Questions', 'Exam Countdown 2027: Past-Paper Trends and Likely Questions', ['mpscc_pyq']),
    ('ibps-rrb-clerk-mains-past-papers-2027', 'IBPS RRB Office Assistant Mains: Past-Paper Trends and Likely Questions', 'Exam Countdown 2027: Past-Paper Trends and Likely Questions', ['ibpsrrb_pyq']),
    ('upsc-ese-prelims-past-papers-2027', 'UPSC ESE Prelims: Past-Paper Trends and Likely Questions', 'Exam Countdown 2027: Past-Paper Trends and Likely Questions', ['ese_pyq']),
    ('xat-past-papers-2027', 'XAT: Past-Paper Trends and Likely Questions', 'Exam Countdown 2027: Past-Paper Trends and Likely Questions', ['xat_pyq']),
    ('cmat-past-papers-2027', 'CMAT: Past-Paper Trends and Likely Questions', 'Exam Countdown 2027: Past-Paper Trends and Likely Questions', ['cmat_pyq']),
    ('ca-foundation-past-papers-2027', 'CA Foundation: Past-Paper Trends and Likely Questions', 'Exam Countdown 2027: Past-Paper Trends and Likely Questions', ['caf_pyq']),
    ('ca-foundation-papers-1-2-past-papers-2027', 'CA Foundation Papers 1 and 2: Past-Paper Trends and Likely Questions', 'Exam Countdown 2027: Past-Paper Trends and Likely Questions', ['caf_p12_pyq']),
]
READER += TCH.READER
READER += PSU.READER
READER += PS2.READER
READER += _PC.READER
READER += _GX.READER
HINDI_SLUG = {'रस: नौ रस, स्थायी भाव और रस के अंग': 'ras-nau-ras-aur-sthayi-bhav', 'छंद: मात्रिक और वर्णिक छंद, दोहा से सवैया तक': 'chhand-matrik-aur-varnik', 'अलंकार: शब्दालंकार और अर्थालंकार के मानक उदाहरण': 'alankar-shabdalankar-arthalankar', 'हिंदी साहित्य का इतिहास: आदिकाल से आधुनिक काल तक': 'hindi-sahitya-ka-itihas', 'प्रमुख हिंदी रचनाएँ और उनके रचनाकार': 'pramukh-hindi-rachnayen-aur-rachnakar', 'अपठित गद्यांश हल करने की विधि: चरणबद्ध पद्धति और उदाहरण': 'apathit-gadyansh-hal-karne-ki-vidhi',
              'संज्ञा, सर्वनाम, विशेषण और क्रिया': 'sangya-sarvanam-visheshan-kriya', 'लिंग और वचन': 'ling-aur-vachan', 'कारक': 'karak',
              'संधि': 'sandhi', 'समास': 'samas', 'उपसर्ग और प्रत्यय': 'upsarg-aur-pratyay', 'पर्यायवाची शब्द': 'paryayvachi-shabd',
              'विलोम शब्द': 'vilom-shabd', 'तत्सम और तद्भव': 'tatsam-aur-tadbhav', 'मुहावरे और लोकोक्तियाँ': 'muhavare-aur-lokoktiyan',
              'वाक्यांश के लिए एक शब्द': 'vakyansh-ke-liye-ek-shabd', 'वर्तनी और वाक्य शुद्धि': 'vartani-aur-vakya-shuddhi',
              'हिंदी: नियमों का सारांश': 'hindi-niyamon-ka-saransh'}
WEBBOOKS = [  # (slug, title, exams, make_book key)
    ('upsc-prelims', 'UPSC Civil Services Prelims', ['UPSC'], None),
    ('ssc-gd', 'SSC GD Constable', ['GD'], 'GD'),
    ('nda-cds', 'NDA & CDS', ['NDA', 'CDS'], None),
    ('ssc-chsl', 'SSC CHSL', ['CHSL'], 'CHSL'),
    ('rrb-ntpc', 'RRB NTPC', ['NTPC'], 'NTPC'),
    ('agniveer', 'Agniveer: Army, Navy and Air Force', ['AGNI', 'NAVY', 'IAF'], None),
    ('jee-main', 'JEE Main', ['JEEM'], None),
    ('tnpsc-group-4', 'TNPSC Group 4', ['TNG4'], None),
    ('bpsc-cce', 'BPSC CCE Prelims', ['BPSC'], None),
    ('mppsc-state-service', 'MPPSC State Service Prelims', ['MPPSC'], None),
    ('upsc-ese', 'UPSC ESE Prelims Paper I', ['ESE'], None),
    ('gate', 'GATE 2027: General Aptitude, Engineering Mathematics and Branch Papers', ['GATE'], None),
    ('cuet-pg', 'CUET PG 2027: General, Management and Subject Papers', ['CUETPG'], None),
    ('upsc-capf', 'UPSC CAPF Assistant Commandants (Paper I and Paper II)', ['CAPF'], None),
    ('up-police-constable', 'UP Police Constable', ['UPPC'], None),
    ('rrb-je', 'RRB JE (Junior Engineer): CBT 1 and CBT 2', ['RRBJE'], None),
    ('upsssc-pet', 'UPSSSC PET (Preliminary Eligibility Test)', ['UPPET'], None),
    ('kerala-psc', 'Kerala PSC: LDC, Degree Level Assistant and SI', ['KLDEG', 'KLSI', 'KLDC'], None),
    ('mba-entrance', 'MBA Entrance: CAT, XAT, SNAP, CMAT and MAT', ['CAT', 'XAT', 'SNAP', 'CMAT', 'MAT'], None),
    ('mpsc-group-c', 'MPSC Group C Combined Prelims', ['MPSCC'], None),
    ('rajasthan-cet-graduation-level', 'Rajasthan CET (Graduation Level)', ['RJCET'], None),
    ('mp-police-constable', 'MP Police Constable', ['MPPC'], None),
    ('rpsc-apo', 'RPSC Assistant Prosecution Officer (APO)', ['RPAPO'], None),
    ('upessc-tgt', 'UPESSC TGT (Assistant Teacher)', ['UPTGT'], None),
    ('upsssc-auditor', 'UPSSSC Auditor and Assistant Accountant Mains', ['UPAUD'], None),
    ('ca-foundation', 'CA Foundation (All Four Papers)', ['CAF'], None),
    ('railways-mts-delhi-police', 'RRB Group D, ALP, Technician, SSC MTS and Delhi Police', ['GRPD', 'ALP', 'TECH', 'MTS', 'DPC'], None),
    ('neet-ug', 'NEET UG', ['NEET'], None),
    ('cuet-ug', 'CUET UG', ['CUET'], None),
    ('ugc-net-paper-1', 'UGC NET Paper I', ['UGCNET'], None),
    ('ctet', 'CTET Paper I and Paper II', ['CTET'], None),
    ('ktet', 'KTET Categories I to IV', ['KTET'], None),
    ('kerala-set', 'Kerala SET Paper I', ['KSET'], None),
    ('ssc-cgl', 'SSC CGL (with CPO and Selection Post)', ['CGL', 'CPO', 'SELPOST'], None),
    ('bank-exams', 'Bank Exams: IBPS and SBI', ['IBPSCL', 'IBPSPO', 'SBICL', 'SBIPO', 'IBPSRRB'], None),
]
WEBBOOKS += TCH.WEBBOOKS
WEBBOOKS += PSU.WEBBOOKS
WEBBOOKS += PS2.WEBBOOKS
WEBBOOKS += _PC.WEBBOOKS
STUDY = {}

# Chapters written for the common pool (tools/pool/new_study.json): added to the library, and to the
# study book of every exam whose practice set uses one of the chapter's topics (from tools/pool/topics.json).
_NS = os.path.join(TOOLS, 'pool', 'new_study.json')
POOL_STUDY = json.load(open(_NS, encoding='utf-8')) if os.path.exists(_NS) else []
for _c in POOL_STUDY:
    READER.append((_c['slug'], _c['title'], _c['group'], [_c['file']]))


def pool_book_files(bslug):
    """Pool chapters for a study book: those whose topics are used by any exam the book covers."""
    tp = os.path.join(TOOLS, 'pool', 'topics.json')
    if not POOL_STUDY or not os.path.exists(tp):
        return []
    use = {(t['subject'], t['topic']): set(t['exams']) for t in json.load(open(tp, encoding='utf-8'))}
    exams = set(next((w[2] for w in WEBBOOKS if w[0] == bslug), []))
    return [c['file'] for c in POOL_STUDY if c.get('books') and bslug in c['books'] or
            (not c.get('books') and any(use.get(tuple(t), set()) & exams for t in c['topics']))]


def md_tables(text):
    """A table needs a blank line above it, or it shows as raw | signs."""
    return re.sub(r'(?m)^((?![ \t]*\|)[^\n]*\S[^\n]*)\n(?=\|[^\n]*\|[ \t]*\n\|[ :|-]+\|?[ \t]*$)', r'\1\n\n', text)


def _md_split(text):
    """Markdown -> (h1 title or None, intro html, [(section title, html)])."""
    import markdown
    text = md_tables(text)
    h = markdown.markdown(text, extensions=['tables', 'admonition', 'sane_lists'])
    h = h.replace('<table>', '<div class="tw"><table>').replace('</table>', '</table></div>')
    title = None
    m = re.match(r'\s*<h1>(.*?)</h1>', h, re.S)
    if m:
        title, h = html.unescape(m.group(1)), h[m.end():]
    parts = re.split(r'<h2>(.*?)</h2>', h)
    secs = [(html.unescape(re.sub('<.*?>', '', parts[i])), parts[i + 1]) for i in range(1, len(parts), 2)]
    return title, parts[0].strip(), secs


NOTES_OPEN = True   # study notes are open to everyone; False brings back the first part + Google sign-in (sign-in itself stays, for saving progress)
def _split_preview(h, words=90):
    """First top-level blocks (about `words` words) stay open; the rest is for signed-in readers."""
    from bs4 import BeautifulSoup
    soup = BeautifulSoup(h, 'html.parser')
    blocks = [str(x) for x in soup.contents if str(x).strip()]
    pre, n = [], 0
    for b in blocks:
        if pre and n >= words:
            break
        pre.append(b)
        n += len(re.sub('<[^>]+>', ' ', b).split())
    rest = blocks[len(pre):]
    return ''.join(pre), ''.join(rest)


def _plain(h, n=155):
    t = re.sub(r'\s+', ' ', html.unescape(re.sub('<[^>]+>', ' ', h))).strip()
    return t


def _chap_desc(c, ss):
    """Search description of a chapter: what it covers, from its own topic names."""
    names = [re.sub(r'^.*?:\s+', '', s['title']) if ss[0]['title'].split(':')[0] == s['title'].split(':')[0] and ':' in s['title'] else s['title'] for s in ss]
    out = f"{c['title']}, free notes: "
    for i, n in enumerate(names):
        t = out + ('' if i == 0 else ', ') + n
        if len(t) > 150: break
        out = t
    return out.rstrip(' :,') + '.'


def study_desc(s, c):
    lead = f"{s['title']}: free notes in {c['title']}."
    first = _plain(s['html'])
    i = first.find('. ')
    sent = first[:i + 1] if 0 < i < 150 else ''
    if sent and ':' not in sent[:40] and len(lead) + 1 + len(sent) <= 160:
        return lead + ' ' + sent
    return meta_desc(lead + ' Key facts and rules explained simply, with links to practice questions.')


def load_study():
    th = os.path.join(TOOLS, 'books', 'th')
    chapters, by_file, by_head = [], {}, {}
    for slug, title, group, files in READER:
        intro, secs, used = '', [], set()
        for f in files:
            t, ih, ss = _md_split(open(os.path.join(th, f + '.md'), encoding='utf-8').read())
            if ih and not intro:
                intro = ih
            by_file[f] = []
            for st, sh in ss:
                sl = HINDI_SLUG.get(st) or slugify(st) or f's{len(secs) + 1}'
                while sl in used:
                    sl += '-2'
                used.add(sl)
                rec = dict(title=st, html=sh, url=f'/study/{slug}/{sl}/', chap=slug, file=f)
                secs.append(rec)
                by_file[f].append(rec)
                by_head.setdefault(st, rec['url'])
            if t:
                by_head.setdefault(t, f'/study/{slug}/')
        chapters.append(dict(slug=slug, title=title, group=group, intro=intro, secs=secs, files=files))
        by_head.setdefault(title, f'/study/{slug}/')
    STUDY.update(chapters=chapters, by_file=by_file, by_head=by_head)


def _mb():
    import importlib.util as ilu
    spec = ilu.spec_from_file_location('make_book', os.path.join(TOOLS, 'books', 'make_book.py'))
    m = ilu.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


WEB_PARTS = {'kerala-psc': [('Part 1: Kerala General Knowledge and Important Acts', ['kerala']), ('Part 2: History of India', ['history']), ('Part 3: Geography', ['ga1', 'ga5']), ('Part 4: Indian Constitution', ['polity']), ('Part 5: Indian Economy', ['economy']), ('Part 6: Science and Public Health', ['science']), ('Part 7: Basics of Computer', ['computer']), ('Part 8: SI Special Topics: Criminal Law, Cyber Law and Psychology', ['law', 'police']), ('Part 9: Current Affairs', ['current']), ('Part 10: Simple Arithmetic', ['maths_a', 'maths_b']), ('Part 11: Mental Ability and Reasoning', ['reasoning']), ('Part 12: General English', ['english']), ('Part 13: Malayalam', ['malayalam'])],
 'mba-entrance': [('Part 1: Verbal Ability, Reasoning Sets, Decision Making, Ethics and Entrepreneurship', ['mba']), ('Part 2: Reading Comprehension, Para Jumbles and Grammar', ['bank_eng', 'english']), ('Part 3: Data Interpretation and Data Sufficiency', ['bank_qnt']), ('Part 4: Arithmetic', ['maths_a', 'maths_b']), ('Part 5: Geometry, Algebra and Modern Maths', ['maths_c', 'cgl_adv', 'deeper']), ('Part 6: Logical Reasoning and Puzzles', ['reasoning', 'bank_rsn1']), ('Part 7: General Awareness and Current Affairs', ['current', 'ga2', 'ga3'])],
 'mpsc-group-c': [('Part 1: Maharashtra General Knowledge', ['maha']), ('Part 2: History of India', ['history']), ('Part 3: Geography of India', ['ga1', 'ga5']), ('Part 4: Indian Polity', ['polity']), ('Part 5: Indian Economy', ['economy']), ('Part 6: General Science', ['science']), ('Part 7: Current Affairs', ['current']), ('Part 8: Intelligence Test', ['reasoning']), ('Part 9: Arithmetic', ['maths_a', 'maths_b'])],
 'rajasthan-cet-graduation-level': [('Part 1: Rajasthan General Knowledge', ['raj']), ('Part 2: History of India', ['history']), ('Part 3: Geography of India', ['ga1', 'ga5']), ('Part 4: Indian Polity', ['polity']), ('Part 5: Indian Economy', ['economy']), ('Part 6: Science and Technology', ['science']), ('Part 7: Current Affairs', ['current', 'ga6']), ('Part 8: Logical Reasoning', ['reasoning']), ('Part 9: Mathematics', ['maths_a', 'maths_b', 'maths_c']), ('Part 10: Computer Knowledge', ['computer']), ('Part 11: General Hindi', ['hindi']), ('Part 12: General English', ['english'])],
 'mp-police-constable': [('Part 1: Madhya Pradesh General Knowledge', ['mp']), ('Part 2: India: History, Polity and Geography', ['history', 'polity', 'ga1', 'ga5']), ('Part 3: Current Affairs and Static GK', ['current', 'ga2', 'ga3', 'ga6']), ('Part 4: Reasoning', ['reasoning']), ('Part 5: Mental Ability (Non-Verbal Reasoning)', ['reasoning_nv']), ('Part 6: General Science', ['science']), ('Part 7: Simple Arithmetic', ['maths_a', 'maths_b'])],
 'rpsc-apo': [('Part 1: Criminal Law (BNS, BNSS, BSA and special Acts)', ['law']), ('Part 2: General Hindi', ['hindi']), ('Part 3: General English', ['english'])],
 'upessc-tgt': [('Part 1: General Knowledge and Uttar Pradesh', ['up', 'current', 'ga2', 'ga3', 'ga4', 'ga6']), ('Part 2: Social Science (History, Geography, Polity, Economics)', ['history', 'ga1', 'ga5', 'polity', 'economy']), ('Part 3: Hindi', ['hindi']), ('Part 4: English', ['english']), ('Part 5: Mathematics', ['maths_a', 'maths_b', 'maths_c', 'pcm_mat1', 'pcm_mat2', 'pcm_mat3', 'pcm_mat4']), ('Part 6: Science', ['science', 'physics_plus']), ('Part 7: Biology', ['neet_bio1', 'neet_bio2', 'neet_bio3', 'neet_bio4', 'neet_bio5']), ('Part 8: Commerce', ['accounts', 'cuet_acc', 'cuet_bst'])],
 
    'ktet': [('Part 1: KTET Pattern and Kerala’s Approach to Teaching', ['ktet']),
             ('Part 2: Child Development and Pedagogy', ['ctet_cdp1', 'ctet_cdp2']),
             ('Part 3: Language I Malayalam and Language II English', ['malayalam', 'ctet_lang', 'english']),
             ('Part 4: Mathematics', ['ctet_math', 'maths_a', 'maths_b']),
             ('Part 5: Environmental Studies, Science and Social Science', ['ctet_evs', 'ctet_scisst', 'science'])],
    'kerala-set': [('Part 1: SET Pattern and Paper I Guide', ['kset']),
                   ('Part 2: Part A General Knowledge: Kerala', ['kerala']),
                   ('Part 3: Part A General Knowledge: India', ['history', 'polity', 'economy', 'ga1', 'ga5', 'science', 'current']),
                   ('Part 4: Part B Teaching Aptitude', ['ctet_cdp1', 'ctet_cdp2', 'ugc_p1a'])],
    'ctet': [('Part 1: Child Development and Pedagogy', ['ctet_cdp1', 'ctet_cdp2']),
             ('Part 2: Language I and II (English and Hindi)', ['ctet_lang', 'english', 'hindi']),
             ('Part 3: Mathematics', ['ctet_math', 'maths_a', 'maths_b']),
             ('Part 4: Environmental Studies (Paper I)', ['ctet_evs']),
             ('Part 5: Science and Social Studies (Paper II)', ['ctet_scisst', 'science', 'history', 'ga5', 'polity'])],
    'ugc-net-paper-1': [('Part 1: Teaching, Research, Comprehension, Communication and Mathematical Aptitude', ['ugc_p1a']),
                        ('Part 2: Logical Reasoning, Data Interpretation, ICT, Environment and Higher Education', ['ugc_p1b'])],
    'cuet-ug': [('Part 1: English Language Test', ['cuet_lang', 'english']),
                ('Part 2: General Aptitude Test', ['cuet_gat', 'current', 'maths_a', 'maths_b', 'reasoning']),
                ('Part 3: Economics', ['cuet_eco1', 'cuet_eco2']),
                ('Part 4: Business Studies', ['cuet_bst']),
                ('Part 5: Accountancy', ['cuet_acc', 'cgl_fin']),
                ('Part 6: Political Science', ['cuet_pol1', 'cuet_pol2']),
                ('Part 7: History', ['cuet_his1', 'cuet_his2']),
                ('Part 8: Geography', ['cuet_geo', 'ga5']),
                ('Part 9: Sociology', ['cuet_soc']),
                ('Part 10: Psychology', ['cuet_psy']),
                ('Part 11: Physics', ['pcm_phy1', 'pcm_phy2', 'pcm_phy3', 'pcm_phy4']),
                ('Part 12: Chemistry', ['pcm_che1', 'pcm_che2', 'pcm_che3', 'pcm_che4', 'pcm_che5']),
                ('Part 13: Mathematics', ['pcm_mat1', 'pcm_mat2', 'pcm_mat3', 'pcm_mat4']),
                ('Part 14: Biology', ['neet_bio1', 'neet_bio2', 'neet_bio3', 'neet_bio4', 'neet_bio5'])],
    'agniveer': [('Part 1: Mathematics', ['maths_a', 'maths_b', 'maths_c'] + ['pcm_mat1', 'pcm_mat2', 'pcm_mat3', 'pcm_mat4']),
                 ('Part 2: Physics (Class 11–12)', ['pcm_phy1', 'pcm_phy2', 'pcm_phy3', 'pcm_phy4']),
                 ('Part 3: Chemistry (Army Technical, Navy)', ['pcm_che1', 'pcm_che2', 'pcm_che3', 'pcm_che4', 'pcm_che5']),
                 ('Part 4: General Science (Class 10)', ['science', 'physics_plus']),
                 ('Part 5: Reasoning', ['reasoning', 'reasoning_nv']),
                 ('Part 6: English', ['english']),
                 ('Part 7: General Knowledge and Defence', ['history', 'polity', 'ga1', 'ga5', 'ga2', 'ga3', 'ga4', 'ga6', 'current', 'defence', 'agn_extra']),
                 ('Part 8: Computer Basics (Clerk/SKT)', ['computer'])],
    'bank-exams': [('Part 1: Reasoning Ability', ['bank_rsn1', 'bank_rsn2']),
                   ('Part 2: Quantitative Aptitude and Data Interpretation', ['bank_qnt', 'maths_a', 'maths_b']),
                   ('Part 3: English Language', ['bank_eng', 'english']),
                   ('Part 4: Banking, Economy and Financial Awareness', ['bank_ga1', 'bank_ga2']),
                   ('Part 5: Static GK, Computer Aptitude, Descriptive and Interview', ['bank_misc', 'computer'])],
    'ssc-cgl': [('Part 1: Quantitative Aptitude and Mathematical Abilities', ['maths_a', 'maths_b', 'maths_c', 'cgl_adv']),
                ('Part 2: General Intelligence and Reasoning', ['reasoning', 'reasoning_nv']),
                ('Part 3: English Language and Comprehension', ['english']),
                ('Part 4: General Awareness', ['history', 'polity', 'economy', 'ga1', 'ga5', 'neighbours', 'science', 'ga3', 'ga4', 'ga6', 'ga2', 'current', 'upsc_ir1']),
                ('Part 5: Computer Knowledge (Tier 2)', ['computer']),
                ('Part 6: Paper II, Statistics (JSO)', ['cgl_stat']),
                ('Part 7: Paper III, Finance and Economics (AAO)', ['cgl_fin'])],
    'railways-mts-delhi-police': [('Part 1: Mathematics', ['maths_a', 'maths_b']),
                                  ('Part 2: General Intelligence and Reasoning', ['reasoning', 'reasoning_nv']),
                                  ('Part 3: General Science (Class 10)', ['science']),
                                  ('Part 4: General Awareness', ['current', 'ga2', 'ga3', 'ga6', 'history', 'polity', 'economy', 'ga1', 'neighbours']),
                                  ('Part 5: English (SSC MTS)', ['english']),
                                  ('Part 6: Basic Science and Engineering (ALP, Technician)', ['rly_eng']),
                                  ('Part 7: Computers (Technician Grade I, Delhi Police)', ['computer']),
                                  ('Part 8: Delhi Police and SSC MTS Special Topics', ['delhi_gk'])],
    'ca-foundation': [('Part 1: Paper 1, Accounting', ['ca_acc']),
                      ('Part 2: Paper 2, Business Laws', ['ca_law']),
                      ('Part 3: Paper 3, Quantitative Aptitude', ['ca_qa']),
                      ('Part 4: Logical Reasoning (Paper 3)', ['reasoning']),
                      ('Part 5: Paper 4, Business Economics', ['ca_eco']),
                      ('Part 6: Paper 4, Detailed Chapter Notes', ['ca_eco_detail']),
                      ('Part 7: Paper 1, Detailed Chapter Notes', ['ca_acc_detail']),
                      ('Part 8: Paper 2, Detailed Chapter Notes', ['ca_law_detail']),
                      ('Part 9: Paper 3, Detailed Chapter Notes', ['ca_qa_detail']),
                      ('Part 10: Paper 4, More Units in Depth', ['ca_eco_more']),
                      ('Part 11: Papers 1 and 2, Past-Paper Trends and Likely Questions', ['caf_p12_pyq']),
                      ('Part 12: Model Papers with Suggested Answers (Paper 1 Mock 6, Paper 2 Mocks 1 to 3)', ['caf_mock_acc6', 'caf_mock_law1', 'caf_mock_law2', 'caf_mock_law3'])],
    'upsssc-auditor': [('Part 1: Accounting, Auditing, Taxation and Government Accounts', ['accounts']), ('Part 2: Partnership and Company Accounts', ['cuet_acc']), ('Part 3: Computer and Information Technology', ['computer']), ('Part 4: Uttar Pradesh General Knowledge', ['up']), ('Part 5: Current Affairs', ['current'])],
    'upsssc-pet': [('Part 1: Indian History and the National Movement', ['history']),
                   ('Part 2: Geography of India and the World', ['ga1', 'ga5']),
                   ('Part 3: Indian Economy, Constitution and Public Administration', ['economy', 'polity']),
                   ('Part 4: General Science', ['science']),
                   ('Part 5: Elementary Arithmetic', ['maths_a']),
                   ('Part 6: General Hindi', ['hindi']),
                   ('Part 7: General English', ['english']),
                   ('Part 8: Logic and Reasoning', ['reasoning']),
                   ('Part 9: Graph and Table Interpretation, Hindi Passage and Hindi Authors', ['pet']),
                   ('Part 10: Current Affairs and General Awareness', ['current', 'up', 'ga2', 'ga3', 'ga4', 'ga6'])],
    'gate': [('Part 1: General Aptitude (all papers)', ['gate_ga']),
             ('Part 2: Engineering Mathematics', ['gate_em']),
             ('Part 3: Computer Science and IT (CS)', ['gate_cs']),
             ('Part 4: Electrical Engineering (EE)', ['gate_ee']),
             ('Part 5: Mechanical Engineering (ME)', ['gate_me']),
             ('Part 6: Civil Engineering (CE)', ['gate_ce']),
             ('Part 7: Electronics and Communication (EC)', ['gate_ec'])],
    'cuet-pg': [('Part 1: General Paper (COQP11)', ['cuetpg_gen']),
                ('Part 2: Management Paper for MBA (COQP12)', ['cuetpg_mgt']),
                ('Part 3: English (LAQP01)', ['cuetpg_eng']),
                ('Part 4: Commerce (COQP08)', ['cuetpg_com']),
                ('Part 5: Mathematics (SCQP19)', ['cuetpg_math']),
                ('Part 6: Computer Science and IT (SCQP09)', ['cuetpg_cs'])],
    'upsc-ese': [('Part 1: Paper I, Engineering Topics, Mathematics and Ethics', ['ese']),
                 ('Part 2: Logical Reasoning and Analytical Ability', ['reasoning']),
                 ('Part 3: Current Issues of National and International Importance', ['current'])],
    'mppsc-state-service': [('Part 1: Madhya Pradesh Special (History, Geography, Polity, Economy, Tribes, Culture)', ['mp_psc', 'mp']),
                 ('Part 2: Indian History and the National Movement', ['history']),
                 ('Part 3: Geography of India and the World', ['ga1', 'ga5']),
                 ('Part 4: Indian Polity and Economy', ['polity', 'economy']),
                 ('Part 5: Science, Environment and Health', ['science']),
                 ('Part 6: Information and Communication Technology', ['computer']),
                 ('Part 7: Current Affairs', ['current']),
                 ('Part 8: Paper 2, General Aptitude Test', ['upsc_csat1', 'reasoning', 'maths_a'])],
    'bpsc-cce': [('Part 1: Bihar Special (History, Geography, Economy, Polity, Culture)', ['bihar']),
                 ('Part 2: Indian History and the National Movement', ['history']),
                 ('Part 3: Geography of India and the World', ['ga1', 'ga5']),
                 ('Part 4: Indian Polity and Economy', ['polity', 'economy']),
                 ('Part 5: General Science and Environment', ['science']),
                 ('Part 6: Current Affairs', ['current']),
                 ('Part 7: General Mental Ability', ['maths_a', 'reasoning'])],
    'tnpsc-group-4': [('Part 1: தமிழ் தகுதி மற்றும் மதிப்பீட்டுத் தேர்வு (Tamil test)', ['tn_tamil1', 'tn_tamil2']),
                      ('Part 2: Tamil Nadu History, Culture and Movements', ['tn_his']),
                      ('Part 3: Tamil Nadu Geography, Economy and Administration', ['tn_eco']),
                      ('Part 4: Indian History, Polity, Economy and Geography', ['history', 'polity', 'economy', 'ga1', 'ga5']),
                      ('Part 5: General Science', ['science']),
                      ('Part 6: Aptitude and Mental Ability', ['maths_a', 'maths_b', 'reasoning', 'reasoning_nv'])],
    'neet-ug': [('Part 1: Biology (Botany and Zoology)', ['neet_bio1', 'neet_bio2', 'neet_bio3', 'neet_bio4', 'neet_bio5']),
                ('Part 2: Physics', ['pcm_phy1', 'pcm_phy2', 'pcm_phy3', 'pcm_phy4']),
                ('Part 3: Chemistry', ['pcm_che1', 'pcm_che2', 'pcm_che3', 'pcm_che4', 'pcm_che5'])],
    'jee-main': [('Part 1: Physics', ['pcm_phy1', 'pcm_phy2', 'pcm_phy3', 'pcm_phy4']), ('Part 2: Chemistry', ['pcm_che1', 'pcm_che2', 'pcm_che3', 'pcm_che4', 'pcm_che5']), ('Part 3: Mathematics', ['pcm_mat1', 'pcm_mat2', 'pcm_mat3', 'pcm_mat4'])],
    'upsc-prelims': [('Part 1: Indian Polity and Governance', ['upsc_pol1', 'upsc_pol2', 'upsc_pol3', 'upsc_pol4']),
                     ('Part 2: History of India, National Movement, Art and Culture', ['upsc_his1', 'upsc_his2', 'upsc_his3', 'upsc_his4']),
                     ('Part 3: Indian and World Geography', ['upsc_geo1', 'upsc_geo2', 'upsc_geo3']),
                     ('Part 4: Economic and Social Development', ['upsc_eco1', 'upsc_eco2']),
                     ('Part 5: Environment, Ecology and Climate Change', ['upsc_env1', 'upsc_env2']),
                     ('Part 6: General Science and Technology', ['upsc_sci1', 'upsc_sci2']),
                     ('Part 7: Current Events and International Relations', ['upsc_ir1']),
                     ('Part 8: CSAT (Paper II)', ['upsc_csat1'])],
}
WEB_PARTS.update(TCH.WEB_PARTS)
WEB_PARTS.update(PSU.WEB_PARTS)
WEB_PARTS.update(PS2.WEB_PARTS)
WEB_PARTS.update({'up-police-constable': [('Part 1: Uttar Pradesh General Knowledge', ['up', 'up_deep']), ('Part 2: History of India', ['history']), ('Part 3: Geography', ['ga1', 'ga5']), ('Part 4: Polity and Economy (including banking)', ['polity', 'economy']), ('Part 5: Static GK, Awards and Books', ['ga2', 'ga3', 'ga6']), ('Part 6: General Science', ['science']), ('Part 7: Computer Awareness', ['computer']), ('Part 8: Current Affairs', ['current']), ('Part 9: General Hindi', ['hindi', 'hindi_deep']), ('Part 10: Numerical and Mental Ability', ['maths_a', 'maths_b']), ('Part 11: Mental Aptitude, IQ and Reasoning', ['reasoning', 'reasoning_nv'])], 'rrb-je': [('Part 1: Mathematics', ['maths_a', 'maths_b']), ('Part 2: General Intelligence and Reasoning', ['reasoning']), ('Part 3: General Awareness', ['current', 'ga2', 'ga3', 'history', 'polity', 'economy', 'ga1']), ('Part 4: General Science (Class 10)', ['science']), ('Part 5: CBT 2 Technical: Civil Engineering', ['rrbje_civil']), ('Part 6: CBT 2 Technical: Mechanical Engineering', ['rrbje_mech']), ('Part 7: CBT 2 Technical: Electrical Engineering', ['rrbje_elec']), ('Part 8: CBT 2 Technical: Electronics Engineering', ['rrbje_ece']), ('Part 9: CBT 2 Technical: Computer Science and IT', ['rrbje_cs']), ('Part 10: CBT 2 Technical: Chemical and Metallurgical', ['rrbje_chem']), ('Part 11: CBT 2: Basics of Computers and Applications', ['computer']), ('Part 12: CBT 2: Environment and Pollution Control', ['rrbje_env'])], 'upsc-capf': [('Part 1: General Mental Ability', ['reasoning', 'maths_a', 'maths_b']), ('Part 2: General Science', ['science']), ('Part 3: Current Events', ['current']), ('Part 4: Indian Polity, Economy, Internal Security and Human Rights', ['polity', 'economy', 'capf_security']), ('Part 5: History of India and the Freedom Movement', ['history']), ('Part 6: Indian and World Geography', ['ga1', 'ga5']), ('Part 7: Paper II: Essay, Comprehension and Language Skills', ['capf_paper2', 'english'])]})
WEB_SCOPE = {'rrb-je': 'RRB JE CBT 1 and CBT 2 (Civil, Mechanical, Electrical, Electronics, Computer Science and Chemical & Metallurgical branches)', 'upsc-capf': 'UPSC CAPF (Assistant Commandants) Paper I and Paper II', 'kerala-psc': 'Kerala PSC LD Clerk, degree level Assistant main exams and the SI main exam', 'mba-entrance': 'CAT, XAT, SNAP, CMAT and MAT', 'upessc-tgt': 'UPESSC TGT: the general knowledge section and the main subject papers', 'upsc-ese': 'UPSC ESE Prelims Paper I (General Studies and Engineering Aptitude)', 'ca-foundation': 'CA Foundation, all four papers', 'ugc-net-paper-1': 'UGC NET Paper I', 'upsc-prelims': 'UPSC Prelims (GS Paper I and CSAT Paper II)'}
WEB_SCOPE.update(TCH.WEB_SCOPE)
WEB_SCOPE.update(PSU.WEB_SCOPE)
WEB_SCOPE.update(PS2.WEB_SCOPE)
WEB_SECTIONS = {'upessc-tgt': lambda k: not k.startswith('Other'), 'upsc-ese': lambda k: k.startswith('Paper I'), 'ugc-net-paper-1': lambda k: k.startswith('Paper I:'), 'upsc-prelims': lambda k: k.startswith('Prelims')}  # which official syllabus groups the notes cover
WEB_COVER = {'KLSI': {'General knowledge (20): history, geography and economics (3 each), Kerala governance and administration (5), life science and public health (6)': ['Renaissance and Social Reform Movements', 'Travancore and Kochi', 'Geography of Kerala', 'Planning and Reforms', 'Kerala Governance and System of Administration', 'Public Health and Welfare in Kerala', 'Health, Disease and Nutrition'], 'Current affairs (5)': ['Current Affairs Digest: January 2027', 'Current Affairs Digest: December 2026', 'Current Affairs Digest: November 2026', 'Current Affairs Digest: October 2026', 'Current Affairs Digest: September 2026', 'Current Affairs Digest: August 2026', 'Current Affairs Digest: July 2026'], 'Simple arithmetic, mental ability and reasoning (10)': ['Percentage', 'Profit, Loss and Discount', 'Simple and Compound Interest', 'Series: Numbers, Letters and Mixed', 'Analogy', 'Coding and Decoding', 'Blood Relations', 'Direction Sense'], 'General English (10)': ['Verbs, Tenses and Their Uses', 'Active and Passive Voice', 'Direct and Indirect Speech', 'Subject–Verb Agreement', 'Vocabulary: Synonyms and Antonyms', 'Idioms and Phrases'], 'Regional language: Malayalam, Kannada or Tamil (10)': ['Malayalam: Correct Word Forms and Sentence Errors', 'Malayalam: Synonyms and Antonyms', 'Malayalam: Gender, Number and Joining of Words', 'Malayalam: Idioms, Proverbs and Translation', 'Malayalam: Literature Basics'], 'Special topic: Bharatiya Nyaya Sanhita, 2023 (5)': ['Bharatiya Nyaya Sanhita, 2023: General Principles', 'Bharatiya Nyaya Sanhita, 2023: Key Offences'], 'Special topic: Bharatiya Nagarik Suraksha Sanhita, 2023 (5)': ['Bharatiya Nagarik Suraksha Sanhita, 2023: Criminal Procedure'], 'Special topic: Bharatiya Sakshya Adhiniyam, 2023 (5)': ['Bharatiya Sakshya Adhiniyam, 2023: The Law of Evidence'], 'Special topic: Indian Constitution (7)': ['The Preamble', 'Fundamental Rights (Part III, Articles 12–35)', 'Directive Principles and Fundamental Duties', 'Local Government', 'Schedules and Important Amendments', 'Elections and Constitutional Bodies'], 'Special topic: Right to Information Act, 2005 (3)': ['Right to Information Act, 2005: Key Sections'], 'Special topic: Information Technology Act, 2000 (3)': ['Information Technology Act, 2000'], 'Special topic: basics of IT and cyber crime (7)': ['Basics of IT and Cyber Crime', 'Networking and Cyber Security'], 'Special topic: basics of human psychology (10)': ['Basics of Human Psychology']},
 'KLDC': {'History (5)': ['Ancient and Medieval Kerala', 'The Coming of the Europeans', 'Travancore and Kochi', 'Renaissance and Social Reform Movements', 'Kerala after 1956', 'The Gandhian Era, 1915–1947'], 'Geography (5)': ['Geography of Kerala', 'Indian Geography', 'River Systems'], 'Economics (5)': ['Planning and Reforms', 'Government Finance and Taxes', 'Money and Banking'], 'Indian Constitution (5)': ['The Preamble', 'Fundamental Rights (Part III, Articles 12–35)', 'Directive Principles and Fundamental Duties', 'Local Government', 'Schedules and Important Amendments'], 'Kerala: governance and administration (5)': ['Kerala Governance and System of Administration'], 'Life science and public health (6)': ['Public Health and Welfare in Kerala', 'Health, Disease and Nutrition', 'The Human Body: Systems in Brief'], 'Physics (3)': ['Motion, Force and Laws of Motion', 'Work, Energy and Power', 'Light: Reflection and Refraction', 'Sound'], 'Chemistry (3)': ['Structure of the Atom and the Periodic Table', 'Acids, Bases and Salts', 'Metals and Non-metals'], 'Arts, sports, literature and culture (5)': ['Arts, Literature, Culture and Sports of Kerala'], 'Basic computer knowledge (3)': ['Computer Organisation', 'Software and Operating Systems', 'Networking and Cyber Security'], 'Important laws: RTI, consumer protection, women and child protection (5)': ['Important Acts for Kerala PSC', 'Right to Information Act, 2005: Key Sections'], 'National and Kerala current affairs': ['Current Affairs Digest: January 2027', 'Current Affairs Digest: December 2026', 'Current Affairs Digest: November 2026', 'Current Affairs Digest: October 2026', 'Current Affairs Digest: September 2026', 'Current Affairs Digest: August 2026', 'Current Affairs Digest: July 2026'], 'Simple arithmetic (5)': ['Percentage', 'Profit, Loss and Discount', 'Simple and Compound Interest', 'Time and Work', 'Time, Speed and Distance', 'Mensuration: Plane Figures'], 'Mental ability and observation (5)': ['Series: Numbers, Letters and Mixed', 'Analogy', 'Coding and Decoding', 'Blood Relations', 'Direction Sense', 'Clock', 'Calendar'], 'Grammar (5)': ['Verbs, Tenses and Their Uses', 'Active and Passive Voice', 'Direct and Indirect Speech', 'Subject–Verb Agreement'], 'Vocabulary (5)': ['Vocabulary: Synonyms and Antonyms', 'Idioms and Phrases', 'One-Word Substitution', 'Spelling'], 'Malayalam, Kannada or Tamil': ['Malayalam: Correct Word Forms and Sentence Errors', 'Malayalam: Synonyms and Antonyms', 'Malayalam: Gender, Number and Joining of Words', 'Malayalam: Idioms, Proverbs and Translation', 'Malayalam: Literature Basics']},
 'KLDEG': {'History: Kerala, India and the world (5)': ['Ancient and Medieval Kerala', 'The Coming of the Europeans', 'Travancore and Kochi', 'Renaissance and Social Reform Movements', 'Kerala after 1956', 'The Gandhian Era, 1915–1947'], 'Geography: general, India and Kerala (5)': ['Geography of Kerala', 'Indian Geography', 'River Systems'], 'Economics: Indian economy, planning, NITI Aayog, taxes and GST (5)': ['Planning and Reforms', 'Government Finance and Taxes', 'Money and Banking'], 'Indian Constitution (5)': ['The Preamble', 'Fundamental Rights (Part III, Articles 12–35)', 'Directive Principles and Fundamental Duties', 'Local Government', 'Schedules and Important Amendments'], 'Kerala governance and system of administration (10)': ['Kerala Governance and System of Administration'], 'Life science and public health (6)': ['Public Health and Welfare in Kerala', 'Health, Disease and Nutrition', 'The Human Body: Systems in Brief'], 'Physics (3)': ['Motion, Force and Laws of Motion', 'Work, Energy and Power', 'Light: Reflection and Refraction', 'Sound'], 'Chemistry (3)': ['Structure of the Atom and the Periodic Table', 'Acids, Bases and Salts', 'Metals and Non-metals'], 'Arts, sports, literature and culture (5)': ['Arts, Literature, Culture and Sports of Kerala'], 'Basics of computer (3)': ['Computer Organisation', 'Software and Operating Systems', 'Networking and Cyber Security'], 'Important Acts: RTI, right to service, consumer, SC/ST, human rights, senior citizens, disability, transgender, women and children, Lokpal and Lokayukta, tribunals (5)': ['Important Acts for Kerala PSC', 'Right to Information Act, 2005: Key Sections'], 'Current affairs (15)': ['Current Affairs Digest: January 2027', 'Current Affairs Digest: December 2026', 'Current Affairs Digest: November 2026', 'Current Affairs Digest: October 2026', 'Current Affairs Digest: September 2026', 'Current Affairs Digest: August 2026', 'Current Affairs Digest: July 2026'], 'Simple arithmetic (5)': ['Percentage', 'Profit, Loss and Discount', 'Simple and Compound Interest', 'Time and Work', 'Time, Speed and Distance', 'Mensuration: Plane Figures'], 'Mental ability and reasoning (5)': ['Series: Numbers, Letters and Mixed', 'Analogy', 'Coding and Decoding', 'Blood Relations', 'Direction Sense', 'Clock', 'Calendar'], 'General English: grammar (5) and vocabulary (5)': ['Verbs, Tenses and Their Uses', 'Active and Passive Voice', 'Direct and Indirect Speech', 'Subject–Verb Agreement', 'Vocabulary: Synonyms and Antonyms', 'Idioms and Phrases', 'One-Word Substitution', 'Spelling'], 'Regional language: Malayalam, Kannada or Tamil (10)': ['Malayalam: Correct Word Forms and Sentence Errors', 'Malayalam: Synonyms and Antonyms', 'Malayalam: Gender, Number and Joining of Words', 'Malayalam: Idioms, Proverbs and Translation', 'Malayalam: Literature Basics']},
 'CAT': {'Reading comprehension passages': ['Reading Comprehension for MBA Tests', 'Reading Comprehension for Bank Exams'], 'Para summary, para completion, para jumbles, odd sentence out': ['Para Jumbles, Para Summary and Odd Sentence Out', 'Para Jumbles and Sentence Rearrangement'], 'Data interpretation sets (tables, graphs, caselets)': ['Data Interpretation Sets for MBA Tests', 'Data Interpretation: Tables and Bar Graphs', 'Data Interpretation: Line Graphs, Pie Charts and Mixed Graphs'], 'Logical reasoning sets (arrangements, games and tournaments, networks, Venn diagrams)': ['Logical Reasoning Sets for MBA Tests', 'How to Solve Any Puzzle: The Five-Step Method', 'Venn Diagrams (Relationships Between Classes)'], 'Arithmetic': ['Percentage', 'Profit, Loss and Discount', 'Time and Work', 'Time, Speed and Distance'], 'Algebra': ['Algebra for SSC: Identities, Values and Graphs', 'Quadratic Equations and Quantity Comparison'], 'Geometry and mensuration': ['Mensuration: Plane Figures', 'Polygons, Quadrilaterals and Coordinate Geometry for SSC'], 'Number system': ['Number System', 'HCF and LCM'], 'Modern maths: permutations, probability, progressions, logarithms': ['Progressions', 'Statistics and Probability for Tier 2 Mathematics']},
 'XAT': {'Reading comprehension, para-jumbles, critical reasoning, vocabulary and grammar': ['Reading Comprehension for MBA Tests', 'Para Jumbles, Para Summary and Odd Sentence Out', 'Critical Reasoning: Assumptions, Strengthen and Weaken'], 'Business and social case situations': ['XAT Decision Making', 'Decision Making'], 'Arithmetic, algebra, geometry, number system, modern maths, data interpretation': ['Percentage', 'Profit, Loss and Discount', 'Time and Work', 'Time, Speed and Distance', 'Algebra for SSC: Identities, Values and Graphs', 'Quadratic Equations and Quantity Comparison', 'Mensuration: Plane Figures', 'Polygons, Quadrilaterals and Coordinate Geometry for SSC', 'Progressions', 'Statistics and Probability for Tier 2 Mathematics', 'Data Interpretation Sets for MBA Tests'], 'Current affairs and static GK (not counted in the percentile)': ['Current Affairs Digest: January 2027', 'Current Affairs Digest: December 2026', 'Current Affairs Digest: November 2026', 'Static GK']},
 'SNAP': {'Reading comprehension, verbal reasoning and verbal ability': ['Reading Comprehension for MBA Tests', 'Para Jumbles, Para Summary and Odd Sentence Out', 'Vocabulary: Synonyms and Antonyms'], 'Reasoning puzzles, series, coding, relations, arrangements and critical reasoning': ['Logical Reasoning Sets for MBA Tests', 'Critical Reasoning: Assumptions, Strengthen and Weaken', 'Series: Numbers, Letters and Mixed', 'Coding and Decoding', 'Blood Relations'], 'Arithmetic, algebra, geometry, data interpretation and data sufficiency': ['Percentage', 'Profit, Loss and Discount', 'Time and Work', 'Time, Speed and Distance', 'Algebra for SSC: Identities, Values and Graphs', 'Quadratic Equations and Quantity Comparison', 'Mensuration: Plane Figures', 'Polygons, Quadrilaterals and Coordinate Geometry for SSC', 'Data Interpretation Sets for MBA Tests', 'Data Sufficiency in Quantitative Aptitude'], 'Situational questions on integrity, fairness and responsibility (new in 2026)': ['Ethics, Morality and Values for SNAP']},
 'CMAT': {'Quantitative Techniques and Data Interpretation': ['Percentage', 'Profit, Loss and Discount', 'Time and Work', 'Time, Speed and Distance', 'Data Interpretation Sets for MBA Tests', 'Data Interpretation: Tables and Bar Graphs'], 'Logical Reasoning': ['Logical Reasoning Sets for MBA Tests', 'Series: Numbers, Letters and Mixed', 'Coding and Decoding', 'Blood Relations', 'Syllogism'], 'Language Comprehension': ['Reading Comprehension for MBA Tests', 'Para Jumbles and Sentence Rearrangement', 'Vocabulary: Synonyms and Antonyms', 'Idioms and Phrases'], 'General Awareness': ['Current Affairs Digest: January 2027', 'Current Affairs Digest: December 2026', 'Current Affairs Digest: November 2026', 'Static GK', 'Awards and Honours'], 'Innovation and Entrepreneurship': ['Innovation and Entrepreneurship for CMAT']},
 'MPSCC': {'Current events of national and international importance': ['Current Affairs Digest: January 2027', 'Current Affairs Digest: December 2026', 'Current Affairs Digest: November 2026', 'Current Affairs Digest: October 2026', 'Current Affairs Digest: September 2026', 'Current Affairs Digest: August 2026', 'Current Affairs Digest: July 2026'], 'History of India with special reference to Maharashtra': ['History of Maharashtra', 'The National Movement, 1885–1919', 'The Gandhian Era, 1915–1947'], 'Geography of Maharashtra, India and the world: physical, social and economic geography': ['Geography of Maharashtra', 'Indian Geography', 'River Systems'], 'Indian Constitution and administration with reference to Maharashtra: state government, local self-government': ['Polity and Economy of Maharashtra', 'Fundamental Rights (Part III, Articles 12–35)', 'State Government', 'Local Government'], 'Economics: national income, agriculture, industry, money and banking, public finance, planning and the economy of Maharashtra': ['Basic Concepts', 'Money and Banking', 'Government Finance and Taxes', 'Planning and Reforms', 'Polity and Economy of Maharashtra'], 'General science: physics, chemistry, zoology, botany and hygiene': ['Motion, Force and Laws of Motion', 'Acids, Bases and Salts', 'Life Processes', 'Health, Disease and Nutrition'], 'Arithmetic: basic operations, fractions, percentage, average, profit and loss, interest, time and work, time and distance': ['Percentage', 'Average', 'Simple and Compound Interest', 'Time and Work', 'Time, Speed and Distance'], 'Intelligence test: series, coding, analogy, classification, directions, blood relations and calendar': ['Series: Numbers, Letters and Mixed', 'Coding and Decoding', 'Analogy', 'Classification (Odd One Out)', 'Direction Sense', 'Blood Relations', 'Calendar']},
 'RJCET': {'History of India and Rajasthan: important events, reform movements, freedom struggle, Praja Mandals and integration of Rajasthan': ['History of Rajasthan', 'The National Movement, 1885–1919', 'The Gandhian Era, 1915–1947'], 'Art, culture, literature, traditions and heritage of Rajasthan': ['Art, Culture and Heritage of Rajasthan'], 'Geography of India and Rajasthan': ['Geography of Rajasthan', 'Indian Geography', 'River Systems'], 'Indian political system and the polity of Rajasthan': ['Polity and Administration of Rajasthan', 'Fundamental Rights (Part III, Articles 12–35)', 'Parliament', 'Elections and Constitutional Bodies'], 'Economy of India and Rajasthan': ['Economy and Schemes of Rajasthan', 'Basic Concepts', 'Money and Banking', 'Government Finance and Taxes'], 'Science and technology': ['Motion, Force and Laws of Motion', 'Acids, Bases and Salts', 'Health, Disease and Nutrition'], 'Logical reasoning and mathematics': ['Series: Numbers, Letters and Mixed', 'Blood Relations', 'Calendar', 'Clock', 'Percentage', 'Average', 'Mensuration: Plane Figures', 'Elementary Statistics'], 'Current affairs and civic duties': ['Current Affairs Digest: January 2027', 'Current Affairs Digest: December 2026', 'Current Affairs Digest: November 2026', 'Directive Principles and Fundamental Duties'], 'Public health': ['Health, Disease and Nutrition'], 'Computer knowledge': ['Computer Organisation', 'MS Excel in Detail', 'Internet and Email', 'Networking and Cyber Security'], 'General Hindi': ['संधि', 'समास', 'पर्यायवाची शब्द', 'मुहावरे और लोकोक्तियाँ', 'वर्तनी और वाक्य शुद्धि'], 'General English': ['Articles', 'Active and Passive Voice', 'Direct and Indirect Speech', 'One-Word Substitution', 'Idioms and Phrases']},
 'MPPC': {'General knowledge and reasoning (40 questions)': ['Madhya Pradesh at a Glance', 'History of Madhya Pradesh', 'Geography of Madhya Pradesh', 'Economy and Culture of Madhya Pradesh', 'Current Affairs Digest: January 2027', 'Current Affairs Digest: December 2026', 'Coding and Decoding', 'Blood Relations', 'Syllogism'], 'Intellectual ability and mental ability (30 questions)': ['Analogy', 'Series: Numbers, Letters and Mixed', 'Classification (Odd One Out)', 'Figural Analogy, Classification and Series', 'Mirror Images, Water Images, Paper Folding and Embedded Figures', 'Counting Figures'], 'Science and simple arithmetic (30 questions)': ['Motion, Force and Laws of Motion', 'Health, Disease and Nutrition', 'Number System', 'Percentage', 'Average']},
 'RPAPO': {'Bharatiya Nyaya Sanhita, 2023 and Indian Penal Code, 1860': ['Bharatiya Nyaya Sanhita, 2023: General Principles', 'Bharatiya Nyaya Sanhita, 2023: Key Offences'], 'Bharatiya Nagarik Suraksha Sanhita, 2023 and Code of Criminal Procedure, 1973': ['Bharatiya Nagarik Suraksha Sanhita, 2023: Criminal Procedure'], 'Bharatiya Sakshya Adhiniyam, 2023 and Indian Evidence Act, 1872': ['Bharatiya Sakshya Adhiniyam, 2023: The Law of Evidence'], 'SC and ST (Prevention of Atrocities) Act, 1989': ['Special Criminal Laws'], 'Protection of Children from Sexual Offences Act, 2012': ['Special Criminal Laws'], 'Juvenile Justice (Care and Protection of Children) Act, 2015': ['Special Criminal Laws'], 'Probation of Offenders Act, 1958': ['Special Criminal Laws'], 'Arms Act, 1959': ['Special Criminal Laws'], 'Rajasthan Excise Act, 1950': ['Special Criminal Laws'], 'Rajasthan public examination (unfair means) laws, 1992 and 2022': ['Special Criminal Laws'], 'General Hindi (50 marks): grammar, comprehension, letter and report writing, precis and translation': ['संधि', 'समास', 'मुहावरे और लोकोक्तियाँ'], 'General English (50 marks): grammar, comprehension, letter and report writing, precis and translation': ['Parts of Speech', 'Subject–Verb Agreement', 'Active and Passive Voice']},
 'UPTGT': {'General knowledge: Indian history, polity, geography, economy, science, current affairs and Uttar Pradesh': ['Uttar Pradesh at a Glance', 'History of Uttar Pradesh', 'Static GK', 'Current Affairs Digest: January 2027', 'Current Affairs Digest: December 2026', 'Current Affairs Digest: November 2026'], 'Hindi': ['संधि', 'समास', 'उपसर्ग और प्रत्यय'], 'English': ['Parts of Speech', 'Articles', 'Subject–Verb Agreement'], 'Mathematics': ['Number System', 'Matrices and Determinants', 'Quadratic Equations: Roots, Signs and Location'], 'Science (physics, chemistry and biology at graduate level)': ['Motion, Force and Laws of Motion', 'Electricity', 'Health, Disease and Nutrition'], 'Social Science (history, geography, civics and economics)': ['Prehistoric India and the Indus Valley Civilisation', 'Indian Geography', 'Fundamental Rights (Part III, Articles 12–35)', 'Basic Concepts'], 'Biology': ['The Living World and Taxonomy', 'Plant Kingdom', 'Animal Kingdom: Chordates'], 'Commerce': ['Accounting Concepts and Conventions', 'Auditing: Principles and Procedures', 'Nature and Significance of Management']},
 'UPAUD': {'Fundamentals of accounting: concepts, journal, ledger, trial balance and final accounts with adjustments': ['Accounting Concepts and Conventions', 'Journal, Ledger and Trial Balance', 'Final Accounts and Adjustments'], 'Depreciation, provisions and reserves; bank reconciliation statement': ['Depreciation, Provisions and Reserves', 'Bank Reconciliation Statement'], 'Partnership and company accounts; cost accounting basics': ['Partnership Fundamentals: Deed, Capital Accounts and Profit Distribution', 'Accounting for Share Capital', 'Basics of Cost Accounting'], 'Auditing: principles, types, vouching, verification and audit reports': ['Auditing: Principles and Procedures'], 'Taxation: GST and income tax basics': ['GST and Income Tax Basics'], 'Government accounting, UP financial rules and budgeting': ['Government Accounting and Financial Rules'], 'Banking, RTGS, NEFT and e-banking': ['Banking and Digital Payments'], 'Computer fundamentals, MS Office, internet, cyber security and emerging technologies': ['Computer Organisation', 'MS Excel in Detail', 'Internet and Email', 'Networking and Cyber Security'], 'Uttar Pradesh: history, geography, economy, culture, administration and current affairs': ['Uttar Pradesh at a Glance', 'History of Uttar Pradesh', 'Geography of Uttar Pradesh', 'Economy and Agriculture of Uttar Pradesh', 'Culture and Tourism of Uttar Pradesh', 'Administration and Schemes of Uttar Pradesh']},
 'UPPET': {
    'Indian History (5 marks)': ['Prehistoric India and the Indus Valley Civilisation', 'The Mauryan Empire', 'The Gupta Empire', 'The Delhi Sultanate', 'The Mughal Empire', 'The Coming of the Europeans and British Rule'],
    'Indian National Movement (5 marks)': ['The Revolt of 1857', 'The National Movement, 1885–1919', 'The Gandhian Era, 1915–1947'],
    'Geography of India and the world (5 marks)': ['Indian Geography', 'World Geography', 'River Systems'],
    'Indian Economy (5 marks)': ['Basic Concepts', 'Money and Banking', 'Planning and Reforms', 'Government Finance and Taxes'],
    'Indian Constitution and Public Administration (5 marks)': ['Fundamental Rights (Part III, Articles 12–35)', 'Parliament', 'State Government', 'Local Government'],
    'General Science (5 marks)': ['Motion, Force and Laws of Motion', 'Acids, Bases and Salts', 'Life Processes', 'Health, Disease and Nutrition'],
    'Elementary Arithmetic (5 marks)': ['Number System', 'Percentage', 'Average', 'Surds and Indices'],
    'General Hindi (5 marks)': ['संधि', 'विलोम शब्द', 'पर्यायवाची शब्द', 'मुहावरे और लोकोक्तियाँ', 'हिंदी लेखक और उनकी प्रमुख रचनाएँ'],
    'General English (5 marks)': ['Articles', 'Subject–Verb Agreement', 'Vocabulary: Synonyms and Antonyms', 'Active and Passive Voice'],
    'Logic and Reasoning (5 marks)': ['Order and Ranking', 'Blood Relations', 'Calendar', 'Clock', 'Coding and Decoding', 'Statement and Conclusion, Assumption and Course of Action'],
    'Current Affairs (10 marks)': ['Current Affairs Digest: January 2027', 'Current Affairs Digest: December 2026', 'Current Affairs Digest: November 2026', 'Current Affairs Digest: October 2026', 'Current Affairs Digest: September 2026', 'Current Affairs Digest: August 2026', 'Current Affairs Digest: July 2026', 'A Monthly Routine'],
    'General Awareness (10 marks)': ['Static GK', 'States and Union Territories', 'UN and World Organisations', 'Art, Culture and Monuments of India', 'Awards and Honours', 'Important Days Through the Year'],
    'Hindi unseen passage (10 marks)': ['अपठित गद्यांश (Hindi Unseen Passage) for UPSSSC PET'],
    'Graph interpretation (10 marks)': ['Graph Interpretation for UPSSSC PET'],
    'Table interpretation and analysis (10 marks)': ['Table Interpretation for UPSSSC PET']},
 'ESE': {
    'Current issues of national and international importance relating to social, economic and industrial development': ['Current Affairs Digest: January 2027', 'Current Affairs Digest: December 2026', 'Current Affairs Digest: November 2026', 'Current Affairs Digest: October 2026', 'Current Affairs Digest: September 2026', 'Current Affairs Digest: August 2026', 'Current Affairs Digest: July 2026', 'Categories Examiners Use'],
    'Engineering aptitude covering logical reasoning and analytical ability': ['Engineering Aptitude and Analytical Ability', 'Coding and Decoding', 'Seating Arrangement'],
    'Engineering mathematics and numerical analysis': ['Engineering Mathematics for ESE: Linear Algebra and Calculus', 'Engineering Mathematics for ESE: Differential Equations, Probability and Numerical Methods'],
    'General principles of design, drawing and the importance of safety': ['Design, Drawing and Safety'],
    'Standards and quality practices in production, construction, maintenance and services': ['Standards and Quality Practices'],
    'Basics of energy and environment: conservation, environmental pollution and degradation, climate change, environmental impact assessment': ['Energy and Environment for Engineers'],
    'Basics of project management': ['Basics of Project Management'],
    'Basics of material science and engineering': ['Basics of Material Science and Engineering'],
    'Information and communication technology (ICT) based tools and their applications in engineering, such as networking, e-governance and technology-based education': ['ICT and Its Applications in Engineering'],
    'Ethics and values in the engineering profession': ['Ethics and Values in the Engineering Profession']},
 'CAF': {
    'Business Mathematics (40 marks): ratio and proportion, indices and logarithms, equations, linear inequalities, mathematics of finance, permutations and combinations, sequences and series, sets, functions, relations, basics of calculus': ['Ratio, Proportion, Indices and Logarithms', 'Equations, Inequalities and Mathematics of Finance', 'Permutations, Combinations, Sequences and Basic Calculus'],
    'Logical Reasoning (20 marks): number series, coding and decoding, odd man out, direction tests, seating arrangements, blood relations': ['Series: Numbers, Letters and Mixed', 'Coding and Decoding', 'Classification (Odd One Out)', 'Direction Sense', 'Seating Arrangement', 'Blood Relations'],
    'Statistics (40 marks): statistical description of data, sampling, measures of central tendency and dispersion, probability, theoretical distributions, correlation and regression, index numbers': ['Statistics: Data, Central Tendency and Dispersion', 'Statistics: Probability, Distributions, Correlation and Index Numbers'],
    'Introduction to business economics': ['Introduction to Business Economics'], 'Theory of demand and supply': ['Theory of Demand and Supply'], 'Theory of production and cost': ['Theory of Production and Cost'],
    'Price determination in different markets': ['Price Determination in Different Markets'], 'Determination of national income': ['Determination of National Income'], 'Business cycles': ['Business Cycles'],
    'Public finance': ['Public Finance'], 'Money market': ['Money Market'], 'International trade': ['International Trade'], 'Indian economy': ['Indian Economy'],
    'Theoretical framework': ['Theoretical Framework'], 'Accounting process': ['Accounting Process'], 'Bank reconciliation statement': ['Bank Reconciliation Statement'], 'Inventories': ['Inventories'], 'Depreciation and amortisation': ['Depreciation and Amortisation'], 'Bills of exchange and promissory notes': ['Bills of Exchange and Promissory Notes'], 'Preparation of final accounts of sole proprietors': ['Preparation of Final Accounts of Sole Proprietors'], 'Financial statements of not-for-profit organisations': ['Financial Statements of Not-for-Profit Organisations'], 'Accounts from incomplete records': ['Accounts from Incomplete Records'], 'Partnership and LLP accounts': ['Partnership and LLP Accounts'], 'Company accounts': ['Company Accounts'], 'Indian regulatory framework': ['Indian Regulatory Framework'], 'The Indian Contract Act, 1872': ['The Indian Contract Act, 1872'], 'The Sale of Goods Act, 1930': ['The Sale of Goods Act, 1930'], 'The Indian Partnership Act, 1932': ['The Indian Partnership Act, 1932'], 'The Limited Liability Partnership Act, 2008': ['The Limited Liability Partnership Act, 2008'], 'The Companies Act, 2013': ['The Companies Act, 2013'], 'The Negotiable Instruments Act, 1881': ['The Negotiable Instruments Act, 1881']},
 'MPPSC': {
    'Unit 1: History of India (ancient knowledge traditions, administration and society, cultural heritage, reform movements, freedom struggle, integration after independence)': ['Prehistoric India and the Indus Valley Civilisation', 'The Vedic Age', 'Buddhism, Jainism and the Mahajanapadas', 'The Mauryan Empire', 'The Gupta Empire', 'The Delhi Sultanate', 'The Mughal Empire', 'The Coming of the Europeans and British Rule', 'The Revolt of 1857', 'The National Movement, 1885–1919', 'The Gandhian Era, 1915–1947'],
    'Unit 2: History, culture and literature of Madhya Pradesh': ['Ancient Madhya Pradesh: Rock Art, Avanti, Mauryas and Guptas', 'Medieval Madhya Pradesh: From the Paramaras to the Marathas', 'Madhya Pradesh in 1857 and the Freedom Struggle', 'Art, Culture, Literature and Personalities of Madhya Pradesh'],
    'Unit 3: Geography of India (physical features, climate, resources, agriculture, energy, disasters, population)': ['Indian Geography', 'River Systems', 'World Geography', 'Multipurpose Projects and Dams'],
    'Unit 4: Geography of Madhya Pradesh (forests, rivers, climate, soils, minerals, crops, irrigation, energy, industry, population)': ['Geography of Madhya Pradesh: Regions, Soils and Climate', 'Rivers, Lakes, Dams and Projects of Madhya Pradesh', 'Forests, National Parks and Tiger Reserves of Madhya Pradesh', 'Agriculture, Minerals, Energy and Industry of Madhya Pradesh'],
    'Unit 5: Constitution, government and administration of India and Madhya Pradesh': ['Making of the Constitution', 'Fundamental Rights (Part III, Articles 12–35)', 'Parliament', 'State Government', 'Local Government', 'Formation and Administration of Madhya Pradesh'],
    'Unit 6: Economy of India and Madhya Pradesh (schemes, human development, SDGs, institutions, trade)': ['Basic Concepts', 'Money and Banking', 'Government Finance and Taxes', 'Planning and Reforms', 'Economy and Welfare Schemes of Madhya Pradesh'],
    'Unit 7: Science, environment and health': ['Electricity', 'Light: Reflection and Refraction', 'Acids, Bases and Salts', 'Life Processes', 'Health, Disease and Nutrition', 'The Human Body: Systems in Brief', 'Ecology and Environment (Life Science)', 'Conservation: Parks, Reserves and Wetlands'],
    'Unit 8: International, national and Madhya Pradesh current events': ['Current Affairs Digest: January 2027', 'Current Affairs Digest: December 2026', 'Current Affairs Digest: November 2026', 'Current Affairs Digest: October 2026', 'Current Affairs Digest: September 2026', 'Current Affairs Digest: August 2026', 'Current Affairs Digest: July 2026'],
    'Unit 9: Information and communication technology (computers, emerging technology, cyber security, e-governance)': ['Computer Organisation', 'Software and Operating Systems', 'Internet and Email', 'Networking and Cyber Security'],
    'Unit 10: Tribes of Madhya Pradesh: heritage, culture and folk literature': ['Tribes of Madhya Pradesh', 'Art, Culture, Literature and Personalities of Madhya Pradesh'],
    'Paper 2 (GAT): comprehension and communication skills': ['Reading Comprehension for CSAT', 'Interpersonal and Communication Skills'],
    'Paper 2 (GAT): logical reasoning, analytical ability and general mental ability': ['Logical Reasoning and Analytical Ability', 'General Mental Ability'],
    'Paper 2 (GAT): decision making and problem solving': ['Decision Making and Problem Solving'],
    'Paper 2 (GAT): basic numeracy and data interpretation (Class 10 level)': ['Basic Numeracy', 'Data Interpretation and Data Sufficiency'],
    'Paper 2 (GAT): Hindi language comprehension (Class 10 level)': ['अपठित गद्यांश हल करने की विधि: चरणबद्ध पद्धति और उदाहरण']},
 'BPSC': {
    'General Science': ['Motion, Force and Laws of Motion', 'Light: Reflection and Refraction', 'Electricity', 'Acids, Bases and Salts', 'Metals and Non-metals', 'Life Processes', 'Health, Disease and Nutrition', 'The Human Body: Systems in Brief', 'Ecology and Environment (Life Science)', 'Scientists and Discoveries'],
    'Current events of national and international importance': ['Categories Examiners Use', 'A Monthly Routine', 'Current Affairs Digest: January 2027', 'Current Affairs Digest: December 2026', 'Current Affairs Digest: November 2026', 'Current Affairs Digest: October 2026', 'Current Affairs Digest: September 2026', 'Current Affairs Digest: August 2026', 'Current Affairs Digest: July 2026'],
    'History of India and salient features of the history of Bihar': ['Ancient Bihar: Magadha, Mauryas and Guptas', 'Medieval and Early Modern Bihar', 'Prehistoric India and the Indus Valley Civilisation', 'The Vedic Age', 'Buddhism, Jainism and the Mahajanapadas', 'The Mauryan Empire', 'The Gupta Empire', 'The Delhi Sultanate', 'The Mughal Empire', 'The Coming of the Europeans and British Rule'],
    'General geography and geographical divisions of Bihar and its major river systems': ['Geography of Bihar', 'Indian Geography', 'World Geography', 'River Systems', 'Conservation: Parks, Reserves and Wetlands'],
    'Indian polity and economy, and changes in the economy of Bihar since independence': ['Polity and Administration of Bihar', 'Economy of Bihar', 'Making of the Constitution', 'Fundamental Rights (Part III, Articles 12–35)', 'Parliament', 'State Government', 'Local Government', 'Basic Concepts', 'Money and Banking', 'Government Finance and Taxes', 'Planning and Reforms'],
    'Indian national movement and the role played by Bihar in it': ['Bihar in the Freedom Struggle', 'The Revolt of 1857', 'The National Movement, 1885–1919', 'The Gandhian Era, 1915–1947', 'Art, Culture and Heritage of Bihar'],
    'General mental ability': ['Percentage', 'Average', 'Ratio and Proportion', 'Time and Work', 'Series: Numbers, Letters and Mixed', 'Coding and Decoding', 'Blood Relations', 'Direction Sense', 'Syllogism', 'Calendar']},
 'CTET': {'Child development (primary school child / adolescent for Paper II): concepts, principles, heredity and environment, socialisation, Piaget, Kohlberg and Vygotsky': ['CTET: Pattern, Qualifying Marks and How CDP Is Asked', 'Concept and Principles of Development', 'Heredity and Environment', 'Socialisation: Family, Teachers and Peers', "Piaget's Theory of Cognitive Development", "Vygotsky's Socio-cultural Theory", "Kohlberg's Theory of Moral Development", 'Child-Centred and Progressive Education; Other Learning Theorists', 'Intelligence, Language and Thought, and Gender', 'Assessment for Learning: CCE and School-Based Assessment'], 'Concept of inclusive education and children with special needs': ['Inclusive Education: Concept, Laws and Classroom Practice', 'Children with Learning Difficulties, Impairments and Special Abilities'], 'Learning and pedagogy: how children think and learn, motivation, errors, factors in learning': ['How Children Think and Learn; Why Children Fail', "Basic Processes of Teaching and Learning; Children's Learning Strategies", 'Cognition, Emotions, Motivation and Factors in Learning'], 'Language comprehension (unseen prose, poem, discourse)': ['Language Comprehension in CTET: Unseen Prose, Poems and Discourse', 'Reading Comprehension'], 'Pedagogy of language development: learning and acquisition, role of listening and speaking, grammar, challenges in a diverse classroom, evaluation, remedial teaching': ['Language Acquisition and Language Learning', 'Listening, Speaking, Reading and Writing (LSRW)', 'Teaching Grammar, Methods and Approaches', 'Teaching–Learning Materials, Diverse Classrooms, Evaluation and Remedial Teaching', 'हिंदी भाषा शिक्षणशास्त्र: मुख्य बातें (Hindi Language Pedagogy)'], 'Content: geometry, shapes and spatial understanding, numbers, addition and subtraction, multiplication, division, measurement, weight, time, volume, data handling, patterns, money (Paper II: number system, algebra, geometry, mensuration, data handling)': ['CTET Maths Content: Paper I and Paper II Checklists', 'Number System', 'Decimals and Fractions', 'Geometry', 'Mensuration: Plane Figures', 'Mensuration: Solids', 'Elementary Algebra', 'Percentage', 'Data Interpretation'], 'Pedagogical issues: nature of mathematics, place of maths in curriculum, language of maths, community maths, evaluation, diagnostic and remedial teaching': ['Nature of Mathematics and Mathematical Thinking', 'Place of Mathematics in the Curriculum and the Language of Mathematics', 'Community Mathematics, Teaching Methods and Learning Materials', 'Evaluation, Diagnostic and Remedial Teaching in Mathematics'], 'Content: family and friends, food, shelter, water, travel, things we make and do (Paper II: science topics, history, geography, social and political life)': ['EVS Content: Family and Friends (Relationships, Work and Play, Animals, Plants)', 'EVS Content: Food, Shelter, Water, Travel and Things We Make and Do', 'CTET Science and Social Studies: Content Checklists (Classes 6–8)'], 'Pedagogical issues: concept and scope, learning principles, activities, experimentation, CCE, teaching material, problems': ['EVS Pedagogy: Concept, Scope and Approaches', 'EVS Pedagogy: Activities, Experimentation, CCE, Materials and Problems', 'Science Pedagogy: Nature of Science, Aims and Approaches', 'Science Pedagogy: Text Material, Evaluation, Problems and Remedial Teaching', 'Social Studies Pedagogy: Concept, Nature and Approaches', 'Social Studies Pedagogy: Sources, Projects, Evaluation and Problems']}, 'UGCNET': {'Teaching aptitude': ['UGC NET Paper I: Pattern and How the Units Are Asked', 'Teaching: Concept, Objectives and Levels', 'Learner Characteristics and Factors Affecting Teaching', 'Methods of Teaching in Higher Education and Online Platforms', 'Teaching Support Systems and Evaluation in Higher Education'], 'Research aptitude': ['Research: Meaning, Types and Paradigms', 'Research Methods, Steps and Tools', 'Thesis Writing, Referencing Styles and Research Ethics'], 'Comprehension': ['Comprehension in UGC NET Paper I'], 'Communication': ['Communication: Meaning, Types and Models', 'Effective and Classroom Communication; Barriers', 'Mass Media and Society'], 'Mathematical reasoning and aptitude': ['Mathematical Reasoning for UGC NET: Series, Codes and Relationships', 'Mathematical Aptitude for UGC NET: Arithmetic Quick Reference'], 'Logical reasoning': ['Arguments, Categorical Propositions and the Square of Opposition', 'Mood, Figure and Validity of Syllogisms', 'Fallacies, Uses of Language, Connotation and Denotation', 'Deductive and Inductive Reasoning, Analogies and Venn Diagrams', 'Indian Logic: Pramanas, Anumana, Vyapti and Hetvabhasas'], 'Data interpretation': ['Data: Sources, Types and Classification', 'Graphical Representation and Data Interpretation Sets', 'Data and Governance'], 'Information and communication technology (ICT)': ['ICT Terminology and Abbreviations', 'Internet, Intranet, E-mail and Conferencing', 'Digital Initiatives in Higher Education', 'ICT and Governance'], 'People, development and environment': ['Development and Environment: MDGs and SDGs', 'Environmental Pollution, Waste and Health', 'Natural and Energy Resources', 'Natural Hazards and Disaster Management', 'Environmental Laws and International Agreements'], 'Higher education system': ['Higher Learning in Ancient India', 'Evolution of Higher Education after Independence', 'Oriental, Conventional and Non-conventional Learning; Professional and Skill Education', 'Value Education and Environmental Education', 'Higher Education Policies, Governance and Administration']}, 'CUET': {'Reading comprehension: factual, literary and narrative passages': ['CUET English: Pattern and Question Mix', 'Factual, Literary and Narrative Passages', 'Reading Comprehension'], 'Verbal ability, rearranging parts, choosing the correct word, synonyms and antonyms, vocabulary': ['Verbal Ability for CUET: Rearranging Parts and Choosing the Right Word', 'Sentence Rearrangement', 'Vocabulary: Synonyms and Antonyms', 'Idioms and Phrases', 'One-Word Substitution', 'Spotting Errors: A Method', 'Sentence Improvement and Fill in the Blanks', 'Active and Passive Voice', 'Direct and Indirect Speech'], 'Based on the Class 12 NCERT syllabus of each subject, e.g. Physics, Chemistry, Mathematics, Biology, Accountancy, Business Studies, Economics, History, Political Science, Geography, Psychology, Sociology, Computer Science': ['Introduction to Microeconomics: Central Problems and the PPC', 'Consumer Behaviour: Utility, Indifference Curves and the Budget Line', 'Demand and Price Elasticity of Demand', 'Production and Costs: Short-Run and Long-Run', 'The Firm under Perfect Competition and Market Equilibrium', 'National Income Accounting: Circular Flow, GDP and Methods', 'Money, Banking and Money Creation', 'Determination of Income and Employment: Aggregate Demand and the Multiplier', 'Government Budget and the Economy', 'Open Economy Macroeconomics: Balance of Payments and Exchange Rates', 'Indian Economy 1947–1990: Planning, Agriculture, Industry and Trade', 'Economic Reforms since 1991: Liberalisation, Privatisation and Globalisation', 'Current Challenges: Poverty, Human Capital, Rural Development and Employment', 'Development Experience of India: A Comparison with Neighbours', 'Nature and Significance of Management', 'Principles of Management: Fayol and Taylor', 'Business Environment', 'Planning: Features, Process and Types of Plans', 'Organising: Structures, Delegation and Decentralisation', 'Staffing: Recruitment, Selection and Training', 'Directing: Supervision, Motivation, Leadership and Communication', 'Controlling: Process and Relationship with Planning', 'Financial Management: Decisions, Planning and Capital Structure', 'Financial Markets: Money Market, Capital Market and SEBI', 'Marketing Management and the Marketing Mix', 'Consumer Protection', 'Partnership Fundamentals: Deed, Capital Accounts and Profit Distribution', 'Goodwill: Nature and Valuation', 'Change in Profit-Sharing Ratio and Admission of a Partner', 'Retirement and Death of a Partner', 'Dissolution of a Partnership Firm', 'Accounting for Share Capital', 'Issue and Redemption of Debentures', 'Analysis of Financial Statements and Accounting Ratios', 'Computerised Accounting System', 'The Cold War Era and Non-Alignment', 'The End of Bipolarity: Collapse of the Soviet Union', 'New Centres of Power: European Union, ASEAN, China and Japan', 'Contemporary South Asia', 'International Organisations and the United Nations', 'Security in the Contemporary World', 'Environment, Natural Resources and Global Politics', 'Globalisation: Causes, Consequences and Resistance', 'Challenges of Nation Building', 'The Era of One-Party Dominance', 'Politics of Planned Development', "India's External Relations", 'Challenges to and Restoration of the Congress System', 'The Crisis of the Democratic Order: The Emergency', 'Regional Aspirations', 'Recent Developments in Indian Politics', 'Bricks, Beads and Bones: The Harappan Civilisation', 'Kings, Farmers and Towns: Early States and Economies (600 BCE–600 CE)', 'Kinship, Caste and Class: Early Societies', 'Thinkers, Beliefs and Buildings: Buddhism, Jainism and Sanchi', 'Through the Eyes of Travellers', 'Bhakti–Sufi Traditions: Changes in Religious Beliefs', 'An Imperial Capital: Vijayanagara', 'Peasants, Zamindars and the State: Agrarian Society under the Mughals', 'Kings and Chronicles: The Mughal Courts', 'Colonialism and the Countryside: Bengal, the Santhals and the Deccan Riots', 'Rebels and the Raj: The Revolt of 1857 and Its Representations', 'Colonial Cities: Madras, Calcutta and Bombay', 'Mahatma Gandhi and the Nationalist Movement: Sources and Stages', 'Understanding Partition: Politics, Memories and Experiences', 'Framing the Constitution: Debates in the Constituent Assembly', 'Human Geography: Nature, Scope and Approaches', 'World Population: Distribution, Density, Growth and Composition', 'Human Development: Concept and Measurement', 'Primary, Secondary, Tertiary and Quaternary Activities', 'World Transport, Communication and International Trade', 'India: Population, Migration and Human Settlements', 'India: Land Use, Agriculture, Water, Minerals and Energy', 'India: Planning, Transport, Trade and Geographical Issues', 'Demographic Structure of Indian Society', 'Social Institutions: Caste, Tribe and Family', 'The Market as a Social Institution', 'Patterns of Social Inequality and Exclusion', 'The Challenges of Cultural Diversity', 'Structural and Cultural Change in Colonial and Independent India', 'Democracy, Rural Change, Industrial Society and Globalisation', 'Social Movements', 'Variations in Psychological Attributes: Intelligence and Aptitude', 'Self and Personality', 'Meeting Life Challenges: Stress and Coping', 'Psychological Disorders', 'Therapeutic Approaches', 'Attitude and Social Cognition', 'Social Influence and Group Processes', 'Units, Dimensions and Errors', 'Some Basic Concepts: Mole Concept and Stoichiometry', 'The Living World and Taxonomy', 'Sets, Relations and Functions: Types and Counting'], 'General knowledge and current affairs': ['General Knowledge for CUET: What to Prepare', 'Categories Examiners Use', 'A Monthly Routine', 'Current Affairs Digest: January 2027', 'Current Affairs Digest: December 2026', 'Current Affairs Digest: November 2026', 'Current Affairs Digest: October 2026', 'Current Affairs Digest: September 2026', 'Current Affairs Digest: August 2026', 'Current Affairs Digest: July 2026'], 'General mental ability, numerical ability (arithmetic up to Class 8)': ['CUET General Aptitude Test: Pattern and Strategy', 'Percentage', 'Profit, Loss and Discount', 'Simple and Compound Interest', 'Ratio and Proportion', 'Average', 'Problems on Ages', 'Mixture and Alligation', 'Time and Work', 'Time, Speed and Distance'], 'Quantitative reasoning (basic algebra, geometry, mensuration, statistics)': ['Quantitative Reasoning for CUET: Algebra, Geometry, Mensuration and Statistics', 'Elementary Algebra', 'Geometry', 'Mensuration: Plane Figures', 'Mensuration: Solids', 'Elementary Statistics'], 'Logical and analytical reasoning': ['Series: Numbers, Letters and Mixed', 'Coding and Decoding', 'Blood Relations', 'Direction Sense', 'Syllogism', 'Puzzles', 'Statement and Conclusion, Assumption and Course of Action']}, 'GRPD': {'Number system, BODMAS, decimals and fractions': ['Number System', 'Decimals and Fractions', 'Simplification and Approximation'], 'LCM and HCF': ['HCF and LCM'], 'Ratio and proportion, percentages': ['Ratio and Proportion', 'Percentage'], 'Mensuration': ['Mensuration: Plane Figures', 'Mensuration: Solids'], 'Time and work, time and distance': ['Time and Work', 'Time, Speed and Distance', 'Problems on Trains', 'Boats and Streams'], 'Simple and compound interest, profit and loss': ['Simple and Compound Interest', 'Profit, Loss and Discount'], 'Algebra, geometry and trigonometry': ['Elementary Algebra', 'Geometry', 'Trigonometry'], 'Elementary statistics': ['Elementary Statistics'], 'Square root, age calculations, calendar and clock': ['Surds and Indices', 'Problems on Ages', 'Calendar', 'Clock'], 'Pipes and cisterns': ['Pipes and Cisterns'], 'Analogies, alphabetical and number series': ['Analogy', 'Series: Numbers, Letters and Mixed', 'The Alphabet: Positions and Pairs'], 'Coding and decoding, mathematical operations': ['Coding and Decoding', 'Mathematical Operations'], 'Relationships, syllogism, jumbling': ['Blood Relations', 'Syllogism', 'Jumbling: Words and Logical Order'], 'Venn diagrams, data interpretation and sufficiency': ['Venn Diagrams (Relationships Between Classes)', 'Interpretation of Graphs', 'Data Sufficiency'], 'Conclusions and decision making': ['Statement and Conclusion, Assumption and Course of Action', 'Decision Making'], 'Similarities and differences': ['Classification (Odd One Out)'], 'Analytical reasoning, classification, directions': ['Puzzles', 'Classification (Odd One Out)', 'Direction Sense'], 'Statement – arguments and assumptions': ['Statement and Conclusion, Assumption and Course of Action'], 'Physics (Class 10 level)': ['Motion, Force and Laws of Motion', 'Gravitation', 'Work, Energy and Power', 'Heat and Temperature', 'Sound', 'Light: Reflection and Refraction', 'Electricity', 'Magnetism and Electromagnetism', 'Sources of Energy and Modern Physics'], 'Chemistry (Class 10 level)': ['Matter and Its Nature', 'Structure of the Atom and the Periodic Table', 'Chemical Reactions and Equations', 'Acids, Bases and Salts', 'Metals and Non-metals', 'Carbon and Its Compounds', 'Everyday Chemistry and the Environment'], 'Life Sciences (Class 10 level)': ['The Cell', 'Tissues', 'Life Processes', 'Control, Coordination and Reproduction', 'Health, Disease and Nutrition', 'Ecology and Environment (Life Science)'], 'Current affairs in science and technology, sports, culture, personalities, economics, politics and other subjects of importance': ['Categories Examiners Use', 'A Monthly Routine', 'Current Affairs Digest: January 2027', 'Current Affairs Digest: December 2026', 'Current Affairs Digest: November 2026', 'Current Affairs Digest: October 2026', 'Current Affairs Digest: September 2026', 'Current Affairs Digest: August 2026', 'Current Affairs Digest: July 2026', 'Indian Railways GK', 'Games and Sports', 'Science and Technology: Space and Nuclear Programmes', 'Famous Personalities']},
 'ALP': {'Number system, BODMAS, decimals and fractions': ['Number System', 'Decimals and Fractions', 'Simplification and Approximation'], 'LCM and HCF': ['HCF and LCM'], 'Ratio and proportion, percentages': ['Ratio and Proportion', 'Percentage'], 'Mensuration': ['Mensuration: Plane Figures', 'Mensuration: Solids'], 'Time and work, time and distance': ['Time and Work', 'Time, Speed and Distance', 'Problems on Trains', 'Boats and Streams'], 'Simple and compound interest, profit and loss': ['Simple and Compound Interest', 'Profit, Loss and Discount'], 'Algebra, geometry and trigonometry': ['Elementary Algebra', 'Geometry', 'Trigonometry'], 'Elementary statistics': ['Elementary Statistics'], 'Square root, age calculations, calendar and clock': ['Surds and Indices', 'Problems on Ages', 'Calendar', 'Clock'], 'Pipes and cisterns': ['Pipes and Cisterns'], 'Analogies, alphabetical and number series': ['Analogy', 'Series: Numbers, Letters and Mixed', 'The Alphabet: Positions and Pairs'], 'Coding and decoding, mathematical operations': ['Coding and Decoding', 'Mathematical Operations'], 'Relationships, syllogism, jumbling': ['Blood Relations', 'Syllogism', 'Jumbling: Words and Logical Order'], 'Venn diagrams, data interpretation and sufficiency': ['Venn Diagrams (Relationships Between Classes)', 'Interpretation of Graphs', 'Data Sufficiency'], 'Conclusions and decision making': ['Statement and Conclusion, Assumption and Course of Action', 'Decision Making'], 'Similarities and differences': ['Classification (Odd One Out)'], 'Analytical reasoning, classification, directions': ['Puzzles', 'Classification (Odd One Out)', 'Direction Sense'], 'Statement – arguments and assumptions': ['Statement and Conclusion, Assumption and Course of Action'], 'Physics (Class 10 level)': ['Motion, Force and Laws of Motion', 'Gravitation', 'Work, Energy and Power', 'Heat and Temperature', 'Sound', 'Light: Reflection and Refraction', 'Electricity', 'Magnetism and Electromagnetism', 'Sources of Energy and Modern Physics'], 'Chemistry (Class 10 level)': ['Matter and Its Nature', 'Structure of the Atom and the Periodic Table', 'Chemical Reactions and Equations', 'Acids, Bases and Salts', 'Metals and Non-metals', 'Carbon and Its Compounds', 'Everyday Chemistry and the Environment'], 'Life Sciences (Class 10 level)': ['The Cell', 'Tissues', 'Life Processes', 'Control, Coordination and Reproduction', 'Health, Disease and Nutrition', 'Ecology and Environment (Life Science)'], 'Current affairs in science and technology, sports, culture, personalities, economics, politics and other subjects of importance': ['Categories Examiners Use', 'A Monthly Routine', 'Current Affairs Digest: January 2027', 'Current Affairs Digest: December 2026', 'Current Affairs Digest: November 2026', 'Current Affairs Digest: October 2026', 'Current Affairs Digest: September 2026', 'Current Affairs Digest: August 2026', 'Current Affairs Digest: July 2026', 'Indian Railways GK', 'Games and Sports', 'Science and Technology: Space and Nuclear Programmes', 'Famous Personalities'], 'Engineering drawing (projections, views, drawing instruments, lines, geometric figures, symbolic representation)': ['Engineering Drawing Basics'], 'Units, measurements, mass, weight and density': ['Units, Measurement, Mass, Weight and Density'], 'Work, power and energy, speed and velocity, heat and temperature': ['Work, Power, Energy, Speed, Velocity, Heat and Temperature'], 'Basic electricity, levers and simple machines': ['Basic Electricity', 'Levers and Simple Machines'], 'Occupational safety and health, environment education': ['Occupational Safety, Health and Environment Education'], 'IT literacy': ['IT Literacy for Railway Exams'], 'Syllabus of the relevant ITI trade or diploma (qualifying, 35%)': ['IT Literacy for Railway Exams']},
 'TECH': {'Number system, BODMAS, decimals and fractions': ['Number System', 'Decimals and Fractions', 'Simplification and Approximation'], 'LCM and HCF': ['HCF and LCM'], 'Ratio and proportion, percentages': ['Ratio and Proportion', 'Percentage'], 'Mensuration': ['Mensuration: Plane Figures', 'Mensuration: Solids'], 'Time and work, time and distance': ['Time and Work', 'Time, Speed and Distance', 'Problems on Trains', 'Boats and Streams'], 'Simple and compound interest, profit and loss': ['Simple and Compound Interest', 'Profit, Loss and Discount'], 'Algebra, geometry and trigonometry': ['Elementary Algebra', 'Geometry', 'Trigonometry'], 'Elementary statistics': ['Elementary Statistics'], 'Square root, age calculations, calendar and clock': ['Surds and Indices', 'Problems on Ages', 'Calendar', 'Clock'], 'Pipes and cisterns': ['Pipes and Cisterns'], 'Analogies, alphabetical and number series': ['Analogy', 'Series: Numbers, Letters and Mixed', 'The Alphabet: Positions and Pairs'], 'Coding and decoding, mathematical operations': ['Coding and Decoding', 'Mathematical Operations'], 'Relationships, syllogism, jumbling': ['Blood Relations', 'Syllogism', 'Jumbling: Words and Logical Order'], 'Venn diagrams, data interpretation and sufficiency': ['Venn Diagrams (Relationships Between Classes)', 'Interpretation of Graphs', 'Data Sufficiency'], 'Conclusions and decision making': ['Statement and Conclusion, Assumption and Course of Action', 'Decision Making'], 'Similarities and differences': ['Classification (Odd One Out)'], 'Analytical reasoning, classification, directions': ['Puzzles', 'Classification (Odd One Out)', 'Direction Sense'], 'Statement – arguments and assumptions': ['Statement and Conclusion, Assumption and Course of Action'], 'Physics (Class 10 level)': ['Motion, Force and Laws of Motion', 'Gravitation', 'Work, Energy and Power', 'Heat and Temperature', 'Sound', 'Light: Reflection and Refraction', 'Electricity', 'Magnetism and Electromagnetism', 'Sources of Energy and Modern Physics'], 'Chemistry (Class 10 level)': ['Matter and Its Nature', 'Structure of the Atom and the Periodic Table', 'Chemical Reactions and Equations', 'Acids, Bases and Salts', 'Metals and Non-metals', 'Carbon and Its Compounds', 'Everyday Chemistry and the Environment'], 'Life Sciences (Class 10 level)': ['The Cell', 'Tissues', 'Life Processes', 'Control, Coordination and Reproduction', 'Health, Disease and Nutrition', 'Ecology and Environment (Life Science)'], 'Current affairs in science and technology, sports, culture, personalities, economics, politics and other subjects of importance': ['Categories Examiners Use', 'A Monthly Routine', 'Current Affairs Digest: January 2027', 'Current Affairs Digest: December 2026', 'Current Affairs Digest: November 2026', 'Current Affairs Digest: October 2026', 'Current Affairs Digest: September 2026', 'Current Affairs Digest: August 2026', 'Current Affairs Digest: July 2026', 'Indian Railways GK', 'Games and Sports', 'Science and Technology: Space and Nuclear Programmes', 'Famous Personalities'], 'Architecture of computers, input and output devices, storage devices, networking': ['Computer Organisation', 'Networking and Cyber Security'], 'Operating systems, MS Office': ['Software and Operating Systems', 'MS Word in Detail', 'MS Excel in Detail', 'MS PowerPoint and Other Office Programs'], 'Data representation, internet and email, websites and web browsers': ['Computer Organisation', 'Internet and Email'], 'Computer viruses': ['Networking and Cyber Security'], 'Engineering drawing, units, measurements, mass, weight and density': ['Engineering Drawing Basics', 'Units, Measurement, Mass, Weight and Density'], 'Work, power and energy, speed and velocity, heat and temperature': ['Work, Power, Energy, Speed, Velocity, Heat and Temperature'], 'Basic electricity, levers and simple machines': ['Basic Electricity', 'Levers and Simple Machines'], 'Occupational safety and health, environment education, IT literacy': ['Occupational Safety, Health and Environment Education', 'IT Literacy for Railway Exams']},
 'MTS': {'Integers and whole numbers, LCM and HCF': ['Number System', 'HCF and LCM'], 'Decimals, fractions, BODMAS': ['Decimals and Fractions', 'Simplification and Approximation'], 'Percentage, ratio and proportion': ['Percentage', 'Ratio and Proportion'], 'Average, interest, profit and loss, discount': ['Average', 'Simple and Compound Interest', 'Profit, Loss and Discount'], 'Time and work, time and distance': ['Time and Work', 'Time, Speed and Distance', 'Problems on Trains', 'Boats and Streams'], 'Mensuration: area and perimeter of basic figures': ['Mensuration: Plane Figures'], 'Data interpretation: tables and graphs': ['Data Interpretation'], 'Alpha-numeric series, analogy, classification': ['Series: Numbers, Letters and Mixed', 'Analogy', 'Classification (Odd One Out)'], 'Coding and decoding': ['Coding and Decoding'], 'Directions, blood relations, order and ranking': ['Direction Sense', 'Blood Relations', 'Order and Ranking'], 'Puzzles and missing numbers': ['Puzzles', 'Number Series'], 'Venn diagrams': ['Venn Diagrams (Relationships Between Classes)'], 'Non-verbal reasoning: mirror and water images, embedded and counting figures, paper folding': ['Mirror Images, Water Images, Paper Folding and Embedded Figures', 'Counting Figures', 'Pattern Folding, Punched Holes and Figure Completion', 'Embedded and Hidden Figures'], 'Emotional and social intelligence': ['Emotional and Social Intelligence', 'SSC MTS: What Changes at the 10th-Pass Level'], 'General science (Class 10 level)': ['Motion, Force and Laws of Motion', 'Acids, Bases and Salts', 'Life Processes', 'Health, Disease and Nutrition'], 'Current affairs': ['Categories Examiners Use', 'A Monthly Routine', 'Current Affairs Digest: January 2027', 'Current Affairs Digest: December 2026', 'Current Affairs Digest: November 2026', 'Current Affairs Digest: October 2026', 'Current Affairs Digest: September 2026', 'Current Affairs Digest: August 2026', 'Current Affairs Digest: July 2026'], 'Static GK: sports, awards, books, important days': ['Games and Sports', 'Awards and Honours', 'Important Days Through the Year', 'More Books and Authors', 'Delhi Police: Structure and Facts'], 'History, culture, geography and economy of India and neighbours': ['The Vedic Age', 'The Mughal Empire', 'The National Movement, 1885–1919', 'Indian Geography', 'Basic Concepts', 'Money and Banking', 'Borders and Boundary Lines', 'Country Profiles'], 'Indian polity and constitution': ['Making of the Constitution', 'The Preamble', 'Union, States and Citizenship', 'Fundamental Rights (Part III, Articles 12–35)', 'Directive Principles and Fundamental Duties', 'The Union Executive'], 'Vocabulary: synonyms, antonyms, one-word substitution, idioms': ['Vocabulary: Synonyms and Antonyms', 'One-Word Substitution', 'Idioms and Phrases'], 'Grammar: error spotting, fill in the blanks, sentence improvement': ['Spotting Errors: A Method', 'Sentence Improvement and Fill in the Blanks'], 'Sentence structure and spellings': ['Sentence Rearrangement', 'Spelling'], 'Reading comprehension and cloze test': ['Reading Comprehension', 'Cloze Passages']},
 'DPC': {'Current events of national and international importance': ['Categories Examiners Use', 'A Monthly Routine', 'Current Affairs Digest: January 2027', 'Current Affairs Digest: December 2026', 'Current Affairs Digest: November 2026', 'Current Affairs Digest: October 2026', 'Current Affairs Digest: September 2026', 'Current Affairs Digest: August 2026', 'Current Affairs Digest: July 2026'], 'History, geography, polity and economy of India': ['The Vedic Age', 'The National Movement, 1885–1919', 'Indian Geography', 'Making of the Constitution', 'The Preamble', 'Union, States and Citizenship', 'Fundamental Rights (Part III, Articles 12–35)', 'Basic Concepts', 'Money and Banking', 'Delhi GK: History, Geography and Administration'], 'General science and environment': ['Motion, Force and Laws of Motion', 'Acids, Bases and Salts', 'Health, Disease and Nutrition', 'Ecology and Environment (Life Science)', 'Environment'], 'Static GK: sports, awards, books, important days': ['Games and Sports', 'Awards and Honours', 'Important Days Through the Year', 'More Books and Authors', 'Delhi Police: Structure and Facts'], 'Analogies, classification, series, coding-decoding': ['Analogy', 'Classification (Odd One Out)', 'Series: Numbers, Letters and Mixed', 'Coding and Decoding'], 'Figure series, mirror and water images, cubes and dice, embedded figures': ['Figural Analogy, Classification and Series', 'Embedded and Hidden Figures', 'Mirror Images, Water Images, Paper Folding and Embedded Figures', 'Cubes and Dice'], 'Seating arrangement, blood relations, syllogism': ['Seating Arrangement', 'Blood Relations', 'Syllogism'], 'Mathematical operations, Venn diagrams': ['Mathematical Operations', 'Venn Diagrams (Relationships Between Classes)'], 'Number system, LCM and HCF, simplification': ['Number System', 'HCF and LCM', 'Simplification and Approximation'], 'Percentage, profit and loss, discount, interest': ['Percentage', 'Profit, Loss and Discount', 'Simple and Compound Interest'], 'Ratio, average, time and work, time and distance': ['Ratio and Proportion', 'Average', 'Time and Work', 'Time, Speed and Distance'], 'Mensuration': ['Mensuration: Plane Figures', 'Mensuration: Solids'], 'MS Excel (charts, formulas, shortcuts)': ['MS Excel in Detail', 'Common Keyboard Shortcuts'], 'MS Word': ['MS Word in Detail'], 'Communication: email, internet, web browsers': ['Internet and Email'], 'Networking, input and output devices': ['Networking and Cyber Security', 'Computer Organisation']},
 'TNG4': {'General science (5)': ['Motion, Force and Laws of Motion', 'Electricity', 'Acids, Bases and Salts', 'Health, Disease and Nutrition', 'The Human Body: Systems in Brief', 'Ecology and Environment (Life Science)'], 'Geography (5)': ['Geography of Tamil Nadu', 'Indian Geography', 'World Geography', 'River Systems'], 'Indian history, culture and national movement (10)': ['Prehistoric India and the Indus Valley Civilisation', 'The Vedic Age', 'Buddhism, Jainism and the Mahajanapadas', 'The Mauryan Empire', 'From the Mauryas to the Guptas', 'The Gupta Empire', 'Early Medieval South India: The Cholas', 'The Delhi Sultanate', 'The Mughal Empire', 'The Coming of the Europeans and British Rule', 'The Revolt of 1857', 'The National Movement, 1885–1919', 'The Gandhian Era, 1915–1947', 'Governors-General and Viceroys', 'Slogans and Who Gave Them', 'Dynasties, Founders and Capitals'], 'Indian polity (15)': ['Making of the Constitution', 'The Preamble', 'Union, States and Citizenship', 'Fundamental Rights (Part III, Articles 12–35)', 'Directive Principles and Fundamental Duties', 'The Union Executive', 'Parliament', 'The Judiciary', 'State Government', 'Local Government', 'Elections and Constitutional Bodies', 'Emergency Provisions', 'Schedules and Important Amendments', 'Important Articles at a Glance'], 'Indian economy and Tamil Nadu administration (20)': ['Basic Concepts', 'Money and Banking', 'Government Finance and Taxes', 'Planning and Reforms', 'Government Schemes: Economic and Social', 'Tamil Nadu Economy', 'Welfare Schemes of Tamil Nadu', 'Social Justice and Reservation in Tamil Nadu', 'Administration and Local Government in Tamil Nadu', 'E-Governance and Public Services in Tamil Nadu'], 'Tamil Nadu history, culture, heritage and socio-political movements (20)': ['Sangam Age: Kingdoms, Society and Literature', 'Thirukkural and Tiruvalluvar', 'Pallavas, Cholas and Pandyas', 'Bhakti Movement and Religious Literature in Tamil Nadu', 'Tamil Nadu in the Freedom Struggle', 'Social Reform: Justice Party, Self-Respect and Dravidian Movements', 'Tamil Literature, Scholars and Cultural Heritage'], 'Aptitude: simplification, percentage, HCF and LCM, ratio, SI and CI, area, volume, time and work (15)': ['Simplification and Approximation', 'Percentage', 'HCF and LCM', 'Ratio and Proportion', 'Simple and Compound Interest', 'Time and Work', 'Mensuration: Plane Figures', 'Mensuration: Solids'], 'Reasoning: logical reasoning, puzzles, dice, visual and alphanumeric reasoning, number series (10)': ['Puzzles', 'Cubes and Dice', 'Series: Numbers, Letters and Mixed', 'Statement and Conclusion, Assumption and Course of Action', 'The Alphabet: Positions and Pairs', 'Figural Analogy, Classification and Series', 'Number Series'], 'Grammar (25)': ['எழுத்து இலக்கணம் (Tamil Grammar: Letters)', 'சொல் இலக்கணம்: பெயர், வினை, வேற்றுமை (Grammar: Words and Cases)', 'புணர்ச்சி, ஒற்று மிகுதல், வாக்கிய வகைகள் (Sandhi and Sentences)', 'யாப்பும் அணியும் (Prosody and Figures of Speech)'], 'Vocabulary and usage (15)': ['சொல்வளம்: ஒருபொருள் பன்மொழி, எதிர்ச்சொல், பிரித்தல், மயங்கொலி (Vocabulary)'], 'Writing skills (15)': ['எழுதும் திறன்: கடிதம், கட்டுரை, அறிவிப்பு (Writing Skills)'], 'Technical terms (10)': ['கலைச்சொற்கள் (Technical Terms: English to Tamil)'], 'Comprehension (15)': ['பத்தி புரிந்துகொள்ளுதல் மற்றும் மொழிபெயர்ப்பு (Comprehension and Translation)'], 'Translation (5)': ['பத்தி புரிந்துகொள்ளுதல் மற்றும் மொழிபெயர்ப்பு (Comprehension and Translation)'], 'Literature and Tamil scholars (15)': ['சங்க இலக்கியமும் நீதி இலக்கியமும் (Sangam and Ethical Literature)', 'காப்பியங்கள், பக்தி இலக்கியம், சிற்றிலக்கியம் (Epics and Devotional Literature)', 'தற்கால இலக்கியமும் தமிழ் அறிஞர்களும் (Modern Literature and Tamil Scholars)']},
 'CGL': {'Analogies (semantic, symbolic/number, figural)': ['Analogy', 'Figural Analogy, Classification and Series'], 'Classification (semantic, symbolic/number, figural)': ['Classification (Odd One Out)', 'Figural Analogy, Classification and Series'], 'Series (semantic, number, figural)': ['Series: Numbers, Letters and Mixed', 'Figural Analogy, Classification and Series'], 'Coding and decoding': ['Coding and Decoding'], 'Symbolic and numerical operations': ['Symbolic and Numerical Operations', 'Mathematical Operations'], 'Space orientation and visualisation': ['Space Orientation and Visualisation'], 'Venn diagrams': ['Venn Diagrams (Relationships Between Classes)'], 'Drawing inferences': ['Statement and Conclusion, Assumption and Course of Action', 'Reasoning Extras for CGL Tier 1 and Tier 2'], 'Punched hole, pattern folding and unfolding': ['Pattern Folding, Punched Holes and Figure Completion'], 'Figural pattern folding and completion': ['Pattern Folding, Punched Holes and Figure Completion'], 'Embedded figures': ['Embedded and Hidden Figures'], 'Critical thinking and problem solving': ['Critical Thinking and Problem Solving'], 'Emotional and social intelligence': ['Emotional and Social Intelligence', 'Reasoning Extras for CGL Tier 1 and Tier 2'], 'Word building': ['Word Building and Trends', 'Reasoning Extras for CGL Tier 1 and Tier 2'], 'Numerical and alphabet operations': ['The Alphabet: Positions and Pairs', 'Mathematical Operations', 'Reasoning Extras for CGL Tier 1 and Tier 2'], 'Current events of national and international importance': ['Categories Examiners Use', 'A Monthly Routine', 'Current Affairs Digest: January 2027', 'Current Affairs Digest: December 2026', 'Current Affairs Digest: November 2026', 'Current Affairs Digest: October 2026', 'Current Affairs Digest: September 2026', 'Current Affairs Digest: August 2026', 'Current Affairs Digest: July 2026', 'The United Nations System', 'Regional and Global Groupings'], 'India and its neighbouring countries: history, culture, geography': ['The Vedic Age', 'The Mughal Empire', 'The National Movement, 1885–1919', 'Borders and Boundary Lines', 'Country Profiles', 'Geography of the Neighbours', 'Indian Geography'], 'Economic scene and general policy': ['Basic Concepts', 'Money and Banking', 'Government Finance and Taxes', 'Planning and Reforms', 'Government Schemes: Economic and Social'], 'Indian Constitution and polity': ['Making of the Constitution', 'The Preamble', 'Union, States and Citizenship', 'Fundamental Rights (Part III, Articles 12–35)', 'Directive Principles and Fundamental Duties', 'The Union Executive', 'Parliament', 'The Judiciary', 'State Government', 'Local Government', 'Elections and Constitutional Bodies', 'Emergency Provisions', 'Schedules and Important Amendments', 'Important Articles at a Glance'], 'Everyday science and scientific research': ['Motion, Force and Laws of Motion', 'Acids, Bases and Salts', 'Health, Disease and Nutrition', 'Scientists and Discoveries', 'Science and Technology: Space and Nuclear Programmes'], 'Environment': ['Environment', 'Conservation: Parks, Reserves and Wetlands', 'Ecology and Environment (Life Science)'], 'Sports, awards, books and important days': ['Games and Sports', 'Awards and Honours', 'Important Days Through the Year', 'More Books and Authors'], 'Number systems, whole numbers, decimals and fractions': ['Number System', 'Decimals and Fractions', 'HCF and LCM'], 'Percentage, ratio and proportion, square roots, averages': ['Percentage', 'Ratio and Proportion', 'Surds and Indices', 'Average'], 'Interest, profit and loss, discount': ['Simple and Compound Interest', 'Profit, Loss and Discount'], 'Partnership, mixture and alligation': ['Partnership', 'Mixture and Alligation'], 'Time and distance, time and work': ['Time, Speed and Distance', 'Problems on Trains', 'Boats and Streams', 'Time and Work', 'Pipes and Cisterns'], 'Algebra: identities, surds, graphs of linear equations': ['Algebra: Identities, Surds and Graphs of Linear Equations', 'Algebra for SSC: Identities, Values and Graphs'], 'Geometry: triangles and centres, congruence and similarity, circles, chords, tangents': ['Triangles: Centres, Congruence and Similarity', 'Circles: Chords, Tangents and Angles', 'Geometry', 'Polygons, Quadrilaterals and Coordinate Geometry for SSC'], 'Mensuration: 2D figures, prisms, cones, cylinders, spheres, pyramids': ['Mensuration: Plane Figures', 'Mensuration: Solids', 'More Mensuration: Prisms, Pyramids and Frustums'], 'Trigonometry: ratios, identities, heights and distances': ['Trigonometry', 'Heights and Distances', 'Trigonometry: Identities and Complementary Angles', 'Trigonometry for SSC: Standard Values, Maxima and Identities'], 'Statistical charts: tables, histogram, frequency polygon, bar and pie charts': ['Statistical Charts', 'Data Interpretation', 'Elementary Statistics', 'Statistics and Probability for Tier 2 Mathematics'], 'Spot the error, fill in the blanks': ['Spotting Errors: A Method', 'Sentence Improvement and Fill in the Blanks'], 'Synonyms, antonyms, homonyms': ['Vocabulary: Synonyms and Antonyms'], 'Spellings and detecting mis-spelt words': ['Spelling'], 'Idioms and phrases, one-word substitution': ['Idioms and Phrases', 'One-Word Substitution'], 'Improvement of sentences': ['Sentence Improvement and Fill in the Blanks'], 'Active and passive voice': ['Active and Passive Voice'], 'Direct and indirect narration': ['Direct and Indirect Speech'], 'Shuffling of sentence parts and sentences in a passage': ['Sentence Rearrangement'], 'Cloze passage': ['Cloze Passages'], 'Comprehension passage': ['Reading Comprehension'], 'Computer basics, software, internet, networking, cyber security': ['Computer Organisation', 'Software and Operating Systems', 'MS Word in Detail', 'MS Excel in Detail', 'MS PowerPoint and Other Office Programs', 'Internet and Email', 'Networking and Cyber Security', 'Common Keyboard Shortcuts'], 'Collection, classification and presentation of data, measures of central tendency and dispersion, correlation and regression, probability, sampling, index numbers (JSO paper)': ['Collection, Classification and Presentation of Data', 'Measures of Central Tendency', 'Measures of Dispersion', 'Moments, Skewness and Kurtosis', 'Correlation and Regression', 'Probability Theory', 'Random Variables and Probability Distributions', 'Sampling Theory and Statistical Inference', 'Analysis of Variance and Time Series', 'Index Numbers']},
 'CPO': {'Analogies (semantic, symbolic/number, figural)': ['Analogy', 'Figural Analogy, Classification and Series'], 'Classification (semantic, symbolic/number, figural)': ['Classification (Odd One Out)', 'Figural Analogy, Classification and Series'], 'Series (semantic, number, figural)': ['Series: Numbers, Letters and Mixed', 'Figural Analogy, Classification and Series'], 'Coding and decoding': ['Coding and Decoding'], 'Symbolic and numerical operations': ['Symbolic and Numerical Operations', 'Mathematical Operations'], 'Space orientation and visualisation': ['Space Orientation and Visualisation'], 'Venn diagrams': ['Venn Diagrams (Relationships Between Classes)'], 'Drawing inferences': ['Statement and Conclusion, Assumption and Course of Action', 'Reasoning Extras for CGL Tier 1 and Tier 2'], 'Punched hole, pattern folding and unfolding': ['Pattern Folding, Punched Holes and Figure Completion'], 'Figural pattern folding and completion': ['Pattern Folding, Punched Holes and Figure Completion'], 'Embedded figures': ['Embedded and Hidden Figures'], 'Critical thinking and problem solving': ['Critical Thinking and Problem Solving'], 'Emotional and social intelligence': ['Emotional and Social Intelligence', 'Reasoning Extras for CGL Tier 1 and Tier 2'], 'Word building': ['Word Building and Trends', 'Reasoning Extras for CGL Tier 1 and Tier 2'], 'Numerical and alphabet operations': ['The Alphabet: Positions and Pairs', 'Mathematical Operations', 'Reasoning Extras for CGL Tier 1 and Tier 2'], 'Current events of national and international importance': ['Categories Examiners Use', 'A Monthly Routine', 'Current Affairs Digest: January 2027', 'Current Affairs Digest: December 2026', 'Current Affairs Digest: November 2026', 'Current Affairs Digest: October 2026', 'Current Affairs Digest: September 2026', 'Current Affairs Digest: August 2026', 'Current Affairs Digest: July 2026', 'The United Nations System', 'Regional and Global Groupings'], 'India and its neighbouring countries: history, culture, geography': ['The Vedic Age', 'The Mughal Empire', 'The National Movement, 1885–1919', 'Borders and Boundary Lines', 'Country Profiles', 'Geography of the Neighbours', 'Indian Geography'], 'Economic scene and general policy': ['Basic Concepts', 'Money and Banking', 'Government Finance and Taxes', 'Planning and Reforms', 'Government Schemes: Economic and Social'], 'Indian Constitution and polity': ['Making of the Constitution', 'The Preamble', 'Union, States and Citizenship', 'Fundamental Rights (Part III, Articles 12–35)', 'Directive Principles and Fundamental Duties', 'The Union Executive', 'Parliament', 'The Judiciary', 'State Government', 'Local Government', 'Elections and Constitutional Bodies', 'Emergency Provisions', 'Schedules and Important Amendments', 'Important Articles at a Glance'], 'Everyday science and scientific research': ['Motion, Force and Laws of Motion', 'Acids, Bases and Salts', 'Health, Disease and Nutrition', 'Scientists and Discoveries', 'Science and Technology: Space and Nuclear Programmes'], 'Environment': ['Environment', 'Conservation: Parks, Reserves and Wetlands', 'Ecology and Environment (Life Science)'], 'Sports, awards, books and important days': ['Games and Sports', 'Awards and Honours', 'Important Days Through the Year', 'More Books and Authors'], 'Number systems, whole numbers, decimals and fractions': ['Number System', 'Decimals and Fractions', 'HCF and LCM'], 'Percentage, ratio and proportion, square roots, averages': ['Percentage', 'Ratio and Proportion', 'Surds and Indices', 'Average'], 'Interest, profit and loss, discount': ['Simple and Compound Interest', 'Profit, Loss and Discount'], 'Partnership, mixture and alligation': ['Partnership', 'Mixture and Alligation'], 'Time and distance, time and work': ['Time, Speed and Distance', 'Problems on Trains', 'Boats and Streams', 'Time and Work', 'Pipes and Cisterns'], 'Algebra: identities, surds, graphs of linear equations': ['Algebra: Identities, Surds and Graphs of Linear Equations', 'Algebra for SSC: Identities, Values and Graphs'], 'Geometry: triangles and centres, congruence and similarity, circles, chords, tangents': ['Triangles: Centres, Congruence and Similarity', 'Circles: Chords, Tangents and Angles', 'Geometry', 'Polygons, Quadrilaterals and Coordinate Geometry for SSC'], 'Mensuration: 2D figures, prisms, cones, cylinders, spheres, pyramids': ['Mensuration: Plane Figures', 'Mensuration: Solids', 'More Mensuration: Prisms, Pyramids and Frustums'], 'Trigonometry: ratios, identities, heights and distances': ['Trigonometry', 'Heights and Distances', 'Trigonometry: Identities and Complementary Angles', 'Trigonometry for SSC: Standard Values, Maxima and Identities'], 'Statistical charts: tables, histogram, frequency polygon, bar and pie charts': ['Statistical Charts', 'Data Interpretation', 'Elementary Statistics', 'Statistics and Probability for Tier 2 Mathematics'], 'Spot the error, fill in the blanks': ['Spotting Errors: A Method', 'Sentence Improvement and Fill in the Blanks'], 'Synonyms, antonyms, homonyms': ['Vocabulary: Synonyms and Antonyms'], 'Spellings and detecting mis-spelt words': ['Spelling'], 'Idioms and phrases, one-word substitution': ['Idioms and Phrases', 'One-Word Substitution'], 'Improvement of sentences': ['Sentence Improvement and Fill in the Blanks'], 'Active and passive voice': ['Active and Passive Voice'], 'Direct and indirect narration': ['Direct and Indirect Speech'], 'Shuffling of sentence parts and sentences in a passage': ['Sentence Rearrangement'], 'Cloze passage': ['Cloze Passages'], 'Comprehension passage': ['Reading Comprehension'], 'Error recognition, fill in the blanks, vocabulary, spellings, grammar, sentence structure, synonyms, antonyms, sentence completion, phrases and idioms, one-word substitution, sentence improvement, voice, narration, para jumbles, cloze and comprehension': ['Spotting Errors: A Method', 'Sentence Improvement and Fill in the Blanks', 'Vocabulary: Synonyms and Antonyms', 'Spelling', 'Idioms and Phrases', 'One-Word Substitution', 'Active and Passive Voice', 'Direct and Indirect Speech', 'Sentence Rearrangement', 'Cloze Passages', 'Reading Comprehension']},
 'SELPOST': {'Analogies, similarities and differences, classification': ['Analogy', 'Classification (Odd One Out)'], 'Series, coding and decoding, puzzles': ['Series: Numbers, Letters and Mixed', 'Coding and Decoding', 'Puzzles'], 'Spatial orientation and visualisation, figures': ['Space Orientation and Visualisation', 'Counting Figures'], 'Blood relations, directions, syllogism, statement and conclusion': ['Blood Relations', 'Direction Sense', 'Syllogism', 'Statement and Conclusion, Assumption and Course of Action'], 'Problem solving, analysis and judgement': ['Critical Thinking and Problem Solving', 'Decision Making'], 'Current events': ['Categories Examiners Use', 'A Monthly Routine', 'Current Affairs Digest: January 2027', 'Current Affairs Digest: December 2026', 'Current Affairs Digest: November 2026', 'Current Affairs Digest: October 2026', 'Current Affairs Digest: September 2026', 'Current Affairs Digest: August 2026', 'Current Affairs Digest: July 2026'], 'History, culture, geography of India and neighbours': ['The Vedic Age', 'The Mughal Empire', 'Borders and Boundary Lines', 'Country Profiles', 'Indian Geography'], 'Economic scene, general policy, Indian Constitution': ['Basic Concepts', 'Money and Banking', 'Government Finance and Taxes', 'Making of the Constitution', 'The Preamble', 'Union, States and Citizenship', 'Fundamental Rights (Part III, Articles 12–35)'], 'Everyday science and scientific research': ['Motion, Force and Laws of Motion', 'Acids, Bases and Salts', 'Health, Disease and Nutrition', 'Scientists and Discoveries', 'Science and Technology: Space and Nuclear Programmes'], 'Sports, awards and static GK': ['Games and Sports', 'Awards and Honours', 'Static GK'], 'Number system, simplification, decimals and fractions': ['Number System', 'Simplification and Approximation', 'Decimals and Fractions'], 'Percentage, ratio, averages': ['Percentage', 'Ratio and Proportion', 'Average'], 'Interest, profit and loss, discount': ['Simple and Compound Interest', 'Profit, Loss and Discount'], 'Time and work, time and distance': ['Time and Work', 'Time, Speed and Distance'], 'Mensuration, basic geometry and algebra (graduate level adds trigonometry)': ['Mensuration: Plane Figures', 'Mensuration: Solids', 'Geometry', 'Elementary Algebra', 'Trigonometry'], 'Data interpretation': ['Data Interpretation', 'Statistical Charts'], 'Comprehension, cloze test': ['Reading Comprehension', 'Cloze Passages'], 'Synonyms, antonyms, idioms, one-word substitution': ['Vocabulary: Synonyms and Antonyms', 'Idioms and Phrases', 'One-Word Substitution'], 'Error spotting, fill in the blanks, sentence improvement': ['Spotting Errors: A Method', 'Sentence Improvement and Fill in the Blanks'], 'Voice, narration, para jumbles': ['Active and Passive Voice', 'Direct and Indirect Speech', 'Sentence Rearrangement']},
 'NEET': {'Units and measurement; kinematics; laws of motion': ['Units, Dimensions and Errors', 'Kinematics: Motion in a Straight Line', 'Motion in a Plane and Projectile Motion', 'Laws of Motion and Friction'], 'Work, energy and power; rotational motion; gravitation': ['Work, Energy and Power; Collisions', 'Centre of Mass and Rotational Motion', 'Gravitation: Fields, Orbits and Escape Velocity'], 'Properties of solids and liquids; thermodynamics; kinetic theory': ['Elasticity: Stress, Strain and Moduli', 'Fluids: Pressure, Buoyancy and Flow', 'Surface Tension', 'Heat, Temperature and Calorimetry', 'Thermodynamics', 'Kinetic Theory of Gases'], 'Oscillations and waves': ['Oscillations: Simple Harmonic Motion', 'Waves and Sound'], 'Electrostatics; current electricity; magnetic effects and magnetism': ["Electric Charge and Coulomb's Law", 'Electric Potential and Capacitance', 'Current Electricity', 'Magnetic Effects of Current', 'Magnetism and Matter'], 'Electromagnetic induction and alternating current; electromagnetic waves': ['Electromagnetic Induction', 'Alternating Current and Transformers', 'Electromagnetic Waves'], 'Optics; dual nature of matter and radiation; atoms and nuclei': ['Ray Optics: Reflection and Mirrors', 'Ray Optics: Refraction, Lenses and Prisms', 'Optical Instruments and the Eye', 'Wave Optics', 'Dual Nature of Radiation and Matter', 'Atoms and Nuclei'], 'Electronic devices; experimental skills': ['Semiconductor Electronics', 'Experimental Skills'], 'Some basic concepts; atomic structure; chemical bonding': ['Some Basic Concepts: Mole Concept and Stoichiometry', 'Atomic Structure', 'Chemical Bonding and Molecular Structure'], 'Thermodynamics; solutions; equilibrium; redox and electrochemistry; chemical kinetics': ['Chemical Thermodynamics', 'Chemical Equilibrium', 'Ionic Equilibrium: Acids, Bases and Buffers', 'Solutions and Colligative Properties', 'Redox Reactions and Electrochemistry', 'Chemical Kinetics'], 'Classification of elements and periodicity; p-, d- and f-block elements; coordination compounds': ['Classification of Elements and Periodicity', 'Hydrogen and the s-Block Elements', 'p-Block Elements: Groups 13 and 14', 'p-Block Elements: Groups 15 to 18', 'd- and f-Block Elements', 'Coordination Compounds'], 'Purification and characterisation; basic principles of organic chemistry; hydrocarbons': ['Purification and Characterisation of Organic Compounds', 'General Organic Chemistry: Nomenclature, Isomerism and Electronic Effects', 'Hydrocarbons'], 'Organic compounds containing halogens, oxygen and nitrogen; biomolecules': ['Haloalkanes and Haloarenes', 'Alcohols, Phenols and Ethers', 'Aldehydes, Ketones and Carboxylic Acids', 'Amines and Diazonium Salts', 'Biomolecules'], 'Principles related to practical chemistry': ['Principles Related to Practical Chemistry'], 'Diversity in the living world': ['The Living World and Taxonomy', 'Biological Classification: Five Kingdoms, Viruses and Lichens', 'Plant Kingdom', 'Animal Kingdom: Basis of Classification and Non-chordates', 'Animal Kingdom: Chordates'], 'Structural organisation in plants and animals': ['Morphology of Flowering Plants', 'Anatomy of Flowering Plants', 'Animal Tissues and Frog'], 'Cell structure and function': ['Cell: The Unit of Life', 'Biomolecules and Enzymes', 'Cell Cycle and Cell Division'], 'Plant physiology': ['Photosynthesis in Higher Plants', 'Respiration in Plants', 'Plant Growth and Development'], 'Human physiology': ['Breathing and Exchange of Gases', 'Body Fluids and Circulation', 'Excretory Products and Their Elimination', 'Locomotion and Movement', 'Neural Control and Coordination', 'Chemical Coordination and Integration'], 'Reproduction': ['Sexual Reproduction in Flowering Plants', 'Human Reproduction', 'Reproductive Health'], 'Genetics and evolution': ['Principles of Inheritance and Variation', 'Molecular Basis of Inheritance', 'Evolution'], 'Biology and human welfare': ['Human Health and Disease', 'Microbes in Human Welfare'], 'Biotechnology and its applications': ['Biotechnology: Principles and Processes', 'Biotechnology and Its Applications'], 'Ecology and environment': ['Organisms and Populations', 'Ecosystem', 'Biodiversity and Conservation']},
 'IBPSCL': {'Puzzles and seating arrangement (linear, circular, box, floor)': ['How to Solve Any Puzzle: The Five-Step Method', 'Linear Seating Arrangement', 'Circular, Square and Rectangular Seating', 'Floor and Flat Puzzles', 'Box and Stack Puzzles', 'Scheduling Puzzles: Days, Months and Years', 'Comparison, Ranking and Order Puzzles', 'Mixed-Variable and Uncertain-Number Puzzles'], 'Inequality, syllogism': ['Inequality: Direct and Coded', 'Syllogism: Venn Method, "Only a Few" and Possibilities'], 'Coding-decoding, alphanumeric series': ['Coding–Decoding: New Pattern', 'Alphanumeric and Word Series'], 'Blood relations, direction and distance': ['Blood Relations: Direct and Coded', 'Direction and Distance (Including Coded Directions)'], 'Order and ranking': ['Order and Ranking in Bank Exams'], 'Simplification and approximation': ['Simplification and Approximation: Bank Speed Methods'], 'Number series (missing and wrong)': ['Number Series: Missing and Wrong Number'], 'Quadratic equations': ['Quadratic Equations and Quantity Comparison'], 'Data interpretation (tables, bar, line, pie, caselets)': ['Data Interpretation: Tables and Bar Graphs', 'Data Interpretation: Line Graphs, Pie Charts and Mixed Graphs'], 'Arithmetic: percentage, ratio, average, ages, profit and loss, SI and CI, time and work, time and distance, boats, mixtures, partnership, mensuration, probability, permutations': ['Percentage', 'Ratio and Proportion', 'Average', 'Problems on Ages', 'Profit, Loss and Discount', 'Simple and Compound Interest', 'Time and Work', 'Mixture and Alligation', 'Partnership', 'Time, Speed and Distance', 'Boats and Streams', 'Mensuration: Plane Figures', 'Mensuration: Solids', 'Probability (Basics)', 'Arithmetic Data Interpretation and Bank-Level Word Problems', 'Permutations and Combinations: Counting Methods'], 'Reading comprehension': ['Reading Comprehension for Bank Exams'], 'Cloze test, fillers': ['Cloze Test and Fillers'], 'Error detection, phrase replacement': ['Error Spotting and Phrase Replacement', 'Spotting Errors: A Method'], 'Para jumbles and sentence rearrangement': ['Para Jumbles and Sentence Rearrangement'], 'Vocabulary, word usage, misspelt words, word swap': ['Vocabulary: Word Usage, Word Swap and Column Matching'], 'Current affairs (last 6 months)': ['Current Affairs and RBI Circulars: How to Prepare', 'Categories Examiners Use'], 'Banking and financial awareness: RBI, monetary policy, banking terms': ['Indian Banking: History and Structure', 'The Reserve Bank of India: Functions and Monetary Policy', 'Banking Terms and Concepts', 'Non-Performing Assets, Basel Norms and Bank Regulation', 'Payment Systems and Digital Banking', 'KYC, Anti-Money Laundering and Cyber Fraud', 'Financial Inclusion and Government Schemes', 'Insurance and Pensions', 'Financial Markets and Their Regulators for Bank Exams', 'International Financial Institutions and Indian Development Banks', 'Budget, Economic Survey and Key Economic Terms'], 'Static GK: headquarters, currencies, capitals, national parks, dams': ['Static GK and Bank Taglines', 'International Financial Institutions and Indian Development Banks', 'Multipurpose Projects and Dams', 'Conservation: Parks, Reserves and Wetlands'], 'Data sufficiency, input–output (mains)': ['Input–Output (Machine Input)', 'Data Sufficiency in Reasoning']},
 'IBPSPO': {'Puzzles and seating arrangement (linear, circular, box, floor)': ['How to Solve Any Puzzle: The Five-Step Method', 'Linear Seating Arrangement', 'Circular, Square and Rectangular Seating', 'Floor and Flat Puzzles', 'Box and Stack Puzzles', 'Scheduling Puzzles: Days, Months and Years', 'Comparison, Ranking and Order Puzzles', 'Mixed-Variable and Uncertain-Number Puzzles'], 'Inequality, syllogism': ['Inequality: Direct and Coded', 'Syllogism: Venn Method, "Only a Few" and Possibilities'], 'Coding-decoding, alphanumeric series': ['Coding–Decoding: New Pattern', 'Alphanumeric and Word Series'], 'Blood relations, direction and distance': ['Blood Relations: Direct and Coded', 'Direction and Distance (Including Coded Directions)'], 'Order and ranking': ['Order and Ranking in Bank Exams'], 'Simplification and approximation': ['Simplification and Approximation: Bank Speed Methods'], 'Number series (missing and wrong)': ['Number Series: Missing and Wrong Number'], 'Quadratic equations': ['Quadratic Equations and Quantity Comparison'], 'Data interpretation (tables, bar, line, pie, caselets)': ['Data Interpretation: Tables and Bar Graphs', 'Data Interpretation: Line Graphs, Pie Charts and Mixed Graphs'], 'Arithmetic: percentage, ratio, average, ages, profit and loss, SI and CI, time and work, time and distance, boats, mixtures, partnership, mensuration, probability, permutations': ['Percentage', 'Ratio and Proportion', 'Average', 'Problems on Ages', 'Profit, Loss and Discount', 'Simple and Compound Interest', 'Time and Work', 'Mixture and Alligation', 'Partnership', 'Time, Speed and Distance', 'Boats and Streams', 'Mensuration: Plane Figures', 'Mensuration: Solids', 'Probability (Basics)', 'Arithmetic Data Interpretation and Bank-Level Word Problems', 'Permutations and Combinations: Counting Methods'], 'Reading comprehension': ['Reading Comprehension for Bank Exams'], 'Cloze test, fillers': ['Cloze Test and Fillers'], 'Error detection, phrase replacement': ['Error Spotting and Phrase Replacement', 'Spotting Errors: A Method'], 'Para jumbles and sentence rearrangement': ['Para Jumbles and Sentence Rearrangement'], 'Vocabulary, word usage, misspelt words, word swap': ['Vocabulary: Word Usage, Word Swap and Column Matching'], 'Data sufficiency, input–output (mains)': ['Input–Output (Machine Input)', 'Data Sufficiency in Reasoning'], 'Logical and critical reasoning (mains)': ['Critical and Analytical Reasoning'], 'Computer fundamentals, MS Office, internet and networking, cyber security (mains)': ['Computer Aptitude for Bank Exams', 'Computer Organisation', 'MS Excel in Detail', 'Internet and Email', 'Networking and Cyber Security'], 'Data interpretation, data sufficiency, probability, arithmetic': ['Data Interpretation: Tables and Bar Graphs', 'Data Interpretation: Line Graphs, Pie Charts and Mixed Graphs', 'Data Sufficiency in Quantitative Aptitude', 'Arithmetic Data Interpretation and Bank-Level Word Problems', 'Probability (Basics)'], 'Current affairs (last 6 months)': ['Current Affairs and RBI Circulars: How to Prepare', 'Categories Examiners Use'], 'Banking and financial awareness: RBI, monetary policy, banking terms': ['Indian Banking: History and Structure', 'The Reserve Bank of India: Functions and Monetary Policy', 'Banking Terms and Concepts', 'Non-Performing Assets, Basel Norms and Bank Regulation', 'Payment Systems and Digital Banking', 'KYC, Anti-Money Laundering and Cyber Fraud', 'Financial Inclusion and Government Schemes', 'Insurance and Pensions', 'Financial Markets and Their Regulators for Bank Exams', 'International Financial Institutions and Indian Development Banks', 'Budget, Economic Survey and Key Economic Terms'], 'Static GK: headquarters, currencies, capitals, national parks, dams': ['Static GK and Bank Taglines', 'International Financial Institutions and Indian Development Banks', 'Multipurpose Projects and Dams', 'Conservation: Parks, Reserves and Wetlands'], 'Descriptive: letter and essay (PO mains)': ['Descriptive Writing for Bank PO']},
 'SBIPO': {'Puzzles and seating arrangement (linear, circular, box, floor)': ['How to Solve Any Puzzle: The Five-Step Method', 'Linear Seating Arrangement', 'Circular, Square and Rectangular Seating', 'Floor and Flat Puzzles', 'Box and Stack Puzzles', 'Scheduling Puzzles: Days, Months and Years', 'Comparison, Ranking and Order Puzzles', 'Mixed-Variable and Uncertain-Number Puzzles'], 'Inequality, syllogism': ['Inequality: Direct and Coded', 'Syllogism: Venn Method, "Only a Few" and Possibilities'], 'Coding-decoding, alphanumeric series': ['Coding–Decoding: New Pattern', 'Alphanumeric and Word Series'], 'Blood relations, direction and distance': ['Blood Relations: Direct and Coded', 'Direction and Distance (Including Coded Directions)'], 'Order and ranking': ['Order and Ranking in Bank Exams'], 'Simplification and approximation': ['Simplification and Approximation: Bank Speed Methods'], 'Number series (missing and wrong)': ['Number Series: Missing and Wrong Number'], 'Quadratic equations': ['Quadratic Equations and Quantity Comparison'], 'Data interpretation (tables, bar, line, pie, caselets)': ['Data Interpretation: Tables and Bar Graphs', 'Data Interpretation: Line Graphs, Pie Charts and Mixed Graphs'], 'Arithmetic: percentage, ratio, average, ages, profit and loss, SI and CI, time and work, time and distance, boats, mixtures, partnership, mensuration, probability, permutations': ['Percentage', 'Ratio and Proportion', 'Average', 'Problems on Ages', 'Profit, Loss and Discount', 'Simple and Compound Interest', 'Time and Work', 'Mixture and Alligation', 'Partnership', 'Time, Speed and Distance', 'Boats and Streams', 'Mensuration: Plane Figures', 'Mensuration: Solids', 'Probability (Basics)', 'Arithmetic Data Interpretation and Bank-Level Word Problems', 'Permutations and Combinations: Counting Methods'], 'Reading comprehension': ['Reading Comprehension for Bank Exams'], 'Cloze test, fillers': ['Cloze Test and Fillers'], 'Error detection, phrase replacement': ['Error Spotting and Phrase Replacement', 'Spotting Errors: A Method'], 'Para jumbles and sentence rearrangement': ['Para Jumbles and Sentence Rearrangement'], 'Vocabulary, word usage, misspelt words, word swap': ['Vocabulary: Word Usage, Word Swap and Column Matching'], 'Data sufficiency, input–output (mains)': ['Input–Output (Machine Input)', 'Data Sufficiency in Reasoning'], 'Logical and critical reasoning (mains)': ['Critical and Analytical Reasoning'], 'Computer fundamentals, MS Office, internet and networking, cyber security (mains)': ['Computer Aptitude for Bank Exams', 'Computer Organisation', 'MS Excel in Detail', 'Internet and Email', 'Networking and Cyber Security'], 'Data interpretation and caselets, arithmetic, number series, quadratic equations': ['Data Interpretation: Tables and Bar Graphs', 'Data Interpretation: Line Graphs, Pie Charts and Mixed Graphs', 'Arithmetic Data Interpretation and Bank-Level Word Problems', 'Number Series: Missing and Wrong Number', 'Quadratic Equations and Quantity Comparison'], 'Current affairs (last 6 months)': ['Current Affairs and RBI Circulars: How to Prepare', 'Categories Examiners Use'], 'Banking and financial awareness: RBI, monetary policy, banking terms': ['Indian Banking: History and Structure', 'The Reserve Bank of India: Functions and Monetary Policy', 'Banking Terms and Concepts', 'Non-Performing Assets, Basel Norms and Bank Regulation', 'Payment Systems and Digital Banking', 'KYC, Anti-Money Laundering and Cyber Fraud', 'Financial Inclusion and Government Schemes', 'Insurance and Pensions', 'Financial Markets and Their Regulators for Bank Exams', 'International Financial Institutions and Indian Development Banks', 'Budget, Economic Survey and Key Economic Terms'], 'Static GK: headquarters, currencies, capitals, national parks, dams': ['Static GK and Bank Taglines', 'International Financial Institutions and Indian Development Banks', 'Multipurpose Projects and Dams', 'Conservation: Parks, Reserves and Wetlands'], 'Descriptive: letter and essay (PO mains)': ['Descriptive Writing for Bank PO'], 'Psychometric test, group exercise and interview': ['Interview, Psychometric Test and Group Exercise']},
 'SBICL': {'Puzzles and seating arrangement (linear, circular, box, floor)': ['How to Solve Any Puzzle: The Five-Step Method', 'Linear Seating Arrangement', 'Circular, Square and Rectangular Seating', 'Floor and Flat Puzzles', 'Box and Stack Puzzles', 'Scheduling Puzzles: Days, Months and Years', 'Comparison, Ranking and Order Puzzles', 'Mixed-Variable and Uncertain-Number Puzzles'], 'Inequality, syllogism': ['Inequality: Direct and Coded', 'Syllogism: Venn Method, "Only a Few" and Possibilities'], 'Coding-decoding, alphanumeric series': ['Coding–Decoding: New Pattern', 'Alphanumeric and Word Series'], 'Blood relations, direction and distance': ['Blood Relations: Direct and Coded', 'Direction and Distance (Including Coded Directions)'], 'Order and ranking': ['Order and Ranking in Bank Exams'], 'Simplification and approximation': ['Simplification and Approximation: Bank Speed Methods'], 'Number series (missing and wrong)': ['Number Series: Missing and Wrong Number'], 'Quadratic equations': ['Quadratic Equations and Quantity Comparison'], 'Data interpretation (tables, bar, line, pie, caselets)': ['Data Interpretation: Tables and Bar Graphs', 'Data Interpretation: Line Graphs, Pie Charts and Mixed Graphs'], 'Arithmetic: percentage, ratio, average, ages, profit and loss, SI and CI, time and work, time and distance, boats, mixtures, partnership, mensuration, probability, permutations': ['Percentage', 'Ratio and Proportion', 'Average', 'Problems on Ages', 'Profit, Loss and Discount', 'Simple and Compound Interest', 'Time and Work', 'Mixture and Alligation', 'Partnership', 'Time, Speed and Distance', 'Boats and Streams', 'Mensuration: Plane Figures', 'Mensuration: Solids', 'Probability (Basics)', 'Arithmetic Data Interpretation and Bank-Level Word Problems', 'Permutations and Combinations: Counting Methods'], 'Reading comprehension': ['Reading Comprehension for Bank Exams'], 'Cloze test, fillers': ['Cloze Test and Fillers'], 'Error detection, phrase replacement': ['Error Spotting and Phrase Replacement', 'Spotting Errors: A Method'], 'Para jumbles and sentence rearrangement': ['Para Jumbles and Sentence Rearrangement'], 'Vocabulary, word usage, misspelt words, word swap': ['Vocabulary: Word Usage, Word Swap and Column Matching'], 'Current affairs (last 6 months)': ['Current Affairs and RBI Circulars: How to Prepare', 'Categories Examiners Use'], 'Banking and financial awareness: RBI, monetary policy, banking terms': ['Indian Banking: History and Structure', 'The Reserve Bank of India: Functions and Monetary Policy', 'Banking Terms and Concepts', 'Non-Performing Assets, Basel Norms and Bank Regulation', 'Payment Systems and Digital Banking', 'KYC, Anti-Money Laundering and Cyber Fraud', 'Financial Inclusion and Government Schemes', 'Insurance and Pensions', 'Financial Markets and Their Regulators for Bank Exams', 'International Financial Institutions and Indian Development Banks', 'Budget, Economic Survey and Key Economic Terms'], 'Static GK: headquarters, currencies, capitals, national parks, dams': ['Static GK and Bank Taglines', 'International Financial Institutions and Indian Development Banks', 'Multipurpose Projects and Dams', 'Conservation: Parks, Reserves and Wetlands'], 'Data sufficiency, input–output (mains)': ['Input–Output (Machine Input)', 'Data Sufficiency in Reasoning'], 'Computer fundamentals, MS Office, internet and networking, cyber security (mains)': ['Computer Aptitude for Bank Exams', 'Computer Organisation', 'MS Excel in Detail', 'Internet and Email', 'Networking and Cyber Security'], 'Test of the official language of the state applied for': ['Language Proficiency Test and Regional Language']},
 'IBPSRRB': {'Puzzles and seating arrangement (linear, circular, box, floor)': ['How to Solve Any Puzzle: The Five-Step Method', 'Linear Seating Arrangement', 'Circular, Square and Rectangular Seating', 'Floor and Flat Puzzles', 'Box and Stack Puzzles', 'Scheduling Puzzles: Days, Months and Years', 'Comparison, Ranking and Order Puzzles', 'Mixed-Variable and Uncertain-Number Puzzles'], 'Inequality, syllogism': ['Inequality: Direct and Coded', 'Syllogism: Venn Method, "Only a Few" and Possibilities'], 'Coding-decoding, alphanumeric series': ['Coding–Decoding: New Pattern', 'Alphanumeric and Word Series'], 'Blood relations, direction and distance': ['Blood Relations: Direct and Coded', 'Direction and Distance (Including Coded Directions)'], 'Order and ranking': ['Order and Ranking in Bank Exams'], 'Simplification and approximation': ['Simplification and Approximation: Bank Speed Methods'], 'Number series (missing and wrong)': ['Number Series: Missing and Wrong Number'], 'Quadratic equations': ['Quadratic Equations and Quantity Comparison'], 'Data interpretation (tables, bar, line, pie, caselets)': ['Data Interpretation: Tables and Bar Graphs', 'Data Interpretation: Line Graphs, Pie Charts and Mixed Graphs'], 'Arithmetic: percentage, ratio, average, ages, profit and loss, SI and CI, time and work, time and distance, boats, mixtures, partnership, mensuration, probability, permutations': ['Percentage', 'Ratio and Proportion', 'Average', 'Problems on Ages', 'Profit, Loss and Discount', 'Simple and Compound Interest', 'Time and Work', 'Mixture and Alligation', 'Partnership', 'Time, Speed and Distance', 'Boats and Streams', 'Mensuration: Plane Figures', 'Mensuration: Solids', 'Probability (Basics)', 'Arithmetic Data Interpretation and Bank-Level Word Problems', 'Permutations and Combinations: Counting Methods'], 'Same topics as prelims at a higher level, plus banking awareness and computer basics': ['Mixed-Variable and Uncertain-Number Puzzles', 'Data Interpretation: Line Graphs, Pie Charts and Mixed Graphs', 'Banking Terms and Concepts', 'Computer Aptitude for Bank Exams'], 'Prelims: reasoning and quant; Mains adds general awareness, English or Hindi, computer knowledge; then interview': ['How to Solve Any Puzzle: The Five-Step Method', 'Simplification and Approximation: Bank Speed Methods', 'Indian Banking: History and Structure', 'Reading Comprehension for Bank Exams', 'Computer Aptitude for Bank Exams', 'Interview, Psychometric Test and Group Exercise']},
 'AGNI': {'Current affairs, history, geography, polity, sports, awards, important days': ['Categories Examiners Use', 'The Vedic Age', 'The Mughal Empire', 'The Revolt of 1857', 'The Gandhian Era, 1915–1947', 'Making of the Constitution', 'Fundamental Rights (Part III, Articles 12–35)', 'Parliament', 'Indian Geography', 'World Geography', 'Games and Sports', 'Awards and Honours', 'Important Days Through the Year', 'The Agnipath Scheme', 'Indian Army: Structure, History and Facts', 'Indian Navy and Indian Air Force: Facts', 'Operations, Exercises and Defence in the News'], 'Physics, chemistry and biology up to Class 10': ['Motion, Force and Laws of Motion', 'Gravitation', 'Work, Energy and Power', 'Heat and Temperature', 'Sound', 'Light: Reflection and Refraction', 'Electricity', 'Magnetism and Electromagnetism', 'Sources of Energy and Modern Physics', 'Matter and Its Nature', 'Structure of the Atom and the Periodic Table', 'Chemical Reactions and Equations', 'Acids, Bases and Salts', 'Metals and Non-metals', 'Carbon and Its Compounds', 'Everyday Chemistry and the Environment', 'The Cell', 'Tissues', 'Life Processes', 'Control, Coordination and Reproduction', 'Health, Disease and Nutrition', 'Ecology and Environment (Life Science)', 'Common Chemical Names and Units at a Glance', 'Scientists and Discoveries', 'The Human Body: Systems in Brief'], 'Number system, percentage, profit and loss, ratio, interest, mensuration, algebra, geometry, trigonometry (Class 10 level)': ['Number System', 'Percentage', 'Profit, Loss and Discount', 'Simple and Compound Interest', 'Ratio and Proportion', 'Mensuration: Plane Figures', 'Mensuration: Solids', 'Elementary Algebra', 'Geometry', 'Trigonometry'], 'Coding-decoding, series, analogy, direction, blood relations, figures': ['Coding and Decoding', 'Series: Numbers, Letters and Mixed', 'Analogy', 'Direction Sense', 'Blood Relations', 'Counting Figures', 'Figural Analogy, Classification and Series']},
 'NAVY': {'Grammar, vocabulary, comprehension, error detection, sentence improvement, synonyms and antonyms': ['Parts of Speech', 'Verbs, Tenses and Their Uses', 'Spotting Errors: A Method', 'Sentence Improvement and Fill in the Blanks', 'Vocabulary: Synonyms and Antonyms', 'Reading Comprehension'], 'Physics: motion, electricity, optics, heat; Chemistry: acids, bases, reactions; Biology: human body, nutrition (Class 10–12 level)': ['Kinematics: Motion in a Straight Line', 'Laws of Motion and Friction', 'Current Electricity', 'Ray Optics: Refraction, Lenses and Prisms', 'Heat, Temperature and Calorimetry', 'Acids, Bases and Salts', 'Chemical Reactions and Equations', 'The Human Body: Systems in Brief', 'Health, Disease and Nutrition'], 'Simplification, quadratic equations, time and distance, trigonometry, probability, percentage (Class 10–12 level)': ['Simplification and Approximation', 'Percentage', 'Quadratic Equations: Roots, Signs and Location', 'Time, Speed and Distance', 'Trigonometric Ratios and Identities', 'Probability: Conditional, Bayes and Binomial'], 'Current affairs, defence exercises, sports, awards and honours, Indian Navy updates': ['Categories Examiners Use', 'Indian Navy and Indian Air Force: Facts', 'Operations, Exercises and Defence in the News', 'Games and Sports', 'Awards and Honours']},
 'IAF': {'CBSE Class 12 English: grammar, vocabulary, comprehension': ['Parts of Speech', 'Subject–Verb Agreement', 'Active and Passive Voice', 'Direct and Indirect Speech', 'Vocabulary: Synonyms and Antonyms', 'Idioms and Phrases', 'Reading Comprehension'], 'CBSE Class 11–12 Physics syllabus': ['Units, Dimensions and Errors', 'Kinematics: Motion in a Straight Line', 'Motion in a Plane and Projectile Motion', 'Laws of Motion and Friction', 'Work, Energy and Power; Collisions', 'Centre of Mass and Rotational Motion', 'Gravitation: Fields, Orbits and Escape Velocity', 'Elasticity: Stress, Strain and Moduli', 'Fluids: Pressure, Buoyancy and Flow', 'Surface Tension', 'Heat, Temperature and Calorimetry', 'Thermodynamics', 'Kinetic Theory of Gases', 'Oscillations: Simple Harmonic Motion', 'Waves and Sound', "Electric Charge and Coulomb's Law", 'Electric Potential and Capacitance', 'Current Electricity', 'Magnetic Effects of Current', 'Magnetism and Matter', 'Electromagnetic Induction', 'Alternating Current and Transformers', 'Electromagnetic Waves', 'Ray Optics: Reflection and Mirrors', 'Ray Optics: Refraction, Lenses and Prisms', 'Optical Instruments and the Eye', 'Wave Optics', 'Dual Nature of Radiation and Matter', 'Atoms and Nuclei', 'Semiconductor Electronics', 'Experimental Skills'], 'CBSE Class 11–12 Mathematics syllabus': ['Sets, Relations and Functions: Types and Counting', 'Complex Numbers: Polar Form, Roots of Unity and Loci', 'Quadratic Equations: Roots, Signs and Location', 'Matrices and Determinants', 'Permutations and Combinations: Counting Methods', 'Binomial Theorem: General Term, Coefficients and Remainders', 'Sequences and Series: AP, GP, Means and Special Sums', 'Logarithms and Mathematical Induction (Basics)', 'Limits', 'Continuity and Differentiability', 'Differentiation: Rules and Methods', 'Applications of Derivatives: Tangents, Monotonicity and Extrema', 'Indefinite Integration', 'Definite Integration and Area', 'Differential Equations: Forming and Solving', 'Points and Straight Lines', 'Circles', 'Conic Sections: Parabola, Ellipse and Hyperbola', 'Vector Algebra: Products and Applications', 'Three-Dimensional Geometry: Lines and Planes', 'Trigonometric Ratios and Identities', 'Trigonometric Equations and Inverse Trigonometric Functions', 'Properties of Triangles and Heights and Distances', 'Statistics', 'Probability: Conditional, Bayes and Binomial'], 'Numerical ability, reasoning (verbal and non-verbal), general science, current affairs, history, geography, civics, basic computer': ['Percentage', 'Average', 'Analogy', 'Coding and Decoding', 'Blood Relations', 'Figural Analogy, Classification and Series', 'Health, Disease and Nutrition', 'Categories Examiners Use', 'The Gandhian Era, 1915–1947', 'Indian Geography', 'Making of the Constitution', 'Computer Organisation']},
 'JEEM': {'Sets, relations and functions; complex numbers and quadratic equations': ['Sets, Relations and Functions: Types and Counting', 'Complex Numbers: Polar Form, Roots of Unity and Loci', 'Quadratic Equations: Roots, Signs and Location'], 'Matrices and determinants; permutations and combinations; binomial theorem': ['Matrices and Determinants', 'Permutations and Combinations: Counting Methods', 'Binomial Theorem: General Term, Coefficients and Remainders'], 'Sequences and series; limits, continuity and differentiability; integral calculus; differential equations': ['Sequences and Series: AP, GP, Means and Special Sums', 'Limits', 'Continuity and Differentiability', 'Differentiation: Rules and Methods', 'Applications of Derivatives: Tangents, Monotonicity and Extrema', 'Indefinite Integration', 'Definite Integration and Area', 'Differential Equations: Forming and Solving'], 'Coordinate geometry; three-dimensional geometry; vector algebra': ['Points and Straight Lines', 'Circles', 'Conic Sections: Parabola, Ellipse and Hyperbola', 'Vector Algebra: Products and Applications', 'Three-Dimensional Geometry: Lines and Planes'], 'Statistics and probability; trigonometry': ['Trigonometric Ratios and Identities', 'Trigonometric Equations and Inverse Trigonometric Functions', 'Properties of Triangles and Heights and Distances', 'Statistics', 'Probability: Conditional, Bayes and Binomial'], 'Units and measurement; kinematics; laws of motion': ['Units, Dimensions and Errors', 'Kinematics: Motion in a Straight Line', 'Motion in a Plane and Projectile Motion', 'Laws of Motion and Friction'], 'Work, energy and power; rotational motion; gravitation': ['Work, Energy and Power; Collisions', 'Centre of Mass and Rotational Motion', 'Gravitation: Fields, Orbits and Escape Velocity'], 'Properties of solids and liquids; thermodynamics; kinetic theory': ['Elasticity: Stress, Strain and Moduli', 'Fluids: Pressure, Buoyancy and Flow', 'Surface Tension', 'Heat, Temperature and Calorimetry', 'Thermodynamics', 'Kinetic Theory of Gases'], 'Oscillations and waves': ['Oscillations: Simple Harmonic Motion', 'Waves and Sound'], 'Electrostatics; current electricity; magnetic effects and magnetism': ["Electric Charge and Coulomb's Law", 'Electric Potential and Capacitance', 'Current Electricity', 'Magnetic Effects of Current', 'Magnetism and Matter'], 'Electromagnetic induction and alternating current; electromagnetic waves': ['Electromagnetic Induction', 'Alternating Current and Transformers', 'Electromagnetic Waves'], 'Optics; dual nature of matter and radiation; atoms and nuclei': ['Ray Optics: Reflection and Mirrors', 'Ray Optics: Refraction, Lenses and Prisms', 'Optical Instruments and the Eye', 'Wave Optics', 'Dual Nature of Radiation and Matter', 'Atoms and Nuclei'], 'Electronic devices; experimental skills': ['Semiconductor Electronics', 'Experimental Skills'], 'Some basic concepts; atomic structure; chemical bonding': ['Some Basic Concepts: Mole Concept and Stoichiometry', 'Atomic Structure', 'Chemical Bonding and Molecular Structure'], 'Thermodynamics; solutions; equilibrium; redox and electrochemistry; chemical kinetics': ['Chemical Thermodynamics', 'Chemical Equilibrium', 'Ionic Equilibrium: Acids, Bases and Buffers', 'Solutions and Colligative Properties', 'Redox Reactions and Electrochemistry', 'Chemical Kinetics'], 'Classification of elements and periodicity; p-, d- and f-block elements; coordination compounds': ['Classification of Elements and Periodicity', 'Hydrogen and the s-Block Elements', 'p-Block Elements: Groups 13 and 14', 'p-Block Elements: Groups 15 to 18', 'd- and f-Block Elements', 'Coordination Compounds'], 'Purification and characterisation; basic principles of organic chemistry; hydrocarbons': ['Purification and Characterisation of Organic Compounds', 'General Organic Chemistry: Nomenclature, Isomerism and Electronic Effects', 'Hydrocarbons'], 'Organic compounds containing halogens, oxygen and nitrogen; biomolecules': ['Haloalkanes and Haloarenes', 'Alcohols, Phenols and Ethers', 'Aldehydes, Ketones and Carboxylic Acids', 'Amines and Diazonium Salts', 'Biomolecules'], 'Principles related to practical chemistry': ['Principles Related to Practical Chemistry']},
 'UPSC': {
    'Indian Polity and Governance: Constitution, political system, Panchayati Raj, public policy, rights issues': [
        'Historical Background: Company Rule to 1947', 'Making of the Constitution: The Constituent Assembly', 'Salient Features and Sources of the Constitution',
        'Preamble: Text, Meaning and Judgments', 'Union and Its Territory', 'Citizenship', 'Fundamental Rights: Articles 12–30',
        'Constitutional Remedies and Writs', 'Directive Principles of State Policy', 'Fundamental Duties',
        'Amendment of the Constitution and the Basic Structure', 'Parliamentary System and Federalism', 'Centre–State Relations',
        'Inter-State Relations', 'Emergency Provisions: Articles 352, 356 and 360', 'The President', 'The Vice-President',
        'Prime Minister and the Council of Ministers', 'Parliament: Composition, Officers and Sessions',
        'Parliament: Law-Making, Money Bills and the Budget', 'Parliamentary Devices, Committees and Privileges',
        'Governor, Chief Minister and State Legislature', 'Special Provisions, Scheduled Areas and Tribal Areas',
        'Union Territories and Jammu and Kashmir', 'Supreme Court: Composition, Jurisdiction and Judicial Review',
        'High Courts, Subordinate Courts and Tribunals', 'Judicial Activism, PIL and Judicial Restraint', 'Panchayati Raj: 73rd Amendment',
        'Municipalities: 74th Amendment', 'Constitutional Bodies', 'Non-Constitutional Bodies',
        'Elections, Electoral Reforms and the Anti-Defection Law', 'Official Language and Other Provisions', 'Schedules of the Constitution',
        'Landmark Amendments and Judgments', 'Transparency and Accountability', 'Public Policy, Civil Services and Pressure Groups',
        'Rights of Women and Children', 'Rights of SCs, STs, Minorities and Other Groups', 'Criminal Law and Justice Reforms'],
    'Current events of national and international importance': ['How to Study Current Affairs', 'The United Nations System', 'Regional and Global Groupings', 'India and Its Neighbours', 'India and the Wider World', 'Military Exercises and Security Arrangements', 'Reports, Indices and Places in the News'],
    'History of India and Indian National Movement': ['Prehistoric India', 'Indus Valley (Harappan) Civilisation', 'The Vedic Age: Early and Later Vedic Society', 'Mahajanapadas, Buddhism and Jainism', "The Mauryan Empire: Administration and Ashoka's Dhamma", 'Post-Mauryan India: Shungas to Satavahanas', 'Sangam Age and South India', 'The Gupta Age', 'Early Medieval India: Harsha to the Rajputs', 'The Delhi Sultanate, 1206–1526', 'Vijayanagara, Bahmani and Regional Kingdoms', 'Bhakti and Sufi Movements', 'The Mughal Empire, 1526–1707', 'The Marathas and the Sikhs', 'Regional Powers of the 18th Century', 'European Arrival and British Expansion', 'Economic Impact of British Rule', 'Revolts before 1857 and the Revolt of 1857', 'Socio-Religious Reform Movements', 'Rise of Nationalism and the Moderates, 1885–1905', 'Extremists, Swadeshi and the Revolutionaries, 1905–1918', 'Gandhian Mass Movements and the Road to Independence', 'Governors-General, Viceroys and Their Measures', 'Education, Press and Commissions under British Rule', 'Integration of States and Post-Independence Consolidation', 'Temple Architecture', 'Sculpture and Painting', 'Music, Dance and Theatre', 'Literature, Languages and Philosophy', 'Festivals, Crafts and Cultural Heritage', 'UNESCO World Heritage and Intangible Heritage'],
    'Indian and World Geography: physical, social, economic': ["The Universe, Solar System and Earth's Motions", "Earth's Interior and Plate Tectonics", 'Rocks and Landforms', 'The Atmosphere: Layers, Heat and Pressure', 'Moisture, Clouds and Weather Systems', 'Climate Classification', 'Oceans', 'Soils and Biomes', 'Location and Physiography', 'Drainage Systems', 'Climate and the Monsoon', 'Soils and Natural Vegetation', 'Agriculture and Irrigation', 'Minerals and Energy Resources', 'Industries, Transport and Urbanisation', 'Continents at a Glance', 'Straits, Canals and Strategic Locations', 'World Resources and Economic Geography', 'Population, Migration and Settlements', 'Indian Society: Diversity and Social Issues'],
    'Economic and Social Development: sustainable development, poverty, inclusion, demographics, social sector initiatives': ['National Income and Growth', 'Money Supply and the Banking System', 'Monetary Policy and Inflation', 'Fiscal Policy and the Budget', 'Taxation and GST', 'External Sector', 'Financial Markets and Regulators', 'Planning and Economic Reforms', 'Poverty, Inequality and Inclusion', 'Agriculture and Food Management', 'Industry, Infrastructure and Services', 'Social Sector Initiatives', 'Sustainable Development and Demographics', 'International Economic Organisations'],
    'Environmental ecology, biodiversity and climate change': ['Ecology: Basic Concepts', 'Biodiversity: Levels, Hotspots and Conservation', 'Protected Areas and Biosphere Reserves', 'Species and IUCN Red List', 'Wetlands, Mangroves and Coral Reefs', 'Agriculture, Forests and Environment', 'Climate Change: Science and Impacts', 'The Climate Regime: UNFCCC to Paris', 'Ozone Layer and Other Atmospheric Agreements', 'Pollution: Air, Water, Soil and Noise', 'Waste Management', 'Environmental Laws, Bodies and Assessment', 'International Conventions and Organisations', 'Energy and the Environment'],
    'General Science': ['Physics in Everyday Life', 'Chemistry in Everyday Life', 'Cell Biology, Genetics and Evolution', 'Human Body and Health', 'Plants and Microorganisms', 'Space Technology', 'Biotechnology', 'Information and Digital Technology', 'Nuclear Technology', 'Defence Technology', 'Health Technology and Materials', 'Science Awards and Institutions'],
    'Comprehension': ['Reading Comprehension for CSAT', 'CSAT Structure and Strategy'],
    'Interpersonal skills including communication skills': ['Interpersonal and Communication Skills'],
    'Logical reasoning and analytical ability': ['Logical Reasoning and Analytical Ability'],
    'Decision making and problem solving': ['Decision Making and Problem Solving'],
    'General mental ability': ['General Mental Ability'],
    'Basic numeracy (Class 10 level), data interpretation (charts, graphs, tables, data sufficiency)': ['Basic Numeracy', 'Data Interpretation and Data Sufficiency'],
}}
WEB_SCOPE['kerala-set'] = 'Kerala SET Paper I (General Knowledge and Teaching Aptitude); Paper II is your postgraduate subject'
WEB_SECTIONS['kerala-set'] = lambda k: k.startswith('Paper I ')
WEB_SCOPE['gate'] = 'GATE 2027 General Aptitude, Engineering Mathematics and the CS, EE, ME, CE and EC papers'
READER += EM.READER_NEW
WEBBOOKS += EM.WEBBOOKS_NEW
WEB_PARTS.update(EM.WEB_PARTS_NEW)
WEB_SCOPE.update(EM.WEB_SCOPE_NEW)
READER += _N3.READER + _N4.READER + _N5.READER
WEBBOOKS += _N3.WEBBOOKS + _N4.WEBBOOKS + _N5.WEBBOOKS
WEB_PARTS.update(_N3.WEB_PARTS); WEB_PARTS.update(_N4.WEB_PARTS); WEB_PARTS.update(_N5.WEB_PARTS)
WEB_SCOPE.update(_N3.WEB_SCOPE); WEB_SCOPE.update(_N4.WEB_SCOPE); WEB_SCOPE.update(_N5.WEB_SCOPE)
WEB_COVER.update(EM.WEB_COVER_NEW)
WEB_COVER.update(_N3.WEB_COVER)
WEB_SCOPE['cuet-pg'] = 'CUET PG papers COQP11 (General), COQP12 (Management), LAQP01 (English), COQP08 (Commerce), SCQP19 (Mathematics) and SCQP09 (Computer Science)'
WEB_COVER.update({'GATE': {
    'Verbal aptitude': ['GATE GA: Grammar and Usage', 'GATE GA: Vocabulary, Idioms and Word Relations', 'GATE GA: Reading Comprehension and Narrative Sequencing'],
    'Quantitative aptitude': ['GATE GA: Arithmetic: Percentages, Ratios and Averages', 'GATE GA: Speed, Work and Rates', 'GATE GA: Data Interpretation', 'GATE GA: Counting and Probability Basics', 'GATE GA: Mensuration, Geometry and Basic Statistics'],
    'Analytical aptitude': ['GATE GA: Logic: Deduction and Induction', 'GATE GA: Analogies and Numerical Reasoning', 'GATE GA: Arrangements and Puzzles'],
    'Spatial aptitude': ['GATE GA: Spatial Aptitude in Words'],
    'Linear algebra': ['GATE Maths: Linear Algebra'],
    'Calculus': ['GATE Maths: Calculus', 'GATE Maths: Vector Calculus'],
    'Differential equations': ['GATE Maths: Ordinary Differential Equations', 'GATE Maths: Partial Differential Equations', 'GATE Maths: Laplace and Fourier Transforms'],
    'Complex variables': ['GATE Maths: Complex Variables'],
    'Probability and statistics': ['GATE Maths: Probability and Statistics'],
    'Numerical methods': ['GATE Maths: Numerical Methods'],
    'Core syllabus of the chosen paper (30+ papers, e.g. CS, EC, EE, ME, CE, CH, IN, PH, CY, MA, XE, XL)': ['GATE CS: Algorithms', 'GATE EE: Electrical Machines', 'GATE ME: Thermodynamics', 'GATE CE: Structural Analysis', 'GATE EC: Analog Circuits']},
  'CUETPG': {
    'Undergraduate syllabus of the subject (about 157 papers, including languages, sciences, commerce, humanities, M.Tech and Acharya papers)': ['CUET PG English: History of English and Indian Literatures', 'CUET PG Commerce: Financial and Corporate Accounting', 'CUET PG Maths: Groups, Rings and Fields', 'CUET PG CS: Data Structures'],
    'Language comprehension': ['CUET PG General: English Comprehension', 'CUET PG Management: English Grammar and Usage', 'CUET PG Management: Reading Comprehension and Verbal Ability'],
    'General awareness': ['CUET PG General: General Knowledge and Awareness', 'CUET PG General: Computer Basics'],
    'Mathematical and analytical skills': ['CUET PG General: General Aptitude and Logical Reasoning', 'CUET PG General: Logical Reasoning', 'CUET PG Management: Percentages, Profit and Interest', 'CUET PG Management: Data Interpretation', 'CUET PG Management: Data Sufficiency and Venn Diagrams']}})
WEB_COVER.update({'UPPC': {'Current affairs, Uttar Pradesh GK, governance and policies in UP': ['Current Affairs Digest: January 2027', 'Current Affairs Digest: December 2026', 'Current Affairs Digest: November 2026', 'Uttar Pradesh at a Glance', 'Administration and Schemes of Uttar Pradesh', 'Uttar Pradesh Governance: Legislature, Courts, Local Bodies and UP Police Organisation'], 'History, art and culture, geography, economy (including banking and insurance), static GK, awards, books': ['History of Uttar Pradesh', 'Geography of Uttar Pradesh', 'Economy and Agriculture of Uttar Pradesh', 'Culture and Tourism of Uttar Pradesh', 'Ancient and Early Medieval Uttar Pradesh: Prehistory to the Struggle for Kannauj', 'Uttar Pradesh under the Delhi Sultanate, the Mughals and the Nawabs of Awadh', 'Uttar Pradesh in the Freedom Struggle: 1857 to Quit India', 'Art, Architecture, Music, Dance and Crafts of Uttar Pradesh', 'Fairs, Festivals and Literary Heritage of Uttar Pradesh', 'Uttar Pradesh Physical Geography: Rivers, Relief, Soils, Climate and Minerals', 'Uttar Pradesh Forests, Wildlife Protected Areas and Ramsar Wetlands', 'The Revolt of 1857', 'The Gandhian Era, 1915–1947', 'Indian Geography', 'Money and Banking', 'Static GK', 'Awards and Honours', 'More Books and Authors'], 'General science, computer awareness': ['Motion, Force and Laws of Motion', 'Electricity', 'Acids, Bases and Salts', 'Life Processes', 'Health, Disease and Nutrition', 'Computer Organisation', 'Software and Operating Systems', 'Internet and Email', 'Networking and Cyber Security'], 'Grammar: sandhi, samas, karak, ling, vachan, upsarg-pratyay, tatsam-tadbhav, synonyms, antonyms': ['संधि', 'समास', 'कारक', 'लिंग और वचन', 'उपसर्ग और प्रत्यय', 'तत्सम और तद्भव', 'पर्यायवाची शब्द', 'विलोम शब्द'], 'Idioms and proverbs, one-word substitution, sentence correction, ras-chhand-alankar': ['मुहावरे और लोकोक्तियाँ', 'वाक्यांश के लिए एक शब्द', 'वर्तनी और वाक्य शुद्धि', 'रस: नौ रस, स्थायी भाव और रस के अंग', 'छंद: मात्रिक और वर्णिक छंद, दोहा से सवैया तक', 'अलंकार: शब्दालंकार और अर्थालंकार के मानक उदाहरण'], 'Unseen passage, Hindi literature': ['अपठित गद्यांश हल करने की विधि: चरणबद्ध पद्धति और उदाहरण', 'हिंदी साहित्य का इतिहास: आदिकाल से आधुनिक काल तक', 'प्रमुख हिंदी रचनाएँ और उनके रचनाकार'], 'Number system, simplification, fractions, LCM and HCF, percentage, ratio, average, interest, profit and loss, time and work, time and distance, mensuration': ['Number System', 'Simplification and Approximation', 'Decimals and Fractions', 'HCF and LCM', 'Percentage', 'Ratio and Proportion', 'Average', 'Simple and Compound Interest', 'Profit, Loss and Discount', 'Time and Work', 'Time, Speed and Distance', 'Mensuration: Plane Figures', 'Mensuration: Solids'], 'Data interpretation, number series, age': ['Data Interpretation', 'Number Series', 'Problems on Ages'], 'Decision making, arguments and conclusions, syllogism, Venn diagrams, data sufficiency, figure interpretation, series, direction, blood relations, seating arrangement, puzzles': ['Decision Making', 'Statement and Conclusion, Assumption and Course of Action', 'Syllogism', 'Venn Diagrams (Relationships Between Classes)', 'Data Sufficiency', 'Series: Numbers, Letters and Mixed', 'Direction Sense', 'Blood Relations', 'Seating Arrangement', 'Puzzles', 'Figural Analogy, Classification and Series']}, 'RRBJE': {'Number system, BODMAS, decimals and fractions': ['Number System', 'Decimals and Fractions', 'Simplification and Approximation'], 'LCM and HCF': ['HCF and LCM'], 'Ratio and proportion, percentages': ['Ratio and Proportion', 'Percentage'], 'Mensuration': ['Mensuration: Plane Figures', 'Mensuration: Solids'], 'Time and work, time and distance': ['Time and Work', 'Time, Speed and Distance', 'Problems on Trains', 'Boats and Streams'], 'Simple and compound interest, profit and loss': ['Simple and Compound Interest', 'Profit, Loss and Discount'], 'Algebra, geometry and trigonometry': ['Elementary Algebra', 'Geometry', 'Trigonometry'], 'Elementary statistics': ['Elementary Statistics'], 'Square root, age calculations, calendar and clock': ['Surds and Indices', 'Problems on Ages', 'Calendar', 'Clock'], 'Pipes and cisterns': ['Pipes and Cisterns'], 'Analogies, alphabetical and number series': ['Analogy', 'Series: Numbers, Letters and Mixed', 'The Alphabet: Positions and Pairs'], 'Coding and decoding, mathematical operations': ['Coding and Decoding', 'Mathematical Operations'], 'Relationships, syllogism, jumbling': ['Blood Relations', 'Syllogism', 'Jumbling: Words and Logical Order'], 'Venn diagrams, data interpretation and sufficiency': ['Venn Diagrams (Relationships Between Classes)', 'Interpretation of Graphs', 'Data Sufficiency'], 'Conclusions and decision making': ['Statement and Conclusion, Assumption and Course of Action', 'Decision Making'], 'Similarities and differences': ['Classification (Odd One Out)'], 'Analytical reasoning, classification, directions': ['Puzzles', 'Classification (Odd One Out)', 'Direction Sense'], 'Statement – arguments and assumptions': ['Statement and Conclusion, Assumption and Course of Action'], 'Current affairs in science and technology, sports, culture, personalities, economics, politics and other subjects of importance': ['Categories Examiners Use', 'A Monthly Routine', 'Current Affairs Digest: January 2027', 'Current Affairs Digest: December 2026', 'Current Affairs Digest: November 2026', 'Current Affairs Digest: October 2026', 'Current Affairs Digest: September 2026', 'Current Affairs Digest: August 2026', 'Current Affairs Digest: July 2026', 'Indian Railways GK', 'Games and Sports', 'Science and Technology: Space and Nuclear Programmes', 'Famous Personalities'], 'Indian geography, culture and history, Indian polity and constitution, Indian economy, environmental issues, sports, general scientific and technological developments': ['Indian Geography', 'Art, Culture and Monuments of India', 'Environment', 'Games and Sports', 'The Revolt of 1857', 'The National Movement, 1885–1919', 'The Gandhian Era, 1915–1947', 'Making of the Constitution', 'Fundamental Rights (Part III, Articles 12–35)', 'Parliament', 'Basic Concepts', 'Planning and Reforms'], 'Physics, Chemistry and Life Sciences up to Class 10 (CBSE)': ['Motion, Force and Laws of Motion', 'Gravitation', 'Work, Energy and Power', 'Heat and Temperature', 'Sound', 'Light: Reflection and Refraction', 'Electricity', 'Magnetism and Electromagnetism', 'Sources of Energy and Modern Physics', 'Matter and Its Nature', 'Structure of the Atom and the Periodic Table', 'Chemical Reactions and Equations', 'Acids, Bases and Salts', 'Metals and Non-metals', 'Carbon and Its Compounds', 'Everyday Chemistry and the Environment', 'The Cell', 'Tissues', 'Life Processes', 'Control, Coordination and Reproduction', 'Health, Disease and Nutrition', 'Ecology and Environment (Life Science)'], 'Branch syllabus: Civil Engineering': ['RRB JE Civil: Building Materials (Cement, Bricks, Stone, Steel and Timber)', 'RRB JE Civil: Concrete Technology (Water-Cement Ratio, Workability, Curing and Mix Grades)', 'RRB JE Civil: Surveying (Chain, Compass, Levelling, Theodolite and Contours)', 'RRB JE Civil: Soil Mechanics (Index Properties, Compaction, Consolidation, Shear and Bearing Capacity)', 'RRB JE Civil: Fluid Mechanics and Hydraulics', 'RRB JE Civil: Strength of Materials and Structural Analysis', 'RRB JE Civil: RCC Limit State Design (IS 456) and Steel Structures (IS 800)', 'RRB JE Civil: Railway Track and Highway Engineering', 'RRB JE Civil: Water Supply, Sanitation and Estimating Basics'], 'Branch syllabus: Mechanical Engineering': ['RRB JE Mechanical: Engineering Mechanics Essentials', 'RRB JE Mechanical: Strength of Materials Formulas', 'RRB JE Mechanical: Thermodynamics Laws and Gas Power Cycles', 'RRB JE Mechanical: IC Engines, Refrigeration and Air Conditioning', 'RRB JE Mechanical: Fluid Mechanics, Pumps and Hydraulic Turbines', 'RRB JE Mechanical: Theory of Machines — Gears, Belts, Governors, Flywheels and Cams', 'RRB JE Mechanical: Machine Design, Engineering Materials and Heat Treatment', 'RRB JE Mechanical: Manufacturing Processes and Metrology'], 'Branch syllabus: Electronics Engineering': ['RRB JE Electronics: Electronic Components and Materials', 'RRB JE Electronics: Semiconductor Diodes, BJTs and FETs', 'RRB JE Electronics: Amplifiers, Feedback, Oscillators and Power Supplies', 'RRB JE Electronics: Number Systems, Codes and Boolean Algebra', 'RRB JE Electronics: Combinational and Sequential Circuits, Logic Families and Converters', 'RRB JE Electronics: Operational Amplifiers and the 555 Timer', 'RRB JE Electronics: 8085 Microprocessor and 8051 Microcontroller', 'RRB JE Electronics: Electronic Measurements and Instruments', 'RRB JE Electronics: Network Theory and Signals and Systems Basics', 'RRB JE Electronics: Analog and Digital Communication Systems', 'RRB JE Electronics: Data Communication, Power Electronics and Consumer Electronics'], 'Branch syllabus: Computer Science and IT': ['RRB JE Computer Science: Computer Fundamentals, PC Hardware and Peripherals', 'RRB JE Computer Science: Data Representation and Computer Organisation', 'RRB JE Computer Science: Operating System Processes, Scheduling and Deadlocks', 'RRB JE Computer Science: Memory Management, Virtual Memory, Files and Disks', 'RRB JE Computer Science: DBMS Concepts, ER Model and Normalisation', 'RRB JE Computer Science: SQL, Transactions and Indexing', 'RRB JE Computer Science: Data Structures', 'RRB JE Computer Science: Algorithms, Sorting and Complexity', 'RRB JE Computer Science: Programming in C, C++ and Java', 'RRB JE Computer Science: Computer Networks and IP Addressing', 'RRB JE Computer Science: Internet and Web Technologies', 'RRB JE Computer Science: Software Engineering', 'RRB JE Computer Science: Information Security Basics'], 'Branch syllabus: Chemical & Metallurgical': ['RRB JE Chemical and Metallurgical: Atomic Structure, Periodic Table and Chemical Bonding', 'RRB JE Chemical and Metallurgical: Mole Concept, Gas Laws and Solutions', 'RRB JE Chemical and Metallurgical: Acids, Bases, pH and Volumetric Analysis', 'RRB JE Chemical and Metallurgical: Thermodynamics, Equilibrium and Kinetics', 'RRB JE Chemical and Metallurgical: Electrochemistry and Batteries', 'RRB JE Chemical and Metallurgical: Organic Chemistry, Polymers and Fuels', 'RRB JE Chemical and Metallurgical: Fluid Flow and Mechanical Operations', 'RRB JE Chemical and Metallurgical: Heat Transfer, Mass Transfer and Distillation', 'RRB JE Chemical and Metallurgical: Material Balance and Industrial Chemistry', 'RRB JE Chemical and Metallurgical: Water Treatment and Environmental Chemistry', 'RRB JE Chemical and Metallurgical: Crystal Structures, Defects and Mechanical Testing', 'RRB JE Chemical and Metallurgical: Phase Diagrams, the Iron-Carbon Diagram and Heat Treatment', 'RRB JE Chemical and Metallurgical: Ore Extraction, Iron and Steel Making and Alloys', 'RRB JE Chemical and Metallurgical: Corrosion, Non-Destructive Testing and Laboratory Instruments'], 'Branch syllabus: Electrical Engineering': ['RRB JE Electrical: Circuit Laws and Network Theorems', 'RRB JE Electrical: AC Fundamentals, Resonance and Three-Phase Circuits', 'RRB JE Electrical: Magnetic Circuits and Electromagnetic Induction', 'RRB JE Electrical: Measuring Instruments and Bridges', 'RRB JE Electrical: Transformer Principles, Tests and Efficiency', 'RRB JE Electrical: DC Generators and DC Motors', 'RRB JE Electrical: Induction Motors and Synchronous Machines', 'RRB JE Electrical: Power Generation and Transmission Lines', 'RRB JE Electrical: Distribution Systems, Switchgear and Protection', 'RRB JE Electrical: Utilisation, Railway Traction, Illumination and Basic Electronics'], 'General awareness, physics and chemistry, basics of computers and applications, basics of environment and pollution control': ['Current Affairs Digest: January 2027', 'Current Affairs Digest: December 2026', 'Motion, Force and Laws of Motion', 'Electricity', 'Chemical Reactions and Equations', 'Metals and Non-metals', 'Computer Organisation', 'Software and Operating Systems', 'MS Word in Detail', 'MS Excel in Detail', 'Internet and Email', 'RRB JE Environment: Ecosystems, Food Chains and Biogeochemical Cycles', 'RRB JE Environment: Air Pollutants, Control Devices and AQI', 'RRB JE Environment: Water Quality Parameters and Wastewater Treatment', 'RRB JE Environment: Solid, Hazardous, E-Waste and Noise Pollution', 'RRB JE Environment: Global Issues, Environmental Laws and Conventions']}, 'CAPF': {'General Mental Ability: logical reasoning, quantitative aptitude including numerical ability, and data interpretation': ['Analogy', 'Series: Numbers, Letters and Mixed', 'Coding and Decoding', 'Blood Relations', 'Direction Sense', 'Syllogism', 'Statement and Conclusion, Assumption and Course of Action', 'Seating Arrangement', 'Percentage', 'Ratio and Proportion', 'Simple and Compound Interest', 'Time and Work', 'Time, Speed and Distance', 'Data Interpretation'], 'General Science: general awareness, scientific temper, everyday scientific phenomena, information technology, biotechnology and environmental science': ['Motion, Force and Laws of Motion', 'Light: Reflection and Refraction', 'Electricity', 'Sources of Energy and Modern Physics', 'Acids, Bases and Salts', 'Carbon and Its Compounds', 'Everyday Chemistry and the Environment', 'The Cell', 'Life Processes', 'Health, Disease and Nutrition', 'Ecology and Environment (Life Science)', 'The Human Body: Systems in Brief'], 'Current events of national and international importance: culture, music, arts, literature, sports, governance, societal and developmental issues, industry, business, globalisation and international relations': ['Categories Examiners Use', 'A Monthly Routine', 'Current Affairs Digest: January 2027', 'Current Affairs Digest: December 2026', 'Current Affairs Digest: November 2026', 'Current Affairs Digest: October 2026', 'Current Affairs Digest: September 2026', 'Current Affairs Digest: August 2026', 'Current Affairs Digest: July 2026'], 'Indian Polity and Economy: the political system and Constitution of India, social systems and public administration, economic development in India, regional and international security issues, and human rights': ['Making of the Constitution', 'Fundamental Rights (Part III, Articles 12–35)', 'Directive Principles and Fundamental Duties', 'The Union Executive', 'Parliament', 'The Judiciary', 'Emergency Provisions', 'Elections and Constitutional Bodies', 'Basic Concepts', 'Money and Banking', 'Government Finance and Taxes', 'Planning and Reforms', 'The Five CAPFs, Assam Rifles and NSG: Roles and Origins', 'CAPF Internal Security Challenges: LWE, North-East, Terrorism, Cyber and Borders', "Constitutional and Legal Framework for India's Internal Security", 'Human Rights Framework: UDHR, PHRA 1993, NHRC and Arrest Safeguards', 'India and International Security: Peacekeeping, Nuclear Doctrine and Arms Control', 'Disaster Management in India: DM Act 2005, NDMA and NDRF'], 'History of India: social, economic and political aspects, the growth of nationalism and the freedom movement': ['Prehistoric India and the Indus Valley Civilisation', 'The Vedic Age', 'Buddhism, Jainism and the Mahajanapadas', 'The Mauryan Empire', 'The Gupta Empire', 'The Delhi Sultanate', 'The Mughal Empire', 'The Coming of the Europeans and British Rule', 'The Revolt of 1857', 'The National Movement, 1885–1919', 'The Gandhian Era, 1915–1947'], 'Indian and World Geography: physical, social and economic geography of India and the world': ['Indian Geography', 'World Geography', 'River Systems', 'Multipurpose Projects and Dams', 'Conservation: Parks, Reserves and Wetlands', 'Population and Society (Census Facts)'], 'Part A (80 marks, English or Hindi): essays on modern Indian history (especially the freedom struggle), geography, polity and economy, security and human rights, and analytical ability': ['UPSC CAPF Paper II: Pattern, Marking and Exam Approach', 'CAPF Essay Writing: Structure, Planning and Typical Themes', 'CAPF Argumentative Writing and Report Writing', 'CAPF Internal Security Challenges: LWE, North-East, Terrorism, Cyber and Borders', 'Human Rights Framework: UDHR, PHRA 1993, NHRC and Arrest Safeguards', 'The Gandhian Era, 1915–1947'], 'Part B (120 marks, English only): comprehension, précis writing, developing counter-arguments, simple grammar and other aspects of language testing': ['CAPF Comprehension Techniques for Part B', 'CAPF Précis Writing: Rules and a Worked Example', 'CAPF Developing Counter-Arguments: Method and Worked Illustration', 'CAPF Grammar and Language Skills: Rules for Part B']}})
WEB_COVER.update({
 'KTET': {
  'Development, heredity and environment, socialisation; Piaget, Vygotsky and Kohlberg': ['KTET: Categories, Pattern and Qualifying Marks', 'Concept and Principles of Development', 'Heredity and Environment', 'Socialisation: Family, Teachers and Peers', "Piaget's Theory of Cognitive Development", "Vygotsky's Socio-cultural Theory", "Kohlberg's Theory of Moral Development"],
  'Learning theories, motivation, intelligence and individual differences': ['Child-Centred and Progressive Education; Other Learning Theorists', 'Intelligence, Language and Thought, and Gender', 'How Children Think and Learn; Why Children Fail', "Basic Processes of Teaching and Learning; Children's Learning Strategies", 'Cognition, Emotions, Motivation and Factors in Learning'],
  'Inclusive education and children with special needs': ['Inclusive Education: Concept, Laws and Classroom Practice', 'Children with Learning Difficulties, Impairments and Special Abilities'],
  'Kerala curriculum approach: constructivism, critical pedagogy, issue-based learning': ["Kerala's Approach to Teaching: Constructivism, Critical Pedagogy and Issue-Based Learning"],
  'Continuous evaluation, learning outcomes and portfolios': ['Continuous Evaluation, Learning Outcomes and Portfolios in Kerala Schools', 'Assessment for Learning: CCE and School-Based Assessment'],
  'Language I: Malayalam comprehension, grammar, literature and language pedagogy': ['Teaching Malayalam: Language Pedagogy for KTET', 'Malayalam: Correct Word Forms and Sentence Errors', 'Malayalam: Synonyms and Antonyms', 'Malayalam: Gender, Number and Joining of Words', 'Malayalam: Idioms, Proverbs and Translation', 'Malayalam: Literature Basics'],
  'Language II: English comprehension, grammar and language pedagogy': ['Language Comprehension in CTET: Unseen Prose, Poems and Discourse', 'Language Acquisition and Language Learning', 'Listening, Speaking, Reading and Writing (LSRW)', 'Teaching Grammar, Methods and Approaches', 'Teaching–Learning Materials, Diverse Classrooms, Evaluation and Remedial Teaching'],
  'Content up to the relevant classes and mathematics pedagogy': ['CTET Maths Content: Paper I and Paper II Checklists', 'Nature of Mathematics and Mathematical Thinking', 'Place of Mathematics in the Curriculum and the Language of Mathematics', 'Community Mathematics, Teaching Methods and Learning Materials', 'Evaluation, Diagnostic and Remedial Teaching in Mathematics'],
  'EVS content and pedagogy (Category I); science or social science content and pedagogy (Category II)': ['EVS Content: Family and Friends (Relationships, Work and Play, Animals, Plants)', 'EVS Content: Food, Shelter, Water, Travel and Things We Make and Do', 'EVS Pedagogy: Concept, Scope and Approaches', 'EVS Pedagogy: Activities, Experimentation, CCE, Materials and Problems', 'CTET Science and Social Studies: Content Checklists (Classes 6–8)', 'Science Pedagogy: Nature of Science, Aims and Approaches', 'Social Studies Pedagogy: Concept, Nature and Approaches'],
  'Adolescent psychology, learning theories and teacher aptitude': ['Adolescent Learners and Teacher Aptitude (Categories III and IV)']},
 'KSET': {
  'History of India and Kerala, including the freedom struggle and the Kerala renaissance': ['Kerala SET: Pattern, Eligibility and Qualifying Marks', 'Paper I Part A: What General Knowledge Covers and How to Prepare', 'Ancient and Medieval Kerala', 'Travancore and Kochi', 'Renaissance and Social Reform Movements', 'Kerala after 1956', 'The Revolt of 1857', 'The National Movement, 1885–1919', 'The Gandhian Era, 1915–1947'],
  'Geography of India and Kerala': ['Geography of Kerala', 'Indian Geography', 'River Systems', 'Conservation: Parks, Reserves and Wetlands'],
  'Indian Constitution, governance and local government': ['The Preamble', 'Fundamental Rights (Part III, Articles 12–35)', 'Directive Principles and Fundamental Duties', 'Local Government', 'Kerala Governance and System of Administration', 'Schedules and Important Amendments'],
  'Indian economy': ['Basic Concepts', 'Money and Banking', 'Government Finance and Taxes', 'Planning and Reforms'],
  'General science': ['Health, Disease and Nutrition', 'The Human Body: Systems in Brief', 'Electricity', 'Scientists and Discoveries'],
  'Current affairs': ['Categories Examiners Use', 'A Monthly Routine', 'Current Affairs Digest: January 2027', 'Current Affairs Digest: December 2026', 'Current Affairs Digest: November 2026', 'Current Affairs Digest: October 2026', 'Current Affairs Digest: September 2026', 'Current Affairs Digest: August 2026', 'Current Affairs Digest: July 2026'],
  'The learner (adolescent), educational psychology and learning theories': ['Adolescent Learners and Teacher Aptitude (Categories III and IV)', 'Learner Characteristics and Factors Affecting Teaching', "Piaget's Theory of Cognitive Development", 'Cognition, Emotions, Motivation and Factors in Learning'],
  'Teaching methods, skills and micro-teaching': ['Paper I Part B: Teaching Aptitude for Kerala SET', 'Teaching: Concept, Objectives and Levels', 'Methods of Teaching in Higher Education and Online Platforms'],
  'Evaluation: validity, reliability, formative and summative': ['Teaching Support Systems and Evaluation in Higher Education', 'Assessment for Learning: CCE and School-Based Assessment'],
  'Classroom communication and educational technology': ['Communication: Meaning, Types and Models', 'Effective and Classroom Communication; Barriers'],
  'Education policy: NEP 2020, RTE Act': ['Inclusive Education: Concept, Laws and Classroom Practice', 'Paper I Part B: Teaching Aptitude for Kerala SET']}})
# Past-paper trend: questions per subject in Prelims GS Paper I (classification varies by a few questions between analysts)
FIN.apply_books(globals())
WEB_PARTS.update(_PC.WEB_PARTS); WEB_COVER.update(_PC.WEB_COVER); WEB_SCOPE.update(_PC.WEB_SCOPE)
_GX.web(WEB_PARTS, WEB_COVER)
WEB_PYQ = {'upsc-prelims': dict(
    years=[2015, 2016, 2017, 2018, 2019, 2020, 2021, 2022, 2023, 2024, 2025, 2026],
    rows=[('Polity', [14, 5, 22, 15, 13, 15, 18, 11, 15, 19, 14, 11]), ('Economy', [17, 17, 18, 20, 21, 22, 14, 16, 16, 13, 18, 11]),
          ('Environment & Ecology', [18, 22, 14, 15, 18, 19, 18, 18, 16, 13, 15, 13]), ('Science & Technology', [10, 14, 10, 12, 15, 13, 13, 15, 10, 11, 13, 20]),
          ('History', [12, 10, 9, 14, 11, 14, 14, 9, 7, 7, 14, 18]), ('Art & Culture', [4, 7, 5, 7, 5, 5, 10, 7, 8, 4, 2, 4]),
          ('Geography', [14, 4, 7, 6, 8, 9, 9, 10, 15, 20, 13, 8]), ('International Relations', [9, 11, 7, 7, 4, 3, 2, 11, 10, 6, 8, 11]),
          ('Indian Society', [2, 10, 8, 4, 5, 2, 2, 3, 3, 7, 3, 0])],
    src=('Legacy IAS: UPSC Prelims trend analysis 2015–2026', 'https://www.legacyias.com/upsc-prelims-trend-analysis-2015-2026/'),
    papers='https://upsc.gov.in/examinations/previous-question-papers')}


PYQ_PARTS = {'rrb-ntpc': ['ntpc_pyq'], 'ssc-gd': ['gd_pyq'], 'tnpsc-group-4': ['tng4_pyq'], 'rajasthan-cet-graduation-level': ['rjcet_pyq'],
             'bpsc-cce': ['bpsc_pyq'], 'jee-main': ['jeem_pyq'], 'kerala-psc': ['klsi_pyq'], 'mpsc-group-c': ['mpscc_pyq'], 'bank-exams': ['ibpsrrb_pyq'],
             'upsc-ese': ['ese_pyq'], 'mba-entrance': ['xat_pyq', 'cmat_pyq'], 'ca-foundation': ['caf_pyq']}  # Jan-Feb 2027 exam packs, added as the last part of each book
PYQ_TRENDS = json.load(open(os.path.join(TOOLS, 'pyq_trends.json'), encoding='utf-8'))  # per book: past-paper topic counts per exam


def _pyq_table(years, rows):
    head = ''.join(f'<th class="r">{e(str(y))}</th>' for y in years)
    cell = lambda v: '–' if v is None else (str(int(v)) if isinstance(v, float) and v == int(v) else str(v))
    body = ''.join(f'<tr><td>{e(n)}</td>' + ''.join(f'<td class="r">{cell(v)}</td>' for v in vals) + '</tr>' for n, vals in rows)
    return f'<div class="tw"><table class="cov"><thead><tr><th>Topic</th>{head}</tr></thead><tbody>{body}</tbody></table></div>'


def _pyq_panel(bslug):
    out = ''
    d = WEB_PYQ.get(bslug)
    if d:
        head = ''.join(f'<th class="r">{y}</th>' for y in d['years'])
        body = ''.join(f'<tr><td>{e(n)}</td>' + ''.join(f'<td class="r">{v}</td>' for v in vals) + '</tr>' for n, vals in d['rows'])
        out += (f'<div class="panel"><h2>Past papers: questions per subject, {d["years"][0]}–{d["years"][-1]}</h2>'
                f'<p style="margin-top:6px">How many of the 100 GS Paper I questions came from each subject in each year. Use it to decide where to spend your time; the mix changes every year, so cover everything.</p>'
                f'<div class="tw"><table class="cov"><thead><tr><th>Subject</th>{head}</tr></thead><tbody>{body}</tbody></table></div>'
                f'<p class="small muted">Source: <a href="{d["src"][1]}">{e(d["src"][0])}</a>. Analysts classify mixed questions differently, so counts can differ by a few. '
                f'Download the actual papers from the <a href="{d["papers"]}">UPSC official previous question papers page</a>. Every topic page in this study material ends with an "Asked in past papers" box where the topic has been examined.</p></div>')
    for p in PYQ_TRENDS.get(bslug, []):
        host = lambda u: re.sub(r'^https?://(www\.)?', '', u).split('/')[0]
        srcs = '; '.join(e(t) + ': ' + ', '.join(f'<a href="{e(u)}">{e(host(u))}</a>' for u in us) for t, us in p['src'])
        out += (f'<div class="panel"><h2>Past papers: {e(p["label"])}, questions per topic</h2>'
                f'<p style="margin-top:6px">How many questions came from each topic in each past paper. Use it to decide where to spend your time; the mix changes every year, so cover everything. '
                f'A dash means the source did not count that topic separately.</p>{_pyq_table(p["years"], p["rows"])}'
                f'<details class="small muted"><summary>How these counts were made</summary><p>{e(re.sub(r'\bnull = ', 'A dash (—) means ', p["note"]))}</p></details>'
                f'<p class="small muted">Sources: {srcs}. These are coaching and A2Z Prep counts of past papers, not official figures.</p></div>')
    return out


_N5.extend(WEB_PARTS, _N4)


def book_parts(mb, bslug):
    extra = [('Exam countdown 2027: past-paper trends, likely questions and revision plan', PYQ_PARTS[bslug])] if bslug in PYQ_PARTS else []
    pf = pool_book_files(bslug)
    deep = [('In depth: detailed chapters for topics in your syllabus', pf)] if pf else []
    return _book_parts(mb, bslug) + deep + extra


def _book_parts(mb, bslug):
    if bslug in WEB_PARTS:
        return WEB_PARTS[bslug]
    if bslug == 'nda-cds':
        return [('Part A: Mathematics', mb.BOOKS['NDA-A']['chapters']), ('Part B: English', mb.BOOKS['NDA-B']['chapters']),
                ('Part C: General Knowledge', mb.BOOKS['NDA-C']['chapters'])]
    key = dict((w[0], w[3]) for w in WEBBOOKS)[bslug]
    return [(None, mb.BOOKS[key]['chapters'])]


DEEPER = {'history': ['upsc-history-ancient-india', 'upsc-history-medieval-india', 'upsc-history-modern-india-national-movement', 'upsc-art-and-culture'],
          'polity': ['upsc-polity-constitutional-framework', 'upsc-polity-political-system', 'upsc-polity-judiciary-local-government-bodies', 'upsc-governance-rights-issues'],
          'economy': ['upsc-economy-macro-money-public-finance', 'upsc-economy-economic-social-development'],
          'geography': ['upsc-geography-physical', 'upsc-geography-of-india', 'upsc-geography-world-economic-social'],
          'general-science': ['upsc-science-basics', 'upsc-science-technology-in-news'],
          'current-affairs': ['upsc-current-events-international-relations'],
          'static-gk': ['upsc-art-and-culture', 'upsc-current-events-international-relations']}
BASIC = {}
for _b, _ds in DEEPER.items():
    for _d in _ds:
        BASIC.setdefault(_d, []).append(_b)


def level_note(cslug, chap_of):
    lk = lambda xs: ', '.join(f'<a href="/study/{x}/">{e(chap_of[x]["title"])}</a>' for x in xs if x in chap_of)
    if cslug in BASIC:
        return (f'<p class="lvl"><span class="lvtag up">UPSC level</span> In depth, for UPSC and state PSC exams. '
                f'For a quicker basic version (SSC, Railway, Bank, Defence level), read: {lk(BASIC[cslug])}.</p>')
    if cslug in DEEPER:
        return (f'<p class="lvl"><span class="lvtag">Basic level</span> For SSC, Railway, Bank, Defence and state exams. '
                f'Preparing for UPSC? Read the in-depth version: {lk(DEEPER[cslug])}.</p>')
    return ''


WEB_COVER.update(TCH.WEB_COVER)
WEB_COVER.update(PSU.WEB_COVER)
WEB_COVER.update(PS2.WEB_COVER)


from fuller_notes import IN_CHAPTER as _IN_CHAPTER


def _short_sec(x):
    """A note section too short to stand as its own page (under 300 words): it is shown in full on its chapter page."""
    if x['title'] in _IN_CHAPTER.get(x['url'].split('/')[2], ()):
        return True  # made fuller, but kept on its chapter page (tools/fuller_notes.py)
    return len(re.sub(r'<[^>]+>', ' ', x['html']).split()) < 300


def _topic_gist(h):
    """What a topic covers, in its own first sentences and its sub-headings."""
    h = re.sub(r'<(script|style|svg|figure|details)\b.*?</\1>', '', h, flags=re.S)
    txt = lambda x: re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', '', x))).strip()
    first = next((t for t in (txt(x) for x in re.findall(r'<p[^>]*>(.*?)</p>', h, re.S)) if len(t) > 80 and not t.startswith('Source')), '')
    out = ''
    for sen in re.split(r'(?<=[.?!])\s+(?=[A-Z“"])', first):
        if out and len(out) + len(sen) > 330: break
        out += (' ' if out else '') + sen
    if len(out) > 420: out = ''
    subs = [t for t in (txt(x) for x in re.findall(r'<h3[^>]*>(.*?)</h3>', h, re.S)) if t and len(t) < 90 and t.lower() not in ('sources', 'remember')][:7]
    return (f'<p class="small" style="margin:4px 0 0">{e(out)}</p>' if out else '') + (f'<p class="small muted" style="margin:2px 0 8px">Inside: {e("; ".join(subs))}.</p>' if len(subs) > 1 else '')


def build_reader():
    load_study()
    topic_notes()
    mb = _mb()
    chap_of = {c['slug']: c for c in STUDY['chapters']}
    file_chap = {f: c['slug'] for c in STUDY['chapters'] for f in c['files']}
    seq, toc = {}, {}
    for bslug, btitle, exams, _ in WEBBOOKS:
        order, parts = [], []
        for ptitle, files in book_parts(mb, bslug):
            groups = []
            for f in files:
                c = file_chap[f]
                if groups and groups[-1][0] == c:
                    groups[-1][1].extend(STUDY['by_file'][f])
                else:
                    groups.append((c, list(STUDY['by_file'][f])))
            parts.append((ptitle, groups))
            for c, ss in groups:
                order += [s['url'] for s in ss]
        seq[bslug], toc[bslug] = order, parts
    titles = {s['url']: s['title'] for c in STUDY['chapters'] for s in c['secs']}
    nbooks = {b[0]: b[1] for b in WEBBOOKS}

    # topic pages
    for c in STUDY['chapters']:
        ss = c['secs']
        for i, s in enumerate(ss):
            prev = ss[i - 1] if i else None
            nxt = ss[i + 1] if i + 1 < len(ss) else None
            pv_url = prev['url'] if prev else f"/study/{c['slug']}/"
            pv_t = prev['title'] if prev else c['title']
            nx_url = nxt['url'] if nxt else '/study-material/#by-subject'
            nx_t = nxt['title'] if nxt else 'All study material'
            pn = (f'<a class="pv" href="{pv_url}"><span>Previous</span>{e(pv_t)}</a>'
                  f'<a class="nx" href="{nx_url}"><span>Next</span>{e(nx_t)}</a>')
            bk = {}
            for b, order in seq.items():
                if s['url'] in order:
                    j = order.index(s['url'])
                    bk[b] = [nbooks[b], order[j - 1] if j else '', titles.get(order[j - 1], '') if j else '',
                             order[j + 1] if j + 1 < len(order) else '', titles.get(order[j + 1], '') if j + 1 < len(order) else '', j + 1, len(order)]
            side = ''.join(f'<li><a href="{x["url"]}"' + (' aria-current="page"' if k == i else '') + f'>{e(x["title"])}</a></li>' for k, x in enumerate(ss))
            ld = None
            if AUTH and not NOTES_OPEN:
                pre, rest = _split_preview(s['html'])
                lockcard = ('<div class="lockcard" data-lockcard><h2>Sign in free to read the full topic</h2>'
                            '<p>A2Z Prep study material is free. Sign in once with your Google account to read every topic for every exam.</p>'
                            f'<a class="btn" href="/login/#next={s["url"]}" data-signin>Continue with Google</a></div>')
                body_html = pre + (f'<div class="locked" data-locked>{rest}</div>{lockcard}' if rest else '')
                ld = [{'@context': 'https://schema.org', '@type': 'Article', 'headline': s['title'], 'isAccessibleForFree': False,
                       'publisher': {'@type': 'Organization', 'name': 'A2Z Prep', 'url': SITE},
                       'hasPart': {'@type': 'WebPageElement', 'isAccessibleForFree': False, 'cssSelector': '.locked'}}] if rest else None
            else:
                body_html = s['html']
            inbooks = ''.join(f'<a href="/study-material/{b}/">{e(nbooks[b])}</a>' for b in bk)
            inb = ''  # list of other exams' books removed: not useful to the reader
            tsl = NOTE_TOPIC.get(s['url'])
            md = re.match(r'Current Affairs Digest: (\w+ 20\d\d)$', s['title'])
            if md and os.path.isdir(os.path.join(ROOT, 'current-affairs', md.group(1).lower().replace(' ', '-'))):
                inb += f'<p class="small inb"><a href="/current-affairs/{md.group(1).lower().replace(" ", "-")}/">All {e(md.group(1))} current affairs, day by day, with a quiz →</a></p>'
            if md and os.path.exists(os.path.join(TOOLS, 'mocks', _caf(md.group(1)))):
                inb += f'<p class="small inb"><a href="/mock-tests/current-affairs-{md.group(1).lower().replace(" ", "-")}-test/">Take the {e(md.group(1))} current affairs test: 30 questions with solutions →</a></p>'
            if tsl:
                inb += f'<p class="small inb"><a href="{TOPIC[tsl]["url"]}">Practise {len(TOPIC[tsl]["qs"])} {e(TOPIC[tsl]["name"])} questions with solutions →</a></p>'
            body = (f"<section><div class=\"wrap reader\" data-books='{e(json.dumps(bk, ensure_ascii=False))}'>"
                    f"<aside class=\"rtoc\"><details open><summary>{e(c['title'])}</summary><ol>{side}</ol>"
                    f"<p class=\"small\"><a href=\"/study/{c['slug']}/\">Chapter overview</a> · <a href=\"/study-material/#by-subject\">All study material</a></p></details></aside>"
                    f"<article class=\"prose\"><p class=\"eyebrow\"><a href=\"/study/{c['slug']}/\">{e(c['title'])}</a> · topic {i + 1} of {len(ss)}</p>"
                    f"<div class=\"bookbar\" hidden></div><h1>{e(s['title'])}</h1>{level_note(c['slug'], chap_of)}{body_html}"
                    f"<nav class=\"pn\" aria-label=\"Previous and next topic\">{pn}</nav>{inb}</article></div></section>")
            if _short_sec(s):  # merged into the chapter page; this address forwards there
                anchor = s['url'].rstrip('/').rsplit('/', 1)[1]
                to = f"/study/{c['slug']}/#{anchor}"
                write(s['url'] + 'index.html', f'<!doctype html><html lang="en"><head><meta charset="utf-8"><title>{e(s["title"])} | {e(c["title"])}</title><link rel="canonical" href="{SITE}/study/{c["slug"]}/"><meta http-equiv="refresh" content="0;url={to}"></head><body><p>This topic is now part of the chapter page: <a href="{to}">{e(s["title"])}</a></p></body></html>')
                continue
            write(s['url'], page(s['url'], f"{s['title']} | {c['title']} Study Material | A2Z Prep", study_desc(s, c), body,
                                 crumbs=[('/', 'Home'), ('/study-material/', 'Study material'), (f"/study/{c['slug']}/", c['title']), (s['url'], s['title'])], jsonld=ld, nav='/study-material/'))
        _href = lambda x: f"/study/{c['slug']}/#" + x['url'].rstrip('/').rsplit('/', 1)[1] if _short_sec(x) else x['url']
        lst = ''.join(f'<li><a href="{_href(x)}">{e(x["title"])}</a></li>' for x in ss)
        full, anylock = '', False
        for x in ss:
            if not _short_sec(x): continue
            anc = x['url'].rstrip('/').rsplit('/', 1)[1]
            if AUTH and not NOTES_OPEN:
                pre, rest = _split_preview(x['html'])
                xh = pre + (f'<div class="locked" data-locked>{rest}</div>' if rest else ''); anylock = anylock or bool(rest)
            else:
                xh = x['html']
            full += f'<h2 id="{anc}">{e(x["title"])}</h2>{xh}'
        if anylock:
            full += ('<div class="lockcard" data-lockcard><h2>Sign in free to read the full chapter</h2>'
                     '<p>A2Z Prep study material is free. Sign in once with your Google account to read every topic for every exam.</p>'
                     f'<a class="btn" href="/login/#next=/study/{c["slug"]}/" data-signin>Continue with Google</a></div>')
        if not full:
            lst = ''.join(f'<li><a href="{_href(x)}">{e(x["title"])}</a>{_topic_gist(x["html"])}</li>' for x in ss)
        body = (f"<section><div class=\"wrap prose\" style=\"max-width:860px\"><p class=\"eyebrow\">Study material</p><h1>{e(c['title'])}</h1>{level_note(c['slug'], chap_of)}{c['intro']}"
                f"<h2>Topics in this chapter ({len(ss)})</h2><ol class=\"chlist\">{lst}</ol>{full}"
                f"<div class=\"btns\" style=\"margin-top:16px\"><a class=\"btn\" href=\"{_href(ss[0])}\">Start reading</a><a class=\"btn ghost\" href=\"/study-material/#by-subject\">All study material</a></div></div></section>")
        write(f"/study/{c['slug']}/", page(f"/study/{c['slug']}/", f"{c['title']}: Free Study Material for Competitive Exams | A2Z Prep",
                                           _chap_desc(c, ss),
                                           body, crumbs=[('/', 'Home'), ('/study-material/', 'Study material'), (f"/study/{c['slug']}/", c['title'])], nav='/study-material/'))

    # library index
    total = sum(len(c['secs']) for c in STUDY['chapters'])
    grp = ''
    for g in dict.fromkeys(c['group'] for c in STUDY['chapters']):
        grp += f'<h3 style="margin-top:18px">{e(g)}</h3><div class="grid3" style="margin-top:10px">' + ''.join(
            f'<a class="card" href="/study/{c["slug"]}/"><h3>{e(c["title"])}</h3><p class="muted small">{len(c["secs"])} topics' + (' · UPSC level' if c['slug'] in BASIC else ' · Basic level' if c['slug'] in DEEPER else '') + '</p></a>'
            for c in STUDY['chapters'] if c['group'] == g) + '</div>'
    write('/study/', '<!doctype html><html lang="en"><head><meta charset="utf-8"><title>Study material | A2Z Prep</title>'
          f'<link rel="canonical" href="{SITE}/study-material/">'
          '<meta http-equiv="refresh" content="0; url=/study-material/#by-subject"></head>'
          '<body><p>Moved to <a href="/study-material/#by-subject">Study material</a>.</p></body></html>')
    PAGES.remove('/study/')

    # exam study-material pages
    for bslug, btitle, exams, _ in WEBBOOKS:
        tocs = ''
        for ptitle, groups in toc[bslug]:
            inner = ''
            for c, ss in groups:
                inner += (f'<details class="bch"><summary><b>{e(chap_of[c]["title"])}</b> <span class="muted small">({len(ss)} topics)</span></summary><ol>'
                          + ''.join(f'<li><a href="{x["url"]}#b={bslug}">{e(x["title"])}</a></li>' for x in ss) + '</ol></details>')
            tocs += (f'<h3 style="margin-top:18px">{e(ptitle)}</h3>' if ptitle else '') + inner
        cov, pending = '', 0
        for x in exams:
            rows = ''
            for subj, items in S[x].get('official', {}).items():
                if bslug in WEB_SECTIONS and not WEB_SECTIONS[bslug](subj):
                    continue
                rows += f'<tr class="sub"><th colspan="2">{e(subj)}</th></tr>'
                for it in items:
                    hs = WEB_COVER.get(x, {}).get(it) or mb.COVER.get(x, {}).get(it, []) or [h for h in _N4.auto(x, subj, it, STUDY['chapters']) if h in STUDY['by_head']]
                    missing = [h for h in hs if h not in STUDY['by_head']]
                    assert not missing, ('coverage heading not found', bslug, missing)
                    links = '; '.join(f'<a href="{STUDY["by_head"][h]}#b={bslug}">{e(h)}</a>' for h in hs)
                    pending += 0 if links else 1
                    if hs and PLAN.setdefault(x, {'book': bslug, 'subj': {}})['book'] == bslug:
                        wm = re.findall(r'\((\d+)\)', it)
                        PLAN[x]['subj'].setdefault(subj, []).append({'t': it, 'w': int(wm[-1]) if wm else 0, 'l': [[h, f'{STUDY["by_head"][h]}#b={bslug}'] for h in hs]})
                    rows += f'<tr><td>{e(it)}</td><td>{links or "<span class=muted>Being written: coming soon</span>"}</td></tr>'
            cov += f'<h3 style="margin-top:16px">{e(SHORT[x])}</h3><div class="tw"><table class="cov"><thead><tr><th>{'Syllabus point' if x in REPORTED else 'Official syllabus point'}</th><th>Read it here</th></tr></thead><tbody>{rows}</tbody></table></div>'
        n = len(seq[bslug])
        guides = f'<a class="btn ghost" href="/tools/study-planner/#exam={exams[0]}">Make a study timetable</a>' + ''.join(f'<a class="btn ghost" href="/{SLUG[x]}/">{SHORT[x]} exam guide</a><a class="btn ghost" href="{prac_url(x)}">{SHORT[x]} practice</a>' for x in exams)
        body = (f"<section><div class=\"wrap stack\" style=\"max-width:900px\"><div><p class=\"eyebrow\">Free study material · read online</p><h1>{e(btitle)} Study Material</h1>" +
                (f"<p class=\"lead\">Theory for {e(SHORT[exams[0]])}: {e(WEB_SCOPE[bslug])}. It has {n} short topics you can read one after another, based on the syllabus as reported. " if exams[0] in REPORTED else f"<p class=\"lead\">Complete theory for every point of the official {e(WEB_SCOPE.get(bslug) or ' and '.join(SHORT[x] for x in exams))} syllabus, in {n} short topics you can read one after another. " if not pending else
                 f"<p class=\"lead\">Being written part by part, to cover every point of the official {e(WEB_SCOPE.get(bslug) or ' and '.join(SHORT[x] for x in exams))} syllabus. Ready now: {e('; '.join(p for p, _ in toc[bslug]))} ({n} topics). The syllabus table below shows what is covered and what is coming. ") +
                f"Each topic has the rules, examples and the common traps. Practise each topic on the website the same day.</p>"
                f"<div class=\"btns\"><a class=\"btn\" href=\"{seq[bslug][0]}#b={bslug}\" data-start=\"{bslug}\">Start reading</a>{guides}</div></div>"
                f"<div class=\"panel\"><h2>Contents</h2>{tocs}</div>"
                f"<div class=\"panel\"><h2>{'Syllabus as reported' if exams[0] in REPORTED else 'Official syllabus'}: where each point is covered</h2>{cov}</div>{_pyq_panel(bslug)}</div></section>")
        write(f'/study-material/{bslug}/', page(f'/study-material/{bslug}/', f'{btitle} Study Material: Free, Read Online | A2Z Prep',
                                                f'Free {btitle} study material online: {n} topics covering {"the reported" if exams[0] in REPORTED else "every point of the official"} syllabus, with rules, examples and traps. Free to read, no sign-in needed.',
                                                body, crumbs=[('/', 'Home'), ('/study-material/', 'Study material'), (f'/study-material/{bslug}/', btitle)], nav='/study-material/'))

    # study material landing
    cards = ''
    for bslug, btitle, exams, _ in WEBBOOKS:
        nch = sum(len(gs) for _, gs in toc[bslug])
        cards += (f'<article class="card"><div class="top"><h3>{e(btitle)}</h3><span class="badge">{len(seq[bslug])} topics</span></div>'
                  f'<p>Every point of the official syllabus, in {nch} chapters. Read online, topic by topic.</p>'
                  f'<div class="links"><a class="pri" href="/study-material/{bslug}/">Open the study material</a>'
                  + ''.join(f'<a href="/{SLUG[x]}/">{SHORT[x]} guide</a>' for x in exams) + '</div></article>')
    have = {x for w in WEBBOOKS for x in w[2]}
    first_d = {}
    for u in sorted(UPC, key=lambda u: u['d']):
        first_d.setdefault(u['code'], u['d'])
    soon = ', '.join(SHORT[k] for k in sorted((k for k in ORDER if k not in have), key=lambda k: (first_d.get(k, '9999'), ORDER.index(k)))[:6])
    body = (f"<section><div class=\"wrap stack\"><div><p class=\"eyebrow\">Free study material</p><h1>Free Study Material for Job and Admission Exams</h1>"
            f"<p class=\"lead\">Complete study material you read right here on the website: clear theory for every point of the official syllabus, aligned with recent papers and our practice questions. Read it in the order of your exam, or by subject. Free to read, with no sign-in needed.</p>"
            f"<p class=\"updated\">Last updated {UPDATED}</p><div class=\"chips\" style=\"margin-top:10px\"><a class=\"chip\" href=\"#by-exam\">By exam</a><a class=\"chip\" href=\"#by-subject\">By subject</a></div></div>"
            f"<div id=\"by-exam\"><h2>By exam</h2><p class=\"muted\" style=\"margin:4px 0 12px\">The full syllabus of one exam, in the order to read it, with a map of every official syllabus point.</p><div class=\"grid3\">{cards}</div></div>"
            f"<div id=\"by-subject\"><h2>By subject</h2><p class=\"muted\" style=\"margin-top:4px\">All {total} topics in {len(STUDY['chapters'])} chapters. Basic-level chapters suit SSC, Railway, Bank and Defence exams; UPSC-level chapters go deeper.</p>{grp}</div>"
            f"{_SEM_PANEL}"
            f"<div class=\"panel\"><h2>Coming next</h2><p style=\"margin-top:6px\">Study material is being added in order of upcoming exam dates. Next: {e(soon)}.</p>"
            f"<p class=\"small\" style=\"margin-top:6px\"><a href=\"/upcoming-exams/\">See upcoming exam dates</a></p></div></div></section>")
    write('/study-material/', page('/study-material/', 'Free Study Material for Govt, Bank and Entrance Exams | A2Z Prep',
                                   'Free study material read online: UPSC Prelims, SSC CGL, CHSL, GD, RRB NTPC, bank exams, Agniveer, NDA and CDS, JEE Main and NEET, covering every official syllabus point.',
                                   body, crumbs=[('/', 'Home'), ('/study-material/', 'Study material')], nav='/study-material/'))


# ---------------------------------------------------------------- PRACTICE
PSC_STATE = dict({_k: _v[2] for _k, _v in PSC_NEW.items()}, BPSC='Bihar', MPPSC='Madhya Pradesh')
PSC_SHARED_SEC = 'General studies (also on other state PSC pages)'
_psc_qtext = {}
for _q in Q:
    if _q.get('x') in PSC_STATE:
        _psc_qtext.setdefault(_q['q'].strip().lower(), set()).add(_q['x'])


def _psc_own(st, tag):
    """True when a question's tag names the state (MP and UP tags may use the short form)."""
    t = tag.lower()
    short = {'Madhya Pradesh': 'mp ', 'Uttar Pradesh': 'up '}.get(st)
    return st.lower() in t or bool(short and t.startswith(short))


def _psc_shared(q):
    """True when the same question text also sits in another state civil services practice set."""
    return len(_psc_qtext.get(q['q'].strip().lower(), ())) > 1


PRAC_CAP = 10
PRAC_SET = 50          # questions per practice page (one page per set keeps phones fast)
PRAC_FIRST_USED = set()  # question texts already on an indexed first set (exam or topic page)
PRAC_PAGE_OF = {}        # question id -> the practice page (set) that shows it
_MP_KEYS = []


def _qkey(q):
    return same_key(q['q'])


def _mp_keys():
    """Question texts printed on the model-paper pages (they already have a page of their own)."""
    if not _MP_KEYS:
        ks = set()
        for m in {x['slug']: x for v in MODEL_OF.values() for x in v}.values():
            for sec in m['sections']:
                try:
                    ks.update(same_key(q['q']) for q in _parse_pool(sec[1])[0])
                except Exception:
                    pass
        _MP_KEYS.append(ks)
    return _MP_KEYS[0]


def _units(qs):
    """Questions in order; a passage set stays together as one unit."""
    out, i = [], 0
    while i < len(qs):
        if qs[i].get('set'):
            j = i
            while j < len(qs) and qs[j].get('set') == qs[i]['set']:
                j += 1
            out.append(qs[i:j]); i = j
        else:
            out.append([qs[i]]); i += 1
    return out


def _prac_sets(qs, group_of):
    """Split a page's questions (already in display order) into sets of about PRAC_SET.
    Set 1, the page search engines index, mixes every group and takes questions that are on no other indexed
    first set (and on no model paper) first, so each question has one main page. The rest follow in order."""
    units = _units(qs)
    if sum(len(u) for u in units) <= PRAC_SET:
        sets = [qs]
    else:
        mp = _mp_keys()
        def tier(u):
            ks = [_qkey(q) for q in u]
            return 2 if any(k in PRAC_FIRST_USED for k in ks) else 1 if any(k in mp for k in ks) else 0
        chosen, n = set(), 0
        for t in (0, 1, 2):
            pools = OrderedDict()
            for i, u in enumerate(units):
                if i not in chosen and tier(u) == t:
                    pools.setdefault(group_of(u[0]), []).append(i)
            while n < PRAC_SET and any(pools.values()):
                for g in pools:
                    if pools[g] and n < PRAC_SET:
                        i = pools[g].pop(0); chosen.add(i); n += len(units[i])
            if n >= PRAC_SET:
                break
        sets, cur = [[q for i, u in enumerate(units) if i in chosen for q in u]], []
        for i, u in enumerate(units):
            if i in chosen:
                continue
            if cur and len(cur) + len(u) > PRAC_SET:
                sets.append(cur); cur = []
            cur += u
        if cur:
            sets.append(cur)
    PRAC_FIRST_USED.update(_qkey(q) for q in sets[0])
    return sets


def _set_url(base, i):
    return base if i == 0 else f'{base}{i + 1}/'


def _set_nav(base, labels, cur, where='top'):
    if len(labels) < 2:
        return ''
    if where == 'bottom':
        if cur + 1 >= len(labels):
            return f'<div class="btns" style="margin-top:18px"><a class="btn ghost" href="{base}">Back to set 1</a></div>'
        return f'<div class="btns" style="margin-top:18px"><a class="btn" href="{_set_url(base, cur + 1)}">Next: set {cur + 2} of {len(labels)} ({e(labels[cur + 1])}) →</a></div>'
    items = ''.join((f'<span class="pset on" aria-current="page">' if i == cur else f'<a class="pset" href="{_set_url(base, i)}">')
                    + f'<b>Set {i + 1}</b><small>{e(l)}</small>' + ('</span>' if i == cur else '</a>') for i, l in enumerate(labels))
    return (f'<nav class="psets" aria-label="Question sets"><p class="small muted">{len(labels)} sets of up to {PRAC_SET} questions, one page each, so every page opens fast. '
            f'You are on set {cur + 1}.</p><div class="psets-l">{items}</div></nav>')


def _set_labels(sets, group_of, first='Mixed, every section'):
    out = []
    for i, v in enumerate(sets):
        if i == 0:
            out.append(first if len(sets) > 1 else '')
            continue
        gs = list(OrderedDict.fromkeys(group_of(q) for q in v))
        out.append((gs[0] if len(gs) == 1 else f'{gs[0]} and more') + f' · {len(v)}')
    return out


def _noindex(h):
    return h.replace('<link rel="canonical"', '<meta name="robots" content="noindex,follow"><link rel="canonical"', 1)


def _prac_page(k, qs, full, si, sq, labels, st):
    """One practice page: set si (0 = the indexed first set) of exam k's questions."""
    ids = {q['id'] for q in sq}
    secs = OrderedDict()
    for sn, tp in full.items():
        for t, v in tp.items():
            vv = [q for q in v if q['id'] in ids]
            if vv:
                secs.setdefault(sn, OrderedDict())[t] = vv
    base = prac_url(k)
    path = _set_url(base, si)
    chips = ('<button type="button" class="pick" data-sec="all" aria-pressed="true">All ({})</button>'.format(len(sq)) + ''.join(
        f'<button type="button" class="pick" data-sec="{slugify(sn)}" aria-pressed="false">{e(sn)} ({sum(len(v) for v in tp.values())})</button>' for sn, tp in secs.items())) if len(secs) > 1 else ''
    html, n = '', 1
    for sn, tp in secs.items():
        inner = ''
        for t, v in tp.items():
            tsl = {TOPIC_OF_Q.get(x['id']) for x in v}
            tl = f' <a class="tlink" href="{TOPIC[next(iter(tsl))]["url"]}">All {e(TOPIC[next(iter(tsl))]["name"])} questions →</a>' if len(tsl) == 1 and None not in tsl else ''
            cap = len(v) > PRAC_CAP  # long topic: show 10 at first (they change daily), the rest one tap away; keeps phones fast
            more = f' <button type="button" class="btn ghost morebtn" data-st="st{n}">Show all {len(v)}</button>' if cap else ''
            inner += f'<h3 class="ptopic">{e(t)}{tl}{more}</h3><div class="stack{" cap" if cap else ""}" id="st{n}">{render_questions(v, n)}</div>'
            n += len(v)
        note = (f'<p class="muted small" style="margin-top:4px">These general studies questions also appear on our other state civil services pages '
                f'(UPPSC, RPSC, MPSC, TNPSC, Kerala PSC, KPSC, WBPSC, APPSC and BPSC). If you have already done them for another state, skip ahead.</p>'
                if sn == PSC_SHARED_SEC else '')
        html += f'<section class="psec" data-sec="{slugify(sn)}"><h2 id="{slugify(sn)}">{e(sn)}</h2>{note}{inner}</section>'
    levels = {l: sum(q['l'] == l for q in qs) for l in 'EMH'}
    yr = SYEAR.get(k, '2026')
    if st:
        n_st = len(full.get(f'{st} questions', {})) and sum(len(v) for v in full[f'{st} questions'].values())
        n_sh = sum(len(v) for v in full.get(PSC_SHARED_SEC, {}).values())
        lead = (f'{len(qs)} questions for {e(SHORT[k])}: {n_st} on {e(st)} (history, geography, polity, economy and culture) and {len(qs) - n_st - n_sh} more written for this exam'
                + (f', plus {n_sh} general studies questions that are shared with the other state civil services pages and marked as shared below.' if n_sh else '.')
                + ' Each has a solution.')
    else:
        lead = f'{len(qs)} original questions for {e(SHORT[k])}, chosen to follow its official syllabus. Each has a worked solution. Questions on common topics also appear on our pages for other exams with the same syllabus.'
    h1 = f'{e(SHORT[k])} Practice Questions with Solutions' + (f': Set {si + 1}' if si else '')
    body = f'''<section><div class="wrap">
<p class="eyebrow">{e(SHORT[k])} practice</p>
<h1>{h1}</h1>
<p class="lead">{lead} {", ".join(f"{c} {w}" for c, w in ((levels["E"], "easy"), (levels["M"], "moderate"), (levels["H"], "hard")) if c)}.</p>
<p class="updated">Last updated {UPDATED} · Tap an option to check your answer · Question order changes every day</p>
<div class="btns" style="margin-top:10px"><a class="btn ghost" href="/{SLUG[k]}/syllabus/">{e(SHORT[k])} syllabus &amp; past papers</a><a class="btn ghost" href="/{SLUG[k]}/">{e(SHORT[k])} exam guide</a></div>
{_set_nav(base, labels, si)}
{f'<div class="picks psecs" role="group" aria-label="Filter by section" style="margin-top:18px">{chips}</div>' if chips else ''}
{TIMED}
{html}
{SCORE}
{_set_nav(base, labels, si, 'bottom')}
{short_tests_panel(k) + exam_topic_panel(k) if si == 0 else ''}
</div></section>'''
    crumbs = [('/', 'Home'), ('/practice/', 'Practice'), (base, SHORT[k])] + ([(path, f'Set {si + 1}')] if si else [])
    if si == 0:
        write(path, page(path, f'{SHORT[k]} Practice Questions {yr} with Solutions | A2Z Prep',
                         f'Free {SHORT[k]} practice questions: {len(qs)} original questions on the {SHORT[k]} syllabus, in the style of previous papers, with step-by-step solutions.',
                         body, crumbs=crumbs, nav='/practice/'))
    else:  # later sets: for students, not for search results (set 1 is the page Google shows)
        write(path, _noindex(page(path, f'{SHORT[k]} Practice Questions: Set {si + 1} of {len(labels)} | A2Z Prep',
                                  f'{SHORT[k]} practice questions, set {si + 1} of {len(labels)}, with solutions.', body, crumbs=crumbs, nav='/practice/')))
        SEARCH_IDX.pop(path, None)


def build_practice():
    groups = [('Government job exams', ORDER), ('Entrance exams after 12th', ENT_ORDER), ('Exams after graduation', PG_ORDER), ('School entrance exams and olympiads', SCH_ORDER)]
    for k in ALLX:
        qs = [q for q in Q if q.get('x') == k]
        if not qs:
            continue
        # one heading per subject: questions without an official section join the official section of the same subject
        offn = {}
        for q in qs:
            if q.get('sec'):
                offn.setdefault(q['s'], q['sec'])
        secs = OrderedDict()
        st = PSC_STATE.get(k)
        if st:  # state civil services: the state's own questions first, the shared general studies set last
            secs[f'{st} questions'] = OrderedDict()
        for q in qs:
            sn = q.get('sec') or offn.get(q['s']) or (offn.get(MA) if q['s'] == QA else None) or prac_sec(q)
            if st and q['s'] == GA:
                if _psc_own(st, q['t']):
                    sn = f'{st} questions'
                elif _psc_shared(q):
                    sn = PSC_SHARED_SEC
            sn = next((s_ for s_ in secs if s_ != sn and slugify(s_) == slugify(sn)), sn)  # 'A & B' and 'A and B' are one section
            secs.setdefault(sn, OrderedDict()).setdefault(q['t'], []).append(q)
        if st:
            if PSC_SHARED_SEC in secs:
                secs.move_to_end(PSC_SHARED_SEC)
            if not secs[f'{st} questions']:
                del secs[f'{st} questions']
        sec_of = {q['id']: sn for sn, tp in secs.items() for v in tp.values() for q in v}
        ordered = [q for tp in secs.values() for v in tp.values() for q in v]
        psets = _prac_sets(ordered, lambda q: sec_of[q['id']])
        labels = _set_labels(psets, lambda q: sec_of[q['id']])
        base = prac_url(k)
        for si, sq in enumerate(psets):
            for q in sq:
                PRAC_PAGE_OF[q['id']] = _set_url(base, si)
            _prac_page(k, qs, secs, si, sq, labels, st)
    blocks = ''
    for name, ks in groups:
        items = ''.join(f'<a href="{prac_url(k)}">{SHORT[k]}<span>{qcount(k)}</span></a>' for k in ks if qcount(k))
        blocks += f'<h2 style="margin-top:26px">{e(name)}</h2><div class="toc" style="margin-top:12px">{items}</div>'
    body = f'''<section><div class="wrap"><h1>Free Practice Questions for Every Exam</h1>
<p class="lead">{indian(distinct_q())} original questions, sorted by exam to match each syllabus and the question types of its previous papers. Exams with a common syllabus share questions. Each exam comes in sets of up to {PRAC_SET} questions, one page per set, and every answer has a worked solution.</p>
<p class="updated">Last updated {UPDATED}</p>
<a class="panel hdaily wide" href="/daily-quiz/" style="margin-top:18px"><div><p class="eyebrow">Daily quiz</p><h2>10 mixed questions, new every day</h2><p class="muted small" style="margin-top:4px">The same quiz for everyone today, with a streak you can share.</p></div><span class="btn">Take today's quiz</span></a>
<div class="chips" style="margin-top:16px"><a class="chip" href="#by-exam">By exam</a><a class="chip" href="#by-topic">By topic</a></div>
<div id="by-exam">{blocks}</div>{topic_index_html()}</div></section>'''
    write('/practice/', page('/practice/', 'Free Practice Questions for Every Exam | A2Z Prep',
                             f'{indian(distinct_q())} free exam-specific practice questions for SSC, Railway, Bank, UPSC, defence and state exams, NEET, JEE, CUET, CLAT, CAT, GATE, UGC NET and more, with solutions.',
                             body, crumbs=[('/', 'Home'), ('/practice/', 'Practice')], nav='/practice/'))


# ---------------------------------------------------------------- TOPIC-WISE PRACTICE
LVNAME = {'E': 'Easy', 'M': 'Moderate', 'H': 'Hard'}
TOPIC_NOTES = {}  # topic slug -> [(heading, url)], filled once study notes are loaded
NOTE_TOPIC = {}   # study section url -> topic slug (for the link back from notes)
_MOCK_REFS = []   # (mock dict, [REF of each question])


def _mock_refs():
    if not _MOCK_REFS:
        for m in MOCKS:
            if m.get('lang') == 'hi' or not all(os.path.exists(os.path.join(TOOLS, 'mocks', x[1] + '.txt')) for x in m['sections']):
                continue
            refs = [q['r'] for x in m['sections'] for q in _parse_pool(x[1])[0] if q['r']]
            _MOCK_REFS.append((m, refs))
    return _MOCK_REFS


def topic_notes():
    """Link each topic to the study-note headings its `ref` pattern matches (most used in mocks first)."""
    if TOPIC_NOTES:
        return TOPIC_NOTES
    freq = Counter(r for _, refs in _mock_refs() for r in refs)
    for sl, t in TOPIC.items():
        if not t['ref']:
            TOPIC_NOTES[sl] = []
            continue
        rx = re.compile(t['ref'])
        hs = sorted({h for h in STUDY['by_head'] if rx.search(h)}, key=lambda h: (-freq[h], h))
        urls, out = set(), []
        for h in hs:
            u = STUDY['by_head'][h]
            if u not in urls:
                urls.add(u); out.append((h, u))
        assert out, ('topic has no study notes', sl, t['ref'])
        TOPIC_NOTES[sl] = out[:4]
        for _, u in out[:4]:
            NOTE_TOPIC.setdefault(u, sl)
    for u, sl in NOTE_TOPIC.items():   # the law topic is for law exams: polity notes lead to the polity questions
        if sl == 'constitutional-law' and 'indian-polity' in TOPIC: NOTE_TOPIC[u] = 'indian-polity'
    return TOPIC_NOTES


def topic_mocks(t):
    if not t['ref']:
        return []
    rx = re.compile(t['ref'])
    rows = [(m, sum(1 for r in refs if rx.search(r))) for m, refs in _mock_refs()]
    return sorted([(m, n) for m, n in rows if n], key=lambda x: -x[1])


def exam_topic_chips(k):
    tps = topics_for_exam(k)
    if not tps:
        return ''
    return ('<p class="muted small" style="margin-top:12px">Practise by topic, with questions from every exam:</p><div class="chips" style="margin-top:8px">'
            + ''.join(f'<a class="chip" href="{t["url"]}">{e(t["name"])}</a>' for t, _ in tps[:10]) + '</div>')


def exam_topic_panel(k):
    tps = topics_for_exam(k)
    if not tps:
        return ''
    return (f'<div class="panel" style="margin-top:24px"><h2>Practise {e(SHORT[k])} topics with more questions</h2>'
            f'<p class="muted small" style="margin-top:4px">Each topic page collects the questions on that topic from all our exam practice sets.</p>'
            '<div class="chips" style="margin-top:10px">' + ''.join(f'<a class="chip" href="{t["url"]}">{e(t["name"])} ({len(t["qs"])})</a>' for t, _ in tps) + '</div></div>')


def _subj_topics():
    out = OrderedDict()
    for t in TOPIC.values():
        out.setdefault(t['subj'], []).append(t)
    return out


def topic_index_html():
    blocks = ''
    for s, ts in _subj_topics().items():
        items = ''.join(f'<a href="{t["url"]}">{e(t["name"])}<span>{len(t["qs"])}</span></a>' for t in ts)
        blocks += f'<h3 style="margin-top:20px"><a href="{subj_url(s)}">{e(SUBJ_NAME.get(s, s))}</a></h3><div class="toc" style="margin-top:10px">{items}</div>'
    n = sum(len(t['qs']) for t in TOPIC.values())
    return (f'<div id="by-topic"><h2 style="margin-top:30px">Practice by topic</h2><p class="muted" style="margin-top:4px">{n} questions in {len(TOPIC)} topics, '
            f'gathered from every exam\'s practice set. Good for working on one weak area at a time.</p>{blocks}</div>')


def build_topics():
    topic_notes()
    subj = _subj_topics()
    for s, ts in subj.items():
        for t in ts:
            qs = t['qs']
            exams = Counter(q['x'] for q in qs)
            ex_html = ''.join(f'<a class="chip" href="{prac_url(k)}">{e(SHORT[k])} ({n})</a>' for k, n in exams.most_common())
            top_ex = [SHORT[k] for k, _ in exams.most_common(4)]
            notes = ''.join(f'<li><a href="{u}">{e(h)}</a></li>' for h, u in TOPIC_NOTES[t['slug']])
            mks = topic_mocks(t)
            mk_html = ('<div class="panel"><h2>Full mock tests with these questions</h2><p class="muted small" style="margin-top:4px">'
                       f'These timed mocks include {e(t["name"])} questions that are not on this page. Sign-in is free.</p><ul class="clean" style="margin-top:8px">'
                       + ''.join(f'<li><a href="/mock-tests/{m["slug"]}/">{e(m["title"])}</a> <span class="muted small">({n} questions)</span></li>' for m, n in mks[:6])
                       + '</ul></div>') if mks else ''
            # sets stay together and keep the level of their first question
            lvl, groups = {}, OrderedDict((l, []) for l in 'EMH')
            for q in qs:
                lv = lvl.setdefault(q['set'], q['l']) if q.get('set') else q['l']
                groups[lv].append(q)
            lvl_txt = ', '.join(f'{len(v)} {LVNAME[l].lower()}' for l, v in groups.items() if v)
            rel = ''.join(f'<a class="chip" href="{x["url"]}">{e(x["name"])}</a>' for x in ts if x is not t)
            lv_of = {q['id']: lv for lv, v in groups.items() for q in v}
            psets = _prac_sets([q for v in groups.values() for q in v], lambda q: LVNAME[lv_of[q['id']]])
            labels = _set_labels(psets, lambda q: LVNAME[lv_of[q['id']]], 'Mixed levels')
            for si, sq in enumerate(psets):
              path = _set_url(t['url'], si)
              ids = {q['id'] for q in sq}
              html, n0 = '', 1
              for lv, v in groups.items():
                v = [q for q in v if q['id'] in ids]
                if not v:
                    continue
                html += f'<h2 class="plevel" id="{LVNAME[lv].lower()}">{LVNAME[lv]} ({len(v)})</h2><div class="stack">{render_questions(v, n0, meta=lambda q: SHORT[q["x"]])}</div>'
                n0 += len(v)
              body = f'''<section><div class="wrap">
<p class="eyebrow"><a href="{subj_url(s)}">{e(SUBJ_NAME.get(s, s))}</a> · topic practice</p>
<h1>{e(t['name'])} Questions with Solutions{f": Set {si + 1}" if si else ""}</h1>
<p class="lead">{len(qs)} free {e(t['name'])} questions ({lvl_txt}), each with a step-by-step solution and, where useful, a shortcut and the common trap. {e(t['about'])}</p>
<p class="updated">Last updated {UPDATED} · Tap an option to check your answer · Question order changes every day</p>
{f'<div class="panel" style="margin-top:14px"><h2 style="font-size:1.05rem">Read the topic first</h2><ul class="clean" style="margin-top:6px">{notes}</ul></div>' if notes and not si else ''}
<p class="muted small" style="margin-top:14px">These questions were written for these exams' practice sets. Tap an exam to practise its full set:</p>
<div class="chips" style="margin-top:6px">{ex_html}</div>
{_set_nav(t['url'], labels, si)}
{TIMED}
{html}
{SCORE}
{_set_nav(t['url'], labels, si, 'bottom')}
<div class="stack" style="margin-top:24px">{mk_html}
<div class="panel"><h2>More {e(SUBJ_NAME.get(s, s))} topics</h2><div class="chips" style="margin-top:8px">{rel}</div></div></div>
</div></section>'''
              crumbs = [('/', 'Home'), ('/practice/', 'Practice'), (subj_url(s), SUBJ_NAME.get(s, s)), (t['url'], t['name'])] + ([(path, f'Set {si + 1}')] if si else [])
              if si == 0:
                desc = f'{len(qs)} free {t["name"]} questions with step-by-step solutions, shortcuts and common traps, for {", ".join(top_ex)} and other exams. {t["about"]}'
                write(path, page(path, f'{t["name"]} Questions with Solutions | A2Z Prep', desc, body, crumbs=crumbs, nav='/practice/'))
              else:  # later sets: for students, not for search results
                write(path, _noindex(page(path, f'{t["name"]} Questions: Set {si + 1} of {len(labels)} | A2Z Prep', f'{t["name"]} questions, set {si + 1} of {len(labels)}, with solutions.',
                                          body, crumbs=crumbs, nav='/practice/')))
                SEARCH_IDX.pop(path, None)
        # subject hub
        cards = ''.join(f'<a class="card" href="{t["url"]}"><h3>{e(t["name"])}</h3><p class="muted small">{len(t["qs"])} questions · {e(t["about"])}</p></a>' for t in ts)
        nq = sum(len(t['qs']) for t in ts)
        sn = SUBJ_NAME.get(s, s)
        body = f'''<section><div class="wrap">
<p class="eyebrow"><a href="/practice/">Practice</a> · by topic</p>
<h1>{e(sn)} Practice Questions by Topic</h1>
<p class="lead">{nq} free {e(sn)} questions in {len(ts)} topics, with step-by-step solutions. Pick a topic to work on one area at a time.</p>
<p class="updated">Last updated {UPDATED}</p>
<div class="grid3" style="margin-top:18px">{cards}</div>
<p style="margin-top:20px"><a href="/practice/#by-topic">All topics in every subject →</a> · <a href="/practice/#by-exam">Practice by exam →</a></p>
</div></section>'''
        write(subj_url(s), page(subj_url(s), f'{sn} Practice Questions by Topic | A2Z Prep',
                                f'Free {sn} practice questions by topic: {", ".join(t["name"] for t in ts[:6])} and more, {nq} questions with solutions.',
                                body, crumbs=[('/', 'Home'), ('/practice/', 'Practice'), (subj_url(s), sn)], nav='/practice/'))


# ---------------------------------------------------------------- JOBS AFTER X + CHECKER
# Pick by what you studied or want: level -> [(your situation, [exam codes])]. Our own advice, from the eligibility on each guide.
PICK_BY = {
    '10': [('Class 10 pass, any marks, want an office or station job', ['MTS', 'GRPD']), ('Class 10 pass, fit, want a uniform', ['GD', 'AGNI', 'NAVY']), ('Class 10 with an ITI or apprenticeship', ['ALP', 'TECH']), ('Want to work in your own state', ['KLDC', 'TNG4', 'MPPC', 'UPPET'])],
    '12': [('Any stream, want a desk job with the central government', ['CHSL', 'NTPC']), ('Physics and Maths in Class 12, want the armed forces', ['NDA', 'IAF', 'NAVY']), ('Any stream, want the police', ['DPC', 'UPPC', 'GD']), ('Have an engineering diploma', ['RRBJE', 'SSCJE']), ('Have a D.El.Ed and want to teach small children', ['CTET', 'KTET', 'REET'])],
    'grad': [('Any degree, want a central government office', ['CGL', 'NTPC']), ('Any degree, want a bank job', ['IBPSPO', 'SBIPO', 'IBPSCL', 'SBICL']), ('Want to be a uniformed officer', ['CDS', 'CAPF', 'CPO']), ('Want the civil services', ['UPSC', 'BPSC', 'MPPSC']), ('Have an engineering degree', ['ESE', 'RRBJE', 'SSCJE', 'GATE'])],
}


def build_levels():
    for lv, (slug, label) in LEVELS.items():
        rows = [r for r in FIND if RANK[lv] >= RANK[r['q']]]
        need = [r for r in rows if r['q'] == lv]
        lower = [r for r in rows if r['q'] != lv]
        plus = [r for r in need if lv != 'grad' and (r['code'] in ('RRBJE', 'SSCJE', 'CTET', 'KTET', 'HTET', 'REET', 'MAHATET', 'DSSSB', 'DSSSBT', 'RVUNL') or re.search(r'diploma|D\.El\.Ed|\bITI\b|engineering degree|B\.Sc', r.get('desc') or ''))]
        need = [r for r in need if r not in plus]

        def table(rs):
            return '<div class="tscroll"><table><thead><tr><th>Exam</th><th>What you become</th><th class="r">Age (Gen)</th><th class="r">Starting pay</th></tr></thead><tbody>' + ''.join(
                f'<tr><td><a href="/{SLUG[r["code"]]}/">{e(r["label"])}</a></td><td>{e(r.get("desc") or first_sentence(G[r["code"]]["about"]))}</td><td class="r">{rowage(r)}</td><td class="r">{pay_range(r["code"], r.get("posts"))}</td></tr>'
                for r in rs) + '</tbody></table></div>'
        lower_html = f'<div class="panel"><h2>Also open to you (need a lower qualification)</h2><div style="margin-top:8px">{table(lower)}</div></div>' if lower else ''
        plus_html = f'<div class="panel"><h2>Need a diploma, degree or teacher training as well as {label}</h2><p class="muted" style="margin-top:4px">Passing {label} alone is not enough for these. Read the second column before you plan for one.</p><div style="margin-top:8px">{table(plus)}</div></div>' if plus else ''
        pick = ''.join(f'<tr><td>{e(a)}</td><td><div class="uplinks" style="margin-top:0">' + ''.join(f'<a href="/{SLUG[k]}/">{e(SHORT[k])}</a>' for k in ks if k in SLUG and k in SHORT) + '</div></td></tr>' for a, ks in PICK_BY[lv])
        pick_html = f'<div class="panel" id="pick"><h2>Which one should you start with?</h2><div class="tscroll" style="margin-top:8px"><table><thead><tr><th>You</th><th>Look at these first</th></tr></thead><tbody>{pick}</tbody></table></div><p class="small" style="margin-top:8px">Prepare for one main exam and use a second one with the same syllabus as a backup. <a href="/eligibility-checker/?q={lv}">Check your age and category →</a></p></div>'
        codes = {r['code'] for r in rows}
        nxt = ''.join(up_row(u) for u in sorted([u for u in UPC if u['code'] in codes and (u.get('end') or u['d']) >= TODAY_ISO], key=lambda u: u['d'])[:10])
        nxt_html = f'<div class="panel" id="dates"><h2>Next dates for these exams</h2><ul class="uplist">{nxt}</ul><p class="small" style="margin-top:6px"><a href="/upcoming-exams/">Full exam calendar →</a></p></div>' if nxt else ''
        best = max([r for r in rows if r['code'] not in AGNIVEER], key=lambda r: min(pay_nums(pay_range(r['code'], r.get('posts'))) or [0]))  # entry pay, not the top of a pay scale
        faqs = [
            (f'Which government jobs can I get after {label}?', 'With ' + label + ' alone you can apply for ' + ', '.join(r['label'] for r in need + lower) + ', subject to age limits and, for some posts, an ITI or another course named above.'),
            (f'Which government job after {label} pays the most?', f'Among these exams, {best["label"]} has the highest starting basic pay ({pay_range(best["code"], best.get("posts")).split("–")[0]} a month), before allowances. Agniveer posts show a fixed package instead of basic pay, so we leave them out here. Compare the starting pay column above for the rest.'),
            ('What is the age relaxation for reserved categories?', 'OBC (non-creamy layer) 3 years, SC/ST 5 years and PwBD 10 years over the General upper age limit, with more for reserved PwBD and ex-servicemen as per rules.'),
        ]
        faq_html, faq_ld = faq_block(faqs)
        nice = {'10': '10th', '12': '12th', 'grad': 'Graduation'}[lv]
        pg_panel = f'<div class="panel"><h2>Planning a master\'s, MBA or research?</h2><p style="margin-top:6px">After graduation you can also take CAT (MBA), GATE (M.Tech and PSU jobs), CUET PG, UGC NET and CSIR NET (lecturer and JRF), NEET PG and more. <a href="{ENT_HUB_PG}">See all exams after graduation →</a></p></div>'
        ent_panel = f'<div class="panel"><h2>Want to study further instead?</h2><p style="margin-top:6px">After 12th you can also take entrance exams for college: NEET (medicine), JEE (engineering), CUET (central universities) and CLAT (law). <a href="{ENT_HUB}">See all entrance exams after 12th →</a></p></div>'
        body = f'''<section><div class="wrap stack">
<div><p class="eyebrow">Find your exam</p><h1>Government Jobs After {nice}: Exams, Age Limit and Salary</h1>
<p class="lead">Every major government exam on A2Z Prep that you can apply for after {label}, with what the job is, the age limit and the starting pay. Tap an exam for the full guide.</p>
<p class="updated">Last updated {UPDATED}</p></div>
{pick_html}
<div class="panel"><h2>Exams that need {label}</h2><div style="margin-top:8px">{table(need)}</div></div>
{nxt_html}
{plus_html}
{lower_html}
{ent_panel if lv == '12' else (pg_panel if lv == 'grad' else '')}
<div class="panel"><h2>Check with your exact age and category</h2><p style="margin-top:6px">Age limits differ by category. <a href="/eligibility-checker/?q={lv}">Use the eligibility checker →</a></p></div>
{faq_html}
</div></section>'''
        write(f'/{slug}/', page(f'/{slug}/', f'Government Jobs After {nice}: Exams & Salary | A2Z Prep',
                                f'Government jobs after {label}: {", ".join(r["label"] for r in need)} and more, with job role, age limit and starting pay.',
                                body, crumbs=[('/', 'Home'), (f'/{slug}/', f'Jobs after {nice}')], jsonld=[faq_ld], nav='/eligibility-checker/'))


# ---------------------------------------------------------------- CAREER & EXAM FINDER
from finder_rules import ROUTES as FR_ROUTES, STUDY as FR_STUDY, INTERESTS as FR_INT, COURSES as FR_COURSES
FR_ROUTES += FIN.ROUTES
FINDER = '/eligibility-checker/'
FINDER_V = _hl.md5(open(os.path.join(TOOLS, 'finder.js'), 'rb').read()).hexdigest()[:8]


def _finder_next(k):
    """Exam date and next step for a finder card. The application window has its own label there, so it is left out here."""
    return '. '.join(x for x in WHEN.lines(globals(), k) if not re.match(r'Appl|Next|Registration|IIBF|No exam', x))


import exam_when as WHEN   # what each date on a card is, and whether applications are open (tools/exam_when.py)


def when_lines(k): return WHEN.lines(globals(), k)


def finder_json():
    rows = []
    for r in FR_ROUTES:
        k = r['code']
        rows.append(dict(k=k, n=r['label'], q=r['q'], req=r.get('req', []), min=r['min'], max=r['max'], rel=r['rel'], st=r.get('st', ''), open=r.get('open', False),
                         t=r['tags'], ok=r['ok'], src=list(r.get('src') or []), note=r['note'], fy=r.get('fy', False), on=r.get('on', ''), lang=r.get('lang', False),
                         pay=pay_range(k, r.get('posts')), u=f'/{SLUG[k]}/', p=prac_url(k), m=MOCK_OF.get(k, ''), b=BOOKS.get(k, ''), nx=_finder_next(k), ap=WHEN.apply(globals(), k), job=1, **({'dom': r['dom']} if 'dom' in r else {})))
    for r in FR_STUDY:
        k = r['code']
        rows.append(dict(k=k, n=r.get('label', SHORT[k]), q=r['q'], req=r.get('req', []), min=r.get('min', 0), max=r.get('max'),
                         rel={'obc': 0, 'sc': 0, 'pwd': 0}, st='', open=False, t=r['tags'], ok='bulletin', src=[f"{ENT[k]['site']} (official site)", ENT[k]['site_url']],
                         note=r['note'], fy=r.get('fy', k not in ('NEETPG', 'AISSEE')), on='', lang=False, pay='', u=f'/{SLUG[k]}/', p=prac_url(k), m=MOCK_OF.get(k, ''), b=BOOKS.get(k, ''),
                         nx=_finder_next(k), ap=WHEN.apply(globals(), k), job=0, fw=ENT[k].get('forwhat', ''), **{f: r[f] for f in ('qx', 'qw') if f in r}))
    return json.dumps(rows, ensure_ascii=False).replace('</', '<\\/')


def finder():
    opt = lambda xs: ''.join(f'<option>{x}</option>' for x in xs)
    ints = ''.join(f'<label class="ck"><input type="checkbox" name="i" value="{k}"> {e(n)}</label>' for k, n in FR_INT)
    crs = ''.join(f'<label class="ck"><input type="checkbox" name="c" value="{k}"> {e(n)}</label>' for k, n, _ in FR_COURSES)
    nv = sum(1 for r in FR_ROUTES if r['ok'] is True)
    return f'''<div class="panel finder xf" id="finder">
<form id="xf-form" autocomplete="off">
<fieldset><legend>1. Your studies</legend><div class="xgrid">
<label class="f" for="xf-qual">Highest qualification you have passed<select id="xf-qual"><option value="">Choose…</option><option value="5">Still in school (Class 5 to 9)</option><option value="10">Class 10</option><option value="12">Class 12 (Plus Two)</option><option value="grad">Bachelor's degree</option><option value="pg">Master's degree</option></select></label>
<label class="ck big"><input type="checkbox" id="xf-fy"> I'm in the final year of my next course, or waiting for its result</label></div>
<details class="xmore"><summary>Courses and subjects you have done (optional, unlocks more jobs)</summary><div class="cks">{crs}</div></details></fieldset>
<fieldset><legend>2. Your age and category</legend><div class="xgrid">
<label class="f" for="xf-dob">Date of birth<input id="xf-dob" type="date"></label>
<label class="f" for="xf-age">Or your age in years<input id="xf-age" type="number" min="9" max="70" step="0.1" inputmode="decimal" placeholder="e.g. 22"></label>
<label class="f" for="xf-on">Age as on<input id="xf-on" type="date"></label>
<label class="f" for="xf-cat">Category<select id="xf-cat"><option value="gen">General or EWS</option><option value="obc">OBC (non-creamy layer)</option><option value="sc">SC or ST</option><option value="pwd">Person with disability (General)</option></select></label>
<label class="f" for="xf-st">Your state or UT<select id="xf-st"><option value="">Choose…</option><optgroup label="States">{opt(STATES)}</optgroup><optgroup label="Union Territories">{opt(UTS)}</optgroup></select></label>
</div><p class="small muted" id="xf-exact" aria-live="polite"></p></fieldset>
<fieldset><legend>3. What interests you (optional)</legend><div class="cks">{ints}</div></fieldset>
</form>
<div id="xf-out" aria-live="polite"><p class="fsum">Choose your highest qualification to see the exams you’re eligible for.</p></div>
<p class="muted small" style="margin-top:12px">Rules for {nv} job exams are checked against the exam body's own notification, which each card links to. Cards marked "not yet confirmed" use the site's earlier figures: check the official notice before you apply. Age is counted on each exam's own cut-off date, and rules change a little every year. Entrance exams are shown with their main conditions only; their information bulletin has the full rules.</p>
<script type="application/json" id="xf-data" data-stp="{e(json.dumps({st: "/state-government-exams/" + re.sub(r"[^a-z0-9]+", "-", st.lower()).strip("-") + "/" for st in sorted(set(STATE_OF.values()))}))}">{finder_json()}</script>
<script src="/assets/finder.js?v={FINDER_V}" defer></script>
</div>'''


def build_finder():
    faqs = [
        ('Which government exams can I apply for?', 'It depends on your highest qualification, your age on the exam\'s cut-off date, your category and sometimes your state and subjects. Enter these in the finder above to see every exam on A2Z Prep that fits, with the reason for any that do not.'),
        ('Can final-year students apply for government exams?', 'Yes for some. SSC CGL, SSC CPO, UPSC Civil Services, UPSC ESE, SBI PO and SBI Clerk allow final-year students who will have their degree by the date in the notice. IBPS PO, IBPS Clerk, IBPS RRB and railway exams need the result to be out by the closing date.'),
        ('How much age relaxation do OBC and SC/ST candidates get?', 'In most central government exams the upper age limit is relaxed by 3 years for OBC (non-creamy layer), 5 years for SC and ST, and 10 years for persons with disabilities (13 for OBC and 15 for SC and ST). Defence entries such as NDA, CDS and Agniveer give no relaxation, and state exams follow their own rules for their own residents.'),
        ('Can I write another state\'s government exam?', 'Many state exams, such as Kerala PSC, are open to any Indian citizen, but reserved seats and age relaxation are only for that state\'s residents. Some need a domicile certificate or the state\'s language, such as Tamil for TNPSC Group 4. The finder lists other states\' exams separately so you can check.'),
        ('How accurate is this exam finder?', 'Each job route says whether its rules were checked against the official notification, with a link to that notice. Where a notice could not be read, the card says so. Always confirm in the latest official notification before you apply.'),
    ]
    faq_html, faq_ld = faq_block(faqs)
    app = {'@context': 'https://schema.org', '@type': 'WebApplication', 'name': 'A2Z Prep Career and Exam Finder', 'url': SITE + FINDER, 'applicationCategory': 'EducationalApplication',
           'operatingSystem': 'Any', 'offers': {'@type': 'Offer', 'price': '0', 'priceCurrency': 'INR'},
           'description': 'Free tool for Indian students: enter your qualification, age, category, state and interests to see the government job exams and entrance exams you can apply for.'}
    links = ''.join(f'<a class="chip" href="/{s}/">Jobs after {n}</a>' for (s, _), n in zip(LEVELS.values(), ['10th', '12th', 'graduation'])) + f'<a class="chip" href="{ENT_HUB}">Entrance exams after 12th</a><a class="chip" href="/latest-jobs/">Latest jobs</a>'
    body = f'''<section><div class="wrap stack"><div><p class="eyebrow">Career &amp; exam finder</p><h1>Which Government Exams Can I Apply For? Find Yours</h1>
<p class="lead">Tell us what you have studied, your age, category, state and interests. We show every government job and entrance exam on A2Z Prep that you're eligible for, whether it is taking applications now, why the others don't fit yet, and the next date for each, with free notes, practice and mock tests.</p>
<p class="updated">Last updated {UPDATED}</p></div>{finder()}<div class="chips">{links}</div>{faq_html}</div></section>'''
    desc = 'Free career and exam finder for Indian students: enter your qualification, age, category, state and interests to see which SSC, Railway, Bank, UPSC, defence, teaching, state and entrance exams you can apply for.'
    write(FINDER, page(FINDER, 'Career & Exam Finder: Which Govt Exams Can I Apply For? | A2Z Prep', desc, body,
                       crumbs=[('/', 'Home'), (FINDER, 'Career & exam finder')], jsonld=[app, faq_ld], nav=FINDER))


# ---------------------------------------------------------------- MY PREP DASHBOARD
MYPREP = '/my-prep/'


def build_myprep():
    plan_codes = {x for _, _, xs, _ in WEBBOOKS for x in xs}
    ex = {}
    for k in sorted(SLUG, key=lambda c: SHORT[c]):
        if k not in G and k not in ENT:
            continue
        ds = sorted([u for u in UPC_ALL if u['code'] == k and u.get('end', u['d']) >= TODAY_ISO], key=lambda u: u['d'])[:4]
        ex[k] = [SHORT[k], f'/{SLUG[k]}/', prac_url(k), MOCK_OF.get(k, ''), BOOKS.get(k, ''), int(k in plan_codes),
                 [[u['d'], u.get('end', u['d']), u['when'], u['event'], u['st'], up_kind(u['event'])] for u in ds]]
    mk = {m['slug']: [m['title'], m['code'], [x[0] for x in m['sections']]] for m in MOCKS}
    sj = sorted({q['s'] for q in Q})
    tl = sorted({q['t'] for q in Q})
    ec = sorted({c for q in Q for c in q['ex']})
    si, ti, ei = {v: i for i, v in enumerate(sj)}, {v: i for i, v in enumerate(tl)}, {v: i for i, v in enumerate(ec)}
    qs = {q['id'].lower(): [si[q['s']], ti[q['t']], ei[q['ex'][0]]] for q in Q}
    os.makedirs(os.path.join(ROOT, 'assets'), exist_ok=True)
    open(os.path.join(ROOT, 'assets', 'my-prep.json'), 'w', encoding='utf-8').write(
        json.dumps({'today': TODAY_ISO, 'ex': ex, 'mk': mk, 'sj': sj, 'tl': tl, 'ec': ec, 'qs': qs}, ensure_ascii=False, separators=(',', ':')))
    faqs = [
        ('Where is my progress saved?', 'On this phone or computer, in your browser. If you sign in with Google, your exams, mock scores, practice answers and study plan are also saved to your free A2Z Prep account, so they appear on any device where you sign in.'),
        ('How do I add exams to my dashboard?', 'Use the career and exam finder and tap "Add to my exams" on any exam you can apply for, or pick an exam from the list on this page.'),
        ('How is syllabus completion counted?', 'It is the share of tasks you have ticked in your day-by-day study plan. Make a plan with the free study planner, tick each task as you finish it, and the dashboard shows how far you have got.'),
        ('How is "where to focus" worked out?', 'From your own answers. For each exam you are aiming for, it looks at your last few mock tests of that exam and ranks the sections by the marks you are still losing there, so a section that carries more of the paper counts for more. It also lists topics where you got fewer than 60% right across at least three mock or practice questions, and marks lost to wrong answers or skipped questions. Take more mock tests and practice questions and the advice gets sharper.'),
    ]
    faq_html, faq_ld = faq_block(faqs)
    body = f'''<section><div class="wrap stack" style="max-width:1000px"><div><p class="eyebrow">My preparation</p><h1>My Exam Preparation Dashboard</h1>
<p class="lead">How you are doing in mock tests and practice, where to focus for each exam you are aiming for, your exam dates and study plan progress, all in one place.</p>
<p class="small muted" data-mp-acct>Saved on this device. <a href="/login/">Sign in with Google</a> to keep it on every phone and computer.</p></div>
<p class="panel" style="margin:0"><b>📊 New:</b> <a href="/my-report/">My strengths and weaknesses report</a>: every topic you have practised, rated strong, needs work or weak, with a practice set that fixes your weak topics.</p><div id="myprep" class="mp" aria-live="polite"><p class="panel">Loading your dashboard…</p></div>
{faq_html}</div></section><script src="/assets/myprep.js" defer></script>'''
    write(MYPREP, page(MYPREP, 'My Exam Preparation Dashboard: Dates, Mock Scores, Progress | A2Z Prep',
                       'Your free exam preparation dashboard: the exams you chose, upcoming dates, mock test scores, practice accuracy by subject and study plan progress.',
                       body, crumbs=[('/', 'Home'), (MYPREP, 'My preparation')], jsonld=[faq_ld], nav=MYPREP))


# ---------------------------------------------------------------- STATE LANDING PAGES
STATE_HUB = '/state-government-exams/'
STATE_SLUG = lambda st: re.sub(r'[^a-z0-9]+', '-', st.lower()).strip('-')
STATE_PAGES = {}
STATE_MORE = {'Kerala': [('/ml/', 'Kerala PSC in Malayalam: quiz and notes'), ('/school/kerala-class-10/', 'Kerala SCERT Class 10 lessons')]}
STATE_STUDY = {'Kerala': ['malayalam-for-kerala', 'ktet-']}
CENTRAL = ['CGL', 'CHSL', 'MTS', 'GD', 'CPO', 'SELPOST', 'NTPC', 'GRPD', 'ALP', 'TECH', 'RRBJE', 'IBPSPO', 'IBPSCL', 'IBPSRRB', 'SBIPO', 'SBICL']


def study_title(d):
    f = os.path.join(ROOT, 'study', d, 'index.html')
    m = re.search(r'<h1[^>]*>(.*?)</h1>', open(f, encoding='utf-8').read(), re.S) if os.path.exists(f) else None
    return html.unescape(re.sub(r'<[^>]+>', '', m.group(1))).strip() if m else None


def build_states():
    """One landing page per state that has its own exams on the site: state exams, their next dates, updates, notes and the central exams open to everyone."""
    sdirs = sorted(os.listdir(os.path.join(ROOT, 'study'))) if os.path.isdir(os.path.join(ROOT, 'study')) else []
    for st in sorted({v for v in STATE_OF.values()}):
        ks = [k for k in ORDER if STATE_OF.get(k) == st] + [k for k in STATE_OF if STATE_OF[k] == st and k not in ORDER and k in SLUG]
        if not ks:
            continue
        sl = STATE_SLUG(st)
        path = f'{STATE_HUB}{sl}/'
        STATE_PAGES[st] = path
        cards = ''.join(exam_card(k) for k in ks if k in G)
        ups = sorted([u for u in UPC if u['code'] in ks], key=lambda u: u['d'])
        upc = f'<div class="panel"><h2>Next {e(st)} exam dates</h2><ul class="uplist">{"".join(up_row(u) for u in ups)}</ul></div>' if ups else ''
        aw = [a for a in AWAIT if a['code'] in ks]
        awh = ''.join(f'<li><a href="/{SLUG[a["code"]]}/">{e(SHORT[a["code"]])}</a>: {e(a["note"])} <span class="small">{src_line([a.get("src")], UPD.get(a["code"], {}).get("official"))}</span></li>' for a in aw)
        trk = ''.join(f'<a class="chip" href="/{SLUG[k]}/{UPD_SLUG}/">{e(SHORT[k])} admit card and result</a>' for k in ks if k in UPD)
        news = (f'<div class="panel"><h2>Latest {e(st)} exam updates</h2>' + (f'<ul class="stack-sm">{awh}</ul>' if awh else '')
                + (f'<div class="chips" style="margin-top:8px">{trk}</div>' if trk else '') + '</div>') if (awh or trk) else ''
        pre = [p.split('/study/')[1] for p in STATE_EXTRA.get(st, [])] + [sl + '-'] + STATE_STUDY.get(st, [])
        notes = [(f'/study/{d}/', study_title(d)) for d in sdirs if any(d.startswith(x) for x in pre)]
        notes += [(f'/study-material/{b}/', None) for b in dict.fromkeys(WEBBOOK_OF[k] for k in ks if WEBBOOK_OF.get(k))]
        notes += STATE_MORE.get(st, [])
        bt = {b: t for b, t, _, _ in WEBBOOKS}
        nh = ''.join(f'<a class="chip" href="{u}">{e(t or bt.get(u.split("/")[2], u.split("/")[2].replace("-", " ").capitalize()))}</a>' for u, t in notes if t or u.startswith('/study-material/'))
        noteh = f'<div class="panel"><h2>Free {e(st)} notes and study material</h2><div class="chips" style="margin-top:8px">{nh}</div></div>' if nh else ''
        mk = ''.join(f'<a class="chip" href="{MOCK_OF[k]}">{e(SHORT[k])} mock test</a>' for k in ks if k in MOCK_OF)
        mkh = f'<div class="panel"><h2>Free {e(st)} mock tests</h2><div class="chips" style="margin-top:8px">{mk}</div></div>' if mk else ''
        if st in FOC.STATE: mkh = f'<div class="panel" id="mock-tests"><h2>Free {e("Kerala PSC" if st == "Kerala" else "TNPSC")} mock tests</h2><p class="muted" style="margin-top:4px">Timed, with your score and a solution for every question. Written by A2Z Prep on the exam pattern; they are not previous-year papers.</p>{FOC.state_tests(ks, globals())}</div>'
        cen = ''.join(f'<a class="chip" href="/{SLUG[k]}/">{e(SHORT[k])}</a>' for k in CENTRAL if k in SLUG)
        fq = urllib.parse.quote(st)
        names = ', '.join(SHORT[k] for k in ks)
        faqs = [(f'Which {st} government exams can I prepare for on A2Z Prep?', f'{names}. Each has a free exam guide with eligibility, syllabus and pay, plus practice questions' + (' and mock tests' if mk else '') + '.'),
                (f'Can candidates from other states apply for {st} exams?', 'It depends on the exam. Some are open to every Indian citizen with reserved seats and age relaxation only for the state\'s residents; others need a domicile certificate or the state\'s language. Each exam guide and the Career & Exam Finder say what the official notice states, and say so where we could not confirm a rule.'),
                (f'Which central government exams can I take from {st}?', 'SSC, Railway (RRB) and bank (IBPS and SBI) exams recruit across India, so candidates from ' + st + ' apply for them like anyone else. The Career & Exam Finder shows which of them fit your qualification, age and category.')]
        faq_html, faq_ld = faq_block(faqs)
        body = f'''<section><div class="wrap stack"><div><p class="eyebrow">State government exams</p><h1>{e(FOC.STATE[st]['h1']) if st in FOC.STATE else e(st) + ' Government Exams 2026–27: Dates, Eligibility and Free Preparation'}</h1>
<p class="lead">Every {e(st)} exam on A2Z Prep in one place: {e(names)}. See the next dates, the latest updates with their source, free notes and mock tests, and the central exams you can also take.</p>
<p class="updated">Last updated {UPDATED}</p>
<p style="margin-top:10px"><a class="btn" href="{FINDER}?st={fq}">Find the exams I can apply for in {e(st)}</a></p></div>
<div class="grid3">{cards}</div>
{upc}{OX.panel(globals(), f'Other {st} exams and entrance tests', 'No full guide here yet: the dates, the official site and the free notes that cover the same topics.', state=st)}{news}{noteh}{mkh}
<div class="panel"><h2>Central government exams open to {e(st)} candidates</h2><p class="small muted">SSC, Railway and bank exams recruit across India.</p><div class="chips" style="margin-top:8px">{cen}</div></div>
{faq_html}</div></section>'''
        desc = f'{st} government exams 2026–27: {names}. Next exam dates, latest updates with sources, eligibility, free notes, practice questions and mock tests.'
        write(path, page(path, FOC.STATE[st]['title'] + ' | A2Z Prep' if st in FOC.STATE else f'{st} Government Exams 2026–27: Dates, Eligibility & Free Prep | A2Z Prep', desc, body,
                         crumbs=[('/', 'Home'), ('/exams/', 'Job exams'), (STATE_HUB, 'State government exams'), (path, st)], jsonld=[faq_ld], nav='/exams/'))


# ---------------------------------------------------------------- ENTRANCE EXAMS AFTER 12TH
def ent_next(k):
    ups = sorted([u for u in upc_live(ENT_UPC) if u['code'] == k and u['d'] >= UPC_FROM.isoformat()], key=lambda u: u['d'])
    return ups[0]['when'] if ups else ''


def ent_card(k):
    x = ENT[k]
    return f'''<article class="card"><div class="top"><h3><a href="/{x["slug"]}/">{e(x["short"])}</a></h3><span class="badge{' t12' if x['level'] == '12' else ''}">{e(x.get('badge') or x['stream'].split(' (')[0])}</span></div>
<p>{e(first_sentence(x['forwhat']))}</p>
<dl class="kv"><div><dt>Conducted by</dt><dd>{e(x["body"].split(" (")[0].replace("Consortium of National Law Universities", "NLU Consortium").replace("National Board of Examinations in Medical Sciences", "NBEMS"))}</dd></div><div><dt>Mode</dt><dd>{e(x["mode"].split(" (")[0])}</dd></div><div><dt>Next</dt><dd>{e(ent_next(k))}</dd></div></dl>
<div class="links"><a class="pri" href="/{x["slug"]}/">Exam guide</a><a href="/{x["slug"]}/#pattern">Pattern &amp; syllabus</a>{''.join(re.findall(r'<a [^>]*>.*?</a>', prep_links(k)))}</div></article>'''


def ent_cat():
    out = ''
    for lv, order, ic, col, desc in [('12', ENT_ORDER, 'E', '#0e7490', 'College admission tests for medicine, engineering, central universities and law.'),
                                     ('pg', PG_ORDER, 'P', '#9333ea', 'MBA, M.Tech, M.Sc, MD/MS, LLM, lecturer (NET) and research fellowship exams.'),
                                     ('sch', SCH_ORDER, 'S', '#b45309', 'Sainik School admission tests for Class 6 and Class 9, and the SOF maths and science olympiads for Classes 1–12.')]:
        names = ''.join(f'<span>{e(ENT[k]["short"])}</span>' for k in order)
        out += (f'<details class="catsec" id="entrance-{lv}"><summary><div class="cs-l"><span class="cs-ic" style="background:{col}">{ic}</span><div><b>{HUB_NAME[lv]}</b>'
                f'<small>{desc}</small><div class="cs-names">{names}</div></div></div>'
                f'<span class="cs-r"><em>{len(order)} exams</em><i aria-hidden="true"></i></span></summary>'
                f'<div class="cs-body"><div class="grid3">{"".join(ent_card(k) for k in order)}</div><p class="small" style="margin-top:12px"><a href="{HUB[lv]}">Open the {HUB_NAME[lv].lower()} page →</a></p></div></details>')
    return out


def num_or_dash(v):
    return '—' if v is None else num(v)


def build_psu_hub():
    """State government companies: power, transport, co-operative banks. Full exams first, then the status of others."""
    P = '/state-psu-exams/'; rows = ''
    for k in PSU.ORDER:
        nxt = sorted([u for u in UPC if u['code'] == k and (u.get('end') or u['d']) >= UPDATED_ISO], key=lambda u: u['d'])
        aw = next((a['note'] for a in AWAIT if a['code'] == k), '')
        mp = MODEL_OF.get(k, [])
        rows += (f'<div class="panel"><p class="eyebrow">{e(STATE_OF[k])}</p><h3 style="margin-top:2px"><a href="/{SLUG[k]}/">{e(SHORT[k])}</a></h3><p style="margin-top:6px">{e(G[k]["about"])}</p>'
                 f'<ul class="clean" style="margin-top:8px"><li><b>Posts:</b> {e(G[k]["vac"])}</li><li><b>Next:</b> {e(nxt[0]["event"] + ": " + nxt[0]["when"]) if nxt else e(aw)}</li><li><b>Needs:</b> {e(G[k]["qlabel"])}</li></ul>'
                 f'<div class="btns" style="margin-top:10px"><a class="btn" href="/{SLUG[k]}/">Exam guide</a><a class="btn ghost" href="{prac_url(k)}">{qcount(k)} questions</a>' + (f'<a class="btn ghost" href="/mock-tests/{mp[0]["slug"]}/">{len(mp)} timed papers</a>' if mp else '') + '</div></div>')
    oth = ''.join(f'<div class="panel"><p class="eyebrow">{e(st)}</p><h3 style="margin-top:2px">{e(co)}</h3><p style="margin-top:6px">{e(note)}</p><ul class="clean" style="margin-top:8px"><li><b>Needs:</b> {e(q)}</li><li><b>Official website:</b> <a href="{site}" rel="noopener" target="_blank">{e(site.split("//")[1].replace("www.", ""))}</a></li>'
                  + (f'<li><b>Prepare here:</b> <a href="{pg[0]}">{e(pg[1])}</a></li>' if pg else '') + f'</ul><p class="small muted" style="margin-top:6px">Report used: <a href="{rp[1]}" rel="noopener nofollow" target="_blank">{e(rp[0])}</a></p></div>' for st, co, note, q, site, pg, rp in PSU.OTHERS)
    faqs = [('What is a state PSU?', 'A company or corporation owned by a state government, such as an electricity company, a road transport corporation or a finance corporation. Its staff are company employees, and each company makes its own recruitment rules.'),
            ('Do state PSUs recruit through GATE?', 'Some have taken Assistant Engineers through GATE scores in some years. The five recruitments with full preparation on this page have their own tests. Read the notice of each company.'),
            ('Which subjects are common to these exams?', 'Reasoning, arithmetic, general knowledge and English are common. Technical posts have half or more of the marks on the trade or engineering branch. Many states also test the state language.'),
            ('Can I apply from another state?', 'It depends on the company. Some ask for domicile or for the state language up to Class 10. Check the eligibility part of the notice before you pay the fee.')]
    fq, fld = faq_block(faqs)
    body = (f'<section><div class="wrap stack"><div><p class="eyebrow">State exams</p><h1>State PSU Exams: Power, Transport and Co-operative Jobs</h1><p class="lead">Recruitment by companies that state governments own, with free preparation for five live power-company exams.</p>'
            f'<p class="small muted">Status read on {PSU.CK} from the reports named on each page. We could not check the companies’ own websites, so confirm every date in the official notice.</p></div>'
            f'<div><h2>Full preparation on this site</h2><div class="grid2" style="margin-top:10px">{rows}</div></div>'
            '<div class="panel"><h2>Study once, use in every power company exam</h2><p style="margin-top:6px"><a href="/study/electrical-basics-power-company-exams/">Electrical basics: circuits, transformers, motors, lines, safety and the Electricity Act</a></p>'
            f'<p style="margin-top:6px"><a href="/{SLUG["SSCJE"]}/">SSC JE</a> and <a href="/{SLUG["RRBJE"]}/">RRB JE</a> have the same engineering branches, and <a href="/{SLUG["GATE"]}/">GATE</a> helps for Assistant Engineer papers.</p></div>'
            f'<div><h2>Other state companies</h2><div class="grid2" style="margin-top:10px">{oth}</div></div>{fq}<div data-share="State PSU exams: free preparation: https://www.a2zprep.in{P}" data-lead="Share with a friend who is preparing."></div></div></section>')
    write(P, page(P, 'State PSU Exams 2026–27: Power, Transport and Co-operative Jobs | A2Z Prep', 'State PSU recruitment: Chhattisgarh power companies, RVUNL, PSPCL, WBSETCL and MAHATRANSCO with free practice, model papers and dates, and the status of other state companies.', body, crumbs=[('/', 'Home'), (STATE_HUB, 'State exams'), (P, 'State PSU exams')], jsonld=[fld], nav=STATE_HUB))


def build_psc_hub():
    """State PSC exams in one place, grouped by state: each with its next date, papers and practice."""
    rows, n, today = '', 0, TODAY_ISO
    comm = {'Andhra Pradesh': 'APPSC', 'Assam': 'APSC', 'Bihar': 'BPSC', 'Chhattisgarh': 'CGPSC', 'Gujarat': 'GPSC', 'Haryana': 'HPSC', 'Himachal Pradesh': 'HPPSC', 'Jharkhand': 'JPSC', 'Karnataka': 'KPSC', 'Kerala': 'Kerala PSC', 'Madhya Pradesh': 'MPPSC', 'Maharashtra': 'MPSC', 'Odisha': 'OPSC', 'Punjab': 'PPSC', 'Rajasthan': 'RPSC', 'Tamil Nadu': 'TNPSC', 'Telangana': 'TGPSC', 'Uttar Pradesh': 'UPPSC', 'Uttarakhand': 'UKPSC', 'West Bengal': 'WBPSC'}
    near, jump, sts = [], '', 0
    for st in sorted(STATE_PAGES):
        ks = [k for k in SLUG if STATE_OF.get(k) == st and k in G and k not in PSU.ORDER and re.search(r'Public Service Commission|PSC|Service Selection|Subordinate Services|State Civil Services', G[k].get('body', '') + ' ' + G[k].get('full', ''))]
        if not ks: continue
        n += len(ks); sts += 1
        items = ''
        for k in ks:
            nxt = sorted([u for u in UPC if u['code'] == k and u.get('end', u['d']) >= today], key=lambda u: u['d'])
            near += nxt[:1]
            nd = f'<br><span class="small"><b>{e(nxt[0]["when"])}</b>: {e(nxt[0]["event"])}</span>' if nxt else ''
            papers = len(MODEL_OF.get(k, []))
            L = ([f'<a href="{MOCK_OF[k]}">Mock test</a>'] if k in MOCK_OF else []) + ([f'<a href="/{SLUG[k]}/syllabus/">{papers} model papers</a>' if papers > 1 else f'<a href="/model-papers/{MODEL_OF[k][0]["slug"]}/">Model paper</a>'] if papers else []) + ([f'<a href="{prac_url(k)}">{qcount(k):,} questions</a>'] if qcount(k) else []) + ([f'<a href="{MW.hub(k)}">Mains answers</a>'] if k in MW.SETS else []) + [f'<a href="/{SLUG[k]}/syllabus/">Syllabus</a>']
            items += f'<li><a href="/{SLUG[k]}/"><b>{e(SHORT[k])}</b></a>{nd}<br><span class="small">{" · ".join(L)}</span></li>'
        sid = re.sub(r'[^a-z]+', '-', st.lower())
        jump += f'<a class="chip" href="#{sid}">{e(st)}</a>'
        rows += f'<div class="panel" id="{sid}"><h2><a href="{STATE_PAGES[st]}">{e(st)}{f" ({comm[st]})" if st in comm else ""}</a></h2><ul class="clean stack-sm" style="margin-top:8px">{items}</ul><p class="small" style="margin-top:8px"><a href="{STATE_PAGES[st]}">All {e(st)} government exams →</a></p></div>'
    near = ''.join(up_row(u) for u in sorted(near, key=lambda u: u['d'])[:10])
    body = f'''<section><div class="wrap stack"><div><p class="eyebrow">State exams</p><h1>State PSC Exams 2026–27: Syllabus, Mock Tests and Dates by State</h1>
<p class="lead">{n} exams of state public service commissions and selection boards in {sts} states and Union Territories. Each has a free guide, syllabus and practice questions, and most have full model papers.</p>
<p class="small muted">Some dates come from the commissions and some from news reports; each exam page says which. Confirm every date on the commission’s website.</p></div>
<div class="panel"><h2>Next State PSC dates</h2><ul class="uplist">{near}</ul><p class="small" style="margin-top:6px"><a href="/upcoming-exams/">Full exam calendar →</a></p></div>
<div class="panel"><h2>Choose your state</h2><div class="chips" style="margin-top:8px">{jump}</div></div>
<div class="panel"><h2>Common to every State PSC</h2><p style="margin-top:6px">Most state exams share a general studies core: Indian history and national movement, geography, polity, economy, science and current affairs. Practise that core once, then add your state's own history, geography and culture.</p>
<div class="btns" style="margin-top:10px"><a class="btn" href="/practice/">General studies practice</a><a class="btn ghost" href="/current-affairs/states/">State current affairs</a><a class="btn ghost" href="/question-of-the-day/">Question of the day</a></div></div>
<div class="grid2">{rows}</div>
</div></section>'''
    write('/state-psc/', page('/state-psc/', 'State PSC Exams 2026–27: Syllabus, Free Mock Tests, Dates by State | A2Z Prep',
          f'Free preparation for {n} State PSC and selection board exams in {sts} states: UP, MP, Bihar, Rajasthan, Telangana, Odisha, Gujarat, Kerala, Tamil Nadu and more, with syllabus, model papers and dates.',
          body, crumbs=[('/', 'Home'), (STATE_HUB, 'State exams'), ('/state-psc/', 'State PSC')], nav=STATE_HUB))


def build_entrance():
    for k in ENT_ORDER + PG_ORDER + SCH_ORDER:
        x = ENT[k]
        sl = x['slug']
        lv = x['level']; yr = x.get('yr', '2027'); hub = HUB[lv]
        facts = [('Full name', x['full']), ('Conducted by', x['body']), ('For admission to', x['forwhat']), ('Stream needed', x['stream']),
                 ('How often', x['freq']), ('Mode', x['mode']), ('Candidates', x['cands']), ('Official website', x['site'])]
        facts_h = ''.join(f'<tr><th>{e(a)}</th><td>{e(b)}</td></tr>' for a, b in facts)
        dates = ''.join(f'<li class="uprow"><div class="upwhen">{e(a)}</div><div class="upwhat">{e(b)} <span class="upst {ST_LABEL[c][1]}">{ST_LABEL[c][0]}</span></div></li>' for a, b, c in x['dates'])
        elig = ''.join(f'<tr><th>{e(a)}</th><td>{e(b)}</td></tr>' for a, b in x['elig'])
        stages = ''
        for name, time, mark, rows in x['stages']:
            has = any(r[1] is not None for r in rows)
            if has:
                tr = ''.join(f'<tr><td>{e(r[0])}</td><td class="r num">{num_or_dash(r[1])}</td><td class="r num">{num_or_dash(r[2])}</td></tr>' for r in rows)
                tot_q = sum(r[1] for r in rows if r[1] is not None and r[0] != 'Total')
                tot_m = sum(r[2] for r in rows if r[2] is not None and r[0] != 'Total')
                foot = f'<tr class="tot"><td>Total</td><td class="r num">{tot_q}</td><td class="r num">{tot_m}</td></tr>' if len([r for r in rows if r[1] is not None]) > 1 and not any(r[0] == 'Total' for r in rows) else ''
                tbl = f'<div class="tscroll"><table><thead><tr><th>Section</th><th class="r">Questions</th><th class="r">Marks</th></tr></thead><tbody>{tr}{foot}</tbody></table></div>'
            else:
                tbl = '<ul class="clean">' + ''.join(f'<li>{e(r[0])}</li>' for r in rows) + '</ul>'
            stages += f'<h3 style="margin-top:14px">{e(name)}</h3><p class="muted small">Time: {e(time)} · Marking: {e(mark)}</p>{tbl}'
        syl = ''.join(f'<h3 style="margin-top:12px">{e(a)}</h3><p>{e(b)}</p>' for a, b in x['syl'])
        admit = ''.join(f'<tr><th>{e(a)}</th><td>{e(b)}</td></tr>' for a, b in x['admit'])
        tips = ''.join(f'<li>{e(t)}</li>' for t in x['tips'])
        srcs = ''.join(f'<li><a href="{e(b)}" rel="nofollow noopener" target="_blank">{e(a)}</a></li>' for a, b in x['src'])
        others = ''.join(f'<a class="chip" href="/{ENT[o]["slug"]}/">{e(ENT[o]["short"])}</a>' for o in {'12': ENT_ORDER, 'pg': PG_ORDER, 'sch': SCH_ORDER}[lv] if o != k)
        faq_html, faq_ld = faq_block(x['faq'])
        sch_notes = ('<div class="panel"><h2>' + ('Free Sainik School study notes' if k == 'AISSEE' else 'Free olympiad study notes') + '</h2><ul class="clean" style="margin-top:8px">'
                     + ''.join(f'<li><a href="/study/{r[0]}/">{e(r[1])}</a></li>' for r in READER if ('AISSEE' if k == 'AISSEE' else 'Olympiads') in r[2]) + '</ul></div>')
        body = f'''<section><div class="wrap stack">
<div><p class="eyebrow">{ {"12": "Entrance exam after 12th", "pg": "Exam after graduation", "sch": "School entrance exam" if k == "AISSEE" else "School olympiad"}[lv]}</p><h1>{e(x["short"])} {yr}: Exam Date, Eligibility, Pattern and Syllabus</h1>
<p class="lead">{e(x["about"])}</p>{prep_bar(k)}{DEEP.update_box(k, globals())}{checked_line(k)}
<div class="btns" style="margin-top:12px"><a class="btn" href="{e(x["site_url"])}" rel="nofollow noopener" target="_blank">Official website: {e(x["site"])}</a><a class="btn ghost" href="{hub}">{HUB_NAME[lv]}</a></div></div>
<div class="panel"><h2>{e(x["short"])} at a glance</h2><div class="tscroll" style="margin-top:8px"><table class="kvt"><tbody>{facts_h}</tbody></table></div></div>
<div class="panel"><h2>{e(x["short"])} {yr} important dates</h2><ul class="uplist">{dates}</ul><p class="muted small" style="margin-top:6px">Expected dates follow previous years and change once the official notice is out. <a href="/upcoming-exams/">Exam calendar →</a></p></div>
{imp_links(k)}<div class="panel"><h2>Eligibility</h2><div class="tscroll" style="margin-top:8px"><table class="kvt"><tbody>{elig}</tbody></table></div></div>
<div class="panel" id="pattern"><h2>Exam pattern</h2>{stages}<p style="margin-top:10px">{e(x["pattern_note"])}</p></div>
<div class="panel"><h2>Syllabus</h2>{syl}<p class="muted small" style="margin-top:10px">{e(x["syl_note"])}</p></div>
<div class="panel"><h2>Admission after the exam</h2><div class="tscroll" style="margin-top:8px"><table class="kvt"><tbody>{admit}</tbody></table></div><p style="margin-top:8px">{e(x["seats"])}</p></div>
{DEEP.ent(k, globals())}{sch_notes if lv == 'sch' else ''}<div class="panel"><h2>{'Quick tips and free practice' if k in DEEP.TOP30 else 'How to prepare'}</h2><ul class="clean" style="margin-top:8px">{tips}</ul>
<div class="btns" style="margin-top:12px">{f'<a class="btn alt" href="{MOCK_OF[k]}">Free {e(x["short"])} mock test</a>' if k in MOCK_OF else ''}{f'<a class="btn" href="{BOOKS[k]}">Free {e(x["short"])} study material</a>' if k in BOOKS else ''}<a class="btn{' ghost' if k in BOOKS else ''}" href="/{sl}/syllabus/">{e(x["short"])} syllabus, weightage &amp; past papers</a>{f'<a class="btn ghost" href="/{sl}/{UPD_SLUG}/">Admit card, answer key &amp; result</a>' if k in UPD else ''}</div>
<p style="margin-top:12px"><a href="{prac_url(k)}">Practise {qcount(k)} {e(x["short"])} questions with solutions →</a></p>
<p class="small" style="margin-top:8px">Free tools: <a href="/tools/photo-signature-resizer/">photo and signature resizer</a> · <a href="/tools/negative-marking-calculator/">score calculator</a>{' · <a href="/tools/jee-main-percentile-rank/">JEE Main percentile to rank</a>' if k in ('JEEM', 'JEEA') else ''}</p></div>
{guide_share(x["short"], f"/{sl}/", k in MOCK_OF)}
{faq_html}
<div class="panel"><h2>Other {HUB_NAME[lv].lower()}</h2><div class="chips" style="margin-top:8px">{others}<a class="chip" href="{hub}">More exams</a></div></div>
<div class="panel"><h2>Sources</h2><ul class="clean" style="margin-top:8px">{srcs}</ul><p class="muted small" style="margin-top:6px">Always confirm dates and rules on the official website, {e(x["site"])}.</p></div>
</div></section>'''
        ld = {'@context': 'https://schema.org', '@type': 'Article', 'headline': f'{x["short"]} {yr}: Exam Date, Eligibility, Pattern and Syllabus', 'dateModified': UPDATED_ISO,
              'author': {'@type': 'Organization', 'name': 'A2Z Prep'}, 'publisher': {'@type': 'Organization', 'name': 'A2Z Prep'}}
        write(f'/{sl}/', page(f'/{sl}/', f'{x["short"]} {yr}: Exam Date, Eligibility, Pattern & Syllabus | A2Z Prep',
                              f'{x["short"]} {yr} guide: exam date, eligibility, exam pattern, marking scheme, syllabus and admission process. {first_sentence(x["forwhat"])}',
                              body, crumbs=[('/', 'Home'), (ADM, 'Entrance exams'), (hub, HUB_NAME[lv]), (f'/{sl}/', x['short'])], jsonld=[faq_ld, ld], nav=ENT_HUB))
    # admissions hub (both levels)
    ups_all = ''.join(up_row(u) for u in sorted([u for u in upc_live(ENT_UPC) if u['d'] >= UPC_FROM.isoformat()], key=lambda u: u['d'])[:8])
    body = f'''<section><div class="wrap stack">
<div><p class="eyebrow">Studying for an admission</p><h1>Entrance Exams: Admission Tests After 12th and After Graduation</h1>
<p class="lead">{len(ENT_ORDER) + len(PG_ORDER) + len(SCH_ORDER)} entrance exams for school, college and higher studies, each with eligibility, dates, exam pattern, syllabus, past papers and practice. Free.</p><p class="updated">Last updated {UPDATED}</p>
<div class="chips" style="margin-top:10px"><a class="chip" href="#after-12th">After 12th</a><a class="chip" href="#after-graduation">After graduation</a><a class="chip" href="#school-entrance">School (Sainik School)</a><a class="chip" href="/exams/">Looking for a job instead? Govt exams →</a></div></div>
<div id="after-12th"><h2>After 12th (Plus Two): medicine, engineering, central universities, law</h2><p class="muted" style="margin:4px 0 12px"><a href="{ENT_HUB}">Which exam for which course, other state tests and FAQs →</a></p><div class="grid3">{"".join(ent_card(k) for k in ENT_ORDER)}</div></div>
<div id="after-graduation"><h2>After graduation: MBA, M.Tech, M.Sc, MD/MS, LLM, lecturer and research</h2><p class="muted" style="margin:4px 0 12px"><a href="{ENT_HUB_PG}">Which exam for which goal, other exams and FAQs →</a></p><div class="grid3">{"".join(ent_card(k) for k in PG_ORDER)}</div></div>
<div id="school-entrance"><h2>School entrance and olympiads: Sainik Schools (Class 6 and Class 9), SOF maths and science olympiads (Classes 1–12)</h2><p class="muted" style="margin:4px 0 12px">Sainik School tests are for children in Class 5 or Class 8; the olympiads are school competitions. <a href="/study/sainik-school-class-6-mathematics/">Free Sainik School notes →</a> <a href="/study/olympiad-reasoning-achievers-section/">Free olympiad notes →</a></p><div class="grid3">{"".join(ent_card(k) for k in SCH_ORDER)}</div></div>
<div class="panel"><h2>Coming up</h2><ul class="uplist">{ups_all}</ul><p class="small" style="margin-top:6px"><a href="/upcoming-exams/">Full exam calendar →</a></p></div>
</div></section>'''
    write(ADM, page(ADM, 'Entrance Exams 2027: NEET, JEE, CUET, CLAT, CAT, GATE & More | A2Z Prep',
                    'Entrance exams after 12th and after graduation: NEET, JEE Main, JEE Advanced, CUET, CLAT, CAT, XAT, GATE, IIT JAM, CUET PG, UGC NET, NEET PG and more.',
                    body, crumbs=[('/', 'Home'), (ADM, 'Entrance exams')], nav=ADM))
    # hub
    cmap = ''.join(f'<tr><td>{e(a)}</td><td>' + (f'<a href="{c}">{e(b)}</a>' if c else e(b)) + '</td></tr>' for a, b, c in COURSE_MAP)
    oth = ''.join(f'<tr><td><b>{e(a)}</b></td><td>{e(b)}</td><td class="small">{e(c)}</td></tr>' for a, b, c in OTHERS)
    ups = ''.join(up_row(u) for u in sorted([u for u in upc_live(ENT_UPC) if ENT[u['code']]['level'] == '12' and u['d'] >= UPC_FROM.isoformat()], key=lambda u: u['d']))
    faqs = [('Which entrance exams can I take after 12th?', 'The main all-India ones are NEET UG (medicine), JEE Main and JEE Advanced (engineering), CUET UG (central universities), CLAT (law) and NDA (defence officer). States also hold their own engineering entrance tests, such as KEAM, MHT CET and KCET.'),
            ('Which entrance exam is for MBBS?', 'NEET UG. Every MBBS and BDS seat in India, including AIIMS and JIPMER, is filled through NEET.'),
            ('Can I write entrance exams while in Class 12?', 'Yes. NEET, JEE Main, CUET and CLAT all accept students who are appearing in the Class 12 board exams that year.'),
            ('Which exams can arts or commerce students take?', 'CUET UG and CLAT are open to every stream. NDA (Army wing), IPMAT, NIFT, NID and NCHM JEE are also open to all streams.')]
    faq_html, faq_ld = faq_block(faqs)
    body = f'''<section><div class="wrap stack">
<div><p class="eyebrow">After Class 12</p><h1>Entrance Exams After 12th: NEET, JEE, CUET, CLAT and More</h1>
<p class="lead">Which entrance exam to take for which course, with 2027 dates, eligibility, exam pattern and syllabus. All free, in plain language.</p><p class="updated">Last updated {UPDATED}</p><div class="chips" style="margin-top:10px"><a class="chip" href="{ENT_HUB_PG}">Finished graduation? Exams after graduation →</a></div></div>
<div class="grid3">{"".join(ent_card(k) for k in ENT_ORDER)}</div>
<div class="panel"><h2>Which exam for which course?</h2><div class="tscroll" style="margin-top:8px"><table><thead><tr><th>You want</th><th>Take this exam</th></tr></thead><tbody>{cmap}</tbody></table></div></div>
<div class="panel"><h2>Coming up</h2><ul class="uplist">{ups}</ul></div>
<div class="panel"><h2>Other entrance exams after 12th</h2><div class="tscroll" style="margin-top:8px"><table><thead><tr><th>Exam</th><th>For</th><th>Official website</th></tr></thead><tbody>{oth}</tbody></table></div><p class="muted small" style="margin-top:6px">We have no full guide for these yet. Confirm dates on each official website.</p></div>
{OX.panel(globals(), 'State and private entrance exam dates 2027', 'Dates announced or reported so far, with the official site for each.', groups=('ug',))}
<div class="panel"><h2>Prefer a government job after 12th?</h2><p style="margin-top:6px">SSC CHSL, RRB NTPC, NDA, Agniveer, Delhi Police and state police exams are open after 12th. <a href="/govt-jobs-after-12th/">See government jobs after 12th →</a></p></div>
{faq_html}
</div></section>'''
    write(ENT_HUB, page(ENT_HUB, 'Entrance Exams After 12th 2027: NEET, JEE, CUET, CLAT | A2Z Prep',
                        'Entrance exams after 12th for 2027: NEET UG, JEE Main, JEE Advanced, CUET UG, CLAT, state CETs and more, with dates, eligibility, pattern and syllabus.',
                        body, crumbs=[('/', 'Home'), (ADM, 'Entrance exams'), (ENT_HUB, 'Entrance exams after 12th')], jsonld=[faq_ld], nav=ENT_HUB))
    # after-graduation hub
    cmap = ''.join(f'<tr><td>{e(a)}</td><td>' + (f'<a href="{c}">{e(b)}</a>' if c else e(b)) + '</td></tr>' for a, b, c in PG_COURSE_MAP)
    oth = ''.join(f'<tr><td><b>{e(a)}</b></td><td>{e(b)}</td><td class="small">{e(c)}</td></tr>' for a, b, c in PG_OTHERS)
    ups = ''.join(up_row(u) for u in sorted([u for u in upc_live(ENT_UPC) if ENT[u['code']]['level'] == 'pg' and u['d'] >= UPC_FROM.isoformat()], key=lambda u: u['d']))
    faqs = [('Which exams can I take after graduation?', 'For higher studies: CAT, XAT and CMAT (MBA), GATE (M.Tech, M.E. and PSU jobs), IIT JAM (M.Sc at IITs), CUET PG (central universities), NEET PG (MD/MS), CLAT PG (LLM), and UGC NET or CSIR NET for lecturer posts and research fellowships. For jobs: SSC CGL, bank PO, UPSC civil services and other government exams.'),
            ('Which exam after graduation has the most candidates?', 'GATE (over 10 lakh registered in 2026) and UGC NET (7.7 lakh registered in the June 2026 session alone) are the largest, followed by CUET PG and CAT.'),
            ('Which exam is for becoming a college lecturer?', 'UGC NET for humanities, social sciences, commerce and similar subjects, and CSIR NET for the sciences. State SET exams qualify you for lecturer posts within a state.'),
            ('Can final-year students apply?', 'Yes. CAT, XAT, CMAT, GATE (from the third year), IIT JAM, CUET PG, UGC NET, CSIR NET and CLAT PG all accept final-year students.')]
    faq_html, faq_ld = faq_block(faqs)
    body = f'''<section><div class="wrap stack">
<div><p class="eyebrow">After graduation</p><h1>Exams After Graduation: CAT, GATE, CUET PG, UGC NET, NEET PG and More</h1>
<p class="lead">The major exams for a master\'s, MBA, M.Tech, MD/MS, LLM, lecturer posts and research fellowships, with 2026–27 dates, eligibility, exam pattern and syllabus.</p><p class="updated">Last updated {UPDATED}</p>
<div class="chips" style="margin-top:10px"><a class="chip" href="/govt-jobs-after-graduation/">Government jobs after graduation →</a><a class="chip" href="{ENT_HUB}">Entrance exams after 12th →</a></div></div>
<div class="grid3">{"".join(ent_card(k) for k in PG_ORDER)}</div>
<div class="panel"><h2>Which exam for which goal?</h2><div class="tscroll" style="margin-top:8px"><table><thead><tr><th>You want</th><th>Take this exam</th></tr></thead><tbody>{cmap}</tbody></table></div></div>
<div class="panel"><h2>Coming up</h2><ul class="uplist">{ups}</ul></div>
<div class="panel"><h2>Other exams after graduation</h2><div class="tscroll" style="margin-top:8px"><table><thead><tr><th>Exam</th><th>For</th><th>Official website</th></tr></thead><tbody>{oth}</tbody></table></div><p class="muted small" style="margin-top:6px">We have no full guide for these yet. Confirm dates on each official website.</p></div>
{faq_html}
</div></section>'''
    write(ENT_HUB_PG, page(ENT_HUB_PG, 'Exams After Graduation 2027: CAT, GATE, CUET PG, UGC NET, NEET PG | A2Z Prep',
                           'Exams after graduation: CAT, XAT, CMAT, GATE, IIT JAM, CUET PG, UGC NET, CSIR NET, NEET PG and CLAT PG, with dates, eligibility, pattern and syllabus.',
                           body, crumbs=[('/', 'Home'), (ADM, 'Entrance exams'), (ENT_HUB_PG, 'Exams after graduation')], jsonld=[faq_ld], nav=ENT_HUB))


# ---------------------------------------------------------------- ABOUT + 404
def build_about():
    nq = distinct_q()
    body = f'''<section><div class="wrap stack" style="max-width:820px">
<div><h1>About A2Z Prep</h1><p class="lead">A2Z Prep is a free website that helps anyone who has passed 10th, 12th or a degree find the right government job or entrance exam and prepare for it, without paying for coaching.</p><p class="updated">Last updated {UPDATED}</p></div>
<div class="panel"><h2>Why we built it</h2><p style="margin-top:8px">Every year crores of young Indians apply for government exams, often without knowing which exam suits them, what the job really involves or how the career grows. Good guidance is usually hidden behind paid courses. A2Z Prep puts it in one place, in plain language, for free.</p></div>
<div class="panel" id="founders"><h2>Our founders</h2><p style="margin-top:8px">A2Z Prep is co-founded by:</p><ul class="clean" style="margin-top:8px"><li><b>Dr Kavya M J</b>, MDS, Government Dental College, Kottayam</li><li><b>Shankar M S</b>, MBA, IIM Bangalore</li></ul></div>
<div class="panel"><h2>Who writes it</h2><p style="margin-top:8px">A2Z Prep is written and maintained by a small independent team led by its co-founders. We are not a coaching institute and we do not sell courses. We do not claim to be examiners or officials, and we do not put names of experts on pages they have not worked on.</p></div>
<div class="panel" id="how-we-check"><h2>How we write and check content</h2><ul class="clean" style="margin-top:8px">
<li>We use AI tools to help write this site's guides, notes and questions.</li>
<li><b>Exam guides</b> are compiled from official notices and websites (SSC, RRB, IBPS, SBI, UPSC, NTA, CBSE, state PSCs and boards) and, where we could not open the official notice, from news and coaching sites. Every guide lists its sources at the bottom and says which kind they are.</li>
<li><b>"Facts last checked"</b> on each guide is the date we last compared its age limits, qualifications, pay, pattern and dates against those sources. Time-sensitive facts, such as exam dates, age limits, vacancies, RBI rates and current affairs, are re-checked when a new notice comes out, and we review every guide at least once a month.</li>
<li><b>Syllabus and patterns</b> follow the latest official notification. Topic weightage comes from published analyses of recent papers, and we say so where it is an estimate.</li>
<li><b>Practice and mock questions</b> ({nq} practice questions and every mock test) are original. We study previous papers only for topics, style and difficulty; we never copy them, and we link to official past papers instead. Every answer key is re-solved in a separate check before it goes live: each calculation is redone, each puzzle is tested to have exactly one answer, and each fact is matched to a source.</li>
<li><b>Study material</b> is written as plain-language theory notes for the official syllabus, with dated facts marked "as of" the date we checked them.</li></ul></div>
<div class="panel"><h2>Corrections</h2><p style="margin-top:8px">If you find a mistake, such as a wrong answer, an outdated age limit or a broken link, send us a message on Instagram (<a href="/request/">use the request page</a>, tick "A correction" and include the page address). We check it against the official source and fix it as soon as we can, and the "Facts last checked" date on that guide changes when we do.</p></div>
<div class="panel"><h2>What A2Z Prep is not</h2><p style="margin-top:8px">We are not a government body and are not linked to any exam body. Notifications change every year, so always confirm dates, age limits and vacancies on the official website before applying.</p></div>
<div class="panel" id="location"><h2>Your location and privacy</h2><p style="margin-top:8px">The "Use my location" button on exam lists asks your browser for your location only when you press it, or automatically if you have already allowed this site to use it. Your position is matched to a state inside your own browser, using a state boundary map stored on this site, and is never sent to us or to anyone else. Only the state you pick is remembered, in your browser, so the list stays filtered on your next visit. State boundaries: <a href="https://github.com/datameet/maps/tree/master/website/docs/data/geojson" target="_blank" rel="noopener">India state boundaries</a> by the <a href="http://datameet.org/" target="_blank" rel="noopener">DataMeet India community</a> (<a href="https://creativecommons.org/licenses/by/4.0/" target="_blank" rel="noopener">CC BY 4.0</a>), simplified for this purpose.</p></div>
<div class="panel"><h2>Contact</h2><p style="margin-top:8px">Message us on Instagram at <a href="{IG_URL}" target="_blank" rel="noopener">@a2zprep.in</a>, or use the <a href="/request/">request page</a> to ask for an exam, study material or a correction.</p></div>
</div></section>'''
    write('/about/', page('/about/', 'About A2Z Prep – Free Government Exam Guidance', 'Who we are and who founded A2Z Prep, how its content is researched and checked, and how to report a correction.',
                          body, crumbs=[('/', 'Home'), ('/about/', 'About')], nav='/about/'))
    nf = page('/404.html', 'Page not found | A2Z Prep', 'This page does not exist.',
              '<section><div class="wrap"><h1>Page not found</h1><p class="lead">The page you were looking for has moved or does not exist.</p><div class="btns"><a class="btn" href="/">Go to home</a><a class="btn ghost" href="/exams/">All exam guides</a><a class="btn ghost" href="/practice/">Practice questions</a></div></div></section>')
    nf = nf.replace('<link rel="canonical" href="https://www.a2zprep.in/404.html">', '<meta name="robots" content="noindex">')
    write('/404.html', nf)


# ---------------------------------------------------------------- SITEMAP etc
def search_kind(p):
    if p.endswith('/syllabus/'): return 'Syllabus & pattern'
    if p.endswith(f'/{UPD_SLUG}/'): return 'Admit card & result'
    if p.startswith('/practice/'): return 'Practice'
    if p.startswith('/study-material/'): return 'Study material'
    return 'Exam guide' if p.strip('/') in [SLUG[k] for k in ALLX] else 'Page'


def build_request():
    opts = ''.join(f'<option>{e(SHORT[k])}</option>' for k in sorted(ALLX, key=lambda k: SHORT[k].lower()))
    wants = ['Study material', 'More practice questions', 'A mock test', 'Notes in Tamil', 'Notes in Hindi', 'Exam guide or eligibility', 'A correction']
    chk = ''.join(f'<label class="rq-c"><input type="checkbox" name="w" value="{w}"> {w}</label>' for w in wants)
    body = f'''<section><div class="wrap" style="max-width:760px">
<p class="eyebrow">Tell us what you need</p><h1>Request an Exam or Study Material</h1>
<p class="lead">Missing your exam, a topic, more questions or a mock test? Pick what you need below and send it to us as an Instagram message. We read every one, and requests decide what we build next.</p>
<form class="panel rq" id="rq">
<label class="f" for="rq-exam">Exam<select id="rq-exam"><option value="">Choose an exam (or type below)</option>{opts}</select></label>
<label class="f" for="rq-other">Exam not in the list, or a specific topic<input id="rq-other" type="text" maxlength="80" placeholder="e.g. Bihar Police Constable, or Trigonometry for NDA"></label>
<fieldset class="rq-w"><legend>What do you need?</legend>{chk}</fieldset>
<label class="f" for="rq-note">Anything else (optional)<textarea id="rq-note" rows="3" maxlength="400" placeholder="e.g. More Tamil grammar questions with explanations"></textarea></label>
<input id="rq-page" type="hidden" value="">
<label class="f" for="rq-msg">Your message<textarea id="rq-msg" rows="5" readonly></textarea></label>
<button class="btn ig" type="submit">{IG_ICON}<span>Copy message and open Instagram</span></button>
<p class="small muted" id="rq-st" aria-live="polite">The message is copied for you; Instagram opens the chat with @a2zprep.in, where you paste and send it. You need an Instagram account.</p>
</form>
<p class="muted small" style="margin-top:14px">Found a wrong answer or an outdated date? Tell us the page and we will check it against the official source.</p>
</div></section>'''
    write('/request/', page('/request/', 'Request an Exam or Study Material | A2Z Prep',
                            'Tell A2Z Prep which exam, study material, practice questions or mock test you need next. Send your request as an Instagram message.',
                            body, crumbs=[('/', 'Home'), ('/request/', 'Request an exam')]).replace('<link rel="canonical"', '<meta name="robots" content="noindex,follow"><link rel="canonical"', 1))  # a form, not a search result


ANA = json.load(open(os.path.join(TOOLS, 'analysis.json'), encoding='utf-8'))['exams']
ANA_OF = {x['code']: f"/exam-analysis/{x['id']}/" for x in ANA}


def _ana_date(d):
    return _dt.date.fromisoformat(d).strftime('%-d %B %Y')


def build_analysis():
    """Shift-wise exam analysis pages compiled from public candidate-feedback reports (no questions reproduced)."""
    dcls = {'Easy': 'dz-e', 'Easy to Moderate': 'dz-em', 'Moderate': 'dz-m', 'Moderate to Difficult': 'dz-md', 'Difficult': 'dz-d'}
    def chip(d):
        return f'<span class="dz {dcls.get(d, "dz-m")}">{e(d)}</span>'
    cards = ''
    for x in ANA:
        k, url = x['code'], f"/exam-analysis/{x['id']}/"
        sh = x['shifts']
        last = sh[-1]
        shifts_h = ''
        for i, s in enumerate(reversed(sh)):
            sid = f"s-{s['date']}-{s['shift'].lower().replace(' ', '')}"
            secs = ''.join(f'<tr><td>{e(a)}</td><td>{chip(b)}</td><td class="r num">{e(c)}</td></tr>' for a, b, c in s['sections'])
            tp = ''
            for sec, rows in s['topics'].items():
                mx = max(int(re.findall(r'\d+', n)[-1]) for _, n in rows)
                bars = ''.join(f'<li><span class="atn">{e(t)}</span><span class="atb"><i style="width:{round(int(re.findall(chr(92) + "d+", n)[-1]) / mx * 100)}%"></i></span><b class="num">{e(n)}</b></li>' for t, n in rows)
                tp += f'<div class="atopic"><h4>{e(sec)}: questions by topic</h4><ul class="abars">{bars}</ul></div>'
            src = ' · '.join(f'<a href="{e(u)}" rel="nofollow noopener" target="_blank">{e(t)}</a>' for t, u in s['src'])
            note = f'<p class="small muted">{e(s["note"])}</p>' if s.get('note') else ''
            shifts_h += (f'<details class="panel ashift" id="{sid}"{" open" if i == 0 else ""}><summary><span><b>{_ana_date(s["date"])}, {e(s["shift"])}</b></span>{chip(s["overall"])}<span class="muted small">Good attempts {e(s["attempts"])}</span></summary>'
                         f'<div class="tscroll" style="margin-top:10px"><table><thead><tr><th>Section</th><th>Difficulty</th><th class="r">Good attempts</th></tr></thead><tbody>{secs}'
                         f'<tr class="tot"><td><b>Overall</b></td><td>{chip(s["overall"])}</td><td class="r num"><b>{e(s["attempts"])}</b></td></tr></tbody></table></div>'
                         f'<div class="agrid">{tp}</div>{note}<p class="small muted" style="margin-top:6px">Compiled from: {src}</p></details>')
        summ = ''.join(f'<li>{e(t)}</li>' for t in x['summary'])
        prep = prep_links(k)
        faqs = [(f'How was {x["title"]} so far?', f'Reports for the shifts held so far rate the paper {sh[0]["overall"]} overall in the opening shift. The latest shift covered here ({_ana_date(last["date"])}, {last["shift"]}) was rated {last["overall"]}' + (f', with good attempts around {last["attempts"]}.' if last["attempts"] not in ('Not published', 'Not agreed') else ('; reports differ on good attempts for it, so none are shown.' if last["attempts"] == 'Not agreed' else '; good-attempt figures for it have not been published yet.'))),
                ('What are good attempts?', 'Good attempts is the number of questions a well-prepared candidate could answer with high accuracy in that shift, as estimated by coaching institutes from candidate feedback. It is not an official cut-off. Accuracy matters as much as the number attempted because of negative marking.'),
                ('Is this analysis official?', f'No. {BODY.get(k, "The exam body")} does not publish shift-wise difficulty. These figures are compiled from public reports by coaching institutes based on candidate feedback, with each source linked. Where sources differ, we show the range.')]
        fq, fld = faq_block(faqs)
        body = f"""<section><div class="wrap stack" style="max-width:900px"><div><p class="eyebrow">Exam analysis · updated {_ana_date(max(s['date'] for s in sh))}</p><h1>{e(x['title'])} Exam Analysis: Shift-wise Difficulty and Good Attempts</h1>
<p class="lead">Difficulty level, good attempts and the number of questions from each topic, shift by shift, compiled from public candidate-feedback reports. Updated after every shift during the exam window.</p></div>
<div class="panel"><h2>At a glance</h2><p class="small"><b>Exam dates:</b> {e(x['dates'])}<br><b>Pattern:</b> {e(x['pattern'])}</p><h3 style="margin-top:12px">What the shifts so far tell you</h3><ul class="clean" style="margin-top:6px">{summ}</ul>{prep}</div>
<h2>Shift-wise analysis ({len(sh)} shift{'s' if len(sh) != 1 else ''} so far)</h2>
{shifts_h}
<div class="panel"><h2>Next steps</h2><div class="btns" style="margin-top:8px">{f'<a class="btn" href="{MOCK_OF[k]}">Take the free mock test</a>' if k in MOCK_OF else ''}<a class="btn ghost" href="/tools/score-calculator/">Score calculator</a><a class="btn ghost" href="/{SLUG[k]}/{UPD_SLUG}/">Answer key and result</a>{'<a class="btn ghost" href="/cut-off/#' + SLUG[k] + '">Previous cut-offs</a>' if UPD.get(k, {}).get('cutoff') else ''}</div></div>
{fq}
<div data-share="{e(x['title'])} shift-wise analysis: difficulty, good attempts and topic-wise questions: {SITE}{url}" data-lead="Share with friends writing the next shift."></div>
<p class="muted small">A2Z Prep compiles these figures from the public reports linked under each shift; we do not reproduce any exam question. Good attempts are estimates, not official cut-offs. Where two reports differ, we show the range or note it.</p>
</div></section>"""
        write(url, page(url, f"{x['title']} Exam Analysis: Shift-wise Difficulty, Good Attempts | A2Z Prep",
                        f"{x['title']} exam analysis for every shift: difficulty level, good attempts and topic-wise number of questions, compiled from candidate-feedback reports with sources.",
                        body, crumbs=[('/', 'Home'), ('/exam-analysis/', 'Exam analysis'), (url, x['title'])], jsonld=[fld], nav='/latest-jobs/'))
        cards += (f'<a class="panel acard" href="{url}"><b>{e(x["title"])}</b><span class="small muted">{e(x["dates"])}</span>'
                  f'<span class="small">{len(sh)} shift{"s" if len(sh) != 1 else ""} analysed · latest {_ana_date(last["date"])}, {e(last["shift"])}: {chip(last["overall"])}</span></a>')
    body = f"""<section><div class="wrap stack" style="max-width:900px"><div><p class="eyebrow">Exam analysis</p><h1>Exam Analysis: Shift-wise Difficulty, Good Attempts and Topics</h1>
<p class="lead">For big exams held over many shifts, we compile the difficulty level, good attempts and topic-wise number of questions after every shift, from public candidate-feedback reports, with sources. Writing a later shift? See what came up so far.</p></div>
<div class="agrid2">{cards}</div>
<div class="panel"><h2>How to use a shift analysis</h2><ul class="clean" style="margin-top:8px"><li><b>Before your shift:</b> see which topics carry the most questions and revise those first.</li><li><b>After your exam:</b> compare your attempts with the good-attempt range, then check your score with the <a href="/tools/score-calculator/">score calculator</a>.</li><li><b>Remember:</b> difficulty varies by shift, and SSC and RRB normalise marks across shifts, so a tougher shift is not a disadvantage.</li></ul></div>
<p class="muted small">Figures are compiled from public coaching-institute reports based on candidate feedback; they are estimates, not official data.</p>
</div></section>"""
    write('/exam-analysis/', page('/exam-analysis/', 'Exam Analysis 2026: Shift-wise Difficulty and Good Attempts | A2Z Prep',
                                  'Shift-wise exam analysis for SSC CHSL 2026 and IBPS RRB Office Assistant 2026: difficulty level, good attempts and topic-wise questions, with sources.',
                                  body, crumbs=[('/', 'Home'), ('/exam-analysis/', 'Exam analysis')], nav='/latest-jobs/'))


def build_search():
    alias = {}
    for k in ALLX:
        full = (G.get(k) or {}).get('full') or (ENT[k]['full'] if k in ENT else '')
        extra = {'CGL': 'combined graduate level', 'CHSL': '10+2 ldc deo', 'MTS': 'multi tasking havaldar', 'GD': 'constable general duty capf', 'NTPC': 'railway non technical', 'GRPD': 'railway level 1',
                 'ALP': 'loco pilot railway', 'UPSC': 'ias ips civil services', 'CAPF': 'assistant commandant central armed police forces bsf crpf cisf itbp ssb', 'NEET': 'mbbs medical doctor', 'JEEM': 'engineering btech nit iit', 'JEEA': 'iit engineering', 'CUET': 'du bhu university admission',
                 'CLAT': 'law nlu llb', 'CAT': 'mba iim', 'GATE': 'mtech psu', 'UGCNET': 'lecturer jrf assistant professor', 'NEETPG': 'md ms', 'CSIRNET': 'jrf science', 'CTET': 'teacher', 'KTET': 'kerala tet teacher eligibility lp up hs lpst upst hst category 1 2 3 4 pareeksha bhavan', 'KSET': 'kerala set state eligibility test hsst higher secondary teacher lbs centre','KLDC': 'kerala clerk', 'TNG4': 'tamil nadu group iv', 'BPSC': 'bihar psc 72nd cce sdm dsp deputy collector', 'ESE': 'ies indian engineering services ese engineer cpwd group a', 'UPPET': 'up pet uttar pradesh preliminary eligibility test group c', 'KLSI': 'kerala psc si sub inspector police trainee armed police sub inspector mains 448/2025 446/2025 bns bnss bsa it act cyber crime psychology', 'KLDEG': 'kerala psc degree level prelims mains assistant company board corporation university assistant secretariat assistant kerala administrative tribunal 382/2025 269/2025', 'MPSCC': 'mpsc group c gat k combined prelims maharashtra tax assistant clerk typist excise sub inspector', 'RJCET': 'rajasthan cet graduation level rssb rsmssb common eligibility test patwari gram sevak', 'MPPC': 'mp police constable madhya pradesh mpesb esb gd sipahi', 'RPAPO': 'rajasthan apo assistant prosecution officer rpsc law llb bns bnss bsa', 'UPTGT': 'up tgt upessc trained graduate teacher assistant teacher lt grade secondary school b.ed', 'UPAUD': 'upsssc auditor assistant accountant lekha parikshak sahayak lekhakar commerce b.com', 'UPPC': 'uttar pradesh police', 'MPPSC': 'mppsc mp psc madhya pradesh state service exam sse rajya seva pariksha deputy collector dsp naib tehsildar gat', **PSC_SEARCH, **{_k: _v[4] for _k, _v in TCH.NEW.items()}, **FIN.SEARCH, **EM.SEARCH_NEW}.get(k, '')
        alias[SLUG[k]] = f'{full} {extra} {k}'.lower()
    rows = []
    for pth, (t, dsc) in SEARCH_IDX.items():
        seg = pth.strip('/').split('/')[0]
        rows.append({'t': t, 'u': pth, 'k': search_kind(pth), 'd': dsc[:140], 'a': alias.get(seg, '')})
        if pth in CHOOSER_NAMES: rows[-1]['n'] = CHOOSER_NAMES[pth]
    # short names a student may type, so the right course page comes first (25 Dec 2026)
    hits = {'/cs-executive/': ('CS Executive', 'cs|company secretary|cs course'), '/cma-intermediate/': ('CMA Intermediate', 'cma|cost accountant|cma course|icwa'),
            '/ssc-exams/': ('SSC exams', 'ssc|ssc exams'), '/railway-exams/': ('Railway exams', 'railway|railways|rrb exams'), '/bank-exams/': ('Bank exams', 'bank|bank exams|banking|insurance'),
            '/upsc-civil-services/': ('UPSC Civil Services', 'upsc|ias|ips'), '/state-psc/': ('State PSC exams', 'psc|state psc'), '/state-government-exams/': ('State government exams', 'state jobs|state govt jobs'),
            '/teaching-exams/': ('Teaching exams', 'teaching|teacher|tet'), '/defence-exams/': ('Defence exams', 'defence|army|navy|air force'),
            '/kids/': ('Class 1 to 5', 'class 1|class 2|class 3|class 4|class 5|kids|class 1 to 5'), '/school/': ('Class 6 to 12', 'school|class 6 to 12'),
            '/semester/bcom-bba/': ('B.Com and BBA notes', 'bcom|b com|bba|b com notes'), '/semester/btech/': ('B.Tech first-year notes', 'btech|b tech|engineering notes'),
            '/semester/bsc/': ('B.Sc first-year notes', 'bsc|b sc'), '/semester/': ('College semester notes', 'college|semester|degree notes')}
    for c in range(6, 13):
        hits[f'/school/class-{c}/'] = (f'Class {c}', f'class {c}|{c}th|class {c} notes')
    byu = {r['u']: r for r in rows}
    for u, (t, n) in hits.items():
        if u in byu: byu[u]['n'] = (byu[u].get('n', '') + '|' + n).strip('|')
        elif os.path.exists(os.path.join(ROOT, u.strip('/'), 'index.html')): rows.append({'t': t, 'u': u, 'k': 'Page', 'd': t, 'a': '', 'n': n})
    import search_help   # answers for a question typed in full: 'what to do after 12th'
    rows += search_help.rows(lambda u: u.split('?')[0].split('#')[0] == '/my-report/' or u.split('?')[0].split('#')[0] in SEARCH_IDX or os.path.exists(os.path.join(ROOT, u.split('?')[0].split('#')[0].strip('/'), 'index.html')))
    open(os.path.join(ROOT, 'assets', 'search.json'), 'w', encoding='utf-8').write(json.dumps(rows, ensure_ascii=False, separators=(',', ':')))
    body = '''<section><div class="wrap stack" style="max-width:820px"><div><h1>Search</h1><p class="lead">Search every exam guide, syllabus, admit card and result page, practice topic and study book on A2Z Prep.</p></div>
<form class="bigsearch" role="search" data-search data-full><label class="vh" for="ps-q">Search</label><input id="ps-q" name="q" type="search" placeholder="Try: NEET syllabus, SSC CGL salary, CLAT result" autocomplete="off" role="combobox" aria-expanded="false" aria-controls="ps-list" aria-autocomplete="list"><ul class="sres static" id="ps-list" role="listbox"></ul></form></div></section>'''
    write('/search/', page('/search/', 'Search | A2Z Prep', 'Search A2Z Prep exam guides, syllabus, admit cards, results and practice questions.', body, crumbs=[('/', 'Home'), ('/search/', 'Search')]).replace('<link rel="canonical"', '<meta name="robots" content="noindex"><link rel="canonical"'))
    PAGES.remove('/search/')


def build_login():
    if not AUTH:
        return
    body = '''<section><div class="wrap" style="max-width:520px"><div class="panel" id="login">
<h1 style="font-size:1.6rem">Sign in to A2Z Prep</h1>
<p class="lead" style="font-size:1rem">Free, with your Google account. Here is what you get:</p>
<ul class="sn-list"><li><b>Scores saved:</b> your mock test scores and practice answers are kept in your account.</li><li><b>Strong and weak topics:</b> see where you are losing marks and what to study next.</li><li><b>Your exams and study plan:</b> exam dates and your day-by-day plan in one place.</li><li><b>Any phone or computer:</b> sign in anywhere and carry on where you stopped.</li></ul>
<p class="small muted" style="margin-top:8px">Notes, practice questions and mock tests stay open to everyone without signing in.</p>
<div id="l-form"><button class="btn gbtn" type="button" id="l-google" style="width:100%;margin-top:14px"><svg width="18" height="18" viewBox="0 0 48 48" aria-hidden="true"><path fill="#FFC107" d="M43.6 20.5H42V20H24v8h11.3C33.7 32.7 29.2 36 24 36c-6.6 0-12-5.4-12-12s5.4-12 12-12c3.1 0 5.8 1.2 7.9 3.1l5.7-5.7C34 6.1 29.3 4 24 4 12.9 4 4 12.9 4 24s8.9 20 20 20 20-8.9 20-20c0-1.3-.1-2.4-.4-3.5z"/><path fill="#FF3D00" d="M6.3 14.7l6.6 4.8C14.7 15.1 19 12 24 12c3.1 0 5.8 1.2 7.9 3.1l5.7-5.7C34 6.1 29.3 4 24 4 16.3 4 9.7 8.3 6.3 14.7z"/><path fill="#4CAF50" d="M24 44c5.2 0 9.9-2 13.4-5.2l-6.2-5.2C29.2 35.1 26.7 36 24 36c-5.2 0-9.6-3.3-11.3-8l-6.5 5C9.5 39.6 16.2 44 24 44z"/><path fill="#1976D2" d="M43.6 20.5H42V20H24v8h11.3c-.8 2.2-2.2 4.2-4.1 5.6l6.2 5.2C37 39.2 44 34 44 24c0-1.3-.1-2.4-.4-3.5z"/></svg> Continue with Google</button>
<p id="l-msg" class="small" role="status" style="margin-top:8px"></p></div>
<div id="l-signed" hidden><p>Signed in as <b id="l-email"></b>.</p><p class="small muted">Your progress is saved to your account automatically.</p><p><a class="btn" href="/my-prep/">See my performance and where to focus</a></p>
<div class="btns" style="margin-top:10px"><button class="btn" type="button" id="l-continue">Continue</button><button class="btn ghost" type="button" id="l-out">Sign out</button></div></div>
<p class="muted small" style="margin-top:16px">We use your Google name and email only to run your account and save your progress. While you are signed in, we also note which pages you open and the tests and quizzes you finish, to understand how A2Z Prep is used and improve it. We never share any of this or send messages without asking.</p>
</div></div></section>'''
    write('/login/', page('/login/', 'Sign in | A2Z Prep', 'Sign in to A2Z Prep free with Google to save your progress and see your performance on any device.', body, crumbs=[('/', 'Home'), ('/login/', 'Sign in')]).replace('<link rel="canonical"', '<meta name="robots" content="noindex"><link rel="canonical"', 1))
    PAGES.remove('/login/')


# ---------------------------------------------------------------- APP, OFFLINE USE, PRIVACY POLICY, ACCOUNT DELETION
POLICY_DATE = '16 December 2026'


# The Google Play app opens /?source=play. Pages opened there get the class a2z-play (kept for the visit, and on later
# visits when the app is opened full screen), which hides Class 1 to 5: the Play listing is for ages 13 and over.
# The website, and the app installed from the browser, keep Class 1 to 5.
PLAY_JS = ("<script>/*a2z-play*/(function(){try{var d=document.documentElement,q=/[?&]source=play/.test(location.search),s=sessionStorage,l=localStorage;"
           "if(q){s.setItem('a2zdev-play','1');l.setItem('a2zdev-play','1')}"
           "if(q||s.getItem('a2zdev-play')==='1'||document.referrer.indexOf('android-app://in.a2zprep.app')===0||"
           "(l.getItem('a2zdev-play')==='1'&&matchMedia('(display-mode: standalone)').matches)){d.classList.add('a2z-play');s.setItem('a2zdev-play','1');"
           "if(/^\\/kids(\\/|$)/.test(location.pathname))location.replace('/')}}catch(e){}})()</script>")
def mark_play_app():
    n = 0
    for dp, dns, fns in os.walk(ROOT):
        rel = os.path.relpath(dp, ROOT)
        if rel.split(os.sep)[0] in ('.git', 'tools', 'admin', 'social', '.github'):
            dns[:] = []; continue
        for fn in fns:
            if not fn.endswith('.html'): continue
            fp = os.path.join(dp, fn)
            t = open(fp, encoding='utf-8').read()
            if '/*a2z-play*/' in t: continue
            m = re.search(r'<meta charset="?utf-8"?\s*/?>', t, re.I)
            if not m: continue
            t = t[:m.end()] + '\n' + PLAY_JS + t[m.end():]
            open(fp, 'w', encoding='utf-8').write(t); n += 1
    print(f'Play app marker added to {n} pages')

def build_app_pages():
    # /privacy-policy/
    body = f'''<section><div class="wrap stack" style="max-width:820px">
<div><h1>Privacy Policy</h1><p class="lead">How A2Z Prep (www.a2zprep.in) handles your information.</p><p class="updated">Effective {POLICY_DATE}</p></div>
<div class="panel"><h2>In short</h2><ul class="clean" style="margin-top:8px">
<li>You can use everything on A2Z Prep without an account and without giving us any personal information.</li>
<li>If you choose to sign in with Google, we keep your name, email address and saved progress so you can continue on any device.</li>
<li>We use Google Analytics to count visits and see which pages help students. We show no ads.</li>
<li>We do not sell your information, and we do not give your account or progress to advertisers. Google shows ads on the site using its own cookies (see <a href="#ads">Advertising</a>).</li>
<li>You can delete your account and its data at any time on the <a href="/delete-account/">delete account page</a>.</li></ul></div>
<div class="panel"><h2>Information kept on your device</h2><p style="margin-top:8px">Your mock test scores and history, practice levels, study plan, daily quiz streak, recently opened pages and the state you pick are saved in your browser on your own device. This stays on your device unless you sign in. You can clear it with <b>Reset saved data and refresh</b> at the bottom of any page, or by clearing the app's storage in your phone's settings.</p></div>
<div class="panel"><h2>If you sign in with Google</h2><p style="margin-top:8px">Sign-in is optional. When you sign in, Google shares your name, email address and profile picture with us, and our sign-in provider gives you an account ID. We store:</p><ul class="clean" style="margin-top:8px">
<li><b>Your account:</b> name, email address, profile picture link and when you signed up and last signed in.</li>
<li><b>Your saved progress:</b> the same progress described above, so it is the same on all your devices.</li>
<li><b>An activity log:</b> which A2Z Prep pages you open and which mock tests and daily quizzes you finish, with the time and score. We use it to understand how A2Z Prep is used and to improve it.</li></ul>
<p style="margin-top:8px">Apart from you, only the site owner's account can see your account details, saved progress and activity log, to support students and improve A2Z Prep. We never use this information for advertising and never sell it.</p></div>
<div class="panel"><h2>Analytics</h2><p style="margin-top:8px">We use Google Analytics, loaded through Google Tag Manager, to count visits and see which pages are used. It collects the pages you view, how long you stay, your device type, browser, screen size, language and approximate location (city level, from your IP address), using cookies or similar identifiers. Google processes this under the <a href="https://policies.google.com/privacy" target="_blank" rel="noopener">Google Privacy Policy</a>. You can block it with your browser's privacy settings or the <a href="https://tools.google.com/dlpage/gaoptout" target="_blank" rel="noopener">Google Analytics opt-out add-on</a>.</p></div>
<div class="panel" id="ads"><h2>Advertising</h2><p style="margin-top:8px">A2Z Prep is free because it shows ads from Google AdSense. Google and its partners use cookies to show ads based on your visits to this and other websites. You can turn off personalised ads in <a href="https://adssettings.google.com/" target="_blank" rel="noopener">Google Ads Settings</a>, or turn off many third-party ad cookies at <a href="https://www.aboutads.info/" target="_blank" rel="noopener">aboutads.info</a>. See <a href="https://policies.google.com/technologies/ads" target="_blank" rel="noopener">how Google uses information from sites that show its ads</a>. Ads are chosen by Google: A2Z Prep does not see who sees or clicks them, and does not share your account or progress with advertisers.</p></div>
<div class="panel"><h2>Your location</h2><p style="margin-top:8px">The "Use my location" button on exam lists works only inside your browser: your position is matched to a state on your device and is never sent to us. See <a href="/about/#location">how it works</a>.</p></div>
<div class="panel"><h2>Services we use</h2><ul class="clean" style="margin-top:8px">
<li><b>GitHub Pages</b> hosts the website and receives your IP address and browser details when you load a page, as every web host does.</li>
<li><b>Supabase</b> runs sign-in and stores accounts, saved progress and the activity log.</li>
<li><b>Google</b> provides Google sign-in, Google Analytics and the ads (Google AdSense).</li>
<li><b>jsDelivr</b> and <b>cdnjs</b> deliver two code libraries (for sign-in and for the PDF tools) and receive your IP address when they load.</li>
<li><b>Instagram</b>: when you use the request page or share a page, you choose to open Instagram, WhatsApp or another app, and that app's own privacy policy applies.</li></ul></div>
<div class="panel"><h2>How long we keep information</h2><p style="margin-top:8px">Your account, saved progress and activity log are kept until you delete your account. When you delete it, they are removed from our database straight away. Google Analytics keeps visit data for the period set in our Analytics account, after which Google deletes it.</p></div>
<div class="panel"><h2>Children</h2><p style="margin-top:8px">A2Z Prep has learning pages for school students. Younger children should use A2Z Prep with a parent or teacher. Children under 13 should not sign in, and we do not knowingly collect personal information from children under 13. If you believe a child under 13 has signed in, use the <a href="/delete-account/">delete account page</a> or contact us and we will delete the account.</p></div>
<div class="panel"><h2>Security</h2><p style="margin-top:8px">All pages and data are sent over an encrypted (HTTPS) connection. Account data is protected by access rules in our database: each student can reach only their own progress, and only the site owner's account can see the list of accounts and the activity log.</p></div>
<div class="panel"><h2>Your choices and rights</h2><ul class="clean" style="margin-top:8px">
<li>Use A2Z Prep without signing in.</li>
<li>Sign out at any time on the <a href="/login/">sign-in page</a>.</li>
<li>Delete your account and all its data on the <a href="/delete-account/">delete account page</a>.</li>
<li>Ask us for a copy of your data or a correction by contacting us.</li></ul></div>
<div class="panel"><h2>Changes to this policy</h2><p style="margin-top:8px">If we change how we handle information, we will update this page and its effective date.</p></div>
<div class="panel"><h2>Contact</h2><p style="margin-top:8px">Message us on Instagram at <a href="{IG_URL}" target="_blank" rel="noopener">@a2zprep.in</a>, or use the <a href="/request/">request page</a>.</p></div>
</div></section>'''
    open(os.path.join(ROOT, 'ads.txt'), 'w').write('google.com, pub-5738682782440843, DIRECT, f08c47fec0942fa0\n')
    P = lambda h, t: f'<div class="panel"><h2>{h}</h2><p style="margin-top:8px">{t}</p></div>'
    terms = ('<section><div class="wrap stack" style="max-width:820px"><div><h1>Terms of use and disclaimer</h1><p class="lead">By using A2Z Prep (www.a2zprep.in) you agree to these terms. Please read them along with our <a href="/privacy-policy/">privacy policy</a>.</p></div>'
      + P('Free to use', 'A2Z Prep is free. You may read, practise and share links to our pages for your own study, teaching or with friends. Please do not copy our pages, questions or notes in bulk, republish them on another website or app, or sell them, without our written permission.')
      + P('Not an official source', 'A2Z Prep is an independent website. We are not linked to SSC, RRB, IBPS, SBI, UPSC, NTA, CBSE, any Public Service Commission, board or government body. Exam guides, dates, age limits, vacancies, syllabus and pay are summarised from official notifications, which can change at any time. Always check the official notification and website before you apply or make a decision. Official bodies decide all results, cut-offs and answer keys.')
      + P('Accuracy', 'We check our content against official and reputable sources and correct mistakes as soon as we find them, but we cannot promise that every page is complete, current or free of errors. You use the information at your own risk, and A2Z Prep is not responsible for any loss arising from it. If you find a mistake, use the "Report an issue" link under any question or <a href="/contact/">contact us</a>.')
      + P('Practice questions and model papers', 'Practice questions, mock tests and model papers on A2Z Prep are original, written by us to match the official syllabus and pattern. They are not previous-year questions, not official papers, and not predictions of what will be asked. Previous-year papers are linked from the official websites that publish them. Scores on our mock tests are for practice only and do not predict your result.')
      + P('Your account', 'Signing in is optional. Keep your Google account secure, and do not use A2Z Prep to post or share anything unlawful or harmful. You can delete your account at any time on the <a href="/delete-account/">delete account page</a>.')
      + P('Advertising and links', 'A2Z Prep shows ads from Google AdSense to stay free. Ads are chosen by Google, and showing an ad does not mean we recommend the product or service. Links to other websites are given for your convenience; we are not responsible for their content.')
      + P('Changes', 'We may update these terms when the site changes. The current version is always on this page.')
      + P('Contact', f'Questions about these terms? See our <a href="/contact/">contact page</a>.')
      + '</div></section>')
    write('/terms/', page('/terms/', 'Terms of Use and Disclaimer | A2Z Prep', 'Terms of use for A2Z Prep and an important disclaimer: we are an independent free website, not an official exam body. Always confirm details on the official website.',
                          terms, crumbs=[('/', 'Home'), ('/terms/', 'Terms and disclaimer')]))
    contact = ('<section><div class="wrap stack" style="max-width:820px"><div><h1>Contact A2Z Prep</h1><p class="lead">We read every message. The quickest way to reach us is a direct message on Instagram.</p></div>'
      + f'<div class="panel"><h2>Instagram</h2><p style="margin-top:8px">Message us at <a href="{IG_URL}" target="_blank" rel="noopener"><b>@a2zprep.in</b></a>. We usually reply within two working days.</p><div class="btns" style="margin-top:10px"><a class="btn" href="https://ig.me/m/a2zprep.in" target="_blank" rel="noopener">Send us a message</a></div></div>'
      + P('What you can contact us about', '• A wrong answer, an outdated date or a broken link (or tap "Report an issue" under any question)<br>• A request for an exam, study material or more practice questions (use the <a href="/request/">request page</a>)<br>• Your account or your data (see the <a href="/privacy-policy/">privacy policy</a>)<br>• Suggestions to make A2Z Prep better')
      + P('Who runs A2Z Prep', 'A2Z Prep is co-founded by Dr Kavya M J and Shankar M S. Read more on our <a href="/about/">about page</a>.')
      + P('Please note', 'We are not an exam body, so we cannot change applications, admit cards, results or answer keys. For those, contact the official exam body through its website.')
      + '</div></section>')
    write('/contact/', page('/contact/', 'Contact Us | A2Z Prep', 'How to contact A2Z Prep: message us on Instagram to report a mistake, request an exam or study material, or ask about your account.',
                            contact, crumbs=[('/', 'Home'), ('/contact/', 'Contact')]))
    write('/privacy-policy/', page('/privacy-policy/', 'Privacy Policy | A2Z Prep',
                                   'How A2Z Prep handles your information: what stays on your device, what we keep if you sign in with Google, analytics, and how to delete your account.',
                                   body, crumbs=[('/', 'Home'), ('/privacy-policy/', 'Privacy policy')]))

    # /delete-account/: a web page where users can delete their account and data
    body = f'''<section><div class="wrap stack" style="max-width:720px">
<div><h1>Delete Your A2Z Prep Account</h1><p class="lead">You can delete your A2Z Prep account and all the data linked to it at any time.</p></div>
<div class="panel" id="delacct"><h2>Delete my account</h2>
<div id="da-out"><p style="margin-top:8px">Sign in with the Google account you used for A2Z Prep, then come back to this page.</p><p style="margin-top:10px"><a class="btn" href="/login/#next=/delete-account/">Sign in to delete</a></p></div>
<div id="da-in" hidden><p style="margin-top:8px">Signed in as <b id="da-email"></b>.</p>
<p style="margin-top:8px">Deleting your account removes, straight away and for good:</p><ul class="clean" style="margin-top:6px"><li>your account (name, email address and profile picture link)</li><li>your saved progress in your account (mock scores and history, practice levels, study plan, quiz streak)</li><li>the activity log of pages you opened and tests you finished</li></ul>
<p style="margin-top:8px">This cannot be undone. You can keep using A2Z Prep without an account.</p>
<label style="display:block;margin-top:10px"><input type="checkbox" id="da-ok"> I understand that my account and its data will be deleted</label>
<div class="btns" style="margin-top:10px"><button class="btn" type="button" id="da-go" disabled>Delete my account</button></div></div>
<p id="da-msg" class="small" role="status" style="margin-top:8px"></p></div>
<div class="panel"><h2>Can't sign in?</h2><p style="margin-top:8px">Send us a message on Instagram at <a href="{IG_URL}" target="_blank" rel="noopener">@a2zprep.in</a> with the email address you used to sign in, and ask us to delete your account. We delete the account and its data within 7 days and reply to confirm.</p></div>
<div class="panel"><h2>What is not deleted</h2><p style="margin-top:8px">Progress saved in the browser on your own device stays there until you clear it with <b>Reset saved data and refresh</b> at the bottom of any page. Google Analytics visit data is not linked to your account and is deleted by Google on its own schedule. See our <a href="/privacy-policy/">privacy policy</a>.</p></div>
</div></section>'''
    write('/delete-account/', page('/delete-account/', 'Delete Your Account | A2Z Prep',
                                   'Delete your A2Z Prep account and all its data: your Google name and email, saved progress and activity log.',
                                   body, crumbs=[('/', 'Home'), ('/delete-account/', 'Delete account')]))


def build_admin():
    # Private admin page for the site owner. The page itself holds no data: the Supabase functions in
    # tools/admin-setup.sql return users and activity only to an account listed in public.admins.
    if not AUTH:
        return
    body = '''<style>
.adm-tiles{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:10px;margin-bottom:14px}
.adm-tile{background:var(--surface);border:1px solid var(--line);border-radius:12px;padding:12px 14px}
.adm-tile b{display:block;font-size:1.5rem}.adm-tile span{font-size:.85rem;color:var(--muted,#666)}
.adm-tabs{display:flex;gap:6px;align-items:center;flex-wrap:wrap;margin-bottom:10px}.adm-sp{flex:1}
.adm-bar{display:flex;gap:8px;align-items:center;flex-wrap:wrap;margin-bottom:8px}
.adm-bar input,.adm-bar select{font:inherit;padding:7px 10px;border:1px solid var(--line);border-radius:8px;background:var(--surface);color:var(--ink)}
.adm-bar input{flex:1;min-width:200px}
.adm-t tbody tr[data-u]{cursor:pointer}.adm-t tbody tr[data-u]:hover,.adm-t tr.on{background:var(--marigold-soft)}
.adm-det>td{background:var(--surface)}.adm-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(280px,1fr));gap:16px}
.adm-t td,.adm-t th{padding:7px 10px;vertical-align:top}
</style>
<section><div class="wrap"><h1>Users</h1><p class="lead" style="font-size:1rem">Who has signed up to A2Z Prep, how to reach them and what they use. Only the site owner's account can load this data.</p>
<div id="admin"><div class="panel"><p>Loading…</p></div></div>
<script src="/assets/admin.js" defer></script></div></section>'''
    html = page('/admin/', 'Admin | A2Z Prep', 'A2Z Prep admin page.', body, crumbs=[('/', 'Home'), ('/admin/', 'Admin')])
    html = html.replace('<link rel="canonical"', '<meta name="robots" content="noindex,nofollow"><link rel="canonical"', 1)
    write('/admin/', html)
    PAGES.remove('/admin/')
    SEARCH_IDX.pop('/admin/', None)


# ---------------------------------------------------------------- FREE TOOLS
TOOLS_LIST = [
    ('/tools/photo-signature-resizer/', 'Photo and Signature Resizer', 'Resize and compress your photo, signature, thumb impression or declaration to the exact pixels and KB that SSC, IBPS, SBI, UPSC and NTA forms ask for.', 'photo'),
    ('/eligibility-checker/', 'Career and Exam Finder', 'Enter your studies, age, category, state and interests to see every government job and entrance exam you can apply for, checked against official notices.', 'age'),
    ('/tools/cgpa-to-percentage/', 'CGPA to Percentage Converter', 'Convert CGPA to percentage with your university\'s formula (CBSE, DU, AICTE, VTU, Anna, Mumbai and more), and work out CGPA from semester SGPAs.', 'cgpa'),
    ('/tools/negative-marking-calculator/', 'Negative Marking Score Calculator', 'Work out your score from the answer key with the exact marking scheme of SSC, RRB, IBPS, SBI, UPSC, NEET, JEE, CUET, CAT, GATE and more.', 'score'),
    ('/tools/jee-main-percentile-rank/', 'JEE Main Percentile to Rank Calculator', 'Estimate your JEE Main rank from your percentile, or the percentile you need for a target rank.', 'rank'),
    ('/tools/typing-test/', 'Typing Speed Test (SSC Pattern)', 'Free English and Hindi typing test with speed in words per minute, key depressions per hour and accuracy, checked against SSC standards.', 'typing'),
    ('/tools/image-to-pdf/', 'Image to PDF Converter', 'Turn photos of certificates and mark sheets into one PDF for online applications, with a size limit you choose. Your files stay on your phone.', 'pdf'),
    ('/tools/compress-pdf/', 'Compress PDF to 100 KB, 200 KB or Any Size', 'Shrink a scanned PDF below the upload limit of an application form, right in your browser.', 'pdf'),
    ('/tools/document-checker/', 'Application Document Checker', 'Check whether your photo, signature or PDF meets an exam form’s size, pixel and format rules before you upload.', 'check'),
    ('/tools/study-planner/', 'Free Study Planner: Day-by-Day Timetable', 'Pick your exam, exam date and daily hours to get a day-by-day study timetable with the free notes, practice and mock tests in the right order.', 'plan'),
    ('/tools/score-calculator/', 'Exam Score Calculator with Cut-Off Check', 'Enter your correct and wrong answers section-wise to get your score with the real negative marking, and compare it with the last official cut-off.', 'score'),
    ('/tools/in-hand-salary-calculator/', 'Govt Job In-Hand Salary Calculator', 'Gross and in-hand monthly salary for any 7th Pay Commission level (SSC, Railway, Defence and central jobs) with the current DA, HRA by city and transport allowance.', 'salary'),
    ('/tools/percentage-calculator/', 'Marks Percentage Calculator', 'Turn marks into a percentage for one paper or many subjects, and see the marks you need for a target percentage.', 'pct'),
]

# 7th CPC pay matrix: first cell of each level (Rs per month). DA rate checked against Cabinet decision reported 2026 (60% -> 63% from 1 July 2026).
SAL = dict(da=63, da_from='1 July 2026', da_src=['Union Cabinet decision, reported by Deccan Chronicle', 'https://www.deccanchronicle.com/amp/nation/centre-announces-3-da-hike-for-central-govt-employees-pensioners-ahead-of-diwali-1999615'],
           levels=[[1, 18000, 'MTS, Group D, Agniveer-level central posts'], [2, 19900, 'LDC/JSA, Railway NTPC 12th-level clerks, ALP'], [3, 21700, 'SSC GD Constable, Railway technician (some grades)'],
                   [4, 25500, 'DEO, Senior clerk'], [5, 29200, 'NTPC Senior Clerk/Commercial Apprentice, accountant posts'], [6, 35400, 'SSC CGL Assistant, Railway Station Master, Delhi Police SI'],
                   [7, 44900, 'SSC CGL Inspector (Income Tax, CBIC), Assistant Section Officer'], [8, 47600, 'Assistant Audit Officer, Assistant Section Officer (CSS)'],
                   [9, 53100, 'Assistant Accounts Officer, DSP-level posts'], [10, 56100, 'Group A entry: UPSC CSE (IAS/IPS/IRS), ESE, CAPF AC'], [11, 67700, 'Senior time scale (Group A, after 4 years)'],
                   [12, 78800, 'Junior administrative grade'], [13, 123100, 'Selection grade / Director'], [14, 144200, 'Joint Secretary level']],
           tpta=['Hyderabad', 'Patna', 'Delhi', 'Ahmedabad', 'Surat', 'Bengaluru', 'Kochi', 'Kozhikode', 'Indore', 'Greater Mumbai', 'Nagpur', 'Pune', 'Jaipur', 'Chennai', 'Coimbatore', 'Ghaziabad', 'Kanpur', 'Lucknow', 'Kolkata'])

RS_PRESETS = [
    dict(n='IBPS / SBI: Photograph (200 × 230 px, 20–50 KB)', w=200, h=230, min=20, max=50, note='IBPS and SBI also capture a live photo during the application; this upload is the passport-size photo.'),
    dict(n='IBPS / SBI: Signature (140 × 60 px, 10–20 KB)', w=140, h=60, min=10, max=20, note='Sign in black ink on white paper; signatures in capital letters are not accepted.'),
    dict(n='IBPS / SBI: Left thumb impression (240 × 240 px, 20–50 KB)', w=240, h=240, min=20, max=50, note='Use blue or black ink on white paper.'),
    dict(n='IBPS / SBI: Handwritten declaration (800 × 400 px, 50–100 KB)', w=800, h=400, min=50, max=100, note='Write the declaration text in English in your own handwriting, not in capital letters.'),
    dict(n='SSC: Signature (about 6 × 2 cm, 10–20 KB)', w=300, h=100, min=10, max=20, note='SSC captures the photograph live through its application, so only the signature is uploaded.'),
    dict(n='UPSC: Photograph (20–300 KB, 350–1000 px)', w=550, h=550, min=20, max=300, note='UPSC needs a recent photo with your name and the date of the photo printed below it.'),
    dict(n='UPSC: Signature (20–300 KB, 350–1000 px)', w=700, h=350, min=20, max=300, note=''),
    dict(n='NTA (JEE, NEET, CUET): Photograph (10–200 KB)', w=350, h=450, min=10, max=200, note='NTA forms state the exact size and whether a postcard-size photo is also needed; check the information bulletin.'),
    dict(n='NTA (JEE, NEET, CUET): Signature (4–30 KB)', w=350, h=120, min=4, max=30, note=''),
    dict(n='Custom size', w=300, h=300, min=10, max=100, note='Enter the width, height and KB range given in your notification.'),
]

CGPA_UNIS = [
    dict(n='CBSE (Class 10, Class 12 CGPA)', m=9.5, s=0, f='CGPA × 9.5'),
    dict(n='Delhi University', m=9.5, s=0, f='CGPA × 9.5'),
    dict(n='UGC general formula (10-point scale)', m=9.5, s=0, f='CGPA × 9.5'),
    dict(n='AICTE (engineering, technical courses)', m=10, s=0.75, f='(CGPA − 0.75) × 10'),
    dict(n='VTU, Belagavi', m=10, s=0.75, f='(CGPA − 0.75) × 10'),
    dict(n='Anna University', m=10, s=0, f='CGPA × 10'),
    dict(n='AKTU (Dr A. P. J. Abdul Kalam Technical University)', m=10, s=0, f='CGPA × 10'),
    dict(n='GTU (Gujarat Technological University)', m=10, s=0.5, f='(CGPA − 0.5) × 10'),
    dict(n='JNTU Hyderabad', m=10, s=0.5, f='(CGPA − 0.5) × 10'),
    dict(n='University of Mumbai (10-point CGPI)', m=7.1, s=0, a=11, f='7.1 × CGPI + 11'),
    dict(n='Plain × 10 (when no formula is given)', m=10, s=0, f='CGPA × 10'),
    dict(n='Custom formula', c=True, m=10, s=0, f='(CGPA − subtract) × multiply'),
]

SC_EXAMS = [
    dict(n='SSC CGL / CHSL Tier 1 (+2, −0.5)', r=[['All sections', 100, 2, 0.5]], note='25 questions in each of four sections.'),
    dict(n='SSC GD Constable (+2, −0.25)', r=[['All sections', 80, 2, 0.25]]),
    dict(n='RRB NTPC / Group D CBT (+1, −1/3)', r=[['All sections', 100, 1, 0.3333]], note='RRB normalises marks across shifts; this is your raw score.'),
    dict(n='IBPS PO Prelims (2025 pattern)', r=[['Reasoning (40 marks)', 35, 1.1429, 0.2857], ['Quantitative Aptitude (30 marks)', 35, 0.8571, 0.2143], ['English (30 marks)', 30, 1, 0.25]], note='One-quarter of the marks of a question is deducted for each wrong answer.'),
    dict(n='IBPS Clerk / SBI Clerk / SBI PO Prelims (+1, −0.25)', r=[['English', 30, 1, 0.25], ['Numerical / Quantitative Ability', 35, 1, 0.25], ['Reasoning', 35, 1, 0.25]]),
    dict(n='UPSC Prelims GS Paper I (+2, −0.66)', r=[['GS Paper I', 100, 2, 0.6667]]),
    dict(n='MPPSC State Service Prelims (+3, −1)', r=[['Paper 1: General Studies', 100, 3, 1], ['Paper 2: General Aptitude Test', 100, 3, 1]], note='You need at least 40% in each paper (30% for SC, ST, OBC, EWS and PwD). Paper 2 is qualifying: only Paper 1 marks count for the mains list.'),
    dict(n='UPSC Prelims CSAT Paper II (+2.5, −0.83)', r=[['CSAT', 80, 2.5, 0.8333]], note='CSAT is qualifying: you need 66.67 marks (33%).'),
    dict(n='NEET UG (+4, −1)', r=[['Physics', 45, 4, 1], ['Chemistry', 45, 4, 1], ['Biology', 90, 4, 1]]),
    dict(n='JEE Main Paper 1 (+4, −1)', r=[['Physics', 25, 4, 1], ['Chemistry', 25, 4, 1], ['Mathematics', 25, 4, 1]]),
    dict(n='CUET UG, per test (+5, −1)', r=[['Test', 50, 5, 1]], note='Change the number of questions to match your test.'),
    dict(n='CAT (MCQ −1, TITA no negative)', r=[['MCQ', 50, 3, 1], ['TITA (type in the answer)', 18, 3, 0]], note='Question counts vary each year; edit them.'),
    dict(n='GATE (1-mark −1/3, 2-mark −2/3)', r=[['1-mark MCQ', 15, 1, 0.3333], ['2-mark MCQ', 20, 2, 0.6667], ['1-mark MSQ / NAT', 15, 1, 0], ['2-mark MSQ / NAT', 15, 2, 0]], note='Edit the counts to match your paper.'),
    dict(n='NDA (Maths +2.5/−0.83, GAT +4/−1.33)', r=[['Paper I: Mathematics', 120, 2.5, 0.8333], ['Paper II: GAT', 150, 4, 1.3333]]),
    dict(n='Army Agniveer GD (+2, −0.5)', r=[['All sections', 50, 2, 0.5]]),
    dict(n='CTET (no negative marking)', r=[['Paper', 150, 1, 0]]),
    dict(n='UGC NET (no negative marking)', r=[['Paper I', 50, 2, 0], ['Paper II', 100, 2, 0]]),
    dict(n='Custom', r=[['Section 1', 100, 1, 0.25]], note='Enter your own marking scheme.'),
]

TY_PASSAGES = {
    'en': [
        dict(t='Digital payments in villages', p='Over the last ten years, digital payments have changed the way small shops and farmers handle money. A vegetable seller who once kept only cash can now accept payments through a mobile phone in a few seconds. This has made it easier for people to save small amounts, keep a record of their income and apply for loans from banks. However, many people in rural areas still need help to use these services safely. They must learn to protect their personal identification numbers, avoid sharing one-time passwords and report suspicious calls at once. Banks, post offices and local volunteers can play an important role by holding simple training sessions. When more citizens use digital payments with confidence, the whole economy becomes more transparent and efficient, and government benefits reach the right people without delay.'),
        dict(t='Water conservation', p='Water is one of the most precious resources on our planet, yet it is often used carelessly. In many cities, the level of groundwater has fallen sharply because more water is pumped out than is returned to the soil. Rainwater harvesting is a simple and effective way to reverse this trend. Water that falls on rooftops can be collected, filtered and stored in tanks or directed into recharge pits. Farmers can save water by using drip irrigation, which delivers small amounts of water directly to the roots of plants. At home, every family can fix leaking taps, reuse water from washing vegetables for plants and avoid keeping the tap running while brushing. If each person saves a few litres every day, the combined effect over a year is enormous. Protecting water today is the best gift we can give to the next generation.'),
        dict(t='Discipline and success', p='Success in a competitive examination rarely comes from talent alone. It is the result of steady effort, careful planning and the discipline to follow a timetable even on days when motivation is low. A good study plan divides the syllabus into small parts and sets a realistic target for each week. Regular revision is essential, because what is learned once is easily forgotten. Practice tests help a candidate understand the pattern of questions and improve speed and accuracy. Equally important are proper sleep, healthy food and some physical exercise, which keep the mind fresh and alert. Candidates should also learn from their mistakes instead of feeling discouraged by them. Every wrong answer in a practice test is an opportunity to correct a weak area before the real examination.'),
    ],
    'hi': [
        dict(t='स्वच्छता का महत्व', p='स्वच्छता केवल एक आदत नहीं, बल्कि स्वस्थ जीवन की नींव है। जब हमारे घर, गली और गाँव साफ रहते हैं, तब बीमारियाँ कम फैलती हैं और लोग अधिक समय तक स्वस्थ रहते हैं। कचरे को सही स्थान पर डालना, गीले और सूखे कचरे को अलग रखना और खुले में शौच न करना ऐसे छोटे कदम हैं जिनसे बड़ा बदलाव आता है। विद्यालयों में बच्चों को स्वच्छता के बारे में सिखाना बहुत ज़रूरी है, क्योंकि वे ही आगे चलकर समाज को दिशा देंगे। सरकार और नागरिक दोनों के मिलकर काम करने से ही हमारा देश स्वच्छ और सुंदर बन सकता है।'),
        dict(t='पेड़ों का महत्व', p='पेड़ हमारे जीवन के सच्चे साथी हैं। वे हमें शुद्ध हवा, छाया, फल और लकड़ी देते हैं तथा वर्षा लाने में भी मदद करते हैं। पेड़ों की जड़ें मिट्टी को बाँधकर रखती हैं, जिससे बाढ़ के समय मिट्टी का कटाव कम होता है। शहरों में बढ़ते प्रदूषण को कम करने के लिए अधिक से अधिक पेड़ लगाना आवश्यक है। हर व्यक्ति को अपने जन्मदिन या किसी विशेष अवसर पर कम से कम एक पौधा लगाना चाहिए और उसकी देखभाल करनी चाहिए। यदि हम आज पेड़ों की रक्षा करेंगे, तो आने वाली पीढ़ियाँ भी हरी-भरी धरती का आनंद ले सकेंगी।'),
    ],
}


def _tool_page(path, title, h1, lead, body, faqs, seo_title, desc):
    faq_html, faq_ld = faq_block(faqs)
    others = ''.join(f'<a class="chip" href="{u}">{e(n)}</a>' for u, n, _, _ in TOOLS_LIST if u != path)
    ld = {'@context': 'https://schema.org', '@type': 'WebApplication', 'name': h1, 'url': SITE + path, 'applicationCategory': 'EducationalApplication',
          'operatingSystem': 'Any (runs in the browser)', 'offers': {'@type': 'Offer', 'price': '0', 'priceCurrency': 'INR'}}
    html_ = (f'<section><div class="wrap stack" style="max-width:900px"><div><p class="eyebrow">Free tool</p><h1>{e(h1)}</h1><p class="lead">{lead}</p>'
             f'<p class="small muted">Runs entirely in your browser: nothing you enter or upload is sent to any server.</p></div>{body}{faq_html}'
             f'<div class="panel"><h2>More free tools</h2><div class="chips" style="margin-top:8px">{others}</div></div></div></section>'
             '<script src="/assets/tools.js" defer></script>')
    write(path, page(path, seo_title, desc, html_, crumbs=[('/', 'Home'), ('/tools/', 'Tools'), (path, title)], jsonld=[faq_ld, ld], nav='/tools/'))


def build_planner():
    """Study planner: per-exam syllabus -> lesson list (from the study-material coverage tables) for /assets/planner.js."""
    nxt = {}
    for u in sorted(UPC, key=lambda u: u['d']):
        en = u.get('end') or u['d']
        if up_kind(u['event']) == 'exam' and en > TODAY_ISO:
            nxt.setdefault(u['code'], [u['d'] if u['d'] > TODAY_ISO else en, u['event'], u['st'], u['when']])
    assert set(PLAN) == {x for _, _, xs, _ in WEBBOOKS for x in xs}, set(x for _, _, xs, _ in WEBBOOKS for x in xs) ^ set(PLAN)
    ex = []
    for k in sorted(PLAN, key=lambda k: (SHORT.get(k) or ENT.get(k, {}).get('short', k)).lower()):
        name = SHORT.get(k) or ENT[k]['short']
        subj = [{'n': n, 'items': it} for n, it in PLAN[k]['subj'].items()]
        ex.append({'c': k, 'n': name, 'book': f"/study-material/{PLAN[k]['book']}/", 'prac': prac_url(k) if qcount(k) else None,
                   'mock': MOCK_OF.get(k), 'next': nxt.get(k), 'subj': subj})
    open(os.path.join(ROOT, 'assets', 'planner.json'), 'w', encoding='utf-8').write(json.dumps({'today': TODAY_ISO, 'exams': ex}, ensure_ascii=False, separators=(',', ':')))
    opts = ''.join(f'<option value="{x["c"]}">{e(x["n"])}</option>' for x in ex)
    body = f"""<div class="panel tool" id="planner">
<div class="tgrid"><label class="f">Your exam<select id="pl-ex"><option value="">Choose your exam</option>{opts}</select></label>
<label class="f">Exam date<input id="pl-date" type="date"></label>
<label class="f">Study hours a day<select id="pl-hrs"><option value="1">1 hour</option><option value="2">2 hours</option><option value="3" selected>3 hours</option><option value="4">4 hours</option><option value="5">5 hours</option><option value="6">6 hours</option><option value="8">8 hours</option></select></label>
<label class="f">Days off each week<select id="pl-off"><option value="">None</option><option value="0">Sunday</option></select></label></div>
<p class="small muted" id="pl-hint" style="margin-top:6px"></p>
<div class="btns" style="margin-top:10px"><button class="btn" type="button" id="pl-go">Make my study plan</button><button class="resetbtn" type="button" id="pl-reset">Reset plan</button></div>
</div>
<div id="pl-out" aria-live="polite"></div>
<div class="panel"><h2>How the plan is made</h2><ul class="clean" style="margin-top:8px">
<li>Every point of the exam's official syllabus is mapped to our free study notes. The planner spreads those lessons over the days you have, mixing subjects so no day is only one subject.</li>
<li>Each lesson is about 45 minutes: 30 minutes reading and 15 minutes of practice questions on the same topic.</li>
<li>Topics the syllabus gives more questions to come first. Topics you got wrong in an A2Z Prep mock test on this device move to the front.</li>
<li>From about one-third of the way through, there is a full mock test every week. The last part of the plan is for revision and mock tests only.</li>
<li>If the days are too few for every lesson, the plan says so and keeps the highest-weight topics. Tick off each day; your progress is saved in this browser.</li></ul></div>"""
    faqs = [('Is this study planner free?', 'Yes. It is free, needs no sign-up and runs in your browser. Your plan and ticks are saved only on this device.'),
            ('How many hours should I study for a government exam?', 'Most candidates who work or attend college manage 2 to 4 focused hours a day. Consistency matters more than long days: the planner fits the syllabus to the hours you choose and tells you if they are too few.'),
            ('Where do the lessons come from?', 'From A2Z Prep\'s free study material, which maps every point of each exam\'s official syllabus to a short lesson. Practice questions and full mock tests are linked on the right days.'),
            ('Can I change the plan later?', 'Yes. Change the exam date or the hours and make the plan again. Ticks for lessons you have already done are kept.')]
    _tool_page('/tools/study-planner/', 'Study planner', 'Free Study Planner: Day-by-Day Timetable for Your Exam',
               'Choose your exam, the exam date and how many hours you can study each day. You get a day-by-day timetable of free lessons, practice and mock tests that covers the official syllabus before exam day.',
               body, faqs, 'Free Study Planner and Timetable for SSC, Railway, Bank and Entrance Exams | A2Z Prep',
               f'Free day-by-day study timetable for {len(ex)} exams including SSC CGL, CHSL, RRB NTPC, IBPS and NEET: pick your exam date and daily hours, get lessons, practice and mocks in order.')
    PAGES_HTML = os.path.join(ROOT, 'tools', 'study-planner', 'index.html')
    h = open(PAGES_HTML, encoding='utf-8').read().replace('<script src="/assets/tools.js" defer></script>', '<script src="/assets/planner.js" defer></script>')
    open(PAGES_HTML, 'w', encoding='utf-8').write(h)


def build_tools():
    js = lambda o: json.dumps(o, ensure_ascii=False).replace('</', '<\\/')
    # 1 resizer
    body = f'''<div class="panel tool" data-tool="resizer">
<div class="tgrid"><label class="f">Image file<input id="rs-file" type="file" accept="image/*"></label>
<label class="f">Preset<select id="rs-preset"></select></label>
<label class="f">Width (px)<input id="rs-w" type="number" min="20" max="3000"></label>
<label class="f">Height (px)<input id="rs-h" type="number" min="20" max="3000"></label>
<label class="f">Minimum size (KB)<input id="rs-min" type="number" min="0" step="1"></label>
<label class="f">Maximum size (KB)<input id="rs-max" type="number" min="1" step="1"></label>
<label class="f">How to fit<select id="rs-fit"><option value="crop">Crop to fill (centre)</option><option value="fit">Fit inside, white border</option></select></label></div>
<p class="small muted" id="rs-note"></p><div id="rs-out" aria-live="polite"></div>
<script type="application/json" id="rs-presets">{js(RS_PRESETS)}</script></div>
<div class="panel"><h2>Before you upload</h2><ul class="clean" style="margin-top:8px"><li>Use a recent passport-style photo with a light background, face centred and both ears visible; no caps or dark glasses.</li><li>Sign in black ink on plain white paper, then photograph or scan it in good light; crop the paper edges.</li><li>Sizes change between notifications. The presets follow recent notices; always check the size printed in your exam's notification and use Custom size if it differs.</li></ul></div>'''
    _tool_page('/tools/photo-signature-resizer/', 'Photo and signature resizer', 'Photo and Signature Resizer for Exam Forms',
               'Resize and compress your photo, signature, thumb impression or handwritten declaration to the exact pixels and file size (KB) that SSC, IBPS, SBI, UPSC and NTA application forms ask for. Download the JPG in one click.', body,
               [('Why is my photo rejected in the application form?', 'Most rejections are for the wrong file size (KB), wrong dimensions, or the wrong format. This tool outputs a JPG at the exact width and height and inside the KB range you set.'),
                ('My signature file is too small. What do I do?', 'Very simple images compress below the minimum size. The tool then adds harmless padding to the file so it reaches the minimum, without changing the picture.'),
                ('Is my photo uploaded anywhere?', 'No. The resizing happens inside your browser; the image never leaves your phone or computer.')],
               'Photo and Signature Resizer for SSC, IBPS, UPSC, NTA (Free) | A2Z Prep',
               'Free photo and signature resizer for exam forms: exact pixels and KB for IBPS, SBI, SSC, UPSC, NTA (JEE, NEET, CUET) uploads. Runs in your browser; download the JPG.')
    # 2 cgpa
    body = f'''<div class="panel tool" data-tool="cgpa"><div class="tgrid">
<label class="f">University or board<select id="cg-uni"></select></label>
<label class="f">Your CGPA (10-point scale)<input id="cg-val" type="number" step="0.01" min="0" max="10" value="7.5" inputmode="decimal"></label></div>
<div class="tgrid" id="cg-custom" hidden><label class="f">Subtract from CGPA<input id="cg-s" type="number" step="0.01" value="0"></label><label class="f">Then multiply by<input id="cg-m" type="number" step="0.01" value="10"></label></div>
<div class="tres" id="cg-res" aria-live="polite"></div>
<script type="application/json" id="cg-data">{js(CGPA_UNIS)}</script></div>
<div class="panel tool"><h2>SGPA to CGPA</h2><p class="small muted" style="margin-top:4px">Enter each semester's SGPA and, if your university weights by credits, the credits for that semester.</p><div id="sg-rows" class="sg-rows"></div>
<p style="margin-top:8px"><button type="button" class="btn ghost" id="sg-add">Add a semester</button></p><p class="tres" id="sg-res" aria-live="polite"></p></div>
<div class="panel"><h2>Which formula should you use on a government form?</h2><ul class="clean" style="margin-top:8px"><li>Use the conversion formula printed on your marksheet or grade card, or in your university's ordinance. That is what the recruiting body will check at document verification.</li><li>SSC, IBPS and most state commissions ask you to enter the percentage as per your university's formula, rounded as the university does it.</li><li>If your university gives no formula, ask the registrar for an equivalence certificate; do not choose a formula just because it gives a higher number.</li></ul></div>'''
    _tool_page('/tools/cgpa-to-percentage/', 'CGPA to percentage', 'CGPA to Percentage Converter',
               'Convert CGPA to percentage using your university\'s official formula — CBSE, Delhi University, AICTE, VTU, Anna, AKTU, GTU, JNTU Hyderabad, Mumbai University — or a custom formula, and work out CGPA from semester SGPAs.', body,
               [('How do I convert CBSE CGPA to percentage?', 'Multiply the CGPA by 9.5. A CGPA of 8.6 equals 81.7%.'),
                ('What is the AICTE formula?', 'AICTE gives percentage = (CGPA − 0.75) × 10 for its institutions; VTU uses the same formula.'),
                ('Can I just multiply by 10?', 'Only if your university says so (Anna University and AKTU do). Use the formula your university prescribes, because the number you enter on a form is checked against your documents.')],
               'CGPA to Percentage Calculator (CBSE, AICTE, VTU, Anna, Mumbai) | A2Z Prep',
               'Free CGPA to percentage converter with official formulas for CBSE, DU, AICTE, VTU, Anna, AKTU, GTU, JNTUH and Mumbai University, plus an SGPA to CGPA calculator.')
    # 3 score
    body = f'''<div class="panel tool" data-tool="score"><label class="f">Exam and marking scheme<select id="sc-exam"></select></label>
<p class="small muted" id="sc-note"></p>
<div class="tw"><table class="sc-t"><thead><tr><th>Section</th><th>Questions</th><th>Marks if correct</th><th>Deducted if wrong</th><th>Correct</th><th>Wrong</th></tr></thead><tbody id="sc-body"></tbody></table></div>
<div class="tres" id="sc-res" aria-live="polite"></div>
<script type="application/json" id="sc-data">{js(SC_EXAMS)}</script></div>
<div class="panel"><h2>How to use it with an answer key</h2><ol class="clean" style="margin-top:8px"><li>Open your response sheet and the provisional answer key.</li><li>Count correct and wrong answers in each section (leave unattempted questions out).</li><li>Enter the counts; your raw score updates instantly. Compare it with previous years' cut-offs on the exam's page.</li></ol></div>'''
    _tool_page('/tools/negative-marking-calculator/', 'Negative marking calculator', 'Negative Marking Score Calculator',
               'Work out your exact score from the answer key with the marking scheme of your exam: SSC, RRB, IBPS, SBI, UPSC, NEET, JEE Main, CUET, CAT, GATE, NDA, Agniveer and more. See how many marks negative marking cost you, and whether guessing is worth it.', body,
               [('How is negative marking calculated?', 'Score = (correct × marks per correct answer) − (wrong × marks deducted per wrong answer). Unattempted questions get zero.'),
                ('Should I guess in an exam with negative marking?', 'With four options and a deduction of one-quarter of the marks or less, a blind guess does not lose marks on average; with one-third, it slightly does. If you can rule out even one option, guessing usually pays. The tool shows the expected value for your exam.'),
                ('Is this my final score?', 'It is your raw score. Exams held in several shifts (SSC, RRB, NTA) normalise scores, so final marks can differ.')],
               'Negative Marking Calculator for SSC, IBPS, UPSC, NEET, JEE | A2Z Prep',
               'Free score calculator with negative marking for SSC CGL, CHSL, GD, RRB NTPC, IBPS, SBI, UPSC Prelims, NEET, JEE Main, CUET, CAT, GATE and NDA. Check your score from the answer key.')
    # 4 jee rank
    body = '''<div class="panel tool" data-tool="jeerank"><div class="tgrid">
<label class="f">Candidates in JEE Main Paper 1<input id="jr-n" type="number" value="1500000" min="1000" step="1000"></label>
<label class="f">Your percentile (NTA score)<input id="jr-p" type="number" value="95" step="0.0000001" min="0" max="100" inputmode="decimal"></label></div>
<p class="tres" id="jr-pres" aria-live="polite"></p>
<div class="tgrid" style="margin-top:12px"><label class="f">Target rank<input id="jr-r" type="number" value="25000" min="1"></label></div>
<p class="tres" id="jr-rres" aria-live="polite"></p>
<p class="small muted">About 15.4 lakh candidates appeared in JEE Main 2026 across all papers; Paper 1 (B.E./B.Tech) is slightly fewer. Change the number to match the year you are estimating.</p></div>
<div class="panel"><h2>How the estimate works</h2><p style="margin-top:6px">NTA's percentile is the percentage of candidates in your session who scored the same as or less than you. So roughly (100 − percentile)% of all candidates are ahead of you:</p>
<p style="margin-top:6px"><b>Rank ≈ (100 − percentile) × total candidates ÷ 100 + 1</b></p>
<p style="margin-top:6px">The real Common Rank List also depends on tie-breaking rules and on combining two sessions (your better percentile counts), so treat this as an estimate. Category ranks are much lower numbers than CRL ranks, because they count only candidates in your category.</p></div>'''
    _tool_page('/tools/jee-main-percentile-rank/', 'JEE Main percentile to rank', 'JEE Main Percentile to Rank Calculator',
               'Estimate your JEE Main Common Rank List (CRL) rank from your NTA percentile, or the percentile you need for a target rank, using the number of candidates.', body,
               [('What rank is 99 percentile in JEE Main?', 'About 1% of candidates are ahead of you: with 15 lakh candidates, roughly 15,000.'),
                ('Is percentile the same as percentage?', 'No. Percentage is your marks out of 300; percentile is your position relative to other candidates in your session.'),
                ('Which percentile do I need for JEE Advanced?', 'The top 2.5 lakh candidates of Paper 1 (across categories) qualify; the general category cut-off percentile has been around 90–94 in recent years.')],
               'JEE Main Percentile to Rank Calculator 2027 | A2Z Prep',
               'Free JEE Main percentile to rank calculator: estimate your CRL rank from your NTA percentile, or the percentile needed for a target rank.')
    # 5 typing
    body = f'''<div class="panel tool" data-tool="typing"><div class="tgrid">
<label class="f">Language<select id="ty-lang"><option value="en">English</option><option value="hi">Hindi (Unicode)</option></select></label>
<label class="f">Passage<select id="ty-pass"></select></label>
<label class="f">Time<select id="ty-dur"><option value="2">2 minutes (quick check)</option><option value="5">5 minutes</option><option value="10" selected>10 minutes (SSC typing test)</option><option value="15">15 minutes (SSC data entry test)</option></select></label>
<div class="f"><span>Time left</span><b id="ty-clock" class="ty-clock">10:00</b></div></div>
<p class="ty-text" id="ty-text"></p>
<label class="f">Type the passage here (the timer starts with your first key)<textarea id="ty-in" rows="7" spellcheck="false" autocomplete="off" autocapitalize="off"></textarea></label>
<p class="btns" style="margin-top:8px"><button type="button" class="btn" id="ty-finish">Finish and see result</button><button type="button" class="btn ghost" id="ty-reset">Restart</button></p>
<div class="tres" id="ty-res" aria-live="polite"></div>
<script type="application/json" id="ty-data">{js(TY_PASSAGES)}</script></div>
<div class="panel"><h2>SSC typing standards</h2><div class="tw" style="margin-top:8px"><table><thead><tr><th>Test</th><th>Standard</th><th>Used in</th></tr></thead><tbody>
<tr><td>Typing test (English)</td><td>35 words per minute (about 10,500 key depressions per hour) in 10 minutes</td><td>CHSL LDC/JSA, some CGL posts</td></tr>
<tr><td>Typing test (Hindi)</td><td>30 words per minute (about 9,000 key depressions per hour) in 10 minutes</td><td>CHSL LDC/JSA</td></tr>
<tr><td>Data Entry Skill Test</td><td>8,000 key depressions per hour (about 2,000 in 15 minutes)</td><td>CHSL DEO, CGL Tier 2 (some posts)</td></tr>
</tbody></table></div><p class="small muted" style="margin-top:8px">SSC also checks the error percentage; candidates with disabilities get extra time as per the notification. Hindi typing here accepts Unicode input from any Hindi keyboard (Inscript or phonetic); the actual test may use a specific layout.</p></div>'''
    _tool_page('/tools/typing-test/', 'Typing speed test', 'Typing Speed Test: SSC Pattern (English and Hindi)',
               'Practise for the SSC typing test and data entry skill test: type a passage for 2, 5, 10 or 15 minutes and get your speed in words per minute, key depressions per hour and accuracy, compared with SSC standards.', body,
               [('What typing speed is needed for SSC CHSL?', 'For LDC/JSA posts, 35 words per minute in English or 30 in Hindi. For DEO posts, 8,000 key depressions per hour in the data entry test.'),
                ('How is words per minute calculated?', 'Five keystrokes count as one word. Gross speed = keystrokes ÷ 5 ÷ minutes; net speed subtracts wrong words per minute.'),
                ('Can I paste text?', 'No. Pasting is blocked so the result reflects your real typing speed.')],
               'Typing Speed Test for SSC CHSL, CGL (English and Hindi) | A2Z Prep',
               'Free typing speed test in English and Hindi with SSC CHSL and CGL standards: words per minute, key depressions per hour and accuracy.')
    # index
    # 8 image to pdf
    body = '''<div class="panel tool" data-tool="img2pdf"><label class="f">Choose images (JPG or PNG; pick several for a multi-page PDF)<input type="file" id="ip-f" accept="image/*" multiple></label>
<div class="tgrid"><label class="f">Page size<select id="ip-page"><option value="a4">A4 (best for certificates)</option><option value="fit">Same as the image</option></select></label>
<label class="f">Keep the PDF under (KB, optional)<input type="number" id="ip-max" min="20" step="10" placeholder="e.g. 200"></label></div>
<div class="btns"><button type="button" class="btn" id="ip-go" disabled>Make PDF</button></div><div class="tres" id="ip-res" aria-live="polite"></div></div>'''
    _tool_page('/tools/image-to-pdf/', 'Image to PDF', 'Image to PDF Converter for Application Forms',
               'Combine photos of your mark sheets, certificates or caste and income certificates into one PDF, page by page, and keep it under the upload limit. Nothing is uploaded: the PDF is made on your device.', body,
               [('How do I make a PDF under 200 KB?', 'Choose your images, type 200 in the size box and press Make PDF. The tool lowers the image quality step by step until the PDF fits.'),
                ('Are my documents uploaded anywhere?', 'No. The images are read and the PDF is made inside your browser; nothing leaves your phone or computer.')],
               'Image to PDF Converter (Under 100 KB, 200 KB) for Govt Job Forms | A2Z Prep',
               'Free image to PDF converter for government job and exam application forms: combine JPG or PNG certificates into one PDF under any size limit, made on your device.')
    # 9 compress pdf
    body = '''<div class="panel tool" data-tool="pdfz"><label class="f">Choose a PDF<input type="file" id="pz-f" accept="application/pdf"></label>
<div class="tgrid"><label class="f">Target size (KB)<input type="number" id="pz-max" min="20" step="10" value="200"></label><label class="f">Sharpness<select id="pz-dpi"><option value="1.2">Normal (smaller file)</option><option value="1.8" selected>Clear</option><option value="2.4">Very clear (bigger file)</option></select></label></div>
<div class="btns"><button type="button" class="btn" id="pz-go" disabled>Compress</button></div><div class="tres" id="pz-res" aria-live="polite"></div>
<p class="small muted">Best for scanned documents. Each page is turned into a picture, so text in the new PDF cannot be selected.</p></div>
<script src="https://cdnjs.cloudflare.com/ajax/libs/pdf.js/3.11.174/pdf.min.js" defer></script>'''
    _tool_page('/tools/compress-pdf/', 'Compress PDF', 'Compress PDF to 100 KB, 200 KB or Any Size',
               'Shrink a scanned certificate or mark sheet PDF below the upload limit of an exam or job application form. The PDF is compressed in your browser and never uploaded.', body,
               [('How do I reduce a PDF to 100 KB?', 'Choose the PDF, set the target to 100 and press Compress. The tool re-saves each page at lower quality until the file is under 100 KB, or tells you the smallest size it could reach.'),
                ('Will the text still be clear?', 'Choose “Clear” or “Very clear” sharpness for documents with small print. If the file is still too big, split it or remove blank pages.')],
               'Compress PDF to 100 KB, 200 KB Online Free (No Upload) | A2Z Prep',
               'Free PDF compressor for exam and job application uploads: reduce a scanned PDF to 100 KB, 200 KB or any size, done on your device with no upload.')
    # 10 document checker
    body = f'''<div class="panel tool" data-tool="doccheck"><label class="f">Which upload is this?<select id="dc-p"></select></label>
<label class="f">Choose the file<input type="file" id="dc-f" accept="image/*,application/pdf"></label><div class="tres" id="dc-res" aria-live="polite"></div>
<script type="application/json" id="dc-presets">{js(RS_PRESETS)}</script></div>'''
    _tool_page('/tools/document-checker/', 'Document checker', 'Application Document Checker: Photo, Signature and PDF',
               'Before you upload, check that your photo, signature, thumb impression or PDF meets the form’s rules: file type, size in KB and pixel size. If it fails, fix it in one tap with our resizer or compressor.', body,
               [('Why does the form reject my photo?', 'Usually the file is outside the allowed KB range or pixel size, or it is not a JPG. This checker shows exactly which rule fails.')],
               'Exam Form Document Checker: Photo, Signature Size in KB and Pixels | A2Z Prep',
               'Check if your photo, signature, thumb impression or PDF meets SSC, IBPS, SBI, UPSC and RRB upload rules (file type, KB size, pixels) before uploading.')
    # 6 salary
    body = f'''<div class="panel tool" data-tool="salary"><div class="tgrid">
<label class="f">Pay level<select id="sl-lv"></select></label>
<label class="f">Years of service (annual 3% increments)<input id="sl-y" type="number" value="0" min="0" max="35"></label>
<label class="f">City class for HRA<select id="sl-c"><option value="30">X: Delhi, Mumbai, Chennai, Kolkata, Bengaluru, Hyderabad, Pune, Ahmedabad (30%)</option><option value="20">Y: other big cities and state capitals (20%)</option><option value="10" selected>Z: all other places (10%)</option><option value="0">No HRA (government quarters provided)</option></select></label>
<label class="f">Transport allowance city<select id="sl-t"><option value="1">One of the 19 big cities (higher rate)</option><option value="0" selected>Any other place</option></select></label>
<label class="f">Pension scheme deduction<select id="sl-n"><option value="10">NPS/UPS: 10% of basic + DA</option><option value="0">None</option></select></label></div>
<div class="tres" id="sl-res" aria-live="polite"></div>
<script type="application/json" id="sl-data">{js(SAL)}</script></div>
<div class="panel"><h2>How the salary is worked out</h2><ul class="clean" style="margin-top:8px"><li><b>Basic pay</b>: the first cell of your level in the 7th Pay Commission matrix, plus one 3% increment for each year of service (rounded to the nearest ₹100, as in the matrix).</li>
<li><b>Dearness allowance (DA)</b>: {SAL["da"]}% of basic pay from {SAL["da_from"]}. It is revised every January and July.</li>
<li><b>House rent allowance (HRA)</b>: 30%, 20% or 10% of basic pay for X, Y and Z cities (the rates that apply once DA has crossed 50%), and nothing if you live in government quarters.</li>
<li><b>Transport allowance (TA)</b>: ₹1,350/₹900 a month for levels 1–2, ₹3,600/₹1,800 for levels 3–8 and ₹7,200/₹3,600 for level 9 and above (big cities/other places), plus DA on it.</li>
<li><b>Deductions</b>: 10% of basic + DA to NPS (or the Unified Pension Scheme), and a small group insurance amount. Income tax and state professional tax depend on your other income and state, so they are not deducted here.</li></ul>
<p class="small muted" style="margin-top:8px">DA source: <a href="{SAL["da_src"][1]}" rel="nofollow noopener" target="_blank">{SAL["da_src"][0]}</a>. Railway, Defence and some departments pay extra allowances (risk, uniform, overtime, field) that are not included. When the 8th Pay Commission is implemented, every figure here will change.</p></div>'''
    _tool_page('/tools/in-hand-salary-calculator/', 'In-hand salary calculator', 'Government Job In-Hand Salary Calculator (7th Pay Commission)',
               f'Pick the pay level of your post (SSC CGL, CHSL, MTS, GD, Railway NTPC, Group D, UPSC and other central government jobs) to see the basic pay, DA at the current {SAL["da"]}%, HRA for your city, transport allowance and the in-hand amount after the pension deduction.', body,
               [('What is the in-hand salary of SSC CGL?', 'It depends on the post. Assistant posts are at Level 6 (basic ₹35,400) and Inspector posts at Level 7 (basic ₹44,900). Pick the level in the calculator and your city class to see gross and in-hand pay with the current DA.'),
                ('What is the current DA for central government employees?', f'{SAL["da"]}% of basic pay, effective {SAL["da_from"]}. DA is revised twice a year, from January and from July.'),
                ('Why is my in-hand pay less than the gross?', 'About 10% of basic pay plus DA goes to the pension scheme (NPS or UPS), and a small amount to group insurance. Income tax and professional tax, where they apply, come on top.')],
               'In-Hand Salary Calculator: SSC, Railway, Central Govt (7th CPC, DA 63%) | A2Z Prep',
               f'Free in-hand salary calculator for central government jobs: basic pay by pay level, DA at {SAL["da"]}%, HRA for X/Y/Z cities, transport allowance and NPS deduction for SSC CGL, CHSL, MTS, GD, RRB NTPC and more.')
    # 7 percentage
    body = '''<div class="panel tool" data-tool="pct"><div class="pc-rows" id="pc-rows"></div>
<div class="btns" style="margin-top:8px"><button type="button" class="btn ghost" id="pc-add">Add a subject</button></div>
<div class="tres" id="pc-res" aria-live="polite"></div>
<div class="tgrid" style="margin-top:14px"><label class="f">Target percentage<input id="pc-t" type="number" value="60" min="0" max="100" step="0.01"></label></div>
<p class="tres" id="pc-need" aria-live="polite"></p></div>'''
    _tool_page('/tools/percentage-calculator/', 'Percentage calculator', 'Marks Percentage Calculator',
               'Enter your marks for one paper or for each subject to get the percentage, and see how many marks you need for a target such as 60% (common for eligibility) or 33% (pass marks).', body,
               [('How do I calculate the percentage of marks?', 'Percentage = (marks obtained ÷ maximum marks) × 100. For several subjects, add all marks obtained and divide by the total maximum marks; do not average the subject percentages if the maximum marks differ.'),
                ('Is percentage the same as percentile?', 'No. A percentage is your marks out of 100. A percentile tells you what share of candidates scored at or below you, so a 90 percentile means you did better than about 90% of candidates.')],
               'Marks Percentage Calculator (Subject-wise) | A2Z Prep',
               'Free marks percentage calculator for board exams, degree marks and exam eligibility: subject-wise total, overall percentage and marks needed for a target percentage.')
    cards = ''.join(f'<a class="card toolcard" href="{u}"><h2>{e(n)}</h2><p class="muted">{e(d)}</p><span class="small">Open the tool →</span></a>' for u, n, d, _ in TOOLS_LIST)
    body = (f'<section><div class="wrap stack"><div><p class="eyebrow">Free tools</p><h1>Free Tools for Exam Aspirants</h1>'
            f'<p class="lead">Quick tools for the jobs every aspirant has to do: resize your photo for the form, check your exact age and eligibility, convert CGPA, calculate your score from the answer key, estimate your JEE rank and practise typing. Free, no sign-up, and everything runs in your browser.</p></div>'
            f'<div class="grid3">{cards}</div></div></section>')
    write('/tools/', page('/tools/', 'Free Tools for Exam Aspirants: Photo Resizer, Score Calculator | A2Z Prep',
                          'Free tools for government and entrance exam aspirants: photo and signature resizer, eligibility and age calculator, CGPA to percentage, negative marking calculator, JEE rank and typing test.',
                          body, crumbs=[('/', 'Home'), ('/tools/', 'Tools')], nav='/tools/'))


# ---------------------------------------------------------------- mock tests
# section: (name shown in the test, pool file in tools/mocks, marks per question, negative marks, section minutes or None)
MOCKS = [
    dict(slug='rrb-ntpc-undergraduate-cbt-1-mock-test-1', code='NTPC', title='RRB NTPC Undergraduate (12th Level) CBT 1: Full Mock Test 1', mins=90, sectional=False,
         sections=[('General Awareness', 'ntpcu_ga', 1, 1 / 3, None), ('Mathematics', 'ntpcu_mat', 1, 1 / 3, None), ('General Intelligence and Reasoning', 'ntpcu_rsn', 1, 1 / 3, None)],
         setting='As in the real Undergraduate (Class 12 level) CBT 1: 100 questions in 90 minutes (General Awareness 40, Mathematics 30, Reasoning 30), one mark each, with one-third of a mark deducted for every wrong answer. You can move freely between sections. The questions are new and do not repeat those in the Graduate Level mock.'),
    dict(slug='rrb-ntpc-undergraduate-cbt-1-mock-test-2', code='NTPC', title='RRB NTPC Undergraduate (12th Level) CBT 1: Full Mock Test 2', mins=90, sectional=False,
         sections=[('General Awareness', 'ntpcu2_ga', 1, 1 / 3, None), ('Mathematics', 'ntpcu2_mat', 1, 1 / 3, None), ('General Intelligence and Reasoning', 'ntpcu2_rsn', 1, 1 / 3, None)],
         setting='As in the real Undergraduate (Class 12 level) CBT 1: 100 questions in 90 minutes (General Awareness 40, Mathematics 30, Reasoning 30), one mark each, with one-third of a mark deducted for every wrong answer. You can move freely between sections. The questions are new and do not repeat those in the Graduate Level mock.'),
    dict(slug='xat-2027-mock-test-1', code='XAT', title='XAT 2027: Full Mock Test 1', mins=180, sectional=False,
         sections=[('Verbal Ability and Logical Reasoning', 'xat_va', 1, 0.25, None), ('Decision Making', 'xat_dm', 1, 0.25, None),
                   ('Quantitative Ability and Data Interpretation', 'xat_qa', 1, 0.25, None), ('General Knowledge (Part 2, not counted in the percentile)', 'xat_gk', 1, 0, None)],
         skip=dict(secs=[0, 1, 2], free=12, pen=0.1, label='Part 1'),
         setting='As in XAT: Part 1 has 75 questions (Verbal Ability and Logical Reasoning 26, Decision Making 21, Quantitative Ability and Data Interpretation 28) and Part 2 has 20 General Knowledge questions, 180 minutes in all. In Part 1 a correct answer earns 1 mark and a wrong answer costs 0.25; if you leave more than 12 Part 1 questions unanswered, each one beyond 12 costs 0.10 (XLRI raised this limit from 8 to 12 for XAT 2027). General Knowledge has no negative marking and is not counted in the XAT percentile. The real exam gives Part 1 170 minutes and Part 2 10 minutes; this mock uses one 180-minute timer, so keep the last 10 minutes for GK.'),
    dict(slug='ibps-rrb-office-assistant-mains-mock-test-1', code='IBPSRRB', title='IBPS RRB Office Assistant Mains: Full Mock Test 1', mins=120, sectional=False,
         sections=[('Reasoning', 'rrb_rsn', 1.25, 0.3125, None), ('Computer Knowledge', 'rrb_comp', 0.5, 0.125, None), ('General Awareness', 'rrb_ga', 1, 0.25, None),
                   ('English Language', 'rrb_eng', 1, 0.25, None), ('Numerical Ability', 'rrb_qa', 1.25, 0.3125, None)],
         setting='As in the real Office Assistant (Clerk) mains: 200 questions for 200 marks in 2 hours, with one common timer. Reasoning (40 questions, 50 marks), Computer Knowledge (40, 20), General Awareness (40, 40), English (40, 40) and Numerical Ability (40, 50). A quarter of the marks for a question is deducted for each wrong answer. In the real exam you may choose Hindi instead of English; this mock has the English paper.'),
    dict(slug='jee-main-2027-mock-test-1', code='JEEM', title='JEE Main 2027 Paper 1: Full Mock Test 1', mins=180, sectional=False,
         sections=[('Mathematics: Section A (MCQ)', 'jee_mat_a', 4, 1, None), ('Mathematics: Section B (numerical value)', 'jee_mat_b', 4, 1, None),
                   ('Physics: Section A (MCQ)', 'jee_phy_a', 4, 1, None), ('Physics: Section B (numerical value)', 'jee_phy_b', 4, 1, None),
                   ('Chemistry: Section A (MCQ)', 'jee_che_a', 4, 1, None), ('Chemistry: Section B (numerical value)', 'jee_che_b', 4, 1, None)],
         setting='As in JEE Main Paper 1 (B.E./B.Tech.): 75 questions for 300 marks in 3 hours. Each subject has 20 multiple-choice questions in Section A and 5 numerical value questions in Section B, all compulsory. Every correct answer earns 4 marks and every wrong answer, including a wrong numerical answer, costs 1 mark. For Section B questions, type a whole number in the answer box, as you would on the NTA keypad.'),
    dict(slug='jee-advanced-paper-1-mock-test-1', code='JEEA', title='JEE Advanced Paper 1: Full Mock Test 1', mins=180, sectional=False, partial=1,
         sections=[(f'{n}: {t}', f'ja1_{c}_{i}', mk, ng, None) for n, c in (('Mathematics', 'ma'), ('Physics', 'ph'), ('Chemistry', 'ch')) for i, t, mk, ng in ((1, 'one correct', 3, 1), (2, 'one or more correct', 4, 2), (3, 'numerical', 4, 0), (4, 'match the lists', 4, 1))],
         marking='one correct +3, −1; one or more correct +4 for the full answer, +3, +2 or +1 when you choose only correct options but miss some, −2 if you choose a wrong one; numerical +4, no negative marking; match the lists +4, −1; 0 for a question left unanswered.',
         setting='As in Paper 1 of JEE Advanced 2026, as reported: 48 questions for 180 marks in 3 hours. Each subject has 4 questions of each type: one correct, one or more correct, numerical, and match the lists. The IITs change the pattern almost every year and tell it only in the exam hall, so the 2027 paper can differ. All questions are original.'),
    dict(slug='jee-advanced-paper-2-mock-test-1', code='JEEA', title='JEE Advanced Paper 2: Full Mock Test 1', mins=180, sectional=False, partial=1,
         sections=[(f'{n}: {t}', f'ja2_{c}_{i}', mk, ng, None) for n, c in (('Mathematics', 'ma'), ('Physics', 'ph'), ('Chemistry', 'ch')) for i, t, mk, ng in ((1, 'one correct', 3, 1), (2, 'one or more correct', 4, 2), (3, 'numerical', 4, 0), (4, 'numerical on a stem', 2, 0))],
         marking='one correct +3, −1; one or more correct +4 for the full answer, +3, +2 or +1 when you choose only correct options but miss some, −2 if you choose a wrong one; numerical +4 and numerical on a stem +2, no negative marking; 0 for a question left unanswered.',
         setting='Based on reports of Paper 2 of JEE Advanced 2026: 54 questions for 180 marks in 3 hours. Each subject has 4 one-correct, 5 one-or-more-correct, 5 numerical and 4 numerical questions on two stems. Reports differ on negative marks for the numerical questions; this mock has none. The IITs change the pattern almost every year, so the 2027 paper can differ. All questions are original.'),
    dict(slug='iit-jam-mathematics-mock-test-2', code='JAM', title='IIT JAM Mathematics: Full Mock Test 2', mins=180, sectional=False,
         sections=[('Section A: MCQ, 1 mark', 'jam2_a1', 1, 1 / 3, None), ('Section A: MCQ, 2 marks', 'jam2_a2', 2, 2 / 3, None), ('Section B: Multiple select, 2 marks', 'jam2_b', 2, 0, None), ('Section C: Numerical, 1 mark', 'jam2_c1', 1, 0, None), ('Section C: Numerical, 2 marks', 'jam2_c2', 2, 0, None)],
         setting='The usual IIT JAM pattern: 60 questions for 100 marks in 3 hours. Section A has 30 multiple-choice questions (10 of 1 mark, 20 of 2 marks) with one-third of the marks cut for a wrong answer. Section B has 10 multiple-select questions of 2 marks, with no partial marks and no negative marking. Section C has 20 numerical questions (10 of 1 mark, 10 of 2 marks) with no negative marking. Check the JAM 2027 brochure for changes. All questions are original.'),
    dict(slug='kerala-psc-ldc-mock-test-1', code='KLDC', title='Kerala PSC LDC: Full Mock Test 1', mins=90, sectional=False,
         sections=[('General Knowledge: History, Geography, Economics and Constitution', 'kl_gk1', 1, 1/3, None), ('General Knowledge: Kerala Governance and Important Laws', 'kl_gov', 1, 1/3, None),
                   ('General Knowledge: Science, Public Health and Computer', 'kl_sci', 1, 1/3, None), ('Current Affairs', 'kl_ca', 1, 1/3, None), ('Current Affairs (continued)', 'si_ca', 1, 1/3, None),
                   ('Simple Arithmetic and Mental Ability', 'kl_apt', 1, 1/3, None), ('General English', 'kl_en', 1, 1/3, None), ('Malayalam', 'kl_mal', 1, 1/3, None)],
         setting='As in the real LD Clerk exam: 100 questions for 100 marks in 1 hour 30 minutes, with one-third of a mark deducted for each wrong answer: general knowledge 50, current affairs 20, arithmetic and mental ability 10, English 10 and regional language 10. The questions are drawn from the same bank as the Kerala PSC Degree Level and SI mains mocks, so you will meet some of them again if you take those.'),
    dict(slug='kerala-psc-degree-level-assistant-mains-mock-test-1', code='KLDEG', title='Kerala PSC Degree Level Assistant Mains: Full Mock Test 1', mins=90, sectional=False,
         sections=[('History, Geography, Economics and Constitution', 'kl_gk1', 1, 1/3, None), ('Kerala Governance and Important Acts', 'kl_gov', 1, 1/3, None),
                   ('Life Science, Public Health, Physics, Chemistry and Computer', 'kl_sci', 1, 1/3, None), ('Arts, Sports, Literature and Culture', 'kl_art', 1, 1/3, None),
                   ('Current Affairs', 'kl_ca', 1, 1/3, None), ('Simple Arithmetic and Mental Ability', 'kl_apt', 1, 1/3, None), ('General English', 'kl_en', 1, 1/3, None), ('Malayalam', 'kl_mal', 1, 1/3, None)],
         setting='As in the real main exam: 100 questions for 100 marks in 1 hour 30 minutes, with one-third of a mark deducted for each wrong answer. The section sizes follow the official syllabus for the main exam of Category 382/2025: general knowledge 55 (Kerala governance 10, important Acts 5, history, geography, economics, Constitution and arts 5 each, life science 6, physics, chemistry and computer 3 each), current affairs 15, arithmetic and reasoning 10, English 10 and Malayalam 10. The real paper offers Tamil or Kannada in place of Malayalam.'),
    dict(slug='kerala-psc-degree-level-assistant-mains-mock-test-2', code='KLDEG', title='Kerala PSC Degree Level Assistant Mains: Full Mock Test 2', mins=90, sectional=False,
         sections=[('History, Geography, Economics and Constitution', 'kl2_gk1', 1, 1/3, None), ('Kerala Governance and Important Acts', 'kl2_gov', 1, 1/3, None),
                   ('Life Science, Public Health, Physics, Chemistry and Computer', 'kl2_sci', 1, 1/3, None), ('Arts, Sports, Literature and Culture', 'kl2_art', 1, 1/3, None),
                   ('Current Affairs', 'kl2_ca', 1, 1/3, None), ('Simple Arithmetic and Mental Ability', 'kl2_apt', 1, 1/3, None), ('General English', 'kl2_en', 1, 1/3, None), ('Malayalam', 'kl2_mal', 1, 1/3, None)],
         setting='A second full paper with all-new questions, set to the same pattern as the real main exam: 100 questions for 100 marks in 1 hour 30 minutes, with one-third of a mark deducted for each wrong answer. The section sizes follow the official syllabus for the main exam of Category 382/2025. The real paper offers Tamil or Kannada in place of Malayalam.'),
    dict(slug='kerala-psc-si-mains-mock-test-1', code='KLSI', title='Kerala PSC SI Mains: Full Mock Test 1', mins=90, sectional=False,
         sections=[('General Knowledge', 'si_gk', 1, 1/3, None), ('Current Affairs', 'si_ca', 1, 1/3, None), ('Simple Arithmetic, Mental Ability and Reasoning', 'si_apt', 1, 1/3, None),
                   ('General English', 'si_en', 1, 1/3, None), ('Malayalam', 'kl_mal', 1, 1/3, None), ('Special Topic: BNS, BNSS and BSA', 'si_law', 1, 1/3, None),
                   ('Special Topic: Constitution, RTI Act and IT Act', 'si_cri', 1, 1/3, None), ('Special Topic: Basics of IT and Cyber Crime', 'si_cyb', 1, 1/3, None), ('Special Topic: Human Psychology', 'si_psy', 1, 1/3, None)],
         setting='As in the real SI main exam: 100 questions for 100 marks in 1 hour 30 minutes, with one-third of a mark deducted for each wrong answer. Sections: general knowledge 20, current affairs 5, arithmetic and reasoning 10, English 10, Malayalam 10 and the 45-mark special topic (BNS, BNSS and BSA 5 each, Constitution 7, RTI 3, IT Act 3, IT and cyber crime 7, psychology 10), following the January 2025 revision of the syllabus. The Malayalam section is shared with the Degree Level mains mock.'),
    dict(slug='mpsc-group-c-prelims-mock-test-1', code='MPSCC', title='MPSC Group C Combined Prelims: Full Mock Test 1', mins=60, sectional=False,
         sections=[('History', 'mpsc_his', 1, 0.25, None), ('Geography', 'mpsc_geo', 1, 0.25, None), ('Polity', 'mpsc_pol', 1, 0.25, None), ('Economics', 'mpsc_eco', 1, 0.25, None),
                   ('General Science', 'mpsc_sci', 1, 0.25, None), ('Current Affairs', 'mpsc_ca', 1, 0.25, None), ('Arithmetic and Intelligence Test', 'mpsc_apt', 1, 0.25, None)],
         setting='As in the real prelims: 100 questions for 100 marks in 1 hour, with a quarter mark deducted for each wrong answer. The section sizes follow the 2022 paper as analysed by BYJU\'s Exam Prep (15 each for history, geography, polity, economics, science and aptitude, and 10 for current affairs). The real paper is bilingual (Marathi and English); this mock is in English.'),
    dict(slug='rajasthan-cet-graduation-level-mock-test-1', code='RJCET', title='Rajasthan CET (Graduation Level): Full Mock Test 1', mins=180, sectional=False,
         sections=[('India: History, Polity, Geography, Economy, Science and Current Affairs', 'rcet_ind', 2, 2/3, None), ('Rajasthan: History, Geography, Culture and Polity', 'rcet_raj', 2, 2/3, None),
                   ('Mental Ability, Reasoning and Mathematics', 'rcet_rsn', 2, 2/3, None), ('General English and General Hindi', 'rcet_lang', 2, 2/3, None), ('Basic Computer', 'rcet_comp', 2, 2/3, None)],
         setting='As in the real CET: 150 questions for 300 marks (2 marks each) in 3 hours, with one-third of a question\'s marks deducted for each wrong answer. The section sizes follow the weightage used in past CET graduation-level papers: India GK 38, Rajasthan 30, reasoning and maths 45, English and Hindi 22, and computer 15. In the real OMR paper you must also mark a fifth option for questions you leave, so check the instructions on your question paper.'),
    dict(slug='upessc-tgt-general-knowledge-mock-test-1', code='UPTGT', title='UPESSC TGT: General Knowledge Section Mock Test 1', mins=30, sectional=False,
         sections=[('General Knowledge', 'tgt_gk', 3, 1, None)],
         setting='This mock covers the 30-question general knowledge section that every UP TGT candidate takes, whatever the subject: 3 marks for a correct answer and 1 mark deducted for a wrong one, as in the real paper. The full paper has 120 questions (360 marks) in 2 hours, so 30 minutes here matches the real pace. The 90 subject questions differ by subject, so practise those from the study material and practice pages.'),
    dict(slug='upsssc-auditor-assistant-accountant-mock-test-1', code='UPAUD', title='UPSSSC Auditor and Assistant Accountant Mains: Full Mock Test 1', mins=120, sectional=False,
         sections=[('Accounting, Auditing and Taxation', 'aud_acc', 1, 0.25, None), ('Computer and Information Technology', 'aud_comp', 1, 0.25, None), ('Uttar Pradesh General Knowledge', 'aud_up', 1, 0.25, None)],
         setting='As in the real mains: 100 objective questions for 100 marks in 2 hours, with a quarter mark deducted for each wrong answer. Accounting, auditing and taxation carry 65 marks, computer and IT 15 and Uttar Pradesh GK 20, the split given in the notification as reported by most sources.'),
    dict(slug='upsssc-pet-mock-test-1', code='UPPET', title='UPSSSC PET: Full Mock Test 1', mins=120, sectional=False,
         sections=[('History, National Movement, Geography, Economy, Constitution and Science', 'pet_gs', 1, 0.25, None), ('Elementary Arithmetic', 'pet_ar', 1, 0.25, None),
                   ('General Hindi and Hindi Passage', 'pet_hin', 1, 0.25, None), ('General English', 'pet_en', 1, 0.25, None), ('Logic and Reasoning', 'pet_rsn', 1, 0.25, None),
                   ('Current Affairs and General Awareness', 'pet_ca', 1, 0.25, None), ('Graph and Table Interpretation', 'pet_di', 1, 0.25, None)],
         setting='As in the real PET: 100 questions for 100 marks in 2 hours, with a quarter mark deducted for each wrong answer. The sections follow the official pattern: 5 marks each for history, the national movement, geography, economy, the Constitution, science, arithmetic, Hindi, English and reasoning; 10 each for current affairs, general awareness, the Hindi passage, graphs and tables. The real paper is bilingual; here the Hindi section is in Hindi and the rest in English.'),
    dict(slug='upsc-ese-prelims-paper-1-mock-test-1', code='ESE', title='UPSC ESE Prelims Paper I (General Studies and Engineering Aptitude): Full Mock Test 1', mins=120, sectional=False,
         sections=[('General Studies and Engineering Aptitude', 'ese_p1', 2, 2/3, None)],
         setting='As in the real Paper I: 100 objective questions for 200 marks (2 marks each) in 2 hours, with one-third of the marks for a question (0.67) deducted for each wrong answer. All ten syllabus topics are covered, roughly in the proportions of recent papers: engineering mathematics, aptitude, and design, drawing and safety carry the most questions. Paper I is common to all four branches; Paper II (300 marks) tests your own branch.'),
    dict(slug='upsc-capf-paper-1-mock-test-1', code='CAPF', title='UPSC CAPF (Assistant Commandants) Paper I (General Ability and Intelligence): Full Mock Test 1', mins=120, sectional=False,
         sections=[('General Ability and Intelligence', 'capf_p1', 2, 2/3, None)],
         setting='As in the real Paper I: 125 objective questions for 250 marks (2 marks each) in 2 hours, with one-third of the marks for a question (0.67) deducted for each wrong answer. Questions are spread across general mental ability, general science, current events, polity, internal security and human rights, economy, history and geography, roughly in the proportions of recent papers. Paper II (descriptive, 200 marks) is not part of this test.'),
    dict(slug='ca-foundation-paper-3-mock-test-1', code='CAF', title='CA Foundation Paper 3 (Quantitative Aptitude): Full Mock Test 1', mins=120, sectional=False,
         sections=[('Business Mathematics', 'caf3_bm', 1, 0.25, None), ('Logical Reasoning', 'caf3_lr', 1, 0.25, None), ('Statistics', 'caf3_st', 1, 0.25, None)],
         setting='As in the real Paper 3: 100 objective questions for 100 marks in 2 hours, with 0.25 marks deducted for each wrong answer. Business Mathematics has 40 marks, Logical Reasoning 20 and Statistics 40. To pass CA Foundation you need at least 40 marks in each paper and 50% in total across all four papers.'),
    dict(slug='ca-foundation-paper-4-mock-test-1', code='CAF', title='CA Foundation Paper 4 (Business Economics): Full Mock Test 1', mins=120, sectional=False,
         sections=[('Business Economics', 'caf4_eco', 1, 0.25, None)],
         setting='As in the real Paper 4: 100 objective questions for 100 marks in 2 hours, with 0.25 marks deducted for each wrong answer. The questions cover all chapters of Business Economics, from demand and supply to money, trade and the Indian economy. To pass CA Foundation you need at least 40 marks in each paper and 50% in total across all four papers.'),
    dict(slug='ca-foundation-paper-3-mock-test-2', code='CAF', title='CA Foundation Paper 3 (Quantitative Aptitude): Full Mock Test 2', mins=120, sectional=False,
         sections=[('Business Mathematics', 'caf3_bm2', 1, 0.25, None), ('Logical Reasoning', 'caf3_lr2', 1, 0.25, None), ('Statistics', 'caf3_st2', 1, 0.25, None)],
         setting='As in the real Paper 3: 100 objective questions for 100 marks in 2 hours, with 0.25 marks deducted for each wrong answer. Business Mathematics has 40 marks (14 on mathematics of finance), Logical Reasoning 20 and Statistics 40. All questions are new and different from Mock Test 1.'),
    dict(slug='ca-foundation-paper-4-mock-test-2', code='CAF', title='CA Foundation Paper 4 (Business Economics): Full Mock Test 2', mins=120, sectional=False,
         sections=[('Business Economics', 'caf4_eco2', 1, 0.25, None)],
         setting='As in the real Paper 4: 100 objective questions for 100 marks in 2 hours, with 0.25 marks deducted for each wrong answer. Chapters follow the ICAI weights, with about 20 numericals. All questions are new and different from Mock Test 1.'),
    dict(slug='snap-mock-test-1', code='SNAP', title='SNAP 2026: Full Mock Test 1', mins=60, sectional=False,
         sections=[('General English', 'snap_en', 1, 0.25, None), ('Analytical and Logical Reasoning', 'snap_lr', 1, 0.25, None),
                   ('Quantitative, DI and DS', 'snap_qa', 1, 0.25, None), ('Ethics, Morality and Values', 'snap_eth', 1, 0.25, None)],
         setting='As in SNAP 2026: 60 questions for 60 marks in 60 minutes, with −0.25 for each wrong answer and no sectional time limit, so you can move between sections freely. The four sections follow the 2026 pattern, including the new Ethics, Morality and Values section.'),
    dict(slug='snap-mock-test-2', code='SNAP', title='SNAP 2026: Full Mock Test 2', mins=60, sectional=False,
         sections=[('General English', 'snap2_en', 1, 0.25, None), ('Analytical and Logical Reasoning', 'snap2_lr', 1, 0.25, None),
                   ('Quantitative, DI and DS', 'snap2_qa', 1, 0.25, None), ('Ethics, Morality and Values', 'snap2_eth', 1, 0.25, None)],
         setting='As in SNAP 2026: 60 questions for 60 marks in 60 minutes, with −0.25 for each wrong answer and no sectional time limit, so you can move between sections freely. The four sections follow the 2026 pattern, including the new Ethics, Morality and Values section.'),
    dict(slug='snap-mock-test-3', code='SNAP', title='SNAP 2026: Full Mock Test 3', mins=60, sectional=False,
         sections=[('General English', 'snap3_en', 1, 0.25, None), ('Analytical and Logical Reasoning', 'snap3_lr', 1, 0.25, None),
                   ('Quantitative, DI and DS', 'snap3_qa', 1, 0.25, None), ('Ethics, Morality and Values', 'snap3_eth', 1, 0.25, None)],
         setting='As in SNAP 2026: 60 questions for 60 marks in 60 minutes, with −0.25 for each wrong answer and no sectional time limit, so you can move between sections freely. The four sections follow the 2026 pattern, including the new Ethics, Morality and Values section.'),
    dict(slug='mppsc-state-service-prelims-paper-1-mock-test-1', code='MPPSC', title='MPPSC State Service Prelims Paper 1 (General Studies): Full Mock Test 1', mins=120, sectional=False,
         sections=[('Madhya Pradesh: History, Geography, Polity, Economy, Tribes and Culture', 'mppsc_mp', 3, 1, None), ('History of India', 'mppsc_his', 3, 1, None), ('Geography of India and the World', 'mppsc_geo', 3, 1, None), ('Polity and Economy', 'mppsc_pol', 3, 1, None), ('Science, Environment and Health', 'mppsc_sci', 3, 1, None), ('Information and Communication Technology', 'mppsc_ict', 3, 1, None), ('Current Events', 'mppsc_ca', 3, 1, None)],
         setting='As in the real prelims: Paper 1 (General Studies) has 100 questions for 300 marks in 2 hours, with 3 marks for each right answer and 1 mark deducted for each wrong one. Madhya Pradesh topics run through the paper, as in MPPSC prelims. Only Paper 1 marks decide who is called to mains. The real paper is in Hindi and English, and the Hindi version is final if they differ; this mock is in English.',
         qual=dict(pct=40, text='You need at least 40% in Paper 1 (120 of 300 marks), or 30% (90 of 300) if you are an SC, ST, OBC, EWS or PwD candidate. Above that, your Paper 1 marks decide whether you reach the mains.')),
    dict(slug='upessc-tgt-general-knowledge-mock-test-2', code='UPTGT', title='UPESSC TGT: General Knowledge Section Mock Test 2', mins=30, sectional=False,
         sections=[('General Knowledge', 'tgt_gk2', 3, 1, None)],
         setting='This mock covers the 30-question general knowledge section that every UP TGT candidate takes, whatever the subject: 3 marks for a correct answer and 1 mark deducted for a wrong one, as in the real paper. The full paper has 120 questions (360 marks) in 2 hours, so 30 minutes here matches the real pace. The 90 subject questions differ by subject, so practise those from the study material and practice pages.'),
    dict(slug='upsssc-auditor-assistant-accountant-mock-test-1', code='UPAUD', title='UPSSSC Auditor and Assistant Accountant Mains: Full Mock Test 1', mins=120, sectional=False,
         sections=[('Accounting, Auditing and Taxation', 'aud_acc', 1, 0.25, None), ('Computer and Information Technology', 'aud_comp', 1, 0.25, None), ('Uttar Pradesh General Knowledge', 'aud_up', 1, 0.25, None)],
         setting='As in the real mains: 100 objective questions for 100 marks in 2 hours, with a quarter mark deducted for each wrong answer. Accounting, auditing and taxation carry 65 marks, computer and IT 15 and Uttar Pradesh GK 20, the split given in the notification as reported by most sources.'),
    dict(slug='upsssc-pet-mock-test-1', code='UPPET', title='UPSSSC PET: Full Mock Test 1', mins=120, sectional=False,
         sections=[('History, National Movement, Geography, Economy, Constitution and Science', 'pet_gs', 1, 0.25, None), ('Elementary Arithmetic', 'pet_ar', 1, 0.25, None),
                   ('General Hindi and Hindi Passage', 'pet_hin', 1, 0.25, None), ('General English', 'pet_en', 1, 0.25, None), ('Logic and Reasoning', 'pet_rsn', 1, 0.25, None),
                   ('Current Affairs and General Awareness', 'pet_ca', 1, 0.25, None), ('Graph and Table Interpretation', 'pet_di', 1, 0.25, None)],
         setting='As in the real PET: 100 questions for 100 marks in 2 hours, with a quarter mark deducted for each wrong answer. The sections follow the official pattern: 5 marks each for history, the national movement, geography, economy, the Constitution, science, arithmetic, Hindi, English and reasoning; 10 each for current affairs, general awareness, the Hindi passage, graphs and tables. The real paper is bilingual; here the Hindi section is in Hindi and the rest in English.'),
    dict(slug='upsc-ese-prelims-paper-1-mock-test-1', code='ESE', title='UPSC ESE Prelims Paper I (General Studies and Engineering Aptitude): Full Mock Test 1', mins=120, sectional=False,
         sections=[('General Studies and Engineering Aptitude', 'ese_p1', 2, 2/3, None)],
         setting='As in the real Paper I: 100 objective questions for 200 marks (2 marks each) in 2 hours, with one-third of the marks for a question (0.67) deducted for each wrong answer. All ten syllabus topics are covered, roughly in the proportions of recent papers: engineering mathematics, aptitude, and design, drawing and safety carry the most questions. Paper I is common to all four branches; Paper II (300 marks) tests your own branch.'),
    dict(slug='upsc-capf-paper-1-mock-test-1', code='CAPF', title='UPSC CAPF (Assistant Commandants) Paper I (General Ability and Intelligence): Full Mock Test 1', mins=120, sectional=False,
         sections=[('General Ability and Intelligence', 'capf_p1', 2, 2/3, None)],
         setting='As in the real Paper I: 125 objective questions for 250 marks (2 marks each) in 2 hours, with one-third of the marks for a question (0.67) deducted for each wrong answer. Questions are spread across general mental ability, general science, current events, polity, internal security and human rights, economy, history and geography, roughly in the proportions of recent papers. Paper II (descriptive, 200 marks) is not part of this test.'),
    dict(slug='ca-foundation-paper-3-mock-test-1', code='CAF', title='CA Foundation Paper 3 (Quantitative Aptitude): Full Mock Test 1', mins=120, sectional=False,
         sections=[('Business Mathematics', 'caf3_bm', 1, 0.25, None), ('Logical Reasoning', 'caf3_lr', 1, 0.25, None), ('Statistics', 'caf3_st', 1, 0.25, None)],
         setting='As in the real Paper 3: 100 objective questions for 100 marks in 2 hours, with 0.25 marks deducted for each wrong answer. Business Mathematics has 40 marks, Logical Reasoning 20 and Statistics 40. To pass CA Foundation you need at least 40 marks in each paper and 50% in total across all four papers.'),
    dict(slug='ca-foundation-paper-4-mock-test-1', code='CAF', title='CA Foundation Paper 4 (Business Economics): Full Mock Test 1', mins=120, sectional=False,
         sections=[('Business Economics', 'caf4_eco', 1, 0.25, None)],
         setting='As in the real Paper 4: 100 objective questions for 100 marks in 2 hours, with 0.25 marks deducted for each wrong answer. The questions cover all chapters of Business Economics, from demand and supply to money, trade and the Indian economy. To pass CA Foundation you need at least 40 marks in each paper and 50% in total across all four papers.'),
    dict(slug='ca-foundation-paper-3-mock-test-2', code='CAF', title='CA Foundation Paper 3 (Quantitative Aptitude): Full Mock Test 2', mins=120, sectional=False,
         sections=[('Business Mathematics', 'caf3_bm2', 1, 0.25, None), ('Logical Reasoning', 'caf3_lr2', 1, 0.25, None), ('Statistics', 'caf3_st2', 1, 0.25, None)],
         setting='As in the real Paper 3: 100 objective questions for 100 marks in 2 hours, with 0.25 marks deducted for each wrong answer. Business Mathematics has 40 marks (14 on mathematics of finance), Logical Reasoning 20 and Statistics 40. All questions are new and different from Mock Test 1.'),
    dict(slug='ca-foundation-paper-4-mock-test-2', code='CAF', title='CA Foundation Paper 4 (Business Economics): Full Mock Test 2', mins=120, sectional=False,
         sections=[('Business Economics', 'caf4_eco2', 1, 0.25, None)],
         setting='As in the real Paper 4: 100 objective questions for 100 marks in 2 hours, with 0.25 marks deducted for each wrong answer. Chapters follow the ICAI weights, with about 20 numericals. All questions are new and different from Mock Test 1.'),
    dict(slug='snap-mock-test-1', code='SNAP', title='SNAP 2026: Full Mock Test 1', mins=60, sectional=False,
         sections=[('General English', 'snap_en', 1, 0.25, None), ('Analytical and Logical Reasoning', 'snap_lr', 1, 0.25, None),
                   ('Quantitative, DI and DS', 'snap_qa', 1, 0.25, None), ('Ethics, Morality and Values', 'snap_eth', 1, 0.25, None)],
         setting='As in SNAP 2026: 60 questions for 60 marks in 60 minutes, with −0.25 for each wrong answer and no sectional time limit, so you can move between sections freely. The four sections follow the 2026 pattern, including the new Ethics, Morality and Values section.'),
    dict(slug='snap-mock-test-2', code='SNAP', title='SNAP 2026: Full Mock Test 2', mins=60, sectional=False,
         sections=[('General English', 'snap2_en', 1, 0.25, None), ('Analytical and Logical Reasoning', 'snap2_lr', 1, 0.25, None),
                   ('Quantitative, DI and DS', 'snap2_qa', 1, 0.25, None), ('Ethics, Morality and Values', 'snap2_eth', 1, 0.25, None)],
         setting='As in SNAP 2026: 60 questions for 60 marks in 60 minutes, with −0.25 for each wrong answer and no sectional time limit, so you can move between sections freely. The four sections follow the 2026 pattern, including the new Ethics, Morality and Values section.'),
    dict(slug='snap-mock-test-3', code='SNAP', title='SNAP 2026: Full Mock Test 3', mins=60, sectional=False,
         sections=[('General English', 'snap3_en', 1, 0.25, None), ('Analytical and Logical Reasoning', 'snap3_lr', 1, 0.25, None),
                   ('Quantitative, DI and DS', 'snap3_qa', 1, 0.25, None), ('Ethics, Morality and Values', 'snap3_eth', 1, 0.25, None)],
         setting='As in SNAP 2026: 60 questions for 60 marks in 60 minutes, with −0.25 for each wrong answer and no sectional time limit, so you can move between sections freely. The four sections follow the 2026 pattern, including the new Ethics, Morality and Values section.'),
    dict(slug='mppsc-state-service-prelims-paper-2-gat-mock-test-1', code='MPPSC', title='MPPSC State Service Prelims Paper 2 (General Aptitude Test): Full Mock Test 1', mins=120, sectional=False,
         sections=[('Comprehension (English)', 'mppsc_rc', 3, 1, None), ('हिंदी भाषा बोध (Hindi Comprehension)', 'mppsc_hin', 3, 1, None), ('Logical Reasoning and Analytical Ability', 'mppsc_lr', 3, 1, None), ('Basic Numeracy and Data Interpretation', 'mppsc_num', 3, 1, None), ('Decision Making, Problem Solving and Communication', 'mppsc_dm', 3, 1, None)],
         setting='As in the real prelims: Paper 2 (General Aptitude Test) has 100 questions for 300 marks in 2 hours, with 3 marks for each right answer and 1 mark deducted for each wrong one. It is qualifying: you need 40% (30% for MP-domicile SC, ST, OBC and PwD candidates), and its marks do not count for merit. Hindi comprehension questions are asked in Hindi only, as in the real exam.',
         qual=dict(pct=40, text='Paper 2 is qualifying: you need at least 40% (120 of 300 marks), or 30% (90 of 300) if you are an SC, ST, OBC, EWS or PwD candidate. Its marks do not count in the merit list.')),
    dict(slug='bpsc-cce-prelims-mock-test-1', code='BPSC', title='BPSC CCE Prelims: Full Mock Test 1', mins=120, sectional=False,
         sections=[('General Studies (including general mental ability)', 'bpsc_gs', 1, 1/3, None)],
         setting='As in the real prelims: one General Studies paper of 150 questions for 150 marks in 2 hours, with one-third of a mark deducted for each wrong answer. Bihar topics (history, geography, economy, culture and current affairs) run through the paper, as in BPSC prelims. The real paper is bilingual (Hindi and English); this mock is in English. The prelims only qualifies you for mains: about 10 times the number of vacancies are called, so the cut-off changes every year.'),
    dict(slug='tnpsc-group-4-mock-test-1', code='TNG4', title='TNPSC Group 4: Full Mock Test 1', mins=180, sectional=False,
         sections=[('Part A: Tamil Eligibility-cum-Scoring Test', 'tng4_tam', 1.5, 0, None), ('Part B: General Studies', 'tng4_gs', 1.5, 0, None),
                   ('Part B: Aptitude and Mental Ability', 'tng4_apt', 1.5, 0, None)],
         setting='As in the real exam: 200 questions for 300 marks (1.5 marks each) in 3 hours, with no negative marking, and you can move freely between parts. Part A (Tamil, 100 questions) comes first. In the real exam, Part B is printed in both Tamil and English; this mock gives Part B in English.',
         qual=dict(pct=40, sec=0, text='In the real exam you must score at least 40% in Part A (60 of 150 marks); only then is Part B evaluated. Your Part A score counts towards the rank list too.')),
    dict(slug='ugc-net-paper-1-mock-test-1', code='UGCNET', title='UGC NET Paper I: Full Mock Test 1', mins=60, sectional=False,
         sections=[('Paper I: Teaching and Research Aptitude', 'ugc_p1', 2, 0, None)],
         setting='In the real exam, Paper I (50 questions) and Paper II (100 questions) are taken together in one 3-hour session with no break. This mock is Paper I alone, timed at 60 minutes, the time most candidates give it.',
         qual=None),
    dict(slug='ugc-net-paper-1-mock-test-2', code='UGCNET', title='UGC NET Paper I: Full Mock Test 2', mins=60, sectional=False,
         sections=[('Paper I: Teaching and Research Aptitude', 'ugc_p1_2', 2, 0, None)],
         setting='In the real exam, Paper I (50 questions) and Paper II (100 questions) are taken together in one 3-hour session with no break. This mock is Paper I alone, timed at 60 minutes, the time most candidates give it.',
         qual=None),
    dict(slug='ctet-paper-1-mock-test-1', code='CTET', title='CTET Paper I (Classes 1–5): Full Mock Test 1', mins=150, sectional=False,
         sections=[('Child Development and Pedagogy', 'ctet1_cdp', 1, 0, None), ('Language I: English', 'ctet1_eng', 1, 0, None),
                   ('Language II: Hindi', 'ctet1_hin', 1, 0, None), ('Mathematics', 'ctet1_mat', 1, 0, None), ('Environmental Studies', 'ctet1_evs', 1, 0, None)],
         setting='As in the real exam: 150 questions, 150 marks, 2 hours 30 minutes, no negative marking, and you can move freely between sections. This mock uses English as Language I and Hindi as Language II, the most common choice.',
         qual=dict(pct=60, text='CTET qualifying mark is 60% (90 of 150) for General candidates; reserved categories usually get 55% (82 of 150).')),
    dict(slug='ctet-paper-2-maths-science-mock-test-1', code='CTET', title='CTET Paper II (Classes 6–8), Maths and Science: Full Mock Test 1', mins=150, sectional=False,
         sections=[('Child Development and Pedagogy', 'ctet2_cdp', 1, 0, None), ('Language I: English', 'ctet2_eng', 1, 0, None),
                   ('Language II: Hindi', 'ctet2_hin', 1, 0, None), ('Mathematics', 'ctet2_mat', 1, 0, None), ('Science', 'ctet2_sci', 1, 0, None)],
         setting='As in the real exam: 150 questions, 150 marks, 2 hours 30 minutes, no negative marking. Mathematics and Science together make the 60-question subject section for maths and science teachers.',
         qual=dict(pct=60, text='CTET qualifying mark is 60% (90 of 150) for General candidates; reserved categories usually get 55% (82 of 150).')),
    dict(slug='ctet-paper-2-social-studies-mock-test-1', code='CTET', title='CTET Paper II (Classes 6–8), Social Studies: Full Mock Test 1', mins=150, sectional=False,
         sections=[('Child Development and Pedagogy', 'ctet2_cdp', 1, 0, None), ('Language I: English', 'ctet2_eng', 1, 0, None),
                   ('Language II: Hindi', 'ctet2_hin', 1, 0, None), ('Social Studies / Social Science', 'ctet2_sst', 1, 0, None)],
         setting='As in the real exam: 150 questions, 150 marks, 2 hours 30 minutes, no negative marking. The Social Studies section has 60 questions on history, geography, social and political life, and pedagogy.',
         qual=dict(pct=60, text='CTET qualifying mark is 60% (90 of 150) for General candidates; reserved categories usually get 55% (82 of 150).')),
    dict(slug='ktet-category-1-mock-test-1', code='KTET', title='KTET Category I (Lower Primary): Full Mock Test 1', mins=150, sectional=False,
         sections=[('Child Development and Pedagogy', 'ktet_cdp', 1, 0, None), ('Mathematics', 'ctet1_mat', 1, 0, None), ('Environmental Studies', 'ctet1_evs', 1, 0, None),
                   ('Language I: Malayalam', 'ktet_mal', 1, 0, None), ('Language II: English', 'ctet1_eng', 1, 0, None)],
         setting='As in the real exam: 150 questions, 150 marks, 2 hours 30 minutes, no negative marking, and you can move freely between sections. Language I is Malayalam and Language II is English, the most common choice. The Mathematics, EVS and English sections share questions with the CTET Paper I mock.',
         qual=dict(pct=60, text='KTET qualifying mark is 60% (90 of 150) for general candidates and 55% (82 of 150) for OBC, SC, ST and differently abled candidates.')),
    dict(slug='kerala-set-paper-1-mock-test-1', code='KSET', title='Kerala SET Paper I (General Knowledge and Teaching Aptitude): Full Mock Test 1', mins=120, sectional=False,
         sections=[('Part A: General Knowledge (Kerala)', 'kset_gk', 1, 0, None), ('Part A: General Knowledge', 'kl_gk1', 1, 0, None), ('Part A: General Science', 'kl_sci', 1, 0, None),
                   ('Part B: Teaching Aptitude', 'kset_ta', 1, 0, None), ('Part B: Teaching and Research Aptitude', 'ugc_p1', 1, 0, None)],
         setting='As in the real Paper I: 120 questions of one mark each in 120 minutes, 60 in Part A (General Knowledge) and 60 in Part B (Teaching Aptitude). Some Part A questions are shared with the Kerala PSC mock, and 50 Part B questions with the UGC NET Paper I mock.',
         qual=dict(pct=40, text='To pass SET, a general candidate needs 40% in Paper I (48 of 120) and in Paper II, and 48% over both papers. OBC (NCL): 35% each and 45% overall; SC, ST and differently abled: 35% each and 40% overall.')),
    dict(slug='rrb-ntpc-graduate-cbt-1-mock-test-1', code='NTPC', title='RRB NTPC Graduate Level CBT 1: Full Mock Test 1', mins=90, sectional=False,
         sections=[('General Awareness', 'ntpc_ga', 1, 1 / 3, None), ('Mathematics', 'ntpc_mat', 1, 1 / 3, None), ('General Intelligence and Reasoning', 'ntpc_rsn', 1, 1 / 3, None)],
         setting='As in the real exam: 100 questions in 90 minutes, one mark each, one-third of a mark deducted for every wrong answer, and you can move freely between sections.',
         qual=None),
    dict(slug='rrb-ntpc-graduate-cbt-1-mock-test-2', code='NTPC', title='RRB NTPC Graduate Level CBT 1: Full Mock Test 2', mins=90, sectional=False,
         sections=[('General Awareness', 'ntpc2_ga', 1, 1 / 3, None), ('Mathematics', 'ntpc2_mat', 1, 1 / 3, None), ('General Intelligence and Reasoning', 'ntpc2_rsn', 1, 1 / 3, None)],
         setting='As in the real exam: 100 questions in 90 minutes, one mark each, one-third of a mark deducted for every wrong answer, and you can move freely between sections.',
         qual=None),
    dict(slug='rrb-ntpc-graduate-cbt-1-mock-test-3', code='NTPC', title='RRB NTPC Graduate Level CBT 1: Full Mock Test 3', mins=90, sectional=False,
         sections=[('General Awareness', 'ntpc3_ga', 1, 1 / 3, None), ('Mathematics', 'ntpc3_mat', 1, 1 / 3, None), ('General Intelligence and Reasoning', 'ntpc3_rsn', 1, 1 / 3, None)],
         setting='As in the real exam: 100 questions in 90 minutes, one mark each, one-third of a mark deducted for every wrong answer, and you can move freely between sections.',
         qual=None),
    dict(slug='rrb-ntpc-graduate-cbt-1-mock-test-4', code='NTPC', title='RRB NTPC Graduate Level CBT 1: Full Mock Test 4', mins=90, sectional=False,
         sections=[('General Awareness', 'ntpc4_ga', 1, 1 / 3, None), ('Mathematics', 'ntpc4_mat', 1, 1 / 3, None), ('General Intelligence and Reasoning', 'ntpc4_rsn', 1, 1 / 3, None)],
         setting='As in the real exam: 100 questions in 90 minutes, one mark each, one-third of a mark deducted for every wrong answer, and you can move freely between sections.',
         qual=None),
    dict(slug='ibps-clerk-mains-mock-test-1', code='IBPSCL', title='IBPS Clerk Mains: Full Mock Test 1', mins=125, sectional=True,
         sections=[('General / Financial Awareness', 'bank_mains_ga', 1.25, 0.3125, 20), ('General English', 'bank_mains_eng', 1, 0.25, 35),
                   ('Reasoning Ability', 'bank_mains_rsn', 1.5, 0.375, 35), ('Quantitative Aptitude', 'bank_mains_qa', 1.25, 0.3125, 35)],
         setting='As in the IBPS Clerk (CRP CSA-XVI) Mains notified in August 2026: 160 questions for 200 marks in 125 minutes, in four separately timed tests. General / Financial Awareness has 40 questions for 50 marks in 20 minutes, General English 40 for 40 in 35 minutes, Reasoning Ability 40 for 60 in 35 minutes and Quantitative Aptitude 40 for 50 in 35 minutes. When a test\'s time ends you move to the next one and cannot go back. In the real exam some questions carry 2 marks and some 1; this mock spreads each test\'s marks evenly (1.25 per question in General Awareness and Quantitative Aptitude, 1.5 in Reasoning, 1 in English). A quarter of a question\'s marks is deducted for each wrong answer.',
         qual=None),
    dict(slug='ibps-clerk-mains-mock-test-2', code='IBPSCL', title='IBPS Clerk Mains: Full Mock Test 2', mins=125, sectional=True,
         sections=[('General / Financial Awareness', 'bank_mains2_ga', 1.25, 0.3125, 20), ('General English', 'bank_mains2_eng', 1, 0.25, 35),
                   ('Reasoning Ability', 'bank_mains2_rsn', 1.5, 0.375, 35), ('Quantitative Aptitude', 'bank_mains2_qa', 1.25, 0.3125, 35)],
         setting='As in the IBPS Clerk (CRP CSA-XVI) Mains notified in August 2026: 160 questions for 200 marks in 125 minutes, in four separately timed tests. General / Financial Awareness has 40 questions for 50 marks in 20 minutes, General English 40 for 40 in 35 minutes, Reasoning Ability 40 for 60 in 35 minutes and Quantitative Aptitude 40 for 50 in 35 minutes. When a test\'s time ends you move to the next one and cannot go back. In the real exam some questions carry 2 marks and some 1; this mock spreads each test\'s marks evenly (1.25 per question in General Awareness and Quantitative Aptitude, 1.5 in Reasoning, 1 in English). A quarter of a question\'s marks is deducted for each wrong answer.',
         qual=None),
]
MOCKS += [
    dict(slug='ssc-chsl-tier-1-mock-test-1', code='CHSL', title='SSC CHSL Tier 1: Full Mock Test 1', mins=60, sectional=True,
         sections=[('English Language', 'chsl_en', 2, 0.5, 15), ('General Intelligence', 'chsl_rsn', 2, 0.5, 15),
                   ('Quantitative Aptitude', 'chsl_qa', 2, 0.5, 15), ('General Awareness', 'chsl_ga', 2, 0.5, 15)],
         setting='As in the real Tier 1 of SSC CHSL 2026: 100 questions for 200 marks in 60 minutes, 25 questions in each of the four sections, 2 marks for a correct answer and 0.50 deducted for each wrong one. Each section has its own 15-minute timer, as SSC introduced in 2026: when it ends you move to the next section and cannot go back. The real exam is offered in English and Hindi (the English section is always in English); this mock is in English.',
         qual=None),
    dict(slug='ssc-gd-constable-mock-test-1', code='GD', title='SSC GD Constable CBT: Full Mock Test 1', mins=60, sectional=False,
         sections=[('Part A: General Intelligence and Reasoning', 'gd_rsn', 2, 0.25, None), ('Part B: General Knowledge and General Awareness', 'gd_ga', 2, 0.25, None),
                   ('Part C: Elementary Mathematics', 'gd_mat', 2, 0.25, None), ('Part D: English', 'gd_en', 2, 0.25, None)],
         setting='As in the computer-based exam of SSC GD 2026: 80 questions for 160 marks in 60 minutes, 20 questions in each of the four parts, 2 marks for a correct answer and 0.25 deducted for each wrong one, with one timer for the whole paper. In the real exam you choose English or Hindi for Part D; this mock has the English paper. The SSC GD 2027 notice has not come out yet, so check it for any change to the pattern.',
         qual=None),
    dict(slug='ssc-gd-constable-mock-test-2', code='GD', title='SSC GD Constable CBT: Full Mock Test 2', mins=60, sectional=False,
         sections=[('Part A: General Intelligence and Reasoning', 'gd2_rsn', 2, 0.25, None), ('Part B: General Knowledge and General Awareness', 'gd2_ga', 2, 0.25, None),
                   ('Part C: Elementary Mathematics', 'gd2_mat', 2, 0.25, None), ('Part D: English', 'gd2_en', 2, 0.25, None)],
         setting='As in the computer-based exam of SSC GD 2026: 80 questions for 160 marks in 60 minutes, 20 questions in each of the four parts, 2 marks for a correct answer and 0.25 deducted for each wrong one, with one timer for the whole paper. In the real exam you choose English or Hindi for Part D; this mock has the English paper. The SSC GD 2027 notice has not come out yet, so check it for any change to the pattern.',
         qual=None),
    dict(slug='ssc-gd-constable-mock-test-3', code='GD', title='SSC GD Constable CBT: Full Mock Test 3', mins=60, sectional=False,
         sections=[('Part A: General Intelligence and Reasoning', 'gd3_rsn', 2, 0.25, None), ('Part B: General Knowledge and General Awareness', 'gd3_ga', 2, 0.25, None),
                   ('Part C: Elementary Mathematics', 'gd3_mat', 2, 0.25, None), ('Part D: English', 'gd3_en', 2, 0.25, None)],
         setting='As in the computer-based exam of SSC GD 2026: 80 questions for 160 marks in 60 minutes, 20 questions in each of the four parts, 2 marks for a correct answer and 0.25 deducted for each wrong one, with one timer for the whole paper. In the real exam you choose English or Hindi for Part D; this mock has the English paper. The SSC GD 2027 notice has not come out yet, so check it for any change to the pattern.',
         qual=None),
    dict(slug='army-agniveer-gd-mock-test-1', code='AGNI', title='Army Agniveer (General Duty) CEE: Full Mock Test 1', mins=60, sectional=False,
         sections=[('General Knowledge, General Science, Mathematics and Logical Reasoning', 'agni1_all', 2, 0.5, None)],
         setting='As in the Army Agniveer General Duty online Common Entrance Exam: 50 questions for 100 marks in 60 minutes, 2 marks for each correct answer and 0.5 deducted for each wrong one. The questions mix General Knowledge, General Science, Mathematics and Logical Reasoning; check the latest official notification for the exact split.',
         qual=None),
]
MOCKS += [
    dict(slug='ssc-cgl-tier-1-mock-test-1', code='CGL', title='SSC CGL Tier 1: Full Mock Test 1', mins=60, sectional=True,
         sections=[('General Intelligence and Reasoning', 'cgl_rsn', 2, 0.5, 15), ('General Awareness', 'cgl_ga', 2, 0.5, 15),
                   ('Quantitative Aptitude', 'cgl_qa', 2, 0.5, 15), ('English Comprehension', 'cgl_en', 2, 0.5, 15)],
         setting='As in Tier 1 of SSC CGL 2026: 100 questions for 200 marks in 60 minutes, 2 marks for a correct answer and 0.50 deducted for a wrong one. Each section has its own 15-minute timer, as in the 2026 exam: when a section\'s time ends you move to the next one and cannot go back. Tier 1 is qualifying; Tier 2 decides the merit list.', qual=None),
    dict(slug='ssc-cgl-tier-1-mock-test-2', code='CGL', title='SSC CGL Tier 1: Full Mock Test 2', mins=60, sectional=True,
         sections=[('General Intelligence and Reasoning', 'cgl2_rsn', 2, 0.5, 15), ('General Awareness', 'cgl2_ga', 2, 0.5, 15),
                   ('Quantitative Aptitude', 'cgl2_qa', 2, 0.5, 15), ('English Comprehension', 'cgl2_en', 2, 0.5, 15)],
         setting='As in Tier 1 of SSC CGL 2026: 100 questions for 200 marks in 60 minutes, 2 marks for a correct answer and 0.50 deducted for a wrong one. Each section has its own 15-minute timer, as in the 2026 exam: when a section\'s time ends you move to the next one and cannot go back. Tier 1 is qualifying; Tier 2 decides the merit list.', qual=None),
    dict(slug='ibps-po-prelims-mock-test-1', code='IBPSPO', title='IBPS PO Prelims: Full Mock Test 1', mins=60, sectional=True,
         marking='English: +1 for a correct answer, −0.25 for a wrong one. Quantitative Aptitude: 30 marks over 35 questions (+0.86, −0.21). Reasoning: 40 marks over 35 questions (+1.14, −0.29). 0 for a question left unanswered.',
         sections=[('English Language', 'ibpspo_en', 1, 0.25, 20), ('Quantitative Aptitude', 'ibpspo_qa', 30 / 35, 30 / 35 / 4, 20),
                   ('Reasoning Ability', 'ibpspo_rsn', 40 / 35, 40 / 35 / 4, 20)],
         setting='As in the IBPS PO prelims since the 2025 revision: 100 questions for 100 marks in 60 minutes, with a separate 20-minute timer for each section. English has 30 questions for 30 marks, Quantitative Aptitude 35 questions for 30 marks and Reasoning 35 questions for 40 marks. A quarter of a question\'s marks is deducted for each wrong answer. You also need to clear each section\'s cut-off, which IBPS sets after the exam.', qual=None),
    dict(slug='ibps-clerk-prelims-mock-test-1', code='IBPSCL', title='IBPS Clerk Prelims: Full Mock Test 1', mins=60, sectional=True,
         sections=[('English Language', 'ibpscl_en', 1, 0.25, 20), ('Numerical Ability', 'ibpscl_qa', 1, 0.25, 20), ('Reasoning Ability', 'ibpscl_rsn', 1, 0.25, 20)],
         setting='As in the real IBPS Clerk prelims: 100 questions for 100 marks in 60 minutes, with a separate 20-minute timer for English (30), Numerical Ability (35) and Reasoning (35). 0.25 marks are deducted for each wrong answer, and you need to clear each section\'s cut-off as well as the overall cut-off.', qual=None),
    dict(slug='ibps-clerk-prelims-mock-test-2', code='IBPSCL', title='IBPS Clerk Prelims: Full Mock Test 2', mins=60, sectional=True,
         sections=[('English Language', 'ibpscl2_en', 1, 0.25, 20), ('Numerical Ability', 'ibpscl2_qa', 1, 0.25, 20), ('Reasoning Ability', 'ibpscl2_rsn', 1, 0.25, 20)],
         setting='As in the real IBPS Clerk prelims: 100 questions for 100 marks in 60 minutes, with a separate 20-minute timer for English (30), Numerical Ability (35) and Reasoning (35). 0.25 marks are deducted for each wrong answer, and you need to clear each section\'s cut-off as well as the overall cut-off.', qual=None),
    dict(slug='rrb-group-d-cbt-mock-test-1', code='GRPD', title='RRB Group D CBT: Full Mock Test 1', mins=90, sectional=False,
         sections=[('Mathematics', 'grpd_mat', 1, 1 / 3, None), ('General Intelligence and Reasoning', 'grpd_rsn', 1, 1 / 3, None),
                   ('General Science', 'grpd_sci', 1, 1 / 3, None), ('General Awareness and Current Affairs', 'grpd_ga', 1, 1 / 3, None)],
         setting='As in the real RRB Group D (Level 1) CBT: 100 questions in 90 minutes, one mark each, one-third of a mark deducted for every wrong answer, and you can move freely between sections. Science is at Class 10 level.', qual=None),
    dict(slug='rrb-group-d-cbt-mock-test-2', code='GRPD', title='RRB Group D CBT: Full Mock Test 2', mins=90, sectional=False,
         sections=[('Mathematics', 'grpd2_mat', 1, 1 / 3, None), ('General Intelligence and Reasoning', 'grpd2_rsn', 1, 1 / 3, None),
                   ('General Science', 'grpd2_sci', 1, 1 / 3, None), ('General Awareness and Current Affairs', 'grpd2_ga', 1, 1 / 3, None)],
         setting='As in the real RRB Group D (Level 1) CBT: 100 questions in 90 minutes, one mark each, one-third of a mark deducted for every wrong answer, and you can move freely between sections. Science is at Class 10 level.', qual=None),
    dict(slug='upsc-prelims-gs-paper-1-mock-test-1', code='UPSC', title='UPSC Civil Services Prelims GS Paper I: Full Mock Test 1', mins=120, sectional=False,
         sections=[('General Studies Paper I', 'upsc_gs1', 2, 2 / 3, None)],
         setting='As in the real GS Paper I: 100 questions for 200 marks in 2 hours, with one-third of a question\'s marks (0.66) deducted for each wrong answer. The mix of history, science, polity, economy, geography, international relations and environment follows the 2026 paper. GS Paper I decides who clears the prelims; CSAT (Paper II) is only qualifying and is not part of this test.', qual=None),
    dict(slug='neet-ug-mock-test-1', code='NEET', title='NEET UG: Full Mock Test 1', mins=180, sectional=False,
         sections=[('Physics', 'neet_phy', 4, 1, None), ('Chemistry', 'neet_che', 4, 1, None), ('Biology: Botany', 'neet_bot', 4, 1, None), ('Biology: Zoology', 'neet_zoo', 4, 1, None)],
         setting='As in NEET UG 2026: 180 compulsory questions for 720 marks in 3 hours, +4 for a correct answer and −1 for a wrong one. Physics and Chemistry have 45 questions each and Biology 90. Questions follow the current NCERT Class 11 and 12 books.', qual=None),
]

MOCKS += [
    dict(slug='sbi-po-prelims-mock-test-1', code='SBIPO', title='SBI PO Prelims: Full Mock Test 1', mins=60, sectional=True,
         sections=[('English Language', 'sbipo_en', 1, 0.25, 20), ('Quantitative Aptitude', 'sbipo_qa', 1, 0.25, 20), ('Reasoning Ability', 'sbipo_rsn', 1, 0.25, 20)],
         setting='As in SBI PO 2025 Prelims: 100 questions for 100 marks in 60 minutes, 40 in English and 30 each in Quantitative Aptitude and Reasoning, with 20 minutes for each section. A quarter of a mark is deducted for each wrong answer, and every question has five options.', qual=None),
    dict(slug='sbi-clerk-prelims-mock-test-1', code='SBICL', title='SBI Clerk (Junior Associates) Prelims: Full Mock Test 1', mins=60, sectional=True,
         sections=[('English Language', 'sbicl_en', 1, 0.25, 20), ('Numerical Ability', 'sbicl_qa', 1, 0.25, 20), ('Reasoning Ability', 'sbicl_rsn', 1, 0.25, 20)],
         setting='As in the real SBI Clerk Prelims: 100 questions for 100 marks in 60 minutes, 30 in English and 35 each in Numerical Ability and Reasoning, with 20 minutes for each section. A quarter of a mark is deducted for each wrong answer, and every question has five options.', qual=None),
    dict(slug='ssc-gd-constable-mock-test-1-hindi', code='GD', title='SSC GD कांस्टेबल: फुल मॉक टेस्ट 1 (हिंदी माध्यम)', mins=60, sectional=False, lang='hi', alt=True,
         sections=[('भाग A: सामान्य बुद्धि और तर्कशक्ति', 'gdhi_rsn', 2, 0.25, None), ('भाग B: सामान्य ज्ञान और सामान्य जागरूकता', 'gdhi_ga', 2, 0.25, None),
                   ('भाग C: प्रारंभिक गणित', 'gdhi_mat', 2, 0.25, None), ('भाग D: हिंदी', 'gdhi_hin', 2, 0.25, None)],
         setting='The Hindi-medium paper of the SSC GD 2026 computer-based exam: 80 questions for 160 marks in 60 minutes, 20 in each of the four parts, 2 marks for a correct answer and 0.25 deducted for each wrong one. Part D is the Hindi language paper. The SSC GD 2027 notice has not come out yet, so check it for any change to the pattern.', qual=None,
         setting_hi='SSC GD 2026 कंप्यूटर आधारित परीक्षा का हिंदी माध्यम प्रश्नपत्र: 60 मिनट में 160 अंकों के 80 प्रश्न, चारों भागों में 20-20। सही उत्तर पर 2 अंक मिलते हैं और हर गलत उत्तर पर 0.25 अंक कटते हैं। भाग D हिंदी भाषा का है। SSC GD 2027 की अधिसूचना अभी नहीं आई है, इसलिए पैटर्न में किसी बदलाव के लिए उसे देखें।'),
    dict(slug='rrb-ntpc-cbt-1-mock-test-1-hindi', code='NTPC', title='RRB NTPC CBT 1: फुल मॉक टेस्ट 1 (हिंदी माध्यम)', mins=90, sectional=False, lang='hi', alt=True,
         sections=[('सामान्य जागरूकता', 'ntpchi_ga', 1, 1 / 3, None), ('गणित', 'ntpchi_mat', 1, 1 / 3, None), ('सामान्य बुद्धि और तर्कशक्ति', 'ntpchi_rsn', 1, 1 / 3, None)],
         setting='The Hindi-medium paper of the RRB NTPC CBT 1: 100 questions in 90 minutes (General Awareness 40, Mathematics 30, Reasoning 30), one mark each, one-third of a mark deducted for every wrong answer, and you can move freely between sections. Railway general knowledge is included, as in recent papers.', qual=None,
         setting_hi='RRB NTPC CBT 1 का हिंदी माध्यम प्रश्नपत्र: 90 मिनट में 100 प्रश्न (सामान्य जागरूकता 40, गणित 30, तर्कशक्ति 30), हर प्रश्न 1 अंक का, हर गलत उत्तर पर एक-तिहाई अंक कटता है, और आप खंडों के बीच कहीं भी जा सकते हैं। हाल के प्रश्नपत्रों की तरह रेलवे से जुड़ा सामान्य ज्ञान भी शामिल है।'),
    dict(slug='rrb-group-d-cbt-mock-test-1-hindi', code='GRPD', title='RRB ग्रुप D CBT: फुल मॉक टेस्ट 1 (हिंदी माध्यम)', mins=90, sectional=False, lang='hi', alt=True,
         sections=[('गणित', 'grpdhi_mat', 1, 1 / 3, None), ('सामान्य बुद्धि और तर्कशक्ति', 'grpdhi_rsn', 1, 1 / 3, None),
                   ('सामान्य विज्ञान', 'grpdhi_sci', 1, 1 / 3, None), ('सामान्य जागरूकता और समसामयिकी', 'grpdhi_ga', 1, 1 / 3, None)],
         setting='The Hindi-medium paper of the RRB Group D (Level 1) CBT: 100 questions in 90 minutes, one mark each, one-third of a mark deducted for every wrong answer, and you can move freely between sections. Science is at Class 10 NCERT level with NCERT Hindi terms.', qual=None,
         setting_hi='RRB ग्रुप D (लेवल 1) CBT का हिंदी माध्यम प्रश्नपत्र: 90 मिनट में 100 प्रश्न, हर प्रश्न 1 अंक का, हर गलत उत्तर पर एक-तिहाई अंक कटता है, और आप खंडों के बीच कहीं भी जा सकते हैं। विज्ञान कक्षा 10 NCERT स्तर का है और NCERT के हिंदी शब्दों में है।'),
    dict(slug='up-police-constable-mock-test-1', code='UPPC', title='UP पुलिस कांस्टेबल: फुल मॉक टेस्ट 1', mins=120, sectional=False, lang='hi',
         sections=[('सामान्य ज्ञान', 'uppc_gk', 2, 0, None), ('सामान्य हिंदी', 'uppc_hin', 2, 0, None),
                   ('संख्यात्मक एवं मानसिक योग्यता', 'uppc_num', 2, 0, None), ('मानसिक अभिरुचि, बुद्धिलब्धि एवं तार्किक क्षमता', 'uppc_rsn', 2, 0, None)],
         marking='+2 for a correct answer and 0 for a question left unanswered. The board\'s notice does not mention negative marking, so this mock has none; check the admit card and the question booklet for any change.',
         setting='As in the UP Police Constable Direct Recruitment 2026 notice of the UP Police Recruitment and Promotion Board (10 December 2026): 150 objective questions for 300 marks in 2 hours, 2 marks each, on four subjects: General Knowledge, General Hindi, Numerical and Mental Ability, and Mental Aptitude, IQ and Reasoning. The notice does not give a split by subject, so this mock has 37 or 38 questions in each.', qual=None,
         marking_hi='सही उत्तर पर +2 और छोड़े गए प्रश्न पर 0। बोर्ड की अधिसूचना में नेगेटिव मार्किंग का ज़िक्र नहीं है, इसलिए इस मॉक में नहीं है। किसी बदलाव के लिए एडमिट कार्ड और प्रश्न-पुस्तिका देखें।',
         setting_hi='UP पुलिस भर्ती एवं प्रोन्नति बोर्ड की UP पुलिस कांस्टेबल सीधी भर्ती 2026 अधिसूचना (10 दिसंबर 2026) के अनुसार: 2 घंटे में 300 अंकों के 150 वस्तुनिष्ठ प्रश्न, हर प्रश्न 2 अंक का, चार विषयों पर: सामान्य ज्ञान, सामान्य हिंदी, संख्यात्मक एवं मानसिक योग्यता, और मानसिक अभिरुचि, बुद्धिलब्धि एवं तार्किक क्षमता। अधिसूचना में विषयवार बँटवारा नहीं दिया गया है, इसलिए इस मॉक में हर विषय से 37 या 38 प्रश्न हैं।'),
]

MOCKS += [
    dict(slug='ssc-mts-mock-test-1', code='MTS', title='SSC MTS and Havaldar: Full Mock Test 1', mins=90, sectional=False,
         sections=[('Numerical and Mathematical Ability', 'mts_num', 3, 0, None), ('Reasoning Ability and Problem Solving', 'mts_rsn', 3, 0, None),
                   ('General Awareness', 'mts_ga', 3, 1, None), ('English Language and Comprehension', 'mts_en', 3, 1, None)],
         marking='+3 for a correct answer. Session I (Numerical Ability and Reasoning) has no negative marking; in Session II (General Awareness and English) 1 mark is deducted for each wrong answer. 0 for a question left unanswered.',
         setting='As in the SSC MTS and Havaldar 2025 notice: 90 questions for 270 marks. Session I has 20 Numerical Ability and 20 Reasoning questions with no negative marking; Session II has 25 General Awareness and 25 English questions with 1 mark deducted for each wrong answer. In the real exam each session has its own 45-minute timer; here you get 90 minutes for both together. The 2026 notice has not come out yet, so check it for any change to the pattern.', qual=None),
    dict(slug='ssc-cpo-paper-1-mock-test-1', code='CPO', title='SSC CPO (Sub-Inspector) Paper 1: Full Mock Test 1', mins=60, sectional=True,
         sections=[('General Intelligence and Reasoning', 'cpo_rsn', 1, 0.25, 15), ('General Knowledge and General Awareness', 'cpo_ga', 1, 0.25, 15),
                   ('Quantitative Aptitude', 'cpo_qa', 1, 0.25, 15), ('English Comprehension', 'cpo_en', 1, 0.25, 15)],
         setting='As in the revised SSC CPO 2026 Paper 1 pattern: 100 questions for 100 marks in 60 minutes, 25 in each of the four sections, with 15 minutes for each section. One mark for a correct answer and 0.25 deducted for each wrong one. The old pattern had 200 questions in 2 hours; this mock follows the new one.', qual=None),
    dict(slug='rrb-alp-cbt-1-mock-test-1', code='ALP', title='RRB ALP (Assistant Loco Pilot) CBT 1: Full Mock Test 1', mins=60, sectional=False,
         sections=[('Mathematics', 'alp_mat', 1, 1 / 3, None), ('Mental Ability', 'alp_rsn', 1, 1 / 3, None), ('General Science', 'alp_sci', 1, 1 / 3, None)],
         setting='As in the RRB ALP notice CEN 01/2026: 75 questions for 75 marks in 60 minutes on Mathematics, Mental Ability and General Science at Class 10 level, with one-third of a mark deducted for each wrong answer. There is no general awareness section. The notice does not give a split by subject, so this mock has 25 questions in each.', qual=None),
    dict(slug='nda-mathematics-paper-1-mock-test-1', code='NDA', title='NDA Paper I (Mathematics): Full Mock Test 1', mins=150, sectional=False,
         sections=[('Mathematics', 'nda_mat', 2.5, 2.5 / 3, None)],
         setting='As in the UPSC NDA and NA (I) 2027 notice: Paper I is Mathematics, 300 marks in 2 hours 30 minutes. This mock has the usual 120 questions of 2.5 marks each, with one-third of a question\'s marks deducted for each wrong answer. Questions cover algebra, matrices, trigonometry, analytical geometry, calculus, vectors, and statistics and probability at Class 11 and 12 level.', qual=None),
    dict(slug='nda-gat-paper-2-mock-test-1', code='NDA', title='NDA Paper II (General Ability Test): Full Mock Test 1', mins=150, sectional=False,
         sections=[('Part A: English', 'nda_en', 4, 4 / 3, None), ('Part B: General Knowledge', 'nda_gk', 4, 4 / 3, None)],
         setting='As in the UPSC NDA and NA (I) 2027 notice: Paper II, the General Ability Test, is 600 marks in 2 hours 30 minutes, with English for 200 marks and General Knowledge for 400. This mock has the usual 50 English and 100 General Knowledge questions of 4 marks each, with one-third of a question\'s marks deducted for each wrong answer.', qual=None),
    dict(slug='cds-english-mock-test-1', code='CDS', title='CDS English: Full Mock Test 1', mins=120, sectional=False,
         sections=[('English', 'cds_en', 100 / 120, 100 / 360, None)],
         marking='Each question carries 0.83 marks (100 marks for 120 questions); one-third of a question\'s marks is deducted for each wrong answer, and 0 for a question left unanswered.',
         setting='As in the UPSC CDS (I) 2027 notice: the English paper carries 100 marks in 2 hours, with one-third of a question\'s marks deducted for each wrong answer. This mock has the usual 120 questions, with reading passages, error spotting, sentence improvement, vocabulary and ordering. English is taken by every CDS candidate, IMA, INA, AFA and OTA alike.', qual=None),
    dict(slug='cds-general-knowledge-mock-test-1', code='CDS', title='CDS General Knowledge: Full Mock Test 1', mins=120, sectional=False,
         sections=[('General Knowledge', 'cds_gk', 100 / 120, 100 / 360, None)],
         marking='Each question carries 0.83 marks (100 marks for 120 questions); one-third of a question\'s marks is deducted for each wrong answer, and 0 for a question left unanswered.',
         setting='As in the UPSC CDS (I) 2027 notice: the General Knowledge paper carries 100 marks in 2 hours, with one-third of a question\'s marks deducted for each wrong answer. This mock has the usual 120 questions on history, polity, geography, economy, science, defence and current affairs. General Knowledge is taken by every CDS candidate.', qual=None),
    dict(slug='cds-elementary-mathematics-mock-test-1', code='CDS', title='CDS Elementary Mathematics: Full Mock Test 1', mins=120, sectional=False,
         sections=[('Elementary Mathematics', 'cds_mat', 1, 1 / 3, None)],
         setting='As in the UPSC CDS (I) 2027 notice: Elementary Mathematics carries 100 marks in 2 hours, with one-third of a question\'s marks deducted for each wrong answer. This mock has the usual 100 questions of one mark each, at Class 10 level: arithmetic, algebra, trigonometry, geometry, mensuration and statistics. Candidates for OTA (Officers Training Academy) do not take this paper.', qual=None),
]
# ---------------------------------------------------------------- MODEL PAPERS (original papers on the official pattern)
# SSC, RRB, IBPS and SBI do not publish their past papers openly (SSC and RRB show them only after a candidate logs in;
# IBPS and SBI not at all). These are A2Z Prep's own full papers set to each exam's official pattern. They are never
# called previous-year papers. Each runs as a timed test at /mock-tests/<slug>/ and is printed with answers at /model-papers/<slug>/.
_PSNOTE = 'This is an original practice set put together by A2Z Prep. It is not a previous-year paper.'
_MPNOTE = 'This is an original model paper written by A2Z Prep on the official exam pattern. It is not a previous-year paper.'
GATE_SET = ('As in GATE 2027 (official pattern on gate2027.iitm.ac.in): 65 questions for 100 marks in 3 hours. General Aptitude has 10 questions for 15 marks; the subject part has 55 questions for 85 marks, about 13 of them Engineering Mathematics. Wrong answers to 1-mark MCQs lose 1/3 mark and to 2-mark MCQs 2/3 mark; numerical answer (NAT) questions have no negative marking. Type NAT answers as a plain number. The real paper also has multiple-select (MSQ) questions, which this mock does not have; they are replaced by MCQs and NAT questions of the same topics.')
GATE_MARK = '1-mark MCQ: +1, −1/3 for a wrong answer. 2-mark MCQ: +2, −2/3 for a wrong answer. NAT (type the number): +1 or +2, no negative marking. 0 for a question left unanswered.'
MOCKS += [
    dict(slug='gate-computer-science-it-cs-mock-test-1', code='GATE', title='GATE 2027 CS (Computer Science and Information Technology): Full Mock Test 1', mins=180, sectional=False,
         sections=[('General Aptitude: 1-mark', 'gate_cs_ga1', 1, 1 / 3, None), ('General Aptitude: 2-mark', 'gate_cs_ga2', 2, 2 / 3, None),
                   ('CS: 1-mark MCQ', 'gate_cs_s1m', 1, 1 / 3, None), ('CS: 1-mark NAT', 'gate_cs_s1n', 1, 0, None),
                   ('CS: 2-mark MCQ', 'gate_cs_s2m', 2, 2 / 3, None), ('CS: 2-mark NAT', 'gate_cs_s2n', 2, 0, None)],
         marking=GATE_MARK, setting=GATE_SET, qual=None),
    dict(slug='gate-electrical-engineering-ee-mock-test-1', code='GATE', title='GATE 2027 EE (Electrical Engineering): Full Mock Test 1', mins=180, sectional=False,
         sections=[('General Aptitude: 1-mark', 'gate_ee_ga1', 1, 1 / 3, None), ('General Aptitude: 2-mark', 'gate_ee_ga2', 2, 2 / 3, None),
                   ('EE: 1-mark MCQ', 'gate_ee_s1m', 1, 1 / 3, None), ('EE: 1-mark NAT', 'gate_ee_s1n', 1, 0, None),
                   ('EE: 2-mark MCQ', 'gate_ee_s2m', 2, 2 / 3, None), ('EE: 2-mark NAT', 'gate_ee_s2n', 2, 0, None)],
         marking=GATE_MARK, setting=GATE_SET, qual=None),
    dict(slug='gate-mechanical-engineering-me-mock-test-1', code='GATE', title='GATE 2027 ME (Mechanical Engineering): Full Mock Test 1', mins=180, sectional=False,
         sections=[('General Aptitude: 1-mark', 'gate_me_ga1', 1, 1 / 3, None), ('General Aptitude: 2-mark', 'gate_me_ga2', 2, 2 / 3, None),
                   ('ME: 1-mark MCQ', 'gate_me_s1m', 1, 1 / 3, None), ('ME: 1-mark NAT', 'gate_me_s1n', 1, 0, None),
                   ('ME: 2-mark MCQ', 'gate_me_s2m', 2, 2 / 3, None), ('ME: 2-mark NAT', 'gate_me_s2n', 2, 0, None)],
         marking=GATE_MARK, setting=GATE_SET, qual=None),
    dict(slug='gate-civil-engineering-ce-mock-test-1', code='GATE', title='GATE 2027 CE (Civil Engineering): Full Mock Test 1', mins=180, sectional=False,
         sections=[('General Aptitude: 1-mark', 'gate_ce_ga1', 1, 1 / 3, None), ('General Aptitude: 2-mark', 'gate_ce_ga2', 2, 2 / 3, None),
                   ('CE: 1-mark MCQ', 'gate_ce_s1m', 1, 1 / 3, None), ('CE: 1-mark NAT', 'gate_ce_s1n', 1, 0, None),
                   ('CE: 2-mark MCQ', 'gate_ce_s2m', 2, 2 / 3, None), ('CE: 2-mark NAT', 'gate_ce_s2n', 2, 0, None)],
         marking=GATE_MARK, setting=GATE_SET, qual=None),
    dict(slug='gate-electronics-communication-ec-mock-test-1', code='GATE', title='GATE 2027 EC (Electronics and Communication Engineering): Full Mock Test 1', mins=180, sectional=False,
         sections=[('General Aptitude: 1-mark', 'gate_ec_ga1', 1, 1 / 3, None), ('General Aptitude: 2-mark', 'gate_ec_ga2', 2, 2 / 3, None),
                   ('EC: 1-mark MCQ', 'gate_ec_s1m', 1, 1 / 3, None), ('EC: 1-mark NAT', 'gate_ec_s1n', 1, 0, None),
                   ('EC: 2-mark MCQ', 'gate_ec_s2m', 2, 2 / 3, None), ('EC: 2-mark NAT', 'gate_ec_s2n', 2, 0, None)],
         marking=GATE_MARK, setting=GATE_SET, qual=None),
    dict(slug='cuet-pg-general-paper-coqp11-mock-test-1', code='CUETPG', title='CUET PG 2027 General Paper (COQP11): Full Mock Test 1', mins=90, sectional=False,
         sections=[('General Paper (COQP11)', 'cuetpg_gen', 4, 1, None)],
         setting='As in the CUET PG 2026 Information Bulletin of NTA: 75 compulsory multiple-choice questions in 90 minutes, +4 for a correct answer and −1 for a wrong one. Questions follow NTA\'s official COQP11 syllabus. Used by many MA, M.Sc, MCA, LLM and other programmes that ask for the general paper. Check the CUET PG 2027 bulletin for any change.', qual=None),
    dict(slug='cuet-pg-management-coqp12-mock-test-1', code='CUETPG', title='CUET PG 2027 General Paper for MBA (Management) (COQP12): Full Mock Test 1', mins=90, sectional=False,
         sections=[('General Paper for MBA (Management) (COQP12)', 'cuetpg_mgt', 4, 1, None)],
         setting='As in the CUET PG 2026 Information Bulletin of NTA: 75 compulsory multiple-choice questions in 90 minutes, +4 for a correct answer and −1 for a wrong one. Questions follow NTA\'s official COQP12 syllabus. Used for MBA and other management programmes. Check the CUET PG 2027 bulletin for any change.', qual=None),
    dict(slug='cuet-pg-english-laqp01-mock-test-1', code='CUETPG', title='CUET PG 2027 English (LAQP01): Full Mock Test 1', mins=90, sectional=False,
         sections=[('English (LAQP01)', 'cuetpg_eng', 4, 1, None)],
         setting='As in the CUET PG 2026 Information Bulletin of NTA: 75 compulsory multiple-choice questions in 90 minutes, +4 for a correct answer and −1 for a wrong one. Questions follow NTA\'s official LAQP01 syllabus. Used for MA English. Check the CUET PG 2027 bulletin for any change.', qual=None),
    dict(slug='cuet-pg-commerce-coqp08-mock-test-1', code='CUETPG', title='CUET PG 2027 Commerce (COQP08): Full Mock Test 1', mins=90, sectional=False,
         sections=[('Commerce (COQP08)', 'cuetpg_com', 4, 1, None)],
         setting='As in the CUET PG 2026 Information Bulletin of NTA: 75 compulsory multiple-choice questions in 90 minutes, +4 for a correct answer and −1 for a wrong one. Questions follow NTA\'s official COQP08 syllabus. Used for M.Com. Check the CUET PG 2027 bulletin for any change.', qual=None),
    dict(slug='cuet-pg-mathematics-scqp19-mock-test-1', code='CUETPG', title='CUET PG 2027 Mathematics (SCQP19): Full Mock Test 1', mins=90, sectional=False,
         sections=[('Mathematics (SCQP19)', 'cuetpg_math', 4, 1, None)],
         setting='As in the CUET PG 2026 Information Bulletin of NTA: 75 compulsory multiple-choice questions in 90 minutes, +4 for a correct answer and −1 for a wrong one. Questions follow NTA\'s official SCQP19 syllabus. Used for M.Sc Mathematics and Applied Mathematics. Check the CUET PG 2027 bulletin for any change.', qual=None),
    dict(slug='cuet-pg-computer-science-scqp09-mock-test-1', code='CUETPG', title='CUET PG 2027 Computer Science and IT (SCQP09): Full Mock Test 1', mins=90, sectional=False,
         sections=[('Computer Science and IT (SCQP09)', 'cuetpg_cs', 4, 1, None)],
         setting='As in the CUET PG 2026 Information Bulletin of NTA: 75 compulsory multiple-choice questions in 90 minutes, +4 for a correct answer and −1 for a wrong one. Questions follow NTA\'s official SCQP09 syllabus. Used for MCA and M.Sc Computer Science. Check the CUET PG 2027 bulletin for any change.', qual=None),
    dict(slug='upsc-prelims-gs-paper-1-mock-test-2', code='UPSC', title='UPSC Civil Services Prelims GS Paper I: Full Mock Test 2', mins=120, sectional=False,
         sections=[('General Studies Paper I', 'upsc_gs2', 2, 2 / 3, None)],
         setting='As in the real GS Paper I: 100 questions for 200 marks in 2 hours, with one-third of a question\'s marks (0.66) deducted for each wrong answer. All questions are new and different from Mock Test 1, with the same mix of polity, history, culture, geography, economy, environment, science and international relations. CSAT (Paper II) has its own mock test.', qual=None),
    dict(slug='upsc-prelims-csat-paper-2-mock-test-1', code='UPSC', title='UPSC Civil Services Prelims CSAT (GS Paper II): Full Mock Test 1', mins=120, sectional=False,
         sections=[('CSAT: Comprehension, Reasoning and Basic Numeracy', 'upsc_csat1_mock', 2.5, 2.5 / 3, None)],
         setting='As in the real CSAT (GS Paper II): 80 questions for 200 marks in 2 hours, 2.5 marks each, with one-third of a question\'s marks (0.83) deducted for each wrong answer. About 26 questions are on reading passages, 24 on reasoning and mental ability and 30 on basic numeracy and data interpretation.',
         qual=dict(pct=33, text='CSAT is qualifying: you need at least 33% (66 of 200 marks). Its marks do not count in the merit list, but below 33% your GS Paper I is not counted.')),
]

MODEL_PAPERS = [
    dict(slug='ssc-cgl-tier-1-model-paper-1', code='CGL', title='SSC CGL Tier 1 Model Paper 1 (2026 Pattern)', mins=60, sectional=True, model=True, alt=True,
         sections=[('General Intelligence and Reasoning', 'mp1_cgl_rsn', 2, 0.5, 15), ('General Awareness', 'mp1_cgl_ga', 2, 0.5, 15),
                   ('Quantitative Aptitude', 'mp1_cgl_qa', 2, 0.5, 15), ('English Comprehension', 'mp1_cgl_en', 2, 0.5, 15)],
         setting='Set to the SSC CGL 2026 Tier 1 pattern: 100 questions for 200 marks in 60 minutes, 25 in each section, 2 marks for a correct answer and 0.50 deducted for a wrong one, with a 15-minute timer for each section. ' + _MPNOTE, qual=None),
    dict(slug='ssc-chsl-tier-1-model-paper-1', code='CHSL', title='SSC CHSL Tier 1 Model Paper 1 (2026 Pattern)', mins=60, sectional=True, model=True, alt=True,
         sections=[('English Language', 'mp1_chsl_en', 2, 0.5, 15), ('General Intelligence', 'mp1_chsl_rsn', 2, 0.5, 15),
                   ('Quantitative Aptitude', 'mp1_chsl_qa', 2, 0.5, 15), ('General Awareness', 'mp1_chsl_ga', 2, 0.5, 15)],
         setting='Set to the SSC CHSL 2026 Tier 1 pattern: 100 questions for 200 marks in 60 minutes, 25 in each section, 2 marks for a correct answer and 0.50 deducted for a wrong one, with a 15-minute timer for each section. ' + _MPNOTE, qual=None),
    dict(slug='ssc-mts-model-paper-1', code='MTS', title='SSC MTS and Havaldar Model Paper 1 (2026 Pattern)', mins=90, sectional=False, model=True, alt=True,
         sections=[('Numerical and Mathematical Ability', 'mp1_mts_num', 3, 0, None), ('Reasoning Ability and Problem Solving', 'mp1_mts_rsn', 3, 0, None),
                   ('General Awareness', 'mp1_mts_ga', 3, 1, None), ('English Language and Comprehension', 'mp1_mts_en', 3, 1, None)],
         marking='+3 for a correct answer. Session I (Numerical Ability and Reasoning) has no negative marking; in Session II (General Awareness and English) 1 mark is deducted for each wrong answer. 0 for a question left unanswered.',
         setting='Set to the SSC MTS and Havaldar pattern: 90 questions for 270 marks. Session I has 20 Numerical Ability and 20 Reasoning questions with no negative marking; Session II has 25 General Awareness and 25 English questions with 1 mark deducted for each wrong answer. Here you get 90 minutes for both sessions together. ' + _MPNOTE, qual=None),
    dict(slug='ssc-gd-constable-model-paper-1', code='GD', title='SSC GD Constable CBT Model Paper 1 (2026 Pattern)', mins=60, sectional=False, model=True, alt=True,
         sections=[('Part A: General Intelligence and Reasoning', 'mp1_gd_rsn', 2, 0.25, None), ('Part B: General Knowledge and General Awareness', 'mp1_gd_ga', 2, 0.25, None),
                   ('Part C: Elementary Mathematics', 'mp1_gd_mat', 2, 0.25, None), ('Part D: English', 'mp1_gd_en', 2, 0.25, None)],
         setting='Set to the SSC GD 2026 computer-based exam pattern: 80 questions for 160 marks in 60 minutes, 20 in each part, 2 marks for a correct answer and 0.25 deducted for a wrong one. ' + _MPNOTE, qual=None),
    dict(slug='rrb-ntpc-graduate-cbt-1-model-paper-1', code='NTPC', title='RRB NTPC Graduate CBT 1 Model Paper 1 (2026 Pattern)', mins=90, sectional=False, model=True, alt=True,
         sections=[('General Awareness', 'mp1_ntpc_ga', 1, 1 / 3, None), ('Mathematics', 'mp1_ntpc_mat', 1, 1 / 3, None), ('General Intelligence and Reasoning', 'mp1_ntpc_rsn', 1, 1 / 3, None)],
         setting='Set to the RRB NTPC CBT 1 pattern: 100 questions in 90 minutes (40 General Awareness, 30 Mathematics, 30 Reasoning), one mark each, with one-third of a mark deducted for each wrong answer. ' + _MPNOTE, qual=None),
    dict(slug='rrb-group-d-cbt-model-paper-1', code='GRPD', title='RRB Group D CBT Model Paper 1 (2026 Pattern)', mins=90, sectional=False, model=True, alt=True,
         sections=[('Mathematics', 'mp1_grpd_mat', 1, 1 / 3, None), ('General Intelligence and Reasoning', 'mp1_grpd_rsn', 1, 1 / 3, None),
                   ('General Science', 'mp1_grpd_sci', 1, 1 / 3, None), ('General Awareness and Current Affairs', 'mp1_grpd_ga', 1, 1 / 3, None)],
         setting='Set to the RRB Group D (Level 1) CBT pattern: 100 questions in 90 minutes (25 Mathematics, 30 Reasoning, 25 General Science, 20 General Awareness), one mark each, with one-third of a mark deducted for each wrong answer. ' + _MPNOTE, qual=None),
    dict(slug='ibps-po-prelims-model-paper-1', code='IBPSPO', title='IBPS PO Prelims Model Paper 1 (2026 Pattern)', mins=60, sectional=True, model=True, alt=True,
         marking='English: +1 for a correct answer, −0.25 for a wrong one. Quantitative Aptitude: 30 marks over 35 questions (+0.86, −0.21). Reasoning: 40 marks over 35 questions (+1.14, −0.29). 0 for a question left unanswered.',
         sections=[('English Language', 'mp1_ibpspo_en', 1, 0.25, 20), ('Quantitative Aptitude', 'mp1_ibpspo_qa', 30 / 35, 30 / 35 / 4, 20),
                   ('Reasoning Ability', 'mp1_ibpspo_rsn', 40 / 35, 40 / 35 / 4, 20)],
         setting='Set to the IBPS PO prelims pattern since the 2025 revision: 100 questions for 100 marks in 60 minutes, with 20 minutes for each section. English has 30 questions for 30 marks, Quantitative Aptitude 35 for 30 marks and Reasoning 35 for 40 marks, and a quarter of a question\'s marks is deducted for each wrong answer. ' + _MPNOTE, qual=None),
    dict(slug='ibps-clerk-prelims-model-paper-1', code='IBPSCL', title='IBPS Clerk Prelims Model Paper 1 (2026 Pattern)', mins=60, sectional=True, model=True, alt=True,
         sections=[('English Language', 'mp1_ibpscl_en', 1, 0.25, 20), ('Numerical Ability', 'mp1_ibpscl_qa', 1, 0.25, 20), ('Reasoning Ability', 'mp1_ibpscl_rsn', 1, 0.25, 20)],
         setting='Set to the IBPS Clerk prelims pattern: 100 questions for 100 marks in 60 minutes, with 20 minutes each for English (30), Numerical Ability (35) and Reasoning (35), and 0.25 deducted for each wrong answer. ' + _MPNOTE, qual=None),
    dict(slug='sbi-po-prelims-model-paper-1', code='SBIPO', title='SBI PO Prelims Model Paper 1 (2026 Pattern)', mins=60, sectional=True, model=True, alt=True,
         sections=[('English Language', 'mp1_sbipo_en', 1, 0.25, 20), ('Quantitative Aptitude', 'mp1_sbipo_qa', 1, 0.25, 20), ('Reasoning Ability', 'mp1_sbipo_rsn', 1, 0.25, 20)],
         setting='Set to the SBI PO prelims pattern: 100 questions for 100 marks in 60 minutes, 40 in English and 30 each in Quantitative Aptitude and Reasoning, with 20 minutes for each section, 0.25 deducted for each wrong answer and five options to each question. ' + _MPNOTE, qual=None),
    dict(slug='sbi-clerk-prelims-model-paper-1', code='SBICL', title='SBI Clerk (Junior Associates) Prelims Model Paper 1 (2026 Pattern)', mins=60, sectional=True, model=True, alt=True,
         sections=[('English Language', 'mp1_sbicl_en', 1, 0.25, 20), ('Numerical Ability', 'mp1_sbicl_qa', 1, 0.25, 20), ('Reasoning Ability', 'mp1_sbicl_rsn', 1, 0.25, 20)],
         setting='Set to the SBI Clerk prelims pattern: 100 questions for 100 marks in 60 minutes, 30 in English and 35 each in Numerical Ability and Reasoning, with 20 minutes for each section, 0.25 deducted for each wrong answer and five options to each question. ' + _MPNOTE, qual=None),
]
# Question-bank model papers (tools/pool/make_models.py): up to 3 per exam, built from A2Z Prep's original question bank
# on each exam's official first-stage pattern. Model papers, never previous-year papers.
for _b in json.load(open(os.path.join(TOOLS, 'mocks', 'bank_models.json'), encoding='utf-8')):
    _c = _b['code']
    if _c not in SLUG: continue
    _nq = sum(len([1 for _l in open(os.path.join(TOOLS, 'mocks', _x[1] + '.txt'), encoding='utf-8') if _l.startswith('Q: ')]) for _x in _b['sections'])
    if _c == 'KLSI': _b['stage'] = 'Prelims pattern; the prelims of this round is over and the main exam comes next'
    MODEL_PAPERS.append(dict(slug=f'{SLUG[_c]}-question-bank-model-paper-{_b["n"]}', code=_c, title=f'{SHORT[_c]} Model Paper: Question Bank Set {_b["n"]}',
        mins=_b['mins'], sectional=False, model=True, alt=True, bank=True, stage=_b['stage'],
        sections=[tuple(_x) for _x in _b['sections']],
        setting=f'Set to the {SHORT[_c]} pattern ({_b["stage"]}): {_nq} questions in {_b["mins"]} minutes. Negative marking: {_b["neg"] or "as per the official notice"}. '
                f'The questions come from A2Z Prep\'s own original question bank, chosen section by section to match the {SHORT[_c]} syllabus. This is a model paper, not a previous-year paper.',
        qual=None))
# Round-3 model papers (tools/pool/new/r3_build.py): full papers for exams whose bodies do not publish past papers
for _f in ('r3_models.json', 'r4_models.json', 'r5_models.json', 'r6_models.json', 'r7_models.json'):
    _r3 = os.path.join(TOOLS, 'mocks', _f)
    for _b in (json.load(open(_r3, encoding='utf-8')) if os.path.exists(_r3) else []):
        MODEL_PAPERS.append(dict(slug=_b['slug'], code=_b['code'], title=_b['title'], mins=_b['mins'], sectional=_b['sectional'], model=True, alt=True, qual=None, r4=_f[1] in '4567', also=_b.get('also') or [],
                                 sections=[tuple(_x) for _x in _b['sections']], setting=_b['setting'] + ' ' + (_PSNOTE if 'practice-set' in _b['slug'] else _MPNOTE.replace('official', 'reported') if _b['code'] in REPORTED else _MPNOTE), **({'marking': _b['marking']} if _b['marking'] else {})))
MOCKS += TCH.MOCKS
MOCKS += FIN.MOCKS
MOCKS += EM.MOCKS_NEW
MOCKS += _GX.MOCKS  # CAT, CMAT, MAT mocks and SOF olympiad practice tests
import mocks_x3 as _X3
MOCKS += _X3.MOCKS  # December 2026 3x push
import mocks_x4 as _X4
MOCKS += _X4.MOCKS  # full tests for the exams of January to May 2027
# JEE Main numerical value practice, one timed test per subject (27 December 2026)
MOCKS += [dict(slug=f'jee-main-{_a}-numerical-test-1', code='JEEM', title=f'JEE Main {_n}: Numerical Value Test 1', mins=50, sectional=False,
               sections=[('Numerical value questions', f'jeem_num_{_c}', 4, 1, None)],
               setting=f'Practice for Section B of JEE Main Paper 1: 20 {_n} questions, each with a whole-number answer that you type in. The real paper has 5 such questions in {_n}. Every correct answer earns 4 marks and every wrong answer costs 1 mark, as in the real paper. This is a short practice test, not a full mock.', qual=None)
          for _a, _n, _c in (('maths', 'Mathematics', 'mat'), ('physics', 'Physics', 'phy'), ('chemistry', 'Chemistry', 'che'))]
MOCKS += [dict(slug='upsc-csat-practice-test-1', code='UPSC', title='UPSC CSAT: Practice Test 1 (40 Questions)', mins=60, sectional=False,
               sections=[('Comprehension, numeracy and reasoning', 'upsc_csat_p1', 2.5, 2.5 / 3, None)],
               setting="Half the length of the real CSAT (GS Paper II), at the same pace: 40 questions for 100 marks in 1 hour. 16 questions are on short passages, 12 on basic numeracy and 12 on reasoning. Every wrong answer costs one-third of the question's marks (0.83). This is a practice test, not a full mock.", qual=None)]
MOCKS += MODEL_PAPERS
MODEL_OF = {}
for _m in MODEL_PAPERS:
    if all(os.path.exists(os.path.join(TOOLS, 'mocks', _p[1] + '.txt')) for _p in _m['sections']):
        for _k in [_m['code']] + [_x for _x in _m.get('also', []) if _x in SLUG]: MODEL_OF.setdefault(_k, []).append(_m)


MOCKS += _PC.MOCKS  # CA Inter and CMA Inter 30-mark MCQ tests
MOCK_OF = {}
for _m in [_x for _x in MOCKS if not _x.get('model') and all(os.path.exists(os.path.join(TOOLS, 'mocks', _p[1] + '.txt')) for _p in _x['sections'])]:
    MOCK_OF[_m['code']] = '/mock-tests/#' + _m['code'].lower() if _m['code'] in MOCK_OF else f'/mock-tests/{_m["slug"]}/'
HI_MOCK = {_m['code']: (f'/mock-tests/{_m["slug"]}/', _m['title']) for _m in MOCKS if _m.get('lang') == 'hi' and all(os.path.exists(os.path.join(TOOLS, 'mocks', _p[1] + '.txt')) for _p in _m['sections'])}


def _parse_pool(name):
    path = os.path.join(TOOLS, 'mocks', name + '.txt')
    blocks = [b.strip('\n') for b in open(path, encoding='utf-8').read().replace('\r', '').split('\n\n') if b.strip()]
    qs, passages, cur = [], [], None
    for b in blocks:
        if b.startswith('#'):
            continue
        if b.startswith('P:'):
            t = b[2:].strip()
            if t == '-':
                cur = None
            else:
                passages.append(t); cur = len(passages) - 1
            continue
        if not b.startswith('Q:') and cur is not None and (not qs or qs[-1].get('p') != cur):
            passages[cur] += '\n\n' + b
            continue
        assert b.startswith('Q:'), (name, b[:80])
        lines = b.split('\n')
        q = {'q': [], 'o': [], 'a': None, 'e': '', 'r': None}
        mode = 'q'
        for ln in lines:
            m = re.match(r'^(Q:|[A-E]\)|ANS:|EXP:|REF:)\s?(.*)$', ln)
            if m:
                tag, rest = m.groups()
                if tag == 'Q:': mode = 'q'; q['q'].append(rest)
                elif tag.endswith(')'): mode = 'o'; q['o'].append(rest)
                elif tag == 'ANS:':
                    rest = rest.strip(); mode = 'x'
                    if re.fullmatch(r'\[[A-D]+\]', rest): q['ms'] = ['ABCD'.index(x) for x in rest[1:-1]]; q['a'] = q['ms'][0]
                    elif rest in list('ABCDE'): q['a'] = 'ABCDE'.index(rest)
                    else: q['n'] = float(rest)
                elif tag == 'EXP:': q['e'] = rest; mode = 'e'
                elif tag == 'REF:': q['r'] = rest.strip(); mode = 'x'
            else:
                if mode == 'q': q['q'].append(ln)
                elif mode == 'o': q['o'][-1] += ' ' + ln.strip()
                elif mode == 'e': q['e'] += ' ' + ln.strip()
        q['q'] = '\n'.join(q['q']).strip()
        if 'n' in q:
            assert not q['o'] and q['e'], ('numerical question must have no options', name, q['q'][:80])
        else:
            assert len(q['o']) in (4, 5) and q['a'] is not None and q['a'] < len(q['o']) and q['e'], (name, q['q'][:80])
        if cur is not None:
            q['p'] = cur
        qs.append(q)
    return qs, passages


DAILY_CHUNK = 25


def daily_js_fetch():
    """Browser helper: fetch daily-pool rows by their index in the old single list (one small file per 100 rows of a subject)."""
    return ("function dqRows(want){return fetch('/assets/daily/index.json').then(function(r){return r.json()}).then(function(I){"
            "if(typeof want==='function')want=want(I);var pos={},c={g:0,q:0,r:0,e:0},o=I.o,need={},i,s,k;for(i=0;i<o.length;i++){s=o[i];if(want.indexOf(i)>=0)pos[i]=[s,c[s]];c[s]++}"
            "var F={g:'ga',q:'qa',r:'rs',e:'en'};want.forEach(function(i){var p=pos[i];if(p)need[F[p[0]]+'-'+Math.floor(p[1]/I.c)]=1});"
            "return Promise.all(Object.keys(need).map(function(f){return fetch('/assets/daily/'+f+'.json').then(function(r){return r.json()}).then(function(L){need[f]=L})})).then(function(){"
            "return want.map(function(i){var p=pos[i];return p?need[F[p[0]]+'-'+Math.floor(p[1]/I.c)][p[1]%I.c]:null})})})}")


def build_daily():
    """Daily quiz: the page picks 10 questions per day (same for everyone) from a fixed pool of job-exam questions."""
    want = {'General Awareness': 'ga', 'Quantitative Aptitude': 'qa', 'Reasoning': 'rs', 'English': 'en'}
    pool = sorted((q for q in Q if q.get('x') in ORDER and q['s'] in want and not q.get('set') and '\n\n' not in q['q']), key=lambda q: q['id'])
    seen = set()  # one copy of a question that several exam sets share
    dk = lambda q: (same_key(q['q']), tuple(sorted(same_key(o) for o in q['o'])))
    pool = [q for q in pool if '[[bars' not in q['q'] and not (dk(q) in seen or seen.add(dk(q)))]
    rows = [[want[q['s']], q['q'], q['o'], q['a'], q['m'], SHORT[q['x']], prac_url(q['x']) + '#' + q['id'].lower()] for q in pool]
    rows = [r[:6] + [PRAC_PAGE_OF.get(q['id'], prac_url(q['x'])) + '#' + q['id'].lower()] for r, q in zip(rows, pool)]  # the set page that shows it
    # small files, so today's quiz downloads only the few questions it shows (one big file was over 4 MB)
    D = os.path.join(ROOT, 'assets', 'daily')
    shutil.rmtree(D, ignore_errors=True); os.makedirs(D)
    old_big = os.path.join(ROOT, 'assets', 'daily.json')
    if os.path.exists(old_big): os.remove(old_big)
    by = OrderedDict((x, []) for x in ('ga', 'qa', 'rs', 'en'))
    for r in rows:
        by[r[0]].append(r)
    for sub, L in by.items():
        for c in range(0, len(L), DAILY_CHUNK):
            with open(os.path.join(D, f'{sub}-{c // DAILY_CHUNK}.json'), 'w', encoding='utf-8') as f:
                f.write(json.dumps(L[c:c + DAILY_CHUNK], ensure_ascii=False, separators=(',', ':')))
    with open(os.path.join(D, 'index.json'), 'w', encoding='utf-8') as f:  # o: subject of every row in the old order (g, q, r, e), for the question of the day
        f.write(json.dumps({'c': DAILY_CHUNK, 'n': {x: len(L) for x, L in by.items()}, 'o': ''.join(r[0][0] for r in rows)}, separators=(',', ':')))
    body = f'''<section><div class="wrap" style="max-width:820px">
<p class="eyebrow">Daily quiz</p><h1>Daily Quiz for Government Exams</h1>
<p class="lead">10 questions every day: 3 general awareness, 3 quantitative aptitude, 2 reasoning and 2 English, from our {len(pool)} original job-exam questions. Everyone gets the same quiz today, and a new one starts at midnight (India time).</p>
<div class="dq" id="dq" data-src="/assets/daily/"><p class="muted">Loading today\'s quiz…</p></div>
<noscript><p>The daily quiz needs JavaScript. You can still use the <a href="/practice/">practice questions</a>.</p></noscript>
<p class="muted small" style="margin-top:16px">Your streak and scores are saved only in this browser. Want more? <a href="/practice/">Practice by exam</a> or take a <a href="/mock-tests/">full timed mock test</a>.</p>
</div></section>'''
    write('/daily-quiz/', page('/daily-quiz/', 'Daily Quiz for SSC, Railway and Bank Exams | A2Z Prep',
                               'A free 10-question daily quiz for government job exams: general awareness, maths, reasoning and English, with solutions and a daily streak.',
                               body, crumbs=[('/', 'Home'), ('/practice/', 'Practice'), ('/daily-quiz/', 'Daily quiz')], nav='/practice/'))


def build_challenges():
    """Question of the day (one question, same for everyone, from the daily pool) and the weekly mock challenge (one full mock per week)."""
    qotd = '''<section><div class="wrap" style="max-width:760px">
<p class="eyebrow">Daily practice</p><h1>Question of the Day</h1>
<p class="lead">One new question every day for government job exams, with a full explanation. Everyone gets the same question today; a new one comes at midnight (India time).</p>
<div class="qd panel" id="qd"><p class="muted">Loading today's question…</p></div>
<noscript><p>This needs JavaScript. You can still use the <a href="/practice/">practice questions</a>.</p></noscript>
<div class="panel"><h2>Want more?</h2><div class="btns" style="margin-top:8px"><a class="btn" href="/daily-quiz/">Take today's 10-question quiz</a><a class="btn ghost" href="/weekly-challenge/">This week's mock challenge</a><a class="btn ghost" href="/current-affairs/">Today's current affairs</a></div></div>
</div></section>
<script>
(function(){var el=document.getElementById('qd');var IST=new Date(Date.now()+330*60000);var day=Math.floor(IST.getTime()/864e5);
var K='a2z-qd';function ld(){try{return JSON.parse(localStorage.getItem(K))||{}}catch(e){return {}}}function sv(o){try{localStorage.setItem(K,JSON.stringify(o))}catch(e){}}
function esc(t){return String(t).replace(/[&<>"]/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})}
function fm(s){return esc(s).replace(/&lt;(\/?(?:br|table|tr|td|th|b|i|u|sup|sub))&gt;/g,'<$1>').replace(/([^\s^])\^(?:\(((?:[^()]|\([^()]*\))*)\)|([−-]?(?:\d+|Δ?[A-Za-zα-ω∞])))/g,function(m,p,a,b){return p+'<sup>'+(a||b)+'</sup>'})}
dqRows(function(I){return [(day*7919+13)%I.o.length]}).then(function(R){var q=R[0],st=ld();
var L='ABCDE',h='<p class="small muted">'+esc(q[5])+' · '+({ga:'General awareness',qa:'Quantitative aptitude',rs:'Reasoning',en:'English'}[q[0]]||'')+'</p><p class="qd-q"><b>'+fm(q[1])+'</b></p><div class="qd-o">';
q[2].forEach(function(o,j){h+='<button type="button" class="qd-b" data-j="'+j+'">'+L[j]+'. '+fm(o)+'</button>'});
h+='</div><div class="qd-x" hidden></div>';el.innerHTML=h;
function show(j){var bs=el.querySelectorAll('.qd-b');bs.forEach(function(b,k){b.disabled=true;if(k==q[3])b.classList.add('ok');else if(k==j)b.classList.add('no')});
var x=el.querySelector('.qd-x');x.hidden=false;var right=j==q[3];
var streak=st.s||0;if(st.d!==day){streak=(st.d===day-1&&st.r)?streak+(right?1:0):(right?1:0);st={d:day,j:j,r:right,s:streak};sv(st)}
var msg=(right?'<b>Correct!</b>':'<b>Not quite.</b> The answer is '+L[q[3]]+'.')+' '+fm(q[4]||'');
var share='Can you answer today’s exam question? '+location.origin+'/question-of-the-day/';
x.innerHTML='<p>'+msg+'</p><p class="small">Your streak: <b>'+st.s+'</b> day'+(st.s==1?'':'s')+' in a row</p><div class="btns"><a class="btn" href="'+q[6]+'">More '+esc(q[5])+' practice</a><a class="btn ghost" href="https://wa.me/?text='+encodeURIComponent(share)+'" target="_blank" rel="noopener">Share on WhatsApp</a></div>'}
if(st.d===day&&st.j!=null)show(st.j);
el.addEventListener('click',function(ev){var b=ev.target.closest('.qd-b');if(b&&!b.disabled)show(+b.dataset.j)})
}).catch(function(){el.innerHTML='<p>Could not load today’s question. <a href="/daily-quiz/">Try the daily quiz</a>.</p>'})})();
</script>'''
    qotd = qotd.replace('<script>\n(function(){var el=document.getElementById', '<script>\n' + daily_js_fetch() + '\n(function(){var el=document.getElementById', 1)
    write('/question-of-the-day/', page('/question-of-the-day/', 'Question of the Day for Govt Exams (Free, with Explanation) | A2Z Prep',
          'One free exam question every day for SSC, railway, bank and state exams, with a full explanation, daily streak and links to more practice.',
          qotd, crumbs=[('/', 'Home'), ('/practice/', 'Practice'), ('/question-of-the-day/', 'Question of the day')], nav='/practice/'))
    ms = [m for m in MOCKS if m.get('slug') and 'mock test' in m['title'].lower()]
    pick = [[f'/mock-tests/{m["slug"]}/', m['title'], m.get('mins', '')] for m in ms]
    pick = [x for x in pick if os.path.exists(os.path.join(ROOT, x[0].strip('/'), 'index.html'))]
    data = json.dumps(pick, ensure_ascii=False).replace('<', '\\u003c')
    wk = '''<section><div class="wrap" style="max-width:760px">
<p class="eyebrow">Weekly challenge</p><h1>Weekly Mock Test Challenge</h1>
<p class="lead">Every week we pick one full, timed mock test for everyone. Take it any day this week, see your score and topic-wise analysis, and compare with your earlier attempts. A new challenge starts every Monday.</p>
<div class="panel" id="wk"><p class="muted">Loading this week's challenge…</p></div>
<div class="panel"><h2>How it works</h2><ol class="clean" style="margin-top:8px"><li>Start the mock when you have the full time free. The timer runs like the real exam.</li><li>Submit to see your score, negative marking and the topics you got wrong.</li><li>Use "Fix these topics" after the test to practise only your weak areas.</li></ol></div>
<p class="small"><a href="/mock-tests/">All free mock tests →</a></p>
</div></section>
<script>
(function(){var M=''' + data + r''';var IST=new Date(Date.now()+330*60000);var w=Math.floor((IST.getTime()/864e5+3)/7);var m=M[(w*37)%M.length];var nx=M[((w+1)*37)%M.length];
var end=new Date((w*7+4)*864e5);document.getElementById('wk').innerHTML='<h2>This week: '+m[1].replace(/</g,'&lt;')+'</h2><p class="small muted">'+(m[2]?m[2]+' minutes · ':'')+'open until Sunday night</p><div class="btns" style="margin-top:10px"><a class="btn" href="'+m[0]+'">Start this week’s challenge</a></div><p class="small" style="margin-top:10px">Next week: '+nx[1].replace(/</g,'&lt;')+'</p>'})();
</script>'''
    write('/weekly-challenge/', page('/weekly-challenge/', 'Weekly Free Mock Test Challenge with Analysis | A2Z Prep',
          'One free full-length mock test every week for government and entrance exams, with score, negative marking and topic-wise analysis.',
          wk, crumbs=[('/', 'Home'), ('/mock-tests/', 'Mock tests'), ('/weekly-challenge/', 'Weekly challenge')], nav='/mock-tests/'))




def _mhtml(x):
    """Escape mock text but keep a few layout tags written in the pool files (line breaks, simple tables, emphasis)."""
    x = re.sub(r'&lt;(/?(?:br|table|tr|td|th|b|i|u|sup|sub))&gt;', r'<\1>', e(x))
    x = _POW.sub(lambda m: f'<sup>{m.group(1) or m.group(2) or m.group(3)}</sup>', x)  # x^2, e^(−2t) -> raised powers
    return re.sub(r'\[\[bars\|([^|\]]*)\|([^\]]*)\]\]', _mbars, x)


def _mbars(mo):
    """[[bars|title|label=value;label=value]] in a pool file -> a simple horizontal bar graph (values printed beside each bar)."""
    items = [(a.strip(), float(b)) for a, b in (kv.split('=') for kv in mo.group(2).split(';') if kv.strip())]
    top = max(v for _, v in items) or 1
    rows = ''.join(f'<div class="mk-br"><span class="mk-bl">{lab}</span><span class="mk-bt"><span class="mk-bb" style="width:{v / top * 100:.1f}%"></span></span><span class="mk-bv">{v:g}</span></div>' for lab, v in items)
    return f'<div class="mk-bars" role="img" aria-label="{mo.group(1)}"><div class="mk-bh">{mo.group(1)}</div>{rows}</div>'


def build_score():
    """Score calculator: correct/wrong per section -> score with the exam's negative marking, compared with the last official cut-off."""
    S = lambda n, q, m, w: dict(n=n, q=q, m=m, w=w)
    S_ = S
    extra = [dict(code='CGL', name='SSC CGL', title='SSC CGL Tier 1', max=200, secs=[S('General Intelligence and Reasoning', 25, 2, .5), S('General Awareness', 25, 2, .5), S('Quantitative Aptitude', 25, 2, .5), S('English Comprehension', 25, 2, .5)]),
             dict(code='CHSL', name='SSC CHSL', title='SSC CHSL Tier 1', max=200, secs=[S('English Language', 25, 2, .5), S('General Intelligence', 25, 2, .5), S('Quantitative Aptitude', 25, 2, .5), S('General Awareness', 25, 2, .5)]),
             dict(code='GD', name='SSC GD', title='SSC GD Constable CBT', max=160, secs=[S('General Intelligence and Reasoning', 20, 2, .25), S('General Knowledge and Awareness', 20, 2, .25), S('Elementary Mathematics', 20, 2, .25), S('English or Hindi', 20, 2, .25)]),
             dict(code='IBPSPO', name='IBPS PO', title='IBPS PO Prelims', max=100, secs=[S('English Language', 30, 1, .25), S('Quantitative Aptitude', 35, 1, .25), S('Reasoning Ability', 35, 1, .25)]),
             dict(code='UPSC', name='UPSC CSE', title='UPSC Civil Services Prelims GS Paper I', max=200, secs=[S('General Studies Paper I', 100, 2, .6667)]),
             dict(code='UGCNET', name='UGC NET', title='UGC NET (Paper I + Paper II)', max=300, secs=[S('Paper I: Teaching and Research Aptitude', 50, 2, 0), S('Paper II: your subject', 100, 2, 0)]),
             dict(code='CTET', name='CTET', title='CTET Paper I (Classes 1–5)', max=150, secs=[S('Child Development and Pedagogy', 30, 1, 0), S('Language I', 30, 1, 0), S('Language II', 30, 1, 0), S('Mathematics', 30, 1, 0), S('Environmental Studies', 30, 1, 0)],
                  cut=dict(t='CTET qualifying marks (out of 150)', rows=[['General: 60%', '90'], ['Reserved categories: up to 5% relaxation where the employing government allows it (55%)', '82.5']], same=True)),
             dict(code='CTET', name='CTET', title='CTET Paper II (Classes 6–8)', max=150, secs=[S('Child Development and Pedagogy', 30, 1, 0), S('Language I', 30, 1, 0), S('Language II', 30, 1, 0), S('Mathematics and Science, or Social Studies', 60, 1, 0)],
                  cut=dict(t='CTET qualifying marks (out of 150)', rows=[['General: 60%', '90'], ['Reserved categories: up to 5% relaxation where the employing government allows it (55%)', '82.5']], same=True))]
    # more exams, built from each exam's official pattern in data.json
    from fractions import Fraction as F
    SY = globals()['S']
    def negv(t, per):
        t = (t or '').replace('−', '-').lower()
        if 'none' in t or 'no negative' in t: return 0
        fr = {'¼': F(1, 4), '⅓': F(1, 3), '1/3': F(1, 3), '1/4': F(1, 4), '½': F(1, 2)}
        if 'of the marks' in t:
            for kx, v in fr.items():
                if kx in t: return float(v * per)
            return None
        mm = re.search(r'-\s*(\d+(?:\.\d+)?|¼|⅓|1/3|1/4|½)\s*per', t)
        if not mm: return None
        g = mm.group(1)
        return float(fr[g]) if g in fr else float(g)
    for k, si in [('IBPSCL', 0), ('IBPSCL', 1), ('IBPSRRB', 0)]:  # exams not yet in the calculator list
        if k not in SY or k not in SLUG: continue
        stages = SY[k]['stages'] if si is None else [SY[k]['stages'][si]]
        secs = []; ok = True
        for st in stages:
            for r in st['rows']:
                if not r[1] or not r[2]: ok = False; break
                per = F(r[2]) / r[1]; w = negv(st.get('neg'), per)
                if w is None: ok = False; break
                secs.append(S_(r[0], r[1], float(per), round(w, 4)))
        if not ok or not secs: continue
        ttl = SHORT[k] + ('' if len(SY[k]['stages']) == 1 else ' ' + (stages[0]['name'] if si is not None else 'full paper'))
        extra.append(dict(code=k, name=SHORT[k], title=ttl, max=sum(x['q'] * x['m'] for x in secs), secs=secs))
    seen = {x['title'] for x in SCORE_EX}
    ex = []
    for x in sorted(SCORE_EX + [y for y in extra if y['title'] not in seen and y['code'] in SLUG], key=lambda x: x['title']):
        c = UPD.get(x['code'], {}).get('cutoff')
        if c and 'cut' not in x:
            mm = re.search(r'out of (\d+)', c['title'])
            x = dict(x, cut=dict(t=c['title'], rows=[[a, b.split(' · ')[0]] for a, b in c['rows']], same=bool(mm and abs(float(mm.group(1)) - x['max']) < .01)))
        ex.append(x)
    data = json.dumps(ex, ensure_ascii=False).replace('<', '\\u003c')
    body = f"""<div class="panel tool" data-tool="cutscore"><label class="f">Exam<select id="xs-ex"></select></label><p class="small muted" id="xs-pat"></p>
<div id="xs-rows"></div><div class="tres" id="xs-res" aria-live="polite"></div><script type="application/json" id="xs-data">{data}</script></div>
<div class="panel"><h2>How to use it</h2><ol class="clean" style="margin-top:8px"><li>When the official answer key is out, open your response sheet and count your correct and wrong answers in each section.</li><li>Enter them above. The calculator applies the exam's real marking: marks for each correct answer minus the penalty for each wrong one. Unanswered questions score zero.</li><li>Pick your category to compare your score with the last official cut-off, where we have it.</li></ol>
<p class="small muted" style="margin-top:8px">Exams held in many shifts (SSC, RRB, NTA) normalise scores, so your final marks can differ slightly from this raw score. Cut-offs change every year; treat the comparison as a guide.</p></div>"""
    _tool_page('/tools/score-calculator/', 'Score calculator', 'Exam Score Calculator with Cut-Off Check',
               f'Work out your exam score from the answer key, with the real negative marking, for {len(ex)} exams including RRB NTPC, SSC CHSL, SSC GD and IBPS. Then compare it with the last official cut-off for your category.', body,
               [('How is the RRB NTPC score calculated?', 'Each correct answer gets 1 mark and each wrong answer loses one-third of a mark; unanswered questions get zero. Your raw score is then normalised across shifts.'),
                ('Will I clear the cut-off?', 'Compare your raw score with the last official cut-off for your category. If you are comfortably above it, your chances are good, but cut-offs change each year with difficulty and vacancies.')],
               'Exam Score Calculator: RRB NTPC, SSC CHSL, GD, IBPS with Cut-Off | A2Z Prep',
               'Free score calculator for RRB NTPC, SSC CHSL, SSC GD, IBPS and other exams: enter correct and wrong answers section-wise to get your score with negative marking and compare it with the last cut-off.')
    ONE = {'UGCNET': ('/tools/score-calculator/ugc-net/', 'UGC NET score calculator', 'UGC NET December 2026 Score Calculator',
                      'Work out your UGC NET marks from the NTA answer key: 2 marks for each correct answer, no negative marking, out of 300 (Paper I 100 + Paper II 200).',
                      [('How are UGC NET marks calculated?', 'Each question carries 2 marks and there is no negative marking. Paper I has 50 questions (100 marks) and Paper II has 100 questions (200 marks), so the total is 300.'),
                       ('What marks do I need to qualify UGC NET?', 'Minimum marks are 40% for General and 35% for reserved categories (both papers together), but the final cut-off for JRF and Assistant Professor is decided subject-wise by NTA and UGC, usually much higher.')],
                      'UGC NET Score Calculator December 2026: Calculate Marks from Answer Key | A2Z Prep',
                      'Free UGC NET December 2026 score calculator. Enter correct answers in Paper I and Paper II from the NTA answer key to get your marks out of 300.'),
           'CTET': ('/tools/score-calculator/ctet/', 'CTET score calculator', 'CTET December 2026 Score Calculator',
                    'Work out your CTET Paper I or Paper II marks from the CBSE answer key: 1 mark per correct answer, no negative marking, out of 150. Qualifying is 60% (90 marks) for General.',
                    [('How are CTET marks calculated?', 'Each of the 150 questions carries 1 mark and there is no negative marking, so your score is simply the number of correct answers.'),
                     ('What are the CTET pass marks?', 'You need 60% (90 out of 150) to qualify. Schools and governments may give reserved categories up to 5% relaxation (55%, about 83 marks) as per their rules.')],
                    'CTET Score Calculator December 2026: Paper I and II Marks from Answer Key | A2Z Prep',
                    'Free CTET December 2026 score calculator for Paper I and Paper II. Enter correct answers from the CBSE answer key to check your marks and if you qualify (90 out of 150).')}
    for code, (path, tt, h1, lead, faqs, st, ds) in ONE.items():
        sub = [x for x in ex if x['code'] == code]
        if not sub: continue
        d1 = json.dumps(sub, ensure_ascii=False).replace('<', '\\u003c')
        b1 = (f'<div class="panel tool" data-tool="cutscore"><label class="f">Paper<select id="xs-ex"></select></label><p class="small muted" id="xs-pat"></p>'
              f'<div id="xs-rows"></div><div class="tres" id="xs-res" aria-live="polite"></div><script type="application/json" id="xs-data">{d1}</script></div>'
              '<div class="panel"><h2>How to use it</h2><p style="margin-top:8px">When the official answer key is out, open your response sheet, count your correct answers in each section and enter them above. '
              'This gives your raw score from the provisional key; the final key and result can differ slightly.</p></div>')
        _tool_page(path, tt, h1, lead, b1, faqs, st, ds)



def build_exam_week():
    """Exam-week pages for exams happening in the next days: dates and status from the tracker, pattern and top topics from the syllabus, a 7-day plan, links."""
    def stage_rows(k):
        u = UPD.get(k, {}); lab = {'done': '✓ Done', 'live': '● Now', 'next': 'Next', 'wait': 'Later'}
        return ''.join(f'<tr><td>{e(a)}</td><td>{e(b)}</td><td>{lab.get(c, c)}</td></tr>' for a, b, c in u.get('stages', []))
    def pat(k, i):
        st = S[k]['stages'][i]; q = sum(r[1] for r in st['rows']); m = sum(r[2] for r in st['rows'])
        rows = ''.join(f'<tr><td>{e(r[0])}</td><td>{r[1]}</td><td>{r[2]}</td></tr>' for r in st['rows'])
        return f'<table class="tbl"><thead><tr><th>Section</th><th>Questions</th><th>Marks</th></tr></thead><tbody>{rows}<tr><td><b>Total</b></td><td><b>{q}</b></td><td><b>{m}</b></td></tr></tbody></table><p class="small muted">{e(st["time"])} · {e(st["neg"])}. Pattern as in the official notice; always follow the instructions on your call letter.</p>'
    def top(k, n=8):
        rows = [(sub, t, a) for sub, L in S[k].get('weight', {}).items() for t, a, b in L]
        rows.sort(key=lambda x: -x[2])
        return '<ol class="clean">' + ''.join(f'<li><b>{e(t)}</b> <span class="small muted">({e(sub)})</span></li>' for sub, t, a in rows[:n]) + '</ol>'
    def links(k):
        a = [f'<a class="btn" href="{MOCK_OF[k]}">Take a full mock test</a>'] if k in MOCK_OF else []
        a += [f'<a class="btn ghost" href="{prac_url(k)}">Practice questions</a>', f'<a class="btn ghost" href="/{SLUG[k]}/syllabus/">Syllabus and topic weightage</a>', '<a class="btn ghost" href="/today/#fix">Fix my weak topics</a>']
        return '<div class="btns">' + ''.join(a) + '</div>'
    upd = lambda k: f'/{SLUG[k]}/admit-card-answer-key-result/'
    P = lambda h, t: f'<div class="panel"><h2>{h}</h2><div style="margin-top:8px">{t}</div></div>'
    PAGES = [
        ('NTPC', 0, '/rrb-ntpc/exam-week/', 'RRB NTPC Graduate CBT 1: Exam Week Guide (23–31 December 2026)',
         'RRB NTPC Graduate CBT 1 (CEN 06/2026) runs on 23, 24, 28, 29, 30 and 31 December 2026. Here is your status, the pattern, the topics that carry the most marks and a 7-day revision plan.',
         ['Day 1–2: one full mock each morning in exam conditions (90 minutes, 100 questions). Note every wrong answer by topic.',
          'Day 3: Mathematics: percentages, ratio, time and work, speed and distance, simple interest. 30 practice questions.',
          'Day 4: Reasoning: coding, series, analogy, syllogism, seating. 30 practice questions.',
          'Day 5: General Awareness: current affairs of the last 6 months, polity, railways and science basics.',
          'Day 6: one more full mock, then revise only your weak topics.',
          'Day before the exam: light revision, check the reporting time and centre on your e-call letter, sleep early.'],
         [('Is there negative marking in RRB NTPC CBT 1?', 'Yes. One-third of a mark is deducted for each wrong answer. Unanswered questions get zero.'),
          ('When will the RRB NTPC CBT 1 answer key come?', 'RRB publishes a provisional answer key with an objection window after all shifts end. We add the link on our NTPC updates page when it is out.')]),
        ('IBPSCL', 1, '/ibps-clerk/mains-revision/', 'IBPS Clerk Mains 2026: Last-Week Revision Plan (Exam on 27 December)',
         'The IBPS Clerk (CSA-XVI) mains is on 27 December 2026 and it alone decides your merit. Here is your status, the section pattern, the topics that score most and a 7-day revision plan.',
         ['Day 1: one full mains mock; time yourself section by section.',
          'Day 2: Reasoning and computer aptitude: puzzles and seating, inequality, coding, computer basics.',
          'Day 3: Quantitative aptitude: data interpretation, arithmetic, number series, quadratic equations.',
          'Day 4: General and financial awareness: banking terms, RBI policy, current affairs of the last 6 months.',
          'Day 5: English: reading comprehension, error spotting, fillers, para jumbles.',
          'Day 6: second full mock, then fix weak topics only.',
          'Day before the exam: revise banking awareness notes, check the call letter for reporting time and documents, sleep early.'],
         [('Does the IBPS Clerk mains have negative marking?', 'Yes. A quarter of the marks for a question is deducted for each wrong answer.'),
          ('Is there an interview for IBPS Clerk?', 'No. Final selection is on mains marks, subject to the language proficiency test in the state official language.')]),
    ]
    for k, si, path, h1, lead, plan, faqs in PAGES:
        if k not in S or k not in SLUG: continue
        u = UPD.get(k, {})
        body = (f'<section><div class="wrap stack" style="max-width:860px"><div><h1>{e(h1)}</h1><p class="lead">{e(lead)}</p>{links(k)}</div>'
                + P('Where things stand', f'<table class="tbl"><thead><tr><th>Stage</th><th>Status</th><th></th></tr></thead><tbody>{stage_rows(k)}</tbody></table><p class="small muted">Last checked {e(u.get("updated", UPDATED))}. Full details and official links: <a href="{upd(k)}">admit card, answer key and result</a>.</p>')
                + P('Exam pattern', pat(k, si))
                + P('Topics that carry the most marks', top(k) + f'<p class="small muted">Based on our analysis of the syllabus and recent papers; see the <a href="/{SLUG[k]}/syllabus/">full topic weightage</a>.</p>')
                + P('Your last 7 days', '<ol class="clean">' + ''.join(f'<li>{e(x)}</li>' for x in plan) + '</ol>')
                + P('After the exam', f'When the official answer key is out, count your correct and wrong answers and use our <a href="/tools/score-calculator/">score calculator</a> to work out your marks with negative marking.')
                + faq_block(faqs)[0] + '</div></section>')
        write(path, page(path, f'{h1} | A2Z Prep', lead[:155], body, crumbs=[('/', 'Home'), (f'/{SLUG[k]}/', SHORT[k]), (path, 'Exam week')], jsonld=faq_block(faqs)[1]))


# ---------- separate admit card / answer key / result pages for the biggest exams (built from the trackers) ----------
EVT_EXAMS = ['NTPC', 'GRPD', 'ALP', 'CGL', 'CHSL', 'GD', 'MTS', 'CPO', 'IBPSCL', 'IBPSPO', 'IBPSRRB', 'SBIPO', 'SBICL', 'UPPC']
EVT_KINDS = [('admit-card', 'Admit Card', ('admit card', 'call letter', 'city intimation', 'e-call')),
             ('answer-key', 'Answer Key', ('answer key',)),
             ('result', 'Result', ('result', 'cut-off', 'allotment'))]
EVT_PAGES = {}  # code -> [(path, label)]

def evt_paths(k):
    """[(path, label)] of the separate admit card / answer key / result pages for an exam"""
    u = UPD.get(k)
    if k not in EVT_EXAMS or not u or k not in SLUG or k not in NEWS: return []
    out = []
    for kind, label, keys in EVT_KINDS:
        stg = [st for st in u['stages'] if any(w in st[0].lower() for w in keys)]
        if not stg: continue
        years = [int(y) for st in stg for y in re.findall(r'\b(202[5-9])\b', st[0] + ' ' + st[1])]
        yr = max(years) if years else int(TODAY_ISO[:4])
        out.append((news_url(k, kind) if k in NEWS else f'/{SLUG[k]}/{kind}-{yr}/', f'{label} {yr}'))
    return out

def build_events():
    import hindi as _hi
    HI_NAMES = {'admit-card': 'एडमिट कार्ड', 'answer-key': 'आंसर की', 'result': 'रिजल्ट'}
    ST = {'done': ('Out', '✓ जारी'), 'live': ('Now open', '● अभी चालू'), 'next': ('Expected next', 'अगला'), 'wait': ('Later', 'बाद में')}
    P = lambda h, t: f'<div class="panel"><h2>{h}</h2><div style="margin-top:8px">{t}</div></div>'
    for k in EVT_EXAMS:
        u = UPD.get(k)
        if not u or k not in SLUG: continue
        for kind, label, keys in EVT_KINDS:
            stg = [st for st in u['stages'] if any(w in st[0].lower() for w in keys)]
            if not stg: continue
            years = [int(y) for st in stg for y in re.findall(r'\b(202[5-9])\b', st[0] + ' ' + st[1])]
            yr = max(years) if years else int(TODAY_ISO[:4])
            path = f'/{SLUG[k]}/{kind}-{yr}/'
            if True:  # merged (Dec 2026): stage pages or the exam's tracker cover this; forward visitors and search engines there
                to = news_url(k, kind) if k in NEWS else f'/{SLUG[k]}/{UPD_SLUG}/'
                write(path, f'<!doctype html><html lang="en"><head><meta charset="utf-8"><title>{SHORT[k]} {label} {yr}</title><link rel="canonical" href="{SITE}{to.split("#")[0]}"><meta http-equiv="refresh" content="0;url={to}"></head><body><p>Moved: <a href="{to}">{SHORT[k]} {label} {yr}</a></p></body></html>')
                EVT_PAGES.setdefault(k, []).append((to, f'{label} {yr}'))
                continue
            EVT_PAGES.setdefault(k, []).append((path, f'{label} {yr}'))
            name = SHORT[k]
            out = [st for st in stg if st[2] == 'done']; nxt = [st for st in stg if st[2] != 'done']
            status = ('Out' if out and not nxt else 'Partly out' if out else 'Not out yet')
            rows = ''.join(f'<tr><td>{e(a)}</td><td>{e(b)}</td><td>{ST.get(c, (c, c))[0]}</td></tr>' for a, b, c in stg)
            srcs = u.get('src') or []
            if srcs and isinstance(srcs[0], str): srcs = [srcs]
            off = ''.join(f'<li><a href="{e(x[1])}" target="_blank" rel="noopener">{e(x[0])}</a></li>' for x in srcs[:3])
            how = {'admit-card': ['Open the official website listed below (never a link from a message or social media post).', 'Find the admit card or call letter link for this exam.',
                                  'Log in with your registration number and date of birth or password.', 'Download it, check your name, photo, exam date, shift and centre, and print it.',
                                  'Carry the printout and the original photo ID named on it to the exam centre.'],
                   'answer-key': ['Open the official website listed below.', 'Find the answer key or response sheet link for this exam.', 'Log in with your registration number and password.',
                                  'Match your responses with the official key and count correct and wrong answers.', 'If you disagree with an answer, raise an objection with proof before the deadline (a fee may apply).'],
                   'result': ['Open the official website listed below.', 'Find the result or cut-off notice for this exam.', 'Download the PDF or log in to see your marks.',
                              'Search the PDF for your roll number (Ctrl + F on a computer, "Find in page" on a phone).', 'Check the next stage and its dates in the notice.']}[kind]
            nexts = []
            if kind == 'answer-key' or kind == 'result':
                nexts.append('<a class="btn" href="/tools/score-calculator/">Work out your score</a>')
                if UPD[k].get('cutoff'): nexts.append('<a class="btn ghost" href="/cut-off/">Previous cut-offs</a>')
            if k in MOCK_OF: nexts.append(f'<a class="btn{" ghost" if nexts else ""}" href="{MOCK_OF[k]}">Free mock test</a>')
            nexts.append(f'<a class="btn ghost" href="/{SLUG[k]}/syllabus/">Syllabus and pattern</a>')
            faqs = {'admit-card': [(f'When will the {name} admit card {yr} come?', 'See the status table above: it shows what is out and what is expected next, from the official notices. Admit cards usually come a few days before each exam date.'),
                                   (f'Where can I download the {name} admit card?', 'Only from the official website listed on this page. Avoid links shared on social media.'),
                                   ('What if I lose my admit card?', 'You can download it again from the same login until the exam date.')],
                    'answer-key': [(f'Is the {name} answer key {yr} out?', 'The status table above shows the latest position we have found. Confirm it on the official website.'),
                                   ('Can I challenge an answer?', 'Yes, during the objection window given in the notice, usually with a fee per question that is refunded if the objection is accepted.')],
                    'result': [(f'Is the {name} result {yr} declared?', 'The status table above shows the latest position we have found. Confirm it on the official website.'),
                               ('Where can I see the cut-off?', 'The official result notice gives category-wise cut-offs; our cut-off page lists the latest official figures.')]}[kind]
            fh, fld = faq_block(faqs)
            body = (f'<section><div class="wrap stack" style="max-width:860px"><div><h1>{e(name)} {label} {yr}</h1>'
                    f'<p class="lead"><b>Status: {status}.</b> Last checked {e(u.get("updated", UPDATED))} {"from the reports named on this page, not from the official notice. Confirm each date on the official website." if k in REPORTED else "against the official notices. This page lists only what the exam body has announced."}</p><div class="btns">{"".join(nexts)}</div></div>'
                    + P('Latest status', f'<table class="tbl"><thead><tr><th>Stage</th><th>Details</th><th>Status</th></tr></thead><tbody>{rows}</tbody></table>')
                    + P(f'How to {"download the admit card" if kind == "admit-card" else "check the answer key" if kind == "answer-key" else "check the result"}', '<ol class="clean">' + ''.join(f'<li>{e(x)}</li>' for x in how) + '</ol>')
                    + (P('Official links', f'<ul class="clean">{off}</ul><p class="small muted">Always confirm dates on the official website.</p>') if off else '')
                    + P(f'All {e(name)} updates', f'<p>Every stage in one place: <a href="/{SLUG[k]}/admit-card-answer-key-result/">{e(name)} admit card, answer key and result tracker</a>. Also: '
                        + ' · '.join(f'<a href="{pp}">{e(name)} {ll}</a>' for pp, ll in EVT_PAGES.get(k, []) if pp != path) + '</p>')
                    + fh + '</div></section>')
            desc = f'{name} {label.lower()} {yr}: latest status from the official notices, how to download it, official links and what comes next.'
            write(path, page(path, f'{name} {label} {yr}: Status, Date and How to Check | A2Z Prep', desc[:158], body,
                             crumbs=[('/', 'Home'), (f'/{SLUG[k]}/', name), (path, f'{label} {yr}')], jsonld=fld))
            # Hindi version for exams with a Hindi guide
            if k in getattr(_hi, 'HI_EXAMS', {}):
                hp = f'/hi{path}'
                hl = HI_NAMES[kind]
                hstat = 'जारी' if out and not nxt else ('आंशिक रूप से जारी' if out else 'अभी जारी नहीं')
                hrows = ''.join(f'<tr><td>{e(a)}</td><td>{e(b)}</td><td>{ST.get(c, (c, c))[1]}</td></tr>' for a, b, c in stg)
                hhow = {'admit-card': ['नीचे दी गई आधिकारिक वेबसाइट खोलें (सोशल मीडिया या मैसेज के लिंक पर भरोसा न करें)।', 'इस परीक्षा के एडमिट कार्ड या कॉल लेटर लिंक पर जाएँ।', 'रजिस्ट्रेशन नंबर और जन्मतिथि या पासवर्ड से लॉग इन करें।', 'एडमिट कार्ड डाउनलोड करें, नाम, फोटो, तारीख, शिफ्ट और केंद्र जाँचें और प्रिंट लें।', 'परीक्षा केंद्र पर प्रिंट और उसमें लिखा मूल फोटो पहचान पत्र साथ ले जाएँ।'],
                        'answer-key': ['नीचे दी गई आधिकारिक वेबसाइट खोलें।', 'आंसर की या रिस्पॉन्स शीट का लिंक खोजें।', 'रजिस्ट्रेशन नंबर और पासवर्ड से लॉग इन करें।', 'अपने उत्तर आधिकारिक आंसर की से मिलाकर सही और गलत उत्तर गिनें।', 'किसी उत्तर पर आपत्ति हो तो समय सीमा से पहले प्रमाण के साथ आपत्ति दर्ज करें।'],
                        'result': ['नीचे दी गई आधिकारिक वेबसाइट खोलें।', 'रिजल्ट या कट-ऑफ नोटिस खोजें।', 'PDF डाउनलोड करें या लॉग इन करके अंक देखें।', 'PDF में अपना रोल नंबर खोजें।', 'नोटिस में अगले चरण और उसकी तारीखें देखें।']}[kind]
                hbody = (f'<section><div class="wrap stack" style="max-width:860px" lang="hi"><div><h1>{e(name)} {hl} {yr}</h1>'
                         f'<p class="lead"><b>स्थिति: {hstat}।</b> आधिकारिक नोटिस से जाँचा गया: {e(u.get("updated", UPDATED))}। चरणों का विवरण आधिकारिक नोटिस के अनुसार अंग्रेज़ी में दिया गया है।</p>'
                         f'<div class="btns">{"".join(x.replace("Work out your score", "अपना स्कोर निकालें").replace("Previous cut-offs", "पिछले कट-ऑफ").replace("Free mock test", "फ्री मॉक टेस्ट").replace("Syllabus and pattern", "सिलेबस और पैटर्न") for x in nexts)}</div></div>'
                         + P('ताज़ा स्थिति', f'<table class="tbl"><thead><tr><th>चरण</th><th>विवरण (आधिकारिक)</th><th>स्थिति</th></tr></thead><tbody>{hrows}</tbody></table>')
                         + P('कैसे देखें', '<ol class="clean">' + ''.join(f'<li>{x}</li>' for x in hhow) + '</ol>')
                         + (P('आधिकारिक लिंक', f'<ul class="clean">{off}</ul><p class="small muted">तारीखें हमेशा आधिकारिक वेबसाइट पर जाँचें।</p>') if off else '')
                         + P('सभी अपडेट', f'<p><a href="/hi/{SLUG[k]}/">{e(name)} हिंदी गाइड</a> · <a href="{path}">English page</a></p>') + '</div></section>')
                write(hp + 'index.html', f'<!doctype html><html lang="hi"><head><meta charset="utf-8"><title>{name} {hl} {yr}</title><link rel="canonical" href="{SITE}/hi/{SLUG[k]}/"><meta http-equiv="refresh" content="0;url=/hi/{SLUG[k]}/"></head><body><p><a href="/hi/{SLUG[k]}/">{name}</a></p></body></html>')
                continue
                write(hp, page(hp, f'{name} {hl} {yr}: स्थिति, तारीख और कैसे देखें | A2Z Prep', f'{name} {hl} {yr}: आधिकारिक नोटिस के अनुसार ताज़ा स्थिति, कैसे देखें और आधिकारिक लिंक।', hbody,
                               crumbs=[('/hi/', 'हिंदी'), (f'/hi/{SLUG[k]}/', name), (hp, f'{hl} {yr}')]))

SCORE_EX = []


def mock_covers(secs, hi):
    """Topic by topic: what this paper asks, counted from its own questions, each linked to the notes."""
    out = ''
    for x in secs:
        c = collections.OrderedDict()
        for q in x['qs']:
            if q.get('t') and q.get('r'): c.setdefault(q['t'], [0, q['r']])[0] += 1
        if sum(v[0] for v in c.values()) < len(x['qs']) * .5: continue
        top = sorted(c.items(), key=lambda z: -z[1][0])
        out += f'<h3 style="margin-top:12px">{e(x["name"])}</h3><p class="small">' + ' · '.join(f'<a href="{e(r)}">{e(t)}</a> ({n})' for t, (n, r) in top) + '</p>'
    if not out: return ''
    h, p = (('इस पेपर में क्या पूछा गया है', 'हर विषय के आगे इस टेस्ट में उसके प्रश्नों की संख्या है। टेस्ट से पहले या बाद में नोट्स पढ़ने के लिए विषय पर टैप करें।') if hi else
            ('What this paper covers', 'The number after each topic is how many questions this test asks from it. Tap a topic to read its notes before or after the test.'))
    return f'<div class="panel"><h2>{h}</h2><p class="small muted">{p}</p>{out}</div>'


import mock_cutoffs   # which mock test matches which cut-off on /cut-off/


def mock_rank(title):
    """Order inside one exam's list: full papers, model papers, question bank sets, part tests, then current affairs and GK."""
    if re.search(r'current affairs|\bGK\b', title, re.I): return 4
    if re.search(r'Full Mock|फुल मॉक', title): return 0
    if 'Question Bank' in title: return 2
    if 'Model Paper' in title: return 1
    if re.search(r'Practice|Numerical|Part [AB]\b|MCQ', title): return 3
    return 1


def start_row(label, line):
    """Start button right under the title, above the pattern and the instructions."""
    return (f'<div class="mk-go-row"><button class="btn alt mk-go" type="button" id="mk-start">{label}</button><span class="small muted">{line}</span></div>'
            '<div id="mk-info"></div>')


def build_mocks():
    os.makedirs(os.path.join(ROOT, 'assets', 'mocks'), exist_ok=True)
    upc_by, upc_all = {}, {}
    for u in sorted(UPC, key=lambda u: u['d']):
        upc_by.setdefault(u['code'], u)
        upc_all.setdefault(u['code'], []).append(u)
    cards = {}
    live = [m for m in MOCKS if all(os.path.exists(os.path.join(TOOLS, 'mocks', x[1] + '.txt')) for x in m['sections'])]
    for m in MOCKS:
        if m not in live:
            print('mock skipped (pools not written yet):', m['slug'])
    for m in live:
        passages, secs = [], []
        for name, pool, marks, neg, smins in m['sections']:
            qs, ps = _parse_pool(pool)
            off = len(passages)
            passages += [_mhtml(x) for x in ps]
            out = []
            for q in qs:
                r = None
                if q['r']:
                    assert q['r'] in STUDY['by_head'], ('mock REF not found', pool, q['r'])
                    r = STUDY['by_head'][q['r']]
                d = {'q': _mhtml(q['q']), 'o': [_mhtml(x) for x in q['o']], 'a': q['a'], 'e': _mhtml(q['e'])}
                if 'n' in q:
                    d['n'] = q['n']
                    if m.get('tita_free'): d['z'] = 1  # typed-answer question with no negative marking (CAT TITA)
                elif 'ms' in q: d['ms'] = q['ms']; d['pm'] = 1 if m.get('partial') else 0
                elif mixable(q['o'], q['e']): d['m'] = 1
                if r: d['r'] = r; d['t'] = q['r']
                if 'p' in q: d['p'] = q['p'] + off
                out.append(d)
            secs.append({'name': name, 'marks': marks, 'neg': neg, 'mins': smins, 'qs': out})
        nq = sum(len(x['qs']) for x in secs)
        maxm = round(sum(len(x['qs']) * x['marks'] for x in secs), 2)
        if not m.get('alt') and m['title'].split(':')[0] not in {x['title'] for x in SCORE_EX}:
            SCORE_EX.append(dict(code=m['code'], name=SHORT[m['code']], title=m['title'].split(':')[0], max=maxm, secs=[dict(n=x['name'], q=len(x['qs']), m=x['marks'], w=round(x['neg'], 4)) for x in secs]))
        if m['sectional']:
            assert sum(x['mins'] for x in secs) == m['mins'], m['slug']
        data = {'id': m['slug'], 'title': m['title'], 'mins': m['mins'], 'sectional': m['sectional'], 'sections': secs, 'passages': passages,
                'qual': m.get('qual'), 'book': BOOKS.get(m['code']), 'skip': m.get('skip'), 'code': m['code'], 'lang': m.get('lang'), 'plan': f"/tools/study-planner/#exam={m['code']}" if m['code'] in PLAN else None}
        cut = mock_cutoffs.cut_for(globals(), m['slug'], maxm)   # last cut-off for the same paper, shown beside the score
        if cut: data['cut'] = cut
        if any('ms' in y for x in secs for y in x['qs']): data['nort'] = 1  # no quick retry box for ticked answers
        open(os.path.join(ROOT, 'assets', 'mocks', m['slug'] + '.json'), 'w', encoding='utf-8').write(json.dumps(data, ensure_ascii=False, separators=(',', ':')))
        k = m['code']
        def mk(v): return ('%g' % round(v, 2))
        rows = ''.join(f'<tr><td>{e(x["name"])}</td><td>{len(x["qs"])}</td><td>{mk(len(x["qs"]) * x["marks"])}</td>' + (f'<td>{x["mins"]} min</td>' if m['sectional'] else '') + '</tr>' for x in secs)
        negs = sorted({(x['marks'], x['neg']) for x in secs})
        hi = m.get('lang') == 'hi'
        covers = mock_covers(secs, hi)
        def t(en, h): return h if hi else en
        if hi:
            rows = rows.replace(' min</td>', ' मिनट</td>')
            marking = m.get('marking_hi') or '; '.join((f'सही उत्तर पर +{mk(a)}, ' + (f'गलत उत्तर पर −{mk(b)}' if b else 'कोई नेगेटिव मार्किंग नहीं')) for a, b in negs) + '; छोड़े गए प्रश्न पर 0।'
        else:
            marking = m.get('marking') or '; '.join((f'+{mk(a)} for a correct answer, ' + (f'−{mk(b)} for a wrong answer' if b else 'no negative marking')) for a, b in negs) + '; 0 for a question left unanswered.'
        up = upc_by.get(k)
        twin = [x for x in live if x['code'] == k and x is not m and bool(x.get('lang')) != bool(m.get('lang')) and x['slug'].replace('-hindi', '') == m['slug'].replace('-hindi', '')]
        twin_h = (f'<p class="small"><a href="/mock-tests/{twin[0]["slug"]}/"' + (' lang="hi">यही टेस्ट हिंदी माध्यम में दें →' if twin[0].get('lang') else '>Take this test in English →') + '</a></p>') if twin else ''
        when = (t(f'<p class="small"><b>Next {e(SHORT[k])} date:</b> {e(up["event"])}, {e(up["when"])}.</p>', f'<p class="small"><b>अगली {e(SHORT[k])} तिथि:</b> {e(up["when"])}' + (' (अनुमानित)' if not firm(up) else '') + '।</p>')) if up else ''
        guide = f'/hi/{SLUG[k]}/' if hi and SLUG[k] in HI_SLUGS else f'/{SLUG[k]}/'
        body = (f'<section><div class="wrap stack mk-start" style="max-width:1200px"><div id="mock" data-src="/assets/mocks/{m["slug"]}.json" data-id="{m["slug"]}">'
                f'<div class="stack" style="max-width:820px"><div><p class="eyebrow">' + t('Free timed mock test', 'मुफ़्त टाइम्ड मॉक टेस्ट') + f' · {e(SHORT[k])}</p><h1'+(f' lang="{m["lang"]}"' if m.get("lang") else '')+f'>{e(m["title"])}</h1>'
                + (f'<p class="lead">{nq} questions · {mk(maxm)} marks · {m["mins"]} minutes. {e(m["setting"])}</p>' if not hi else f'<p class="lead">{nq} प्रश्न · {mk(maxm)} अंक · {m["mins"]} मिनट। {e(m.get("setting_hi") or m["setting"])}</p>') + f'{when}{twin_h}' + start_row(t('Start the test', 'टेस्ट शुरू करें'), t(f'The {m["mins"]} minute timer starts when you press it.', f'दबाते ही {m["mins"]} मिनट का टाइमर चालू हो जाता है।')) + '</div>'
                + ((f'<div class="panel"><h2>Test pattern</h2><div class="tw"><table><thead><tr><th>Section</th><th>Questions</th><th>Marks</th>' + ('<th>Time</th>' if m['sectional'] else '') +
                f'</tr></thead><tbody>{rows}</tbody></table></div><p style="margin-top:8px"><b>Marking:</b> {e(marking)}</p></div>'
                '<div class="panel"><h2>Instructions</h2><ul>'
                '<li>The timer starts when you press <b>Start the test</b>. The test submits itself when the time runs out.</li>'
                + ('<li>Each section has its own time limit. When it ends you move to the next section and cannot return, just as in the real exam.</li>' if m['sectional'] else '<li>You can move between sections and questions in any order using the section tabs and the question palette.</li>') +
                '<li><b>Save &amp; next</b> saves your answer; <b>Mark for review &amp; next</b> flags a question to revisit. Answered questions that are marked for review are still evaluated.</li>'
                '<li>Your progress is saved on this device, so you can resume if the page closes. Nothing is sent to a server.</li>'
                '<li>After you submit you get your score, section-wise accuracy and time, and a full solution for every question with a link to the study material.</li></ul>'
                '<div class="btns" style="margin-top:12px"><button class="btn alt mk-go" type="button">Start the test</button>'
                + (f'<a class="btn ghost" href="/model-papers/{m["slug"]}/">Read the paper with answers</a>' if m.get('model') else '') +
                f'<a class="btn ghost" href="/{SLUG[k]}/">{e(SHORT[k])} exam guide</a>' + (f'<a class="btn ghost" href="{BOOKS[k]}">Study material</a>' if k in BOOKS else '') + '</div>'
                '</div>' + FOC.siblings(k, m['slug'], globals()) + covers +
                '<p class="small muted">All questions are original, written for A2Z Prep in the style and level of the real exam. They are not copied from past papers.</p></div>') if not hi else (
                f'<div class="panel"><h2>टेस्ट पैटर्न</h2><div class="tw"><table><thead><tr><th>खंड</th><th>प्रश्न</th><th>अंक</th>' + ('<th>समय</th>' if m['sectional'] else '') +
                f'</tr></thead><tbody>{rows}</tbody></table></div><p style="margin-top:8px"><b>अंक योजना:</b> {e(marking)}</p></div>'
                '<div class="panel"><h2>निर्देश</h2><ul>'
                '<li><b>टेस्ट शुरू करें</b> दबाते ही टाइमर चालू हो जाता है। समय खत्म होने पर टेस्ट अपने आप सबमिट हो जाता है।</li>'
                + ('<li>हर खंड की अपनी समय-सीमा है। समय खत्म होने पर आप अगले खंड में चले जाते हैं और असली परीक्षा की तरह वापस नहीं आ सकते।</li>' if m['sectional'] else '<li>खंड टैब और प्रश्न पैलेट से आप किसी भी क्रम में खंडों और प्रश्नों के बीच जा सकते हैं।</li>') +
                '<li><b>सेव करें और आगे</b> आपका उत्तर सेव करता है; <b>रिव्यू के लिए चिह्नित करें और आगे</b> प्रश्न को दोबारा देखने के लिए चिह्नित करता है। जिन प्रश्नों का उत्तर दिया गया है और जो चिह्नित हैं, वे भी जाँचे जाते हैं।</li>'
                '<li>आपकी प्रगति इसी डिवाइस पर सेव रहती है, इसलिए पेज बंद होने पर भी आप वहीं से जारी रख सकते हैं।</li>'
                '<li>सबमिट करने के बाद आपको स्कोर, खंडवार सटीकता और समय, और हर प्रश्न का पूरा हल स्टडी मटेरियल के लिंक के साथ मिलता है।</li></ul>'
                '<div class="btns" style="margin-top:12px"><button class="btn alt mk-go" type="button">टेस्ट शुरू करें</button>'
                f'<a class="btn ghost" href="{guide}">{e(SHORT[k])} परीक्षा गाइड</a>' + (f'<a class="btn ghost" href="{BOOKS[k]}">स्टडी मटेरियल</a>' if k in BOOKS else '') + '</div>'
                '</div>' + covers +
                '<p class="small muted">सभी प्रश्न मौलिक हैं, जो A2Z Prep के लिए असली परीक्षा की शैली और स्तर पर लिखे गए हैं। ये पिछले प्रश्नपत्रों से कॉपी नहीं किए गए हैं।</p></div>'))
                + '</div></div></section><script src="/assets/mock.js" defer></script>')
        path = f'/mock-tests/{m["slug"]}/'
        write(path, page(path, FOC.MOCK_TITLE[m['slug']] + ' | A2Z Prep' if m['slug'] in FOC.MOCK_TITLE else f'{m["title"]} (' + t('Free, Timed', 'मुफ़्त, टाइम्ड') + ') | A2Z Prep',
                         t(f'Free {m["title"]}: {nq} original questions, {m["mins"]} minutes, real exam marking, instant score, section-wise analysis and full solutions.',
                           f'मुफ़्त {m["title"]}: {nq} मौलिक प्रश्न, {m["mins"]} मिनट, असली परीक्षा जैसी अंक योजना, तुरंत स्कोर, खंडवार विश्लेषण और हर प्रश्न का पूरा हल।'),
                         body, crumbs=[('/', 'Home'), ('/mock-tests/', 'Mock tests'), (path, m['title'])], nav='/mock-tests/', lang=m.get('lang')).replace(
                  lang_switch(path), (f'<a class="lswitch" href="/mock-tests/{twin[0]["slug"]}/" lang="en" title="English">EN</a>' if hi else f'<a class="lswitch" href="/mock-tests/{twin[0]["slug"]}/" lang="hi" title="हिंदी में">हि</a>') if twin else ('<a class="lswitch" href="/mock-tests/" lang="en" title="English">EN</a>' if hi else lang_switch(path)), 1).replace('<link rel="canonical"', '<meta name="robots" content="noindex,follow"><link rel="canonical"', 1 if m.get('model') else 0))
        cards.setdefault(k, []).append((path, m, nq, maxm))
    for k in cards:
        one = {c[0]: c for c in cards[k]}   # a test entered twice is listed once
        cards[k] = sorted(one.values(), key=lambda c: mock_rank(c[1]['title']))
    order = sorted(cards, key=lambda k: upc_by[k]['d'] if k in upc_by else '9999')
    def fold(c, what, n=4): return ''.join(c) + '</div>' if len(c) <= n + 1 else ''.join(c[:n]) + f'</div><details class="mk-more"><summary>Show {len(c) - n} more {what}</summary><div class="mk-list">{"".join(c[n:])}</div></details>'
    html_ = ''
    for k in order:
        up = upc_by.get(k)
        ups = upc_all.get(k, [])[:3]
        nxt = (('<p class="small muted">Coming up: ' + ' · '.join(f'{e(u["event"])}, {e(u["when"])}' for u in ups) + '</p>') if len(ups) > 1
               else (f'<p class="small muted">Next: {e(up["event"])}, {e(up["when"])}</p>' if up else ''))
        html_ += (f'<div class="panel" id="{k.lower()}"><h2>{e(SHORT[k])}</h2>' + nxt + (f'<p class="small">{MOCK_NOTE[k]}</p>' if k in MOCK_NOTE else '')
                  + (lambda L: '<p class="small">State general knowledge practice: ' + ' · '.join(f'<a href="/mock-tests/{x["slug"]}/">{e(x["title"])}</a>' for x in L) + '</p>' if L else '')([x for x in MODEL_PAPERS if 'gk-practice-set' in x['slug'] and k in (x.get('also') or [])])
                  + '<div class="mk-list" style="margin-top:10px">'
                  + fold([f'<div class="mk-card"><b>{e(m["title"])}</b> ' + (f'<span class="small">For: {e(m["stage"])}</span>' if m.get('stage') else '') + f'<span class="small muted">{nq} questions · {"%g" % maxm} marks · {m["mins"]} minutes' + (' · sectional timing' if m['sectional'] else '') + f'</span><a class="btn" href="{p}" aria-label="Take the test: {e(m["title"])}">Start</a></div>' for p, m, nq, maxm in cards[k]], 'tests')
                  + '</div>')
    soon = ['Air Force Agniveer', 'Army Agniveer', 'Navy Agniveer', 'Kerala PSC LDC', 'RRB Technician', 'Delhi Police', 'CUET UG', 'UPSC CSAT', 'CLAT', 'CAT']
    body = ('<section><div class="wrap stack" style="max-width:1000px"><div><p class="eyebrow">Free · timed · real exam pattern</p><h1>Free Mock Tests</h1>'
            '<p class="lead">Full-length timed mock tests set exactly to each exam\'s pattern: the same number of questions, time, section timing and negative marking. '
            'You get your score, section-wise accuracy and time, and a full solution for every question. No sign-in needed. If you sign in free with Google, your scores are saved to your account and My preparation shows your performance and where to focus for your exam.</p></div>'
            + html_ + short_tests_hub() +
            '<div class="panel"><h2>Coming next</h2><p class="small muted">Mock tests are being added in order of exam dates.</p><div class="chips" style="margin-top:8px">'
            + ''.join(f'<span class="chip">{e(x)}</span>' for x in soon) + '</div></div>'
            '<div class="panel"><h2>Also free</h2><p><a href="/practice/">Topic-wise practice questions</a> · <a href="/study-material/">Study material</a> · <a href="/upcoming-exams/">Upcoming exams</a></p></div></div></section>')
    write('/mock-tests/', page('/mock-tests/', 'Free Mock Tests 2026–27: Timed, Real Exam Pattern | A2Z Prep',
                               'Free full-length timed mock tests for UGC NET, CTET, RRB NTPC, IBPS Clerk and more, set to the real exam pattern with negative marking, instant score and solutions.',
                               body, crumbs=[('/', 'Home'), ('/mock-tests/', 'Mock tests')], nav='/mock-tests/'))


# ---------------------------------------------------------------- SHORT PRACTICE TESTS (tools/practice_tests.json)
# Mini-mocks, 25-question practice sets and 10-question sectional drills from the A2Z Prep expansion delta. Every question
# is a live question from tools/data.json, so keys and explanations match the practice pages. These are not full-length mocks.
SHORT_TYPES = {'mini_mock': ('mini-mock', 'Mini-mock'), 'mock_set': ('practice-set', '25-question practice set'), 'sectional': ('sectional-drill', '10-question sectional drill')}
_QBY = {q['id']: q for q in Q}
SHORT_TESTS = []
for _t in json.load(open(os.path.join(TOOLS, 'practice_tests.json'), encoding='utf-8'))['tests']:
    assert all(i in _QBY for i in _t['ids']), ('short test refers to a missing question', _t['src'])
    assert len(set(_t['ids'])) == len(_t['ids']), ('short test repeats a question', _t['src'])
    _num = re.findall(r'\d+', _t['title'])[-1]
    SHORT_TESTS.append(dict(_t, slug=f"{SLUG[_t['code']]}-{SHORT_TYPES[_t['type']][0]}-{_num}"))
assert len({_t['slug'] for _t in SHORT_TESTS}) == len(SHORT_TESTS), 'duplicate short test slug'


def short_tests_list(k):
    ts = [t for t in SHORT_TESTS if t['code'] == k]
    return ''.join(f'<div class="mk-card"><b>{e(t["title"])}</b> <span class="small muted">{SHORT_TYPES[t["type"]][1]} · {len(t["ids"])} questions · {t["mins"]} minutes</span>'
                   f'<a class="btn" href="/mock-tests/{t["slug"]}/">Take the test</a></div>' for t in ts)


def short_tests_panel(k):
    if not any(t['code'] == k for t in SHORT_TESTS):
        return ''
    return (f'<div class="panel" style="margin-top:24px"><h2>Short {e(SHORT[k])} practice tests</h2><p class="muted small" style="margin-top:4px">'
            'Timed sets of questions from this page. They are short practice tests, not full-length mocks of the exam pattern.</p>'
            f'<div class="mk-list" style="margin-top:10px">{short_tests_list(k)}</div></div>')


def short_tests_hub():
    ks = [k for k in ORDER if any(t['code'] == k for t in SHORT_TESTS)]
    if not ks:
        return ''
    return ('<div class="panel" id="short-tests"><h2>Short practice tests for UPSC and state PSC exams</h2><p class="small muted">Mini-mocks, 25-question practice sets and 10-question sectional drills. '
            'They are timed practice, not full-length mocks of the exam pattern.</p>'
            + ''.join(f'<h3 style="margin-top:14px">{e(SHORT[k])}</h3><div class="mk-list" style="margin-top:8px">{short_tests_list(k)}</div>' for k in ks) + '</div>')


def build_short_tests():
    for t in SHORT_TESTS:
        k = t['code']
        qs = [_QBY[i] for i in t['ids']]
        out = []
        for q in qs:
            d = {'q': _mhtml(q['q']), 'o': [_mhtml(x) for x in q['o']], 'a': q['a'], 'e': _mhtml(q['m'])}
            if mixable(q['o'], q['m']): d['m'] = 1
            out.append(d)
        data = {'id': t['slug'], 'title': t['title'], 'mins': t['mins'], 'sectional': False,
                'sections': [{'name': 'Questions', 'marks': 1, 'neg': 0, 'mins': None, 'qs': out}], 'passages': [],
                'qual': None, 'book': BOOKS.get(k), 'skip': None, 'code': k, 'lang': None, 'plan': f"/tools/study-planner/#exam={k}" if k in PLAN else None}
        open(os.path.join(ROOT, 'assets', 'mocks', t['slug'] + '.json'), 'w', encoding='utf-8').write(json.dumps(data, ensure_ascii=False, separators=(',', ':')))
        kind = SHORT_TYPES[t['type']][1]
        path = f'/mock-tests/{t["slug"]}/'
        body = (f'<section><div class="wrap stack mk-start" style="max-width:1200px"><div id="mock" data-src="/assets/mocks/{t["slug"]}.json" data-id="{t["slug"]}">'
                f'<div class="stack" style="max-width:820px"><div><p class="eyebrow">Free timed practice test · {e(SHORT[k])}</p><h1>{e(t["title"])}</h1>'
                f'<p class="lead">{kind}: {len(qs)} questions · {len(qs)} marks · {t["mins"]} minutes. This is a short practice test, not a full-length mock of the {e(SHORT[k])} pattern.</p>' + start_row('Start the test', f'The {t["mins"]} minute timer starts when you press it.') + '</div>'
                '<div class="panel"><h2>Instructions</h2><ul>'
                '<li>The timer starts when you press <b>Start the test</b>. The test submits itself when the time runs out.</li>'
                '<li>Each question carries 1 mark. There is no negative marking in this practice test.</li>'
                '<li>Your progress is saved on this device, so you can resume if the page closes.</li>'
                '<li>After you submit you get your score and a full solution for every question.</li></ul>'
                '<div class="btns" style="margin-top:12px"><button class="btn alt mk-go" type="button">Start the test</button>'
                f'<a class="btn ghost" href="{prac_url(k)}">All {e(SHORT[k])} practice questions</a><a class="btn ghost" href="/{SLUG[k]}/">{e(SHORT[k])} exam guide</a></div>'
                '</div>'
                '<p class="small muted">All questions are original practice questions written for A2Z Prep. They are not previous-year questions.</p></div>'
                '</div></div></section><script src="/assets/mock.js" defer></script>')
        write(path, page(path, f'{t["title"]} (Free, Timed) | A2Z Prep',
                         f'Free {t["title"]}: {len(qs)} original questions, {t["mins"]} minutes, instant score and full solutions. A short practice test for {SHORT[k]}.',
                         body, crumbs=[('/', 'Home'), ('/mock-tests/', 'Mock tests'), (path, t['title'])], nav='/mock-tests/'))


KIDS = [('/kids/', 'index.html'), ('/kids/class-1-maths/', 'class-1-maths.html')]


def build_kids():
    """Kids section: hand-written pages in tools/kids/ plus game pages generated from tools/kids/shell.html, the shared engine and one skills file each."""
    import hashlib, importlib.util
    KD = os.path.join(TOOLS, 'kids')
    rd = lambda f: open(os.path.join(KD, f), encoding='utf-8').read()
    def head(path, title):
        return (f'<link rel="canonical" href="{SITE}{path}">\n<meta property="og:title" content="{title}">\n'
                f'<meta property="og:url" content="{SITE}{path}">\n<meta property="og:type" content="website">\n'
                f'<link rel="icon" href="/favicon.png" type="image/png">\n{GTAG}')
    def kshare(path, h):
        m = re.search(r'<title>(.*?)</title>', h, re.S); t = html_lib.unescape(m.group(1)).replace(' | A2Z Prep', '').strip() if m else 'A2Z Prep Kids'
        url, url_tg = (f'{SITE}{path}?utm_source={x}&utm_medium=social&utm_campaign=kids' for x in ('whatsapp', 'telegram'))  # medium 'social' is one Google Analytics knows; any other word lands in Unassigned
        msg = urllib.parse.quote(f'Fun free learning game for kids: {t} on A2Z Prep {url}')
        tg = f'https://t.me/share/url?url={urllib.parse.quote(url_tg)}&text={urllib.parse.quote("Fun free learning game for kids: " + t)}'
        need = urllib.parse.quote(f'More kids games: {t}'[:80])
        st = 'display:inline-block;padding:10px 16px;border-radius:12px;font-weight:700;text-decoration:none;margin:4px'
        return (f'<section style="max-width:760px;margin:24px auto;padding:16px;border-radius:16px;background:#f3f0ff;font-family:system-ui,sans-serif;text-align:center">'
                f'<p style="margin:0 0 8px;font-weight:700">Enjoyed this? Share it with other parents and friends.</p>'
                f'<a style="{st};background:#25d366;color:#fff" target="_blank" rel="noopener" href="https://wa.me/?text={msg}">WhatsApp</a>'
                f'<a style="{st};background:#229ed9;color:#fff" target="_blank" rel="noopener" href="{tg}">Telegram</a>'
                f'<p style="margin:12px 0 6px">Want more games on this topic? Send us a request and we aim to add it within 24 hours.</p>'
                f'<a style="{st};background:#fff;color:#2b3a8c;border:1px solid #c9cde0" href="/request/#from={urllib.parse.quote(path)}&amp;need={need}">Request more games</a>'
                f'<a style="{st};background:#fff;color:#2b3a8c;border:1px solid #c9cde0" target="_blank" rel="noopener" href="{IG_URL}">Message @a2zprep.in</a></section>')
    def about(path, h):
        """A short, readable description of the game for parents, teachers and search engines (the game itself is interactive)."""
        t = re.search(r'<title>(.*?)</title>', h, re.S); d = re.search(r'<meta name="description" content="([^"]*)"', h)
        t = html_lib.unescape(t.group(1)).replace(' | A2Z Prep Kids', '').replace(' | A2Z Prep', '').strip() if t else 'A2Z Prep Kids'
        d = html_lib.unescape(d.group(1)) if d else ''
        cm = re.search(r'[Cc]lass (\d+)', t + ' ' + path); cls = cm.group(1) if cm else None
        subj = 'science' if 'science' in (path + t).lower() else ('mathematics' if 'math' in (path + t).lower() else 'learning')
        return (f'<section class="kabout" style="max-width:760px;margin:28px auto;padding:0 16px;font:15px/1.6 system-ui,sans-serif;color:#334">'
                f'<h2 style="font-size:1.1rem">About this game: {html.escape(t)}</h2><p>{html.escape(d)}</p>'
                f'<p>The game follows the NCERT{" Class " + cls if cls else ""} {subj} syllabus. Children answer one short question at a time and get a hint or an explanation when they need it, '
                f'so they learn by doing rather than by memorising. '
                f'It is free, has no sign-up, and works on phones, tablets and computers.</p>'
                f'<p><b>For parents and teachers:</b> 10 to 15 minutes a day is enough. Sit with younger children for the first few rounds, talk about the wrong answers, '
                f'and link the questions to things at home: counting fruit, measuring a table, watching plants grow.</p>'
                f'<p><a href="/kids/">All Class 1 to 5 games</a> · <a href="/school/">Class 6 to 12 study material</a></p></section>')

    def put(path, h):
        if '</body>' in h and 'kabout' not in h:
            h = h.replace('</body>', about(path, h) + '</body>', 1)
        if '</body>' in h and 'Request more games' not in h:
            h = h.replace('</body>', kshare(path, h) + '</body>', 1)
        out = os.path.join(ROOT, path.strip('/')); os.makedirs(out, exist_ok=True)
        open(os.path.join(out, 'index.html'), 'w', encoding='utf-8').write(h); PAGES.append(path)
    os.makedirs(os.path.join(ROOT, 'kids'), exist_ok=True)
    for f in ('kids.css', 'kids.js'):
        shutil.copy(os.path.join(KD, f), os.path.join(ROOT, 'kids', f))
    ver = hashlib.md5((rd('kids.css') + rd('kids.js')).encode()).hexdigest()[:8]
    for path, src in KIDS:
        h = rd(src); title = re.search(r'<title>(.*?)</title>', h).group(1)
        put(path, h.replace('<!--HEAD-->', head(path, title)))
    spec = importlib.util.spec_from_file_location('kidpages', os.path.join(KD, 'pages.py')); kp = importlib.util.module_from_spec(spec); spec.loader.exec_module(kp)
    shell, kh = rd('shell.html'), rd('kh.js')
    for p in kp.PAGES:
        path = f"/kids/{p['slug']}/"
        other = [q for q in kp.PAGES if q['cls'] == p['cls'] and q['sub'] != p['sub']] or ([{'slug': 'class-1-maths', 'sub': 'Maths'}] if p['cls'] == 1 else [])
        links = ''.join(f'<a href="/kids/{q["slug"]}/">Class {p["cls"]} {q["sub"]}</a> · ' for q in other) + '<a href="/kids/">All classes</a>'
        h = shell
        for k, v in {'{TITLE}': html.escape(p['title']), '{DESC}': html.escape(p['desc']), '{H1}': p['h1'], '{SUB}': p['subline'], '{HELLO}': p['hello'],
                     '{COVERS}': f"<p>{p['covers']}</p>", '{OTHER}': links, '{VER}': ver, '{SKILLS}': kh + '\n' + rd('skills/' + p['js'] + '.js')}.items():
            h = h.replace(k, v)
        put(path, h.replace('<!--HEAD-->', head(path, html.escape(p['title']))))
    # Class 5 learning games for every NCERT and Kerala SCERT chapter: tools/kids/k5pages.py, data in tools/kids/c5/
    for f in ('k5.css', 'k5.js'):
        shutil.copy(os.path.join(KD, f), os.path.join(ROOT, 'kids', f))
    k5v = hashlib.md5((rd('kids.css') + rd('k5.css') + rd('k5.js')).encode()).hexdigest()[:8]
    spec = importlib.util.spec_from_file_location('k5pages', os.path.join(KD, 'k5pages.py')); k5 = importlib.util.module_from_spec(spec); spec.loader.exec_module(k5)
    for path, h in k5.pages(os.path.join(KD, 'c5'), k5v):
        put(path, h.replace('<!--HEAD-->', head(path, re.search(r'<title>(.*?)</title>', h).group(1))))


# ---------------------------------------------------------------- LATEST JOBS + CURRENT AFFAIRS
def _dnice(iso):
    d = _dt.date.fromisoformat(iso)
    return f'{d.day} {d.strftime("%b %Y")}'


def model_links(k, sep=' · '):
    """Links to an exam's model papers (read with answers, and as a timed test)."""
    return sep.join(f'<a href="/model-papers/{m["slug"]}/">{e(m["title"])}</a>' for m in MODEL_OF.get(k, []))


MP_REPEAT = 0.7   # a model paper whose questions are mostly printed on another model paper already stays out of search


def _mp_repeats():
    """Slugs of model papers that mostly repeat questions printed on an earlier paper (full papers before question banks
    and practice sets, paper 1 before paper 2). Students still find them on the site; Google is shown the first copy."""
    ms = list({x['slug']: x for v in MODEL_OF.values() for x in v}.values())
    def order(m):
        n = re.search(r'-(\d+)$', m['slug'])
        return ('question-bank' in m['slug'] or 'practice-set' in m['slug'], int(n.group(1)) if n else 0, m['slug'])
    seen, out = set(), set()
    for m in sorted(ms, key=order):
        ks = [same_key(q['q']) for sec in m['sections'] for q in _parse_pool(sec[1])[0]]
        if ks and sum(k in seen for k in ks) / len(ks) >= MP_REPEAT:
            out.add(m['slug'])
        seen.update(ks)
    return out


_TBT = {}


def _qo_key(q):
    return same_key(q['q']), tuple(sorted(same_key(o) for o in q['o']))


def _topic_by_text():
    """(question, options) of every bank question -> its topic page; a text that sits on two topics is left out."""
    if not _TBT:
        for q in Q:
            sl = TOPIC_OF_Q.get(q['id'])
            if sl:
                k = _qo_key(q); _TBT[k] = sl if _TBT.get(k, sl) == sl else None
    return _TBT


def build_model_papers():
    """Model papers: A2Z Prep's own full papers on the official pattern, printed with answers (the timed version is in build_mocks)."""
    hub = {}
    rpt = _mp_repeats()
    topic_notes()   # fills NOTE_TOPIC: notes page -> topic page, the main home of the questions on that topic
    for m in {x['slug']: x for v in MODEL_OF.values() for x in v}.values():
        k, slug = m['code'], m['slug']
        path = f'/model-papers/{slug}/'
        letters = 'ABCDE'
        parts, key, n, toc = '', [], 0, ''
        for si, (name, pool, marks, neg, smins) in enumerate(m['sections']):
            qs, ps = _parse_pool(pool)
            arts, shown, cur, akey = '', set(), None, []
            stp = Counter()
            for qi, q in enumerate(qs):
                n += 1
                qid = f'mp-{slug}-{n}'
                opts = ''.join(f'<li><button class="opt" type="button"><span class="k">{letters[i]}</span>{_mhtml(o)}</button></li>' for i, o in enumerate(q['o']))
                rev = ''
                tsl = _topic_by_text().get(_qo_key(q))
                if tsl and not (q['r'] and q['r'] in STUDY['by_head']):   # question from the bank without a notes tag
                    stp[tsl] += 1
                    rev = f'<p class="small" style="margin-top:6px">Practise: <a href="{TOPIC[tsl]["url"]}">{e(TOPIC[tsl]["name"])} questions</a></p>'
                if q['r'] and q['r'] in STUDY['by_head']:
                    rev = f'<p class="small" style="margin-top:6px">Revise: <a href="{STUDY["by_head"][q["r"]]}">{e(q["r"])}</a>'
                    tsl = tsl or NOTE_TOPIC.get(STUDY['by_head'][q['r']])
                    if tsl:
                        stp[tsl] += 1
                        rev += f' · Practise: <a href="{TOPIC[tsl]["url"]}">{e(TOPIC[tsl]["name"])} questions</a>'
                    rev += '</p>'
                art = (f'<article class="q" id="{qid}" data-a="{q["a"]}"><p class="qtext"><span class="qno">Q{n}.</span>{_mhtml(q["q"])}</p>'
                       f'<ol class="opts">{opts}</ol><details class="sol"><summary>Show answer and explanation</summary>'
                       f'<p class="ans">Answer: {"%.8g" % q["n"] if "n" in q else letters[q["a"]] + ". " + _mhtml(q["o"][q["a"]])}</p><div class="blk s"><h4>Explanation</h4><p>{_mhtml(q["e"])}</p></div>{rev}</details></article>')
                p = q.get('p')
                if p is not None and p not in shown:
                    if cur is not None: arts += '</div>'
                    shown.add(p); cur = p
                    arts += f'<div class="setwrap"><div class="passage">{_mhtml(ps[p])}</div>'
                elif p is None and cur is not None:
                    arts += '</div>'; cur = None
                arts += art
                akey.append(f'<span><b>{n}</b> {"%.6g" % q["n"] if "n" in q else letters[q["a"]]}</span>')
            if cur is not None: arts += '</div>'
            sid = f's{si + 1}'
            toc += f'<a href="#{sid}">{e(name)}</a>'
            nq = len(qs)
            parts += (f'<section class="mpsec" id="{sid}" style="scroll-margin-top:90px"><h2>{e(name)}</h2><p class="small muted">{nq} questions · {"%g" % round(nq * marks, 2)} marks'
                      + (f' · {smins} minutes' if smins else '') + '</p><div class="mpq">' + arts + '</div>'
                      + ('<div class="panel" style="margin-top:14px"><h3>Practise more from this section</h3><div class="chips" style="margin-top:8px">'
                         + ''.join(f'<a class="chip" href="{TOPIC[t]["url"]}">{e(TOPIC[t]["name"])} ({len(TOPIC[t]["qs"])} questions)</a>' for t, _ in stp.most_common(8)) + '</div></div>' if stp else '') + '</section>')
            key.append(f'<h3 style="margin-top:10px">{e(name)}</h3><p class="mpkey">{" ".join(akey)}</p>')
        maxm = round(sum(len(_parse_pool(x[1])[0]) * x[2] for x in m['sections']), 2)
        others = [x for x in MOCKS if x['code'] == k and not x.get('model') and not x.get('lang') and all(os.path.exists(os.path.join(TOOLS, 'mocks', y[1] + '.txt')) for y in x['sections'])]
        more = ''.join(f'<a class="chip" href="/mock-tests/{x["slug"]}/">{e(x["title"])}</a>' for x in others)
        body = (f'<section><div class="wrap stack" style="max-width:860px"><div><p class="eyebrow">{"Practice set" if "practice-set" in slug else "Model paper"} with answers · {e(SHORT[k])}</p><h1>{e(m["title"])}</h1>'
                f'<p class="lead">{n} questions · {"%g" % maxm} marks · {m["mins"]} minutes. Every question has its answer and a worked explanation. {"Work out the answer, then open it to check." if any("numerical answer" in x_[0] for x_ in m["sections"]) else "Tap an option to check it."}</p>'
                f'<p class="mpnote small" style="margin-top:6px"><b>{e(_PSNOTE if "practice-set" in slug else _MPNOTE.replace("official", "reported") if k in REPORTED else _MPNOTE)}</b> {e(m["setting"].replace(_PSNOTE, "").strip()) if "practice-set" in slug and m.get("r4") else m["setting"].replace(_MPNOTE.replace("official", "reported"), "").strip() if k in REPORTED else "We wrote this full paper for extra practice, on the sections, marks and time of the real exam." if m.get("r4") else e(SHORT[k]) + " does not publish its past papers openly, so we wrote this full paper to the same sections, number of questions, marks and level."}</p>'
                f'<div class="btns" style="margin-top:12px"><a class="btn alt" href="/mock-tests/{slug}/">Take it as a timed test</a><a class="btn ghost" href="/{SLUG[k]}/syllabus/">{e(SHORT[k])} syllabus and pattern</a><a class="btn ghost" href="/{SLUG[k]}/">{e(SHORT[k])} exam guide</a></div></div>'
                f'<nav class="ctoc ljtoc" aria-label="Sections">{toc}<a href="#key">Answer key</a></nav>'
                + parts +
                f'<div class="panel" id="key" style="scroll-margin-top:90px"><h2>Answer key</h2>{"".join(key)}</div>'
                + (f'<div class="panel"><h2>More {e(SHORT[k])} practice</h2><div class="chips" style="margin-top:8px">{more}' + (f'<a class="chip" href="{prac_url(k)}">Practice questions</a>' if qcount(k) else '') + (f'<a class="chip" href="{BOOKS[k]}">Study material</a>' if k in BOOKS else '') + '</div></div>')
                + SCORE + '</div></section>')
        desc = f'Free {m["title"]} with answers and explanations: {n} original questions{"" if "practice-set" in slug else f" set to the official {SHORT[k]} pattern"}, {m["mins"]} minutes. Read it or take it as a timed test.'
        h_ = page(path, f'{m["title"]} with Answers | A2Z Prep', desc, body,
                  crumbs=[('/', 'Home'), ('/previous-year-papers/', 'Previous papers'), ('/model-papers/', 'Model papers'), (path, m['title'])], nav='/previous-year-papers/')
        write(path, _noindex(h_) if slug in rpt else h_)
        hub.setdefault(up_sec(k), []).append((m, n, maxm))
    cards = ''
    for key_, name in UPSEC:
        if key_ not in hub:
            continue
        cards += f'<h2 style="margin-top:8px">{e(name)}</h2><div class="mk-list">' + ''.join(
            f'<div class="mk-card"><b>{e(m["title"])}</b> <span class="small muted">{n} questions · {"%g" % mx} marks · {m["mins"]} minutes</span>'
            f'<span class="btns"><a class="btn" href="/model-papers/{m["slug"]}/">Read with answers</a><a class="btn ghost" href="/mock-tests/{m["slug"]}/">Timed test</a></span></div>'
            for m, n, mx in hub[key_]) + '</div>'
    total = sum(n for v in hub.values() for _, n, _ in v)
    body = (f'<section><div class="wrap stack" style="max-width:1000px"><div><p class="eyebrow">Model papers</p><h1>Model Papers with Answers: SSC, Railway and Bank Exams (2026 Pattern)</h1>'
            f'<p class="lead">SSC and RRB show their past papers only to candidates who log in, and IBPS and SBI do not publish theirs at all. So we wrote our own full papers, {total} questions in all, '
            'set to each exam\'s official sections, number of questions, marks, timing and negative marking. Every question has its answer and a worked explanation.</p>'
            f'<p class="mpnote small" style="margin-top:6px"><b>These are original model papers by A2Z Prep on the official pattern. They are not previous-year papers.</b></p></div>'
            + cards +
            '<div class="panel"><h2>Official past papers</h2><p>For exams whose bodies publish their papers, such as UPSC, CTET and Kerala PSC, see <a href="/previous-year-papers/">previous year papers</a>.</p></div></div></section>')
    write('/model-papers/', page('/model-papers/', 'Model Papers with Answers: SSC CGL, CHSL, MTS, GD, RRB NTPC, Group D, IBPS, SBI | A2Z Prep',
                                 'Free model papers with answers and explanations for SSC CGL, CHSL, MTS, GD, RRB NTPC, Group D, IBPS PO, IBPS Clerk, SBI PO and SBI Clerk, set to the official 2026 pattern.',
                                 body, crumbs=[('/', 'Home'), ('/previous-year-papers/', 'Previous papers'), ('/model-papers/', 'Model papers')], nav='/previous-year-papers/'))


def build_pyq():
    """Previous year papers hub: every exam's past-paper links, grouped by sector, with mock/study/practice links."""
    groups = {}
    for k in ALLX:
        if G.get(k, {}).get('papers') or G.get(k, {}).get('papersNote'):
            groups.setdefault(up_sec(k), []).append(k)
    toc, secs = '', ''
    for key, name in UPSEC:
        ks = groups.get(key)
        if not ks:
            continue
        toc += f'<a href="#{key}">{e(name)}</a>'
        cards = ''
        for k in ks:
            li = ''.join(f'<li><a href="{e(u)}" rel="nofollow noopener" target="_blank">{e(t)}</a></li>' for t, u in G[k]['papers'])
            extra = (f'<a href="{prac_url(k)}">✍️ Practice questions</a>' if qcount(k) else '') + (f'<a href="/{SLUG[k]}/{UPD_SLUG}/">📊 Cut-off and result</a>' if k in UPD else '')
            pl = prep_links(k)
            pl = pl.replace('</span>', extra + '</span>') if pl else (f'<span class="plinks">{extra}</span>' if extra else '')
            nt = G[k].get('papersNote')
            mp = f'<p class="small"><b>Model papers with answers:</b> {model_links(k)}</p>' if k in MODEL_OF else ''
            cards += f'<div class="panel pyq" id="p-{SLUG[k]}"><h3><a href="{pyq_url(k)}">{e(SHORT[k])} previous papers</a></h3>' + (f'<ul class="clean">{li}</ul>' if li else '') + (f'<p class="small muted">{e(nt)}</p>' if nt else '') + f'{mp}<p class="small"><a href="{pyq_url(k)}"><b>Full {e(SHORT[k])} papers guide →</b></a></p>{pl}</div>'
        secs += f'<section class="pyqsec" id="{key}"><h2>{e(name)}</h2><div class="pyqgrid">{cards}</div></section>'
    n = sum(len(v) for v in groups.values())
    body = f"""<section><div class="wrap stack"><div><p class="eyebrow">Previous year papers</p><h1>Official Previous Year Question Papers: Where to Find Them for {n} Exams</h1>
<p class="lead">Past papers are the best guide to what an exam really asks. Every link below goes to the exam body's own website. Where an exam body does not publish its papers, we say so. For SSC, RRB, IBPS and SBI exams we have written our own <a href="/model-papers/">model papers with answers</a> on the official pattern; they are original papers, not previous-year papers.</p>
<div class="btns" style="margin-top:10px"><a class="btn" href="/model-papers/">Model papers with answers</a><a class="btn ghost" href="/tools/score-calculator/">Score calculator</a><a class="btn ghost" href="/mock-tests/">All free mock tests</a><a class="btn ghost" href="/cut-off/">Previous cut-offs</a><a class="btn ghost" href="/exam-analysis/">Exam analysis</a></div></div>
<nav class="ctoc ljtoc" aria-label="Sectors">{toc}</nav>
{secs}
<div class="panel"><h2>How to use previous papers</h2><ol class="clean" style="margin-top:8px"><li>Solve one full paper in the real time limit, without breaks.</li><li>Mark each question by topic and see which topics repeat every year.</li><li>Revise those topics first from the free study material.</li><li>Take a fresh full mock a week later and compare your score with the last cut-off.</li></ol></div>
<p class="muted small">Links open the exam bodies' official pages. Papers that coaching sites post for exams such as SSC, RRB, IBPS and SBI are rebuilt from memory, so they are not listed here.</p>
</div></section>"""
    write('/previous-year-papers/', page('/previous-year-papers/', 'Previous Year Question Papers: SSC, Railway, Bank, UPSC, NEET, JEE and More | A2Z Prep',
                                         f'Previous year question papers for {n} government job and entrance exams, grouped by sector, with free mock tests, study material, practice questions and cut-offs for each exam.',
                                         body, crumbs=[('/', 'Home'), ('/previous-year-papers/', 'Previous year papers')], nav='/previous-year-papers/'))


def pyq_url(k):
    return f'/previous-year-papers/{SLUG[k]}/'


def site_link(s):
    """A full https address from a guide's site value such as 'ssc.gov.in' or 'licindia.in (Careers)'."""
    m = re.search(r'(https?://\S+)|([a-z0-9-]+(?:\.[a-z0-9-]+)+(?:/[^\s()]*)?)', s, re.I)
    return (m[1] or 'https://' + m[2]) if m else s


def build_pyq_exams():
    """One detailed previous-papers page per exam: official sources (or an honest 'not published' note), pattern, topic weight,
    labelled model papers, a plan for using papers, and FAQs."""
    groups = {}
    for k in ALLX:
        groups.setdefault(up_sec(k), []).append(k)
    for k in ALLX:
        g = G.get(k, {}); ps, note = g.get('papers') or [], g.get('papersNote')
        if not ps and not note:
            continue
        x, slug, sh = S.get(k, {}), SLUG[k], SHORT[k]
        full, body_org, site = g.get('full') or g.get('name') or sh, g.get('body') or 'the exam body', g.get('site')
        path = pyq_url(k)
        if ps:
            status = (f'<div class="panel pyqok"><p class="eyebrow">Official papers available</p><h2>Where to download {e(sh)} previous year papers</h2>'
                      f'<p>{e(body_org)} publishes its past question papers. Every link below opens the official website, so you get the real paper, not a copy rebuilt from memory.</p>'
                      '<ul class="clean pyqlinks">' + ''.join(f'<li><a href="{e(u)}" rel="nofollow noopener" target="_blank">📄 {e(t)}</a></li>' for t, u in ps) + '</ul>'
                      + (f'<p class="small" style="margin-top:8px"><b>How to find the paper:</b> {e(note)}</p>' if note else '') + '</div>')
        else:
            status = (f'<div class="panel pyqno"><p class="eyebrow">Official papers not published</p><h2>Are {e(sh)} previous year papers available?</h2>'
                      f'<p>{e(note)}</p>'
                      '<p style="margin-top:8px"><b>About "previous papers" on other websites:</b> when the exam body does not publish its papers, the papers you find online are usually rebuilt from candidates\' memory. Questions can be incomplete or the answers wrong, so use them with care.</p>'
                      + (f'<p style="margin-top:8px">The official website is <a href="{e(site_link(site))}" rel="nofollow noopener" target="_blank">{e(site_link(site).split("//")[-1].strip("/"))}</a>: check it for answer keys and notices.</p>' if site else '') + '</div>')
        mp = ''
        if k in MODEL_OF or k in MOCK_OF:
            mp = (f'<div class="panel"><h2>{e(sh)} model papers and mock tests (free)</h2>'
                  '<p class="mpnote"><b>These are model papers, not previous-year papers.</b> They are original papers written by A2Z Prep on the official pattern, with answers and explanations.</p><ul class="clean" style="margin-top:8px">'
                  + (f'<li>📝 Model papers with answers: {model_links(k)}</li>' if k in MODEL_OF else '')
                  + (f'<li>⏱️ <a href="{MOCK_OF[k]}">Take the free {e(sh)} mock test</a>: timed, real pattern, with your score and solutions</li>' if k in MOCK_OF else '')
                  + (f'<li>✍️ <a href="{prac_url(k)}">{qcount(k):,} {e(sh)} practice questions</a>, topic by topic</li>' if qcount(k) else '')
                  + '</ul></div>')
        stages = ''
        for st in (x.get('stages') or [])[:2]:
            tq, tm = tot(r[1] for r in st['rows']), tot(r[2] for r in st['rows'])
            rows = ''.join(f'<tr><td>{e(r[0])}</td><td class="r">{num(r[1])}</td><td class="r">{num(r[2])}</td></tr>' for r in st['rows'])
            stages += (f'<h3 style="margin:12px 0 6px">{e(st["name"])}</h3><div class="meta"><span>Time: <b>{e(st["time"])}</b></span><span>Negative marking: <b>{e(st["neg"])}</b></span></div>'
                       f'<div class="tscroll"><table><thead><tr><th>Section</th><th class="r">Questions</th><th class="r">Marks</th></tr></thead><tbody>{rows}</tbody><tfoot><tr><td>Total</td><td class="r">{tq}</td><td class="r">{tm}</td></tr></tfoot></table></div>')
        pat = (f'<div class="panel"><h2>{e(sh)} exam pattern: what each paper looks like</h2><p class="small muted">Know the pattern before you solve a paper, so you practise in the real time limit.</p>{stages}'
               f'<p class="small" style="margin-top:8px"><a href="/{slug}/syllabus/">Full {e(sh)} syllabus and pattern →</a></p></div>') if stages else ''
        wt = ''
        if x.get('weight'):
            allr = sorted(((r[0], r[1], r[2], sn) for sn, rows in x['weight'].items() for r in rows), key=lambda r: -r[2])[:10]
            wt = (f'<div class="panel"><h2>What {e(sh)} papers ask most</h2><p class="small muted">Topics with the most questions in recent papers. {e(x.get("wsrc", ""))}</p><ol class="pyqtop">'
                  + ''.join(f'<li><b>{e(t)}</b> <span class="muted small">({e(sn)}): {a if a == b else f"{a}–{b}"}</span></li>' for t, a, b, sn in allr) + '</ol>'
                  '<p class="small">Start your revision with these topics: they come up again and again.</p></div>')
        smp = ''
        pool = [q for q in Q if k in q['ex'] and q['l'] == 'M' and len(q['o']) >= 2]
        pick, seen_s = [], set()
        for q in sorted(pool, key=lambda q: q['id']):
            if q['s'] not in seen_s:
                pick.append(q); seen_s.add(q['s'])
            if len(pick) == 5: break
        if pick:
            smp = (f'<div class="panel"><h2>Sample {e(sh)} questions with answers</h2><p class="mpnote small"><b>Original practice questions written by A2Z Prep on the {e(sh)} pattern. They are not previous-year questions.</b></p>'
                   + ''.join(f'<details class="pyqq"><summary><span class="muted small">{e(SUBJ_NAME.get(q["s"], q["s"]))} · {e(q["t"])}</span><br>Q{i + 1}. {_mhtml(q["q"])}</summary><ol type="A">'
                             + ''.join(f'<li>{"<b>" + _mhtml(o) + " ✓</b>" if j == q["a"] else _mhtml(o)}</li>' for j, o in enumerate(q['o'])) + f'</ol><p class="small">{_mhtml(q["m"])}</p></details>'
                             for i, q in enumerate(pick))
                   + (f'<p class="small" style="margin-top:8px"><a href="{prac_url(k)}">Practise all {qcount(k):,} {e(sh)} questions →</a></p>' if qcount(k) else '') + '</div>')
        plan = (f'<div class="panel"><h2>How to use {e(sh)} papers: a 4-week plan</h2><ol class="pyqplan">'
                f'<li><b>Week 1: one full paper, no help.</b> Solve it in the real time limit. Note your score and the questions you skipped.</li>'
                f'<li><b>Week 2: sort your mistakes by topic.</b> Revise the weakest two or three topics from the <a href="{BOOKS.get(k, "/study-material/")}">free {e(sh)} study material</a>.</li>'
                f'<li><b>Week 3: practise topic by topic.</b> Use the practice questions until each weak topic is above 70% accuracy.</li>'
                f'<li><b>Week 4: two more full papers.</b> Use official papers where available, then our model papers and mock tests. Compare your score with the <a href="/cut-off/">previous cut-offs</a>.</li></ol></div>')
        if ps:
            faqs = [(f'Where can I download {sh} previous year question papers?', f'{body_org} publishes them on its official website. The links on this page open the official pages directly. {note or ""}'.strip()),
                    (f'Are the {sh} papers on this page official?', f'Yes. Every paper link on this page goes to {body_org}\'s own website. Our model papers and mock tests are clearly marked as original practice papers, not previous-year papers.')]
        else:
            faqs = [(f'Are {sh} previous year question papers available officially?', note),
                    (f'Are the {sh} previous papers on other websites real?', 'When the exam body does not publish its papers, papers posted online are usually rebuilt from candidates\' memory. Questions may be incomplete and answers may be wrong.')]
        faqs += [(f'What should I practise instead of {sh} previous papers?', f'Solve full-length model papers and mock tests on the official {sh} pattern, then practise weak topics one by one. A2Z Prep\'s model papers and mock tests are free and include answers and explanations; they are original papers, not previous-year papers.'),
                 (f'How many {sh} papers should I solve before the exam?', 'Aim for at least 5 to 10 full papers in the real time limit, spread over your last month, and review every mistake by topic.')]
        faq_html, faq_ld = faq_block(faqs)
        rel = [j for j in groups.get(up_sec(k), []) if j != k and (G.get(j, {}).get('papers') or G.get(j, {}).get('papersNote'))][:8]
        relh = ('<div class="panel"><h2>Previous papers for related exams</h2><div class="chips">' + ''.join(f'<a href="{pyq_url(j)}">{e(SHORT[j])}</a>' for j in rel) + '</div></div>') if rel else ''
        pl = prep_links(k)
        lead = (f'Official {e(sh)} previous year question papers from {e(body_org)}, with download links, the exam pattern, the topics asked most, and a plan to use them.' if ps
                else f'Can you get official {e(sh)} previous year papers? Here is the honest answer, what to practise instead, the exam pattern and the topics asked most.')
        body = (f'<section><div class="wrap stack" style="max-width:960px"><div><p class="eyebrow">Previous year papers · {e(full)}</p>'
                f'<h1>{e(sh)} Previous Year Question Papers</h1><p class="lead">{lead}</p>{pl}</div>'
                f'{status}{DEEP.pyq_extra(k, globals())}{mp}{wt}{smp}{pat}{plan}{faq_html}{relh}'
                f'<p class="small muted">Links open official websites and were checked when this page was written; exam bodies sometimes move files. A2Z Prep is not affiliated with {e(body_org)}.</p></div></section>')
        title = (f'{sh} Previous Year Question Papers: Official PDF Links, Pattern and Free Practice | A2Z Prep' if ps
                 else f'{sh} Previous Year Papers: Are They Official? Model Papers and Free Mock Tests | A2Z Prep')
        desc = (f'Download official {sh} previous year question papers from {body_org}, with the exam pattern, most-asked topics, free model papers and mock tests.' if ps
                else f'{sh} previous year papers: what {body_org} publishes, why online copies are memory-based, and free {sh} model papers, mock tests and practice on the official pattern.')
        write(path, page(path, title, desc[:300], body, crumbs=[('/', 'Home'), ('/previous-year-papers/', 'Previous papers'), (path, sh)], jsonld=[faq_ld], nav='/previous-year-papers/'))


def build_cutoffs():
    """Hub of previous-year cut-offs (from data.json updates[*].cutoff) with links to past papers and the admit card/result pages."""
    ks = [k for k, u in UPD.items() if u.get('cutoff')]
    ks += [k for k in DEEP.CUTS if k in SLUG and k in SHORT and k not in ks]
    cards = ''
    for k in ks:
        more = ''
        if k in DEEP.CUTS:
            t_, head_, rows_, note_, ss_ = DEEP.CUTS[k]
            more = f'<h3 style="margin-top:14px">{e(t_)}</h3>' + DEEP.tbl(head_, rows_) + f'<p class="small muted" style="margin-top:6px">{e(note_)} Source: {DEEP.src(ss_)}</p>'
        c = UPD.get(k, {}).get('cutoff')
        if not c:
            cards += (f'<div class="panel" id="{SLUG[k]}"><h2>{e(SHORT[k])}</h2>{more}<p class="small" style="margin-top:6px"><a href="/{SLUG[k]}/">Exam guide</a> · <a href="/{SLUG[k]}/syllabus/">Syllabus and pattern</a>'
                      + (f' · <a href="{MOCK_OF[k]}">Free mock test</a>' if k in MOCK_OF else '') + (f' · <a href="{BOOKS[k]}">Study material</a>' if k in BOOKS else '') + '</p></div>')
            continue
        rows = ''.join(f'<tr><td>{e(a)}</td><td class="r num">{e(b)}</td></tr>' for a, b in c['rows'])
        pp = G.get(k, {}).get('papers') or []
        ppl = ' · '.join(f'<a href="{e(u)}" rel="nofollow noopener" target="_blank">{e(t)}</a>' for t, u in pp[:3])
        cards += (f'<div class="panel" id="{SLUG[k]}"><h2>{e(SHORT[k])}</h2><p class="muted small">{e(c["title"])}</p>'
                  f'<div class="tscroll"><table><thead><tr><th>Category</th><th class="r">Cut-off</th></tr></thead><tbody>{rows}</tbody></table></div>'
                  f'<p class="small muted" style="margin-top:6px">{e(c["note"])} Source: <a href="{e(c["src"][1])}" rel="nofollow noopener" target="_blank">{e(c["src"][0])}</a></p>{more}'
                  f'<p class="small" style="margin-top:6px"><a href="/{SLUG[k]}/{UPD_SLUG}/">Admit card, answer key and result</a> · <a href="/{SLUG[k]}/syllabus/">Syllabus and pattern</a>'
                  + (f' · <a href="{MOCK_OF[k]}">Free mock test</a>' if k in MOCK_OF else '') + (f' · <a href="{BOOKS[k]}">Study material</a>' if k in BOOKS else '') + '</p>'
                  + (f'<p class="small" style="margin-top:4px"><b>Previous papers:</b> {ppl}</p>' if ppl else '') + '</div>')
    toc = ''.join(f'<a href="#{SLUG[k]}">{e(SHORT[k])}</a>' for k in ks)
    body = f"""<section><div class="wrap stack" style="max-width:900px"><div><p class="eyebrow">Previous year cut-offs</p><h1>Previous Year Cut-Off Marks for SSC, UPSC and Bank Exams</h1>
<p class="lead">Past cut-offs for {len(ks)} exams, by category and year, with links to previous papers and our free mock tests. State PSC, defence, bank, railway and entrance exams are included. Use them to set a target score: aim comfortably above the last cut-off for your category.</p></div>
<nav class="ctoc ljtoc" aria-label="Exams">{toc}</nav>
{cards}
<div class="panel"><h2>How cut-offs work</h2><ul class="clean" style="margin-top:8px"><li>A cut-off is the score of the last candidate who qualified in a category. It changes every year with the difficulty of the paper, the number of vacancies and the number of candidates.</li>
<li>Exams held in many shifts (SSC, RRB, NTA) <b>normalise</b> scores, so cut-offs can have decimals.</li><li>Many exams also have <b>sectional</b> or <b>minimum qualifying</b> marks you must clear separately.</li>
<li>Use your mock test scores to compare: if you are consistently 10–15 marks above the last cut-off for your category, you are in a good position.</li></ul></div>
<div data-share="Previous year cut-offs for SSC CGL, CHSL, GD, UPSC and IBPS PO in one place: https://www.a2zprep.in/cut-off/" data-lead="Share with your exam group."></div>
<p class="muted small">Cut-offs are as reported by the sources linked, which copy them from the result notices. Always check the official PDF on the exam body's website.</p>
</div></section>"""
    write('/cut-off/', page('/cut-off/', 'Previous Year Cut-Off Marks: SSC CGL, CHSL, GD, UPSC, IBPS PO | A2Z Prep',
                            'Previous year cut-off marks for SSC CGL, SSC CHSL, SSC GD, UPSC Civil Services and IBPS PO, category-wise with official sources, past papers and free mock tests.',
                            body, crumbs=[('/', 'Home'), ('/latest-jobs/', 'Latest jobs'), ('/cut-off/', 'Cut-offs')], nav='/latest-jobs/'))



HI_MON = {'Jan': 'जनवरी', 'Feb': 'फ़रवरी', 'Mar': 'मार्च', 'Apr': 'अप्रैल', 'May': 'मई', 'Jun': 'जून', 'Jul': 'जुलाई', 'Aug': 'अगस्त', 'Sep': 'सितंबर', 'Oct': 'अक्टूबर', 'Nov': 'नवंबर', 'Dec': 'दिसंबर'}


def _hi_dates(t):
    t = re.sub(r'\b(January|February|March|April|June|July|August|September|October|November|December)\b', lambda m: m.group(1)[:3], t)
    t = re.sub(r'\b(Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)\b', lambda m: HI_MON[m.group(1)], t)
    return t.replace('First week of', 'पहला सप्ताह,').replace('tentative', 'अस्थायी').replace('exam days', 'परीक्षा दिवस')


def _hi_page(path, title, desc, body, crumbs):
    return page(path, title, desc, body, crumbs=crumbs, nav='/exams/').replace('<html lang="en">', '<html lang="hi">', 1)


def _lang_quiz(pid, pool, L):
    """Daily 10-question quiz from a pool, same set for everyone each day (IST). L: dict of labels."""
    return (f'<div class="caq" id="{pid}"></div><script type="application/json" id="{pid}-data">{pool}</script>'
            + """<script>(function(){var P=JSON.parse(document.getElementById('""" + pid + """-data').textContent),el=document.getElementById('""" + pid + """'),L='ABCD';
var now=new Date(Date.now()+330*60000),day=Math.floor(now.getTime()/864e5),seed=day*9301+49297,r=function(){seed=(seed*16807)%2147483647;return seed/2147483647};
var idx=P.map(function(_,i){return i});for(var i=idx.length-1;i>0;i--){var j=Math.floor(r()*(i+1)),t=idx[i];idx[i]=idx[j];idx[j]=t}
var Q=idx.slice(0,10).map(function(i){return P[i]}),sc=0,n=0,d=now.toISOString().slice(0,10);
el.innerHTML='<p class="small muted">'+d+' · """ + L['n'] + """</p>'+Q.map(function(q,i){return '<div class="panel caqq" data-i="'+i+'"><p class="small muted">'+q.s+'</p><p><b>""" + L['q'] + """ '+(i+1)+'.</b> '+q.q+'</p><div class="caqo">'+q.o.map(function(o,j){return '<button type="button" class="sp-opt" data-j="'+j+'"><span class="sp-l">'+L[j]+'</span>'+o+'</button>'}).join('')+'</div><p class="caqx small" hidden></p></div>'}).join('')+'<div class="caqs" aria-live="polite"></div>';
el.addEventListener('click',function(ev){var b=ev.target.closest('.sp-opt');if(!b)return;var box=b.closest('.caqq');if(box.dataset.done)return;box.dataset.done=1;var q=Q[+box.dataset.i],j=+b.dataset.j;n++;if(j===q.a)sc++;
box.querySelectorAll('.sp-opt').forEach(function(x){var k=+x.dataset.j;x.disabled=true;if(k===q.a)x.classList.add('ok');else if(k===j)x.classList.add('no')});var xp=box.querySelector('.caqx');xp.hidden=false;xp.textContent=(j===q.a?'""" + L['ok'] + """ ':'""" + L['no'] + """ ')+q.x;
if(n===Q.length){el.querySelector('.caqs').innerHTML='<h2>""" + L['score'] + """ '+sc+' / 10</h2>'+(window.a2zShare?window.a2zShare(""" + L['share'] + """):'')}})})();</script>""")


def build_malayalam():
    import malayalam as M
    pool = json.dumps([dict(s=a, q=b, o=c, a=d, x=x) for a, b, c, d, x in M.ML_Q], ensure_ascii=False).replace('<', '\\u003c')
    MQ = _lang_quiz('mq', pool, dict(n='10 ചോദ്യങ്ങൾ', q='ചോദ്യം', ok='ശരി!', no='തെറ്റ്.', score='നിങ്ങളുടെ സ്കോർ:',
                                     share="'ഇന്നത്തെ A2Z Prep മലയാളം PSC ക്വിസിൽ എനിക്ക് '+sc+'/10. നിങ്ങളും ശ്രമിക്കൂ: https://www.a2zprep.in/ml/kerala-psc-quiz/','കൂട്ടുകാരെ വെല്ലുവിളിക്കൂ:'"))
    mpage = lambda path, title, desc, body, crumbs: page(path, title, desc, body, crumbs=crumbs, nav='/exams/').replace('<html lang="en">', '<html lang="ml">', 1)
    kl = [k for k in ('KLDC', 'KLDEG', 'KLSI') if k in SLUG]
    klinks = ''.join(f'<a class="btn ghost" href="/{SLUG[k]}/">{e(SHORT[k])} (English)</a>' for k in kl) + ''.join(f'<a class="btn ghost" href="{MOCK_OF[k]}">{e(SHORT[k])} mock</a>' for k in kl if k in MOCK_OF)
    body = f"""<section><div class="wrap stack" lang="ml" style="max-width:820px"><div><p class="eyebrow">കേരള PSC · ഡെയ്‌ലി ക്വിസ്</p><h1>കേരള PSC മലയാളം ഡെയ്‌ലി ക്വിസ്</h1>
<p class="lead">ദിവസവും 10 ചോദ്യങ്ങൾ: കേരളം, ഭൂമിശാസ്ത്രം, നവോത്ഥാനം, ചരിത്രം, സാഹിത്യം, ഇന്ത്യ, ശാസ്ത്രം, ഗണിതം, മലയാളം. ഓരോ ഉത്തരത്തിനും വിശദീകരണം.</p></div>
{MQ}
<p class="small muted">ചോദ്യങ്ങൾ അർദ്ധരാത്രി (ഇന്ത്യൻ സമയം) മാറും. പ്രധാന വസ്തുതകൾ പഠിക്കാൻ: <a href="/ml/kerala-psc-notes/">കേരള PSC കുറിപ്പുകൾ</a>.</p></div></section>"""
    write('/ml/kerala-psc-quiz/', mpage('/ml/kerala-psc-quiz/', 'കേരള PSC മലയാളം ഡെയ്‌ലി ക്വിസ്: ദിവസവും 10 ചോദ്യങ്ങൾ | A2Z Prep',
                                        'കേരള PSC പരീക്ഷകൾക്കായി മലയാളത്തിൽ ദിവസവും 10 ചോദ്യങ്ങൾ: കേരളം, നവോത്ഥാനം, ഭൂമിശാസ്ത്രം, സാഹിത്യം, ശാസ്ത്രം, ഗണിതം, വിശദീകരണത്തോടെ.',
                                        body, [('/', 'Home'), ('/ml/', 'മലയാളം'), ('/ml/kerala-psc-quiz/', 'ഡെയ്‌ലി ക്വിസ്')]))
    secs = ''.join(f'<div class="panel"><h2>{e(t)}</h2><ul class="clean" style="margin-top:8px">' + ''.join(f'<li>{x}</li>' for x in xs) + '</ul></div>' for t, xs in M.ML_NOTES)
    body = f"""<section><div class="wrap stack" lang="ml" style="max-width:880px"><div><p class="eyebrow">കേരള PSC · പ്രധാന വസ്തുതകൾ</p><h1>കേരള PSC: പ്രധാന വസ്തുതകൾ മലയാളത്തിൽ</h1>
<p class="lead">LDC, ഡിഗ്രി ലെവൽ, SI, യൂണിവേഴ്സിറ്റി അസിസ്റ്റന്റ് തുടങ്ങിയ പരീക്ഷകളിൽ ആവർത്തിച്ച് ചോദിക്കുന്ന കേരള വസ്തുതകൾ: അടിസ്ഥാന വിവരങ്ങൾ, ഭൂമിശാസ്ത്രം, നവോത്ഥാനം, സമരങ്ങൾ, സാഹിത്യം.</p>
<div class="btns" style="margin-top:10px"><a class="btn" href="/ml/kerala-psc-quiz/">ഇന്നത്തെ ക്വിസ് ചെയ്യൂ</a><a class="btn ghost" href="/study-material/kerala-psc/">Full Kerala PSC notes (English)</a></div></div>
{secs}
<div class="panel"><h2>പരീക്ഷയ്ക്ക് തയ്യാറെടുക്കാം</h2><div class="btns" style="margin-top:8px">{klinks}</div></div>
<div data-share="കേരള PSC പ്രധാന വസ്തുതകൾ മലയാളത്തിൽ: https://www.a2zprep.in/ml/kerala-psc-notes/" data-lead="കൂട്ടുകാരുമായി പങ്കിടൂ."></div>
</div></section>"""
    write('/ml/kerala-psc-notes/', mpage('/ml/kerala-psc-notes/', 'കേരള PSC പ്രധാന വസ്തുതകൾ: നവോത്ഥാനം, ഭൂമിശാസ്ത്രം, സാഹിത്യം | A2Z Prep',
                                         'കേരള PSC പരീക്ഷകൾക്കുള്ള പ്രധാന വസ്തുതകൾ മലയാളത്തിൽ: കേരളം അടിസ്ഥാന വിവരങ്ങൾ, നദികൾ, നവോത്ഥാന നായകർ, സമരങ്ങൾ, മലയാള സാഹിത്യം.',
                                         body, [('/', 'Home'), ('/ml/', 'മലയാളം'), ('/ml/kerala-psc-notes/', 'കുറിപ്പുകൾ')]))
    body = f"""<section><div class="wrap stack" lang="ml"><div><p class="eyebrow">മലയാളം</p><h1>കേരള PSC: സൗജന്യ തയ്യാറെടുപ്പ് മലയാളത്തിൽ</h1>
<p class="lead">ദിവസവും 10 ചോദ്യങ്ങളുള്ള മലയാളം ക്വിസും പ്രധാന വസ്തുതകളുടെ കുറിപ്പുകളും. സൗജന്യം, സൈൻ-അപ്പ് വേണ്ട.</p></div>
<div class="grid3"><a class="card toolcard" href="/ml/kerala-psc-quiz/"><h2>ഡെയ്‌ലി ക്വിസ്</h2><p class="muted">ദിവസവും 10 പുതിയ ചോദ്യങ്ങൾ, വിശദീകരണത്തോടെ.</p><span class="small">തുടങ്ങൂ →</span></a>
<a class="card toolcard" href="/ml/kerala-psc-notes/"><h2>പ്രധാന വസ്തുതകൾ</h2><p class="muted">കേരളം, നവോത്ഥാനം, ഭൂമിശാസ്ത്രം, സാഹിത്യം.</p><span class="small">വായിക്കൂ →</span></a>
<a class="card toolcard" href="/study-material/kerala-psc/"><h2>Kerala PSC study material</h2><p class="muted">Full notes and {sum(1 for m in MOCKS if m['code'].startswith('KL'))} mock tests (English).</p><span class="small">Open →</span></a></div></div></section>"""
    write('/ml/', mpage('/ml/', 'കേരള PSC മലയാളം: ക്വിസും കുറിപ്പുകളും | A2Z Prep', 'കേരള PSC പരീക്ഷകൾക്കായി മലയാളത്തിൽ ഡെയ്‌ലി ക്വിസും പ്രധാന വസ്തുതകളും, സൗജന്യം.', body, [('/', 'Home'), ('/ml/', 'മലയാളം')]))


def build_hindi():
    import hindi
    ex = [k for k in hindi.HI_EXAMS if k in G]
    cards = ''
    for k in ex:
        H = hindi.HI_EXAMS[k]; g = G[k]; sl = SLUG[k]; path = f'/hi/{sl}/'
        if SYEAR.get(k) == '2027': H = dict(H, title=re.sub(r' 2026(?![–-])', ' 2027', H['title'].replace('2026–27', '2027–28'), count=1))
        age = f'{num(g["age"][0])}–{num(g["age"][1])} वर्ष' if g['age'][1] else f'न्यूनतम {num(g["age"][0])} वर्ष, ऊपरी सीमा नहीं'
        posts = ''.join(f'<tr><td>{e(p[0])}</td><td>{e(p[2])}</td><td class="r num">{e(p[3])}</td></tr>' for p in g.get('posts', []))
        sel = ''.join(f'<li>{e(x)}</li>' for x in H['select'])
        ups = sorted([u for u in UPC if u['code'] == k and (u.get('end') or u['d']) >= TODAY_ISO], key=lambda u: u['d'])
        uph = ''.join(f'<li><b>{e(_hi_dates(u["when"]))}</b><br><span class="small muted">{e(u["event"])}</span></li>' for u in ups)
        fu = [u for u in ups if firm(u)]
        cd = f'<p class="cdwrap"><span class="cdown" data-d="{fu[0]["d"]}" data-end="{fu[0].get("end") or fu[0]["d"]}"></span></p>' if fu else ''
        links = (f'<a class="btn" href="/{sl}/">अंग्रेज़ी में पूरी गाइड</a>' + (f'<a class="btn ghost" href="{HI_MOCK[k][0]}">मुफ़्त हिंदी मॉक टेस्ट</a>' if k in HI_MOCK else f'<a class="btn ghost" href="{MOCK_OF[k]}">मुफ़्त मॉक टेस्ट</a>' if k in MOCK_OF else '')
                 + (f'<a class="btn ghost" href="{BOOKS[k]}">मुफ़्त स्टडी मटेरियल</a>' if k in BOOKS else '') + f'<a class="btn ghost" href="/{sl}/syllabus/">सिलेबस (अंग्रेज़ी)</a>')
        body = f"""<section><div class="wrap stack" lang="hi" style="max-width:880px"><div><p class="eyebrow">हिंदी में परीक्षा गाइड</p><h1>{e(H['title'])}</h1>
<p class="lead">{e(H['about'])}</p>{cd}<div class="btns" style="margin-top:10px">{links}</div></div>
<div class="facts"><div class="fact"><small>योग्यता</small><b>{QUAL_HI(k)}</b></div><div class="fact"><small>आयु सीमा (सामान्य)</small><b>{H.get('age') or age}</b></div><div class="fact"><small>शुरुआती मूल वेतन</small><b>{pay_range(k)}</b></div><div class="fact"><small>रिक्तियाँ</small><b>{e(H['vac'])}</b></div></div>
<div class="panel"><h2>आयु सीमा और छूट</h2><p style="margin-top:6px">{e(H['age_note'])}</p>{f'<p class="small muted" style="margin-top:6px">{e(H["relax"])}</p>' if H.get("relax") else '' if "relax" in H else '<p class="small muted" style="margin-top:6px">आरक्षित वर्गों को ऊपरी आयु सीमा में छूट: OBC 3 वर्ष, SC/ST 5 वर्ष, दिव्यांग (PwBD) 10 वर्ष (आरक्षित PwBD को अधिक), पूर्व सैनिकों को नियमानुसार।</p>'}</div>
<div class="panel"><h2>किसे आवेदन करना चाहिए</h2><p style="margin-top:6px">{e(H['who'])}</p></div>
<div class="panel"><h2>चयन प्रक्रिया</h2><ol class="clean" style="margin-top:8px">{sel}</ol></div>
{f'<div class="panel"><h2>पद, पे लेवल और शुरुआती वेतन</h2><div class="tscroll"><table><thead><tr><th>पद</th><th>पे लेवल</th><th class="r">मूल वेतन</th></tr></thead><tbody>{posts}</tbody></table></div><p class="small muted" style="margin-top:6px">मूल वेतन के ऊपर महंगाई भत्ता (DA), मकान किराया भत्ता (HRA) और यात्रा भत्ता मिलता है। <a href="/tools/in-hand-salary-calculator/">इन-हैंड वेतन कैलकुलेटर</a> से अपनी सैलरी देखें।</p></div>' if posts else ''}
{f'<div class="panel"><h2>आगामी तिथियाँ</h2><ul class="clean" style="margin-top:8px">{uph}</ul><p class="small muted" style="margin-top:6px">तिथियाँ बदल सकती हैं। आवेदन से पहले हमेशा आधिकारिक वेबसाइट ({e(g["site"])}) पर पुष्टि करें।</p></div>' if uph else ''}
<div class="panel"><h2>रोज़ अभ्यास करें</h2><p style="margin-top:6px">हर दिन 10 नए प्रश्नों वाला <a href="/hi/daily-quiz/">हिंदी डेली क्विज़</a> दें, और <a href="/latest-jobs/">लेटेस्ट जॉब्स</a> पेज पर एडमिट कार्ड और रिज़ल्ट की जानकारी देखें।</p></div>
<div data-share="{e(H['title'])} (हिंदी में): https://www.a2zprep.in{path}" data-lead="अपने दोस्तों के साथ शेयर करें।"></div>
<p class="muted small">A2Z Prep एक स्वतंत्र मुफ़्त वेबसाइट है, किसी सरकारी संस्था से जुड़ी नहीं। जानकारी आधिकारिक अधिसूचनाओं पर आधारित है; अंतिम पुष्टि आधिकारिक वेबसाइट से करें।</p>
</div></section>"""
        write(path, _hi_page(path, f'{H["title"]} | A2Z Prep', f'{H["name"]} की पूरी जानकारी हिंदी में: योग्यता, आयु सीमा, वेतन, पद, चयन प्रक्रिया और आगामी परीक्षा तिथियाँ।', body,
                             [('/', 'Home'), ('/hi/', 'हिंदी'), (path, H['name'])]))
        cards += f'<a class="card toolcard" href="{path}"><h2>{e(H["name"])}</h2><p class="muted">{e(H["about"][:110])}…</p><span class="small">हिंदी गाइड पढ़ें →</span></a>'
    # daily quiz
    pool = json.dumps([dict(s=a, q=b, o=c, a=d, x=x) for a, b, c, d, x in hindi.HI_Q], ensure_ascii=False).replace('<', '\\u003c')
    HQ = _lang_quiz('hq', pool, dict(n='10 प्रश्न', q='प्रश्न', ok='सही!', no='गलत।', score='आपका स्कोर:', share="'मैंने आज A2Z Prep के हिंदी डेली क्विज़ में '+sc+'/10 स्कोर किया। आप भी दें: https://www.a2zprep.in/hi/daily-quiz/','दोस्तों को चुनौती दें:'"))
    body = f"""<section><div class="wrap stack" lang="hi" style="max-width:820px"><div><p class="eyebrow">डेली क्विज़</p><h1>हिंदी डेली क्विज़: सरकारी परीक्षाओं के लिए</h1>
<p class="lead">हर दिन 10 प्रश्न: सामान्य ज्ञान, इतिहास, भूगोल, राजव्यवस्था, विज्ञान, गणित, तर्कशक्ति और हिंदी। SSC, रेलवे, पुलिस और राज्य परीक्षाओं के पैटर्न पर आधारित मौलिक प्रश्न, हर उत्तर की व्याख्या के साथ।</p></div>
{HQ}
<p class="small muted">प्रश्न आधी रात (भारतीय समय) को बदलते हैं। अंग्रेज़ी में भी: <a href="/daily-quiz/">Daily quiz</a>.</p></div></section>
"""
    write('/hi/daily-quiz/', _hi_page('/hi/daily-quiz/', 'हिंदी डेली क्विज़: SSC, रेलवे, पुलिस परीक्षा के लिए 10 प्रश्न रोज़ | A2Z Prep',
                                      'सरकारी परीक्षाओं के लिए हिंदी में रोज़ 10 नए प्रश्न: सामान्य ज्ञान, इतिहास, भूगोल, राजव्यवस्था, विज्ञान, गणित, तर्कशक्ति और हिंदी, व्याख्या के साथ।',
                                      body, [('/', 'Home'), ('/hi/', 'हिंदी'), ('/hi/daily-quiz/', 'डेली क्विज़')]))
    body = f"""<section><div class="wrap stack" lang="hi"><div><p class="eyebrow">हिंदी</p><h1>सरकारी परीक्षाओं की मुफ़्त तैयारी, हिंदी में</h1>
<p class="lead">लोकप्रिय सरकारी परीक्षाओं की पूरी जानकारी हिंदी में: योग्यता, आयु सीमा, वेतन, चयन प्रक्रिया और आगामी तिथियाँ। साथ में रोज़ 10 नए प्रश्नों वाला हिंदी क्विज़।</p>
<div class="btns" style="margin-top:10px"><a class="btn" href="/hi/daily-quiz/">आज का हिंदी क्विज़ दें</a><a class="btn ghost" href="/latest-jobs/">लेटेस्ट जॉब्स</a></div></div>
<div class="grid3">{cards}</div>
<div class="panel"><h2>हिंदी माध्यम फुल मॉक टेस्ट</h2><p style="margin-top:6px">असली परीक्षा के पैटर्न पर पूरे समय वाले मुफ़्त मॉक टेस्ट, पूरी तरह हिंदी में। हर प्रश्न मौलिक है और हर उत्तर की व्याख्या दी गई है।</p>
<ul class="clean" style="margin-top:8px">{''.join(f'<li><a href="{u}">{e(t)}</a></li>' for u, t in HI_MOCK.values())}</ul></div>
<div data-share="SSC, रेलवे, पुलिस और अग्निवीर परीक्षाओं की मुफ़्त तैयारी हिंदी में: पूरी गाइड, हिंदी माध्यम फुल मॉक टेस्ट और रोज़ का हिंदी क्विज़। आप भी देखें: https://www.a2zprep.in/hi/" data-lead="सब कुछ मुफ़्त है। जो दोस्त सरकारी नौकरी की तैयारी कर रहे हैं, उन्हें भेजें।" data-shc="hi-home"></div></div></section>"""
    write('/hi/', _hi_page('/hi/', 'सरकारी परीक्षा गाइड हिंदी में: SSC, रेलवे, पुलिस | A2Z Prep', 'SSC CGL, CHSL, MTS, GD, RRB NTPC, ग्रुप D, ALP, पुलिस और अग्निवीर परीक्षाओं की पूरी जानकारी हिंदी में, और रोज़ का हिंदी क्विज़।', body, [('/', 'Home'), ('/hi/', 'हिंदी')]))


def QUAL_HI(k):
    import hindi
    return hindi.QUAL_HI.get(G[k]['q'], G[k]['q'])



OFFICIAL_SUFFIX = ('.gov.in', '.nic.in')
OFFICIAL_HOSTS = {'ibps.in', 'sbi.bank.in', 'iimcat.ac.in', 'consortiumofnlus.ac.in', 'jeeadv.ac.in', 'iitm.ac.in', 'iitkgp.ac.in', 'icai.org',
                  'xatonline.in', 'snaptest.org', 'natboard.edu.in', 'keralapsc.gov.in', 'nta.ac.in', 'ktet.kerala.gov.in', 'lbscentre.in'}


def is_official(url):
    h = urllib.parse.urlparse(url or '').netloc.lower().split(':')[0]
    h = h[4:] if h.startswith('www.') else h
    return h.endswith(OFFICIAL_SUFFIX) or any(h == d or h.endswith('.' + d) for d in OFFICIAL_HOSTS)


def src_line(srcs, off=None):
    """Where a news item comes from: the official notice when we have one, otherwise who reported it."""
    srcs = [x for x in (srcs or []) if x and len(x) > 1]
    o = next((x for x in srcs if is_official(x[1])), None)
    if o:
        return f'<span class="srcok">Source: <a href="{e(o[1])}" rel="nofollow noopener" target="_blank">{e(o[0])}</a></span>'
    if srcs:
        return (f'<span class="srcrep">Reported by <a href="{e(srcs[0][1])}" rel="nofollow noopener" target="_blank">{e(srcs[0][0].split(":")[0])}</a>, not yet confirmed from an official notice'
                + (f', so check <a href="{e(off[1])}" rel="nofollow noopener" target="_blank">{e(off[0])}</a>' if off else '') + '</span>')
    return ''


def firm(u):
    """A date fixed by an official notice, safe to count down to (not an estimate or a reported window)."""
    return u.get('st', 'official') == 'official'


def app_badge(u):
    """Label for an application item: open now, expected, or opening on a known date."""
    t = (u.get('event', '') + ' ' + u.get('when', '')).lower()
    if u['d'] <= TODAY_ISO or 'close' in t or u.get('when', '').startswith('Apply by'):
        return 'Apply now', 'up-t'
    if not firm(u):
        return 'Expected', 'up-e'
    return 'Opens soon', 'up-e'


def build_latest():
    """One page with what is happening now across every exam: live stages, open applications, next steps, awaited notices."""
    def ex_link(k):
        return f'<a href="/{SLUG[k]}/">{e(SHORT[k])}</a>' if k in SLUG else e(k)
    def shx(k, what):
        """One-line share row for a job alert: the exam's own page is the link, since it stays up to date."""
        name, url = (SHORT[k], f'/{SLUG[k]}/') if k in SLUG else ((ENT[k]['short'], f'/{ENT[k]["slug"]}/') if k in ENT else (k, '/latest-jobs/'))
        what = re.split(r';\s', what.strip())[0].rstrip('.')
        if len(what) > 110:
            what = what[:110].rsplit(' ', 1)[0].rstrip(',') + '…'
        text = f'{name}: {what}. Details and free preparation on A2Z Prep: {SITE}{url}'
        return f'<p class="small shx" data-shx="{e(text)}" data-shc="job-alert"></p>'
    def item(k, stage, detail, badge, cls, extra='', srcs=None, ev=''):
        off = UPD.get(k, {}).get('official')
        upd = f'<a href="/{SLUG[k]}/{UPD_SLUG}/">Admit card and result page</a>' if k in UPD else ''
        offl = f'<a href="{e(off[1])}" rel="nofollow noopener" target="_blank">Official site</a>' if off else ''
        pl = re.findall(r'<a [^>]*>.*?</a>', prep_links(k, ev=ev))
        links = ' · '.join(x for x in [upd, offl] + [x for x in pl if not (extra and 'mock' in x)] + [extra] if x)
        qa = 'ent' if k in ENT else G.get(k, {}).get('q', 'grad')
        sl = src_line(srcs if srcs is not None else UPD.get(k, {}).get('src'), off)
        return (f'<li class="lj" data-q="{qa}" data-st="{STATE_OF.get(k, "all")}"><div class="lj-h"><span class="ljx">{ex_link(k)}</span><span class="upst {cls}">{badge}</span></div>'
                f'<p class="lj-s"><b>{e(stage)}</b>: {e(detail)}</p>' + (f'<p class="small ljsrc">{sl}</p>' if sl else '') + (f'<p class="small">{links}</p>' if links else '') + shx(k, f'{stage}. {detail}') + '</li>')
    upd_sorted = sorted(UPD.items(), key=lambda kv: _dt.datetime.strptime(kv[1]['updated'], '%d %B %Y') if re.match(r'\d+ \w+ \d{4}$', kv[1]['updated']) else _dt.datetime(2000, 1, 1), reverse=True)
    live = ''.join(item(k, a, b, 'Happening now', 'up-t', ev=a) for k, u in upd_sorted for a, b, c in u['stages'] if c == 'live')
    apps = [u for u in UPC if up_kind(u['event']) == 'app' and (u.get('end') or u['d']) >= TODAY_ISO]
    apps_h = ''.join(item(u['code'], u['event'], u['when'], app_badge(u)[0], app_badge(u)[1], cal_link(u), [u.get('src')], u['event']) for u in sorted(apps, key=lambda u: u.get('end') or u['d']))
    n_open = sum(1 for u in apps if app_badge(u)[0] == 'Apply now')
    wk = (_dt.date.fromisoformat(TODAY_ISO) + _dt.timedelta(days=7)).isoformat()
    closing = [u for u in apps if app_badge(u)[0] == 'Apply now' and (u.get('end') or u['d']) <= wk]
    closing_h = ''.join(item(u['code'], u['event'], u['when'], 'Closing soon', 'up-t', cal_link(u), [u.get('src')], u['event']) for u in sorted(closing, key=lambda u: u.get('end') or u['d']))
    soon = [u for u in UPC if up_kind(u['event']) != 'app' and TODAY_ISO <= (u.get('end') or u['d']) and u['d'] <= (_dt.date.fromisoformat(TODAY_ISO) + _dt.timedelta(days=30)).isoformat()]
    soon_h = ''.join(item(u['code'], u['event'], u['when'], 'Exam soon', 'up-e', (f'<a href="{mock_for(u["code"], u["event"])}">Free mock test</a> · ' if mock_for(u['code'], u['event']) else '') + cal_link(u), [u.get('src')], u['event']) for u in sorted(soon, key=lambda u: u['d']))
    nxt = ''.join(item(k, a, b, 'Coming up', 'up-e', ev=a) for k, u in upd_sorted for a, b, c in u['stages'] if c == 'next')
    aw = ''.join(f'<li class="lj" data-q="{"ent" if a["code"] in ENT else G.get(a["code"], {}).get("q", "grad")}" data-st="{STATE_OF.get(a["code"], "all")}"><div class="lj-h"><span class="ljx">{ex_link(a["code"])}</span><span class="upst up-o">Awaited</span></div><p class="lj-s">{e(a["note"])}</p><p class="small ljsrc">{src_line([a.get("src")], UPD.get(a["code"], {}).get("official"))}</p></li>' for a in AWAIT)
    def sec(id_, h, sub, items):
        li = re.findall(r'<li class="lj"[^>]*>.*?</li>', items, re.S)
        if not li:
            return ''
        more = f'<details class="ljmore"><summary>Show all {len(li)}</summary><ul class="ljl">{"".join(li[10:])}</ul></details>' if len(li) > 12 else ''
        shown = li[:10] if more else li
        return f'<section class="ljsec" id="{id_}"><h2>{h}</h2><p class="muted">{sub}</p><ul class="ljl">{"".join(shown)}</ul>{more}</section>'
    ca_exp, ca_ld = DEEP.ca_explainer(globals())
    body = f"""<section><div class="wrap"><p class="eyebrow">Updated every morning</p><h1>Latest Government Jobs, Admit Cards and Results</h1>
<p class="lead">What is happening right now across {len(UPD)} government and entrance exams: admit cards that are out, exams in progress, applications that are open, results and answer keys that are next, and notifications we are waiting for. Each item names its source: the official notice where there is one, or the news site that reported it until the official notice is out.</p>
<p style="margin-top:8px"><b>Only official notices?</b> <a href="/exam-news/">Latest exams</a> has one page for each stage of {len(NEWS)} exams, taken only from the exam bodies' own websites.</p>
<p class="updated">Exam dates last checked {_dnice(_fresh())}</p>
<div class="ljcount"><a href="#now"><b>{live.count('class="lj"')}</b><span>happening now</span></a><a href="#apply"><b>{n_open}</b><span>applications open now</span></a><a href="#closing"><b>{len(closing)}</b><span>closing this week</span></a><a href="#soon"><b>{soon_h.count('class="lj"')}</b><span>exams in 30 days</span></a></div>
<div class="panel ljf" id="ljf"><div class="ufg" role="group" aria-label="Qualification"><span class="ufl">Qualification</span>{''.join(f'<button type="button" class="chip" data-q="{v}" aria-pressed="{"true" if not v else "false"}">{l}</button>' for v, l in [('', 'All'), ('10', '10th pass'), ('12', '12th pass'), ('grad', 'Graduate'), ('ent', 'Entrance exams')])}</div>
<label class="ljst"><span class="ufl">State</span><select id="ljs"><option value="">All India and all states</option><option value="all">All India (central) only</option>{''.join(f'<option>{e(x)}</option>' for x in sorted(set(STATE_OF.values())))}</select></label><p class="small muted" id="ljn" aria-live="polite"></p></div>
<nav class="ctoc ljtoc" aria-label="On this page"><a href="#now">Happening now</a><a href="#apply">Apply</a><a href="#soon">Exams in 30 days</a><a href="#next">Coming up</a><a href="#awaited">Awaited</a><a href="/cut-off/">Previous cut-offs</a><a href="/exam-analysis/">Exam analysis</a></nav>
{sec('now', 'Happening now', 'Admit cards out, exams and interviews in progress.', live)}
{sec('closing', 'Closing this week', 'Last dates in the next 7 days. Apply on the official website before the deadline.', closing_h)}
{sec('apply', 'Applications open or opening', 'Apply only on the official website. Check age limit and eligibility before you pay the fee.', apps_h)}
{sec('soon', 'Exams in the next 30 days', 'Take a free full mock test for each one.', soon_h)}
{sec('next', 'Coming up next', 'Answer keys, results and next stages that have been announced.', nxt)}
{OX.panel(globals(), 'More recruitments to watch', 'Big recruitments we have no full guide for yet, with the official site for each.', groups=('job',))}
{sec('awaited', 'Notifications awaited', 'Exams whose next notification or date has not been announced yet.', aw)}
<div data-share="Latest govt jobs, admit cards and results, updated every morning: https://www.a2zprep.in/latest-jobs/" data-lead="Share this page with your exam group."></div>
<p class="muted small">Dates and notices change. Always confirm on the official website before applying. A2Z Prep is not affiliated with any recruiting body.</p>
</div></section>
<script>(function(){{var q='',st='',f=document.getElementById('ljf'),sel=document.getElementById('ljs'),n=document.getElementById('ljn');
function run(){{var shown=0;document.querySelectorAll('.lj').forEach(function(li){{var ok=(!q||li.dataset.q===q)&&(!st||(st==='all'?li.dataset.st==='all':(li.dataset.st===st||li.dataset.st==='all')));li.hidden=!ok;if(ok)shown++}});
document.querySelectorAll('.ljsec').forEach(function(sc){{var any=[].some.call(sc.querySelectorAll('.lj'),function(li){{return !li.hidden}});sc.hidden=!any;var d=sc.querySelector('.ljmore');if(d&&(q||st))d.open=true}});
n.textContent=(q||st)?shown+' matching updates':''}}
f.addEventListener('click',function(ev){{var b=ev.target.closest('.chip');if(!b)return;q=b.dataset.q;f.querySelectorAll('.chip').forEach(function(c){{c.setAttribute('aria-pressed',c===b?'true':'false')}});run()}});
sel.addEventListener('change',function(){{st=sel.value;run()}})}})();</script>"""
    write('/latest-jobs/', page('/latest-jobs/', 'Latest Govt Jobs 2027: Admit Cards, Results, Notifications | A2Z Prep',
                                'Latest government job notifications, admit cards, exam dates, answer keys and results for SSC, Railway, Bank, UPSC, Defence and state exams, each with its official source.',
                                body, crumbs=[('/', 'Home'), ('/latest-jobs/', 'Latest jobs')], nav='/latest-jobs/'))


import datetime as _dtm
_TD = (_dtm.datetime.utcnow() + _dtm.timedelta(hours=5, minutes=30)).date()
_TODAY_LONG = f'{_TD.day} {_TD:%B %Y}'  # the day the site is built (every morning)
CA_TOPIC_NAV = ['']


def build_ca():
    """Current affairs: hub (latest day + quiz), one page per day, one round-up page per month. Data: tools/current_affairs.json."""
    ca = json.load(open(os.path.join(TOOLS, 'current_affairs.json'), encoding='utf-8'))
    days = sorted(ca['days'], key=lambda d: d['date'], reverse=True)
    H = '/current-affairs/'
    MN = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December']
    dlong = lambda iso: f'{int(iso[8:])} {MN[int(iso[5:7]) - 1]} {iso[:4]}'
    dpath = lambda iso: f'{H}{iso}/'
    mkey = lambda iso: iso[:7]
    mname = lambda k: f'{MN[int(k[5:]) - 1]} {k[:4]}'
    mpath = lambda k: f'{H}{MN[int(k[5:]) - 1].lower()}-{k[:4]}/'
    src = lambda i: (f' <a class="small" href="{e(i["src"][1])}" rel="nofollow noopener" target="_blank">Source: {e(i["src"][0])}</a>' if i.get('src') else '')
    # which exams usually ask this kind of news: a study guide by category (an item can override with 'for'), not a prediction
    CA_FOR = {'Economy': 'Banking · UPSC · State PSC · SSC', 'Schemes': 'UPSC · State PSC · SSC · Railway', 'Polity': 'UPSC · State PSC · SSC',
              'Summits and international': 'UPSC · State PSC · SSC · Banking', 'Science and defence': 'Defence (NDA, CDS, AFCAT) · UPSC · Railway',
              'Internal security': 'UPSC · Defence · State PSC', 'Environment': 'UPSC · State PSC · SSC', 'Reports and rankings': 'Banking · UPSC · SSC',
              'Important days': 'SSC · Railway · Banking', 'Sports': 'SSC · Railway · Banking', 'Appointments': 'Banking · SSC · Railway',
              'Awards': 'SSC · Railway · Banking', 'Obituaries': 'SSC · Railway', 'States': 'State PSC · SSC'}
    def ca_for(i):
        f = i.get('for') or CA_FOR.get(i['cat'], '')
        return f'<span class="cafor">Useful for: {e(f)}</span>' if f else ''
    cats = lambda d: ''.join(f'<li class="ca"><span class="cacat">{e(i["cat"])}</span>{ca_for(i)}<p>{e(i["text"])}{src(i)}</p></li>' for i in d['items'])
    def quiz(qs, eid, share):
        data = json.dumps(qs, ensure_ascii=False).replace('<', '\\u003c')
        return (f'<div class="caq" id="{eid}"></div><script type="application/json" id="{eid}-data">{data}</script>'
                f"""<script>(function(){{var el=document.getElementById('{eid}'),Q=JSON.parse(document.getElementById('{eid}-data').textContent||'[]'),L='ABCD',sc=0,n=0;
el.innerHTML=Q.map(function(q,i){{return '<div class="panel caqq" data-i="'+i+'"><p><b>Q'+(i+1)+'.</b> '+q.q+'</p><div class="caqo">'+q.o.map(function(o,j){{return '<button type="button" class="sp-opt" data-j="'+j+'"><span class="sp-l">'+L[j]+'</span>'+o+'</button>'}}).join('')+'</div><p class="caqx small" hidden></p></div>'}}).join('')+'<p class="caqs" aria-live="polite"></p>';
el.addEventListener('click',function(ev){{var b=ev.target.closest('.sp-opt');if(!b)return;var box=b.closest('.caqq');if(box.dataset.done)return;box.dataset.done=1;var q=Q[+box.dataset.i],j=+b.dataset.j;n++;if(j===q.a)sc++;
box.querySelectorAll('.sp-opt').forEach(function(x){{var k=+x.dataset.j;x.disabled=true;if(k===q.a)x.classList.add('ok');else if(k===j)x.classList.add('no')}});var xp=box.querySelector('.caqx');xp.hidden=false;xp.textContent=(j===q.a?'Correct. ':'Not quite. ')+q.x;
if(n===Q.length){{var s=el.querySelector('.caqs');s.innerHTML='<b>You scored '+sc+' / '+Q.length+'.</b>'+(window.a2zShare?window.a2zShare('I scored '+sc+'/'+Q.length+' {share}','Challenge a friend:'):'')}}}})}})();</script>""")
    months = {}
    for d in days:
        months.setdefault(mkey(d['date']), []).append(d)
    # one page per day
    for i, d in enumerate(days):
        iso, p = d['date'], dpath(d['date'])
        newer, older = (days[i - 1] if i else None), (days[i + 1] if i + 1 < len(days) else None)
        nav_ = ('<nav class="chnav">' + (f'<a href="{dpath(older["date"])}">← {e(dlong(older["date"]))}</a>' if older else '')
                + (f'<a href="{dpath(newer["date"])}">{e(dlong(newer["date"]))} →</a>' if newer else '') + '</nav>')
        qn = len(d.get('quiz', []))
        body = f"""<section><div class="wrap"><p class="eyebrow">Daily current affairs</p><h1>Current Affairs {e(dlong(iso))}</h1>
<p class="lead">{len(d['items'])} news items from {e(dlong(iso))} most likely to be asked in SSC, Railway, Bank, Defence and State PSC exams, each with its source{f', and a {qn}-question quiz' if qn else ''}.</p>
<nav class="ctoc" aria-label="On this page"><a href="#news">News</a>{'<a href="#quiz">Quiz</a>' if qn else ''}<a href="{mpath(mkey(iso))}">{e(mname(mkey(iso)))} round-up</a><a href="{H}">Latest</a></nav>
<h2 id="news">News of the day</h2><ul class="cal">{cats(d)}</ul>
{f'<h2 id="quiz">Quiz: {qn} questions</h2>' + quiz(d['quiz'], 'caq', f'in the {dlong(iso)} current affairs quiz on A2Z Prep. Try it: https://www.a2zprep.in{p}') if qn else ''}
{nav_}
<div data-share="Current affairs {e(dlong(iso))} for govt exams, with a quiz: https://www.a2zprep.in{p}" data-lead="Share with your study group."></div>
<p class="muted small">Facts are checked against the source named under each item. Always confirm exam-critical details on the official website.</p>
</div></section>"""
        write(p, page(p, f'Current Affairs {dlong(iso)} with Quiz for Govt Exams | A2Z Prep',
                      f'Current affairs for {dlong(iso)}: ' + '; '.join(x['cat'] for x in d['items'][:4]) + ' and more, checked against official sources, with a quiz for govt exams.',
                      body, crumbs=[('/', 'Home'), (H, 'Current affairs'), (mpath(mkey(iso)), mname(mkey(iso))), (p, dlong(iso))], nav=H))
    # one round-up page per month
    mkeys = sorted(months, reverse=True)
    for k in mkeys:
        ds = sorted(months[k], key=lambda d: d['date'])
        p = mpath(k)
        bycat = {}
        for d in ds:
            for it in d['items']:
                bycat.setdefault(it['cat'], []).append((d['date'], it))
        order = sorted(bycat, key=lambda c: (-len(bycat[c]), c))
        secs = ''.join(f'<h3 id="c-{re.sub(r"[^a-z]+", "-", c.lower()).strip("-")}">{e(c)} <span class="muted small">({len(bycat[c])})</span></h3><ul class="cal">'
                       + ''.join(f'<li class="ca"><span class="cacat">{e(dlong(iso))}</span><p>{e(it["text"])}{src(it)}</p></li>' for iso, it in bycat[c]) + '</ul>' for c in order)
        toc = ''.join(f'<a href="#c-{re.sub(r"[^a-z]+", "-", c.lower()).strip("-")}">{e(c)}</a>' for c in order)
        dlinks = ''.join(f'<a class="chip" href="{dpath(d["date"])}">{int(d["date"][8:])} {MN[int(k[5:]) - 1][:3]}</a>' for d in ds)
        # month quiz: up to 25 questions, spread across the days
        qs, r = [], 0
        while len(qs) < 25 and any(r < len(d.get('quiz', [])) for d in ds):
            qs += [d['quiz'][r] for d in ds if r < len(d.get('quiz', []))]
            r += 1
        qs = qs[:25]
        n_items = sum(len(d['items']) for d in ds)
        last = ds[-1]['date']
        sib = ''.join(f'<a href="{mpath(o)}">{e(mname(o))}</a>' for o in mkeys if o != k)
        body = f"""<section><div class="wrap"><p class="eyebrow">Monthly current affairs</p><h1>Current Affairs {e(mname(k))}: Monthly Round-up</h1>
<p class="lead">All {n_items} exam-relevant news items of {e(mname(k))} in one place, grouped by topic, each with its source, and a {len(qs)}-question revision quiz.</p>
<p class="updated">Covers {len(ds)} days{' so far. This page grows through the month.' if k == mkey(days[0]['date']) else '.'}</p>
<div class="panel"><h2>Day by day</h2><div class="chips" style="display:flex;flex-wrap:wrap;gap:8px;margin-top:8px">{dlinks}</div></div>
<nav class="ctoc" aria-label="Topics">{toc}<a href="#quiz">Quiz</a></nav>
<h2>By topic</h2>{secs}
<h2 id="quiz">Revision quiz: {len(qs)} questions</h2>{quiz(qs, 'caq', f'in the {mname(k)} current affairs quiz on A2Z Prep. Try it: https://www.a2zprep.in{p}')}
<p class="muted">For which news gets asked and the static GK behind it, read the <a href="/study/current-affairs/">current affairs chapter</a> in the study notes.{(' Other months: <span class="ctoc" style="display:inline-flex;gap:8px">' + sib + '</span>') if sib else ''}</p>
<div data-share="Current affairs {e(mname(k))} monthly round-up for govt exams, with a quiz: https://www.a2zprep.in{p}" data-lead="Share with your study group."></div>
</div></section>"""
        write(p, page(p, f'Current Affairs {mname(k)}: Monthly Round-up with Quiz | A2Z Prep',
                      f'Monthly current affairs for {mname(k)}: all exam-relevant news on appointments, awards, sports, economy, schemes, reports and important days, grouped by topic, with sources and a revision quiz.',
                      body, crumbs=[('/', 'Home'), (H, 'Current affairs'), (p, mname(k))], nav=H))
    # one page per topic (national, international, economy, science, states, sports), all days, newest first
    TOPICS = [('national', 'National', 'National Current Affairs', ['Polity', 'Schemes', 'Appointments', 'Awards', 'Important days', 'Internal security', 'Obituaries']),
              ('international', 'International', 'International Current Affairs', ['Summits and international']),
              ('economy-banking', 'Economy and banking', 'Economy and Banking Current Affairs', ['Economy', 'Reports and rankings']),
              ('science-technology', 'Science and technology', 'Science, Technology and Defence Current Affairs', ['Science and defence', 'Environment']),
              ('states', 'States', 'State-wise Current Affairs', ['States']),
              ('sports', 'Sports', 'Sports Current Affairs', ['Sports'])]
    tnav = ''.join(f'<a href="{H}{t[0]}/">{t[1]}</a>' for t in TOPICS)
    CA_TOPIC_NAV[0] = tnav
    for sl, short, h1, cs in TOPICS:
        its = [(d['date'], it) for d in days for it in d['items'] if it['cat'] in cs]
        if not its: continue
        p = f'{H}{sl}/'
        lis = ''.join(f'<li class="ca"><span class="cacat">{e(dlong(iso))} · {e(it["cat"])}</span>{ca_for(it)}<p>{e(it["text"])}{src(it)} <a class="small" href="{dpath(iso)}">Full day →</a></p></li>' for iso, it in its)
        others = ''.join(f'<a href="{H}{t[0]}/">{t[1]}</a>' for t in TOPICS if t[0] != sl)
        body = f"""<section><div class="wrap"><p class="eyebrow">Current affairs by topic</p><h1>Latest {e(h1)}</h1>
<p class="lead">{len(its)} {e(short.lower())} news items for SSC, Railway, Bank, Defence, UPSC and State PSC exams, newest first, each with its official or reputable source. Updated with every new day of current affairs.</p>
<p class="updated">Latest item: {e(dlong(its[0][0]))}</p>
<nav class="ctoc" aria-label="Other topics">{others}<a href="{mpath(mkey(days[0]['date']))}">Monthly round-up</a></nav>
<ul class="cal">{lis}</ul>
<div class="panel"><h2>Test yourself</h2><div class="btns" style="margin-top:8px"><a class="btn" href="{dpath(days[0]['date'])}#quiz">Today's current affairs quiz</a><a class="btn ghost" href="{mpath(mkey(days[0]['date']))}#quiz">{e(mname(mkey(days[0]['date'])))} revision quiz</a><a class="btn ghost" href="/question-of-the-day/">Question of the day</a></div></div>
<div data-share="{e(h1)} for govt exams, with sources: https://www.a2zprep.in{p}" data-lead="Share with your study group."></div>
</div></section>"""
        write(p, page(p, f'Latest {h1} for Govt Exams, with Quiz | A2Z Prep',
                      f'{h1} for SSC, Railway, Bank, UPSC and State PSC exams: {len(its)} news items, newest first, with sources and quizzes.',
                      body, crumbs=[('/', 'Home'), (H, 'Current affairs'), (p, short)], nav=H))
    # hub
    latest = days[0]
    lq = latest.get('quiz', [])
    # the 14 days before the latest one, combined into one section grouped by topic, with one quiz
    lim = (_dt.date.fromisoformat(latest['date']) - _dt.timedelta(days=14)).isoformat()
    wk = sorted([d for d in days[1:] if d['date'] >= lim], key=lambda d: d['date'], reverse=True)
    recent, wq = '', []
    if wk:
        wcat = {}
        for d in wk:
            for it in d['items']:
                wcat.setdefault(it['cat'], []).append((d['date'], it))
        word = sorted(wcat, key=lambda c: (-len(wcat[c]), c))
        wid = lambda c: 'w-' + re.sub(r'[^a-z]+', '-', c.lower()).strip('-')
        r = 0
        while len(wq) < 15 and any(r < len(d.get('quiz', [])) for d in wk):
            wq += [d['quiz'][r] for d in wk if r < len(d.get('quiz', []))]
            r += 1
        wq = wq[:15]
        recent = ('<h2 id="earlier">Recent news (last two weeks)</h2>'
                  f'<p class="muted">All {sum(len(d["items"]) for d in wk)} news items from the two weeks before the latest news, in one place, grouped by topic. The date is above each item.</p>'
                  f'<nav class="ctoc" aria-label="Topics">' + ''.join(f'<a href="#{wid(c)}">{e(c)} ({len(wcat[c])})</a>' for c in word) + (f'<a href="#quiz2">Quiz</a>' if wq else '') + '</nav>'
                  + ''.join(f'<h3 id="{wid(c)}">{e(c)}</h3><ul class="cal">' + ''.join(f'<li class="ca"><span class="cacat">{e(dlong(iso))}</span><p>{e(it["text"])}{src(it)}</p></li>' for iso, it in wcat[c]) + '</ul>' for c in word)
                  + (f'<h2 id="quiz2">Revision quiz: {len(wq)} questions</h2>' + quiz(wq, 'caq2', f'in the two-week current affairs quiz on A2Z Prep. Try it: https://www.a2zprep.in/current-affairs/') if wq else '')
                  + '<p class="small muted" style="margin-top:10px">Every day also has its own page with its quiz: open them from the monthly round-ups below.</p>')
    mlinks = ''.join(f'<a href="{mpath(k)}"><span class="n" aria-hidden="true">📅</span><b>{e(mname(k))}</b><small>{sum(len(d["items"]) for d in months[k])} news items, {len(months[k])} days, with a quiz</small></a>' for k in mkeys)
    _, _, secs = _md_split(open(os.path.join(TOOLS, 'books', 'th', 'current.md'), encoding='utf-8').read())
    dig = [(t.replace('Current Affairs Digest: ', ''), h) for t, h in secs if t.startswith('Current Affairs Digest')]
    _cat = lambda t: f'<p><a href="/mock-tests/current-affairs-{t.lower().replace(" ", "-")}-test/">Take the {e(t)} test: 30 questions with solutions →</a></p>' if os.path.exists(os.path.join(TOOLS, 'mocks', _caf(t))) else ''
    mon = ''.join(f'<details class="panel camon"><summary><b>{e(t)}</b></summary><div class="prose">{h}{_cat(t)}</div></details>' for t, h in dig)
    ca_exp, ca_ld = DEEP.ca_explainer(globals())
    body = f"""<section><div class="wrap"><p class="eyebrow">Updated every morning</p><h1>Current Affairs Today: {_TODAY_LONG}</h1>
<p class="lead">The news most likely to be asked in SSC, Railway, Bank, Defence and State PSC exams: appointments, awards, sports, schemes, economy, reports and important days, each checked against official releases or reputable news. With a quick quiz every day.</p>
<nav class="ctoc" aria-label="On this page"><a href="#latest">Latest</a><a href="#quiz">Quiz</a><a href="#earlier">Recent news</a><a href="#months">Monthly round-ups</a></nav>
<h2 id="latest">Latest news</h2><p class="updated">Updated <time datetime="{latest["date"]}">{e(dlong(latest["date"]))}</time></p><ul class="cal">{cats(latest)}</ul>

{f'<h2 id="quiz">Quick quiz: {len(lq)} questions</h2>' + quiz(lq, 'caq', 'in the latest current affairs quiz on A2Z Prep. Try it: https://www.a2zprep.in/current-affairs/') if lq else ''}
<div class="panel"><h2>Current affairs by topic</h2><nav class="chips" style="display:flex;flex-wrap:wrap;gap:8px;margin-top:8px">{''.join(f'<a class="chip" href="{H}{t[0]}/">{t[1]}</a>' for t in TOPICS)}<a class="chip" href="/question-of-the-day/">Question of the day</a><a class="chip" href="/daily-quiz/">Daily quiz</a></nav></div>
{recent}
{ca_exp}<h2 id="months">Monthly round-ups</h2><p class="muted">Every news item of the month, grouped by topic, with a revision quiz.</p><div class="chlist">{mlinks}</div>
{('<h2>Monthly digests from the study notes</h2><p class="muted">The most exam-relevant facts of each month, in short. For the full framework (which news gets asked and the static GK behind it) read the <a href="/study/current-affairs/">current affairs chapter</a>.</p>' + mon) if mon else ''}
<div data-share="Daily current affairs for govt exams, with a quiz: https://www.a2zprep.in/current-affairs/" data-lead="Share with your study group."></div>
</div></section>"""
    write(H, page(H, 'Daily Current Affairs for SSC, Railway, Bank Exams, with Quiz | A2Z Prep',
                  'Daily current affairs for government exams: appointments, awards, sports, economy, schemes and important days, checked against official sources, with a daily quiz and monthly round-ups.',
                  body, crumbs=[('/', 'Home'), (H, 'Current affairs')], jsonld=[ca_ld], nav=H))


BOARDCTA = '<a class="boardcta" href="/school/class-10/board-exam/"><span>🎯</span><span><b>CBSE Class 10 board exam 2027</b><small>Maths on 17 Feb, Science on 22 Feb. Important questions with answers for every chapter →</small></span></a>'
BOARD = dict(start='2027-02-16', end='2027-03-09', maths='2027-02-17', science='2027-02-22',
             src=['News On AIR: CBSE releases 2027 board exam date sheet', 'https://newsonair.gov.in/cbse-releases-2027-board-exam-date-sheet-exams-begin-16th-february/'])


def build_board():
    """CBSE Class 10 board revision: hub + one page per chapter with a 2-minute summary and board-style questions."""
    import sys as _s
    _s.path.insert(0, os.path.join(TOOLS, 'school'))
    import board10
    CL = SCHOOL_CL[10]
    H = '/school/class-10/board-exam/'
    kinds = {'MCQ': 'Multiple choice', 'AR': 'Assertion–reason', 'SA': 'Short answer', 'LA': 'Long answer', 'CASE': 'Case-based'}
    def summary(h):
        k = re.search(r'<div class="key"><b>In one line:</b>\s*(.*?)</div>', h, re.S)
        ideas = re.search(r'<h2>Key ideas</h2>\s*(<ul.*?</ul>)', h, re.S)
        fbs = re.findall(r'<div class="fbox">.*?</div>', h, re.S)
        return ((f'<div class="bigidea"><span class="bi-ic" aria-hidden="true">💡</span><div><p class="bi-k">The chapter in one line</p><p class="bi-t">{k.group(1).strip()}</p></div></div>' if k else '')
                + ''.join(f'<div class="rule"><p class="rk">📐 Must-know rules</p><div class="rb">{re.sub(r"</?div[^>]*>", "", f)}</div></div>' for f in fbs[:2])
                + (f'<h2 class="sh"><span class="si">⭐</span>Points examiners look for</h2><div class="prose">{ideas.group(1)}</div>' if ideas else ''))
    rows = {'maths': [], 'science': []}
    for sub in ('maths', 'science'):
        chs = CL[sub]
        for i, (sl, n, t, sm, h) in enumerate(chs):
            qs = board10.BQ.get(sl)
            if not qs:
                continue
            total = sum(q[1] for q in qs)
            qh = ''
            for j, (kd, mk, q, opts, ans) in enumerate(qs, 1):
                oh = ('<ol class="bq-o" type="a">' + ''.join(f'<li>{o}</li>' for o in opts) + '</ol>') if opts else ''
                qh += (f'<div class="bq"><div class="bq-h"><span class="bq-n">Q{j}</span><span class="bq-k">{kinds[kd]}</span><span class="bq-m">{mk} mark{"s" if mk > 1 else ""}</span></div>'
                       f'<p class="bq-q">{q}</p>{oh}<details class="bq-a"><summary>Show model answer</summary><div>{ans}</div></details></div>')
            prev = chs[i - 1] if i else None; nxt = chs[i + 1] if i + 1 < len(chs) else None
            nav_ = '<nav class="chnav">' + (f'<a href="{H}{prev[0]}/">← {e(prev[2])}</a>' if prev else '') + (f'<a href="{H}{nxt[0]}/">{e(nxt[2])} →</a>' if nxt else '') + '</nav>'
            subn = 'Maths' if sub == 'maths' else 'Science'
            exam_d = BOARD[sub]
            body = f"""<section><div class="wrap lesson-sec sub-{sub}">
<div class="chero"><div class="ch-n" aria-hidden="true"><small>Chapter</small>{n}</div><div class="ch-t"><p class="ch-e">CBSE Class 10 {subn} · Board revision</p><h1>{e(t)}: Important Questions and Quick Revision</h1>
<p class="ch-s">A 2-minute summary and {len(qs)} board-style questions ({total} marks) with model answers.</p>
<p class="ch-m"><span class="cdown" data-d="{exam_d}" data-ev="{subn} paper"></span></p></div></div>
<nav class="ctoc" aria-label="On this page"><a href="#rev">Revise</a><a href="#qs">Questions</a><a href="/school/class-10/{sub}/{sl}/">Full lesson</a></nav>
<h2 class="sh" id="rev"><span class="si">⚡</span>Revise in 2 minutes</h2>{summary(h)}
<h2 class="sh" id="qs"><span class="si">📝</span>Board-style questions</h2>
<p class="muted">Try each question on paper first, then open the model answer. Write steps the way the marking scheme rewards: formula, substitution, working, answer with units.</p>
{qh}
<div class="btns" style="margin:18px 0"><a class="btn" href="/school/class-10/{sub}/{sl}/#practice">Practise more on this chapter</a><a class="btn ghost" href="{H}">All chapters</a></div>
<div data-share="CBSE Class 10 {subn} board revision: {e(t)}, important questions with answers https://www.a2zprep.in{H}{sl}/" data-lead="Share with your classmates."></div>
{nav_}
<p class="small muted src">Questions and answers are original, written by A2Z Prep in the CBSE question format; they are not from CBSE papers. Follow your school and the official CBSE sample papers at cbseacademic.nic.in.</p>
</div></section>"""
            path = f'{H}{sl}/'
            write(path, page(path, f'{t} Class 10 Important Questions with Answers (CBSE 2027) | A2Z Prep',
                             f'CBSE Class 10 {subn} {t}: quick revision summary, key formulas and board-style questions (MCQ, assertion-reason, short and long answer) with model answers for the 2027 board exam.',
                             body, crumbs=[('/', 'Home'), ('/school/', 'School'), ('/school/class-10/', 'Class 10'), (H, 'Board revision'), (path, t)], nav='/school/'))
            rows[sub].append(f'<a href="{path}"><span class="n">{n}</span><b>{e(t)}</b><small>{len(qs)} board-style questions with answers</small></a>')
    d = lambda iso: _dnice(iso)
    body = f"""<section><div class="wrap lesson-sec sub-maths">
<div class="chero"><div class="ch-n" aria-hidden="true"><small>CBSE</small>2027</div><div class="ch-t"><p class="ch-e">Class 10 board exam</p><h1>CBSE Class 10 Board Exam 2027: Maths and Science Revision</h1>
<p class="ch-s">Every chapter: a 2-minute summary, must-know formulas and board-style questions with model answers.</p>
<p class="ch-m"><span class="cdown" data-d="{BOARD['maths']}" data-ev="Maths, {d(BOARD['maths'])}"></span><span class="cdown" data-d="{BOARD['science']}" data-ev="Science, {d(BOARD['science'])}"></span></p></div></div>
<div class="panel"><h2>Exam dates</h2><ul class="clean" style="margin-top:8px"><li>Class 10 Phase 1 board exams: <b>{d(BOARD['start'])} to {d(BOARD['end'])}</b>, papers start at 10:30 am.</li><li><b>Mathematics</b> (Standard and Basic): {d(BOARD['maths'])}. <b>Science</b>: {d(BOARD['science'])}.</li><li>Under CBSE's two-exam system, a second (improvement) exam is held later in the year for students who want to improve their scores.</li></ul>
<p class="small muted" style="margin-top:8px">Source: <a href="{BOARD['src'][1]}" rel="nofollow noopener" target="_blank">{BOARD['src'][0]}</a>. Always confirm dates on cbse.gov.in and with your school.</p></div>
<h2 class="sh" id="maths"><span class="si">📐</span>Maths chapters</h2><div class="chlist">{''.join(rows['maths'])}</div>
<h2 class="sh" id="science"><span class="si">🔬</span>Science chapters</h2><div class="chlist">{''.join(rows['science'])}</div>
<div class="panel"><h2>How to use these pages in the last weeks</h2><ol class="clean" style="margin-top:8px"><li>Read the 2-minute summary and the formulas aloud.</li><li>Write the answers to the questions on paper before opening the model answers.</li><li>For anything you got wrong, open the full lesson and practise that chapter until you reach level 3.</li><li>In the final week, solve the official CBSE sample papers at cbseacademic.nic.in under exam timing.</li></ol></div>
<div data-share="Free CBSE Class 10 board revision for Maths and Science, every chapter with important questions: https://www.a2zprep.in{H}" data-lead="Share with your class group."></div>
</div></section>"""
    write(H, page(H, 'CBSE Class 10 Board Exam 2027: Important Questions, Maths and Science | A2Z Prep',
                  'Free CBSE Class 10 board exam 2027 revision: chapter-wise important questions with model answers, key formulas and quick summaries for every Maths and Science chapter. Maths on 17 February, Science on 22 February 2027.',
                  body, crumbs=[('/', 'Home'), ('/school/', 'School'), ('/school/class-10/', 'Class 10'), (H, 'Board revision')], nav='/school/'))



def build_midpapers(c, chs):
    """Three 40-question practice papers a subject for Classes 6 to 9, from the chapter practice (tools/school/mid.json)."""
    import random as _r, collections
    D = json.load(open(os.path.join(TOOLS, 'school', 'mid.json'), encoding='utf-8')); out = {}
    for sub, name in (('maths', 'Maths'), ('science', 'Science')):
        R = _r.Random(f'{c}{sub}'); by = collections.defaultdict(list); T = dict(chs[sub]); used = set(); L_ = []
        for q in D[f'{c}{sub[0]}']: by[(q['c'], q['l'])].append(q)
        for v in by.values(): R.shuffle(v)
        cl = [x for x in T if any(by.get((x, l)) for l in (0, 1, 2))]
        for no in (1, 2, 3):
            secs = []; sig = set()
            for nm, lv, k in (('Section A', (0, 1), 25), ('Section B', (2, 1), 15)):
                qs = []; i = 0; ch = cl[:]; R.shuffle(ch); lim = 1
                while len(qs) < k and i < 4000:
                    x = ch[i % len(ch)]; i += 1
                    if i == 1500: sig = set()
                    q = next((q for l in lv for q in by.get((x, l), []) if q['q'] not in used and re.sub(r'[\d.,/₹−-]+', '#', q['q'])[:40] not in sig), None)
                    if not q: continue
                    used.add(q['q']); sig.add(re.sub(r'[\d.,/₹−-]+', '#', q['q'])[:40]); qs.append(q)
                secs.append((nm, qs))
            if sum(len(q) for _, q in secs) == 40: L_.append((no, secs))
        out[sub] = [(f'/school/class-{c}/{sub}/practice-paper-{no}/', f'Class {c} {name} Practice Paper {no}') for no, _ in L_]
        for (no, secs), (MP, tt) in zip(L_, out[sub]):
            n = 0; qh = ''
            for nm, qs in secs:
                qh += f'<h2 class="sh">{nm}</h2><p class="muted">{len(qs)} questions of 1 mark each{" (harder)" if nm.endswith("B") else ""}</p>'
                for q in qs:
                    n += 1; t = q['q'].strip(); t = t[:-1].rstrip() + ' ________.' if t.endswith('…') else t
                    qh += (f'<div class="bq"><div class="bq-h"><span class="bq-n">Q{n}</span><span class="bq-m">{e(T[q["c"]])}</span></div><div class="bq-q">{t}</div><ol class="bq-o" type="a">' + ''.join(f'<li>{o}</li>' for o in q['o'])
                           + f'</ol><details class="bq-a"><summary>Show answer</summary><div><b>{q["a"]}</b>{q["s"]}</div></details></div>')
            oth = ''.join(f'<a class="chip" href="{u}">{e(t)}</a>' for u, t in out[sub] if u != MP)
            body = (f'<section><div class="wrap lesson-sec sub-{sub}"><div class="chero"><div class="ch-n" aria-hidden="true"><small>Paper</small>{no}</div><div class="ch-t"><p class="ch-e">Class {c} · {name}</p><h1>{e(tt)} with Solutions</h1>'
                    f'<p class="ch-s">40 multiple-choice questions from all the chapters of the Class {c} {name} book.</p><p class="ch-m"><span>⏱ 1 hour</span><span>📝 40 marks</span></p></div></div>'
                    f'<div class="panel"><h2>Before you start</h2><ul class="clean" style="margin-top:8px"><li>Section A has 25 questions and Section B has 15 harder ones. Each carries 1 mark.</li><li>The questions are from our chapter practice. School exams also have questions with written answers, so practise those from your textbook too.</li></ul>'
                    '<div class="btns" style="margin-top:10px"><button type="button" class="btn" id="pp-timer" data-mins="60">Start 1h timer</button><button type="button" class="btn ghost" id="pp-all">Show all answers</button></div><p class="small muted" id="pp-left" aria-live="polite"></p></div>'
                    f'{qh}<div class="panel"><h2>More papers</h2><div class="chips" style="margin-top:8px">{oth}</div></div><nav class="chnav"><a href="/school/class-{c}/#{sub}">← All {name} chapters</a></nav>'
                    f'<div data-share="Free {e(tt)} with solutions: https://www.a2zprep.in{MP}" data-lead="Share with your classmates."></div></div></section>' + PP_JS)
            write(MP, page(MP, f'{tt} with Solutions (40 MCQs) | A2Z Prep', f'Free {tt}: 40 multiple-choice questions from all the chapters, with solutions and a 1-hour timer.', body,
                           crumbs=[('/', 'Home'), ('/school/', 'School'), (f'/school/class-{c}/', f'Class {c}'), (MP, tt)], nav='/school/'))
    return out


def build_school():
    """School section (Class 6–10): NCERT chapter lessons with adaptive practice. Each class: lessons module + maths/science practice JS."""
    import importlib.util, hashlib, sys as _s
    SD = os.path.join(TOOLS, 'school'); _s.path.insert(0, SD)
    def mod(name):
        spec = importlib.util.spec_from_file_location(name, os.path.join(SD, name + '.py')); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
    os.makedirs(os.path.join(ROOT, 'school'), exist_ok=True)
    jsf = [f for f in os.listdir(SD) if f.endswith('.js')]
    for f in jsf: shutil.copy(os.path.join(SD, f), os.path.join(ROOT, 'school', f))
    ver = hashlib.md5(b''.join(open(os.path.join(SD, f), 'rb').read() for f in sorted(jsf))).hexdigest()[:8]
    L10 = mod('lessons10'); import more10m, more10s, more10x
    MORE = {k: v + more10x.X.get(k, '') for k, v in {**more10m.M, **more10s.S}.items()}
    CL = {10: dict(maths=[(a, b, c, d, h.replace('</div>', '</div>' + MORE.get(a, ''), 1)) for a, b, c, d, h in L10.MATHS],
                   science=[(a, b, c, d, h.replace('</div>', '</div>' + MORE.get(a, ''), 1)) for a, b, c, d, h in L10.SCIENCE],
                   mbook='NCERT Mathematics, Class X', sbook='NCERT Science, Class X', mjs='c10m', mvar='SCHM', sjs='c10s', svar='SCHS', lib=False)}
    global SCHOOL_CL; SCHOOL_CL = CL
    for c in (9, 8, 7, 6):
        if os.path.exists(os.path.join(SD, f'class{c}.py')):
            m = mod(f'class{c}')
            CL[c] = dict(maths=m.MATHS, science=m.SCIENCE, mbook=m.MBOOK, sbook=m.SBOOK, mjs=f'c{c}m', mvar=f'SCHM{c}', sjs=f'c{c}s', svar=f'SCHS{c}', lib=True)
    prog_js = """<script>document.querySelectorAll('[data-sch]').forEach(function(a){try{var v=JSON.parse(localStorage.getItem('a2z-sch-'+a.getAttribute('data-sch'))||'null');if(v&&v.a){var s=document.createElement('span');s.className='pg';s.textContent='Practised: level '+(v.l+1)+' of 3 · '+v.c+'/'+v.a+' right';a.appendChild(s)}}catch(e){}})</script>"""
    cells = ''
    for c in range(6, 11):
        if c in CL:
            C = f'/school/class-{c}/'
            if c == 10:
                cells += f'<div><h3>Class 10</h3><p class="small" style="margin:6px 0 2px"><b>CBSE (NCERT)</b></p><a href="{C}#maths">Maths ({len(CL[c]["maths"])}) →</a><a href="{C}#science">Science ({len(CL[c]["science"])}) →</a><a href="{C}social-science/">Social Science (22) →</a><p class="small" style="margin:10px 0 2px"><b>Karnataka</b></p><a href="/school/karnataka-sslc/">SSLC Maths and Science →</a><a href="/school/karnataka-sslc/social-science/">SSLC Social Science (33) →</a><p class="small" style="margin:10px 0 2px"><b>Kerala SCERT (SSLC)</b></p><a href="/school/kerala-class-10/#maths">Maths (13) →</a><a href="/school/kerala-class-10/#physics">Physics, Chemistry, Biology (20) →</a></div>'
            else:
                cells += f'<div><h3>Class {c}</h3><a href="{C}#maths">Maths ({len(CL[c]["maths"])}) →</a><a href="{C}#science">Science ({len(CL[c]["science"])}) →</a><a href="{C}social-science/">Social Science ({dict([(6, 14), (7, 20), (8, 14), (9, 15)])[c]}) →</a><a href="/school/class-{9 if c == 9 else 8}/english-grammar/">English Grammar (8) →</a></div>'
        else:
            cells += f'<div><h3>Class {c}</h3><p class="soon">Coming soon</p></div>'
    cells2 = ''
    for c in (11, 12):
        cells2 += f'<div><h3>Class {c} Science ({"Plus One" if c == 11 else "Plus Two"})</h3><p class="small" style="margin:6px 0 2px"><b>CBSE and Kerala</b></p><a href="/school/class-{c}/#physics">Physics →</a><a href="/school/class-{c}/#chemistry">Chemistry →</a><a href="/school/class-{c}/#maths">Maths →</a><a href="/school/class-{c}/#biology">Biology →</a><a href="/school/class-{c}/#computer-science-kerala">Computer Science →</a></div>'
    cells2 += '<div><h3>Class 11 Commerce</h3><a href="/school/class-11/commerce/accountancy/">Accountancy →</a><a href="/school/class-11/commerce/business-studies/">Business Studies →</a><a href="/school/class-11/commerce/economics/">Economics →</a></div>'
    cells2 += '<div><h3>Class 12 Commerce</h3><a href="/school/class-12/commerce/accountancy/">Accountancy →</a><a href="/school/class-12/commerce/business-studies/">Business Studies →</a><a href="/school/class-12/commerce/economics/">Economics →</a><a href="/school/class-12/commerce/statistics/">Statistics →</a><a href="/school/class-12/commerce/basic-mathematics/">Basic Mathematics →</a><a href="/school/class-12/commerce/"><b>Mock papers and all notes →</b></a></div>'
    cells2 += '<div><h3>Class 12 Arts</h3><a href="/school/class-12/arts/#history">History →</a><a href="/school/class-12/arts/#political-science">Political Science →</a><a href="/school/class-12/arts/#geography">Geography →</a><a href="/school/class-12/arts/#sociology">Sociology →</a><a href="/school/class-12/arts/#psychology">Psychology →</a></div>'
    live = [c for c in range(6, 11) if c in CL]
    body = f'''<section><div class="wrap stack">
<div><p class="eyebrow">School · Class 6 to 12</p><h1>Learn each chapter, then practise until it sticks</h1>
<p class="lead">Short chapter lessons with diagrams that follow the new NCERT books (and the Kerala SCERT books for Class 10), and practice questions that get harder as you improve, each with a step-by-step solution. Free, no sign-up.</p>
<p class="gmore"><a href="/kids/">Class 1 to 5: maths and science games →</a> <a href="/olympiad/">Olympiads →</a> <a href="/sainik-school-entrance-exam-aissee/">Sainik School entrance →</a></p></div>
<div class="ctapair">{BOARDCTA}{KBOARDCTA}</div>
<nav class="ctoc" aria-label="Sections"><a href="#class-6-10">Class 6 to 10</a><a href="#class-11-12">Class 11 and 12</a></nav>
<div><h2 id="class-6-10">Class 6 to 10</h2><p class="muted small">Maths and Science chapter lessons with practice (NCERT; Kerala SCERT for Class 10).</p><div class="clsgrid">{cells}</div></div>
<div><h2 id="class-11-12">Class 11 and 12</h2><p class="muted small">Science (Physics, Chemistry, Maths, Biology, Computer Science), Commerce and Class 12 Arts.</p><div class="clsgrid">{cells2}</div></div>
<div class="panel"><h2>How it works</h2><ol style="margin-top:8px"><li><b>Read the lesson.</b> The chapter in one line, a step-by-step explanation with diagrams, key ideas, a worked example and common mistakes.</li><li><b>Practise.</b> Questions start at level 1. Get 4 of 5 right and you move up; miss 2 in a row and you step back.</li><li><b>Learn from every answer.</b> Each question has a full solution, so a wrong answer teaches you the method.</li></ol>
<p class="muted small" style="margin-top:8px">Books followed (2026–27): Class 6 Ganita Prakash and Curiosity; Class 7 and 8 Ganita Prakash Parts I and II and Curiosity; Class 9 Ganita Manjari Parts I and II and Exploration; Class 10 NCERT Mathematics and Science; Class 11 and 12 NCERT Physics, Chemistry, Mathematics and Biology. Questions are original, written for A2Z Prep. Progress is saved only in this browser.</p></div>
</div></section>'''
    write('/school/', page('/school/', 'School: Class 6 to 12 Maths and Science Lessons and Practice | A2Z Prep', f'Free NCERT chapter lessons with diagrams, adaptive practice and step-by-step solutions for Class {live[0]} to {live[-1]} Maths and Science.', body, crumbs=[('/', 'Home'), ('/school/', 'School')], nav='/school/'))
    for c, K in CL.items():
        C = f'/school/class-{c}/'
        SUBJ = {'maths': ('Maths', K['maths'], K['mjs'], K['mvar'], K['mbook']), 'science': ('Science', K['science'], K['sjs'], K['svar'], K['sbook'])}
        def chlist(sub):
            name, chs, pre, _, _ = SUBJ[sub]
            return '<div class="chlist">' + ''.join(f'<a href="{C}{sub}/{sl}/" data-sch="{pre}-{sl}"><span class="n">{n}</span><b>{e(t)}</b><small>{e(sm)}</small></a>' for sl, n, t, sm, _ in chs) + '</div>'
        others = ' · '.join(f'<a href="/school/class-{o}/">Class {o}</a>' for o in sorted(CL) if o != c)
        mid_ = build_midpapers(c, {k: [(x[0], x[2]) for x in SUBJ[k][1]] for k in SUBJ}) if c < 10 else {}
        mp_ = lambda k: ('<p style="margin-top:10px"><b>Full practice papers with solutions:</b> ' + ' · '.join(f'<a href="{u}">{e(t)}</a>' for u, t in mid_[k]) + '</p>') if mid_.get(k) else ''
        body = f'''<section><div class="wrap stack">
<div><p class="eyebrow">School · Class {c}</p><h1>Class {c} Maths and Science</h1><p class="lead">Every chapter of the NCERT Class {c} books: a short lesson with diagrams and adaptive practice with solutions.</p><p class="small">Other classes: {others}{' · <a href="/school/kerala-class-10/">Kerala SCERT Class 10 (SSLC)</a>' if c == 10 else ''}</p></div>{('<h2 style="margin-top:4px">Choose your board</h2>' + BOARDPICK + '<div class="ctapair">' + BOARDCTA + KBOARDCTA + '</div>') if c == 10 else ''}
<div><h2 id="maths">Maths</h2><p class="muted small">{K['mbook']}</p>{chlist('maths')}{mp_('maths')}</div>
<div><h2 id="science">Science</h2><p class="muted small">{K['sbook']}</p>{chlist('science')}{mp_('science')}</div>
{'<div class="panel"><h2>Social Science</h2><p style="margin-top:6px"><a href="/school/class-10/social-science/">Class 10 Social Science</a>: notes, questions with answers and practice papers for all 22 chapters of the NCERT books. Karnataka students: see the <a href="/school/karnataka-sslc/">SSLC Maths and Science list</a>.</p></div>' if c == 10 else ''}
{f'<div class="panel"><h2>Social Science and English</h2><p style="margin-top:6px"><a href="/school/class-{c}/social-science/">Class {c} Social Science</a>: notes, questions with answers and practice papers. <a href="/school/class-{9 if c == 9 else 8}/english-grammar/">English Grammar and Writing</a>: rules, questions and sample answers for {"Classes 9 and 10" if c == 9 else "Classes 6 to 8"}.</p></div>' if c < 10 else ''}
</div></section>{prog_js}'''
        write(C, page(C, f'Class {c} Maths and Science: Chapter Lessons and Practice | A2Z Prep', f'All Class {c} NCERT Maths and Science chapters with short lessons, diagrams, adaptive practice questions and step-by-step solutions. Free.', body, crumbs=[('/', 'Home'), ('/school/', 'School'), (C, f'Class {c}')], nav='/school/'))
        for sub, (name, chs, pre, var, book) in SUBJ.items():
            for i, (sl, n, t, sm, html_) in enumerate(chs):
                path = f'{C}{sub}/{sl}/'
                prv = chs[i - 1] if i else None; nxt = chs[i + 1] if i + 1 < len(chs) else None
                nav_ = '<div class="chnav">' + (f'<a href="{C}{sub}/{prv[0]}/">← Chapter {prv[1]}: {e(prv[2])}</a>' if prv else '<span></span>') + (f'<a href="{C}{sub}/{nxt[0]}/">Chapter {nxt[1]}: {e(nxt[2])} →</a>' if nxt else f'<a href="{C}">All Class {c} chapters →</a>') + '</div>'
                lib = f'<script src="/school/mlib.js?v={ver}"></script>' if K['lib'] else ''
                from beautify import beautify, stats
                pretty, toc = beautify(html_); mins, nfig = stats(html_)
                anim = c == 10
                if anim:
                    toc = [('watch', 'Watch')] + list(toc)
                    pretty = pretty.replace('<h2 class="sh" id="learn"', '<h2 class="sh" id="watch"><span class="si" aria-hidden="true">🎬</span>Watch it happen</h2><div class="anim" data-anim="' + sl + '"><p class="muted">Loading animation…</p></div><h2 class="sh" id="learn"', 1)
                chips = ''.join(f'<a href="#{a}">{b}</a>' for a, b in toc) + (f'<a href="/school/class-10/board-exam/{sl}/">Board questions</a>' if c == 10 else '') + '<a href="#practice" class="go">Practise →</a>'
                body = f'''<section><div class="wrap lesson-sec sub-{sub}">
<div class="chero"><div class="ch-n" aria-hidden="true"><small>Chapter</small>{n}</div><div class="ch-t">
<p class="ch-e">Class {c} · {name}</p><h1>{e(t)}</h1><p class="ch-s">{e(sm)}</p>
<p class="ch-m"><span>⏱ {mins} min read</span>{f'<span>🖼 {nfig} diagram{"s" if nfig != 1 else ""}</span>' if nfig else ''}<span>🎯 practice with solutions</span></p></div></div>
<nav class="ctoc" aria-label="On this page">{chips}</nav>
{pretty}
<p class="small muted src">Based on {book}. Explanations are written by A2Z Prep.</p>
<h2 class="sh" id="practice"><span class="si" aria-hidden="true">🎯</span>Practise this chapter</h2>
<p class="muted sp-intro">Questions get harder when you get 4 of the last 5 right, and easier after 2 misses in a row. Stuck? Tap <b>Show solution</b>.</p>
<div class="sp" id="sp"><div class="sp-top"><span class="sp-lv"></span><span class="sp-meter" aria-hidden="true"></span></div><div class="sp-st"></div>
<div class="sp-q" aria-live="polite"></div><div class="sp-o"></div><div class="sp-fb" aria-live="polite"></div><div class="sp-sol" hidden></div>
<div class="sp-btns"><button type="button" class="btn ghost sp-show">Show solution</button><button type="button" class="btn sp-next" hidden>Next question →</button><button type="button" class="btn ghost sp-reset">Restart at level 1</button></div></div>
<div data-share="Free Class {c} {name} lesson with diagrams and practice: {e(t)} https://www.a2zprep.in/school/class-{c}/{sub}/{sl}/" data-lead="Share this chapter with your classmates."></div>
{nav_}
</div></section>
{lib}<script src="/school/{pre}.js?v={ver}"></script><script>window.SCH=Object.assign({{id:'{pre}-{sl}'}},window.{var}['{sl}']);</script><script src="/school/school.js?v={ver}"></script>''' + (f'<script src="/school/anim.js?v={ver}"></script><script src="/school/anim10{"m" if sub == "maths" else "s"}.js?v={ver}"></script>' if anim else '')
                write(path, page(path, f'{t}: Class {c} {name} Lesson and Practice | A2Z Prep', f'Class {c} {name} Chapter {n}, {t}: {sm} Short NCERT lesson with diagrams, adaptive practice questions and step-by-step solutions.',
                                 body, crumbs=[('/', 'Home'), ('/school/', 'School'), (C, f'Class {c}'), (path, f'{name}: {t}')], nav='/school/'))


KER_W = {  # SSLC 2026 unit weightage (scores) published by SCERT Kerala
    'maths': {'arithmetic-sequences': 7, 'circles-and-angles': 7, 'arithmetic-sequences-and-algebra': 8, 'mathematics-of-chance': 5, 'second-degree-equations': 4, 'trigonometry': 8, 'coordinates': 5, 'tangents': 7, 'polynomials-and-equations': 4, 'circles-and-lines': 5, 'geometry-and-algebra': 8, 'solids': 6, 'statistics': 6},
    'physics': {'sound-waves': 6, 'lenses': 5, 'world-of-colours-and-vision': 6, 'magnetic-effect-of-electric-current': 6, 'electric-energy': 6, 'electromagnetic-induction': 6, 'mechanical-advantage': 5},
    'chemistry': {'nomenclature-and-isomerism': 6, 'reactions-of-organic-compounds': 5, 'periodic-table-and-electron-configuration': 6, 'gas-laws-and-mole-concept': 6, 'electrochemistry': 5, 'metals': 5, 'compounds-of-industrial-importance': 7},
    'biology': {'genetics-of-life': 6, 'paths-of-evolution': 8, 'behind-sensations': 7, 'chemoreception-in-organisms': 7, 'immunity-and-healthcare': 7, 'biology-and-technology': 5}}
KER_ANIM = {'arithmetic-sequences': 'arithmetic-progressions', 'second-degree-equations': 'quadratic-equations', 'trigonometry': 'trigonometry', 'coordinates': 'coordinate-geometry',
            'tangents': 'circles', 'solids': 'surface-areas-and-volumes', 'statistics': 'statistics', 'mathematics-of-chance': 'probability', 'polynomials-and-equations': 'polynomials',
            'lenses': 'light', 'magnetic-effect-of-electric-current': 'magnetic-effects', 
            'genetics-of-life': 'heredity',}
KER_WSRC = 'https://xylemlearning.com/news/kerala-sslc-subject-wise-weightage-2026/'


def build_kerala():
    """Kerala SCERT Class 10 (SSLC): Maths, Physics, Chemistry, Biology lessons from the new textbooks, with practice."""
    import hashlib, sys as _s
    SD = os.path.join(TOOLS, 'school'); _s.path.insert(0, SD)
    import kerala10 as KM, kerala10s as KS
    from beautify import beautify, stats
    jsf = sorted(f for f in os.listdir(SD) if f.endswith('.js'))
    for f in jsf: shutil.copy(os.path.join(SD, f), os.path.join(ROOT, 'school', f))
    ver = hashlib.md5(b''.join(open(os.path.join(SD, f), 'rb').read() for f in jsf)).hexdigest()[:8]
    C = '/school/kerala-class-10/'
    SUBJ = [('maths', 'Mathematics', KM.MATHS, KM.MBOOK, 'k10m', 'SCHK10M', 80), ('physics', 'Physics', KS.PHYSICS, KM.PBOOK, 'k10s', 'SCHK10S', 40),
            ('chemistry', 'Chemistry', KS.CHEMISTRY, KM.CBOOK, 'k10s', 'SCHK10S', 40), ('biology', 'Biology', KS.BIOLOGY, KM.BBOOK, 'k10s', 'SCHK10S', 40)]
    sections = ''
    for sub, name, chs, book, pre, var, tot in SUBJ:
        rows = ''.join(f'<a href="{C}{sub}/{sl}/" data-sch="{pre}-{sl}"><span class="n">{n}</span><b>{e(t)}</b><small>{e(sm)} <span class="kw">SSLC weightage: {KER_W[sub][sl]} of {tot}</span></small></a>' for sl, n, t, sm, _ in chs)
        sections += f'<div><h2 id="{sub}">{name}</h2><p class="muted small">{e(book)} · {len(chs)} chapters</p><div class="chlist">{rows}</div></div>'
    prog_js = """<script>document.querySelectorAll('[data-sch]').forEach(function(a){try{var v=JSON.parse(localStorage.getItem('a2z-sch-'+a.getAttribute('data-sch'))||'null');if(v&&v.a){var s=document.createElement('span');s.className='chdone';s.textContent='✓ '+v.a+' practised';a.appendChild(s)}}catch(e){}})</script>"""
    tabs = ''.join(f'<a href="#{x[0]}">{x[1]}</a>' for x in SUBJ)
    faqs = [('Does this follow the new Kerala SCERT Class 10 textbooks?', 'Yes. The chapters follow the new SCERT Standard X textbooks introduced from 2025: Mathematics (13 chapters), Physics (7), Chemistry (7) and Biology (6), in the same order and with the same chapter names as Parts 1 and 2 of the books.'),
            ('What is the SSLC weightage of each chapter?', 'Each chapter shows its score in the SSLC 2026 unit weightage published by SCERT Kerala: Mathematics out of 80, and Physics, Chemistry and Biology out of 40 each. Check SCERT’s weightage for the 2027 exam when it is published.'),
            ('Is it in Malayalam medium?', 'The lessons are in English. Scientific terms are the same as in the English medium textbook.'),
            ('Is it free?', 'Yes. Every lesson and practice question is free, with no sign-up. Your practice progress is saved in your browser.')]
    fq, fld = faq_block(faqs)
    body = (f'<section><div class="wrap stack"><div><p class="eyebrow">School · Kerala syllabus · SSLC</p><h1>Kerala SCERT Class 10 Maths and Science</h1>'
            '<p class="lead">All 33 chapters of the new SCERT Standard X textbooks: Mathematics, Physics, Chemistry and Biology. Each chapter has a short lesson with diagrams, a worked example, common mistakes and practice questions with step-by-step solutions.</p>'
            f'</div>{KBOARDCTA}<nav class="ctoc" aria-label="Subjects" style="flex-wrap:wrap;overflow:visible">{tabs}</nav>{sections}'
            '<div class="panel"><h2>How to use this for the SSLC exam</h2><ul class="clean" style="margin-top:8px"><li>Read the lesson alongside your textbook chapter: it explains the ideas in simple steps; it does not replace the textbook activities.</li><li>Practise until you reach level 3 in each chapter. The questions get harder as you get them right.</li><li>Give more time to chapters with higher weightage, but do not skip any: every chapter has questions in the exam.</li></ul>'
            f'<p class="small muted" style="margin-top:8px">Chapter weightage: SSLC 2026 unit weightage published by SCERT Kerala (<a href="{KER_WSRC}" rel="nofollow noopener" target="_blank">as reproduced here</a>). Lessons and questions are written by A2Z Prep; they are not copied from the textbook.</p></div>'
            f'{fq}<div data-share="Free Kerala SCERT Class 10 (SSLC) Maths, Physics, Chemistry and Biology lessons with practice: https://www.a2zprep.in{C}" data-lead="Share with your SSLC classmates."></div></div></section>{prog_js}')
    write(C, page(C, 'Kerala SCERT Class 10 (SSLC) Maths, Physics, Chemistry, Biology: Free Lessons | A2Z Prep',
                  'Free lessons and practice for all 33 chapters of the new Kerala SCERT Class 10 textbooks: Mathematics, Physics, Chemistry and Biology, with SSLC chapter weightage.',
                  body, crumbs=[('/', 'Home'), ('/school/', 'School'), (C, 'Kerala Class 10')], jsonld=[fld], nav='/school/'))
    for sub, name, chs, book, pre, var, tot in SUBJ:
        for i, (sl, n, t, sm, html_) in enumerate(chs):
            path = f'{C}{sub}/{sl}/'
            prv = chs[i - 1] if i else None; nxt = chs[i + 1] if i + 1 < len(chs) else None
            nav_ = '<div class="chnav">' + (f'<a href="{C}{sub}/{prv[0]}/">← Chapter {prv[1]}: {e(prv[2])}</a>' if prv else '<span></span>') + (f'<a href="{C}{sub}/{nxt[0]}/">Chapter {nxt[1]}: {e(nxt[2])} →</a>' if nxt else f'<a href="{C}#{sub}">All {name} chapters →</a>') + '</div>'
            pretty, toc = beautify(html_); mins, nfig = stats(html_)
            an = KER_ANIM.get(sl)
            if an:
                toc = [('watch', 'Watch')] + list(toc)
                pretty = pretty.replace('<h2 class="sh" id="learn"', '<h2 class="sh" id="watch"><span class="si" aria-hidden="true">🎬</span>Watch it happen</h2><div class="anim" data-anim="' + an + '"><p class="muted">Loading animation…</p></div><h2 class="sh" id="learn"', 1)
            chips = ''.join(f'<a href="#{a}">{b}</a>' for a, b in toc) + '<a href="#practice" class="go">Practise →</a>'
            subcls = 'maths' if sub == 'maths' else 'science'
            libs = f'<script src="/school/mlib.js?v={ver}"></script>' + (f'<script src="/school/c10m.js?v={ver}"></script>' if sub == 'maths' else '')
            plural = 's' if nfig != 1 else ''
            figs = f'<span>🖼 {nfig} diagram{plural}</span>' if nfig else ''
            body = (f'<section><div class="wrap lesson-sec sub-{subcls}"><div class="chero"><div class="ch-n" aria-hidden="true"><small>Chapter</small>{n}</div><div class="ch-t">'
                    f'<p class="ch-e">Kerala SCERT Class 10 · {name}</p><h1>{e(t)}</h1><p class="ch-s">{e(sm)}</p>'
                    f'<p class="ch-m"><span>⏱ {mins} min read</span>{figs}<span>📝 SSLC weightage {KER_W[sub][sl]}/{tot}</span><span>🎯 practice with solutions</span></p></div></div>'
                    f'<nav class="ctoc" aria-label="On this page">{chips}</nav>{pretty}'
                    f'<p class="small muted src">Follows the chapter “{e(t)}” of the {e(book)}. Explanations and questions are written by A2Z Prep.</p>'
                    '<h2 class="sh" id="practice"><span class="si" aria-hidden="true">🎯</span>Practise this chapter</h2>'
                    '<p class="muted sp-intro">Questions get harder when you get 4 of the last 5 right, and easier after 2 misses in a row. Stuck? Tap <b>Show solution</b>.</p>'
                    '<div class="sp" id="sp"><div class="sp-top"><span class="sp-lv"></span><span class="sp-meter" aria-hidden="true"></span></div><div class="sp-st"></div>'
                    '<div class="sp-q" aria-live="polite"></div><div class="sp-o"></div><div class="sp-fb" aria-live="polite"></div><div class="sp-sol" hidden></div>'
                    '<div class="sp-btns"><button type="button" class="btn ghost sp-show">Show solution</button><button type="button" class="btn sp-next" hidden>Next question →</button><button type="button" class="btn ghost sp-reset">Restart at level 1</button></div></div>'
                    f'<div data-share="Free Kerala SCERT Class 10 {name} lesson with practice: {e(t)} https://www.a2zprep.in{path}" data-lead="Share this chapter with your classmates."></div>'
                    f'{nav_}</div></section>'
                    f'{libs}<script src="/school/{pre}.js?v={ver}"></script><script>window.SCH=Object.assign({{id:\'{pre}-{sl}\'}},window.{var}[\'{sl}\']);</script><script src="/school/school.js?v={ver}"></script>'
                    + (f'<script src="/school/anim.js?v={ver}"></script><script src="/school/anim10{"m" if sub == "maths" else "s"}.js?v={ver}"></script>' if an else ''))
            write(path, page(path, f'{t}: Kerala SCERT Class 10 {name} Lesson and Practice | A2Z Prep', f'Kerala SCERT Class 10 {name} Chapter {n}, {t}: {sm} Free lesson with diagrams, practice questions and solutions for SSLC.',
                             body, crumbs=[('/', 'Home'), ('/school/', 'School'), (C, 'Kerala Class 10'), (path, f'{name}: {t}')], nav='/school/'))


KBOARD = dict(chemistry='2027-03-08', physics='2027-03-12', biology='2027-03-18', maths='2027-03-30', start='2027-03-01', end='2027-03-30',
              src=['Sakshi Education: Kerala SSLC time table 2027', 'https://education.sakshi.com/en/class/education-news/kerala-10th-class-exams-time-table-2027-released-check-exam-schedule-202494'])
KBOARDCTA = '<a class="boardcta kerala" href="/school/kerala-class-10/sslc-exam/"><span>📘</span><span><b>Kerala SSLC exam 2027</b><small>Chemistry 8 Mar, Physics 12 Mar, Biology 18 Mar, Maths 30 Mar. Model papers with answers →</small></span></a>'
BOARDPICK = ('<div class="bpick"><a href="/school/class-10/#maths"><b>CBSE (NCERT)</b><small>Maths and Science lessons, board revision and model papers</small></a>'
             '<a href="/school/kerala-class-10/"><b>Kerala SCERT (SSLC)</b><small>Maths, Physics, Chemistry, Biology lessons and SSLC model papers</small></a></div>')



PP_JS = """<script>(function(){var t=document.getElementById('pp-timer'),l=document.getElementById('pp-left'),a=document.getElementById('pp-all'),iv;
t.addEventListener('click',function(){if(iv){clearInterval(iv);iv=null;t.textContent='Restart timer';return}var end=Date.now()+(+t.dataset.mins)*60000;t.textContent='Stop timer';
iv=setInterval(function(){var s=Math.max(0,Math.round((end-Date.now())/1000));l.textContent='Time left: '+Math.floor(s/3600)+'h '+Math.floor(s%3600/60)+'m '+(s%60)+'s';if(!s){clearInterval(iv);iv=null;l.textContent='Time is up. Put your pen down and check your answers.'}},1000)});
a.addEventListener('click',function(){var ds=document.querySelectorAll('details.bq-a'),open=a.dataset.o!=='1';ds.forEach(function(x){x.open=open});a.dataset.o=open?'1':'0';a.textContent=open?'Hide all answers':'Show all answers'})})();</script>"""


def build_extra():
    """More school subjects from tools/school/ex/*.txt, the Class 11 commerce and Class 12 arts hubs, and the Karnataka SSLC list."""
    import sys as _s
    if os.path.join(TOOLS, 'school') not in _s.path: _s.path.insert(0, os.path.join(TOOLS, 'school'))
    import extra as EX
    info = EX.build(globals())
    hm = lambda *x: [('/', 'Home'), ('/school/', 'School')] + list(x)
    share = lambda t, P: f'<div data-share="{e(t)}: https://www.a2zprep.in{P}" data-lead="Share with your classmates."></div>'
    # Class 11 commerce
    P = '/school/class-11/commerce/'; ks = ['11-accountancy', '11-business-studies', '11-economics']
    rows = ''.join(f'<a href="{info[k][0]}"><span class="n">{i + 1}</span><b>{e(info[k][1].replace("Class 11 ", ""))}</b><small>{info[k][2]} chapters, {info[k][3]} questions with answers, {info[k][4]} practice papers</small></a>' for i, k in enumerate(ks))
    body = (f'<section><div class="wrap stack"><div><p class="eyebrow">School · Class 11 · Commerce</p><h1>Class 11 Commerce: Notes and Questions</h1><p class="lead">Accountancy, Business Studies and Economics: revision notes for each chapter, questions with answers and full practice papers.</p>'
            '<p class="small muted">The chapters follow the NCERT books that CBSE uses. Accountancy and Business Studies are also close to the Karnataka 1st PUC course. Check your own textbook for the exact list.</p></div>'
            f'<div><h2>Subjects</h2><div class="chlist">{rows}</div></div><div class="panel"><h2>Next year</h2><p style="margin-top:6px"><a href="/school/class-12/commerce/">Class 12 Commerce: all five subjects</a> · <a href="/ca-foundation/">CA Foundation guide</a></p></div>{share("Free Class 11 Commerce notes and questions", P)}</div></section>')
    write(P, page(P, 'Class 11 Commerce Notes, Questions and Practice Papers | A2Z Prep', 'Free Class 11 Commerce notes: Accountancy, Business Studies and Economics with questions, answers and full practice papers.', body, crumbs=hm(('/school/class-11/', 'Class 11'), (P, 'Commerce')), nav='/school/'))
    # Class 12 arts
    P = '/school/class-12/arts/'; secs = tabs = ''; tot = 0
    for name, sl, books in [('History', 'history', ['history-themes-indian-history-1-2', 'history-themes-indian-history-3']), ('Political Science', 'political-science', ['political-science-contemporary-world-politics', 'political-science-politics-in-india']),
                            ('Geography', 'geography', ['geography-human-economic']), ('Economics', 'economics', ['economics-microeconomics', 'economics-macroeconomics-indian-economic-development']), ('Sociology', 'sociology', ['sociology-class-12']), ('Psychology', 'psychology', ['psychology-class-12'])]:
        rows = ''; n = 0
        for b in books:
            idx = os.path.join(ROOT, 'study', b)
            if not os.path.isdir(idx): continue
            for u, t in ARTS_CH(b):
                n += 1; rows += f'<a href="{u}"><span class="n">{n}</span><b>{e(t)}</b><small>Study notes</small></a>'
        if not n: continue
        tot += n; pp = [m for m in MODEL_PAPERS if m['slug'].startswith(f'cuet-ug-{sl}-model-paper-')]
        chips = ''.join(f'<a class="chip" href="/mock-tests/{m["slug"]}/">Objective paper {i + 1}</a>' for i, m in enumerate(pp))
        tabs += f'<a href="#{sl}">{name}</a>'
        secs += f'<div><h2 id="{sl}">{name}</h2><p class="muted small">{n} chapters</p><div class="chlist">{rows}</div>' + (f'<p style="margin-top:10px"><b>CUET-style papers with explanations:</b></p><div class="chips" style="margin-top:6px">{chips}</div>' if chips else '') + '</div>'
    body = (f'<section><div class="wrap stack"><div><p class="eyebrow">School · Class 12 · Arts</p><h1>Class 12 Arts and Humanities: Notes and Objective Papers</h1><p class="lead">Study notes for {tot} chapters and objective papers with explanations.</p>'
            '<p class="small muted">The notes and papers were written for CUET UG, which is based on the Class 12 NCERT books. They help with objective questions in board exams too, but they do not have long written answers.</p></div>'
            f'<nav class="ctoc" aria-label="Subjects" style="flex-wrap:wrap;overflow:visible">{tabs}</nav>{secs}{share("Free Class 12 Arts notes and papers", P)}</div></section>')
    write(P, page(P, 'Class 12 Arts Notes and Objective Papers: History, Political Science, Geography | A2Z Prep', f'Free Class 12 Arts and Humanities notes for {tot} chapters: History, Political Science, Geography, Economics, Sociology and Psychology, with objective papers.', body, crumbs=hm(('/school/class-12/', 'Class 12'), (P, 'Arts')), nav='/school/'))
    # Karnataka SSLC
    P = '/school/karnataka-sslc/'
    def lst(sub):
        d = os.path.join(ROOT, 'school/class-10', sub); src = open(os.path.join(ROOT, 'school/class-10/index.html'), encoding='utf-8').read()
        L = re.findall(rf'<a href="(/school/class-10/{sub}/[^"/]+/)"[^>]*><span class="n">(\d+)</span><b>(.*?)</b>', src)
        return '<div class="chlist">' + ''.join(f'<a href="{u}"><span class="n">{n}</span><b>{t}</b><small>Lesson and practice</small></a>' for u, n, t in L) + '</div>'
    body = ('<section><div class="wrap stack"><div><p class="eyebrow">School · Karnataka · SSLC</p><h1>Karnataka SSLC Maths and Science: Chapter Lessons</h1><p class="lead">Lessons and practice for the Maths and Science chapters of Class 10.</p>'
            '<p class="small muted">The Karnataka SSLC list for these two subjects has the same chapter names as the NCERT Class 10 books, so our NCERT lessons cover them. The order and some details in the state textbook may differ. Check the KSEAB blueprint for 2026–27 for the marks of each chapter.</p></div>'
            '<div class="panel"><h2>Exam in short</h2><ul class="clean" style="margin-top:8px"><li>Maths, Science and Social Science: 80 marks written and 20 marks internal each.</li><li>The board (KSEAB) has put model papers and blueprints for 2026–27 on its website. Practise with those too.</li></ul></div>'
            f'<div><h2>Maths</h2>{lst("maths")}</div><div><h2>Science</h2>{lst("science")}</div>'
            '<div class="panel"><h2>Social Science</h2><p style="margin-top:6px"><a href="/school/karnataka-sslc/social-science/">Karnataka SSLC Social Science</a>: short notes and questions with answers for all 33 chapters of the state textbook, and three practice papers of 80 marks.</p></div>'
            '<div class="panel"><h2>Not here yet</h2><p style="margin-top:6px">The language papers (Kannada, English, Hindi and others) are not covered yet. For English grammar and writing tasks you can use our <a href="/school/class-9/english-grammar/">English Grammar and Writing</a> pages.</p></div>'
            f'<div class="panel"><h2>More practice</h2><p style="margin-top:6px"><a href="/school/class-10/board-exam/">Class 10 important questions and full model papers</a> (CBSE pattern) · <a href="/school/class-12/commerce/">2nd PUC Commerce</a></p></div>{share("Karnataka SSLC Maths and Science lessons", P)}</div></section>')
    write(P, page(P, 'Karnataka SSLC Maths and Science Lessons and Practice | A2Z Prep', 'Free lessons and practice for Karnataka SSLC Class 10 Maths and Science chapters, with worked solutions.', body, crumbs=hm((P, 'Karnataka SSLC')), nav='/school/'))


def ARTS_CH(b):
    src = open(os.path.join(ROOT, 'study', b, 'index.html'), encoding='utf-8').read(); out = []
    for h, t in re.findall(r'<h2 id="([^"]+)">(.*?)</h2>', src, re.S):
        t = html.unescape(re.sub(r'<[^>]+>', '', t)).strip(); f = os.path.join(ROOT, 'study', b, h, 'index.html')
        own = os.path.isfile(f) and 'http-equiv="refresh"' not in open(f, encoding='utf-8').read(3000)
        if os.path.isdir(os.path.join(ROOT, 'study', b, h)): out.append((f'/study/{b}/{h}/' if own else f'/study/{b}/#{h}', t))
    return out


def build_senior():
    """Class 11 and 12 science (Plus One / Plus Two): revision notes and exam-style questions per chapter."""
    import sys as _s
    SD = os.path.join(TOOLS, 'school'); _s.path.insert(0, SD)
    import senior as SN, hashlib
    from beautify import beautify
    import sr12p, sr12m, sr12c, sr12b, sr11p, sr11m, sr11c, sr11b
    SR_LESSONS = {(12, 'physics'): sr12p.L12P, (12, 'maths'): sr12m.L12M, (12, 'chemistry'): sr12c.L12C, (12, 'biology'): sr12b.L12B, (11, 'physics'): sr11p.L11P, (11, 'maths'): sr11m.L11M, (11, 'chemistry'): sr11c.L11C, (11, 'biology'): sr11b.L11B}
    SR_PRACTICE = {(12, 'physics'): ('sr12p', 'SR12P'), (12, 'maths'): ('sr12m', 'SR12M'), (12, 'chemistry'): ('sr12c', 'SR12C'), (12, 'biology'): ('sr12b', 'SR12B'), (11, 'physics'): ('sr11p', 'SR11P'), (11, 'maths'): ('sr11m', 'SR11M'), (11, 'chemistry'): ('sr11c', 'SR11C'), (11, 'biology'): ('sr11b', 'SR11B')}
    SR_ANIM = {(12, 'physics'): 'sr12pa', (12, 'maths'): 'sr12ma', (12, 'chemistry'): 'sr12ca', (12, 'biology'): 'sr12ba', (11, 'physics'): 'sr11pa', (11, 'maths'): 'sr11ma', (11, 'chemistry'): 'sr11ca', (11, 'biology'): 'sr11ba'}
    jsf = sorted(f for f in os.listdir(SD) if f.endswith('.js'))
    ver = hashlib.md5(b''.join(open(os.path.join(SD, f), 'rb').read() for f in jsf)).hexdigest()[:8]
    DATA = SN.load()
    PLUS = {11: 'Plus One', 12: 'Plus Two'}
    import senpapers
    SP_ = senpapers.papers(DATA, SN, 3)
    SPL = {}
    for P_ in SP_:
        SPL.setdefault((P_['cls'], P_['sub']), []).append((f'/school/class-{P_["cls"]}/{P_["sub"]}/{P_["slug"]}/', f'Class {P_["cls"]} {P_["name"]} Model Paper {P_["no"]}'))
    for P_ in SP_:
        c_, k_, qh_ = P_['cls'], 0, ''
        MP = f'/school/class-{c_}/{P_["sub"]}/{P_["slug"]}/'; tt = f'Class {c_} {P_["name"]} Model Paper {P_["no"]}'
        for S_ in P_['secs']:
            qh_ += f'<h2 class="sh">{e(S_["name"])}</h2><p class="muted">{e(S_["note"])}</p>'
            for mk_, q_, opts_, ans_ in S_['qs']:
                k_ += 1
                oh_ = ('<ol class="bq-o" type="a">' + ''.join(f'<li>{o}</li>' for o in opts_) + '</ol>') if opts_ else ''
                qh_ += (f'<div class="bq"><div class="bq-h"><span class="bq-n">Q{k_}</span><span class="bq-m">{mk_} mark{"s" if mk_ > 1 else ""}</span></div>'
                        f'<div class="bq-q">{q_}</div>{oh_}<details class="bq-a"><summary>Show answer</summary><div>{ans_}</div></details></div>')
        plan_ = ', '.join(f'{S_["name"]}: {S_["note"]}' for S_ in P_['secs'])
        others_ = ''.join(f'<a class="chip" href="{u}">{e(t)}</a>' for u, t in SPL[(c_, P_['sub'])] if u != MP)
        body = (f'<section><div class="wrap lesson-sec sub-science"><div class="chero"><div class="ch-n" aria-hidden="true"><small>Paper</small>{P_["no"]}</div><div class="ch-t">'
                f'<p class="ch-e">Class {c_} ({PLUS[c_]}) · {e(P_["name"])}</p><h1>{e(tt)} with Answers</h1>'
                f'<p class="ch-s">A full practice paper of {k_} questions on the whole NCERT syllabus, with answers.</p><p class="ch-m"><span>⏱ 3 hours</span><span>📝 {P_["marks"]} marks</span></p></div></div>'
                f'<div class="panel"><h2>Before you start</h2><ul class="clean" style="margin-top:8px"><li>{e(plan_)}. All questions are compulsory.</li>'
                f'<li>The questions are put together from our chapter question sets, spread over the syllabus. This is not a board paper. Board papers also have assertion–reason and case-based questions and some internal choice; see the sample paper on your board\'s website.</li></ul>'
                '<div class="btns" style="margin-top:10px"><button type="button" class="btn" id="pp-timer" data-mins="180">Start 3h timer</button><button type="button" class="btn ghost" id="pp-all">Show all answers</button></div><p class="small muted" id="pp-left" aria-live="polite"></p></div>'
                f'{qh_}' + (f'<div class="panel"><h2>More papers</h2><div class="chips" style="margin-top:8px">{others_}</div></div>' if others_ else '')
                + f'<nav class="chnav"><a href="/school/class-{c_}/#{P_["sub"]}">← All {e(P_["name"])} chapters</a></nav>'
                f'<div data-share="Free {e(tt)} with answers: https://www.a2zprep.in{MP}" data-lead="Share with your classmates."></div></div></section>'
                + PP_JS)
        write(MP, page(MP, f'{tt} with Answers ({P_["marks"]} Marks) | A2Z Prep', f'Free {tt}: {k_} questions for {P_["marks"]} marks on the whole syllabus, with answers. For CBSE and Kerala {PLUS[c_]} practice.', body,
                       crumbs=[('/', 'Home'), ('/school/', 'School'), (f'/school/class-{c_}/', f'Class {c_}'), (MP, tt)], nav='/school/'))
    STREAMS12 = ('<h2 style="margin-bottom:8px">Choose your stream</h2><div class="clsgrid">'
                 '<div><h3>Class 12 Science</h3><a href="#physics">Physics →</a><a href="#chemistry">Chemistry →</a><a href="#maths">Maths →</a><a href="#biology">Biology →</a><a href="#computer-science-kerala">Computer Science →</a></div>'
                 '<div><h3>Class 12 Commerce</h3><a href="/school/class-12/commerce/accountancy/">Accountancy →</a><a href="/school/class-12/commerce/business-studies/">Business Studies →</a><a href="/school/class-12/commerce/economics/">Economics →</a><a href="/school/class-12/commerce/statistics/">Statistics →</a><a href="/school/class-12/commerce/basic-mathematics/">Basic Mathematics →</a><a href="/school/class-12/commerce/"><b>All Commerce notes and mock papers →</b></a></div><div><h3>Class 12 Arts</h3><a href="/school/class-12/arts/#history">History →</a><a href="/school/class-12/arts/#political-science">Political Science →</a><a href="/school/class-12/arts/#geography">Geography →</a><a href="/school/class-12/arts/#sociology">Sociology →</a><a href="/school/class-12/arts/#psychology">Psychology →</a></div></div>')
    for c, subs in DATA.items():
        C = f'/school/class-{c}/'
        other = 12 if c == 11 else 11
        tabs = ''.join(f'<a href="#{x["sl"]}">{e(x["name"])}</a>' for x in subs)
        secs = ''
        for x in subs:
            rows = ''.join(f'<a href="{C}{x["sl"]}/{ch["sl"]}/"><span class="n">{ch["n"]}</span><b>{e(ch["t"])}</b><small>{"Full lesson, animation, practice · " if ch["sl"] in SR_LESSONS.get((c, x["sl"]), {}) else ""}{len(ch["qs"])} exam-style questions with answers</small></a>' for ch in x['chs'])
            secs += f'<div><h2 id="{x["sl"]}">{e(x["name"])}</h2><p class="muted small">{e(x["note"])} · {len(x["chs"])} chapters</p><div class="chlist">{rows}</div>' + (f'<p style="margin-top:10px"><b>Full papers with answers:</b> ' + ' · '.join(f'<a href="{u}">{e(t)}</a>' for u, t in SPL[(c, x["sl"])]) + '</p>' if (c, x['sl']) in SPL else '') + '</div>'
        nq = sum(len(ch['qs']) for x in subs for ch in x['chs']); nch = sum(len(x['chs']) for x in subs)
        faqs = [(f'Is this for CBSE or Kerala {PLUS[c]}?', f'Both. Physics, Chemistry, Maths and Biology follow the NCERT Class {c} books, which CBSE and the Kerala Higher Secondary (DHSE) both use. Computer Science has two versions: the Kerala SCERT textbook and the CBSE Python course (code 083).'),
                ('Are these real previous-year questions?', 'No. They are exam-style questions of the kinds asked in board exams (1-mark, short answer, derivation, numerical, case-based), with full answers. For real past papers, use your board’s official website.'),
                ('Is it free?', 'Yes. Everything is free and open, with no sign-up.')]
        fq, fld = faq_block(faqs)
        body = (f'<section><div class="wrap stack"><div><p class="eyebrow">School · Class {c} ({PLUS[c]}) · Science</p><h1>Class {c} {"Science and Commerce" if c == 12 else "Science"}: notes and exam questions</h1>'
                f'<p class="lead">Full chapter lessons with diagrams, step-by-step animations and adaptive practice for Class {c} Physics, Chemistry, Maths and Biology, plus revision notes and {nq} exam-style questions with answers (Computer Science included). For CBSE and Kerala {PLUS[c]} students.</p>'
                f'<p class="small">Also: <a href="/school/class-{other}/">Class {other} science</a> · <a href="/school/">All classes</a></p></div>'
                + (STREAMS12 if c == 12 else '<div class="panel"><h2>Class 11 Commerce</h2><p style="margin-top:6px"><a href="/school/class-11/commerce/accountancy/">Accountancy</a> · <a href="/school/class-11/commerce/business-studies/">Business Studies</a> · <a href="/school/class-11/commerce/economics/">Economics</a>: notes, questions and practice papers.</p></div>') + f'<p class="small"><b>CBSE Computer Science:</b> <a href="/school/class-{c}/computer-science-cbse/practice/">MCQs, programs and practice papers for Class {c}</a></p>' + f'<nav class="ctoc" aria-label="Subjects" style="flex-wrap:wrap;overflow:visible">{tabs}</nav>{secs}'
                '<div class="panel"><h2>How to use these notes</h2><ul class="clean" style="margin-top:8px"><li>Read the chapter in your textbook first. These notes are for quick revision before tests, not a replacement.</li><li>Learn the formulas and derivations, then answer the questions without looking. Open each answer only after you try.</li><li>Check your board’s latest syllabus: chapters dropped or added by NCERT, CBSE or SCERT Kerala change from year to year.</li></ul></div>'
                f'{fq}<div data-share="Free Class {c} science notes and exam questions: https://www.a2zprep.in{C}" data-lead="Share with your classmates."></div></div></section>')
        write(C, page(C, f'Class {c} ({PLUS[c]}) Physics, Chemistry, Maths, Biology Notes and Questions | A2Z Prep',
                      f'Free Class {c} science revision notes, formulas, derivations and {nq} exam-style questions with answers across {nch} chapters, for CBSE and Kerala {PLUS[c]}.',
                      body, crumbs=[('/', 'Home'), ('/school/', 'School'), (C, f'Class {c}')], jsonld=[fld], nav='/school/'))
        for x in subs:
            chs = x['chs']
            for i, ch in enumerate(chs):
                path = f'{C}{x["sl"]}/{ch["sl"]}/'
                prv = chs[i - 1] if i else None; nxt = chs[i + 1] if i + 1 < len(chs) else None
                nav_ = '<div class="chnav">' + (f'<a href="{C}{x["sl"]}/{prv["sl"]}/">← {prv["n"]}. {e(prv["t"])}</a>' if prv else '<span></span>') + (f'<a href="{C}{x["sl"]}/{nxt["sl"]}/">{nxt["n"]}. {e(nxt["t"])} →</a>' if nxt else f'<a href="{C}#{x["sl"]}">All {e(x["name"])} chapters →</a>') + '</div>'
                inner, toc = SN.chapter_html(ch, x['code'], x['sl'])
                LS = SR_LESSONS.get((c, x['sl']), {})
                lesson_html, practice, scripts = '', '', ''
                if ch['sl'] in LS:
                    pretty, ltoc = beautify(LS[ch['sl']][1])
                    an = (c, x['sl']) in SR_ANIM
                    head = ''
                    if an:
                        head = '<h2 class="sh" id="watch"><span class="si" aria-hidden="true">🎬</span>See it happen</h2><div class="anim" data-anim="' + ch['sl'] + '"><p class="muted">Loading animation…</p></div>'
                        ltoc = [('watch', 'Watch')] + list(ltoc)
                    lesson_html = head + pretty
                    toc = list(ltoc) + [('practice', 'Practise')] + toc
                    pre, var = SR_PRACTICE[(c, x['sl'])]
                    pid = f'{pre}-{ch["sl"]}'
                    practice = ('<h2 class="sh" id="practice"><span class="si" aria-hidden="true">🎯</span>Practise this chapter</h2>'
                                '<p class="muted sp-intro">Questions get harder when you get 4 of the last 5 right, and easier after 2 misses in a row. Stuck? Tap <b>Show solution</b>.</p>'
                                '<div class="sp" id="sp"><div class="sp-top"><span class="sp-lv"></span><span class="sp-meter" aria-hidden="true"></span></div><div class="sp-st"></div>'
                                '<div class="sp-q" aria-live="polite"></div><div class="sp-o"></div><div class="sp-fb" aria-live="polite"></div><div class="sp-sol" hidden></div>'
                                '<div class="sp-btns"><button type="button" class="btn ghost sp-show">Show solution</button><button type="button" class="btn sp-next" hidden>Next question →</button><button type="button" class="btn ghost sp-reset">Restart at level 1</button></div></div>')
                    scripts = (f'<script src="/school/mlib.js?v={ver}"></script><script src="/school/{pre}.js?v={ver}"></script><script>window.SCH=Object.assign({{id:\'{pid}\'}},window.{var}[\'{ch["sl"]}\']);</script><script src="/school/school.js?v={ver}"></script>'
                               + (f'<script src="/school/anim.js?v={ver}"></script><script src="/school/{SR_ANIM[(c, x["sl"])]}.js?v={ver}"></script>' if an else ''))
                    if ch['concepts']:
                        inner = inner.replace('Key ideas</h2>', 'Quick revision notes</h2>', 1)
                inner = lesson_html + practice + inner
                chips = ''.join(f'<a href="#{a}">{b}</a>' for a, b in toc)
                part = f' · {e(ch["part"])}' if ch['part'] else ''
                body = (f'<section><div class="wrap lesson-sec sub-science senior"><div class="chero"><div class="ch-n" aria-hidden="true"><small>Chapter</small>{ch["n"]}</div><div class="ch-t">'
                        f'<p class="ch-e">Class {c} · {e(x["name"])}{part}</p><h1>{e(ch["t"])}</h1>'
                        + (f'<p class="ch-m"><span>📘 full lesson</span><span>🎬 animation</span><span>🎯 practice</span><span>📝 {len(ch["qs"])} exam questions</span></p></div></div>' if lesson_html else f'<p class="ch-m"><span>📘 {len(ch["concepts"])} key ideas</span><span>📝 {len(ch["qs"])} questions with answers</span></p></div></div>') +
                        f'<nav class="ctoc" aria-label="On this page">{chips}</nav>{inner}'
                        f'<p class="small muted src">Follows the chapter “{e(ch["t"])}” of the {e(x["note"])}. Notes and questions are for revision; check your current syllabus.</p>'
                        f'<div data-share="Class {c} {e(x["name"])}: {e(ch["t"])} notes and questions https://www.a2zprep.in{path}" data-lead="Share this chapter with your classmates."></div>{nav_}</div></section>{scripts}')
                write(path, page(path, f'Class {c} {x["name"]}: {ch["t"]} Notes and Questions | A2Z Prep',
                                 f'Class {c} {x["name"]} chapter {ch["n"]}, {ch["t"]}: key ideas, formulas and {len(ch["qs"])} exam-style questions with answers.',
                                 body, crumbs=[('/', 'Home'), ('/school/', 'School'), (C, f'Class {c}'), (path, ch['t'])], nav='/school/'))


def build_papers():
    """Full board model papers (CBSE Class 10 and Kerala SSLC) with answers, timer and show-all toggle."""
    import sys as _s
    _s.path.insert(0, os.path.join(TOOLS, 'school'))
    import papers10, papers10b
    d = lambda iso: _dnice(iso)
    links = {'cbse': [], 'kerala': []}
    for P in sorted(papers10.PAPERS + papers10b.PAPERS, key=lambda P: (['maths', 'science', 'physics', 'chemistry', 'biology'].index(P['sub']), P.get('no', 1))):
        if P['board'] == 'cbse':
            H, hub, crumb = '/school/class-10/board-exam/', 'Board revision', [('/school/class-10/', 'Class 10')]
            exam_d, ev = BOARD[P['sub']], ('Maths' if P['sub'] == 'maths' else 'Science') + ' paper'
            past = ('<li><a href="https://cbseacademic.nic.in/" rel="nofollow noopener" target="_blank">CBSE Academic (cbseacademic.nic.in)</a>: official 2026-27 sample question papers and marking schemes.</li>'
                    '<li><a href="https://www.cbse.gov.in/" rel="nofollow noopener" target="_blank">CBSE (cbse.gov.in)</a>: previous years’ board question papers and marking schemes, under Question Papers.</li>')
            mins = 180
        else:
            H, hub, crumb = '/school/kerala-class-10/sslc-exam/', 'SSLC exam', [('/school/kerala-class-10/', 'Kerala Class 10')]
            exam_d, ev = KBOARD[P['sub']], P['sub'].capitalize() + ' paper'
            past = ('<li><a href="https://pareekshabhavan.kerala.gov.in/" rel="nofollow noopener" target="_blank">Kerala Pareeksha Bhavan</a>: SSLC notifications, timetable and results.</li>'
                    '<li><a href="https://scert.kerala.gov.in/" rel="nofollow noopener" target="_blank">SCERT Kerala</a>: textbooks and teacher resources. Previous SSLC papers are also collected by teachers’ sites such as HSSLive.</li>')
            mins = 150 if P['sub'] == 'maths' else 90
        path = f'{H}{P["slug"]}/'
        qh, n = '', 0
        for S in P['sections']:
            qh += f'<h2 class="sh">{e(S["name"])}</h2><p class="muted">{e(S["note"])}</p>'
            for mk, q, opts, ans in S['qs']:
                n += 1
                oh = ('<ol class="bq-o" type="a">' + ''.join(f'<li>{o}</li>' for o in opts) + '</ol>') if opts else ''
                unit = 'mark' if P['board'] == 'cbse' else 'score'
                qh += (f'<div class="bq"><div class="bq-h"><span class="bq-n">Q{n}</span><span class="bq-m">{mk} {unit}{"s" if mk > 1 else ""}</span></div>'
                       f'<p class="bq-q">{q}</p>{oh}<details class="bq-a"><summary>Show answer</summary><div>{ans}</div></details></div>')
        ins = ''.join(f'<li>{e(x)}</li>' for x in P['instr'])
        body = f'''<section><div class="wrap lesson-sec sub-{'maths' if P['sub'] == 'maths' else 'science'}">
<div class="chero"><div class="ch-n" aria-hidden="true"><small>Model</small>{P.get('no', 1)}</div><div class="ch-t"><p class="ch-e">{'CBSE Class 10 board exam 2027' if P['board'] == 'cbse' else 'Kerala SSLC exam 2027'} · Model paper</p><h1>{e(P['title'])} with Answers</h1>
<p class="ch-s">An original full-length paper in the {'CBSE 2026-27' if P['board'] == 'cbse' else 'Kerala SSLC'} pattern, covering the whole syllabus, with step-by-step answers.</p>
<p class="ch-m"><span>⏱ {e(P['time'])}</span><span>📝 Maximum {P['marks']} {'marks' if P['board'] == 'cbse' else 'scores'}</span><span class="cdown" data-d="{exam_d}" data-ev="{ev}"></span></p></div></div>
<div class="panel"><h2>Instructions</h2><ul class="clean" style="margin-top:8px">{ins}</ul>
<div class="btns" style="margin-top:10px"><button type="button" class="btn" id="pp-timer" data-mins="{mins}">Start {mins // 60}h{f" {mins % 60}m" if mins % 60 else ""} timer</button><button type="button" class="btn ghost" id="pp-all">Show all answers</button></div>
<p class="small muted" id="pp-left" aria-live="polite"></p>
<p class="small muted">Write your answers on paper with the timer running, then check them with the answers below. Questions are written by A2Z Prep for practice; they are not taken from any board paper.{P.get('extra', '')}</p></div>
{qh}
<div class="panel"><h2>Official papers and past years</h2><ul class="clean" style="margin-top:8px">{past}</ul></div>
<div data-share="Free {e(P['title'])} with answers: https://www.a2zprep.in{path}" data-lead="Share with your classmates."></div>
<nav class="chnav"><a href="{H}">← All {hub.lower()} papers and revision</a></nav>
</div></section>
<script>(function(){{var t=document.getElementById('pp-timer'),l=document.getElementById('pp-left'),a=document.getElementById('pp-all'),iv;
t.addEventListener('click',function(){{if(iv){{clearInterval(iv);iv=null;t.textContent='Restart timer';return}}var end=Date.now()+(+t.dataset.mins)*60000;t.textContent='Stop timer';
iv=setInterval(function(){{var s=Math.max(0,Math.round((end-Date.now())/1000));l.textContent='Time left: '+Math.floor(s/3600)+'h '+Math.floor(s%3600/60)+'m '+(s%60)+'s';if(!s){{clearInterval(iv);iv=null;l.textContent='Time is up. Put your pen down and check your answers.';t.textContent='Restart timer'}}}},1000)}});
a.addEventListener('click',function(){{var ds=document.querySelectorAll('details.bq-a'),open=a.dataset.o!=='1';ds.forEach(function(x){{x.open=open}});a.dataset.o=open?'1':'0';a.textContent=open?'Hide all answers':'Show all answers'}})}})();</script>'''
        write(path, page(path, f'{P["title"]} with Answers (2027) | A2Z Prep', f'Free {P["title"]} with answers in the {"CBSE 2026-27" if P["board"] == "cbse" else "Kerala SSLC"} pattern: {P["marks"]} {"marks" if P["board"] == "cbse" else "scores"}, {P["time"]}, with a timer and step-by-step solutions.',
                         body, crumbs=[('/', 'Home'), ('/school/', 'School')] + crumb + [(H, hub), (path, P['title'])], nav='/school/'))
        links[P['board']].append(f'<a href="{path}"><span class="n">📝</span><b>{e(P["title"])}</b><small>{P["marks"]} {"marks" if P["board"] == "cbse" else "scores"} · {e(P["time"])} · full answers</small></a>')
    # CBSE: add papers to the board revision hub
    hp = os.path.join(ROOT, 'school', 'class-10', 'board-exam', 'index.html'); h = open(hp, encoding='utf-8').read()
    h = h.replace('<h2 class="sh" id="maths"><span class="si">📐</span>Maths chapters</h2>', '<h2 class="sh" id="papers"><span class="si">📝</span>Full model papers with answers</h2><p class="muted">Original papers in the CBSE 2026-27 pattern. Time yourself for 3 hours, then check every answer.</p><div class="chlist">' + ''.join(links['cbse']) + '</div><h2 class="sh" id="maths"><span class="si">📐</span>Maths chapters</h2>', 1)
    open(hp, 'w', encoding='utf-8').write(h)
    # Kerala SSLC hub
    K = '/school/kerala-class-10/sslc-exam/'
    rows = ''.join(f'<li><b>{x}</b>: {d(KBOARD[k])}</li>' for x, k in (('Chemistry (afternoon)', 'chemistry'), ('Physics', 'physics'), ('Biology', 'biology'), ('Mathematics', 'maths')))
    body = f'''<section><div class="wrap lesson-sec sub-maths">
<div class="chero"><div class="ch-n" aria-hidden="true"><small>SSLC</small>2027</div><div class="ch-t"><p class="ch-e">Kerala Class 10 public exam</p><h1>Kerala SSLC Exam 2027: Model Papers for Maths, Physics, Chemistry and Biology</h1>
<p class="ch-s">Full model papers in the SSLC pattern with step-by-step answers, and chapter lessons with practice for the new SCERT textbooks.</p>
<p class="ch-m"><span class="cdown" data-d="{KBOARD['maths']}" data-ev="Maths, {d(KBOARD['maths'])}"></span><span class="cdown" data-d="{KBOARD['physics']}" data-ev="Physics, {d(KBOARD['physics'])}"></span></p></div></div>
<div class="panel"><h2>Exam dates</h2><ul class="clean" style="margin-top:8px"><li>SSLC exams: <b>{d(KBOARD['start'])} to {d(KBOARD['end'])}</b>, from 9:30 am (Chemistry in the afternoon).</li>{rows}</ul>
<p class="small muted" style="margin-top:8px">Source: <a href="{KBOARD['src'][1]}" rel="nofollow noopener" target="_blank">{KBOARD['src'][0]}</a>. Always confirm with Kerala Pareeksha Bhavan and your school.</p></div>
<div class="panel"><h2>Paper pattern</h2><ul class="clean" style="margin-top:8px"><li><b>Mathematics:</b> 80 scores in 2½ hours plus 15 minutes cool-off time; 29 questions, of which you answer 21, with choice in every section. Internal assessment adds 20.</li><li><b>Physics, Chemistry, Biology:</b> 40 scores each in 1½ hours plus cool-off; four sections of 1, 2, 3 and 4 scores with five questions each, of which you answer four. Continuous evaluation adds 10.</li><li>Pass mark: D+ grade (30%) in each subject.</li></ul></div>
<h2 class="sh" id="papers"><span class="si">📝</span>Model papers with answers</h2><div class="chlist">{''.join(links['kerala'])}</div>
<h2 class="sh"><span class="si">📚</span>Revise chapter by chapter</h2><p>Every chapter of the new SCERT textbooks has a lesson and practice: <a href="/school/kerala-class-10/">Kerala SCERT Class 10 Maths and Science</a>.</p>
<div data-share="Free Kerala SSLC 2027 model papers with answers for Maths, Physics, Chemistry and Biology: https://www.a2zprep.in{K}" data-lead="Share with your SSLC classmates."></div>
</div></section>'''
    write(K, page(K, 'Kerala SSLC 2027 Model Question Papers with Answers: Maths, Physics, Chemistry, Biology | A2Z Prep',
                  'Free Kerala SSLC 2027 model question papers with answers for Mathematics, Physics, Chemistry and Biology in the SSLC pattern, with exam dates and chapter-wise revision for the new SCERT textbooks.',
                  body, crumbs=[('/', 'Home'), ('/school/', 'School'), ('/school/kerala-class-10/', 'Kerala Class 10'), (K, 'SSLC exam')], nav='/school/'))


def build_meta():
    # lastmod changes only when a page's content changes, so search engines can trust it.
    lmf = os.path.join(TOOLS, 'lastmod.json')
    old = json.load(open(lmf)) if os.path.exists(lmf) else {}
    lm = {p: (old[p] if p in old and old[p][0] == h else [h, UPDATED_ISO]) for p, h in PAGE_HASH.items()}
    json.dump(dict(sorted(lm.items())), open(lmf, 'w'), separators=(',', ':'))
    urls = ''.join(f'<url><loc>{SITE}{p}</loc><lastmod>{lm.get(p, [0, UPDATED_ISO])[1]}</lastmod></url>' for p in dict.fromkeys(PAGES))
    open(os.path.join(ROOT, 'sitemap.xml'), 'w').write(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>\n')
    _ll = ['# A2Z Prep', '', '> Free, original exam preparation for Indian government jobs and entrance exams: syllabus, practice questions, mock tests, study notes, exam dates, admit card / result trackers, cut-offs, score calculators and daily current affairs. English, Hindi and Malayalam. Founded by Dr Kavya M J (MDS) and Shankar M S (MBA, IIM Bangalore).', '',
           '## Key pages', f'- [Upcoming exam calendar]({SITE}/upcoming-exams/)', f'- [Latest jobs]({SITE}/latest-jobs/)', f'- [Current affairs]({SITE}/current-affairs/)', f'- [Mock tests]({SITE}/mock-tests/)', f'- [Cut-offs]({SITE}/cut-off/)', f'- [Score calculator]({SITE}/tools/score-calculator/)', f'- [Syllabus]({SITE}/syllabus/)', '', '## Exams']
    for _k in sorted(SLUG, key=lambda k: SHORT.get(k, k)):
        if os.path.exists(os.path.join(ROOT, SLUG[_k], 'index.html')):
            _ll.append(f'- [{SHORT.get(_k, _k)}]({SITE}/{SLUG[_k]}/)')
    open(os.path.join(ROOT, 'llms.txt'), 'w').write('\n'.join(_ll) + '\n')
    open(os.path.join(ROOT, '91524dc9cd1e4b78b8a869262884b63a.txt'), 'w').write('91524dc9cd1e4b78b8a869262884b63a')
    open(os.path.join(ROOT, 'robots.txt'), 'w').write(f'User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n')  # no blocks: Shankar asked to remove every block (22 Dec 2026)
    os.makedirs(os.path.join(ROOT, 'assets'), exist_ok=True)
    for f in ('site.css', 'site.js', 'tools.js', 'mock.js', 'planner.js', 'finder.js', 'myprep.js', 'report.js', 'smart.js', 'states-geo.json') + (('auth.js', 'admin.js') if AUTH else ()):
        shutil.copy(os.path.join(TOOLS, f), os.path.join(ROOT, 'assets', f))


if __name__ == '__main__':
    import time as _time; _T0 = _time.time() - 1
    build_home(); build_categories(); build_upcoming(); build_updates(); build_help(); build_news(); build_exams_index(); build_guides(); build_syllabus(); build_practice(); build_levels(); build_finder(); build_states(); build_psc_hub(); build_psu_hub(); build_entrance(); build_about(); build_reader(); build_tools(); build_planner(); build_mocks(); build_short_tests(); build_topics(); build_myprep(); build_score(); build_daily(); build_challenges(); build_request(); build_latest(); build_cutoffs(); build_model_papers(); build_pyq(); build_pyq_exams(); build_exam_week(); build_events(); build_hindi(); build_malayalam(); build_ca(); build_analysis(); build_choosers(); build_search(); build_login(); build_admin(); build_app_pages(); build_kids(); build_school(); build_board(); build_kerala(); build_papers(); build_senior(); build_extra()
    import caf_written; caf_written.build(globals())
    MW.build(globals())
    import report_build; report_build.build(globals()); import smart_build; smart_build.build(globals()); import vz_build; vz_build.build(globals())
    try:  # refresh the internal common pool (tools/pool): not published as pages
        import subprocess
        subprocess.run([_sys.executable, os.path.join(TOOLS, 'pool', 'pool.py'), 'build'], check=True)
    except Exception as ex:
        print('pool refresh skipped:', ex)
    import puc_commerce; puc_commerce.build(globals())
    import semester_build; semester_build.build(globals())   # college semester notes (tools/semester/*.md)
    build_meta()
    mark_play_app()   # every page: hide Class 1 to 5 inside the Google Play app
    import seo_final; print('SEO pass (indexable pages, titles fixed, en/hi pairs):', seo_final.run(ROOT, TOOLS, _T0, PAGES))
    print(f'Built {len(PAGES)} pages')
