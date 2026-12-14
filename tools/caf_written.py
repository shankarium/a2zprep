"""CA Foundation written-answer practice, Accounting model papers and Paper 3 formula sheet.
Data: tools/caf/*.json (original A2Z Prep practice content; not ICAI questions or past papers)."""
import json, os, re, html

ACC = ['Theoretical Framework', 'Accounting Process', 'Bank Reconciliation Statement', 'Inventories', 'Depreciation and Amortisation', 'Bills of Exchange and Promissory Notes',
       'Preparation of Final Accounts of Sole Proprietors', 'Financial Statements of Not-for-Profit Organisations', 'Accounts from Incomplete Records', 'Partnership and LLP Accounts', 'Company Accounts']
LAW = ['Indian Regulatory Framework', 'The Indian Contract Act, 1872', 'The Sale of Goods Act, 1930', 'The Indian Partnership Act, 1932', 'The Limited Liability Partnership Act, 2008', 'The Companies Act, 2013', 'The Negotiable Instruments Act, 1881']
QA = ['Ratio and Proportion, Indices and Logarithms', 'Equations', 'Linear Inequalities', 'Mathematics of Finance', 'Permutations and Combinations', 'Sequences and Series', 'Sets, Relations and Functions', 'Basics of Calculus',
      'Number Series, Coding and Odd Man Out', 'Direction Tests', 'Seating Arrangements', 'Blood Relations', 'Statistical Description of Data and Sampling', 'Measures of Central Tendency and Dispersion', 'Probability',
      'Theoretical Distributions', 'Correlation and Regression', 'Index Numbers']
ECO = ['Nature and Scope of Business Economics', 'Theory of Demand and Supply', 'Theory of Production and Cost', 'Price Determination in Different Markets', 'Determination of National Income', 'Business Cycles',
       'Public Finance', 'Money Market', 'International Trade', 'Indian Economy']
PAPERS = [('P1', 'paper-1-accounting', 'Paper 1: Accounting', ACC, '/study/ca-foundation-accounting/'),
          ('P2', 'paper-2-business-laws', 'Paper 2: Business Laws', LAW, '/study/ca-foundation-business-laws/'),
          ('P3', 'paper-3-quantitative-aptitude', 'Paper 3: Quantitative Aptitude', QA, '/study/ca-foundation-quantitative-aptitude/'),
          ('P4', 'paper-4-business-economics', 'Paper 4: Business Economics', ECO, '/study/ca-foundation-business-economics/')]
HUB = '/ca-foundation/written-practice/'
MP = '/ca-foundation/accounting-model-papers/'
NOTE = ('<p class="small muted">Original A2Z Prep practice questions with model answers. They are not ICAI questions or past-paper questions. '
        'Model answers show one correct approach; check them with the ICAI study material and your teacher, and follow the instructions for your attempt.</p>')


def slug(s):
    return re.sub(r'[^a-z0-9]+', '-', s.lower()).strip('-')


def build(G):
    page, write, e, ROOT, TOOLS = G['page'], G['write'], html.escape, G['ROOT'], G['TOOLS']
    D = os.path.join(TOOLS, 'caf')
    W = json.load(open(os.path.join(D, 'written.json'), encoding='utf-8'))
    M = json.load(open(os.path.join(D, 'mocks.json'), encoding='utf-8'))
    F = json.load(open(os.path.join(D, 'qa_formulas.json'), encoding='utf-8'))
    crumbs0 = [('/', 'Home'), ('/ca-foundation/', 'CA Foundation')]

    def fmt(t):
        t = e(str(t).strip())
        t = re.sub(r'\s*(Step \d+:)', r'<br><b>\1</b>', t)
        return t.lstrip('<br>') if t.startswith('<br>') else t

    def qcard(n, x):
        mk = f' <span class="muted">({x["marks"]} mark{"s" if x["marks"] != 1 else ""})</span>' if x.get('marks') else ''
        w = f'<p style="margin-top:8px"><b>Working / why:</b> {fmt(x["w"])}</p>' if x.get('w') and x['w'] != x['a'] else ''
        return (f'<div class="panel" style="margin-top:12px"><p><b>Q{n}.</b> {e(x["q"])}{mk}</p>'
                f'<details style="margin-top:8px"><summary>Show model answer</summary><p style="margin-top:8px">{fmt(x["a"])}</p>{w}</details></div>')

    hub_rows, total = [], 0
    for code, psl, pname, chs, notes in PAPERS:
        items = [x for x in W if x['paper'] == code]
        if not items:
            continue
        links = []
        for ci, ct in enumerate(chs):
            qs = [x for x in items if x['ch'] == ci]
            if not qs:
                continue
            total += len(qs)
            path = f'{HUB}{psl}/{slug(ct)}/'
            links.append((ct, path, len(qs)))
        for li, (ct, path, nq) in enumerate(links):
            ci = chs.index(ct)
            qs = [x for x in items if x['ch'] == ci]
            prv = links[li - 1] if li else None
            nxt = links[li + 1] if li + 1 < len(links) else None
            nav = ('<div class="chnav">' + (f'<a href="{prv[1]}">← {e(prv[0])}</a>' if prv else '<span></span>')
                   + (f'<a href="{nxt[1]}">{e(nxt[0])} →</a>' if nxt else f'<a href="{HUB}">All chapters →</a>') + '</div>')
            body = (f'<section><div class="wrap prose" style="max-width:860px"><p class="eyebrow">CA Foundation · {e(pname)} · Written practice</p>'
                    f'<h1>{e(ct)}: written questions with model answers</h1>'
                    f'<p class="lead">{nq} question{"s" if nq != 1 else ""} to answer in writing. Try each one on paper first, then open the model answer and compare your method and presentation.</p>'
                    f'{NOTE}<p class="small">Revise first: <a href="{notes}">{e(pname)} notes</a> · <a href="{HUB}">All written practice</a></p>'
                    + ''.join(qcard(i + 1, x) for i, x in enumerate(qs)) + nav +
                    f'<div data-share="Free CA Foundation {e(ct)} written questions with model answers: https://www.a2zprep.in{path}" data-lead="Share with a friend preparing for CA Foundation."></div></div></section>')
            write(path, page(path, f'CA Foundation {ct}: Written Questions with Model Answers | A2Z Prep',
                             f'{nq} original CA Foundation {pname} practice questions on {ct}, with model answers and workings.', body,
                             crumbs=crumbs0 + [(HUB, 'Written practice'), (path, ct)], nav='/ca-foundation/'))
        hub_rows.append(f'<h2 style="margin-top:24px">{e(pname)}</h2><ul class="clean">' + ''.join(f'<li><a href="{p}">{e(t)}</a> <span class="muted">({n})</span></li>' for t, p, n in links) + '</ul>')
    mp_link = f'<div class="panel" style="margin-top:16px"><h2>Accounting model papers</h2><p>Five full 100-mark Paper 1 practice papers (3 hours each) with model solutions. <a href="{MP}">Open the model papers →</a></p></div>'
    body = (f'<section><div class="wrap prose" style="max-width:860px"><p class="eyebrow">CA Foundation · All four papers</p><h1>CA Foundation written practice with model answers</h1>'
            f'<p class="lead">{total} questions to answer in writing, chapter by chapter, with model answers and step-by-step workings. Papers 1 and 2 are written papers, so writing full answers is the best practice; the Paper 3 and 4 questions here build the working you need for the objective papers.</p>'
            f'{NOTE}{mp_link}' + ''.join(hub_rows) +
            f'<p style="margin-top:16px"><a href="/ca-foundation/paper-3-formula-sheet/">Paper 3 formula revision sheet →</a></p>'
            f'<div data-share="Free CA Foundation written practice with model answers: https://www.a2zprep.in{HUB}" data-lead="Share with a friend preparing for CA Foundation."></div></div></section>')
    write(HUB, page(HUB, 'CA Foundation Written Practice: Chapter-wise Questions with Model Answers | A2Z Prep',
                    f'{total} original chapter-wise CA Foundation questions for Accounting, Business Laws, Quantitative Aptitude and Business Economics, with model answers.', body,
                    crumbs=crumbs0 + [(HUB, 'Written practice')], nav='/ca-foundation/'))

    # model papers
    cards = []
    for k, m in enumerate(M, 1):
        path = f'{MP}paper-{k}/'
        qhtml = ''
        for q in m['questions']:
            qn = re.sub(r'.*-Q', 'Question ', q['question_id'])
            tag = ' (compulsory)' if q.get('compulsory') else ''
            parts = ''
            for p in q['parts']:
                parts += (f'<div style="margin-top:10px"><p><b>{e(p["part"])}</b> {e(p["question"])} <span class="muted">({p["marks"]} marks)</span></p>'
                          f'<details style="margin-top:6px"><summary>Show model solution</summary><p style="margin-top:6px">{fmt(p["solution"])}</p></details></div>')
            qhtml += f'<div class="panel" style="margin-top:14px"><h2>{qn}{tag} <span class="muted" style="font-size:.8em">{q["marks"]} marks</span></h2>{parts}</div>'
        ins = ''.join(f'<li>{e(i)}</li>' for i in m['instructions'] if 'not official ICAI' not in i)
        title = f'CA Foundation Accounting Model Paper {k}'
        prv = f'<a href="{MP}paper-{k-1}/">← Model paper {k-1}</a>' if k > 1 else '<span></span>'
        nxt = f'<a href="{MP}paper-{k+1}/">Model paper {k+1} →</a>' if k < len(M) else f'<a href="{MP}">All model papers →</a>'
        body = (f'<section><div class="wrap prose" style="max-width:860px"><p class="eyebrow">CA Foundation · Paper 1: Accounting · Model paper</p><h1>{title}</h1>'
                f'<p class="lead">100 marks · 3 hours. Write your answers on paper with a timer, then open each model solution to check your method and figures.</p>'
                f'<div class="panel"><h2>Instructions</h2><ul>{ins}</ul></div>{NOTE}{qhtml}'
                f'<p class="small" style="margin-top:12px">{e(m.get("answer_key_note", ""))}</p><div class="chnav">{prv}{nxt}</div>'
                f'<div data-share="I am practising CA Foundation Accounting model paper {k} on A2Z Prep. Free with solutions: https://www.a2zprep.in{path}" data-lead="Share with a friend preparing for CA Foundation."></div></div></section>')
        write(path, page(path, f'{title} with Model Solutions (100 Marks, 3 Hours) | A2Z Prep',
                         f'Original 100-mark CA Foundation Paper 1 Accounting practice paper {k}: Question 1 compulsory, any four of Questions 2 to 6, with model solutions.', body,
                         crumbs=crumbs0 + [(MP, 'Accounting model papers'), (path, f'Model paper {k}')], nav='/ca-foundation/'))
        cov = sorted({p.get('type', '').replace('_', ' ') for q in m['questions'] for p in q['parts'] if p.get('type')})
        cards.append(f'<li><a href="{path}">Model paper {k}</a> <span class="muted">· 6 questions, attempt 5 · 100 marks · 3 hours</span></li>')
    body = (f'<section><div class="wrap prose" style="max-width:860px"><p class="eyebrow">CA Foundation · Paper 1: Accounting</p><h1>CA Foundation Accounting model papers</h1>'
            f'<p class="lead">Five full-length written practice papers for Paper 1, each with model solutions. In each paper Question 1 is compulsory and you attempt any four of Questions 2 to 6, all of 20 marks.</p>'
            f'{NOTE}<ul class="clean" style="margin-top:12px">{"".join(cards)}</ul>'
            f'<p style="margin-top:16px"><a href="{HUB}">Chapter-wise written practice →</a> · <a href="/study/ca-foundation-accounting/">Accounting notes →</a></p>'
            f'<div data-share="Free CA Foundation Accounting model papers with solutions: https://www.a2zprep.in{MP}" data-lead="Share with a friend preparing for CA Foundation."></div></div></section>')
    write(MP, page(MP, 'CA Foundation Accounting Model Papers with Solutions (5 Papers) | A2Z Prep',
                   'Five original 100-mark CA Foundation Paper 1 Accounting practice papers with model solutions.', body,
                   crumbs=crumbs0 + [(MP, 'Accounting model papers')], nav='/ca-foundation/'))

    # formula sheet
    FS = '/ca-foundation/paper-3-formula-sheet/'
    rows = ''.join(f'<tr><td><b>{e(x["topic"])}</b></td><td>{e(x["formula_or_rule"])}</td></tr>' for x in F)
    body = (f'<section><div class="wrap prose" style="max-width:860px"><p class="eyebrow">CA Foundation · Paper 3</p><h1>CA Foundation Paper 3 formula sheet</h1>'
            f'<p class="lead">The formulas and rules you use most in Business Mathematics and Statistics, on one page for last-minute revision.</p>'
            f'<div class="tw"><table><thead><tr><th>Topic</th><th>Formula or rule</th></tr></thead><tbody>{rows}</tbody></table></div>'
            f'<p style="margin-top:12px"><a href="/study/ca-foundation-quantitative-aptitude/">Paper 3 notes →</a> · <a href="{HUB}paper-3-quantitative-aptitude/{slug(QA[0])}/">Paper 3 written practice →</a> · <a href="/mock-tests/ca-foundation-paper-3-mock-test-1/">Paper 3 mock test →</a></p>'
            f'<div data-share="CA Foundation Paper 3 formula sheet: https://www.a2zprep.in{FS}" data-lead="Share with a friend preparing for CA Foundation."></div></div></section>')
    write(FS, page(FS, 'CA Foundation Paper 3 Formula Sheet: Maths and Statistics | A2Z Prep',
                   'All key CA Foundation Paper 3 formulas: ratio, interest, permutations, sequences, sets, calculus, mean, variance, probability, binomial, correlation and index numbers.', body,
                   crumbs=crumbs0 + [(FS, 'Paper 3 formula sheet')], nav='/ca-foundation/'))

    # link panel into existing CA Foundation pages
    panel = (f'<div class="panel" style="margin-top:16px"><h2>Written practice and model papers</h2><ul class="clean">'
             f'<li><a href="{HUB}">Chapter-wise written questions with model answers ({total})</a></li>'
             f'<li><a href="{MP}">Accounting model papers with solutions (5)</a></li>'
             f'<li><a href="{FS}">Paper 3 formula sheet</a></li></ul></div>')
    for rel in ('ca-foundation/index.html', 'study-material/ca-foundation/index.html', 'ca-foundation/practice/index.html'):
        fp = os.path.join(ROOT, rel)
        if os.path.exists(fp):
            s = open(fp, encoding='utf-8').read()
            if 'Written practice and model papers' not in s and '</div></section>' in s:
                i = s.index('</div></section>')
                s = s[:i] + panel + s[i:]
                open(fp, 'w', encoding='utf-8').write(s)
    return [HUB, MP, FS]
