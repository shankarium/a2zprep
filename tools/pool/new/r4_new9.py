"""Round 4, set 9: Malayalam and Tamil for KTET, Sanskrit for CTET, UPTET and REET (texts in r8_*.py)."""
import r8_ml as M, r8_sa as S, r8_ta as T
ITEMS = []; TET3 = ['CTET', 'UPTET', 'REET']
def add(txt, ex, s, t, sec):
    for r in txt.split('\n'):
        p = r.split('|'); ITEMS.append(dict(ex=ex, s=s, t=t, sec=sec, q=p[0], o=p[1:5], m=p[5], lv='M'))
add(M.LANG, ['KTET', 'KAS'], 'Malayalam', 'മലയാളം', 'Malayalam'); add(M.PED, ['KTET'], 'Malayalam', 'ഭാഷാബോധനം', 'Malayalam')
add(S.GR, TET3, 'Sanskrit', 'संस्कृतव्याकरणं साहित्यं च', 'Sanskrit'); add(S.PED, TET3, 'Sanskrit', 'संस्कृतशिक्षणम्', 'Sanskrit')
add(T.PED, ['KTET'], 'Tamil', 'தமிழ் கற்பித்தல்', 'Tamil')
