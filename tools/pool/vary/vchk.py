import re,math,glob,sys,os,collections
sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
D=os.path.dirname(os.path.abspath(__file__))+'/'; P={}
bad=0
for f in sorted(glob.glob(D+'*.txt')):
    n=os.path.basename(f)[:-4]; P[n]=[]
    for i,l in enumerate(open(f,encoding='utf-8')):
        p=[x.strip() for x in l.rstrip('\n').split(' | ')]
        nat=n.endswith('_nat')
        if len(p) not in ((3,4) if nat else (6,7)): print(n,i+1,len(p),l[:90]); bad+=1; continue
        ex=p[-1] if len(p)==(4 if nat else 7) else None
        o=p[1:2] if nat else p[1:5]; e=p[2] if nat else p[5]
        if len(set(o))!=len(o): print('same options',n,i+1,o)
        if ex:
            v=float(eval(ex)); m=re.search(r'[−-]?\d[\d,]*(?:\.\d+)?',o[0]); a=float(m[0].replace(',','').replace('−','-'))
            if abs(v-a)>max(.012*abs(v),1e-9): print('CHECK',n,i+1,o[0],v,p[0][:70]); bad+=1
        P[n].append((p[0],o,e))
if __name__=='__main__': print({k:len(v) for k,v in P.items()},sum(map(len,P.values())),'bad',bad)
