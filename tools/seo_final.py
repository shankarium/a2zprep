"""Final search-engine pass over the built site (A2Z Prep).
Runs after every page is written:
- sitemap.xml lists exactly the indexable pages (no noindex pages or redirect stubs, nothing missing),
  with lastmod = the real date a page's main content last changed (tracked in tools/lastmod.json);
- English and Hindi versions of the same page point at each other (hreflang), so Google shows the right one;
- duplicate titles get the page's own heading in front; titles longer than 65 characters drop the brand suffix
  (Google cuts them off anyway, and the brand still shows as the site name)."""
import os, re, glob, json, hashlib, html, datetime, collections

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
    same = [q for q in files if q.startswith(par) and q != p and q.count('/') == p.count('/')]
    sib = sorted(q for q in same if q.rstrip('/').rsplit('/', 1)[1].startswith(name + '-'))
    if not sib:  # e.g. ...-model-paper-3 gone: the same series' paper 1 or 2
        base = re.sub(r'-\d+$', '', name)
        if base != name:
            sib = sorted(q for q in same if re.sub(r'-\d+$', '', q.rstrip('/').rsplit('/', 1)[1]) == base)
    to = sib[0] if sib else None
    while to is None:  # the nearest live parent section, not the home page
        if par in files or par == '/':
            to = par
        else:
            par = par.rstrip('/').rsplit('/', 1)[0] + '/'
    if os.path.exists(f) and f'content="0;url={to}"' in open(f, encoding='utf-8').read(): return   # already forwards there: leave it, so builds do not flip its form
    open(f, 'w', encoding='utf-8').write(f'<!doctype html><html lang="en"><head><meta charset="utf-8"><title>Moved</title><link rel="canonical" href="{SITE}{to}">'
                                         f'<meta http-equiv="refresh" content="0;url={to}"></head><body><p>This page has moved: <a href="{to}">{to}</a></p></body></html>')


# Links that make extra addresses of the same page. Google crawls each ?query as a separate URL and then files it
# under "Alternative page with proper canonical tag" (or "Excluded by noindex" for the sign-in page). The pages read
# these values from the #fragment instead, which Google ignores, so every page has one address.
_HASH_Q = (
    (re.compile(r'^/study/'), re.compile(r'^b=[\w-]+$')),       # reading inside an exam's notes
    (re.compile(r'^/request/$'), None),                          # request form, pre-filled from the page it came from
    (re.compile(r'^/login/$'), re.compile(r'^next=')),           # sign in, then go back
    (re.compile(r'^/tools/study-planner/$'), re.compile(r'^exam=[A-Z0-9]+$')),
)
_URL = re.compile(r'(?<=["\'])(/[A-Za-z0-9_\-./%]*)(\?[^"\'#\s<>]*)?(#[^"\'\s<>]*)?(?=["\'])')
_REFRESH = re.compile(r'http-equiv="refresh" content="0;\s*url=([^"]+)"')


def _stub_map(head):
    """Redirect stubs (moved pages): path -> final address, following chains."""
    m = {}
    for p, s in head.items():
        r = _REFRESH.search(s[:3000])
        if r: m[p] = html.unescape(r.group(1))
    def final(p, seen=()):
        to = m[p]; tp = to.split('#')[0]
        if tp in m and tp not in seen and tp != p:
            nxt = final(tp, seen + (p,))
            return nxt if '#' in nxt or '#' not in to else nxt.split('#')[0] + '#' + to.split('#', 1)[1]
        return to
    return {p: final(p) for p in m}


def clean_links(s, stubs):
    """Point links at the page's one address: moved pages to where they moved, ?query values into the #fragment."""
    def fix(mo):
        path, q, frag = mo.group(1), mo.group(2) or '', mo.group(3) or ''
        qv = html.unescape(q[1:]) if q else ''
        if path in stubs:
            to = stubs[path]
            if '#' in to or frag:
                return to if '#' in to else to + frag
            if re.match(r'^b=[\w-]+$', qv) and to.startswith('/study/'):
                return to + '#' + qv
            return to
        if q and not frag:
            for pr, vr in _HASH_Q:
                if pr.match(path) and (vr is None or vr.match(qv)):
                    return path + '#' + q[1:]
        return mo.group(0)
    return _URL.sub(fix, s)


def _tidy(root, files, head):
    """Moved-page stubs carry a canonical and an instant refresh, but no noindex (mixed signals keep them in the
    "Excluded by noindex" and "Alternative page" rows instead of being treated as redirects). Then fix links."""
    for p, s in list(head.items()):
        if _REFRESH.search(s[:3000]) and '<meta name="robots"' in s[:3000]:
            s = re.sub(r'<meta name="robots" content="noindex(,follow)?">', '', s, count=1)
            open(files[p], 'w', encoding='utf-8').write(s); head[p] = s
    stubs = _stub_map(head)
    for p in stubs:  # a stub that points at another stub: send it straight to the end (no redirect chains)
        s = head[p]; r = _REFRESH.search(s[:3000]); to = html.unescape(r.group(1)); fin = stubs[p]
        if to != fin and to.split('#')[0] in stubs:
            s = s.replace(r.group(0), f'http-equiv="refresh" content="0;url={fin}"', 1)
            s = re.sub(r'<link rel="canonical" href="[^"]*">', f'<link rel="canonical" href="{SITE}{fin.split("#")[0]}">', s, count=1)
            s = s.replace(f'href="{r.group(1)}"', f'href="{fin}"')
            open(files[p], 'w', encoding='utf-8').write(s); head[p] = s
    n = 0
    for p, s in head.items():
        if p in stubs: continue
        t = clean_links(s, stubs)
        if t != s:
            open(files[p], 'w', encoding='utf-8').write(t); head[p] = t; n += 1
    # data files that pages turn into links (mock-test topic links, study plans), and the not-found page
    for f in [os.path.join(root, '404.html')] + glob.glob(os.path.join(root, 'assets', '*.json')) + glob.glob(os.path.join(root, 'assets', 'mocks', '*.json')):
        s = open(f, encoding='utf-8').read(); t = clean_links(s, stubs)
        if t != s: open(f, 'w', encoding='utf-8').write(t)
    return stubs, n


def _retire(root, tools, files, t0=None):
    """Pages taken off the site keep forwarding to the closest live page (Search Console reports them as 404 otherwise)."""
    # pages taken off the site keep forwarding to the closest live page (Search Console reports them as 404 otherwise)
    rf = os.path.join(tools, 'retired.json')
    retired = json.load(open(rf)) if os.path.exists(rf) else []
    for p in retired:
        if p not in files:
            f = os.path.join(root, p.strip('/'), 'index.html')
            os.makedirs(os.path.dirname(f), exist_ok=True)
            open(f, 'w').write(''); os.utime(f, (0, 0)); files[p] = f
    if t0:
        stale = [f for f in files.values() if os.path.getmtime(f) < t0]
        live = {p for p, f in files.items() if os.path.getmtime(f) >= t0}
        for f in stale: _forward(root, f, live)
    else:  # only the retired pages need forwarding
        live = {p for p in files if p not in retired}
        for p in retired:
            s0 = open(files[p], encoding='utf-8').read(3000)
            if not s0 or 'http-equiv="refresh"' in s0: _forward(root, files[p], live)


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
    _retire(root, tools, files, t0)
    head = {}
    for p, f in files.items():
        s = open(f, encoding='utf-8').read()
        head[p] = s
    _tidy(root, files, head)
    print('closed to Google, still open to students:', close_weak(files, head))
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
    # language links must not point at pages closed to Google
    for p in idx:
        t = re.sub(r'<link rel="alternate" hreflang="[^"]*" href="' + re.escape(SITE) + r'([^"]*)"\s*/?>\n?', lambda m: m.group(0) if m.group(1) in idx else '', head[p])
        if t != head[p]:
            if t.count('hreflang=') < 2: t = re.sub(r'<link rel="alternate" hreflang="[^"]*"[^>]*>\n?', '', t)
            head[p] = t; open(files[p], 'w', encoding='utf-8').write(t)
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
    sitemap(root, tools, head, idx, today)
    print('ad code taken off weak pages:', ads_off_weak(root, files, head, idx))
    return len(idx), len(changed), len(pairs) // 2


_ADS = re.compile(r'<script[^>]*src="https://pagead2\.googlesyndication\.com/pagead/js/adsbygoogle\.js[^"]*"[^>]*></script>\n?')
MIN_WORDS = 300


def words(s):
    m = re.search(r'<main.*?</main>', s, re.S)
    b = re.sub(r'<(script|style|svg|nav)\b.*?</\1>', ' ', m.group(0) if m else s, flags=re.S)
    return len(html.unescape(re.sub(r'<[^>]+>', ' ', b)).split())


# Current affairs: the hub and the month pages are open; day and topic pages repeat the month page (Jan 2027).
# Sections open to Google by rule; any other page must be listed in tools/keep_open.json (Dec 2026, after Google dropped most of the site).
CORE = re.compile(r'^/$|^/[^/]+/$|^/[^/]+/(syllabus|admit-card-answer-key-result)/$|^/(practice|tools|exam-analysis|state-government-exams)/|^/current-affairs/[a-z]+-20\d\d/$')


def close_weak(files, head):
    """Near-copies stay on the site for students but leave Google (Dec 2026, after AdSense's low-value content answer):
    of each mock test series only test 1 stays in search; short drills repeat practice pages; the monthly digest
    repeats /current-affairs/<month>/; one-question written pages and utility pages have too little of their own."""
    n = 0
    series = {}
    for p in head:
        m = re.match(r'^/mock-tests/(.+?)-(\d+)(-hindi)?/$', p)
        if m: series.setdefault((m.group(1), m.group(3)), []).append((int(m.group(2)), p))
    weak = {p for v in series.values() for _, p in sorted(v)[1:]}
    weak |= {p for p in head if re.match(r'^/mock-tests/.*(sectional-drill|practice-set|mini-mock)-\d+/$', p)}
    weak |= {p for p in head if p.startswith('/study/current-affairs/current-affairs-digest-')
             and p.replace('/study/current-affairs/current-affairs-digest-', '/current-affairs/') in head} | {'/parent/', '/challenge/', '/delete-account/'}
    weak |= {p for p, s in head.items() if p.startswith('/ca-foundation/written-practice/') and words(s) < MIN_WORDS}
    keep = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'keep_open.json'), encoding='utf-8'))
    op, re_ = set(keep['open']) | set(keep['reopen']), set(keep['reopen'])
    weak = (weak | {p for p in head if not CORE.match(p)}) - op
    for p in re_ & set(head):
        s = re.sub(r'<meta name="robots" content="[^"]*noindex[^"]*">', '', head[p])
        if s != head[p]: open(files[p], 'w', encoding='utf-8').write(s); head[p] = s
    for p in sorted(weak):
        s = head.get(p, '')
        if not s or 'noindex' in s[:6000] or 'http-equiv="refresh"' in s[:3000]: continue
        s = s.replace('<link rel="canonical"', '<meta name="robots" content="noindex,follow"><link rel="canonical"', 1); n += 1
        open(files[p], 'w', encoding='utf-8').write(s); head[p] = s
    return n


def ads_off_weak(root, files, head, idx):
    """AdSense turned the site down for low-value content (Dec 2026). Pages closed to Google, pages under 300 words and the
    not-found page carry no ad code. A page that grows past 300 words gets it back with the next build."""
    n = 0
    for p, s in head.items():
        if p == '/' or 'adsbygoogle.js' not in s: continue
        if p not in idx or words(s) < MIN_WORDS:
            s = _ADS.sub('', s); n += 1
            open(files[p], 'w', encoding='utf-8').write(s); head[p] = s
    f = os.path.join(root, '404.html'); s = open(f, encoding='utf-8').read(); t = _ADS.sub('', s)
    if t != s: open(f, 'w', encoding='utf-8').write(t)
    return n


_SKIP = re.compile(r'<(script|style|svg|nav|template)\b.*?</\1>|<div class="byline">.*?</div>|<p class="updated">.*?</p>|<!--.*?-->', re.S)


def blocks(s):
    """The page's own text, as a set of pieces: the shared header, footer, share box and date lines are left out."""
    m = re.search(r'<main[^>]*>(.*)</main>', s, re.S)
    b = _SKIP.sub(' ', m.group(1) if m else s)
    b = re.sub(r'<section><div class="wrap"><div (?:data-share|class="panel morebox").*?</section>', ' ', b, flags=re.S)
    b = re.sub(r'<div class="panel" id="samples">.*?(?=<div class="panel"|</section>)', ' ', b, flags=re.S)  # sample questions are re-picked when the bank grows
    b = re.sub(r'<h1[^>]*>.*?</h1>', lambda h: re.sub(r'\b20\d\d(?:[–-]\d\d)?\b', 'year', h.group(0)), b, flags=re.S)  # a new year in the heading is not new content, so it does not move the date
    b = re.sub(r'</?(?:b|i|em|strong|span|a|sup|sub|small|mark|time|code)\b[^>]*>', '', b)
    return {t for t in (re.sub(r'\s+', ' ', html.unescape(x)).strip() for x in re.split(r'<[^>]+>', b)) if len(t) > 3}


def changed_pages(old, new, common=40):
    """Pages whose own content changed. old and new: path -> set of text pieces. Text that turns up on many pages
    at once is a change of the shared layout, not of the page, so it does not count."""
    add = {p: b - old[p] for p, b in new.items() if p in old}
    gone = {p: old[p] - b for p, b in new.items() if p in old}
    n = collections.Counter(t for b in add.values() for t in b); g = collections.Counter(t for b in gone.values() for t in b)
    return {p for p in add if any(n[t] < common for t in add[p]) or any(g[t] < common and len(t) > 40 for t in gone[p])}


def _published_version(root, idx):
    """The last published version of each page (git HEAD) and its dates."""
    import subprocess
    f = {p: (p.strip('/') + '/' if p != '/' else '') + 'index.html' for p in idx}; ps = sorted(idx)
    r = subprocess.run(['git', 'cat-file', '--batch'], cwd=root, input=''.join(f'HEAD:{x}\n' for x in [f[p] for p in ps] + ['tools/lastmod_real.json']).encode(), capture_output=True, check=True).stdout
    out, i = [], 0
    for _ in range(len(ps) + 1):
        e_ = r.index(b'\n', i); h = r[i:e_].split()
        if h[-1] == b'missing': out.append(None); i = e_ + 1; continue
        n = int(h[2]); out.append(r[e_ + 1:e_ + 1 + n].decode('utf-8', 'replace')); i = e_ + 1 + n + 1
    lm = json.loads(out[-1] or '{}')
    return {p: blocks(x) for p, x in zip(ps, out) if x and 'http-equiv="refresh"' not in x[:3000]}, {p: v if isinstance(v, str) else v[1] for p, v in lm.items()}


def sitemap(root, tools, head, idx, today):
    """lastmod = the day a page's own content last changed (tools/lastmod_real.json). It is compared with the last
    published version, so a rebuild or a change of the shared layout does not move the dates."""
    lmf = os.path.join(tools, 'lastmod_real.json')
    try: old, was = _published_version(root, idx)
    except Exception as ex:  # no git history here: keep the saved dates
        print('lastmod: could not read the published version:', ex)
        was = {p: v if isinstance(v, str) else v[1] for p, v in json.load(open(lmf)).items()}; old = {p: blocks(head[p]) for p in was if p in idx}
    ch = changed_pages(old, {p: blocks(head[p]) for p in idx})
    lm = {p: was[p] if p in old and p in was and p not in ch else today for p in sorted(idx)}
    json.dump(lm, open(lmf, 'w'), separators=(',', ':'))
    print('pages whose own content changed since the last publish:', sum(v == today for v in lm.values()))
    pf = os.path.join(tools, 'published.json'); pub = json.load(open(pf)) if os.path.exists(pf) else {}
    lm = {p: [0, max(d, pub.get(p, d))] for p, d in lm.items()}
    _dates(root, tools, head, idx, lm, today)
    urls = ''.join(f'<url><loc>{SITE}{p}</loc><lastmod>{lm[p][1]}</lastmod></url>' for p in sorted(idx, key=lambda x: (x.count('/'), x)))
    open(os.path.join(root, 'sitemap.xml'), 'w').write(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>\n')


# No date line on these: current affairs is kept without dates at the top (Shankar, December 2026); lessons, games and legal pages do not need one.
_NO_LINE = re.compile(r'^/(current-affairs|daily-quiz|daily|kids|school|login|admin|my-prep|request|search|contact|terms|privacy-policy|delete-account|ml)/|^/$')


def _show_date(p, s, d):
    """One visible date a page, the same as in the page data and the sitemap: Google asks for the two to agree."""
    a, k, b = s.partition('</h1>')
    y = datetime.date.fromisoformat(d); hi = p.startswith('/hi/')
    t = f'<time datetime="{d}">{y.day} {y:%B %Y}</time>'
    s = re.sub(r'(Facts last checked )<time datetime="[^"]*">([^<]*)</time>', r'\1\2', s)
    line = f'<p class="updated">{"अंतिम अपडेट" if hi else "Last updated"}: {t}</p>'
    if '<p class="updated">Last updated ' in s: return re.sub(r'(<p class="updated">)Last updated \d{1,2} \w+ \d{4}', lambda m: f'{m.group(1)}Last updated: {t}', s, count=1)
    if _NO_LINE.match(p) or not k: return s
    if '<div class="byline">' in s: return s.replace('<div class="byline">', f'<div class="byline"><span>Last updated: {t}</span>', 1)
    a, k, b = s.partition('</h1>')
    m = re.match(r'\s*<p class="lead"[^>]*>.*?</p>', b, re.S)
    cut = m.end() if m else 0
    return a + k + b[:cut] + line + b[cut:]


_DATES = re.compile(r'<script type="application/ld\+json" id="a2z-dates">.*?</script>', re.S)


def _dates(root, tools, head, idx, lm, today):
    """Tell Google when each page first went up and when its main content last changed, so search results can show
    the real updated date instead of the first day Google saw the page. First-seen dates: tools/published.json."""
    pf = os.path.join(tools, 'published.json')
    pub = json.load(open(pf)) if os.path.exists(pf) else {}
    for p in sorted(idx):
        pub.setdefault(p, today)
    json.dump(pub, open(pf, 'w'), separators=(',', ':'), sort_keys=True)
    for p in idx:
        s = head[p]; orig = s
        d0, d1 = pub[p], max(lm[p][1], pub[p])
        # The page shows only "Last updated", so the page data gives only that date too: a hidden first-published date made search
        # results show the old day. Daily current affairs pages keep theirs: it is the day of the news.
        P = f', "datePublished": "{d0}"' if p.startswith('/current-affairs/') else ''
        s = _DATES.sub('', s)
        if '"@type": "Article"' in s:  # exam guides already carry an Article block: give it the real dates
            t = re.sub(r'("@type": "Article"[^<]*?)"dateModified": "[^"]*"(, "datePublished": "[^"]*")?',
                       lambda m: f'{m.group(1)}"dateModified": "{d1}"{P}', s, count=1)
            if t == s and not re.search(r'"@type": "Article"[^<]*?"dateModified"', s):
                t = s.replace('"@type": "Article", ', f'"@type": "Article", "dateModified": "{d1}"{P}, ', 1)
            s = t
        else:
            ld = json.dumps({'@context': 'https://schema.org', '@type': 'WebPage', 'url': SITE + p, **({'datePublished': d0} if P else {}), 'dateModified': d1})
            s = s.replace('</head>', f'<script type="application/ld+json" id="a2z-dates">{ld}</script></head>', 1)
        s = _show_date(p, s, d1)
        if s != orig:
            open(os.path.join(root, p.strip('/'), 'index.html') if p != '/' else os.path.join(root, 'index.html'), 'w', encoding='utf-8').write(s); head[p] = s
