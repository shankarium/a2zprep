"""Class 5 learning games: hub, one page per book, one page per chapter. Questions live in tools/kids/c5/<subject>-<NN>.json.
Called from build_kids() in tools/build.py, which writes each (path, html) and adds it to the sitemap."""
import glob, html, json, os

SUBJ = [  # key, url slug, board, subject, book, icon, page language of the content
    ('maths', 'ncert-maths', 'NCERT', 'Maths', 'Maths Mela', '🧮', 'en'),
    ('evs', 'ncert-evs', 'NCERT', 'EVS', 'Our Wondrous World', '🌍', 'en'),
    ('english', 'ncert-english', 'NCERT', 'English', 'Santoor', '📖', 'en'),
    ('hindi', 'ncert-hindi', 'NCERT', 'Hindi', 'Veena (वीणा)', '🪷', 'hi'),
    ('kmaths', 'kerala-maths', 'Kerala SCERT', 'Maths', 'Kerala Maths, 2024 edition', '📐', 'en'),
    ('kscience', 'kerala-science', 'Kerala SCERT', 'Basic Science', 'Kerala Basic Science, 2024 edition', '🔬', 'en'),
    ('ksocial', 'kerala-social', 'Kerala SCERT', 'Social Science', 'Kerala Social Science, 2024 edition', '🗺️', 'en'),
    ('kenglish', 'kerala-english', 'Kerala SCERT', 'English', 'Kerala English, 2024 edition', '✏️', 'en'),
]
E = lambda s: html.escape(str(s))
BASE = '/kids/class-5/'

SHELL = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<!--HEAD-->
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Baloo+2:wght@500;700;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/kids/kids.css?v={ver}">
<link rel="stylesheet" href="/kids/k5.css?v={ver}">
</head>
<body data-k5="{mode}">
<header class="band" style="padding-bottom:0"><div class="wrap bar">
 <div><a class="kback" href="{back}">← {backt}</a><h1{hl}>{h1}</h1><p>{sub}</p></div>
 <div class="tools"><button class="pill" id="snd" aria-pressed="true">Sound on</button><span class="pill" aria-label="Stars collected">⭐ <span id="stars">0</span></span></div>
</div></header>
{body}
{extra}<script src="/kids/k5.js?v={ver}"></script>
</body>
</html>
"""


def load(data_dir):
    by = {k[0]: [] for k in SUBJ}
    for f in sorted(glob.glob(os.path.join(data_dir, '*.json'))):
        d = json.load(open(f, encoding='utf-8'))
        by[d['subject']].append(d)
    for v in by.values():
        v.sort(key=lambda d: d['chapter'])
    return by


def ch_url(s, d):
    return f"{BASE}{s[1]}/{d['slug']}/"


def subj_name(s):
    return f"{s[2]} {s[3]}"


def page(ver, mode, title, desc, back, backt, h1, sub, body, extra='', hl=''):
    return SHELL.format(title=E(title), desc=E(desc), ver=ver, mode=mode, back=back, backt=backt, h1=h1, sub=sub, body=body, extra=extra, hl=hl)


def sub_card(s, chs):
    return (f'<a class="k5sub" href="{BASE}{s[1]}/" data-subj="{s[0]}" data-max="{len(chs) * 72}"><span class="ic" aria-hidden="true">{s[5]}</span>'
            f'<b>{E(s[3])}</b><small>{E(s[4])} · {len(chs)} chapters</small><span class="st k5small"></span><span class="k5bar"><i></i></span></a>')


def pages(data_dir, ver):
    by = load(data_dir)
    out = []
    # ---- hub
    ncert = ''.join(sub_card(s, by[s[0]]) for s in SUBJ if s[2] == 'NCERT')
    kerala = ''.join(sub_card(s, by[s[0]]) for s in SUBJ if s[2] != 'NCERT')
    n_ch = sum(len(v) for v in by.values())
    kmap = {f"{d['subject']}/{d['slug']}": [f"{subj_name(s)}: {d['title']}", ch_url(s, d)] for s in SUBJ for d in by[s[0]]}
    body = f"""<section class="band"><div class="wrap">
 <div class="k5c k5hero"><div class="pipbox"></div><div><h2>Pick a book, then a chapter</h2><p>Every chapter has 8 games, each at Easy, Medium and Hard. Win up to 3 stars in every game, and a medal when you get the whole chapter challenge right.</p><div class="k5me" id="me"></div></div></div>
 <h2 class="k5h2">NCERT books <span class="k5tag">CBSE schools</span></h2><div class="k5grid">{ncert}</div>
 <h2 class="k5h2">Kerala SCERT books <span class="k5tag k">English medium</span></h2><div class="k5grid">{kerala}</div>
 <p class="k5small">Kerala chapters follow the revised 2024 Class 5 textbooks. Each Kerala chapter says which NCERT chapter is closest.</p>
 <h2 class="k5h2">Quick number and science games</h2><p class="k5small">The older Class 5 games keep working and change level on their own.</p>
 <div class="k5links"><a href="/kids/class-5-maths/">Class 5 Maths quick games</a><a href="/kids/class-5-science/">Class 5 Science quick games</a><a href="/kids/">All classes</a></div>
 <h2 class="k5h2">My badges</h2><div class="k5bdg" id="badges"></div>
</div></section>
<section class="band" style="padding-top:0" id="progress"><div class="wrap notes">
 <div><h2>For parents: recent rounds</h2><table class="stack"><thead><tr><th>When</th><th>Chapter</th><th>Game</th><th class="r">Score</th></tr></thead><tbody id="recent"></tbody></table><button class="reset" id="reset">Reset all Class 5 progress</button></div>
 <div id="parents"><h2>Needs more practice</h2><ul id="weak"></ul></div>
 <div><h2>How it works</h2><p>Stars: 3 for every answer right, 2 for 80% or more, 1 for half or more. In the pair, memory, sort and order games, fewer wrong tries win more stars.</p><p>Medals: get the whole Chapter challenge right at Easy, Medium and Hard to win bronze, silver and gold.</p><p>No sign-up. Progress stays on this device. Questions are original, written for A2Z Prep from the Class 5 textbooks.</p></div>
</div></section>"""
    extra = '<script>window.K5MAP=' + json.dumps(kmap, ensure_ascii=False).replace('</', '<\\/') + ';</script>\n'
    out.append((BASE, page(ver, 'hub', 'Class 5 Games for Every Subject: NCERT and Kerala SCERT | A2Z Prep Kids',
                           f'Free Class 5 learning games for all {n_ch} chapters of the NCERT and Kerala SCERT books: Maths, EVS, English, Hindi, Basic Science and Social Science. Easy, Medium and Hard levels, stars and medals, no sign-up.',
                           '/kids/', 'A2Z Prep Kids', 'Class 5 games', f'{n_ch} chapters · NCERT and Kerala SCERT · stars, medals and badges', body, extra)))
    # ---- one page per book
    for s in SUBJ:
        chs = by[s[0]]
        hl = ' lang="hi"' if s[6] == 'hi' else ''
        cards = ''
        for d in chs:
            en = f'<small>{E(d["title_en"])}</small>' if s[6] == 'hi' else ''
            cards += (f'<a class="k5ch" href="{ch_url(s, d)}" data-ch="{d["subject"]}/{d["slug"]}"><small>Chapter {d["chapter"]}</small>'
                      f'<b{hl}>{E(d["title"])}</b>{en}<span class="row st"></span><span class="k5bar"><i></i></span></a>')
        others = ''.join(f'<a href="{BASE}{o[1]}/">{E(subj_name(o))}</a>' for o in SUBJ if o[2] == s[2] and o != s)
        board = 'NCERT (CBSE) textbook' if s[2] == 'NCERT' else 'Kerala SCERT textbook, English medium'
        body = f"""<section class="band"><div class="wrap">
 <div class="k5c k5hero"><div class="pipbox"></div><div><h2>{E(s[4])}</h2><p>Class 5 {board}. Pick a chapter, choose Easy, Medium or Hard, and play 8 kinds of games.</p></div></div>
 <h2 class="k5h2">Chapters</h2><div class="k5grid">{cards}</div>
 <div class="k5links"><a href="{BASE}">All Class 5 books</a>{others}</div>
</div></section>"""
        out.append((f'{BASE}{s[1]}/', page(ver, 'subject', f'Class 5 {subj_name(s)} Games: {s[4]}, All {len(chs)} Chapters | A2Z Prep Kids',
                                           f'Free games for every chapter of the Class 5 {s[2]} {s[3]} book {s[4]}: quiz, true or false race, matching, memory, fill the gap, sorting and ordering, at Easy, Medium and Hard.',
                                           BASE, 'All Class 5 books', f'{s[5]} Class 5 {E(subj_name(s))}', f'{E(s[4])} · {len(chs)} chapters', body)))
        # ---- one page per chapter
        for i, d in enumerate(chs):
            prev = f'<a href="{ch_url(s, chs[i - 1])}">← Chapter {chs[i - 1]["chapter"]}</a>' if i else ''
            nxt = f'<a href="{ch_url(s, chs[i + 1])}">Chapter {chs[i + 1]["chapter"]} →</a>' if i + 1 < len(chs) else ''
            note = f'<p class="k5note">Compared with NCERT: {E(d["ncert_note"])}</p>' if d.get('ncert_note') else ''
            learn = ''.join(f'<li>{E(x)}</li>' for x in d['learn'])
            data = {k: d[k] for k in ('subject', 'chapter', 'slug', 'title', 'levels')}
            en = f'<p>{E(d["title_en"])}</p>' if s[6] == 'hi' else ''
            body = f"""<section class="band" id="pick"><div class="wrap" style="display:grid;gap:16px">
 <div class="k5c k5hero"><div class="pipbox"></div><div><p class="k5small">Chapter {d['chapter']} · {E(s[4])}</p><h2{hl}>{E(d['title'])}</h2>{en}<p{hl}>{E(d['about'])}</p><div id="chmed"></div></div></div>
 <details class="k5c k5learn"><summary>💡 Remember from this chapter</summary><ul{hl}>{learn}</ul>{note}</details>
 <div class="k5c"><h2 class="k5h2" style="margin-top:0">1. Pick your level</h2><div class="k5lv" id="lv"><button aria-pressed="true">Easy<small></small></button><button aria-pressed="false">Medium<small></small></button><button aria-pressed="false">Hard<small></small></button></div>
 <h2 class="k5h2">2. Pick a game</h2><div class="k5gs" id="games"></div></div>
 <div class="k5links">{prev}<a href="{BASE}{s[1]}/">All {E(s[3])} chapters</a>{nxt}</div>
</div></section>
<main class="band" id="play" hidden><div class="wrap board" id="board">
 <div class="k5top"><button class="back" id="back">← Games</button><span class="nm" id="gname"></span><span class="k5time" id="time" hidden></span></div>
 <div class="dots" id="dots"></div>
 <div id="stage"></div>
 <div class="k5fb" id="fb" aria-live="polite"></div>
 <div class="k5ex" id="ex" aria-live="polite"></div>
 <div style="text-align:center"><button class="go" id="nextB" hidden>Next →</button></div>
</div></main>
<div class="ov" id="end" hidden><div class="card"><h2 id="endT"></h2><div class="bigstars" id="endS"></div><p id="endP"></p><div id="endK"></div><div class="btns"><button class="go" id="again">Play again</button><button class="go" id="harder" hidden>Try a harder level</button><button class="pill" id="other">Pick another game</button></div></div></div>
<script type="application/json" id="k5d">{json.dumps(data, ensure_ascii=False).replace('</', '<\\/')}</script>"""
            title_en = d['title_en'] if s[6] == 'hi' else d['title']
            out.append((ch_url(s, d), page(ver, 'chapter', f"Class 5 {subj_name(s)} Chapter {d['chapter']}: {title_en} Games and Quiz | A2Z Prep Kids",
                                           f"{d['about'] if s[6] != 'hi' else 'Class 5 Hindi Veena chapter ' + str(d['chapter']) + ': ' + title_en + '.'} Free quiz, matching, memory and sorting games at Easy, Medium and Hard, with stars and medals.",
                                           f'{BASE}{s[1]}/', f'Class 5 {E(subj_name(s))}', f"{s[5]} {E(d['title'])}", f"Chapter {d['chapter']} · {E(s[4])}", body, hl=hl)))
    return out
