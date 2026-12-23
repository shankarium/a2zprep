#!/usr/bin/env python3
"""Consistency audit: every exam must have the same set of components.
Run: python3 tools/audit.py   (exit code 1 if anything is missing)"""
import importlib.util, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location('build', os.path.join(HERE, 'build.py'))
B = importlib.util.module_from_spec(spec); sys.argv = ['build.py']; spec.loader.exec_module(B)
MINQ = 30
CHECKS = [
 ('official', 'Official syllabus (point by point + source)', lambda k: bool(B.S[k].get('official')) and bool(B.S[k].get('officialSrc'))),
    ('papers', 'Previous-year papers: official links, or a note that the body publishes none', lambda k: bool(B.G[k].get('papers')) or bool(B.G[k].get('papersNote'))),
 ('weight', 'Topic weightage from recent papers', lambda k: bool(B.S[k].get('weight'))),
 ('dates', 'Upcoming date or awaited note', lambda k: any(u['code'] == k and (u.get('end') or u['d']) >= B.UPDATED_ISO for u in B.UPC_ALL) or any(a['code'] == k for a in B.AWAIT)),
 ('updates', 'Admit card / answer key / result page', lambda k: k in B.UPD),
 ('practice', f'Practice questions ({MINQ}+)', lambda k: B.qcount(k) >= MINQ),
 ('own', 'Every question belongs to this exam only', lambda k: all(q.get('x') == k and q['ex'] == [k] for q in B.Q if k in q['ex'])),
]
def google_check():
    """What Google reads on every sitemap page must be right: open to search, own address, and one honest date
    (page data = visible "Last updated" = sitemap). No hidden first-published date, except on daily current affairs."""
    import re
    root, site, bad = os.path.join(HERE, '..'), 'https://www.a2zprep.in', []
    for u, d in re.findall(r'<loc>(.*?)</loc><lastmod>(.*?)</lastmod>', open(os.path.join(root, 'sitemap.xml'), encoding='utf-8').read()):
        p = u[len(site):]; f = os.path.join(root, p.strip('/'), 'index.html')
        if not os.path.exists(f): bad.append((p, 'page missing')); continue
        s = open(f, encoding='utf-8').read()
        if 'datePublished' in s and not p.startswith('/current-affairs/'): bad.append((p, 'hidden published date'))
        if set(re.findall(r'"dateModified": ?"([^"]*)"', s)) != {d}: bad.append((p, 'page data date is not the sitemap date'))
        if any(x != d for x in re.findall(r'Last updated: <time datetime="([^"]*)"', s)): bad.append((p, 'visible date is not the sitemap date'))
        if f'<link rel="canonical" href="{u}"' not in s: bad.append((p, 'wrong canonical address'))
        if re.search(r'<meta name="(robots|googlebot)" content="[^"]*noindex', s): bad.append((p, 'closed to Google'))
    for b in bad[:10]: print('GOOGLE CHECK:', *b)
    return len(bad)
def main():
    bad = google_check()
    print(f'{"exam":10}' + ''.join(f'{c[0]:>10}' for c in CHECKS))
    for k in B.ALLX:
        row = []
        for key, _, f in CHECKS:
            ok = f(k); bad += not ok
            row.append(('ok' if ok else ('—' if key != 'practice' else str(B.qcount(k)))).rjust(10))
        print(f'{k:10}' + ''.join(row))
    print(f'\n{bad} gaps across {len(B.ALLX)} exams')
    return 1 if bad else 0
if __name__ == '__main__':
    sys.exit(main())
