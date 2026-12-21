"""Final search-engine pass over the built site (A2Z Prep).
Runs after every page is written:
- sitemap.xml lists exactly the indexable pages (no noindex pages or redirect stubs, nothing missing),
  with lastmod = the real date a page's main content last changed (tracked in tools/lastmod.json);
- English and Hindi versions of the same page point at each other (hreflang), so Google shows the right one;
- duplicate titles get the page's own heading in front; titles longer than 65 characters drop the brand suffix
  (Google cuts them off anyway, and the brand still shows as the site name)."""
import os, re, glob, json, hashlib, html, datetime

SITE = 'https://www.a2zprep.in'
SUFFIX = ' | A2Z Prep'


def _path(root, f):
    rel = os.path.relpath(f, root).replace(os.sep, '/')
    return '/' if rel == 'index.html' else '/' + rel[:-len('index.html')]


def _forward(root, f, files):
    """An old page that the current build no longer makes: forward it to the closest live page."""
    p = _path(root, f)
    par = p.rstrip('/').rsplit('/', 1)[0] + '/'
    name = p.rstrip('/').rsplit('/', 1)[1]
    sib = sorted(q for q in files if q.startswith(par) and q != p and q.count('/') == p.count('/') and q.rstrip('/').rsplit('/', 1)[1].startswith(name))
    to = sib[0] if sib else (par if par in files else '/')
    open(f, 'w', encoding='utf-8').write(f'<!doctype html><html lang="en"><head><meta charset="utf-8"><title>Moved</title><link rel="canonical" href="{SITE}{to}">'
                                         f'<meta name="robots" content="noindex,follow"><meta http-equiv="refresh" content="0;url={to}"></head><body><p>This page has moved: <a href="{to}">{to}</a></p></body></html>')


def run(root, tools, t0=None, pages=None):
    today = (datetime.datetime.utcnow() + datetime.timedelta(hours=5, minutes=30)).date().isoformat()
    files = {}
    for f in glob.glob(os.path.join(root, '**', 'index.html'), recursive=True):
        if os.sep + 'node_modules' + os.sep in f or os.sep + '.git' + os.sep in f:
            continue
        files[_path(root, f)] = f
    # the tools/ folder holds source templates as well as a few built pages: only treat built pages there as pages
    if pages is not None:
        built = set(pages)
        files = {p: f for p, f in files.items() if not p.startswith('/tools/') or p in built}
    if t0:
        stale = [f for f in files.values() if os.path.getmtime(f) < t0]
        live = {p for p, f in files.items() if os.path.getmtime(f) >= t0}
        for f in stale: _forward(root, f, live)
    head = {}
    for p, f in files.items():
        s = open(f, encoding='utf-8').read()
        head[p] = s
    idx = {p for p, s in head.items() if 'noindex' not in s[:6000] and 'http-equiv="refresh"' not in s[:3000]}
    # titles
    titles = {}
    for p in idx:
        m = re.search(r'<title>([^<]*)</title>', head[p]); titles[p] = m.group(1) if m else ''
    by = {}
    for p, t in titles.items(): by.setdefault(t, []).append(p)
    changed = {}
    for t, ps in by.items():
        if len(ps) > 1 and t:
            for p in ps:
                m = re.search(r'<h1[^>]*>(.*?)</h1>', head[p], re.S)
                h1 = html.unescape(re.sub(r'<[^>]+>', '', m.group(1))).strip() if m else ''
                base = html.unescape(t)
                if h1 and h1.lower() not in base.lower():
                    changed[p] = f'{h1}: {base}'
                else:  # same heading too: name the parent section (e.g. the book or class) instead
                    par = p.rstrip('/').rsplit('/', 1)[0] + '/'
                    pm = re.search(r'<h1[^>]*>(.*?)</h1>', head.get(par, ''), re.S)
                    ph = html.unescape(re.sub(r'<[^>]+>', '', pm.group(1))).strip() if pm else ''
                    if ph and ph.lower() not in base.lower():
                        b2 = base[:-len(SUFFIX)] if base.endswith(SUFFIX) else base
                        changed[p] = f'{b2} ({ph})'
    for p, t in titles.items():
        cur = changed.get(p, html.unescape(t))
        keep = p == '/' or p == '/current-affairs/' or p.count('/') == 2 or p.endswith('/practice/')  # titles restored to their 19 Dec wording
        if len(cur) > 65 and cur.endswith(SUFFIX) and not keep:
            cur = cur[:-len(SUFFIX)]
        if cur != html.unescape(t):
            changed[p] = cur
    # hreflang pairs
    pairs = {}
    for p in idx:
        if p.startswith('/hi/') and ('/' + p[4:]) in idx:
            pairs[p] = '/' + p[4:]; pairs['/' + p[4:]] = p
    for p in set(changed) | set(pairs):
        s = head[p]; orig = s
        if p in changed:
            nt = html.escape(changed[p], quote=False)
            s = re.sub(r'<title>[^<]*</title>', f'<title>{nt}</title>', s, count=1)
            s = re.sub(r'(<meta property="og:title" content=")[^"]*(")', lambda m: m.group(1) + html.escape(changed[p]) + m.group(2), s, count=1)
        if p in pairs:
            en, hi = (pairs[p], p) if p.startswith('/hi/') else (p, pairs[p])
            s = re.sub(r'<link rel="alternate" hreflang="[^"]*" href="[^"]*">', '', s)
            tag = (f'<link rel="alternate" hreflang="en" href="{SITE}{en}"><link rel="alternate" hreflang="hi" href="{SITE}{hi}">'
                   f'<link rel="alternate" hreflang="x-default" href="{SITE}{en}">')
            s = s.replace('</head>', tag + '</head>', 1)
        if s != orig:
            open(files[p], 'w', encoding='utf-8').write(s); head[p] = s
    # lastmod from the main content only (ignores the shared header and footer)
    lmf = os.path.join(tools, 'lastmod_real.json')
    old = json.load(open(lmf)) if os.path.exists(lmf) else {}
    lm = {}
    for p in sorted(idx):
        s = head[p]
        m = re.search(r'<main[^>]*>(.*)</main>', s, re.S)
        body = m.group(1) if m else s
        body = re.sub(r'Last updated[^<]*', '', body)
        h = hashlib.md5(body.encode('utf-8')).hexdigest()[:12]
        lm[p] = old[p] if p in old and old[p][0] == h else [h, today]
    json.dump(lm, open(lmf, 'w'), separators=(',', ':'))
    urls = ''.join(f'<url><loc>{SITE}{p}</loc><lastmod>{lm[p][1]}</lastmod></url>' for p in sorted(idx, key=lambda x: (x.count('/'), x)))
    open(os.path.join(root, 'sitemap.xml'), 'w').write(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>\n')
    return len(idx), len(changed), len(pairs) // 2
