"""Make 1200x630 link-preview images (og:image) for each site section into /assets/og/."""
import os
from PIL import Image, ImageDraw, ImageFont
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, 'assets', 'og'); os.makedirs(OUT, exist_ok=True)
B = '/usr/share/fonts/opentype/inter/Inter-Bold.otf'; M = '/usr/share/fonts/opentype/inter/Inter-Medium.otf'
NAVY, OR = (29, 42, 107), (245, 159, 0)
SECTIONS = {
 'default': ('Free prep for government jobs and entrance exams', 'Exam guides · Study notes · Mock tests · Daily quiz', '#f59f00'),
 'jobs': ('Government job exams', 'Eligibility, salary, syllabus, notes and free mock tests', '#3b6fe0'),
 'entrance': ('Entrance exams after 12th and graduation', 'NEET, JEE, CUET, CLAT, CAT, GATE and more', '#7048e8'),
 'mock': ('Free full mock tests', 'Real exam pattern, timing and negative marking, with solutions', '#e8590c'),
 'study': ('Free study material, read online', 'Every point of the official syllabus, chapter by chapter', '#2b8a3e'),
 'upcoming': ('Upcoming exam dates', 'Exam calendar, application deadlines and admit cards', '#0c8599'),
 'latest': ('Latest govt jobs and notifications', 'New notifications, admit cards, results and answer keys', '#d6336c'),
 'current': ('Daily current affairs', 'Exam-relevant news every day, with a quick quiz', '#1971c2'),
 'school': ('Class 6 to 10 Maths and Science', 'NCERT lessons with diagrams, animations and practice', '#2b8a3e'),
 'board': ('CBSE Class 10 board revision', 'Chapter summaries and board-style questions with answers', '#c2255c'),
 'kids': ('Maths and Science games, Class 1 to 5', 'Free NCERT-based games with Pip the chick', '#f08c00'),
 'tools': ('Free exam tools', 'Salary, age, percentage, photo and signature tools', '#5f3dc4'),
 'hindi': ('Govt exam guides in Hindi', 'Eligibility, age limit, salary and syllabus, with a Hindi daily quiz', '#e8590c'),
 'malayalam': ('Kerala PSC: free preparation', 'Malayalam quiz and notes · Mock tests', '#2b8a3e'),
}
HFONTS = {'hindi': '/usr/share/fonts/truetype/noto/NotoSansDevanagari-Bold.ttf'}
def wrap(d, text, font, width):
    out, line = [], ''
    for w in text.split():
        t = (line + ' ' + w).strip()
        if d.textlength(t, font=font) <= width: line = t
        else: out.append(line); line = w
    out.append(line); return out
logo = Image.open(os.path.join(ROOT, 'assets', 'logo.jpg')).convert('RGB')
logo = logo.resize((int(logo.width * 96 / logo.height), 96))
for key, (h, sub, acc) in SECTIONS.items():
    im = Image.new('RGB', (1200, 630), NAVY); d = ImageDraw.Draw(im)
    accc = tuple(int(acc[i:i + 2], 16) for i in (1, 3, 5))
    d.rectangle((0, 0, 1200, 14), fill=accc); d.ellipse((900, 330, 1400, 830), fill=tuple(min(255, c + 18) for c in NAVY))
    im.paste(logo, (70, 60))
    hf = HFONTS.get(key)
    fb = ImageFont.truetype(hf if hf and os.path.exists(hf) else B, 68); fm = ImageFont.truetype(hf.replace('Bold', 'Regular') if hf and os.path.exists(hf) else M, 34)
    y = 220
    for ln in wrap(d, h, fb, 1060)[:3]:
        d.text((70, y), ln, font=fb, fill='white'); y += 84
    y += 10
    for ln in wrap(d, sub, fm, 1000)[:2]:
        d.text((70, y), ln, font=fm, fill=(200, 208, 240)); y += 46
    d.rounded_rectangle((70, 540, 400, 592), 26, fill=accc); d.text((95, 549), 'www.a2zprep.in', font=ImageFont.truetype(B, 30), fill='white')
    d.text((430, 551), '100% free · no sign-up', font=ImageFont.truetype(M, 28), fill=(200, 208, 240))
    im.save(os.path.join(OUT, key + '.jpg'), quality=86)
print('og images', len(SECTIONS))
