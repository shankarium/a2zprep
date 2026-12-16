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
