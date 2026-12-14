"""Class 12 Commerce (Karnataka II PUC): revision notes, solved questions and practice tests.
Data: tools/puc/*.json (original A2Z Prep material; not KSEAB publications or past papers)."""
import json, os, re, html

BASE = '/school/class-12/commerce/'
SUBJ = [('Accountancy', 'accountancy', '30'), ('Business_Studies', 'business-studies', '27'), ('Economics', 'economics', '22'),
        ('Statistics', 'statistics', '31'), ('Basic_Mathematics', 'basic-mathematics', '75')]
NOTE = ('<p class="small muted">Original A2Z Prep revision notes and practice questions for Karnataka II PUC (2026–27). '
        'They are not KSEAB publications or past papers: read them with your prescribed textbook and follow your lecturer for exam presentation.</p>')


def slug(s):
    return re.sub(r'[^a-z0-9]+', '-', s.lower()).strip('-')


def build(G):
    page, write, ROOT, TOOLS = G['page'], G['write'], G['ROOT'], G['TOOLS']
    e = html.escape
    D = os.path.join(TOOLS, 'puc')
    QB = json.load(open(os.path.join(D, 'qbank.json'), encoding='utf-8'))['questions']
    crumbs0 = [('/', 'Home'), ('/school/', 'School'), ('/school/class-12/', 'Class 12'), (BASE, 'Commerce')]

    def para(t):
        return '<p>' + e(str(t)).replace('\n', '<br>') + '</p>' if t else ''

    def qcard(n, q):
        mk = f' <span class="muted">({q["marks"]} marks)</span>' if q.get('marks') else ''
        return (f'<div class="panel" style="margin-top:12px"><p><b>Q{n}.</b> {e(q["question"])}{mk}</p>'
                f'<details style="margin-top:8px"><summary>Show model answer</summary>{para(q.get("model_answer") or q.get("answer"))}</details></div>')

    hub_cards, total_q = [], 0
    for fn, ssl, code in SUBJ:
        S = json.load(open(os.path.join(D, fn + '.json'), encoding='utf-8'))
        name = S['subject']
        T = json.load(open(os.path.join(D, f'test_{fn}.json'), encoding='utf-8'))
        SP = f'{BASE}{ssl}/'
        chs = S['chapters']
        rows = []
        for i, c in enumerate(chs):
            n, title = c['chapter_number'], c['chapter_title']
            path = f'{SP}{slug(title)}/'
            qs = [q for q in QB if q['subject'] == name and q.get('chapter_number') == n]
            total_q += len(qs)
            body_notes = ''
            if c.get('syllabus_scope'):
                body_notes += f'<p class="small"><b>Syllabus scope:</b> {e(c["syllabus_scope"])}</p>'
            body_notes += '<h2>Key ideas</h2>' + para(c.get('detailed_explanation') or c.get('concept_notes'))
            wi = c.get('worked_illustration') or c.get('worked_example')
            if wi:
                wi = re.sub(r'^Worked( LP)? illustration:\s*', '', wi)
                body_notes += f'<div class="panel" style="margin-top:12px"><h2>Worked example</h2>{para(wi)}</div>'
            if c.get('exam_presentation_guidance'):
                body_notes += f'<p class="small" style="margin-top:10px"><b>In the exam:</b> {e(c["exam_presentation_guidance"])}</p>'
            qh = ('<h2 style="margin-top:20px">Practice questions with answers</h2>' + ''.join(qcard(k + 1, q) for k, q in enumerate(qs))) if qs else ''
            prv = chs[i - 1] if i else None
            nxt = chs[i + 1] if i + 1 < len(chs) else None
            nav = ('<div class="chnav">' + (f'<a href="{SP}{slug(prv["chapter_title"])}/">← {e(prv["chapter_title"])}</a>' if prv else '<span></span>')
                   + (f'<a href="{SP}{slug(nxt["chapter_title"])}/">{e(nxt["chapter_title"])} →</a>' if nxt else f'<a href="{SP}">All {e(name)} chapters →</a>') + '</div>')
            body = (f'<section><div class="wrap prose" style="max-width:860px"><p class="eyebrow">Class 12 Commerce · Karnataka II PUC · {e(name)} ({code})</p>'
                    f'<h1>Chapter {n}: {e(title)}</h1>{NOTE}{body_notes}{qh}{nav}'
                    f'<div data-share="Free II PUC {e(name)} notes: {e(title)} https://www.a2zprep.in{path}" data-lead="Share with your classmates."></div></div></section>')
            write(path, page(path, f'II PUC {name} Chapter {n}: {title} Notes and Questions | A2Z Prep',
                             f'Karnataka II PUC {name} chapter {n}, {title}: revision notes, a worked example and practice questions with answers.', body,
                             crumbs=crumbs0 + [(SP, name), (path, f'Ch {n}')], nav='/school/'))
            rows.append(f'<li><a href="{path}">Chapter {n}: {e(title)}</a>' + (f' <span class="muted small">· {len(qs)} question{"s" if len(qs) != 1 else ""}</span>' if qs else '') + '</li>')
        # practice test
        TP = f'{SP}practice-test/'
        tq = ''.join(qcard(q['question_number'], q) for q in T['questions'])
        ins = ''.join(f'<li>{e(x)}</li>' for x in T.get('instructions', []))
        body = (f'<section><div class="wrap prose" style="max-width:860px"><p class="eyebrow">Class 12 Commerce · Karnataka II PUC · {e(name)}</p>'
                f'<h1>II PUC {e(name)} practice test ({T["maximum_marks"]} marks)</h1>'
                f'<p class="lead">{T.get("duration_minutes", 35)} minutes. Write your answers on paper first, then open each model answer. This is a short practice test, not a full board paper.</p>'
                f'<div class="panel"><h2>Instructions</h2><ul>{ins}</ul></div>{NOTE}{tq}<p style="margin-top:14px"><a href="{SP}">← All {e(name)} chapters</a></p>'
                f'<div data-share="II PUC {e(name)} practice test with answers: https://www.a2zprep.in{TP}" data-lead="Share with your classmates."></div></div></section>')
        write(TP, page(TP, f'II PUC {name} Practice Test with Answers | A2Z Prep', f'Karnataka II PUC {name} {T["maximum_marks"]}-mark practice test with model answers.', body,
                       crumbs=crumbs0 + [(SP, name), (TP, 'Practice test')], nav='/school/'))
        body = (f'<section><div class="wrap prose" style="max-width:860px"><p class="eyebrow">Class 12 Commerce · Karnataka II PUC</p>'
                f'<h1>II PUC {e(name)} ({code}): chapter-wise notes and questions</h1>'
                f'<p class="lead">Revision notes, a worked example and solved questions for every chapter of the 2026–27 syllabus, plus a short practice test.</p>{NOTE}'
                f'<ul class="clean" style="margin-top:12px">{"".join(rows)}</ul>'
                f'<div class="panel" style="margin-top:14px"><a href="{TP}"><b>Take the {e(name)} practice test ({T["maximum_marks"]} marks) →</b></a></div>'
                f'<p style="margin-top:12px"><a href="{BASE}">← All commerce subjects</a></p></div></section>')
        write(SP, page(SP, f'II PUC {name} Notes and Questions (Karnataka, 2026-27) | A2Z Prep',
                       f'Karnataka II PUC {name} chapter-wise revision notes, worked examples and practice questions with answers.', body,
                       crumbs=crumbs0 + [(SP, name)], nav='/school/'))
        hub_cards.append(f'<a href="{SP}"><b>{e(name)}</b><span>{len(chs)} chapters · subject {code}</span></a>')
    body = (f'<section><div class="wrap prose" style="max-width:900px"><p class="eyebrow">School · Class 12 · Commerce</p>'
            f'<h1>Class 12 Commerce: Karnataka II PUC notes and questions</h1>'
            f'<p class="lead">Chapter-wise revision notes, worked examples, {total_q} solved questions and a practice test for Accountancy, Business Studies, Economics, Statistics and Basic Mathematics (2026–27 syllabus).</p>'
            f'{NOTE}<div class="toc" style="margin-top:14px">{"".join(hub_cards)}</div>'
            f'<p class="small" style="margin-top:14px">Also preparing for CA Foundation? See <a href="/ca-foundation/">CA Foundation notes and practice</a>.</p>'
            f'<div data-share="Free Karnataka II PUC Commerce notes and questions: https://www.a2zprep.in{BASE}" data-lead="Share with your classmates."></div></div></section>')
    write(BASE, page(BASE, 'Class 12 Commerce Notes: Karnataka II PUC Accountancy, Business Studies, Economics, Statistics, Basic Maths | A2Z Prep',
                     'Free Karnataka II PUC Commerce revision notes and solved questions for Accountancy, Business Studies, Economics, Statistics and Basic Mathematics.', body,
                     crumbs=crumbs0, nav='/school/'))
    # links from the Class 12 and School hubs
    panel = (f'<div class="panel" style="margin-top:16px"><h2>Class 12 Commerce (Karnataka II PUC)</h2><p>Accountancy, Business Studies, Economics, Statistics and Basic Mathematics: '
             f'chapter notes, solved questions and practice tests. <a href="{BASE}">Open Class 12 Commerce →</a></p></div>')
    for rel in ('school/class-12/index.html', 'school/index.html'):
        fp = os.path.join(ROOT, rel)
        if os.path.exists(fp):
            s = open(fp, encoding='utf-8').read()
            if 'Class 12 Commerce (Karnataka II PUC)' not in s and '</div></section>' in s:
                i = s.index('</div></section>')
                open(fp, 'w', encoding='utf-8').write(s[:i] + panel + s[i:])
