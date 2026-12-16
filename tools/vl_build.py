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
    """Lessons live inside the study material topic pages (no separate section). Old lesson URLs redirect there."""
    n, homes = embed_into_study(G)
    ROOT = G['ROOT']; base = '/rrb-ntpc/visual-lessons/'
    def redirect(path, to):
        d = os.path.join(ROOT, path.strip('/')); os.makedirs(d, exist_ok=True)
        open(os.path.join(d, 'index.html'), 'w', encoding='utf-8').write(
            f'<!doctype html><html lang="en"><head><meta charset="utf-8"><title>A2Z Prep</title><link rel="canonical" href="{G["SITE"]}{to}">'
            f'<meta name="robots" content="noindex,follow"><meta http-equiv="refresh" content="0; url={to}"></head><body><p><a href="{to}">Continue</a></p></body></html>')
    redirect(base, '/study-material/rrb-ntpc/')
    for slug, to in homes.items():
        redirect(f'{base}{slug}/', to)
    print('visual lessons embedded in', n, 'study pages')


def embed_into_study(G):
    e = G['e']; ROOT = G['ROOT']; AL = all_lessons(); bym = {s: (t, m) for t, v in AL.items() for s, m in v}
    V = hashlib.md5(open(os.path.join(HERE, 'vl.js'), 'rb').read()).hexdigest()[:8]
    per_page = {}
    for subj, items in G['PLAN'].get('NTPC', {}).get('subj', {}).items():
        for it in items:
            for h, url in it['l']:
                for s_, m in AL.get(it['t'], []):
                    per_page.setdefault(url.split('?')[0], []).append(s_)
    homes = {}
    for url, sl in per_page.items():
        f = os.path.join(ROOT, url.strip('/'), 'index.html')
        if not os.path.exists(f): continue
        h = open(f, encoding='utf-8').read()
        if 'vl-embed' in h: continue
        sl = list(dict.fromkeys(sl)); data = ''; btn = ''
        for s_ in sl:
            homes.setdefault(s_, url)
            m = bym[s_][1]
            data += f'<script type="application/json" id="vld-{s_}">' + json.dumps({'scenes': m.SCENES}, ensure_ascii=False).replace('<', '\\u003c') + '</script>'
            nq = sum(1 for x in m.SCENES if x.get('q'))
            btn += f'<button class="btn alt" type="button" data-vl-open="vld-{s_}">▶ {e(m.TITLE)} <small>· {len(m.SCENES)} steps, {nq} checks</small></button>'
        box = (f'<div class="panel vl-embed"><p class="eyebrow">Watch and listen</p><p style="margin:4px 0 10px">Learn this topic step by step on screen, read aloud by your phone. Works on slow internet.</p>'
               f'<div class="btns">{btn}</div><div class="vl-host" hidden></div>{data}</div>')
        h = re.sub(r'<div class="panel vl-inline">.*?</div></div>', '', h, flags=re.S)
        h = h.replace('</h1>', '</h1>' + box, 1)
        h = h.replace('</body>', f'<script src="/assets/vl.js?v={V}" defer></script></body>', 1)
        open(f, 'w', encoding='utf-8').write(h)
    return len(per_page), homes
