#!/usr/bin/env python3
"""Write /offline.json: the list of every file the A2Z Prep app saves for offline use.

The service worker (/sw.js) reads this list. On first download it saves every file; after that it
fetches only the files whose hash changed and drops files that are no longer listed, so updates stay small.

Run after a build (build.py calls it at the end):  python3 tools/offline_build.py
Standard library only.
"""
import hashlib, json, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, 'offline.json')

# Folders that are never needed offline: share images, Instagram reels, the admin page, sources.
SKIP_DIRS = {'.git', '.github', '.well-known', 'admin', 'social', '__pycache__'}
SKIP_PREFIX = ('/assets/og/', '/assets/social/', '/tools/books/', '/tools/mocks/', '/tools/pool/', '/tools/research/', '/tools/imports/')
KEEP_EXT = {'.html', '.js', '.css', '.json', '.png', '.jpg', '.jpeg', '.svg', '.webp', '.gif', '.webmanifest', '.woff2'}
SKIP_FILES = {'/offline.json', '/sw.js', '/sitemap.xml', '/robots.txt', '/404.html', '/README.md', '/CNAME'}
# /tools/ mixes build sources with the built tool pages: keep only the tool pages listed in the sitemap.
def sitemap_tools():
    try:
        sm = open(os.path.join(ROOT, 'sitemap.xml'), encoding='utf-8').read()
    except OSError:
        return set()
    return set(re.findall(r'<loc>https://www\.a2zprep\.in(/tools/[^<]*)</loc>', sm))
# Pages carry ?v=<hash> on the shared stylesheet and script; that tag alone is not a content change.
VTAG = re.compile(rb'\?v=[0-9a-f]{8}')


def file_hash(path, data):
    if path.endswith('.html'):
        data = VTAG.sub(b'', data)
    return hashlib.sha1(data).hexdigest()[:10]


def collect():
    tool_pages = sitemap_tools()
    files = {}
    total = 0
    for d, dirs, names in os.walk(ROOT):
        rel_d = '/' + os.path.relpath(d, ROOT).replace(os.sep, '/').strip('.').strip('/')
        rel_d = '/' if rel_d == '/' else rel_d + '/'
        dirs[:] = sorted(x for x in dirs if x not in SKIP_DIRS and not x.startswith('.'))
        for n in sorted(names):
            p = rel_d + n
            ext = os.path.splitext(n)[1].lower()
            if ext not in KEEP_EXT or p in SKIP_FILES or p.startswith(SKIP_PREFIX):
                continue
            if p.startswith('/tools/') and not (n == 'index.html' and rel_d in tool_pages):
                continue
            data = open(os.path.join(d, n), 'rb').read()
            url = p[:-len('index.html')] if n == 'index.html' else p
            files[url] = file_hash(p, data)
            total += len(data)
    return files, total


def main():
    files, total = collect()
    version = hashlib.sha1(json.dumps(files, sort_keys=True).encode()).hexdigest()[:12]
    out = {'v': version, 'bytes': total, 'count': len(files), 'files': files}
    with open(OUT, 'w') as f:
        json.dump(out, f, separators=(',', ':'), sort_keys=False)
    print(f'offline.json: {len(files)} files, {total / 1e6:.1f} MB, version {version}')


if __name__ == '__main__':
    main()
