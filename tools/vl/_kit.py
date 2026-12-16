"""Shared visual helpers for lesson files."""
def bar(label, w, k, cls=''):
    return f'<div class="vbar {cls}" data-k="{k}"><span>{label}</span><b style="--w:{w}%"></b></div>'
def big(html, k, cls=''):
    return f'<p class="vbig {cls}" data-k="{k}">{html}</p>'
def flow(items, k):
    out = ''.join(f'<span>{x}</span>' if n % 2 == 0 else f'<em>{x}</em>' for n, x in enumerate(items))
    return f'<div class="vflow" data-k="{k}">{out}</div>'
def summ(lines):
    return '<ul class="vsum">' + ''.join(f'<li data-k="{n+1}">{l}</li>' for n, l in enumerate(lines)) + '</ul>'
def q(text, opts, a, why):
    return dict(t='Check yourself', q=text, o=opts, a=a, why=why)
def sc(t, *pairs):
    """Concept scene: pairs of (spoken sentence, visual). A visual is plain text/HTML for a big line, '' for none, or HTML containing {k}."""
    say, show = [], ''
    for k, (s, v) in enumerate(pairs):
        say.append(s)
        if not v: continue
        show += v.replace('{k}', str(k)) if '{k}' in v else big(v, k)
    return dict(t=t, say=say, show=show)
def table(rows, k):
    return f'<table class="vtab" data-k="{k}">' + ''.join('<tr>' + ''.join(f'<td>{c}</td>' for c in r) + '</tr>' for r in rows) + '</table>'
def summary(*lines):
    return sc('Summary', ('To sum up.', ''), *[(l[0], l[1]) for l in lines])
def facts(t, intro, rows):
    """Fact scene: intro sentence, then one spoken sentence per fact row (spoken, shown)."""
    return sc(t, (intro, ''), *rows)
GA = 'General Awareness'
