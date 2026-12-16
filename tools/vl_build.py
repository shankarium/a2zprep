"""Visual lessons (video-style, no video): /rrb-ntpc/visual-lessons/ index plus one page per lesson in tools/vl/<slug>.py."""
import os, json, re, hashlib, importlib.util, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'vl'))

HERE = os.path.dirname(__file__)
LESSONS = {'Percentage': 'percentage', 'Ratio and Proportions': 'ratio', 'Profit and Loss': 'profit', 'Simple and Compound Interest': 'interest', 'Time and Work': 'work', 'Time and Distance': 'distance'}  # official syllabus topic -> lesson module


def load(slug):
    sp = importlib.util.spec_from_file_location('vl_' + slug, os.path.join(HERE, 'vl', slug + '.py'))
    m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m); return m


def all_lessons():
    import glob
    rev = {v: k for k, v in LESSONS.items()}; out = {}
    for f in sorted(glob.glob(os.path.join(HERE, 'vl', '*.py'))):
        slug = os.path.basename(f)[:-3]
        if slug.startswith('_'): continue
        m = load(slug); topic = getattr(m, 'TOPIC', rev.get(slug))
        if topic: out.setdefault(topic, []).append((getattr(m, 'PART', 1), slug, m))
    return {t: [x[1:] for x in sorted(v)] for t, v in out.items()}


def build(G):
    e = G['e']; base = '/rrb-ntpc/visual-lessons/'
    V = hashlib.md5(open(os.path.join(HERE, 'vl.js'), 'rb').read()).hexdigest()[:8]
    off = json.load(open(os.path.join(HERE, 'data.json'), encoding='utf-8'))['syllabus']['NTPC']['official']
    AL = all_lessons(); live = 0; groups = ''
    for subj, topics in off.items():
        li = ''
        for t in topics:
            if t in AL:
                live += 1
                for slug, m in AL[t]:
                    n = sum(1 for s in m.SCENES if not s.get('q')); nq = sum(1 for s in m.SCENES if s.get('q'))
                    li += f'<li class="vlx-on"><a href="{base}{slug}/"><b>{e(m.TITLE)}</b><span>{n} scenes · {nq} checks · about {max(5, round(sum(len(" ".join(s.get("say", []))) for s in m.SCENES) / 900))} min</span></a></li>'
            else:
                li += f'<li><b>{e(t)}</b><span>Coming soon</span></li>'
        groups += f'<div class="panel"><h2>{e(subj)}</h2><ul class="vlx">{li}</ul></div>'
    total = sum(len(v) for v in off.values())
    body = (f'<section><div class="wrap stack" style="max-width:1000px"><div><p class="eyebrow">Free · RRB NTPC · works on slow internet</p><h1>RRB NTPC Visual Lessons</h1>'
            f'<p class="lead">Like a video class, without the video. Each lesson builds the idea step by step on screen while your phone reads it aloud. Pause, go back, or tap through at your own speed, and check yourself as you go. A lesson uses less data than a few seconds of video.</p>'
            f'<p class="small">{live} of {total} syllabus topics ready. New lessons are added regularly, in the order of the official RRB NTPC syllabus.</p></div>{groups}'
            f'<p class="small">Also for RRB NTPC: <a href="/rrb-ntpc/">exam guide</a> · <a href="{G["prac_url"]("NTPC")}">practice questions</a> · <a href="/rrb-ntpc/syllabus/">syllabus</a></p></div></section>')
    G['write'](base, G['page'](base, 'RRB NTPC Visual Lessons: Free Topic-wise Classes | A2Z Prep',
                               'Free RRB NTPC lessons for every syllabus topic, taught step by step on screen and read aloud. Like video classes, but light enough for slow internet.',
                               body, crumbs=[('/', 'Home'), ('/rrb-ntpc/', 'RRB NTPC'), (base, 'Visual lessons')]))
    for slug, m in [x for v in AL.values() for x in v]:
        path = f'{base}{slug}/'
        data = json.dumps({'scenes': m.SCENES}, ensure_ascii=False).replace('<', '\\u003c')
        body = (f'<section><div class="wrap stack" style="max-width:900px"><div><p class="eyebrow">RRB NTPC · {e(getattr(m, "SUBJ", "Mathematics"))} · visual lesson</p><h1>{e(m.TITLE)}</h1><p class="lead">{e(m.LEAD)}</p></div>'
                f'<div id="vl"><p class="panel">Loading the lesson…</p></div><noscript><p>This lesson needs JavaScript.</p></noscript>'
                f'<script type="application/json" id="vl-data">{data}</script>'
                f'<div class="panel"><h2>Next</h2><p><a class="btn" href="{G["prac_url"]("NTPC")}">Practise RRB NTPC questions</a> <a class="btn ghost" href="{base}">All visual lessons</a></p></div></div></section>'
                f'<script src="/assets/vl.js?v={V}" defer></script>')
        G['write'](path, G['page'](path, f'{m.TITLE}: RRB NTPC Visual Lesson | A2Z Prep', f'Learn {m.TITLE} for RRB NTPC step by step: {m.LEAD}',
                                   body, crumbs=[('/', 'Home'), ('/rrb-ntpc/', 'RRB NTPC'), (base, 'Visual lessons'), (path, m.TITLE)]))
    print('visual lessons linked into', link_into_study(G), 'study pages')


def link_into_study(G):
    """Show visual lessons inside the RRB NTPC study material: a panel on the book page, a column in its syllabus table,
    and a 'Watch the visual lesson' box at the top of every study topic page that covers an NTPC syllabus point."""
    e = G['e']; ROOT = G['ROOT']; base = '/rrb-ntpc/visual-lessons/'; AL = all_lessons()
    def btns(t):
        return ''.join(f'<a class="btn alt" href="{base}{s}/">▶ {e(m.TITLE)}</a>' for s, m in AL.get(t, []))
    # topic pages
    per_page = {}
    for subj, items in G['PLAN'].get('NTPC', {}).get('subj', {}).items():
        for it in items:
            if it['t'] not in AL: continue
            for h, url in it['l']:
                per_page.setdefault(url.split('?')[0], []).append(it['t'])
    for url, ts in per_page.items():
        f = os.path.join(ROOT, url.strip('/'), 'index.html')
        if not os.path.exists(f): continue
        h = open(f, encoding='utf-8').read()
        if 'vl-inline' in h: continue
        box = ('<div class="panel vl-inline"><p class="eyebrow">Visual lesson · read aloud · works on slow internet</p><p style="margin:4px 0 10px">Prefer to watch and listen? This topic is also taught step by step on screen, read aloud by your phone.</p><div class="btns">'
               + ''.join(btns(t) for t in dict.fromkeys(ts)) + '</div></div>')
        h2 = re.sub(r'(</h1>)', r'\1' + box.replace('\\', '\\\\'), h, count=1)
        open(f, 'w', encoding='utf-8').write(h2)
    # book page
    f = os.path.join(ROOT, 'study-material', 'rrb-ntpc', 'index.html')
    h = open(f, encoding='utf-8').read()
    if 'vl-book' not in h:
        n = sum(len(v) for v in AL.values())
        panel = (f'<div class="panel vl-book"><h2>▶ Visual lessons: watch and listen</h2><p>Every topic of the RRB NTPC syllabus is also taught as a visual lesson: the idea builds up on screen step by step while your phone reads it aloud, with "check yourself" questions as you go. Like a video class, but it works on slow internet. {n} lessons, all free.</p>'
                 f'<div class="btns"><a class="btn alt" href="{base}">Open all visual lessons</a></div></div>')
        h = h.replace('<div class="panel"><h2>Contents</h2>', panel + '<div class="panel"><h2>Contents</h2>', 1)
        h = h.replace('<th>Read it here</th></tr>', '<th>Read it here</th><th>Visual lesson</th></tr>')
        def row(m):
            t = m.group(1); ls = ' '.join(f'<a href="{base}{s}/">▶ Watch{" part " + str(i + 1) if len(AL.get(G["html"].unescape(t), [])) > 1 else ""}</a>' for i, (s, _) in enumerate(AL.get(G['html'].unescape(t), [])))
            return m.group(0) + f'<td>{ls}</td>'
        h = re.sub(r'<tr><td>(.*?)</td><td>.*?</td>(?=</tr>)', row, h)
        h = h.replace('<tr class="sub"><th colspan="2">', '<tr class="sub"><th colspan="3">')
        open(f, 'w', encoding='utf-8').write(h)
    return len(per_page)
