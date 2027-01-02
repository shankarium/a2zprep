"""TNPSC Group 4 and Kerala PSC pages written for what students search (January 2027).
Google's first page for these exams shows the newest news, free mock tests and past papers, so these pages lead with them.
A title with 'until' falls back to the usual one after that date. No page is added here."""
import html
e = html.escape

GUIDE = {
    'TNG4': dict(until='2027-01-10', title='TNPSC Group 4 2027: Hall Ticket, Exam Pattern, Free Mock Tests',
                 h1='TNPSC Group 4 2027: Hall Ticket, Exam Pattern, Syllabus and Free Mock Tests',
                 desc='TNPSC Group 4 exam on 10 January 2027: hall ticket out, reporting time, minimum marks, syllabus and 5 free timed mock tests, 3 of them full 200-question papers.'),
    'KLDC': dict(until='2027-02-03', title='Kerala PSC LDC 2027: Notification, Last Date, Syllabus, Mock Test',
                 h1='Kerala PSC LDC 2027: Notification, Last Date, Syllabus and Free Mock Tests',
                 desc='Kerala PSC LD Clerk 2027: notification 398/2026 (as reported), last date 3 February 2027, age limit 18 to 40, pay, 100-mark pattern, syllabus and free mock tests.'),
    'KLDEG': dict(title='Kerala PSC Degree Level 2027: Syllabus, Exam Pattern, Mock Tests',
                  h1='Kerala PSC Degree Level 2027: Exam Dates, Syllabus, Pattern and Free Mock Tests'),
    'KLSI': dict(until='2027-01-23', title='Kerala PSC SI Main Exam 2027: Date, Pattern, Free Mock Tests',
                 h1='Kerala PSC SI Main Exam, 23 January 2027: Pattern, Syllabus and Free Mock Tests'),
}
STATUS = {
    'TNG4': dict(until='2027-01-10', title='TNPSC Group 4 Hall Ticket 2027 Out: Download, Exam Time', h1='TNPSC Group 4 Hall Ticket 2027: Download Steps, Reporting Time and Answer Key'),
}
MOCK_TITLE = {
    'tnpsc-group-4-mock-test-1': 'TNPSC Group 4 Mock Test 2027: Free Full Test, 200 Questions',
    'kerala-psc-ldc-mock-test-1': 'Kerala PSC LDC Mock Test 2027: Free Full Test, 100 Questions',
}
STATE = {
    'Kerala': dict(title='Kerala PSC Exams 2027: Free Mock Tests, Dates and Syllabus', h1='Kerala PSC and State Exams 2027: Free Mock Tests, Dates and Notes'),
    'Tamil Nadu': dict(title='TNPSC and Tamil Nadu Exams 2027: Free Mock Tests and Dates', h1='TNPSC and Tamil Nadu Exams 2027: Free Mock Tests, Dates and Notes'),
}
# State questions shown first among a guide's sample questions: (word in the topic, how many)
SAMPLE_STATE = {'TNG4': ('Tamil Nadu', 5), 'KLDC': ('Kerala', 5), 'KLDEG': ('Kerala', 5), 'KLSI': ('Kerala', 4)}


def live(d, today):
    return d if d and d.get('until', '9999') >= today else None


def tests_of(k, B):
    return [m for m in B['MOCKS'] if m['code'] == k and not m.get('lang') and all(B['os'].path.exists(B['os'].path.join(B['TOOLS'], 'mocks', x[1] + '.txt')) for x in m['sections'])]


def nq(m, B):
    return sum(len(B['_parse_pool'](x[1])[0]) for x in m['sections'])


def rows(L, B, skip=None):
    L = sorted((m for m in L if m['slug'] != skip), key=lambda m: (bool(m.get('model')), -nq(m, B), m['title']))
    return ''.join(f'<tr><td><a href="/mock-tests/{m["slug"]}/">{e(m["title"])}</a></td><td class="r">{nq(m, B)}</td><td class="r">{m["mins"]}</td></tr>' for m in L)


def table(r):
    return f'<div class="tscroll" style="margin-top:8px"><table><thead><tr><th>Test</th><th class="r">Questions</th><th class="r">Minutes</th></tr></thead><tbody>{r}</tbody></table></div>'


def siblings(k, slug, B):
    """On a mock test page: the exam's other free tests."""
    if k not in GUIDE: return ''
    r = rows(tests_of(k, B), B, skip=slug)
    return f'<div class="panel"><h2>More free {e(B["SHORT"][k])} tests</h2>{table(r)}</div>' if r else ''


def state_tests(ks, B):
    """On a state page: every free test of each exam, by exam."""
    out = ''
    for k in sorted(ks, key=lambda k: k not in GUIDE):   # the exams of this module first, in full; the others show their full tests
        L = tests_of(k, B)
        if k not in GUIDE: L = [m for m in L if 'Full Mock' in m['title']] or L[:2]
        r = rows(L, B)
        if r: out += (f'<h3 style="margin:14px 0 4px">{e(B["SHORT"][k])}</h3>{table(r)}'
                      + (f'<p class="small" style="margin-top:4px"><a href="/mock-tests/#{k.lower()}">All {len(tests_of(k, B))} {e(B["SHORT"][k])} tests</a></p>' if len(tests_of(k, B)) > len(L) else ''))
    return out


def last_days(k, B):
    """TNPSC Group 4, until the exam: what to do in the days that are left."""
    if k != 'TNG4' or not live(GUIDE['TNG4'], B['TODAY_ISO']): return ''
    a = lambda s, t: f'<a href="{s}">{t}</a>'
    P = '/study/tnpsc-group-4-past-papers-2027/'
    return ('<div class="panel" id="lastdays"><h2>TNPSC Group 4 on 10 January: the days that are left</h2><ol class="clean" style="margin-top:8px">'
            f'<li><b>Take one full test in the morning.</b> Start at 9:30 AM, the real exam time: {a("/mock-tests/tnpsc-group-4-mock-test-1/", "Full Mock Test 1")}, {a("/mock-tests/tnpsc-group-4-mock-test-2/", "2")} and {a("/mock-tests/tnpsc-group-4-mock-test-3/", "3")}.</li>'
            f'<li><b>Short of time?</b> Take one part: {a("/mock-tests/tnpsc-group-4-tamil-practice-test-1/", "Part A Tamil, 100 questions")} or {a("/mock-tests/tnpsc-group-4-part-b-mock-test-2/", "Part B, general studies and aptitude")}.</li>'
            f'<li><b>Redo your wrong answers in the evening,</b> then revise the topics that repeat: {a(P + "tnpsc-group-4-thirukkural-across-the-paper/", "Thirukkural")}, {a(P + "tnpsc-group-4-polity-articles-amendments-and-bodies-that-repeat/", "polity")} and {a(P + "tnpsc-group-4-tamil-nadu-history-and-reform-movements-in-depth/", "Tamil Nadu history")}.</li>'
            f'<li><b>Solve one official past paper:</b> {a("/previous-year-papers/tnpsc-group-4/", "TNPSC Group 4 previous year papers")}.</li>'
            f'<li><b>Print the hall ticket now</b> and check the centre: {a("/tnpsc-group-4/admit-card-answer-key-result/#admit-card", "steps and exam-day timings")}.</li></ol>'
            f'<p class="small" style="margin-top:8px">{a(P + "tnpsc-group-4-final-two-week-revision-plan/", "Full day-by-day revision plan")}</p></div>')


def admit_panel(k, u, B):
    """Hall ticket steps, timings and what to carry, from tools/data.json updates[k]['admit']."""
    d = u.get('admit')
    if not d: return ''
    li = ''.join(f'<li>{e(x)}</li>' for x in d['steps'])
    tr = ''.join(f'<tr><th scope="row">{e(a)}</th><td>{e(b)}</td></tr>' for a, b in d['times'])
    ca = ''.join(f'<li>{e(x)}</li>' for x in d['carry'])
    return (f'<div class="panel" id="admit-card"><h2>{e(d["title"])}</h2><ol class="clean" style="margin-top:8px">{li}</ol>'
            f'<h3 style="margin:14px 0 4px">Exam-day timings</h3><div class="tscroll"><table class="kvt"><tbody>{tr}</tbody></table></div>'
            f'<h3 style="margin:14px 0 4px">What to carry</h3><ul class="clean">{ca}</ul><p class="small muted" style="margin-top:8px">{e(d["note"])}</p></div>')
