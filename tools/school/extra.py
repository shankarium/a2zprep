"""School subjects written in plain text files: tools/school/ex/<class>-<subject>.txt.
## chapter / notes lines / '? q | right | wrong | wrong | wrong | why' / '! marks | question | answer'. Builds a subject page, chapter pages and practice papers."""
import os, re, html, random
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'ex')
SUB = [  # file, class, path, name, note, code?, paper plan (marks, mcq, [(marks, count)]), minutes
    ('11-accountancy', 11, 'commerce/accountancy', 'Accountancy', 'It follows the NCERT Class 11 Accountancy books, used by CBSE and close to the Karnataka 1st PUC course.', 0, (80, 20, [(3, 8), (4, 9)]), 180),
    ('11-business-studies', 11, 'commerce/business-studies', 'Business Studies', 'It follows the NCERT Class 11 Business Studies book, used by CBSE and close to the Karnataka 1st PUC course.', 0, (80, 20, [(3, 8), (4, 9)]), 180),
    ('11-economics', 11, 'commerce/economics', 'Economics', 'It follows the CBSE Class 11 course: Statistics for Economics and Introductory Microeconomics. The Karnataka 1st PUC course has the statistics part and Indian economic development.', 0, (80, 20, [(3, 8), (4, 9)]), 180),
    ('10-social-science', 10, 'social-science', 'Social Science', 'It follows the four NCERT Class 10 books: History, Geography, Political Science and Economics, as used in 2026–27.', 0, (80, 23, [(3, 9), (5, 6)]), 180),
    ('11-computer-science', 11, 'computer-science-cbse/practice', 'Computer Science (Python): Extra Practice', 'It is extra revision and practice for CBSE Computer Science (code 083), Class 11.', 1, (70, 30, [(2, 8), (3, 8)]), 180),
    ('12-computer-science', 12, 'computer-science-cbse/practice', 'Computer Science (Python): Extra Practice', 'It is extra revision and practice for CBSE Computer Science (code 083), Class 12.', 1, (70, 30, [(2, 6), (3, 8), (4, 1)]), 180),
    ('9-social-science', 9, 'social-science', 'Social Science', 'It follows the chapters of the new NCERT book for Class 9, Understanding Society: India and Beyond, Parts I and II (2026–27).', 0, (60, 20, [(3, 5), (5, 5)]), 120),
    ('8-social-science', 8, 'social-science', 'Social Science', 'It follows the NCERT book Exploring Society: India and Beyond for Class 8. It covers 14 of the 15 chapters; the last chapter of Part II is not here.', 0, (50, 20, [(3, 5), (5, 3)]), 120),
    ('7-social-science', 7, 'social-science', 'Social Science', 'It follows the NCERT book Exploring Society: India and Beyond for Class 7, Parts 1 and 2.', 0, (50, 20, [(3, 5), (5, 3)]), 120),
    ('6-social-science', 6, 'social-science', 'Social Science', 'It follows the NCERT book Exploring Society: India and Beyond for Class 6.', 0, (50, 20, [(3, 5), (5, 3)]), 120),
    ('9-english', 9, 'english-grammar', 'English Grammar and Writing', 'It is for Classes 9 and 10. It covers grammar, vocabulary and writing tasks, and not the lessons of any textbook.', 0, (50, 20, [(3, 5), (5, 3)]), 120),
    ('8-english', 8, 'english-grammar', 'English Grammar and Writing', 'It suits Classes 6, 7 and 8. It covers grammar, vocabulary and writing tasks, and not the lessons of any textbook.', 0, (50, 20, [(3, 5), (5, 3)]), 120),
    ('ka-social-science', 10, 'social-science', 'Social Science', 'It follows the chapters of the Karnataka SSLC Social Science textbook, Parts 1 and 2.', 0, (80, 8, [(1, 8), (2, 8), (3, 9), (4, 4), (5, 1)]), 180),
]
PART = {'ka-social-science': [('Part 1: History', 0, 5), ('Part 1: Political Science', 5, 7), ('Part 1: Sociology', 7, 9), ('Part 1: Geography', 9, 14), ('Part 1: Economics and Business Studies', 14, 16), ('Part 2: History', 16, 20), ('Part 2: Political Science', 20, 22), ('Part 2: Sociology', 22, 24), ('Part 2: Geography', 24, 29), ('Part 2: Economics and Business Studies', 29, 33)],
        '7-social-science': [('Part 1', 0, 12), ('Part 2', 12, 20)], '8-social-science': [('Part I', 0, 7), ('Part II', 7, 14)], '9-social-science': [('Part I', 0, 9), ('Part II', 9, 15)], '10-social-science': [('History', 0, 5), ('Geography', 5, 12), ('Political Science', 12, 17), ('Economics', 17, 22)], '11-economics': [('Statistics for Economics', 0, 6), ('Introductory Microeconomics', 6, 10)]}


def slug(t): return re.sub(r'[^a-z0-9]+', '-', t.lower().replace('&', 'and')).strip('-')
def md(t):
    t = html.escape(t, quote=False).replace('&lt;b&gt;', '<b>').replace('&lt;/b&gt;', '</b>').replace('&lt;i&gt;', '<i>').replace('&lt;/i&gt;', '</i>')
    t = re.sub(r'`([^`]+)`', r'<code style="overflow-wrap:anywhere;white-space:normal">\1</code>', t)
    return re.sub(r'\*\*(?=\S)(.+?)(?<=\S)\*\*', r'<b>\1</b>', t) if '<code' not in t else ''.join(x if x.startswith('<code') else re.sub(r'\*\*(?=\S)(.+?)(?<=\S)\*\*', r'<b>\1</b>', x) for x in re.split(r'(<code.*?</code>)', t))


def notes(L):
    o, i = '', 0
    while i < len(L):
        l = L[i]
        if l.startswith('|'):
            r = []
            while i < len(L) and L[i].startswith('|') and (not r or L[i].count('|') == n): n = L[i].count('|'); r.append([md(c.strip()) for c in L[i].strip().strip('|').split('|')]); i += 1
            o += '<div class="tblwrap tscroll"><table class="sntbl"><thead><tr>' + ''.join(f'<th style="text-align:left;padding:8px 6px">{c}</th>' for c in r[0]) + '</tr></thead><tbody>' + ''.join('<tr>' + ''.join(f'<td>{c}</td>' for c in x) + '</tr>' for x in r[1:]) + '</tbody></table></div>'; continue
        if re.match(r'- |\d+\. ', l):
            tag = 'ul' if l[0] == '-' else 'ol'; r = ''
            while i < len(L) and re.match(r'- |\d+\. ', L[i]): r += '<li>' + md(re.sub(r'^(- |\d+\. )', '', L[i])) + '</li>'; i += 1
            o += f'<{tag} class="clean" style="margin:8px 0">{r}</{tag}>'; continue
        o += f'<p>{md(l)}</p>'; i += 1
    return o


def load(f, code):
    out = []
    br = lambda t: ('<pre style="white-space:pre-wrap;overflow-wrap:anywhere;margin:0;font:inherit;font-family:ui-monospace,monospace">' + md(t).replace(' ⏎', '⏎').replace('⏎', '\n') + '</pre>') if code and '⏎' in t else md(t).replace('//', '<br>') if not code else md(t)
    for ln in open(os.path.join(D, f + '.txt'), encoding='utf-8'):
        ln = ln.rstrip('\n')
        if not ln.strip(): continue
        if ln.startswith('## '): out.append(dict(t=ln[3:].strip(), sl=slug(ln[3:]), notes=[], mcq=[], wr=[])); c = out[-1]
        elif ln.startswith('? '):
            p = [x.strip() for x in ln[2:].split(' | ')]; assert len(p) == 6 and len(set(p[1:5])) == 4, (len(p), ln)
            o = p[1:5]; random.Random(ln).shuffle(o); c['mcq'].append((br(p[0]), [md(x) for x in o], f'<b>{md(p[1])}.</b> {md(p[5])}'))
        elif ln.startswith('! '):
            p = [x.strip() for x in ln[2:].split(' | ')]; assert len(p) == 3, (len(p), ln); c['wr'].append((int(p[0]), br(p[1]), br(p[2])))
        else: c['notes'].append(ln.strip())
    return out


def card(n, mk, q, o, a, tag=''):
    return (f'<div class="bq"><div class="bq-h"><span class="bq-n">Q{n}</span><span class="bq-m">{tag or (str(mk) + " mark" + ("s" if mk > 1 else ""))}</span></div><div class="bq-q">{q}</div>'
            + ('<ol class="bq-o" type="a">' + ''.join(f'<li>{x}</li>' for x in o) + '</ol>' if o else '') + f'<details class="bq-a"><summary>Show answer</summary><div>{a}</div></details></div>')


def build(G):
    page, write, PP = G['page'], G['write'], G['PP_JS']; e = html.escape; info = {}
    for f, cls, path, name, note, code, (tot, nm, plan), mins in SUB:
        KA = f.startswith('ka-'); chs = load(f, code); H = f'/school/karnataka-sslc/{path}/' if KA else f'/school/class-{cls}/{path}/'; crumbs = [('/', 'Home'), ('/school/', 'School'), ('/school/karnataka-sslc/', 'Karnataka SSLC') if KA else (f'/school/class-{cls}/', f'Class {cls}'), (H, name)]; CN = 'Karnataka SSLC' if KA else f'Class {cls}'
        if path.startswith('commerce/'): crumbs.insert(3, (f'/school/class-{cls}/commerce/', 'Commerce'))
        ttl = f'{CN} {name}'; css = 'lesson-sec sub-science'
        papers = []; R = random.Random(f); mp = [(i, q) for i, c in enumerate(chs) for q in c['mcq']]; wp = {}
        for i, c in enumerate(chs):
            for w in c['wr']: wp.setdefault(w[0], []).append((i, w))
        R.shuffle(mp); [R.shuffle(v) for v in wp.values()]
        def take(L, n, used):
            out = []
            while len(out) < n:
                if not L: return None
                L.sort(key=lambda x: used.get(x[0], 0)); x = L.pop(0); used[x[0]] = used.get(x[0], 0) + 1; out.append(x)
            return out
        while len(papers) < 3:
            u1, u2 = {}, {}; a = take(mp, nm, u1); b = [(m, take(wp.get(m, []), n, u2)) for m, n in plan]
            if a is None or any(x is None for _, x in b): break
            papers.append((a, b))
        PL = [(f'{H}practice-paper-{i + 1}/', f'{ttl.split(":")[0]} Practice Paper {i + 1}') for i in range(len(papers))]
        for i, c in enumerate(chs):
            P = f'{H}{c["sl"]}/'; tt = f'{c["t"]}: {CN} {name.split(":")[0]}'; n = 0; mq = wq = ''
            for q, o, a in c['mcq']: n += 1; mq += card(n, 1, q, o, a)
            for m, q, a in c['wr']: n += 1; wq += card(n, m, q, None, a)
            nav = '<nav class="chnav">' + (f'<a href="{H}{chs[i - 1]["sl"]}/">← {e(chs[i - 1]["t"])}</a>' if i else f'<a href="{H}">← All chapters</a>') + (f'<a href="{H}{chs[i + 1]["sl"]}/">{e(chs[i + 1]["t"])} →</a>' if i + 1 < len(chs) else f'<a href="{H}">All chapters →</a>') + '</nav>'
            body = (f'<section><div class="wrap {css}"><div class="chero"><div class="ch-n" aria-hidden="true"><small>Chapter</small>{i + 1}</div><div class="ch-t"><p class="ch-e">{CN} · {e(name)}</p><h1>{e(c["t"])}</h1>'
                    f'<p class="ch-s">Revision notes, {len(c["mcq"])} multiple-choice questions and {len(c["wr"])} written questions with answers.</p></div></div><nav class="ctoc"><a href="#notes">Notes</a><a href="#mcq">MCQs</a><a href="#written">Written questions</a></nav>'
                    f'<div class="panel" id="notes"><h2>Revision notes</h2>{notes(c["notes"])}</div><h2 class="sh" id="mcq">Multiple-choice questions</h2>{mq}<h2 class="sh" id="written">Written questions with answers</h2>{wq}{nav}'
                    f'<div data-share="{e(tt)}: free notes and questions: https://www.a2zprep.in{P}" data-lead="Share with your classmates."></div></div></section>')
            write(P, page(P, f'{tt}: Notes and Questions | A2Z Prep', f'{c["t"]} for {CN} {name.split(":")[0]}: short revision notes, {len(c["mcq"])} MCQs and {len(c["wr"])} written questions with answers. Free.', body, crumbs=crumbs + [(P, c['t'])], nav='/school/'))
        for k, (a, b) in enumerate(papers):
            P, tt = PL[k]; n = 0; h = f'<h2 class="sh">Section A</h2><p class="muted">{nm} questions of 1 mark each</p>'
            for i, (q, o, x) in a: n += 1; h += card(n, 1, q, o, x)
            for z, (m, L) in enumerate(b):
                h += f'<h2 class="sh">Section {"BCDEFG"[z]}</h2><p class="muted">{len(L)} question{"s" if len(L) > 1 else ""} of {m} mark{"s" if m > 1 else ""}{" each" if len(L) > 1 else ""}</p>'
                for i, (mk, q, x) in L: n += 1; h += card(n, mk, q, None, x)
            real = nm + sum(m * len(L) for m, L in b); assert real == tot, (f, real, tot)
            oth = ''.join(f'<a class="chip" href="{u}">{e(t)}</a>' for u, t in PL if u != P)
            body = (f'<section><div class="wrap {css}"><div class="chero"><div class="ch-n" aria-hidden="true"><small>Paper</small>{k + 1}</div><div class="ch-t"><p class="ch-e">{CN} · {e(name)}</p><h1>{e(tt)} with Answers</h1><p class="ch-s">A full practice paper of {n} questions from all the chapters.</p><p class="ch-m"><span>⏱ {mins // 60} hours</span><span>📝 {tot} marks</span></p></div></div>'
                    f'<div class="panel"><h2>Before you start</h2><ul class="clean" style="margin-top:8px"><li>All questions are compulsory. The questions also appear on our chapter pages.</li><li>This is a practice paper, not a board paper. The sections and marks of your school or board may differ, so see its sample paper too.</li></ul>'
                    f'<div class="btns" style="margin-top:10px"><button type="button" class="btn" id="pp-timer" data-mins="{mins}">Start {mins // 60}h timer</button><button type="button" class="btn ghost" id="pp-all">Show all answers</button></div><p class="small muted" id="pp-left" aria-live="polite"></p></div>{h}'
                    + (f'<div class="panel"><h2>More papers</h2><div class="chips" style="margin-top:8px">{oth}</div></div>' if oth else '') + f'<nav class="chnav"><a href="{H}">← All chapters</a></nav><div data-share="Free {e(tt)}: https://www.a2zprep.in{P}" data-lead="Share with your classmates."></div></div></section>' + PP)
            write(P, page(P, f'{tt} with Answers ({tot} Marks) | A2Z Prep', f'Free {tt}: {n} questions for {tot} marks from all the chapters, with answers and a timer.', body, crumbs=crumbs + [(P, tt)], nav='/school/'))
        row = lambda i, c: f'<a href="{H}{c["sl"]}/"><span class="n">{i + 1}</span><b>{e(c["t"])}</b><small>Notes, {len(c["mcq"])} MCQs, {len(c["wr"])} written questions</small></a>'
        lst = ''.join((f'<h3 style="margin-top:16px">{t}</h3>' if t else '') + '<div class="chlist">' + ''.join(row(i, chs[i]) for i in range(a, b)) + '</div>' for t, a, b in PART.get(f, [('', 0, len(chs))]))
        nq = sum(len(c['mcq']) + len(c['wr']) for c in chs)
        body = (f'<section><div class="wrap stack"><div><p class="eyebrow">School · {CN}</p><h1>{e(ttl)}</h1><p class="lead">{len(chs)} chapters with revision notes and {nq} questions with answers.</p><p class="small muted">{e(note)} Read these notes with your textbook.</p></div>'
                f'<div><h2>Chapters</h2>{lst}</div>' + (f'<div class="panel"><h2>Full practice papers</h2><div class="chips" style="margin-top:8px">' + ''.join(f'<a class="chip" href="{u}">{e(t)}</a>' for u, t in PL) + '</div></div>' if PL else '') + '</div></section>')
        write(H, page(H, f'{ttl}: Notes, Questions and Practice Papers | A2Z Prep', f'Free {ttl} notes: {len(chs)} chapters, {nq} questions with answers and {len(PL)} full practice papers.', body, crumbs=crumbs, nav='/school/'))
        info[f] = (H, ttl, len(chs), nq, len(PL))
    return info
