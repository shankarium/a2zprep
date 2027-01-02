"""Official past papers as timed tests. Only papers whose owner allows free reproduction with acknowledgment (Kerala PSC).
Text: tools/official/<id>.txt, typed from the official PDF; the key is the commission's own final answer key, never ours."""
import html, json, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
PAPERS = {
    'kerala-psc-ldc-official-paper-july-2024': {
        'file': 'kldc-2024-094m.txt', 'code': 'KLDC', 'mins': 90, 'neg': 1 / 3, 'total': 100,
        'title': 'Kerala PSC LDC: Official Paper, 27 July 2024 (Malayalam)',
        # Final answer key 094-24 M, booklet A; X = deleted by Kerala PSC
        'key': 'BCDADDBDCDCBDBADACDADBXCBDACDBACCDCDBCABDCDABCAXBDCDCACBDDBDXBBBACDAXABADACXBDABACDCBDCACBADCBBABCAA',
        'sections': [('General knowledge and current affairs', 1, 70), ('Arithmetic and mental ability', 71, 80), ('General English', 81, 90), ('Malayalam', 91, 100)],
        'asof': {24, 31, 32, 70}, 'on': '27 July 2024',
        'src': ('Kerala Public Service Commission: question paper 094/2024-M and final answer key', 'https://www.keralapsc.gov.in/ldc-various-thriruvananthapuram'),
    },
}


def parse(path):
    out = {}
    for b in re.split(r'\n\s*\n', open(path, encoding='utf-8').read().strip()):
        ls = b.split('\n'); n, first = ls[0].split(' ', 1)
        opts = [l[3:].strip() for l in ls if re.match(r'[A-D]\) ', l)]
        body = [first] + [l for l in ls[1:] if not re.match(r'[A-D]\) ', l)]
        assert len(opts) == 4 and int(n) not in out, n
        h, tab = [], []
        for l in body + ['']:
            if l.startswith('T:'):
                tab.append(l[2:].split('|')); continue
            if tab:
                h.append('<table>' + ''.join('<tr>' + ''.join(f'<{"th" if i == 0 else "td"}>{html.escape(c)}</{"th" if i == 0 else "td"}>' for c in r) + '</tr>' for i, r in enumerate(tab)) + '</table>'); tab = []
            if l: h.append(re.sub(r'&lt;(/?sup)&gt;', r'<\1>', html.escape(l, quote=False)) + '<br>')
        q = ''.join(h); q = q[:-4] if q.endswith('<br>') else q
        out[int(n)] = (q, [html.escape(o, quote=False) for o in opts])
    return out


def test_json(pid):
    P = PAPERS[pid]; Q = parse(os.path.join(HERE, 'official', P['file'])); key = P['key']
    assert len(key) == P['total']
    dele = [i + 1 for i, c in enumerate(key) if c == 'X']
    assert sorted(Q) == [n for n in range(1, P['total'] + 1) if n not in dele]
    secs = []
    for name, a, b in P['sections']:
        qs = [{'q': Q[n][0], 'o': Q[n][1], 'a': 'ABCD'.index(key[n - 1]),
               'e': f"Kerala PSC's final answer key gives {key[n-1]} (question {n} in booklet A)." + (f" This was the position on {P['on']}; it may have changed since." if n in P['asof'] else '')}
              for n in range(a, b + 1) if n in Q]
        secs.append({'name': name, 'marks': 1, 'neg': P['neg'], 'mins': None, 'qs': qs})
    return {'id': pid, 'title': P['title'], 'mins': P['mins'], 'sectional': False, 'sections': secs, 'passages': [], 'qual': None,
            'book': '/study-material/kerala-psc/', 'skip': None, 'code': P['code'], 'lang': None, 'plan': f"/tools/study-planner/#exam={P['code']}", 'keep': 1}, dele


if __name__ == '__main__':
    for p in PAPERS:
        d, dele = test_json(p); print(p, [len(s['qs']) for s in d['sections']], 'deleted', dele)
