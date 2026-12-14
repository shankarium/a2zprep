"""Class 11 and 12 (Plus One / Plus Two) science: revision notes and exam-style questions.

Data: tools/school/senior/*.json (study material + exam bank per subject).
The 'exam_source' / 'source' labels in the data are not shown: they could not be checked
against real papers, so questions are presented as exam-style practice only.
"""
import json, os, re, html

D = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'senior')

# slug, display name, study file stem, bank file stem, board note
SUBJECTS = [
    ('physics', 'Physics', 'physics_kerala_ncert_study_material', 'physics_exam_bank_kerala_cbse', 'NCERT books, used by CBSE and Kerala DHSE'),
    ('chemistry', 'Chemistry', 'chemistry_kerala_ncert_study_material', 'chemistry_exam_bank_kerala_cbse', 'NCERT books, used by CBSE and Kerala DHSE'),
    ('maths', 'Mathematics', 'mathematics_kerala_ncert_study_material', 'mathematics_exam_bank_kerala_cbse', 'NCERT books, used by CBSE and Kerala DHSE'),
    ('biology', 'Biology', 'biology_kerala_ncert_study_material', 'biology_exam_bank_kerala_cbse', 'NCERT books, used by CBSE and Kerala DHSE'),
    ('computer-science-kerala', 'Computer Science (Kerala SCERT)', 'computer_science_kerala_scert_study_material', 'computer_science_kerala_scert_exam_bank', 'Kerala SCERT Computer Science textbook (Kerala DHSE)'),
    ('computer-science-cbse', 'Computer Science (CBSE, Python)', 'computer_science_ncert_cbse_study_material', 'computer_science_ncert_cbse_exam_bank', 'NCERT Computer Science, CBSE code 083'),
]

GREEK = {'alpha': 'α', 'beta': 'β', 'gamma': 'γ', 'delta': 'δ', 'Delta': 'Δ', 'theta': 'θ', 'lambda': 'λ', 'mu': 'μ', 'pi': 'π',
         'rho': 'ρ', 'sigma': 'σ', 'tau': 'τ', 'phi': 'φ', 'omega': 'ω', 'Omega': 'Ω', 'eps0': 'ε₀', 'epsilon0': 'ε₀', 'mu0': 'μ₀', 'epsilon': 'ε'}


def fmt(s, code=False):
    """Escape, then make ASCII maths readable (x^2 -> x², sqrt -> √, Greek letters, <= ...)."""
    s = html.escape(str(s), quote=False)
    if code:
        return s
    s = re.sub(r'\^\(([^()]{1,25})\)', r'<sup>\1</sup>', s)
    s = re.sub(r'\^(-?[0-9]+|[a-zA-Z])\b', r'<sup>\1</sup>', s)
    s = re.sub(r'\bsqrt\(', '√(', s)
    s = re.sub(r'\b(u)(C|F|m|A|s|T)\b', r'μ\2', s)
    for k in sorted(GREEK, key=len, reverse=True):
        s = re.sub(r'(?<![A-Za-z])' + k + r'(?![A-Za-z])', GREEK[k], s)
    for a, b in (('&lt;=', '≤'), ('&gt;=', '≥'), ('!=', '≠'), ('=&gt;', '⇒'), ('-&gt;', '→'), ('+-', '±'), (' * ', ' × '), ('infinity', '∞'), (' deg ', '° '), ('degrees', '°')):
        s = s.replace(a, b)
    return s


def slug(t):
    return re.sub(r'[^a-z0-9]+', '-', t.lower().replace('&', 'and')).strip('-')


def _chs(d):
    return d.get('chapters') or d.get('units') or []


def load():
    out = {}
    for c in (11, 12):
        subs = []
        for sl, name, st, bk, note in SUBJECTS:
            fs, fb = os.path.join(D, f'class_{c}_{st}.json'), os.path.join(D, f'class_{c}_{bk}.json')
            if not os.path.exists(fs):
                continue
            S = json.load(open(fs, encoding='utf-8')); B = json.load(open(fb, encoding='utf-8')) if os.path.exists(fb) else {}
            bank = {}
            for ch in _chs(B):
                bank[ch.get('chapter_number') or ch.get('unit_number')] = ch.get('exam_questions', [])
            chs = []
            for ch in _chs(S):
                n = ch.get('chapter_number') or ch.get('unit_number'); t = ch.get('chapter_title') or ch.get('unit_title')
                qs = [dict(m=q.get('marks'), ty='', q=q['question'], a=q['answer']) for q in ch.get('sample_questions_and_answers', [])]
                qs += [dict(m=q.get('marks'), ty=q.get('question_type', ''), tp=q.get('topic', ''), q=q['question'], a=q['detailed_answer']) for q in bank.get(n, [])]
                chs.append(dict(n=n, t=t, sl=slug(t), part=ch.get('section') or ch.get('part') or '', concepts=ch.get('concepts', []),
                                formulas=ch.get('formulas') or ch.get('formulas_and_constants') or [], derivations=ch.get('derivations', []), qs=qs))
            assert len({x['sl'] for x in chs}) == len(chs), (c, sl)
            subs.append(dict(sl=sl, name=name, note=note, code=sl.startswith('computer'), chs=chs))
        out[c] = subs
    return out


def chapter_html(ch, code=False):
    h = ''
    toc = []
    if ch['concepts']:
        toc.append(('notes', 'Notes'))
        h += '<h2 class="sh" id="notes"><span class="si" aria-hidden="true">📘</span>Key ideas</h2>'
        for c in ch['concepts']:
            kp = ''.join(f'<li>{fmt(k)}</li>' for k in c.get('key_points', []))
            h += f'<div class="panel sn"><h3>{fmt(c.get("topic", ""))}</h3><p>{fmt(c.get("explanation", ""))}</p>' + (f'<ul>{kp}</ul>' if kp else '') + '</div>'
    if ch['formulas']:
        toc.append(('formulas', 'Formulas'))
        rows = ''.join(f'<tr><td>{fmt(f.get("name", ""))}</td><td class="fx">{fmt(f.get("formula", ""), code)}' + (f' <small class="muted">({fmt(f["si_unit"])})</small>' if f.get('si_unit') else '') + '</td></tr>' for f in ch['formulas'])
        h += f'<h2 class="sh" id="formulas"><span class="si" aria-hidden="true">🧮</span>Formulas to remember</h2><div class="tblwrap"><table class="sntbl">{rows}</table></div>'
    if ch['derivations']:
        toc.append(('derivations', 'Derivations'))
        h += '<h2 class="sh" id="derivations"><span class="si" aria-hidden="true">✍️</span>Derivations</h2>'
        for d in ch['derivations']:
            st = ''.join(f'<li>{fmt(s)}</li>' for s in d.get('steps', []))
            h += f'<div class="panel sn"><h3>{fmt(d.get("title", ""))}</h3><ol>{st}</ol></div>'
    if ch['qs']:
        toc.append(('questions', 'Questions'))
        h += (f'<h2 class="sh" id="questions"><span class="si" aria-hidden="true">📝</span>Exam-style questions ({len(ch["qs"])})</h2>'
              '<p class="muted small">Try each question first, then open the answer. Marks show the length of answer expected.</p><ol class="snq">')
        for q in ch['qs']:
            tag = ' · '.join(x for x in (f'{q["m"]} mark' + ('s' if q['m'] != 1 else '') if q.get('m') else '', q.get('ty', '')) if x)
            ans = fmt(q['a'], code)
            if code and '\n' in q['a']:
                ans = f'<pre>{ans}</pre>'
            h += f'<li><p class="qm">{tag}</p><p>{fmt(q["q"], code and "\n" in q["q"])}</p><details><summary>Show answer</summary><div class="sa">{ans}</div></details></li>'
        h += '</ol>'
    return h, toc
