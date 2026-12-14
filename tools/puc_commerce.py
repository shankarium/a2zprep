"""Class 12 Commerce (Karnataka II PUC): revision notes, solved questions and practice tests.
Data: tools/puc/*.json (original A2Z Prep material; not KSEAB publications or past papers)."""
import json, os, re, html

BASE = '/school/class-12/commerce/'
MODS = {'accountancy': ('pucacc', 'PUCACC'), 'business-studies': ('pucbs', 'PUCBS'), 'economics': ('puceco', 'PUCECO'), 'statistics': ('pucst', 'PUCST'), 'basic-mathematics': ('pucbm', 'PUCBM')}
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
    import sys, importlib, hashlib
    SD = os.path.join(TOOLS, 'school'); sys.path.insert(0, SD)
    from beautify import beautify
    import pucmock
    jsf = sorted(f for f in os.listdir(SD) if f.endswith('.js'))
    ver = hashlib.md5(b''.join(open(os.path.join(SD, f), 'rb').read() for f in jsf)).hexdigest()[:8]
    PRACT = ('<h2 class="sh" id="practice"><span class="si" aria-hidden="true">🎯</span>Practise this chapter</h2>'
             '<p class="muted sp-intro">Questions get harder when you get 4 of the last 5 right, and easier after 2 misses in a row. Stuck? Tap <b>Show solution</b>.</p>'
             '<div class="sp" id="sp"><div class="sp-top"><span class="sp-lv"></span><span class="sp-meter" aria-hidden="true"></span></div><div class="sp-st"></div>'
             '<div class="sp-q" aria-live="polite"></div><div class="sp-o"></div><div class="sp-fb" aria-live="polite"></div><div class="sp-sol" hidden></div>'
             '<div class="sp-btns"><button type="button" class="btn ghost sp-show">Show solution</button><button type="button" class="btn sp-next" hidden>Next question →</button><button type="button" class="btn ghost sp-reset">Restart at level 1</button></div></div>')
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
        pre, var = MODS[ssl]
        LS = importlib.import_module(pre).L if os.path.exists(os.path.join(SD, pre + '.py')) else {}
        has_p = os.path.exists(os.path.join(SD, pre + '.js')); has_a0 = os.path.exists(os.path.join(SD, pre + 'a.js'))
        atxt = open(os.path.join(SD, pre + 'a.js'), encoding='utf-8').read() if has_a0 else ''
        mock = pucmock.MOCKS.get(ssl)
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
            csl = slug(title)
            has_a = f"A['{csl}']" in atxt
            if csl in LS:
                pretty, ltoc = beautify(LS[csl][1])
                toc = list(ltoc)
                head = ''
                if has_a:
                    head = '<h2 class="sh" id="watch"><span class="si" aria-hidden="true">🎬</span>See it happen</h2><div class="anim" data-anim="' + csl + '"><p class="muted">Loading animation…</p></div>'
                    toc = [('watch', 'Watch')] + toc
                prac = PRACT if has_p else ''
                if has_p: toc.append(('practice', 'Practise'))
                toc += [('notes', 'Quick notes')] + ([('questions', 'Questions')] if qs else [])
                chips = ''.join(f'<a href="#{a}">{b}</a>' for a, b in toc)
                notes2 = f'<h2 class="sh" id="notes"><span class="si" aria-hidden="true">📝</span>Quick revision notes</h2>' + body_notes.replace('<h2>Key ideas</h2>', '').replace('<h2>Worked example</h2>', '<h3>Another worked example</h3>')
                qh2 = qh.replace('<h2 style="margin-top:20px">', '<h2 class="sh" id="questions" style="margin-top:20px"><span class="si" aria-hidden="true">✍️</span>') if qs else ''
                scripts = ((f'<script src="/school/mlib.js?v={ver}"></script><script src="/school/{pre}.js?v={ver}"></script><script>window.SCH=Object.assign({{id:\'{pre}-{csl}\'}},window.{var}[\'{csl}\']);</script><script src="/school/school.js?v={ver}"></script>' if has_p else '')
                           + (f'<script src="/school/anim.js?v={ver}"></script><script src="/school/pucanim.js?v={ver}"></script><script src="/school/{pre}a.js?v={ver}"></script>' if has_a else ''))
                body = (f'<section><div class="wrap lesson-sec sub-science senior"><div class="chero"><div class="ch-n" aria-hidden="true"><small>Chapter</small>{n}</div><div class="ch-t">'
                        f'<p class="ch-e">Class 12 Commerce · Karnataka II PUC · {e(name)} ({code})</p><h1>{e(title)}</h1>'
                        f'<p class="ch-m"><span>📘 full lesson</span>' + ('<span>🎬 animation</span>' if has_a else '') + ('<span>🎯 adaptive practice</span>' if has_p else '') + (f'<span>✍️ {len(qs)} solved questions</span>' if qs else '') + '</p></div></div>'
                        f'<nav class="ctoc" aria-label="On this page">{chips}</nav>{head}{pretty}{prac}{notes2}{qh2}{NOTE}{nav}'
                        f'<div data-share="Free II PUC {e(name)} lesson: {e(title)} https://www.a2zprep.in{path}" data-lead="Share with your classmates."></div></div></section>{scripts}')
            else:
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
        MP = f'{SP}mock-paper-1/'
        if mock:
            qh_, k_ = '', 0
            for S_ in mock['sections']:
                qh_ += f'<h2 class="sh">{e(S_["name"])}</h2><p class="muted">{e(S_["note"])}</p>'
                for mk_, q_, opts_, ans_ in S_['qs']:
                    k_ += 1
                    oh_ = ('<ol class="bq-o" type="a">' + ''.join(f'<li>{o}</li>' for o in opts_) + '</ol>') if opts_ else ''
                    qh_ += (f'<div class="bq"><div class="bq-h"><span class="bq-n">Q{k_}</span><span class="bq-m">{mk_} mark{"s" if mk_ > 1 else ""}</span></div>'
                            f'<div class="bq-q">{q_}</div>{oh_}<details class="bq-a"><summary>Show answer</summary><div>{ans_}</div></details></div>')
            ins_ = ''.join(f'<li>{e(x)}</li>' for x in mock['instr'])
            mins_ = mock['mins']
            body = (f'<section><div class="wrap lesson-sec sub-science"><div class="chero"><div class="ch-n" aria-hidden="true"><small>Mock</small>1</div><div class="ch-t">'
                    f'<p class="ch-e">Class 12 Commerce · Karnataka II PUC · {e(name)} ({code})</p><h1>{e(mock["title"])} with Answers</h1>'
                    f'<p class="ch-s">An original full-length paper in the KSEAB pattern, covering the whole syllabus, with worked answers.</p><p class="ch-m"><span>⏱ {e(mock["time"])}</span><span>📝 Maximum {mock["marks"]} marks</span></p></div></div>'
                    f'<div class="panel"><h2>Instructions</h2><ul class="clean" style="margin-top:8px">{ins_}</ul>'
                    f'<div class="btns" style="margin-top:10px"><button type="button" class="btn" id="pp-timer" data-mins="{mins_}">Start {mins_ // 60}h{f" {mins_ % 60}m" if mins_ % 60 else ""} timer</button><button type="button" class="btn ghost" id="pp-all">Show all answers</button></div>'
                    f'<p class="small muted" id="pp-left" aria-live="polite"></p><p class="small muted">Write your answers on paper with the timer running, then check them. Questions are written by A2Z Prep for practice; they are not from any board paper.</p></div>'
                    f'{qh_}<nav class="chnav"><a href="{SP}">← All {e(name)} chapters</a></nav>'
                    f'<div data-share="Free II PUC {e(name)} mock paper with answers: https://www.a2zprep.in{MP}" data-lead="Share with your classmates."></div></div></section>'
                    + """<script>(function(){var t=document.getElementById('pp-timer'),l=document.getElementById('pp-left'),a=document.getElementById('pp-all'),iv;
t.addEventListener('click',function(){if(iv){clearInterval(iv);iv=null;t.textContent='Restart timer';return}var end=Date.now()+(+t.dataset.mins)*60000;t.textContent='Stop timer';
iv=setInterval(function(){var s=Math.max(0,Math.round((end-Date.now())/1000));l.textContent='Time left: '+Math.floor(s/3600)+'h '+Math.floor(s%3600/60)+'m '+(s%60)+'s';if(!s){clearInterval(iv);iv=null;l.textContent='Time is up. Put your pen down and check your answers.'}},1000)});
a.addEventListener('click',function(){var ds=document.querySelectorAll('details.bq-a'),open=a.dataset.o!=='1';ds.forEach(function(x){x.open=open});a.dataset.o=open?'1':'0';a.textContent=open?'Hide all answers':'Show all answers'})})();</script>""")
            write(MP, page(MP, f'{mock["title"]} with Answers (Karnataka, 80 Marks) | A2Z Prep', f'Free {mock["title"]}: a full 80-mark paper in the KSEAB pattern with worked answers.', body,
                           crumbs=crumbs0 + [(SP, name), (MP, 'Mock paper 1')], nav='/school/'))
        body = (f'<section><div class="wrap prose" style="max-width:860px"><p class="eyebrow">Class 12 Commerce · Karnataka II PUC</p>'
                f'<h1>II PUC {e(name)} ({code}): chapter-wise notes and questions</h1>'
                f'<p class="lead">Revision notes, a worked example and solved questions for every chapter of the 2026–27 syllabus, plus a short practice test.</p>{NOTE}'
                f'<ul class="clean" style="margin-top:12px">{"".join(rows)}</ul>'
                f'<div class="panel" style="margin-top:14px">' + (f'<p><a href="{MP}"><b>📝 Full 80-mark mock paper with answers →</b></a></p>' if mock else '') + f'<p><a href="{TP}"><b>Short practice test ({T["maximum_marks"]} marks) →</b></a></p></div>'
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
