import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
import re,glob,collections,json,os,html
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..'))
SKIP=re.compile(r'question mark|next (term|number)|missing (term|number)|two equations|correctly spelt|Blank \(#\)|in the series|Find the next',re.I)
def blocks(f): 
    t=open(f,encoding='utf-8').read(); return re.split(r'(?m)^(?=(?:Q|P): )',t)
def tmpl(b):
    q=re.split(r'\n(?:A\) |ANS|NUM)',b[3:])[0]; return re.sub(r'[\d.,]+','#',html.unescape(re.sub('<[^>]+>','',q))).strip(),q
def need(maxn=1):
    out={}
    for f in sorted(glob.glob('tools/mocks/*.txt')):
        c=collections.defaultdict(list); inP=False
        for i,b in enumerate(blocks(f)):
            if b.startswith('P: '): inP=True; continue
            if not b.startswith('Q: '): continue
            k,q=tmpl(b)
            if len(k)<25 or SKIP.search(k): continue
            c[k].append(i)
        ex=[i for k,v in c.items() for i in v[maxn:]]
        if ex: out[f]=sorted(ex)
    return out
if __name__=='__main__':
    N=need(); 
    for f,v in sorted(N.items(),key=lambda x:-len(x[1])): print(len(v),f[12:-4])
    print(sum(map(len,N.values())),len(N))
