"""Mains answer-writing practice for MPPSC and BPSC (December 2026).
Text: tools/mains/*.txt, one item a line. V very short, S short, L long (intro | points // points | end), C case study,
Q statistics problem (table rows ~), E essay, N Hindi essay, D Hindi draft. All questions and answers are original."""
import html, os, re
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'mains')
e = html.escape
SUB = 'mains-answer-writing'
SRC = {'MPPSC': ('FreeJobAlert, 27 November 2026, on the MPPSC exam plan of 26 November 2026', 'https://www.freejobalert.com/articles/mppsc-state-service-state-forest-service-syllabus-3085395', 'mppsc.mp.gov.in', 'https://mppsc.mp.gov.in'),
       'BPSC': ('BPSC Pathshala, on the 71st BPSC mains', 'https://bpscpathshala.com/most-important-topics-for-71st-bpsc-mains-exam/', 'bpsc.bihar.gov.in', 'https://bpsc.bihar.gov.in')}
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
def _sets(L, three): return [y for f, psl, nm, about in L for y in ([(f + (f'_{j}' if j > 1 else ''), psl + (f'-set-{j}' if j > 1 else ''), nm, about, j) for j in (1, 2, 3)] if three(f) else [(f, psl, nm, about, 0)])]
SETS = {'MPPSC': _sets(MP, lambda f: True), 'BPSC': _sets(BR, lambda f: f == 'br_gh')}
SLUG_OF = {'MPPSC': 'mppsc-state-service', 'BPSC': 'bpsc-cce'}
def hub(k): return f'/{SLUG_OF[k]}/{SUB}/'
def rows(f): return [l.split('|') for l in open(os.path.join(D, f + '.txt'), encoding='utf-8').read().strip().split('\n')]
def count(k): return sum(r[0] not in ('H', 'P') for f, *_ in SETS[k] for r in rows(f))
def bar(k): return (hub(k), 'Mains answer writing', f'{count(k)} questions with model answers')


SH = '<p class="small muted">Marks for each part of General Hindi are as listed by <a href="https://www.shiksha.com/exams/bpsc-exam-syllabus" rel="nofollow noopener" target="_blank">Shiksha</a>. The number of questions in each part is ours.</p>'


def pts(t):
    out = ''
    for x in t.split(' // '):
        x = x.strip(); m = re.match(r'([^:(]{2,46}):\s+(.*)$', x)
        out += f'<li><b>{e(m.group(1))}:</b> {e(m.group(2))}</li>' if m else f'<li>{e(x)}</li>'
    return f'<ul style="margin:6px 0 6px 20px">{out}</ul>'


def outline(a, b, c, hi=False):
    A, B, C = ('भूमिका', 'मुख्य बिंदु', 'उपसंहार') if hi else ('Introduction', 'Main points', 'Conclusion')
    a = re.sub('^भूमिका:\s*', '', a); c = re.sub('^(उपसंहार|End):\s*', '', c); c = c[0].upper() + c[1:]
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
    if '_gh' in f:   # a full Hindi paper: H section, K question, N essay outline, P passage
        lg = ' lang="hi"'
        for r in R:
            if r[0] == 'H': out += f'<h2 style="margin-top:26px" lang="hi">{e(r[1])}</h2><p class="small muted" lang="hi">{e(r[2])}</p>'
            elif r[0] == 'P': out += f'<div class="panel" style="margin-top:12px" lang="hi"><p><b>गद्यांश</b></p><p style="margin-top:8px">{e(r[1])}</p></div>'
            elif r[0] == 'N': n += 1; out += card(n, r[1], 'निबंध की रूपरेखा', outline(r[3], r[4], r[5], True), show='रूपरेखा देखें', lang=lg)
            else:
                n += 1; ans = ''.join(f'<p style="margin-top:8px">{e(x)}</p>' for x in re.split(r' (?=सार: )', r[2]))
                out += card(n, r[1], r[3], ans, show='उत्तर देखें', lang=lg) if len(r) > 3 else card(n, r[1], '', ans, show='उत्तर देखें', lang=lg)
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
    elif f == 'br_ess':
        for sec, note in (('I', 'Thought and values'), ('II', 'Society, science and the world'), ('III', 'Proverbs and sayings')):
            out += h(f'Section {sec}: {note}', '4 topics; choose 1. 100 marks, about 700 to 800 words.')
            for r in R:
                if r[1] == sec: n += 1; out += card(n, r[2], '100 marks', outline(*r[3:6]), show='Show essay outline')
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
                'Add a Bihar example, map or diagram wherever it fits.', 'Open the outline only after you finish. Mark what you missed, and write the answer again after a week.']}
PAT = {'MPPSC': [('General Studies I, II and III', 'Each has two parts of 150 marks. Each part: 15 very short (2 marks, 20 words), 10 short (7 marks, 60 words), 5 long (10 marks, 200 words)', '300 each'),
                 ('General Studies IV', 'Two parts of 150 marks. Each part: 16 very short (2 marks), 8 short (7 marks), 4 long (11 marks) and 1 case study (18 marks)', '300'),
                 ('General Hindi and Grammar', '25 short answers (75), rasa and chhand (10), translation (30), official terms (10), sandhi, samas and idioms (20), grammar (20), pallavan (5), dialects (12), passage (18)', '200'), ('Hindi Essay and Drafting', 'Two essays, one draft, one report', '100')],
       'BPSC': [('General Studies I', 'History and culture (114), current events (114), statistics (72)', '300'), ('General Studies II', 'Polity (114), economy and geography (114), science and technology (72)', '300'),
                ('Essay', 'Three essays, one from each section', '300'), ('General Hindi', 'Essay (30), grammar (30), sentence structure (25), précis (15). Qualifying, at least 30%', '100'), ('Optional subject', 'Objective, qualifying', '100')]}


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
            if k == 'BPSC' and '_gh' not in f: full = ' That is enough for about three practice papers.'
            if st:   # one line for a part, with its three sets
                if st == 1: cards += f'<li><b>{e(nm)}</b><br><span class="small">{e(about[0].upper() + about[1:])}</span><br><span class="small">'
                cards += f'<a href="{path}">Set {st}</a> ({n})' + (' · ' if st < 3 else '</span></li>')
            else:
                cards += f'<li><a href="{path}"><b>{e(nm)}</b></a> <span class="muted small">({n})</span><br><span class="small">{e(about[0].upper() + about[1:])}</span></li>'
            pv, nx = (L[i - 1] if i else None), (L[i + 1] if i + 1 < len(L) else None)
            nav = '<div class="chnav" style="margin-top:20px">' + (f'<a href="{H}{pv[1]}/">← {e(pv[2] + (f", Set {pv[4]}" if pv[4] else ""))}</a>' if pv else '<span></span>') + (f'<a href="{H}{nx[1]}/">{e(nx[2] + (f", Set {nx[4]}" if nx[4] else ""))} →</a>' if nx else f'<a href="{H}">All papers →</a>') + '</div>'
            fresh = '<p class="small"><b>Before you use these answers:</b> news moves on. Facts here were written in December 2026; add the latest figures and events.</p>' if f[:5] in ('br_cu', 'br_sc', 'br_po', 'br_ge', 'mp_2a', 'mp_2b', 'mp_3a', 'mp_3b') else ''
            body = (f'<section><div class="wrap prose" style="max-width:860px"><p class="eyebrow">{e(sh)} mains · Answer writing</p><h1>{e(sh)} Mains {e(ns)}: Practice Questions with Model Answers</h1>'
                    f'<p class="lead">{n} questions to answer in writing on {e(about)}.{full} Write first, then open the model answer.</p>{fresh}{src}{SH if f.startswith('br_gh') else ''}{b}{nav}'
                    f'<p class="small" style="margin-top:14px"><a href="{H}">Pattern and how to practise</a> · <a href="{G["BOOKS"].get(k, "/study-material/")}">{e(sh)} study notes</a> · <a href="{G["prac_url"](k)}">Prelims questions</a></p></div></section>')
            write(path, page(path, f'{sh.replace(" State Service", "")} Mains {nm.split(": ")[-1]}{f" Set {st}" if st > 1 else ""}: {n} Questions, Model Answers | A2Z Prep', f'{f"Set {st}: " if st else ""}{n} original {sh} mains questions on {about}, with model answers and outlines within the word limit. Free.', body, crumbs=cr + [(H, 'Mains answer writing'), (path, ns)], nav=f'/{sl}/'))
        pat = ''.join(f'<tr><td>{e(a)}</td><td>{e(b)}</td><td>{e(c)}</td></tr>' for a, b, c in PAT[k])
        how = ''.join(f'<li>{e(x)}</li>' for x in HOW[k])
        body = (f'<section><div class="wrap prose" style="max-width:860px"><p class="eyebrow">{e(sh)} mains</p><h1>{e(sh)} Mains Answer Writing: Practice Questions with Model Answers</h1>'
                f'<p class="lead">{tot} questions for the written papers, with model answers or outlines. Free, with no sign-in.</p>'
                f'<h2>Choose a paper</h2><ul class="clean stack-sm">{cards}</ul><h2>How to practise</h2><ol style="margin-left:20px">{how}</ol>'
                f'<h2>Mains pattern</h2><div class="tw"><table><thead><tr><th>Paper</th><th>Questions</th><th>Marks</th></tr></thead><tbody>{pat}</tbody></table></div>'
                f'{src}<p class="small"><a href="/{sl}/syllabus/">{e(sh)} syllabus</a> · <a href="/{sl}/">{e(sh)} exam guide</a> · <a href="/state-psc/">All State PSC exams</a></p></div></section>')
        write(H, page(H, f'{sh} Mains Answer Writing: {tot} Questions with Model Answers | A2Z Prep', f'{tot} original {sh} mains practice questions with model answers and outlines for every General Studies paper and the essay, plus pattern and time plan.', body, crumbs=cr + [(H, 'Mains answer writing')], nav=f'/{sl}/'))
