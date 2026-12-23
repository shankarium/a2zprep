"""Turn a plain chapter lesson (key / h3 steps / h2 Key ideas / fbox / ex / warn) into a card-based, visual layout.
Works on the output of every class (6–10) because they share the same building blocks."""
import re
from bs4 import BeautifulSoup, NavigableString

ICON = {'learn': '🧭', 'remember': '⭐', 'rule': '📐', 'example': '✍️', 'mistakes': '⚠️', 'more': '📌'}


def _top(soup):
    return [c for c in soup.contents if not (isinstance(c, NavigableString) and not c.strip())]


def _s(x):
    return str(x)


def _label_p(p):
    """<p><b>Label:</b> text</p> → small coloured tag + text"""
    s = _s(p)
    m = re.match(r'<p><b>([^<]{2,40}?)[:.]?</b>[:.]?\s*(.*)</p>$', s, re.S)
    if m and len(m.group(2)) > 0:
        return f'<p><span class="tag">{m.group(1).rstrip(":.")}</span> {m.group(2)}</p>'
    return s


def _cards(els):
    """group a run of elements into step cards: each figure starts a card; text before the first figure is its own card"""
    cards, cur = [], []
    for el in els:
        name = getattr(el, 'name', None)
        if name == 'figure' and cur:
            cards.append(cur); cur = []
        cur.append(el)
    if cur: cards.append(cur)
    out = []
    for i, c in enumerate(cards, 1):
        inner = ''.join(_label_p(x) if getattr(x, 'name', None) == 'p' else
                        (f'<div class="tw">{_s(x)}</div>' if getattr(x, 'name', None) == 'table' else _s(x)) for x in c)
        hasfig = any(getattr(x, 'name', None) == 'figure' for x in c)
        out.append(f'<div class="step{" hasfig" if hasfig else ""}"><span class="sn" aria-hidden="true">{i}</span><div class="sb">{inner}</div></div>')
    return '<div class="steps">' + ''.join(out) + '</div>'


def _head(kind, title, id_):
    return f'<h2 class="sh" id="{id_}"><span class="si" aria-hidden="true">{ICON[kind]}</span>{title}</h2>'


def beautify(html):
    soup = BeautifulSoup(html, 'html.parser')
    els = _top(soup)
    out, toc, i = [], [], 0
    nmore = 0
    while i < len(els):
        el = els[i]; name = getattr(el, 'name', None); cls = (el.get('class') or [''])[0] if name else ''
        if name == 'div' and cls == 'key':
            b = el.find('b')
            if b: b.decompose()
            out.append(f'<div class="bigidea"><span class="bi-ic" aria-hidden="true">💡</span><div><p class="bi-k">The big idea</p><p class="bi-t">{el.decode_contents().strip()}</p></div></div>')
            i += 1; continue
        if name in ('h2', 'h3'):
            title = el.get_text().strip()
            j = i + 1; run = []
            while j < len(els) and not (getattr(els[j], 'name', None) in ('h2', 'h3') or (getattr(els[j], 'name', None) == 'div' and (els[j].get('class') or [''])[0] in ('key', 'fbox', 'ex', 'warn'))):
                run.append(els[j]); j += 1
            if title.lower().startswith('key ideas'):
                lis = [li for u in run if getattr(u, 'name', None) == 'ul' for li in u.find_all('li', recursive=False)]
                rest = [u for u in run if getattr(u, 'name', None) != 'ul']
                out.append(_head('remember', 'Remember these', 'remember'))
                out.append('<div class="mem">' + ''.join(f'<div class="mc"><span class="mi" aria-hidden="true">{k}</span><p>{li.decode_contents()}</p></div>' for k, li in enumerate(lis, 1)) + '</div>')
                if rest: out.append(_cards(rest))
                toc.append(('remember', 'Remember'))
            elif title.lower().startswith('understand'):
                out.append(_head('learn', 'Learn it step by step', 'learn'))
                out.append(_cards(run)); toc.append(('learn', 'Learn'))
            else:
                nmore += 1; id_ = f'more{nmore}'
                out.append(_head('more', title, id_))
                if all(getattr(u, 'name', None) == 'ul' for u in run) and run:
                    lis = [li for u in run for li in u.find_all('li', recursive=False)]
                    out.append('<div class="mem">' + ''.join(f'<div class="mc"><span class="mi" aria-hidden="true">•</span><p>{li.decode_contents()}</p></div>' for li in lis) + '</div>')
                else:
                    out.append(_cards(run))
            i = j; continue
        if name == 'div' and cls == 'fbox':
            out.append(f'<div class="rule"><p class="rk">{ICON["rule"]} Rules to remember</p><div class="rb">{el.decode_contents()}</div></div>')
            i += 1; continue
        if name == 'div' and cls == 'ex':
            p = el.find('p'); ol = el.find('ol')
            b = p.find('b') if p else None
            if b: b.decompose()
            q = p.decode_contents().strip() if p else ''
            steps = ol.find_all('li', recursive=False) if ol else []
            st = ''.join(f'<li{" class=ans" if k == len(steps) - 1 and len(steps) > 1 else ""}><span class="xn" aria-hidden="true">{"✓" if k == len(steps) - 1 and len(steps) > 1 else k + 1}</span><div>{s.decode_contents()}</div></li>' for k, s in enumerate(steps))
            out.append(_head('example', 'Worked example', 'example').replace('id="example"', '', 1) if any(x[0] == 'example' for x in toc) else _head('example', 'Worked example', 'example'))
            out.append(f'<div class="wex"><div class="wq"><span class="wl">Question</span>{q}</div><ol class="ws">{st}</ol></div>')
            if not any(x[0] == 'example' for x in toc): toc.append(('example', 'Example'))
            i += 1; continue
        if name == 'div' and cls == 'warn':
            lis = el.find_all('li')
            out.append(_head('mistakes', 'Watch out', 'mistakes'))
            out.append('<div class="wo">' + ''.join(f'<div class="woc"><span class="wx" aria-hidden="true">✗</span><p>{li.decode_contents()}</p></div>' for li in lis) + '</div>')
            toc.append(('mistakes', 'Mistakes'))
            i += 1; continue
        # stray element: put it in a card
        out.append(_cards([el])); i += 1
    # keep toc order as on page
    order = ['learn', 'remember', 'example', 'mistakes']
    toc = sorted(dict(toc).items(), key=lambda kv: order.index(kv[0]))
    return ''.join(out), toc


def stats(html):
    text = re.sub(r'<svg.*?</svg>|<[^>]+>', ' ', html, flags=re.S)
    words = len(text.split())
    return max(3, round(words / 130)), html.count('<figure')
