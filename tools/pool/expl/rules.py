import re,json,glob,math
from fractions import Fraction as Fr
D=json.load(open('/tmp/thin.json')); L1=json.load(open('/tmp/thin1.json')); O='/home/claude/work/exp/'
def g(x): 
    x=round(x,4); s=f'{int(x):,}' if float(x).is_integer() else f'{x:,}'; return s
n_=lambda s: float(s.replace(',',''))
def mult(a,b):
    if b%10==0 or b<10:
        if b%10==0 and b>=10: return f'{a} × {b//10} = {g(a*(b//10))}, and ten times that is {g(a*b)}.'
        return None
    t=b//10*10; u=b%10; return f'Split {b} into {t} + {u}. {a} × {t} = {g(a*t)} and {a} × {u} = {g(a*u)}. Add them: {g(a*t)} + {g(a*u)} = {g(a*b)}.'
SPEC={25:('one quarter',4),50:('one half',2),20:('one fifth',5),10:('one tenth',10)}
def rule(q,a,e):
    m=re.search(r'(?:What is )?(\d+)% of (\d[\d,]*)(?: is)?[?:.]?$',q)
    if m and q.count('%')==1:
        p,n=int(m[1]),n_(m[2]); r=p*n/100
        if p in SPEC: return f'{p}% is {SPEC[p][0]} of the whole, so divide by {SPEC[p][1]}: {g(n)} ÷ {SPEC[p][1]} = {g(r)}. By the formula, {p}/100 × {g(n)} = {g(r)}.'
        t=p//10*10; u=p-t
        s=f'{p}% means {p} out of every 100, so {p}/100 × {g(n)} = {g(r)}. '
        return s+(f'Quick way: {t}% is {g(t*n/100)} and {u}% is {g(u*n/100)}, which add up to {g(r)}.' if t and u else f'Quick way: 10% is {g(n/10)}, and {p//10} times that is {g(r)}.' if t else '')
    m=re.match(r'(\d+) का (\d+)% ',q)
    if m: n,p=int(m[1]),int(m[2]); return f'{p}% का अर्थ है 100 में से {p}। {p}/100 × {n} = {g(p*n/100)}। आसान तरीका: 10% = {g(n/10)}, 20% = {g(n/5)}, और 20% में से 2% ({g(n/50)}) घटाएँ।' if p==18 else None
    m=re.match(r'What is (\d+)/(\d+) of (\d+)\?$',q)
    if m: p,d,n=map(int,m.groups()); return f'Divide by the bottom number and multiply by the top number: {g(n)} ÷ {d} = {g(n/d)}, and {g(n/d)} × {p} = {g(n/d*p)}.'
    m=re.match(r'What is the remainder when (\d+) is divided by (\d+)\?',q)
    if m: n,d=map(int,m.groups()); k=n//d; return f'The largest multiple of {d} that fits in {g(n)} is {d} × {k} = {g(d*k)}. The remainder is {g(n)} − {g(d*k)} = {n%d}. It is less than {d}, as it must be.'
    m=re.match(r'What is (\d+) × (\d+)\?',q)
    if m:
        a1,b1=int(m[1]),int(m[2]); 
        if a1==125 and b1==8: return '125 is one eighth of 1,000, so 125 × 8 = 1,000. In steps: 100 × 8 = 800 and 25 × 8 = 200.'
        if b1==25: return f'25 is one quarter of 100. {a1} ÷ 4 = {g(a1/4)}, and {g(a1/4)} × 100 = {g(a1*25)}.'
        return mult(a1,b1)
    m=re.match(r'What is (\d+) − (\d+)\?',q)
    if m:
        x,y=map(int,m.groups()); up=-(-y//100)*100; d=up-y
        return f'{y} is {d} less than {g(up)}. Take away {g(up)} and give back {d}: {g(x)} − {g(up)} = {g(x-up)}, and {g(x-up)} + {d} = {g(x-y)}.'
    m=re.match(r'What is the square of (\d+)\?',q)
    if m: k=int(m[1]); return f'The square of a number is the number times itself: {k} × {k} = {k*k}. So {k*k} is a perfect square and its square root is {k}.'
    m=re.match(r'(?:What is |The value of |The square root of )?(?:the square root of )?√?([\d,]+)(?: is:?)?[?:]?$',q)
    if m and ('√' in q or 'square root' in q):
        n=int(n_(m[1])); r=math.isqrt(n)
        if r*r==n:
            if n<=400 or n==625: return f'Look for the number that gives {g(n)} when multiplied by itself: {r} × {r} = {g(n)}. So the square root is {r}.'
            lo=r//10*10; hi=lo+10; return f'{lo}² = {g(lo*lo)} and {hi}² = {g(hi*hi)}, so the root is between {lo} and {hi}. {g(n)} ends in {n%10}, so the root ends in {min(r%10,10-r%10)} or {max(r%10,10-r%10)}. {r} × {r} = {g(n)}, so it is {r}.'
    m=re.search(r'(\d+) km/h (?:in metres per second|is equal to)|moves at (\d+) km/h',q)
    if m and 'm/s' in a: v=int(m[1] or m[2]); return f'1 km/h = 1,000 m ÷ 3,600 s = 5/18 m/s. So {v} km/h = {v} × 5/18 = {g(v/18)} × 5 = {g(v*5/18)} m/s.'
    m=re.match(r'What is the kinetic energy of a ([\d.]+) kg object moving at (\d+) m/s\?',q)
    if m: M,v=float(m[1]),int(m[2]); return f'KE = ½mv² = ½ × {g(M)} × {v}². {v}² = {v*v}, so KE = ½ × {g(M)} × {v*v} = {g(.5*M*v*v)} J.'
    m=re.match(r'In how many ways can (?:a committee of )?(\d+) (?:people )?be chosen from (\d+)',q) or re.match(r'The number of ways of choosing (\d+) items from (\d+)',q)
    if m:
        r,n=int(m[1]),int(m[2]); top=' × '.join(str(n-i) for i in range(r)); bot=' × '.join(str(r-i) for i in range(r)); return f'The order does not matter, so use combinations: {n}C{r} = ({top}) ÷ ({bot}) = {g(math.perm(n,r))} ÷ {math.factorial(r)} = {g(math.comb(n,r))}.'
    m=re.search(r'each of (\d+) people shakes hands',q)
    if m: n=int(m[1]); return f'Each of the {n} people shakes hands with {n-1} others, which gives {n} × {n-1} = {n*(n-1)}. Every handshake has been counted twice, so divide by 2: {n*(n-1)//2}.'
    m=re.search(r'(\d+)(?:th|st|nd|rd) (?:from the (?:front|top|left)|position from the left)(?: end)? and (\d+)(?:th|st|nd|rd) from the (?:back|bottom|end|right)',q)
    if m: x,y=int(m[1]),int(m[2]); w=re.match(r'(?:In [^,]*, )?(\w+)',q)[1]; return f'Add the two positions and take away 1, because {w} is counted from both ends: {x} + {y} − 1 = {x+y-1}.'
    m=re.search(r'(?:of|row of|line of|queue of) (\d+)[^.]*?(\d+)(?:th|st|nd|rd)',q)
    if m and re.search(r'back|right|bottom',q) and re.search(r'− \d+ \+ 1',e): n,x=int(m[1]),int(m[2]); return f'Position from the other end = total − position from this end + 1 = {n} − {x} + 1 = {n-x+1}. The 1 is added because the person is counted from both ends.'
    m=re.search(r'If A = 1.*letters of ([A-Z]+)\?',q)
    if m: w=m[1]; v=[ord(c)-64 for c in w]; return f'Write the place of each letter in the alphabet: '+', '.join(f'{c} = {k}' for c,k in zip(w,v))+f'. Add them: {" + ".join(map(str,v))} = {sum(v)}.'
    m=re.match(r'By the rule of 72.*at (\d+)% a year',q) or re.search(r'grows at (\d+)% a year. By the rule of 72',q)
    if m: r=int(m[1]); return f'The rule of 72 says: years to double ≈ 72 ÷ yearly rate. Here 72 ÷ {r} = {72//r}, so money doubles in about {72//r} years. It works for compound interest.'
    m=re.match(r'What is the ratio of (.+?) to (?:that in |that of |those (?:opened|sold) (?:by|in) |spending on )?(.+?)\?$',q); k=re.match(r'([\d.]+%?) : ([\d.]+%?) = (\d+) : (\d+)\.$',e)
    if m and k:
        x,y=k[1],k[2]; h=float(x.strip('%'))/int(k[3]); 
        if h==1: return f'Read the two values from the data: {x} and {y}. They have no common factor, so the ratio is {k[3]} : {k[4]}.'
        t=re.search(r' (in \d{4}|at Booth \w|in the .*)$',m[2]); A,B=m[1],m[2]
        if len(A)<22 and len(B)<34 and re.search(r'(in \d{4}|at Booth \w)$',B) and not re.search(r'\d{4}',A):
            B2,w=re.match(r'(.+?) ((?:in|at) .+)$',B).groups(); return f'Read the values {w}: {A} is {x} and {B2} is {y}. Divide both by {g(h)}: {x} : {y} = {k[3]} : {k[4]}. Keep the order given in the question.'
        return f'Read the two values from the data: {x} for the first and {y} for the second. Divide both by {g(h)}: {x} : {y} = {k[3]} : {k[4]}. Keep the order given in the question.'
    m=re.search(r'has (\d+) white and (\d+) black balls\. Two balls are drawn one after the other without',q)
    if m: w,b=int(m[1]),int(m[2]); t=w+b; f=Fr(w*(w-1),t*(t-1)); return f'There are {t} balls, {w} of them white. P(first white) = {w}/{t}. Now {t-1} balls are left, {w-1} of them white, so P(second white) = {w-1}/{t-1}. Multiply: {w}/{t} × {w-1}/{t-1} = {w*(w-1)}/{t*(t-1)} = {f}.'
    m=re.match(r'What is the average for (\w+) over all the columns\?',q); k=re.match(r'\(([\d +]+)\) ÷ (\d) = ([\d.]+)\.$',e)
    if m and k: return f'Read every value in the row for {m[1]} and add them: {k[1]} = {sum(map(int,k[1].split(" + ")))}. Divide by the number of columns, {k[2]}: the average is {k[3]}.'
    m=re.search(r'(?:average|mean) of ((?:\d+, )+\d+,? and \d+)',q) or re.search(r'mean of ((?:\d+, )+\d+)',q)
    if m: v=[int(x) for x in re.findall(r'\d+',m[1])]; return f'Average = sum ÷ number of values. The sum is {" + ".join(map(str,v))} = {sum(v)}, and there are {len(v)} values: {sum(v)} ÷ {len(v)} = {g(sum(v)/len(v))}.'
    if 'first 10 natural numbers' in q and 'average' in q: return 'The sum of the first n natural numbers is n(n + 1)/2 = 10 × 11/2 = 55. Average = 55 ÷ 10 = 5.5. Quick way: (first + last)/2 = (1 + 10)/2.'
    m=re.search(r'spending on rent to spending on transport',q)
    if m: return 'Rent takes 20% and transport 10% of the spending. The total is the same for both, so the ratio is 20 : 10 = 2 : 1.'
R={}; seen=set(); src={}
idx1={ (x[0],x[3],str(x[2])):i for i,x in enumerate(D)}
for f in 'abcde':
    for l in open(O+f+'.txt',encoding='utf-8'):
        k,t=l.rstrip('\n').split(' | ',1); k=k.strip()
        if k[0]=='s': x=L1[int(k[1:])]; i=idx1[(x[0],x[3],str(x[2]))]
        else: i=int(k)
        assert i not in R or R[i]==t,(k,i,R.get(i),t); R[i]=t
hand=set(R)
for i,x in enumerate(D):
    if i in R: continue
    a=str(x[1][x[2]] if x[1] and isinstance(x[2],int) and x[2]<len(x[1]) else x[2]); t=rule(x[0],a,x[3])
    if t: R[i]=t
if __name__=='__main__':
    import collections
    print('hand',len(hand),'rule',len(R)-len(hand),'left',len(D)-len(R))
    nz=lambda s:re.sub(r'[\s,₹]','',s).lower()
    for i,t in R.items():
        x=D[i]; a=str(x[1][x[2]] if x[1] and isinstance(x[2],int) and x[2]<len(x[1]) else x[2])
        m=re.match(r'−?[\d.,/ :]+',a.replace('₹',''))
        if m and nz(m[0]) and nz(m[0]) not in nz(t): print('ANS?',i,a,'|',x[0][-80:],'|',t[-120:])
    ex=[i for i in R if i not in hand]
    import random; random.seed(3)
    for i in random.sample(ex,28): print(i,D[i][0][-90:],'→',R[i])
    print('LEFT ascii:'); 
    for i,x in enumerate(D):
        if i not in R and re.search(r'\d',x[3]) and re.search(r'[=÷×+]',x[3]): print(i,x[0][-100:],'|',x[3])
