#!/usr/bin/env python3
"""Short quiz reel (1080x1920 MP4, about 10 s) built for retention:
the question, the four options and a small hook line are on screen from the very first frame,
then a 3-2-1 countdown, the answer, and the explanation with a follow line. It loops cleanly.
Usage: python3 make_reel.py <reel.json>   (fields: name, hook, q, opts[4], ans index, why, tag)
Output: social/reels/v2/<name>.mp4 and <name>-cover.png"""
import os, sys, json, base64, subprocess, tempfile
from playwright.sync_api import sync_playwright
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
LOGO = 'data:image/jpeg;base64,' + base64.b64encode(open(os.path.join(ROOT, 'assets', 'logo-h120.jpg'), 'rb').read()).decode()
CSS = '''*{box-sizing:border-box;margin:0}body{width:1080px;height:1920px;background:#05152f;color:#fff;font-family:Inter,'DM Sans',sans-serif;
display:flex;flex-direction:column;padding:150px 70px 250px;position:relative;overflow:hidden}
.glow{position:absolute;width:900px;height:900px;border-radius:50%;background:radial-gradient(circle,rgba(62,198,224,.18),transparent 65%);right:-300px;top:-200px}
.glow2{position:absolute;width:900px;height:900px;border-radius:50%;background:radial-gradient(circle,rgba(255,122,48,.16),transparent 65%);left:-350px;bottom:-250px}
.logo{height:80px;align-self:center;margin-bottom:34px}
.top{display:flex;align-items:center;justify-content:space-between;gap:24px}
.strip{font:700 50px/1.15 'DM Sans';text-align:center;margin-top:30px;color:#ffd9c2}.strip em{font-style:normal;color:#ff7a30}
.badge{width:150px;height:150px;border-radius:50%;border:10px solid #3ec6e0;display:grid;place-items:center;font:800 84px 'DM Sans';color:#3ec6e0;flex:none}.badge.hot{border-color:#ff7a30;color:#ff7a30}.badge.done{border-color:#3ee08f;color:#3ee08f;font-size:70px}
.follow{margin-top:34px;text-align:center;font:700 50px 'DM Sans';color:#3ec6e0}
.tag{align-self:center;background:#ff7a30;color:#05152f;font:800 34px 'DM Sans';letter-spacing:3px;padding:12px 30px;border-radius:50px}
.hook{font:700 104px/1.08 'DM Sans';text-align:center;margin-top:auto;margin-bottom:auto}.hook em{font-style:normal;color:#ff7a30}
.q{font:700 72px/1.15 'DM Sans';margin-top:44px;text-align:center}
.opts{margin-top:50px;display:flex;flex-direction:column;gap:26px}
.o{background:#0f2549;border:4px solid #1d3d70;border-radius:26px;padding:34px 40px;font:600 54px 'DM Sans';display:flex;gap:30px;align-items:center}
.o b{display:inline-grid;place-items:center;width:76px;height:76px;border-radius:50%;background:#1d3d70;font-size:42px;flex:none}
.o.ok{background:#0f7a4a;border-color:#3ee08f}.o.ok b{background:#3ee08f;color:#05152f}.o.dim{opacity:.35}
.timer{margin-top:auto;align-self:center;width:230px;height:230px;border-radius:50%;border:12px solid #3ec6e0;display:grid;place-items:center;font:700 120px 'DM Sans';color:#3ec6e0}
.timer.hot{border-color:#ff7a30;color:#ff7a30}
.why{margin-top:40px;background:#fff;color:#14213d;border-radius:30px;padding:46px 50px;font:500 46px/1.4 Inter}.why b{color:#0a2a5c}
.cta{margin:auto 0;text-align:center}.cta h2{font:700 96px/1.1 'DM Sans'}.cta h2 em{font-style:normal;color:#ff7a30}.cta p{font:500 50px/1.4 Inter;color:#c9d0f2;margin-top:40px}
.handle{margin-top:60px;align-self:center;font:700 62px 'DM Sans';color:#3ec6e0}
'''
def page(inner): return f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body><div class="glow"></div><div class="glow2"></div><img class="logo" src="{LOGO}">{inner}</body></html>'

def scenes(r):
    L = 'ABCD'
    def opts(state, small=False):
        out = ''
        for i, o in enumerate(r['opts']):
            cls = '' if state == 'ask' else (' ok' if i == r['ans'] else ' dim')
            out += f'<div class="o{cls}"><b>{L[i]}</b><span>{o}</span></div>'
        st = ' style="transform:scale(.84);transform-origin:top;margin-top:30px;gap:20px"' if small else ''
        return f'<div class="opts"{st}>{out}</div>'
    def head(badge, cls=''):
        return f'<div class="top"><div class="tag">{r["tag"]}</div><div class="badge{cls}">{badge}</div></div><div class="strip">{r["hook"].replace("<br>", " ")}</div>'
    q = f'<div class="q">{r["q"]}</div>'
    S = [('t3', page(head('3') + q + opts('ask')), 1.6),      # everything readable from frame one
         ('t2', page(head('2') + q + opts('ask')), 1.0),
         ('t1', page(head('1', ' hot') + q + opts('ask')), 1.0),
         ('ans', page(head('✓', ' done') + q + opts('ans')), 1.9),
         ('why', page(head('✓', ' done') + q.replace('class="q"', 'class="q" style="font-size:56px;margin-top:30px"') + opts('ans', True)
                      + f'<div class="why">{r["why"]}</div><div class="follow">Follow @a2zprep.in · new quiz daily</div>'), 4.2)]
    return S

def build(r):
    out = os.path.join(ROOT, 'social', 'reels', 'v2'); os.makedirs(out, exist_ok=True)
    tmp = tempfile.mkdtemp()
    S = scenes(r)
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page(viewport={'width': 1080, 'height': 1920})
        for name, h, d in S:
            pg.set_content(h); pg.wait_for_timeout(150); pg.screenshot(path=f'{tmp}/{name}.png')
        b.close()
    # concat list
    with open(f'{tmp}/list.txt', 'w') as f:
        for name, h, d in S: f.write(f"file '{tmp}/{name}.png'\nduration {d}\n")
        f.write(f"file '{tmp}/{S[-1][0]}.png'\n")
    total = sum(d for *_, d in S)
    # sound: soft ticks during countdown, a chime at the answer, low pad underneath
    marks = [0.0, S[0][2], S[0][2] + S[1][2]]
    ticks = '+'.join(f"0.5*sin(2*PI*1200*t)*between(t,{m:.2f},{m+0.06:.2f})" for m in marks)
    ta = S[0][2] + S[1][2] + S[2][2]
    chime = f"0.45*(sin(2*PI*880*t)+0.6*sin(2*PI*1320*t))*between(t,{ta:.2f},{ta+0.9:.2f})*exp(-3*(t-{ta:.2f}))"
    pad = "0.06*(sin(2*PI*110*t)+sin(2*PI*165*t)+0.5*sin(2*PI*220*t))"
    expr = f"{ticks}+{chime}+{pad}"
    mp4 = os.path.join(out, r['name'] + '.mp4')
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', f'{tmp}/list.txt',
                    '-f', 'lavfi', '-i', f"aevalsrc='{expr}':s=44100:d={total}",
                    '-vf', 'fps=30,format=yuv420p', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20',
                    '-c:a', 'aac', '-b:a', '128k', '-shortest', '-movflags', '+faststart', mp4], check=True)
    # cover image for the grid
    subprocess.run(['cp', f'{tmp}/t3.png', os.path.join(out, r['name'] + '-cover.png')])
    print(mp4, f'{total:.1f}s')

if __name__ == '__main__':
    build(json.load(open(sys.argv[1])))
