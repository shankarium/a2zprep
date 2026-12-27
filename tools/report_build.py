"""Personal strengths and weaknesses report: data files and the /my-report/ page."""
import json, os, re

REPORT = '/my-report/'


def uniq(rows, same, dup=()):
    """One copy of each question (same words, same options in any order). Ids of the other copies go in the last field, so saved answers still count."""
    out = {}
    for r in rows:
        k = (same(r[1]), tuple(sorted(same(o) for o in r[2])), same(r[2][r[3]]) if isinstance(r[3], int) and r[3] < len(r[2]) else str(r[3]))
        if k in out: out[k][7].append(r[0])
        else: out[k] = r + [[]]
    if dup:
        for r in out.values(): r[7] += dup.get(r[0], [])
    return [r if r[7] else r[:7] for r in out.values()]


def build(G):
    TOPIC, TOPIC_OF_Q, Q, ROOT, e = G['TOPIC'], G['TOPIC_OF_Q'], G['Q'], G['ROOT'], G['e']
    G['topic_notes']()
    NOTES, SUBJ_NAME = G['TOPIC_NOTES'], G['SUBJ_NAME']
    slugs = list(TOPIC)
    ti = {s: i for i, s in enumerate(slugs)}
    sj = sorted({t['subj'] for t in TOPIC.values()})
    si = {s: i for i, s in enumerate(sj)}
    tp = [[t['name'], si[t['subj']], t['url'], (NOTES.get(sl) or [[None, '']])[0][1]] for sl, t in TOPIC.items()]
    lv = {'E': 0, 'M': 1, 'H': 2}
    qmap = {}
    for q in Q:
        sl = TOPIC_OF_Q.get(q['id'])
        if sl:
            qmap[q['id'].lower()] = ti[sl]
    # questions outside the shared topic pages: group by their own subject and topic label
    extra, eq = {}, {}
    for q in Q:
        k = q['id'].lower()
        if k in qmap:
            continue
        key = (q['s'], q['t'].strip())
        if key not in extra:
            if q['s'] not in si:
                si[q['s']] = len(sj); sj.append(q['s'])
            extra[key] = len(tp)
            tp.append([key[1][:1].upper() + key[1][1:], si[q['s']], G['prac_url'](q['x']), ''])
            eq[extra[key]] = []
        qmap[k] = extra[key]
        eq[extra[key]].append(q)
    mk = {m['slug']: m['title'] for m in G['MOCKS']}
    # mock-test topic -> practice topic, so weak topics from a mock can be drilled with practice questions.
    # Match only on the same name, the same study page, or when every word of the practice topic is in the mock topic name.
    import glob
    words = lambda s: set(re.findall(r'[a-z0-9]+', s.lower())) - {'and', 'of', 'the', 'a', 'for', 'in', 'with', 'to', 'basics', 'method', 'questions'}
    byname = {t[0].lower(): i for i, t in enumerate(tp)}; bystudy = {}
    for i, t in enumerate(tp):
        if t[3]: bystudy.setdefault(t[3], i)
    tw = [words(t[0]) for t in tp]; mm = {}
    for f in sorted(glob.glob(os.path.join(ROOT, 'assets', 'mocks', '*.json'))):
        try: secs = json.load(open(f, encoding='utf-8')).get('sections', [])
        except Exception: continue
        for sec in secs:
            for q in sec.get('qs', []):
                t = q.get('t')
                if not t or t in mm: continue
                i = byname.get(t.lower())
                if i is None: i = bystudy.get((q.get('r') or '').split('#')[0])
                if i is None:
                    w = words(t); c = [j for j, x in enumerate(tw) if len(x) >= 2 and x <= w]
                    if c: i = max(c, key=lambda j: len(tw[j]))
                if i is not None: mm[t] = i
    out = {'sj': [SUBJ_NAME.get(s, s) for s in sj], 'tp': tp, 'q': qmap, 'mk': mk, 'mm': mm}
    d = os.path.join(ROOT, 'assets')
    import skill_build; skill_build.build(G, qmap, tp, G['same_key'])   # questions by level for the 'Not sure?' check
    open(os.path.join(d, 'report.json'), 'w', encoding='utf-8').write(json.dumps(out, ensure_ascii=False, separators=(',', ':')))
    qd = os.path.join(d, 'qb')
    os.makedirs(qd, exist_ok=True)
    for f in os.listdir(qd):  # question files of topics that no longer exist
        if f[:-5].isdigit() and int(f[:-5]) >= len(tp): os.remove(os.path.join(qd, f))
    dups = {}
    for d_, k_ in G['TOPIC_DUP'].items(): dups.setdefault(k_.lower(), []).append(d_.lower())
    for sl, t in TOPIC.items():
        rows = [[q['id'].lower(), q['q'], [str(o) for o in q['o']], q['a'], q.get('m', ''), lv.get(q['l'], 1), q.get('sc', '')]
                for q in t['qs'] if not q.get('set')]
        open(os.path.join(qd, f'{ti[sl]}.json'), 'w', encoding='utf-8').write(json.dumps(uniq(rows, G['same_key'], dups), ensure_ascii=False, separators=(',', ':')))
    for i, qs in eq.items():
        seen, rows = set(), []
        for q in qs:
            if q.get('set') or q['id'].lower() in seen:
                continue
            seen.add(q['id'].lower())
            rows.append([q['id'].lower(), q['q'], [str(o) for o in q['o']], q['a'], q.get('m', ''), lv.get(q['l'], 1), q.get('sc', '')])
        open(os.path.join(qd, f'{i}.json'), 'w', encoding='utf-8').write(json.dumps(uniq(rows, G['same_key']), ensure_ascii=False, separators=(',', ':')))
    faqs = [
        ('How is my report worked out?', 'From the practice questions you answer on A2Z Prep. Each question belongs to a topic. For every topic we look at your last 10 answers: 80% or more correct is a strength, 50 to 79% needs work, below 50% is a weak topic. A topic needs at least 5 answers before it gets a label, so one unlucky guess does not count against you.'),
        ('What does "Fix my weak topics" do?', 'It builds a short set of 10 questions mostly from your weak topics, starting with easier questions and ones you have not tried or got wrong before. As your recent answers in a topic improve, the questions get harder and the topic moves up to "needs work" and then "strength". A couple of questions from your strong topics come back now and then so you do not forget them.'),
        ('Is my report private?', 'Yes. It is worked out on your own phone or computer from your saved answers. If you sign in with Google, your answers are also saved to your private account so the report follows you to other devices. Nobody else can see it unless you share it.'),
        ('Is this an official rank or score prediction?', 'No. It is a practice report based only on the questions you have answered here. It tells you what to study next; it does not predict your exam rank or marks.'),
    ]
    fq, fld = G['faq_block'](faqs)
    body = f'''<section><div class="wrap stack" style="max-width:1000px"><div><p class="eyebrow">Free · personal · private</p><h1>My Strengths and Weaknesses Report</h1>
<p class="lead">See which topics you are strong in, which need work and what to study next, worked out from your own practice answers. Then fix your weak topics with practice that adapts to you.</p>
<p class="small muted" data-mp-acct>Saved on this device. <a href="/login/">Sign in with Google</a> to keep your report on every phone and computer.</p></div>
<p class="panel small" style="margin:0">📅 Turn this report into action: <a href="/today/">Today's plan</a> brings back your mistakes at the right time. Want to show a parent? Make a private summary link there.</p><div id="rep" class="rep" aria-live="polite"><p class="panel">Loading your report…</p></div>
{fq}</div></section><script src="/assets/report.js?v={G['ASSET_V']}" defer></script>'''
    G['write'](REPORT, G['page'](REPORT, 'My Strengths and Weaknesses Report: Free Personal Practice Analysis | A2Z Prep',
                                 'Free personal report from your practice answers: strong topics, weak topics, accuracy by subject and a targeted practice set that adapts as you improve.',
                                 body, crumbs=[('/', 'Home'), (REPORT, 'My report')], jsonld=[fld]))
