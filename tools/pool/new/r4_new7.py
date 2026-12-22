"""Round 4, set 7: languages for teacher exams, NORCET cases, planning, business environment, innovation and decision making (texts in r7_*.py)."""
import r7_lang as L, r7_new as N, r7_nurse as U
ITEMS = []; EN, HI, GA, RS = 'English', 'General Hindi', 'General Awareness', 'Reasoning'; TET = ['CTET', 'KTET', 'REET', 'MAHATET', 'HTET', 'UPTET']; HT = ['CTET', 'REET', 'HTET', 'UPTET']
def add(txt, ex, s, t, sec=None):
    for r in txt.split('\n'):
        p = r.split('|'); ITEMS.append(dict(ex=ex, s=s, t=t, sec=sec, q=p[0], o=p[1:5], m=p[5], lv='M'))
add(L.EPED, TET, EN, 'English pedagogy'); add(L.HI, HT + ['DSSSBT', 'KVSNVS', 'UPPC', 'RPAPO'], HI, 'Hindi grammar'); add(L.HIPED, HT, HI, 'Hindi pedagogy')
add(L.HILIT, ['DSSSBT', 'KVSNVS'], HI, 'Hindi literature'); add(L.ML, ['KTET', 'KAS'], 'Malayalam', 'മലയാളം', 'Malayalam'); add(L.MR, ['MAHATET', 'MPSCC'], 'Marathi', 'मराठी व्याकरण', 'Marathi')
add(U.CASE, ['NORCET'], 'Medical Sciences', 'Case-based nursing questions', 'Case-based nursing')
add(N.PLAN, ['JEEM'], GA, 'Planning', 'Paper 2B: Planning'); add(N.BIZ, ['MAT'], GA, 'Business environment', 'Economic and Business Environment'); add(N.INNO, ['CMAT'], GA, 'Innovation and entrepreneurship', 'Innovation and Entrepreneurship')
add(N.SOFT, ['UPPCS', 'MPSCRS', 'MPPSC', 'UPSC'], RS, 'Interpersonal skills and decision making')
