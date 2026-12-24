"""Visual lessons ("See it in pictures"): tools/vz/l_*.py hold the lessons, kit.py draws them.
Each lesson sits at the top of its study topic. Exam study pages and /visual-lessons/ list them. A lesson whose topic
page cannot be found stops the build, so lessons can never vanish quietly again."""
import os, json, re, hashlib, importlib.util, sys, glob, html
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, 'vz'))
import kit, vz_hi
e = lambda s: html.escape(str(s), quote=True)


def load():
    kit.LESSONS.clear(); kit.ERRS.clear(); bad = []
    for f in sorted(glob.glob(os.path.join(HERE, 'vz', 'l_*.py'))):
        sp = importlib.util.spec_from_file_location('vz_' + os.path.basename(f)[:-3], f); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m)
    ids = set()
    for l in kit.LESSONS:
        assert l['id'] not in ids, ('two lessons with one id', l['id']); ids.add(l['id'])
        for s in l['scenes']:
            if 'q' in s:
                assert 0 <= s['a'] < len(s['o']) and len(set(s['o'])) == len(s['o']), ('quiz', l['id'], s['q']); continue
            ks = [int(x) for x in re.findall(r'data-k="(\d+)"', s['svg'])]
            if ks and max(ks) >= len(s['say']): bad.append((l['id'], s['t'], 'part never shown', max(ks), len(s['say'])))
            if any(not x.strip() for x in s['say']): bad.append((l['id'], s['t'], 'empty sentence'))
    assert not bad, bad
    assert not kit.ERRS, kit.ERRS
    return kit.LESSONS


def _stage(s): return f'<p class="vz-t">{e(s["t"])}</p><svg viewBox="0 0 360 {s["h"]}" role="img" aria-label="{e(s["t"])}">' + re.sub(r' class="(pop|up|side|fade|drop)"', '', s['svg']) + '</svg>'


def panel(l, nxt=None, prac=''):
    hd = hs = ''
    if l.get('hi'):   # Hindi pictures, captions and voice for the same lesson
        d = json.dumps(l['hi']['scenes'], ensure_ascii=False, separators=(',', ':')); l['hijson'] = d
        hd = f' data-hi="/assets/vz/{l["id"]}.hi.json?v={hashlib.md5(d.encode()).hexdigest()[:8]}"'
        hs = '<div class="vz-lg" role="group" aria-label="Language"><button type="button" data-lg="en" aria-pressed="true">English</button><button type="button" data-lg="hi" lang="hi" aria-pressed="false">हिंदी</button></div>'
    pics = [s for s in l['scenes'] if 'svg' in s]; words = sum(len(x.split()) for s in l['scenes'] for x in (s.get('say') or [s['q'], s['why']]))
    mins = max(1, round(words / 135)); d = json.dumps(l['scenes'], ensure_ascii=False, separators=(',', ':')); l['json'] = d
    v = hashlib.md5(d.encode()).hexdigest()[:8]; poster = l.get('poster') or max(pics[:3], key=lambda s: len(s['svg']))
    txt = ''.join(f'<h4>{e(s["t"])}</h4><p>{e(" ".join(s["say"]))}</p>' for s in pics)
    nx = f' data-next="{e(nxt["url"])}#see" data-nextt="{e(nxt["title"])}"' if nxt else ''
    return (f'<div class="vz" id="see" data-vz="{l["id"]}" data-src="/assets/vz/{l["id"]}.json?v={v}"{hd}{nx}{f" data-prac={chr(34)}{e(prac)}{chr(34)}" if prac else ""}>'
            f'<div class="vz-h"><b>🎬 See it in pictures</b><span>{len(pics)} pictures · {mins} min · with voice</span>{hs}</div><div class="vz-seg" hidden></div>'
            f'<div class="vz-st">{_stage(poster)}<button type="button" class="vz-go"><i aria-hidden="true">▶</i><span>Play this lesson</span></button></div>'
            f'<p class="vz-cap" aria-live="polite" hidden></p><div class="vz-ctl" hidden><button type="button" data-v="mute"></button><button type="button" data-v="prev">◂<span class="vh">Back</span></button>'
            f'<button type="button" data-v="play">▶<span class="vh">Play</span></button><button type="button" data-v="next">▸<span class="vh">Next</span></button><button type="button" data-v="rate"></button></div>'
            + ('<p class="vz-nv" lang="hi" hidden>इस फ़ोन में हिंदी आवाज़ नहीं है। फ़ोन की सेटिंग में “Text-to-speech” खोलकर हिंदी जोड़ लीजिए। तब तक पंक्तियाँ पढ़ते रहिए।</p>' if hs else '') +
            f''
            f'<details class="vz-txt"><summary>Read this lesson as text</summary>{txt}</details></div>'), len(pics), mins


def target(G, l):
    """(file, anchor) of the lesson's topic: its own page, or its heading inside the chapter page."""
    root = G['ROOT']; own = os.path.join(root, l['url'].strip('/'), 'index.html'); ch, tp = l['url'].strip('/').rsplit('/', 1)
    if os.path.exists(own) and '<article' in open(own, encoding='utf-8').read(): return own, None
    f = os.path.join(root, ch, 'index.html')
    if os.path.exists(f) and f'<h2 id="{tp}">' in open(f, encoding='utf-8').read(): return f, tp
    raise AssertionError(('visual lesson has no topic page', l['id'], l['url']))


def build(G):
    root = G['ROOT']; LS = load(); HI = vz_hi.load(LS); out = os.path.join(root, 'assets', 'vz'); os.makedirs(out, exist_ok=True)
    js = open(os.path.join(HERE, 'vz.js'), encoding='utf-8').read(); open(os.path.join(root, 'assets', 'vz.js'), 'w', encoding='utf-8').write(js); V = hashlib.md5(js.encode()).hexdigest()[:8]
    for l in LS: l['hi'] = HI.get(l['id'])
    # where each lesson goes: its own topic first, then the other topics that share it
    P = [dict(l=l, url=u, first=n == 0) for l in LS for n, u in enumerate([l['url']] + l['also'])]
    seen = {}
    for p in P:
        assert p['url'] not in seen, ('two lessons on one topic', p['url'], p['l']['id'], seen.get(p['url'])); seen[p['url']] = p['l']['id']
        f, anc = target(G, dict(p['l'], url=p['url'])); p['f'], p['anc'] = f, anc
        p['at'] = p['url'] + '#see' if not anc else p['url'].rstrip('/').rsplit('/', 1)[0] + '/#see-' + anc
    byurl = {p['url']: p for p in P}; keep = set()
    order = {}   # next lesson = next topic of the same chapter that has one
    for c in G['STUDY']['chapters']:
        o = [x['url'] for x in c['secs'] if x['url'] in byurl]
        for a, b in zip(o, o[1:]): order[a] = b
    for p in P:
        l = p['l']; h = open(p['f'], encoding='utf-8').read(); m = re.search(r'<p class="small inb"><a href="([^"]+)"', h)
        nx = byurl.get(order.get(p['url'])); box, l['n'], l['min'] = panel(l, dict(url=nx['at'], title=nx['l']['title']) if nx else None, m[1] if m else '')
        if p['anc']:
            box = box.replace('id="see"', f'id="see-{p["anc"]}"', 1); k = f'<h2 id="{p["anc"]}">'; j = h.index('</h2>', h.index(k)) + 5; h = h[:j] + box + h[j:]
        else:
            j = h.index('</h1>', h.index('<article')) + 5; m = re.match(r'\s*<p class="updated">.*?</p>', h[j:], re.S); j += m.end() if m else 0; h = h[:j] + box + h[j:]
        if '/assets/vz.js' not in h: h = h.replace('</body>', f'<script src="/assets/vz.js?v={V}" defer></script></body>', 1)
        open(p['f'], 'w', encoding='utf-8').write(h); open(os.path.join(out, l['id'] + '.json'), 'w', encoding='utf-8').write(l['json']); keep.add(l['id'] + '.json')
        if l['hi']: open(os.path.join(out, l['id'] + '.hi.json'), 'w', encoding='utf-8').write(l['hijson']); keep.add(l['id'] + '.hi.json')
    for f in os.listdir(out):
        if f not in keep: os.remove(os.path.join(out, f))
    chk = sum(open(f, encoding='utf-8').read().count('class="vz" id=') for f in {p['f'] for p in P})
    assert chk == len(P), ('visual lessons missing from pages', chk, len(P))
    count = exam_panels(G, byurl); hub(G, LS, byurl); links(G, LS, count)
    print('visual lessons:', len(LS), 'of them in Hindi too:', len(HI), '|', 'on', chk, 'topics; pictures:', sum(l['n'] for l in LS), '; per study book:', count)


def card(p): l = p['l']; return f'<li><a href="{e(p["at"])}"><i aria-hidden="true">▶</i><span><b>{e(l["title"])}</b><small>{l["n"]} pictures · {l["min"]} min{" · English, हिंदी" if l.get("hi") else ""}</small></span></a></li>'


def exam_panels(G, byurl):
    """'Learn by seeing' list on every exam study page, in the order of that exam's own contents."""
    root = G['ROOT']; count = {}
    for bslug, btitle, exams, _ in G['WEBBOOKS']:
        f = os.path.join(root, 'study-material', bslug, 'index.html')
        if not os.path.exists(f): continue
        h = open(f, encoding='utf-8').read(); k = '<div class="panel"><h2>Contents</h2>'
        if k not in h: continue
        a, b = h.split(k, 1); used, li = set(), []
        for u in re.findall(r'<li><a href="(/study/[^"]+?)(?:#b=[^"]*)?">', b.split('</div><div class="panel">')[0]):
            u = u.split('#b=')[0]; q = byurl.get(u.replace('/#', '/') + ('/' if '/#' in u else ''))
            if q and q['l']['id'] not in used: used.add(q['l']['id']); li.append(card(q))
        count[bslug] = len(li)
        if not li: continue
        more = f'<details class="vz-more"><summary>Show all {len(li)} visual lessons</summary><ul class="vz-list">{"".join(li[8:])}</ul></details>' if len(li) > 8 else ''
        a += (f'<div class="panel vz-pan" id="visual"><h2>🎬 Learn by seeing: {len(li)} visual lessons</h2><p>Animated pictures explain each idea step by step, read aloud by your phone. Watch first, then read the notes.</p>'
              f'<ul class="vz-list">{"".join(li[:8])}</ul>{more}</div>')
        open(f, 'w', encoding='utf-8').write(a + k + b)
    return count


def hub(G, LS, byurl):
    chap = {c['slug']: c['title'] for c in G['STUDY']['chapters']}; grp = {}
    for l in LS: grp.setdefault(l['url'].split('/')[2], []).append(card(byurl[l['url']]))
    n = len(LS); pics = sum(l['n'] for l in LS)
    ex = ''.join(f'<a href="/study-material/{b}/#visual">{e(t)}</a>' for b, t, x, _ in G['WEBBOOKS'] if os.path.exists(os.path.join(G['ROOT'], 'study-material', b, 'index.html')) and 'id="visual"' in open(os.path.join(G['ROOT'], 'study-material', b, 'index.html'), encoding='utf-8').read())
    body = (f'<section><div class="wrap stack"><div><p class="eyebrow">Free study material</p><h1>Visual Lessons: Learn by Seeing</h1><p class="lead">{n} short lessons with {pics} animated pictures: graphs, maps, timelines and worked examples that build up step by step while your phone reads them aloud. No video to download, so they open fast on a slow connection.</p></div>'
            f'<div class="panel"><h2>Pick your exam</h2><div class="vz-ex">{ex}</div></div>'
            + ''.join(f'<div class="panel vz-pan"><h2>{e(chap[c])}</h2><ul class="vz-list">{"".join(v)}</ul></div>' for c, v in grp.items()) + '</div></section>')
    u = '/study-material/visual-lessons/'
    G['write'](u, G['page'](u, 'Visual Lessons for Exams: Free Animated Study Material | A2Z Prep', f'Free visual lessons for SSC, Railway, Bank, UPSC, JEE, GATE and State exams: {n} topics explained with animated pictures, maps and graphs, read aloud.', body,
                              crumbs=[('/', 'Home'), ('/study-material/', 'Study material'), (u, 'Visual lessons')], nav='/study-material/'))


def links(G, LS, count):
    """Say it where students look: the big Study notes button of each exam page, and the study material page."""
    root = G['ROOT']; n = 0
    for bslug, _, exams, _ in G['WEBBOOKS']:
        for x in exams:
            f = os.path.join(root, G['SLUG'][x], 'index.html')
            if count.get(bslug, 0) < 3 or not os.path.exists(f): continue
            h = open(f, encoding='utf-8').read()
            if f'/study-material/{bslug}/' in h and 'Full syllabus, read online' in h:
                open(f, 'w', encoding='utf-8').write(h.replace('Full syllabus, read online', f'With {count[bslug]} visual lessons', 1)); n += 1
    f = os.path.join(root, 'study-material', 'index.html'); h = open(f, encoding='utf-8').read(); j = h.index('</p>', h.index('<p class="lead">')) + 4
    box = (f'<a class="vz-ban" href="/study-material/visual-lessons/"><i aria-hidden="true">▶</i><span><b>New: {len(LS)} visual lessons</b><small>Animated pictures, maps and graphs, read aloud</small></span></a>')
    open(f, 'w', encoding='utf-8').write(h[:j] + box + h[j:]); print('exam pages that mention visual lessons:', n)
