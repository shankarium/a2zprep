"""Round 4, set 10: state power companies (texts in r8_psu.py), with Rajasthan GK and Marathi that other exams already have."""
import json, os, re
import r8_psu as P, r7_lang as L
ITEMS = []; T_ = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
def add(txt, ex, s, t, sec):
    for r in txt.split('\n'):
        p = r.split('|'); ITEMS.append(dict(ex=ex, s=s, t=t, sec=sec, q=p[0], o=p[1:5], m=p[5], lv='M'))
add(P.LINE, ['PSPCL', 'CSPC', 'WBSETCL', 'RVUNL', 'MSETCL'], 'Engineering', 'Electrical trade and line work', 'Electrical trade, lines and safety')
add(P.PUNJ, ['PSPCL'], 'Punjabi', 'ਪੰਜਾਬੀ ਵਿਆਕਰਣ', 'Punjabi'); add(P.BENG, ['WBSETCL'], 'Bengali', 'বাংলা ব্যাকরণ', 'Bengali'); add(L.MR, ['MSETCL'], 'Marathi', 'मराठी व्याकरण', 'Marathi')
_s = set()
for q in json.load(open(os.path.join(T_, 'data.json'), encoding='utf-8'))['questions']:
    if 'Rajasthan' in q['t'] + q['q'] and set(q['ex']) & {'RJCET', 'RAS'} and len(q['o']) == 4 and q['q'] not in _s and not q.get('set') and len(q['q']) < 300 and 'Consider' not in q['q']:
        _s.add(q['q']); ITEMS.append(dict(ex=['RVUNL'], s='General Awareness', t='Rajasthan GK', sec='General knowledge of Rajasthan', q=q['q'], o=[q['o'][q['a']]] + [o for i, o in enumerate(q['o']) if i != q['a']], m=q['m'], lv=q.get('l') or 'M'))
# diploma-level engineering questions that SSC JE and RRB JE already use
import r4_new3 as _N3
_SEC = {'Electrical Engineering': (['CSPC', 'RVUNL', 'WBSETCL', 'MSETCL'], 'Electrical Engineering'), 'Civil and Structural Engineering': (['CSPC', 'RVUNL'], 'Civil Engineering'), 'Mechanical Engineering': (['CSPC', 'RVUNL'], 'Mechanical Engineering')}
for i in _N3.ITEMS:
    if i['s'] == 'Engineering' and i.get('sec') in _SEC: ITEMS.append(dict(i, ex=_SEC[i['sec']][0], sec=_SEC[i['sec']][1]))
