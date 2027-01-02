"""Less repeated text on exam guides, syllabus pages and exam update pages (January 2027).

A block goes when it says the same thing on every exam, or repeats another block of the same exam. What stays is the
exam's own: its pattern, official syllabus, topic counts, dates, marking and sources. Nothing here adds a new fact:
every number is worked out from tools/data.json.

ON lists the exams that use the shorter pages. LEAN=all in the environment turns it on for every exam (to measure it)."""
import os, re, html, math

ON = {'GD', 'NTPC', 'KLDC'}
ALL = os.environ.get('LEAN') == 'all'
OFF = os.environ.get('LEAN') == 'off'
e = lambda s: html.escape(str(s), quote=True)


def on(k): return not OFF and (ALL or k in ON)


def rng(a, b): return f'{a}' if a == b else f'{a}–{b}'


def _sum(st, i):
    v = [r[i] for r in st['rows'] if isinstance(r[i], (int, float))]
    return sum(v) if v and len(v) == len(st['rows']) else None


def _n(v): return str(int(v)) if v == int(v) else str(v)


def _neg(st):
    s = st['neg']
    return 'no negative marking' if s in ('None', 'No negative marking') else 'negative marking ' + s if s[0] in '−-' else 'negative marking: ' + s


def topics(k, S):
    """All counted topics, largest first, and whether together they make up the first paper."""
    x = S[k]; rows = [r for rs in (x.get('weight') or {}).values() for r in rs]
    rows = sorted(rows, key=lambda r: -(r[1] + r[2])); q = _sum(x['stages'][0], 1)
    mid = sum(r[1] + r[2] for r in rows) / 2
    return rows, q if q and rows and .8 <= mid / q <= 1.2 else None


def syllabus_lead(k, S, sh, slug, upd):
    out = []
    for st in [x for x in S[k]['stages'] if _sum(x, 1)][:2]:
        m = _sum(st, 2)
        out.append(f'{st["name"]}: {_n(_sum(st, 1))} questions' + (f' for {_n(m)} marks' if m else '') + f' in {st["time"]}, {_neg(st)}.')
    rows, whole = topics(k, S); w = S[k].get('weight') or {}
    if whole and len(rows) > 4 and rows[0][1] + rows[0][2] > rows[4][1] + rows[4][2]:
        out.append('Largest topics: ' + ', '.join(f'{r[0]} ({rng(r[1], r[2])})' for r in rows[:3]) + '.')
    elif len(w) == 1 and len(rows) > 2 and rows[0][1] + rows[0][2] > rows[1][1] + rows[1][2]:
        out.append(f'In {next(iter(w))}, {rows[0][0]} is the largest part ({rng(rows[0][1], rows[0][2])} questions).')
    return (e(' '.join(out)) or f'Sections, marks and topics for {e(sh)}.') + f' <a href="/{slug}/">{e(sh)} guide →</a>' + upd


def first_half(k, S):
    """The largest topics that make up half of the first paper. Only where the topic counts add up to the paper.
    Topics of equal size are not ranked against each other."""
    rows, q = topics(k, S)
    if not q or len(rows) < 8: return ''
    size = lambda r: r[1] + r[2]
    t, pick, i = 0, [], 0
    while i < len(rows):
        grp = [r for r in rows if size(r) == size(rows[i])]; g = size(rows[i]) / 2
        if t + g * len(grp) < q / 2: pick += grp; t += g * len(grp); i += len(grp); continue
        need = max(1, math.ceil((q / 2 - t) / g)); t += need * g; break
    else: return ''
    if not pick or len(pick) > 12: return ''
    kind = {rng(r[1], r[2]) for r in grp}
    tail = '' if need == len(grp) else f' and any {NUM.get(need, need)} of the {len(grp)} topics with {" or ".join(sorted(kind))} question{"s" if g != 1 else ""}'
    if need == len(grp): pick += grp
    return (f'<p style="margin-top:6px"><b>Half the paper:</b> about {round(t)} of the {_n(q)} questions come from ' + e(', '.join(r[0] for r in pick) + tail) + '.</p>')


NUM = {1: 'one', 2: 'two', 3: 'three', 4: 'four', 5: 'five', 6: 'six', 7: 'seven', 8: 'eight'}


def practice_line(k, B, labels):
    """One line in place of the same subject lists on every exam. labels: [(subject label, number of questions)]"""
    sh, x = B['SHORT'][k], B['S'][k]
    L = [(a, n) for a, n in labels if n]
    h = ''
    if L: h += f'<p style="margin-top:6px"><a href="{B["prac_url"](k)}">{B["qcount"](k):,} questions with solutions</a>, including ' + e(', '.join(f'{a} {n}' for a, n in L)) + '.</p>'
    if x.get('note'): h += f'<p class="muted small" style="margin-top:8px">{e(x["note"])}</p>'
    return h


def papers(k, B):
    ps, note, sh = B['G'][k].get('papers') or [], B['G'][k].get('papersNote'), B['SHORT'][k]
    if not ps and not note and k not in B['MODEL_OF']: return ''
    h = ''
    if ps: h += '<ul class="clean" style="margin-top:8px">' + ''.join(f'<li><a href="{e(u)}" rel="nofollow noopener" target="_blank">{e(t)}</a></li>' for t, u in ps) + '</ul>'
    if note: h += f'<p class="small" style="margin-top:6px">{e(re.split(r"(?<=[.])\s", note)[0])} <a href="/previous-year-papers/{B["SLUG"][k]}/">{"How to find the paper" if ps else "What to use instead"} →</a></p>'
    if k in B['MODEL_OF']: h += f'<p class="small" style="margin-top:6px"><b>Model papers written by A2Z Prep:</b> {B["model_links"](k)}</p>'
    elif not ps and k in B['MOCK_OF']: h += f'<p class="small" style="margin-top:6px"><a href="{B["MOCK_OF"][k]}">Free {e(sh)} mock test</a></p>'
    return f'<div class="panel"><h2>{e(sh)} previous year question papers</h2>{h}</div>'


def marking(k, B):
    """The marking of each paper in one worked example, in place of the full tables that the syllabus page has."""
    out = ''
    for st in B['S'][k]['stages']:
        q, m = _sum(st, 1), _sum(st, 2)
        rates = {r[2] / r[1] for r in st['rows'] if isinstance(r[1], (int, float)) and isinstance(r[2], (int, float)) and r[1]}
        if not q or not m or len(rates) != 1: continue
        right = rates.pop(); c = re.match(r'[−-]\s*(\d+(?:\.\d+)?|[⅓¼½]|1/3|1/4|1/2)\s*per wrong', st['neg'])
        none = st['neg'] in ('None', 'No negative marking')
        if not c and not none: continue
        cut = 0 if none else {'⅓': 1 / 3, '1/3': 1 / 3, '¼': .25, '1/4': .25, '½': .5, '1/2': .5}.get(c[1]) or float(c[1])
        a, w = int(q * .6), int(q * .15) // 3 * 3
        s = a * right - w * cut
        out += (f'<li><b>{e(st["name"])}</b> ({_n(q)} questions, {_n(m)} marks): {_n(right)} for a right answer' + (', nothing cut for a wrong one' if none else f', {c[1]} cut for a wrong one')
                + f'. So {a} right and {w} wrong gives {_n(round(a * right, 2))}' + ('' if none else f' − {_n(round(w * cut, 2))} = {_n(round(s, 2))}') + '.</li>')
    return f'<ul class="clean" style="margin-top:8px">{out}</ul>' if out else ''


def status_tail(k, B, off, admit, notices):
    """After the stage list: where to log in, the marking, and what follows. Steps that are the same for every exam live on the help page."""
    sh, slug, H = B['SHORT'][k], B['SLUG'][k], B['HELP']
    mk = marking(k, B) or B['score_rows'](k)
    log = admit or (f'<div class="panel" id="admit-card"><h2>{e(sh)} admit card</h2><p style="margin-top:6px">Log in only at <b>{off}</b>. <a href="{H}#admit-card">Steps and what to carry →</a></p></div>')
    cut = f'<a href="/cut-off/#{slug}">{e(sh)} previous cut-offs</a>' if (B['UPD'][k].get('cutoff') or k in B['DEEP'].CUTS) else ''
    links = ' · '.join(x for x in [f'<a href="{H}#answer-key">Raise an objection</a>', f'<a href="{H}#result">Find your roll number in the result</a>', cut] if x)
    return (f'{log}<div class="panel" id="answer-key"><h2>{e(sh)} answer key: work out your score</h2>{mk}<p class="small" style="margin-top:8px"><a href="/tools/score-calculator/">Free score calculator</a> · {links}</p></div>'
            f'<div class="panel" id="result"><h2>Prepare for the next {e(sh)} stage</h2><div class="btns" style="margin-top:8px"><a class="btn ghost" href="/{slug}/">Guide and selection stages</a><a class="btn ghost" href="/{slug}/syllabus/">Syllabus and pattern</a></div></div>')


PICKED, USED = {}, set()


def samples(k, pool, state=''):
    """Four questions, the ones that belong to the fewest exams first, and none that another guide shows."""
    if k in PICKED: return PICKED[k]
    L = [q for q in pool if q['id'] not in USED]
    L.sort(key=lambda q: (not (state and state in q['t']), len(q['ex']), q['id'])); out, seen = [], {}
    for q in L:
        if seen.get(q['s'], 0) < (2 if len({x['s'] for x in L}) > 1 else 4): out.append(q); seen[q['s']] = seen.get(q['s'], 0) + 1
        if len(out) == 4: break
    USED.update(q['id'] for q in out); PICKED[k] = out
    return out


GUIDE_FAQ = ('What qualification', 'What is the salary', 'What is the in-hand salary', 'How many vacancies')


def guide_faqs(faqs):
    """Only the questions whose answers are not already a table or a list on the same guide."""
    L = [x for x in faqs if x[0].startswith(GUIDE_FAQ)]
    if any('in-hand' in x[0] for x in L): L = [x for x in L if not x[0].startswith('What is the salary')]
    return L
