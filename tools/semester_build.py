"""College semester notes (first year): B.Com and BBA, B.Tech and B.Sc (PCM).

Each subject is one Markdown file in tools/semester/ with 5 units; each unit has notes, five exam questions with
model answers (2, 2, 5, 5, 10 marks) and a 6-question quiz. Pages: /semester/, /semester/<degree>/,
/semester/<degree>/<subject>/ and /semester/<degree>/<subject>/unit-N/.
build.py calls build(globals()) once, near the end of the main build.
"""
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, 'semester')
HUB = '/semester/'

DEGREES = [
    ('bcom-bba', 'B.Com and BBA', 'First year (semesters 1 and 2)',
     'The commerce and management core papers that almost every B.Com and BBA programme teaches in the first year.',
     ['bcom_financial_accounting', 'bcom_business_economics', 'bcom_business_law', 'bcom_business_maths_stats', 'bcom_principles_of_management']),
    ('btech', 'B.Tech first year', 'Common to all branches',
     'The first-year engineering papers that are common to all branches, following the AICTE model curriculum.',
     ['btech_engineering_mathematics_1', 'btech_engineering_physics', 'btech_engineering_chemistry', 'btech_basic_electrical_engineering', 'btech_programming_in_c']),
    ('bsc', 'B.Sc first year (PCM)', 'Physics, Chemistry, Mathematics',
     'The first-semester core papers of B.Sc with Physics, Chemistry and Mathematics.',
     ['bsc_calculus', 'bsc_mechanics', 'bsc_chemistry_1']),
]
SYL_NOTE = ('Indian universities set their own syllabi. These notes follow the core topics that most universities share for the paper '
            '(the UGC and NEP 2020 model syllabi for B.Com, BBA and B.Sc, and the AICTE model curriculum for B.Tech), so check the units against '
            'your own university\'s syllabus and past papers.')
PANEL = ('<div class="panel"><h2>College semester notes</h2><p style="margin-top:6px">First-year notes for B.Com and BBA, B.Tech and B.Sc: '
         'unit-wise notes, exam questions with model answers (2, 5 and 10 marks) and a quiz for every unit.</p>'
         '<p class="small" style="margin-top:6px"><a href="/semester/">Open the semester notes</a></p></div>')


def _md(text):
    import markdown
    text = re.sub(r'(?m)^(?!\|)(.+)\n(?=\|[^\n]*\|\n\|[-:| ]+\|)', r'\1\n\n', text)  # a table needs a blank line before it
    out, fence, item = [], False, re.compile(r'^\s{0,3}([-*+]|\d+[.)])\s+\S')
    for ln in text.split('\n'):  # a list also needs a blank line before it (outside code blocks)
        if ln.lstrip().startswith('```'):
            fence = not fence
        elif not fence and item.match(ln) and out and out[-1].strip() and not item.match(out[-1]) and not out[-1].startswith((' ', '\t')):
            out.append('')
        out.append(ln)
    text = '\n'.join(out)
    h = markdown.markdown(text, extensions=['tables', 'fenced_code', 'sane_lists'])
    return h.replace('<table>', '<div class="tw"><table>').replace('</table>', '</table></div>')


def _slug(s):
    s = re.sub(r'[^a-z0-9]+', '-', s.lower().replace('&', 'and')).strip('-')
    return s


def _quiz(text):
    out = []
    for b in [b.strip() for b in text.strip().split('\n\n') if b.strip()]:
        q = {'q': [], 'o': [], 'a': None, 'e': ''}
        mode = 'q'
        for ln in b.split('\n'):
            m = re.match(r'^(Q:|[A-D]\)|ANS:|EXP:)\s?(.*)$', ln)
            if m:
                tag, rest = m.groups()
                if tag == 'Q:': q['q'].append(rest); mode = 'q'
                elif tag.endswith(')'): q['o'].append(rest); mode = 'o'
                elif tag == 'ANS:': q['a'] = 'ABCD'.index(rest.strip()); mode = 'x'
                else: q['e'] = rest; mode = 'e'
            elif mode == 'q': q['q'].append(ln)
            elif mode == 'o': q['o'][-1] += ' ' + ln.strip()
            elif mode == 'e': q['e'] += ' ' + ln.strip()
        q['q'] = '\n'.join(q['q']).strip()
        assert len(q['o']) == 4 and q['a'] is not None and q['e'], ('semester quiz', q['q'][:60])
        out.append(q)
    return out


def load(name):
    txt = open(os.path.join(SRC, name + '.md'), encoding='utf-8').read().replace('\r', '')
    head, *units = re.split(r'^## (?=Unit \d+: )', txt, flags=re.M)
    title = head.split('\n', 1)[0][2:].strip()
    intro = head.split('\n', 1)[1].strip() if '\n' in head else ''
    out = []
    for u in units:
        utitle, body = u.split('\n', 1)
        notes, _, exq, _, quiz = re.split(r'^### (Exam questions|Quiz)\s*$', body, flags=re.M)
        qs = []
        parts = re.split(r'^#### Q\d+ \((\d+) marks?\): (.+)$', exq, flags=re.M)
        for i in range(1, len(parts), 3):
            qs.append((int(parts[i]), parts[i + 1].strip(), parts[i + 2].strip()))
        n = int(re.match(r'Unit (\d+):', utitle).group(1))
        out.append(dict(n=n, title=utitle.split(':', 1)[1].strip(), notes=notes.strip(), exq=qs, quiz=_quiz(quiz)))
    assert len(out) == 5, (name, len(out))
    return dict(name=name, title=title, intro=intro, units=out, slug=_slug(title))


def _quiz_html(qs, unit_id, e):
    h = ''
    for i, q in enumerate(qs, 1):
        opts = ''.join(f'<li><button class="opt" type="button"><span class="k">{"ABCD"[k]}</span>{e(o)}</button></li>' for k, o in enumerate(q['o']))
        h += (f'<article class="q" id="{unit_id}-q{i}" data-a="{q["a"]}">\n<p class="qtext"><span class="qno">Q{i}.</span>{e(q["q"])}</p>\n<ol class="opts">{opts}</ol>\n'
              f'<details class="sol"><summary>Show answer and explanation</summary>\n<p class="ans">Answer: {"ABCD"[q["a"]]}. {e(q["o"][q["a"]])}</p>'
              f'<div class="blk s"><h4>Explanation</h4><p>{e(q["e"])}</p></div></details>\n</article>')
    return h


def build(g):
    page, write, e = g['page'], g['write'], g['e']
    crumb0 = [('/', 'Home'), ('/study-material/', 'Study material'), (HUB, 'Semester notes')]
    subjects = {}
    for dslug, dname, dsub, ddesc, names in DEGREES:
        subjects[dslug] = [load(n) for n in names]

    # hub
    cards = ''
    for dslug, dname, dsub, ddesc, names in DEGREES:
        ss = subjects[dslug]
        cards += (f'<article class="card"><div class="top"><h3>{e(dname)}</h3><span class="badge">{len(ss)} subjects</span></div><p class="small muted">{e(dsub)}</p><p>{e(ddesc)}</p>'
                  f'<div class="links"><a class="pri" href="{HUB}{dslug}/">Open {e(dname)}</a>'
                  + ''.join(f'<a href="{HUB}{dslug}/{s["slug"]}/">{e(s["title"])}</a>' for s in ss) + '</div></article>')
    nsub = sum(len(v) for v in subjects.values())
    nq = sum(len(u['exq']) for v in subjects.values() for s in v for u in s['units'])
    nquiz = sum(len(u['quiz']) for v in subjects.values() for s in v for u in s['units'])
    body = (f'<section><div class="wrap stack"><div><p class="eyebrow">College semester notes</p><h1>Semester Notes for B.Com, BBA, B.Tech and B.Sc First Year</h1>'
            f'<p class="lead">Free unit-wise notes for {nsub} first-year subjects, with {nq} exam questions answered the way examiners mark them (2, 5 and 10 marks) '
            f'and a quick quiz for every unit ({nquiz} questions).</p><p class="small muted">{e(SYL_NOTE)}</p></div>'
            f'<div class="grid3">{cards}</div>'
            '<div class="panel"><h2>How to use these notes</h2><ul class="clean" style="margin-top:8px">'
            '<li>Read the unit notes first, then try the exam questions before opening the model answers.</li>'
            '<li>Use the quiz at the end of each unit to check yourself before internal tests.</li>'
            '<li>Match the units to your university\'s syllabus: the order and names of units differ between universities.</li></ul></div></div></section>')
    write(HUB, page(HUB, 'Semester Notes: B.Com, BBA, B.Tech, B.Sc First Year | A2Z Prep',
                    f'Free first-year semester notes for B.Com, BBA, B.Tech and B.Sc: unit-wise notes, {nq} exam questions with model answers and a quiz for every unit.',
                    body, crumbs=crumb0, nav='/study-material/'))

    for dslug, dname, dsub, ddesc, names in DEGREES:
        ss = subjects[dslug]
        dpath = f'{HUB}{dslug}/'
        dcrumb = crumb0 + [(dpath, dname)]
        rows = ''
        for s in ss:
            rows += (f'<article class="card"><div class="top"><h3><a href="{dpath}{s["slug"]}/">{e(s["title"])}</a></h3><span class="badge">5 units</span></div><ol class="small">'
                     + ''.join(f'<li><a href="{dpath}{s["slug"]}/unit-{u["n"]}/">{e(u["title"])}</a></li>' for u in s['units']) + '</ol></article>')
        others = ''.join(f'<a class="chip" href="{HUB}{d[0]}/">{e(d[1])}</a>' for d in DEGREES if d[0] != dslug)
        body = (f'<section><div class="wrap stack"><div><p class="eyebrow">Semester notes · {e(dsub)}</p><h1>{e(dname)} Semester Notes</h1>'
                f'<p class="lead">{e(ddesc)} Each subject has five units of notes, exam questions with model answers and a quiz.</p><p class="small muted">{e(SYL_NOTE)}</p></div>'
                f'<div class="grid3">{rows}</div><div class="panel"><h2>Other degrees</h2><div class="chips" style="margin-top:8px">{others}</div></div></div></section>')
        write(dpath, page(dpath, f'{dname} Semester Notes, Model Answers and Quizzes | A2Z Prep',
                          f'Free {dname} semester notes: ' + ', '.join(s['title'] for s in ss) + ', with model answers and unit quizzes.',
                          body, crumbs=dcrumb, nav='/study-material/'))

        for s in ss:
            spath = f'{dpath}{s["slug"]}/'
            scrumb = dcrumb + [(spath, s['title'])]
            units = ''.join(f'<li><a href="{spath}unit-{u["n"]}/"><b>Unit {u["n"]}: {e(u["title"])}</b></a> <span class="small muted">· notes, {len(u["exq"])} exam questions, '
                            f'{len(u["quiz"])}-question quiz</span></li>' for u in s['units'])
            body = (f'<section><div class="wrap stack" style="max-width:860px"><div><p class="eyebrow">Semester notes · {e(dname)}</p><h1>{e(s["title"])}: Notes, Model Answers and Quiz</h1>'
                    f'<div class="lead">{_md(s["intro"])}</div><p class="small muted">{e(SYL_NOTE)}</p></div>'
                    f'<div class="panel"><h2>Units</h2><ol class="clean" style="margin-top:8px">{units}</ol></div>'
                    f'<p class="small"><a href="{dpath}">All {e(dname)} subjects</a></p></div></section>')
            write(spath, page(spath, f'{s["title"]} Notes for {dname}: Units 1–5 | A2Z Prep',
                              f'{s["title"]} semester notes for {dname}: ' + '; '.join(u['title'] for u in s['units']) + '. Model answers and quizzes.',
                              body, crumbs=scrumb, nav='/study-material/'))
            for i, u in enumerate(s['units']):
                upath = f'{spath}unit-{u["n"]}/'
                uid = f'{s["slug"]}-u{u["n"]}'
                exq = ''.join(f'<li><p class="qm">{m} marks</p><p><b>{e(q)}</b></p><details><summary>Show model answer</summary><div class="sa">{_md(a)}</div></details></li>'
                              for m, q, a in u['exq'])
                prev = f'<a class="btn ghost" href="{spath}unit-{s["units"][i - 1]["n"]}/">← Unit {s["units"][i - 1]["n"]}</a>' if i else ''
                nxt = f'<a class="btn ghost" href="{spath}unit-{s["units"][i + 1]["n"]}/">Unit {s["units"][i + 1]["n"]} →</a>' if i + 1 < len(s['units']) else ''
                body = (f'<section><div class="wrap stack" style="max-width:860px"><div><p class="eyebrow">{e(dname)} · {e(s["title"])} · Unit {u["n"]}</p>'
                        f'<h1>{e(s["title"])} Unit {u["n"]}: {e(u["title"])}</h1>'
                        f'<p class="small muted">Notes, then {len(u["exq"])} exam questions with model answers, then a {len(u["quiz"])}-question quiz. {e(SYL_NOTE)}</p>'
                        f'<div class="chips" style="margin-top:8px"><a class="chip" href="#notes">Notes</a><a class="chip" href="#exam-questions">Exam questions</a><a class="chip" href="#quiz">Quiz</a></div></div>'
                        f'<article class="prose" id="notes">{_md(u["notes"])}</article>'
                        f'<div id="exam-questions"><h2>Exam questions with model answers</h2><p class="small muted">Try each question yourself first, then open the model answer.</p><ol class="snq">{exq}</ol></div>'
                        f'<div id="quiz"><h2>Unit {u["n"]} quiz</h2><p class="small muted">Tap an option to check your answer.</p>{_quiz_html(u["quiz"], uid, e)}</div>'
                        f'<div class="btns">{prev}<a class="btn ghost" href="{spath}">All units</a>{nxt}</div></div></section>')
                write(upath, page(upath, f'{s["title"]} Unit {u["n"]}: {u["title"]} ({dname}) | A2Z Prep',
                                  f'{s["title"]} Unit {u["n"]} notes for {dname}: {u["title"]}, with 2, 5 and 10-mark model answers and a quiz.',
                                  body, crumbs=scrumb + [(upath, f'Unit {u["n"]}')], nav='/study-material/'))
    print(f'semester notes: {nsub} subjects, {nsub * 5} units, {nq} exam questions, {nquiz} quiz questions')
