"""Round 4, set 11: state civil services exams of ten more states and APPSC Group 2 (state GK texts in r9_gk1..4.py)."""
import json, os, re
import r9_gk1 as A, r9_gk2 as B2, r9_gk3 as C, r9_gk4 as D, r9_uk as E1, r9_tgod as E2, r9_pbhr as E3, r9_gjhp as E4
ITEMS = []; T_ = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); GA_ = 'General Awareness'
def add(txt, ex, t, sec):
    for r in txt.split('\n'):
        p = r.split('|'); ITEMS.append(dict(ex=ex, s=GA_, t=t, sec=sec, q=p[0], o=p[1:5], m=p[5], lv='M'))
STATE = [('TGG1', 'Telangana', A.TG, []), ('OCS', 'Odisha', A.OD, []), ('PPCS', 'Punjab', A.PB, ['PSPCL']), ('HCS', 'Haryana', A.HR, ['HTET']), ('GPSC', 'Gujarat', B2.GJ, []), ('JPSC', 'Jharkhand', B2.JH + '\n' + C.JH2, []),
         ('CGPSC', 'Chhattisgarh', B2.CG + '\n' + D.CG2, ['CSPC']), ('UKPSC', 'Uttarakhand', A.UK, []), ('HPAS', 'Himachal Pradesh', B2.HP, []), ('APSC', 'Assam', B2.AS + '\n' + D.AS2, [])]
for c, st, txt, more in STATE: add(txt, [c] + more, st + ' GK', st + ' general knowledge')
# second sets: about 200 questions for each of these seven states
for c, st, txt in (('TGG1', 'Telangana', E2.TG2), ('OCS', 'Odisha', E2.OD2), ('PPCS', 'Punjab', E3.PB2), ('HCS', 'Haryana', E3.HR2), ('GPSC', 'Gujarat', E4.GJ2), ('UKPSC', 'Uttarakhand', E1.UK2), ('HPAS', 'Himachal Pradesh', E4.HP2)): add(txt, [c], st + ' GK', st + ' general knowledge')
import r9_ajc as E5
for c, st, txt in (('APSC', 'Assam', E5.AS3), ('JPSC', 'Jharkhand', E5.JH3), ('CGPSC', 'Chhattisgarh', E5.CG3)): add(txt, [c], st + ' GK', st + ' general knowledge')
# older state PSC exams, raised to 200+ state questions each
import r9_old1 as F1, r9_old2 as F2, r9_old3 as F3
for cs, st, txt in ((['MPPSC'], 'Madhya Pradesh', F1.MP), (['BPSC'], 'Bihar', F1.BR), (['APG1', 'APG2'], 'Andhra Pradesh', F1.AP), (['UPPCS'], 'Uttar Pradesh', F2.UP), (['RAS'], 'Rajasthan', F2.RJ), (['MPSCRS'], 'Maharashtra', F2.MH),
                    (['TNG1'], 'Tamil Nadu', F3.TN), (['KAS'], 'Kerala', F3.KL), (['KPSCGP'], 'Karnataka', F3.KA), (['WBCS'], 'West Bengal', F3.WB)): add(txt, cs, st + ' GK', st + ' general knowledge')
add(C.SOC, ['APG2'], 'Indian society', 'Indian society')
import r9_comp as CP
for r in CP.DEO.split('\n'):
    p = r.split('|'); ITEMS.append(dict(ex=['CSPC'], s='Computer', t='Data entry operator: computer knowledge', sec='Data Entry Operator: Computer knowledge', q=p[0], o=p[1:5], m=p[5], lv='M'))
# state questions that sister exams already have
_s = set()
def take(frm, to, rx, t, sec, no=None):
    for q in json.load(open(os.path.join(T_, 'data.json'), encoding='utf-8'))['questions']:
        if set(q['ex']) & set(frm) and to not in q['ex'] and re.search(rx, q['t'] + ' ' + q['q']) and len(q['o']) == 4 and not q.get('set') and len(q['q']) < 300 and (to, q['q']) not in _s and not re.search(r'Consider the|passage', q['q']):
            _s.add((to, q['q'])); ITEMS.append(dict(ex=[to], s=GA_, t=t, sec=sec, q=q['q'], o=[q['o'][q['a']]] + [o for i, o in enumerate(q['o']) if i != q['a']], m=q['m'], lv=q.get('l') or 'M'))
take(['APG1'], 'APG2', 'Andhra', 'Andhra Pradesh GK', 'Andhra Pradesh: history, society and economy')
take(['MPSCRS'], 'MPSCC', 'Maharashtra', 'Maharashtra GK', 'Maharashtra general knowledge')
take(['MPPC'], 'MPPSC', 'Madhya Pradesh|^MP ', 'Madhya Pradesh GK', 'Madhya Pradesh general knowledge')
