#!/usr/bin/env python3
"""Instagram post images for A2Z Prep (1080x1350) + profile picture. Output: social/<name>.jpg"""
import os, sys, json
from playwright.sync_api import sync_playwright
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT = os.path.join(ROOT, 'social'); os.makedirs(OUT, exist_ok=True)
FONT = '<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600;800&family=Space+Grotesk:wght@600;700&display=swap" rel="stylesheet">'
CSS = '''*{box-sizing:border-box;margin:0}body{width:1080px;height:1350px;background:#05152f;color:#fff;font-family:Inter,sans-serif;
padding:84px 80px;display:flex;flex-direction:column;position:relative;overflow:hidden}
.brand{font:700 40px 'Space Grotesk','DM Sans',sans-serif;letter-spacing:2px}.brand b{color:#ff7a30}
.tag{display:inline-block;background:#ff7a30;color:#141b34;font:800 26px Inter;letter-spacing:2px;padding:10px 22px;border-radius:8px;margin-top:70px;align-self:flex-start}
h1{font:700 88px/1.04 'Space Grotesk','DM Sans',sans-serif;margin-top:30px}h1 em{font-style:normal;color:#ff7a30}
.sub{font-size:34px;line-height:1.4;color:#c9d0f2;margin-top:28px}
.card{background:#fff;color:#141b34;border-radius:22px;padding:34px 40px;margin-top:44px}
.row{display:flex;justify-content:space-between;gap:24px;padding:12px 0;border-bottom:2px solid #e1e4ef;font-size:31px}.row:last-child{border:0}
.row b{font-weight:800;color:#0a2a5c;white-space:nowrap}.row span{text-align:right;color:#545c79}
.foot{margin-top:auto;display:flex;justify-content:space-between;align-items:center;font-size:30px;color:#c9d0f2}
.foot b{color:#fff;font-size:36px}.pill{border:2px solid #ff7a30;color:#ff7a30;padding:12px 24px;border-radius:40px;font-weight:600}
.ring{position:absolute;right:-180px;top:-180px;width:520px;height:520px;border:60px solid rgba(62,198,224,.10);border-radius:50%}
ul{list-style:none;padding:0}li{font-size:34px;padding:12px 0 12px 46px;position:relative;line-height:1.35}li:before{content:"✓";position:absolute;left:0;color:#ff7a30;font-weight:800}
.big{font:700 150px/1 'Space Grotesk','DM Sans',sans-serif;color:#ff7a30}
'''
import base64
LOGO_URI = 'data:image/jpeg;base64,' + base64.b64encode(open(os.path.join(ROOT, 'assets', 'logo-h120.jpg'), 'rb').read()).decode()
def page(inner): return f'<!doctype html><html><head><meta charset="utf-8">{FONT}<style>{CSS}</style></head><body><div class="ring"></div><img src="{LOGO_URI}" style="height:96px;width:auto;align-self:flex-start;margin-left:-14px">{inner}</body></html>'
FOOT = '<div class="foot"><div><b>www.a2zprep.in</b><br>Every exam. Every topic. Free.</div><div class="pill">Link in bio</div></div>'
def rows(rs): return '<div class="card">' + ''.join(f'<div class="row"><b>{a}</b><span>{b}</span></div>' for a, b in rs) + '</div>'

POSTS = {
 '01-welcome': page('<div class="tag">NEW · 100% FREE</div><h1>Govt exam prep,<br><em>all in one place.</em></h1>'
   '<div class="sub">27 exams. SSC, Railway, Bank, UPSC, CTET, Defence and State PSC.</div>'
   '<div class="card"><ul style="color:#141b34"><li>Eligibility, salary and posts for every exam</li><li>Full syllabus and exam pattern</li><li>Practice questions with explanations</li><li>Free study books (PDF)</li><li>Admit card, answer key and result updates</li></ul></div>' + FOOT),
 '02-december-exams': page('<div class="tag">EXAM CALENDAR</div><h1>Exams in <em>December 2026</em></h1>' + rows([
   ('SSC CHSL Tier 1', 'till 31 Dec'), ('IBPS RRB Clerk prelims', '6, 12, 13 Dec'), ('CTET Paper I & II', '12–13 Dec'),
   ('IBPS RRB PO mains', '20 Dec'), ('NDA / CDS (I) 2027', 'apply by 22 Dec'), ('RRB NTPC Graduate CBT 1', '23–31 Dec*'), ('IBPS Clerk mains', '27 Dec')])
   + '<div class="sub" style="font-size:26px">*Tentative. Always confirm on the official website.</div>' + FOOT),
 '03-ntpc-book': page('<div class="tag">FREE PDF</div><h1>RRB NTPC<br><em>Study Book</em></h1><div class="big" style="margin-top:40px">88 pages</div>'
   '<div class="sub">Complete theory for every point of the official CBT 1 syllabus: Maths, Reasoning and General Awareness. Aligned with recent papers.</div>'
   '<div class="sub" style="color:#fff;font-weight:600">Graduate CBT 1 expected from 23 Dec. Start revising now.</div>' + FOOT),
 '04-chsl-book': page('<div class="tag">FREE PDF</div><h1>SSC CHSL<br><em>Study Book</em></h1><div class="big" style="margin-top:40px">121 pages</div>'
   '<div class="sub">English, Quant, Reasoning, General Awareness and the Tier 2 Computer module. Every syllabus point mapped to its page.</div>' + FOOT),
 '05-articles': page('<div class="tag">POLITY · MUST KNOW</div><h1>Articles asked <em>again and again</em></h1>' + rows([
   ('Article 14', 'Equality before law'), ('Article 17', 'Abolition of untouchability'), ('Article 21', 'Life and personal liberty'),
   ('Article 32', 'Constitutional remedies'), ('Article 110', 'Money Bill'), ('Article 324', 'Election Commission'),
   ('Article 352', 'National emergency'), ('Article 356', "President's Rule"), ('Article 368', 'Amendment')]) + FOOT),
 '06-eligibility': page('<div class="tag">FREE TOOL</div><h1>Which govt exams<br>can <em>you</em> write?</h1>'
   '<div class="sub">Enter your age and qualification. See every exam you are eligible for, with age relaxation for your category.</div>'
   '<div class="card"><ul style="color:#141b34"><li>10th pass: SSC MTS, GD, Railway Group D, Agniveer</li><li>12th pass: SSC CHSL, NTPC (UG), NDA</li><li>Graduate: SSC CGL, Bank PO, UPSC, CDS</li></ul></div>' + FOOT),
 '07-nda-cds': page('<div class="tag">LAST DATE 22 DEC</div><h1>NDA &amp; CDS (I) 2027<br><em>applications open</em></h1>' + rows([
   ('Exam date', '11 April 2027'), ('Apply on', 'upsconline.gov.in'), ('NDA', '12th pass / appearing'), ('CDS', 'Graduates')])
   + '<div class="sub">Eligibility, syllabus and exam pattern for both on our website.</div>' + FOOT),
 '08-january-mocks': page('<style>.row{padding:8px 0;font-size:30px}.card{margin-top:32px;padding:26px 36px}li{padding:7px 0 7px 46px;font-size:31px}h1{margin-top:24px}.tag{margin-top:46px}</style><div class="tag">JANUARY 2027 EXAMS</div><h1>Free notes +<br><em>full mock tests</em></h1>' + rows([
   ('XAT', '3 Jan'), ('RRB NTPC (12th level)', 'from early Jan*'), ('TNPSC Group 4', '10 Jan'), ('Rajasthan CET (Graduate)', '16–18 Jan'),
   ('BPSC CCE prelims', '17 Jan'), ('JEE Main session 1', '20–28 Jan'), ('Kerala PSC SI mains', '23 Jan'), ('MPSC Group C prelims', '24 Jan'),
   ('IBPS RRB Office Asst mains', '30 Jan')])
   + '<div class="sub" style="font-size:28px">Each mock follows the real pattern, timing and negative marking. *Tentative: confirm on the official site.</div>' + FOOT),
 '09-kerala-psc': page('<style>.row{padding:8px 0;font-size:30px}.card{margin-top:32px;padding:26px 36px}li{padding:7px 0 7px 46px;font-size:31px}h1{margin-top:24px}.tag{margin-top:46px}</style><div class="tag">KERALA PSC · FREE</div><h1>Kerala PSC notes +<br><em>3 full mock tests</em></h1>' + rows([
   ('Assistant mains (companies, boards)', '19 Dec'), ('SI &amp; Armed Police SI mains', '23 Jan'), ('LD Clerk', 'mock ready')])
   + '<div class="card" style="margin-top:28px"><ul style="color:#141b34"><li>Kerala history, renaissance and geography</li><li>Governance, welfare schemes and important Acts</li><li>SI special topics: BNS, BNSS, BSA, IT Act, psychology</li><li>Malayalam grammar, idioms and proverbs</li></ul></div>' + FOOT),
 '10-ntpc-ug': page('<style>.row{padding:8px 0;font-size:30px}.card{margin-top:32px;padding:26px 36px}li{padding:7px 0 7px 46px;font-size:31px}h1{margin-top:24px}.tag{margin-top:46px}</style><div class="tag">RRB NTPC 12TH LEVEL · FREE</div><h1>CBT 1 in early Jan.<br><em>Notes + full mock</em></h1>' + rows([
   ('Exam', 'first week of Jan 2027*'), ('Posts', '1,688 (CEN 07/2026)'), ('Questions', '100 in 90 minutes'),
   ('Sections', 'GA 40 · Maths 30 · Reasoning 30'), ('Negative marking', '⅓ mark per wrong answer')])
   + '<div class="card" style="margin-top:28px"><ul style="color:#141b34"><li>161 short topics, read online</li><li>Full mock in the real pattern and timing</li><li>Explanation for every answer</li></ul></div>'
   + '<div class="sub" style="font-size:26px">*Tentative. Always confirm on the official RRB website.</div>' + FOOT),
 '11-tnpsc-group-4': page('<style>.row{padding:8px 0;font-size:30px}.card{margin-top:32px;padding:26px 36px}li{padding:7px 0 7px 46px;font-size:31px}h1{margin-top:24px}.tag{margin-top:46px}</style><div class="tag">TNPSC GROUP 4 · 10 JAN</div><h1>Free notes +<br><em>full mock test</em></h1>' + rows([
   ('Exam date', '10 Jan 2027'), ('Posts', '6,574'), ('Paper', '200 Qs · 300 marks · 3 hours'),
   ('Part A Tamil', '100 Qs · need 40% (60/150)'), ('Negative marking', 'none')])
   + '<div class="card" style="margin-top:28px"><ul style="color:#141b34"><li>154 topics: Tamil, TN history and culture</li><li>TN economy, schemes and administration</li><li>Indian history, polity, geography, aptitude</li></ul></div>' + FOOT),
 '12-bpsc-cce': page('<style>.row{padding:8px 0;font-size:30px}.card{margin-top:32px;padding:26px 36px}li{padding:7px 0 7px 46px;font-size:31px}h1{margin-top:24px}.tag{margin-top:46px}</style><div class="tag">BPSC 72ND CCE · 17 JAN</div><h1>Free notes +<br><em>full mock test</em></h1>' + rows([
   ('Prelims date', '17 Jan 2027'), ('Posts', 'about 1,190'), ('Paper', '150 Qs · 150 marks · 2 hours'),
   ('Negative marking', '⅓ mark per wrong answer'), ('Prelims', 'qualifying for mains')])
   + '<div class="card" style="margin-top:28px"><ul style="color:#141b34"><li>135 topics, Bihar special first, read online</li><li>Full mock + sectional drills, with explanations</li><li>Past-paper trends for BPSC prelims</li></ul></div>'
   + '<div class="sub" style="font-size:26px">Always confirm on the official BPSC website.</div>' + FOOT),
 '13-rajasthan-cet': page('<style>.row{padding:8px 0;font-size:30px}.card{margin-top:32px;padding:26px 36px}li{padding:7px 0 7px 46px;font-size:31px}h1{margin-top:24px}.tag{margin-top:46px}</style><div class="tag">RAJASTHAN CET (GRADUATE) · 16–18 JAN</div><h1>Free notes +<br><em>2 full mock tests</em></h1>' + rows([
   ('Exam dates', '16–18 Jan 2027'), ('Paper', '150 Qs · 300 marks · 3 hours'), ('Negative marking', '⅓ of the marks per wrong answer'),
   ('Qualifying marks', '40% (35% for SC and ST)'), ('Score valid for', '3 years of RSSB recruitments')])
   + '<div class="card" style="margin-top:28px"><ul style="color:#141b34"><li>210 topics, Rajasthan GK first, read online</li><li>2 full mocks in the real pattern + Rajasthan GK sets</li><li>Hindi, English, reasoning, maths and computer</li></ul></div>'
   + '<div class="sub" style="font-size:26px">Always confirm on the official RSSB website.</div>' + FOOT),
 '14-mpsc-group-c': page('<style>.row{padding:8px 0;font-size:30px}.card{margin-top:32px;padding:26px 36px}li{padding:7px 0 7px 46px;font-size:31px}h1{margin-top:24px}.tag{margin-top:46px}</style><div class="tag">MPSC GROUP C PRELIMS · 24 JAN</div><h1>Free notes +<br><em>full mock test</em></h1>' + rows([
   ('Prelims date', '24 Jan 2027'), ('Posts', '16,717 across 27 cadres'), ('Paper', '100 Qs · 100 marks · 1 hour'),
   ('Negative marking', '¼ mark per wrong answer'), ('Posts include', 'clerk-typist, tax assistant, talathi')])
   + '<div class="card" style="margin-top:28px"><ul style="color:#141b34"><li>174 topics, read online</li><li>Full prelims mock in the real timing</li><li>3 model papers, a solution for every question</li></ul></div>'
   + '<div class="sub" style="font-size:26px">Always confirm on the official MPSC website.</div>' + FOOT),
 '15-upsc-cse-2027': page('<style>.row{padding:8px 0;font-size:30px}.card{margin-top:32px;padding:26px 36px}li{padding:7px 0 7px 46px;font-size:31px}h1{margin-top:24px}.tag{margin-top:46px}</style><div class="tag">UPSC CIVIL SERVICES 2027</div><h1>Forms open 13 Jan.<br><em>Free notes + mocks</em></h1>' + rows([
   ('Apply', '13 Jan – 2 Feb 2027'), ('Apply on', 'upsconline.gov.in'), ('Prelims', '23 May 2027'),
   ('Eligibility', 'graduate, any subject'), ('Age (General)', '21–32 years')])
   + '<div class="card" style="margin-top:28px"><ul style="color:#141b34"><li>152 prelims topics, GS + CSAT, read online</li><li>2 GS Paper I mocks + a CSAT mock</li><li>16 sectional drills, a solution for every question</li></ul></div>'
   + '<div class="sub" style="font-size:26px">Dates from the UPSC calendar. Always confirm on upsc.gov.in.</div>' + FOOT),
}
LOGO = f'<!doctype html><html><head><meta charset="utf-8">{FONT}<style>*{{margin:0}}body{{width:1080px;height:1080px;background:#1d2a6b;display:grid;place-items:center;font:700 300px "Space Grotesk","DM Sans",sans-serif;color:#fff;letter-spacing:-6px}}b{{color:#ff7a30}}small{{display:block;font:800 70px Inter;letter-spacing:22px;text-align:center;margin-top:-10px}}</style></head><body><div>A<b>2</b>Z<small>PREP</small></div></body></html>'

if __name__ == '__main__':
    with sync_playwright() as p:
        br = p.chromium.launch(); pg = br.new_page(viewport={'width': 1080, 'height': 1350})
        only = set(sys.argv[1:])
        for name, h in list(POSTS.items()):
            if only and name not in only: continue
            pg.set_viewport_size({'width': 1080, 'height': 1080 if name == 'profile' else 1350})
            pg.set_content(h, wait_until='networkidle'); pg.wait_for_timeout(300)
            pg.screenshot(path=os.path.join(OUT, name + '.jpg'), type='jpeg', quality=92)
        br.close()
    print(sorted(os.listdir(OUT)))
