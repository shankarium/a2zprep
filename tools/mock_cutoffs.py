"""Last cut-offs shown beside a mock test score. The figures are the ones already on /cut-off/ (data.json updates and deep.CUTS):
nothing is typed in again here, only which test matches which cut-off. A test is listed only when the cut-off is for the same paper
and out of the same marks as the test, so the two numbers can be compared."""
import re

NAMES = {'ESM': 'Ex-servicemen', 'OH': 'Locomotor disability (OH)', 'HH': 'Hearing (HH)', 'VH': 'Vision (VH)'}


def _upd(ctx, code, part=None):
    c = ctx['UPD'][code]['cutoff']
    return [(a, (b.split(' · ')[part] if part is not None else b)) for a, b in c['rows']], c['src']


def _deep(ctx, code, row):
    """One row of a year-wise table: [(category, figure)], with the source."""
    _, head, rows, _, src = ctx['DEEP'].CUTS[code]
    r = [x for x in rows if x[0] == row][0]
    return [(h, v) for h, v in zip(head[1:], r[1:]) if v != '–'], src[0]


def _col(ctx, code, col):
    """One column of a category-wise table."""
    _, head, rows, _, src = ctx['DEEP'].CUTS[code]
    i = head.index(col)
    return [(r[0], r[i]) for r in rows if r[i] != '–'], src[0]


def cut_for(ctx, slug, maxm):
    """None, or {t: which cut-off, r: [[category, marks]], s: [source name, link], n: note, u: page on this site}"""
    def hit(rx): return re.match(rx, slug)
    T = None
    if hit(r'ssc-cgl-tier-1-(mock-test|model-paper)-'):
        T = ('CGL', 200, 'SSC CGL 2025 Tier 1, posts other than JSO and SI', _upd(ctx, 'CGL'), 'SSC compares normalised marks.')
    elif hit(r'ssc-chsl-tier-1-(mock-test|model-paper)-'):
        T = ('CHSL', 200, 'SSC CHSL 2025-26 Tier 1, LDC and JSA posts', _upd(ctx, 'CHSL'), 'SSC compares normalised marks.')
    elif hit(r'ssc-gd-constable-(mock-test|model-paper)-'):
        T = ('GD', 160, 'SSC GD 2025 final, all-India vacancies', _upd(ctx, 'GD'), 'Most vacancies are filled state by state and force by force, with their own cut-offs.')
    elif hit(r'upsc-prelims-gs-paper-1-mock-test-'):
        T = ('UPSC', 200, 'UPSC Civil Services Prelims 2025, GS Paper I', _upd(ctx, 'UPSC', 0), 'CSAT needs 33% separately.')
    elif hit(r'ibps-po-prelims-(mock-test|model-paper)-'):
        T = ('IBPSPO', 100, 'IBPS PO Prelims 2025', _upd(ctx, 'IBPSPO', 0), 'You also had to clear a cut-off in each section.')
    elif hit(r'sbi-po-prelims-(mock-test|model-paper)-'):
        T = ('SBIPO', 100, 'SBI PO Prelims 2026', _deep(ctx, 'SBIPO', '2026'), '')
    elif hit(r'sbi-clerk-mains-model-paper-'):
        T = ('SBICL', 200, 'SBI Clerk Mains 2025, General category by state', _col(ctx, 'SBICL', 'Cut-off'), '')
    elif hit(r'neet-ug-(mock-test|model-paper)-'):
        r, s = _deep(ctx, 'NEET', '2026')
        r = [('General and EWS', r[0][1]), ('OBC, SC, ST', r[1][1])]
        T = ('NEET', 720, 'NEET UG 2026, lowest qualifying marks', (r, s), 'These marks only make you eligible for counselling. A government MBBS seat needs a far higher score.')
    elif hit(r'rrb-ntpc-undergraduate-cbt-1-mock-test-'):
        T = ('NTPC', 100, 'RRB NTPC Undergraduate CBT 1 (CEN 07/2025), UR by RRB', _col(ctx, 'NTPC', 'UR'), 'These are normalised marks, and each RRB sets its own cut-off.')
    elif hit(r'bpsc-cce-prelims-mock-test-'):
        T = ('BPSC', 150, 'BPSC 71st CCE Prelims (2025), men', _deep(ctx, 'BPSC', '71st (2025)'), 'Women had separate, lower cut-offs.')
    elif hit(r'mpsc-group-c-prelims-mock-test-'):
        T = ('MPSCC', 100, 'MPSC Group C Prelims 2025, general seats', _col(ctx, 'MPSCC', '2025'), '')
    elif hit(r'upsc-capf-paper-1-mock-test-'):
        T = ('CAPF', 250, 'UPSC CAPF AC 2025, lowest marks allowed in Paper I', ([('General', _deep(ctx, 'CAPF', '2025')[0][0][1])], _deep(ctx, 'CAPF', '2025')[1]), 'Selection is on both papers together.')
    elif hit(r'kerala-psc-si-mains-mock-test-'):
        T = ('KLSI', 100, 'Kerala PSC SI, last mark on the main short list (exam of 30 August 2025)',
             ([(a.replace('510/2024 SI, ', '').replace('512/2024 SI, ', '').capitalize(), m) for a, d, m in ctx['DEEP'].CUTS['KLSI'][2] if '2025' in d], ctx['DEEP'].CUTS['KLSI'][4][0]), '')
    if not T: return None
    code, of, title, (rows, src), note = T
    if abs(maxm - of) > .01: return None
    rows = [[NAMES.get(a, a), float(b)] for a, b in rows]
    assert rows and all(0 < v < of for _, v in rows), slug
    return {'t': title, 'r': rows, 's': list(src)[:2], 'n': note, 'u': f'/cut-off/#{ctx["SLUG"][code]}'}
