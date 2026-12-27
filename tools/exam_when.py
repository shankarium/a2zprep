"""What a date on an exam card is, and whether applications are open (27 December 2026).

lines(k)  -> one or two short lines for an exam card: the exam date first, then the next step.
             'Exam from 20 Jan 2027', 'City slip 30 Dec 2026'. When this cycle's exam is over it says so.
apply(k)  -> the application window, read from the dates and stages already kept in data.json and the
             exam modules, so a daily update changes it without touching this file:
             {'o': opens, 'c': last day, 'x': what is next, 'r': 1 if the date is only reported}.
             The page's script compares o and c with today's date, so a label never stays 'open' after its last day.
OVER holds the few exams whose own data cannot be read that way. Give each entry a last day ('c') where it has one.
"""
import datetime as dt
import re

STEP = re.compile(r'city|slip|allotment|counsel|admit|hall ticket|e-call|answer key|result|notification|registration|application|apply|closes', re.I)
APPLY = re.compile(r'notification|registration|application|apply', re.I)
NOTEXAM = re.compile(r'counsel|allotment list', re.I)
MONTHS = 'January February March April May June July August September October November December'.split()

# exams whose application window is not a plain dated event (source: the exam page's own stages, checked 27 Dec 2026)
OVER = {
    'UPTET': dict(c='2026-12-30', r=1),   # extended from 23 Dec, as reported (Jagran, Amar Ujala, 24 Dec 2026)
    'CGPSC': dict(x='Next State Service notice not out yet'),   # the open window is for a different exam (Subedar, SI)
    'PSPCL': dict(x='Next Assistant Lineman notice not out yet'),   # the open notice is for apprentices
    'CLAT': dict(x='Registration last opened in August 2026; the CLAT 2028 notice is not out yet'),
    'CLATPG': dict(x='Registration last opened in August 2026; the CLAT 2028 notice is not out yet'),
    'CMAT': dict(c='2026-12-28', x='with a late fee'),   # NTA public notice of 20 Dec 2026: late submission 25-28 December, read 27 Dec 2026
    'JEEA': dict(x='Registration opens after JEE Main session 2'),
    'CAF': dict(o='2027-03-03', c='2027-03-19', r=1, x='for the May 2027 exam'),
    'CAINT': dict(o='2027-03-03', c='2027-03-19', r=1, x='for the May 2027 exam'),
    'CAFIN': dict(o='2027-03-03', c='2027-03-19', r=1, x='for the May 2027 exam'),
    'IMO': dict(x='Registration is through your school'),
    'ISO': dict(x='Registration is through your school'),
    'JAIIB': dict(x='IIBF says registration will reopen soon'),
    'MAT': dict(x='Next session dates not announced yet'),
    'MSETCL': dict(c='2027-01-29', r=1),
    'KLDC': dict(x='Next notice expected 31 Dec 2026'),
    'JEEM': dict(x='Session 2 registration is not open yet'),
}


def nice(iso, year=True):
    d = dt.date.fromisoformat(iso)
    return f'{d.day} {MONTHS[d.month - 1][:3]}' + (f' {d.year}' if year else '')


def bare(ev):
    return re.sub(r'\s*\([^()]*\)', '', ev).strip()


def is_exam(u):
    return not STEP.search(bare(u['event']))


def _future(G, k):
    return sorted([u for u in G['UPC_ALL'] if u['code'] == k and (u.get('end') or u['d']) >= G['TODAY_ISO']], key=lambda u: u['d'])


def _stage(ev):
    t = bare(ev).lower()
    if 'mains' in t or 'main exam' in t: return 'Mains'
    if 'prelim' in t or 'screening test' in t or 'pre-exam' in t: return 'Prelims'
    m = re.search(r'tier \d', t)
    if m: return m.group(0).capitalize()
    m = re.search(r'session (\d)', t)
    if m: return f'Session {m.group(1)} exam'
    return 'Exam'


def _short(w):
    w = re.sub(r'\s*\(.*?\)', '', w); w = re.sub(r',\s*[\d.:–-]+\s*(am|pm).*$', '', w); w = re.sub(r'^(Mon|Tue|Wed|Thu|Fri|Sat|Sun)\w*\s+', '', w)
    return re.sub('^(Early|Mid|Late|Around)', lambda m: m.group(0).lower(), w.strip())


def exam_line(G, u):
    st, today = _stage(u['event']), G['TODAY_ISO']
    if u['d'] <= today <= (u.get('end') or u['d']):
        return f'{st} on now, until {nice(u["end"])}' if u.get('end') and u['end'] > today else f'{st} today'
    if u['st'] == 'expected':
        return f'{st} expected {re.sub("^Expected ", "", _short(u["when"]))}'
    rep = ' (as reported)' if u['st'] == 'tentative' else ''
    if u.get('end'):
        return f'{st} from {nice(u["d"])}{rep}'
    if rep and re.match(r'\d', u['when']) is None:   # 'Jan – Mar 2027'
        return f'{st} planned {_short(u["when"])}, not confirmed'
    if u['when'].startswith('From'):
        return f'{st} from {nice(u["d"])}'
    w = _short(u['when'])
    return f'{st} {w}{rep}'


def step_line(u):
    t, w = bare(u['event']).lower(), re.sub(r'^(On|Until|Apply by)\s+', '', _short(u['when']))
    if 'counsel' in t: return f'Counselling registration until {w}'
    if 'allotment list' in t: return f'First allotment list {w}'
    if 'city' in t: return f'City slip {w}' if 'slip' in t else f'Exam city {w}'
    if 'admit' in t or 'hall ticket' in t: return f'Admit card {w}'
    if 'result' in t: return f'Result {w}'
    return ''


def apply(G, k):
    """Application window for exam k: see the module note."""
    today = G['TODAY_ISO']
    if k in OVER:
        v = dict(OVER[k])
        if v.get('c', '9999') < today: v = {}
        if v: return v
    for u in _future(G, k):
        ev = bare(u['event'])
        if not APPLY.search(ev) or NOTEXAM.search(ev): continue
        r = {} if u['st'] == 'official' else {'r': 1}
        late = 'late registration' in ev.lower()
        if u.get('end'): return dict(o=u['d'], c=u['end'], **r)
        if 'close' in ev.lower() or u['when'].startswith('Apply by'): return dict(c=u['d'], **(dict(x='with a late fee') if late else {}), **r)
        if u['st'] == 'expected': return dict(x='Next notice expected ' + _short(u['when']))
    st = G['UPD'].get(k, {}).get('stages', [])
    for name, detail, s in st:
        if s in ('next', 'wait') and re.search(r'notif|appl|regis|advert|bulletin', name, re.I):
            m = re.search(r'expected (?:in |on |around |to open )?((?:early |mid |late )?(?:\d{1,2} )?(?:[A-Z][a-z]+ )?\d{4}(?: ?– ?[A-Z][a-z]+ \d{4})?)', detail, re.I)
            return dict(x='Next notice expected ' + m.group(1) if m else 'Next notice not out yet')
    return dict(x='Next notice not out yet')


def apply_text(G, k):
    """The same as the script's label, for pages with no script: 'Apply by 10 Jan 2027'."""
    a, today = apply(G, k), G['TODAY_ISO']
    rep, x = (' (as reported)' if a.get('r') else ''), a.get('x', '')
    if a.get('c') and a['c'] >= today:
        x = ' ' + x if x.startswith(('with ', 'for ')) else ''
        if a.get('o') and a['o'] > today: return f'Apply {nice(a["o"], a["o"][:4] != a["c"][:4])} – {nice(a["c"])}{x}{rep}'
        return f'Apply by {nice(a["c"])}{x}{rep}'
    return 'Applications not open now. ' + x if x else 'Applications not open now'


def lines(G, k):
    fut, out = _future(G, k), []
    ex = next((u for u in fut if is_exam(u)), None)
    steps = [u for u in fut if not is_exam(u)]
    a = apply(G, k)
    openish = a.get('c') and a['c'] >= G['TODAY_ISO']
    if ex:
        out.append(exam_line(G, ex))
        later = next((u for u in fut if is_exam(u) and u is not ex), None)
        nxt = next((step_line(u) for u in steps if step_line(u) and u['d'] <= ex['d']), '')
        if openish: out.append(apply_text(G, k))
        elif nxt: out.append(nxt)
        elif later and ex['d'] <= G['TODAY_ISO']: out.append(('Then ' if k == 'NTPC' else 'Next: ') + (('12th-level exam' if k == 'NTPC' else _stage(later['event'])) + f' from {nice(later["d"])}'))
        elif a.get('x', '').startswith('Next notice expected') or k in ('JEEA',): out.append(a['x'])
        else: out.append('Applications closed')
    elif openish:
        out = [apply_text(G, k)]
        m = next((re.search(r'exam (?:on )?(\d{1,2} \w{3} \d{4})', u['event']) for u in steps if re.search(r'exam (?:on )?\d{1,2} \w{3} \d{4}', u['event'])), None)
        out.append(f'Exam {m.group(1)}' if m else 'Exam date not announced yet')
    elif any(re.search('counsel|result|allotment list', u['event'], re.I) for u in steps):
        out.append('This year’s exam is over')
        out.append(next((step_line(u) for u in steps if step_line(u)), ''))
    else:
        held = k in G['ENT'] and any(w['code'] == k and re.search('held|ended|over|declared', w['note']) for w in G['AWAIT'])
        out = ['The last exam is over' if held else 'Applications not open now', a.get('x', '')]
    return [x for x in out if x][:2]
