import sys,json,glob,re,html,os; sys.path.insert(0,'/home/claude/work/exp')
from rules import R,D
W='--write' in sys.argv
def cl(s): return re.sub(r'\s+',' ',html.unescape(re.sub('<[^>]+>','',str(s if s is not None else '')))).strip()
def nq(s): return re.sub(r'(?:…|_{2,}|\.{3})\s*[.?:]*$','',cl(s)).strip(' .?:=…_')[-200:]
def na(s): return re.sub(r'[\s,]','',cl(s)).rstrip('.').lower()
Q2={ # questions that leaned on another question: made complete
'Same budget: maximum units of Y':'Income ₹120, Px = ₹10, Py = ₹20. Maximum units of Y',
'Same equations: equilibrium quantity':'If qd = 100 − 2p and qs = 20 + 2p, the equilibrium quantity',
'Equivalently, at equilibrium':'In a two-sector economy, at equilibrium',
'For the same sets, A − B is':'If A = {1, 2, 3} and B = {2, 3, 4}, then A − B is',
'Radius of that circle is':'Radius of the circle (x − 2)² + (y + 3)² = 16 is',
'In that patient, the fluid due':'By the Parkland formula a burns patient needs 8,400 mL in the first 24 hours. The fluid due',
'In that town of 200 hectares':'In a town of 200 hectares',
'The same firm has EBIT':'A firm has EBIT',
'Distance covered in that time is':'A car starts from rest at 2 m/s². The distance covered in 5 s is',
'Eccentricity of that ellipse is':'Eccentricity of the ellipse x²/25 + y²/16 = 1 is'}
def newq(q,e=''):
    if 'Radius of that circle is' in q and '(4 + 9' in e: return q.replace('Radius of that circle is','Radius of the circle x² + y² − 4x + 6y − 3 = 0 is')
    for a,b in Q2.items():
        if a in q: return q.replace(a,b)
    return q
M={}
for i,t in R.items():
    x=D[i]; a=x[1][x[2]] if x[1] and isinstance(x[2],int) and x[2]<len(x[1]) else x[2]
    M.setdefault((nq(x[0]),na(a)),[]).append((x[3],t))
AO=json.load(open('/tmp/ao.json'))
for l in open('/home/claude/work/exp/f.txt',encoding='utf-8'):
    k,v=l.rstrip('\n').split(' | ',1); x=AO[int(k)]; M.setdefault((nq(x[0]),na(x[1])),[]).append((x[2],v))
used=set(); n=nqs=0
def look(q,a,e):
    c=M.get((nq(q),na(a)))
    if not c or '(4 + 9' in str(e): return None
    e=cl(e)
    for old,t in c:
        if cl(old)==e: used.add((nq(q),na(a))); return t
    t=c[0][1]
    if t.startswith('Read '): return None
    if len(e)<30 or na(e)==na(a) or e.startswith('The correct answer is'): used.add((nq(q),na(a))); return t
def fix(x):
    global n,nqs
    if isinstance(x,dict):
        q=x.get('q')
        if isinstance(q,str):
            oe=str(x.get('s') or '')+str(x.get('m') or ''); a=None; o=x.get('o'); 
            if isinstance(o,list) and isinstance(x.get('a'),int) and x['a']<len(o): a=o[x['a']]
            elif 'a' in x: a=x['a']
            if a is not None and not isinstance(a,(list,dict)):
                for k in ('m','e','s','exp'):
                    if isinstance(x.get(k),str) and (k!='s' or 'w' in x):
                        t=look(q,a,x[k])
                        if t and t!=x[k]: x[k]=t; n+=1
            if newq(q,oe)!=q: x['q']=newq(q,oe); nqs+=1
        for v in x.values(): fix(v)
    elif isinstance(x,list):
        for v in x: fix(v)
def style(raw,d):
    for ind in (None,0,1,2,4):
        for sep in ((',',':'),(', ',': '),(',',': ')):
            for esc in (False,True):
                for nl in ('','\n'):
                    if json.dumps(d,ensure_ascii=esc,indent=ind,separators=sep)+nl==raw: return lambda z:json.dumps(z,ensure_ascii=esc,indent=ind,separators=sep)+nl
    return None
if __name__=='__main__':
    for f in glob.glob('tools/**/*.json',recursive=True):
        if 'lastmod' in f or 'published' in f or f.endswith('auth.json'): continue
        raw=open(f,encoding='utf-8').read()
        if '"q"' not in raw: continue
        try: d=json.loads(raw)
        except Exception: continue
        b=n+nqs; dd=json.loads(raw); fix(dd)
        if n+nqs>b:
            st=style(raw,d); print(f,n+nqs-b,'fmt ok' if st else 'NO EXACT FORMAT')
            if W and st: open(f,'w',encoding='utf-8').write(st(dd))
    ft=0
    for f in glob.glob('tools/**/*.txt',recursive=True):
        t=open(f,encoding='utf-8',errors='surrogateescape').read(); b=n+nqs; out=[]
        if '\nEXP:' not in t: continue
        for blk in re.split(r'(\n\s*\n)',t):
            m=re.search(r'(?ms)^Q: (.*?)(?=^[A-J]\) |^ANS:)',blk); e=re.search(r'(?m)^EXP: (.*)$',blk); a=re.search(r'(?m)^ANS: *(\S.*)$',blk)
            if m and e and a:
                q=m[1].strip(); o=dict(re.findall(r'(?m)^([A-J])\) (.*)$',blk)); av=o.get(a[1].strip(),a[1].strip())
                oe=e[1]; rest=blk[e.end():].strip('\n'); nt=look(q,av,e[1]) if not rest or re.match(r'[A-Z]+:',rest) else None
                if nt and nt!=e[1]: blk=blk[:e.start(1)]+nt+blk[e.end(1):]; n+=1
                if newq(q,oe)!=q: blk=blk.replace(q,newq(q,oe),1); nqs+=1
            out.append(blk)
        if n+nqs>b:
            ft+=1
            if W: open(f,'w',encoding='utf-8',errors='surrogateescape').write(''.join(out))
    print('explanations',n,'questions',nqs,'txt files',ft,'keys used',len(used),'of',len(M))
    print([k for k in M if k not in used][:20])
