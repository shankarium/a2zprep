"""Replace near-repeated questions (same stem, other numbers) in mock source files by new, different ones. Run after make_models.py regenerates the r3-r7 files; --write to save."""
import sys,re,random,os,collections
sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from need import blocks,tmpl,need
from vchk import P
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..')); W='--write' in sys.argv
F=lambda s:'tools/mocks/'+s+'.txt'
cg='r7_cg_power_company_je_%s_model_paper_%d_0'; alp='r7_rrb_alp_cbt_2_part_b_%s_trades_practice_set_%d_0'
HARD=re.compile(r'bus where|transfer function|integral action|control system|p\.u|per-unit|fault level|slack|condenser mean|Schering|Load flow|Swinburne|15/|leveraged|negative feedback|Norton|harmonic|autotransformer',re.I)
JOB=[('elec',[cg%('electrical',i) for i in(1,2,3)],0),('elec',[alp%('electrical',i) for i in(1,2,3)],0),('elec',['r7_wbsetcl_junior_engineer_electrical_model_paper_%d_0'%i for i in(1,2,3)],0),
('elec',['r7_mahatransco_assistant_engineer_model_paper_%d_0'%i for i in(1,2,3)],0),('elec',['r7_pspcl_assistant_lineman_part_2_model_paper_%d_0'%i for i in(1,2,3)],1),('elec',['r7_cg_power_company_attendant_electrician_model_paper_1_0'],1),
('mech',[cg%('mechanical',i) for i in(2,1)],0),('mech',[alp%('mechanical',i) for i in(2,1,3)],0),('civil',[cg%('civil',i) for i in(2,1)],0),
('apt',['rcet2_rsn'],0),('apt',['tng4p2_apt'],0),('apt',['ntpc4_mat'],0),('apt',['gd3_mat'],0),('hard',['bank_mains2_qa'],0),('hard',['cmat2_qt'],0),('hard',['xat2_qa'],0),('prim',['htet2_mat'],0),('prim',['uptet2_mat'],0),('prim',['ais1_mat'],0),
('cuetm',['r3_cuet_ug_mathematics_model_paper_1_0','r3_cuet_ug_mathematics_model_paper_2_0'],0),('jamm',['jam1_mcq'],0),('jam_nat',['jam1_nat'],0),('jeem',['jee2_mat_a','jee3_mat_a'],0),('jeem_nat',['jee2_mat_b'],0),
('phys',['jee2_phy_a','jee3_phy_a'],0),('phys_nat',['jee3_phy_b'],0),('phys',['r3_cuet_ug_physics_model_paper_1_0'],0),('chem',['jee2_che_a'],0),('chem_nat',['jee2_che_b','jee3_che_b'],0),('chem',['r3_cuet_ug_chemistry_model_paper_1_0'],0),
('abfm',['r4_caiib_paper_3_abfm_model_paper_2_0'],0),('bfm',['r4_caiib_paper_2_bfm_model_paper_2_0','r4_caiib_paper_2_bfm_model_paper_1_0'],0),('abm',['r4_caiib_paper_1_abm_model_paper_2_0'],0),('rbwm',['r4_jaiib_paper_4_rbwm_model_paper_1_0'],0),('ppb',['r4_jaiib_paper_2_ppb_model_paper_2_0','r4_jaiib_paper_2_ppb_model_paper_1_0'],0),('afm',['r4_jaiib_paper_3_afm_model_paper_2_0'],0)]
ST=set('a an the of is in to and for on by what which with at its it are from as be how has that this most mainly used called or when if'.split())
tok=lambda s:{w for w in re.findall(r'[a-zα-ω]{2,}',s.lower()) if w not in ST}
def sim(a,b): 
    a,b=tok(a),tok(b); return len(a&b)/max(1,min(len(a),len(b))) if min(len(a),len(b))>=3 else 0
def ansof(b):
    a=re.search(r'(?m)^(?:ANS|NUM): (.*)$',b)[1].strip(); m=re.search(rf'(?m)^{a}\) (.*)$',b) if len(a)==1 and a.isalpha() else None; return m[1] if m else a
asame=lambda a,b: bool(re.search('[A-Za-zα-ω]{3}',a)) and bool(tok(a)) and bool(tok(b)) and len(tok(a)&tok(b))/min(len(tok(a)),len(tok(b)))>=.6
num=lambda s:re.fullmatch(r'[₹≈−-]?\s*[₹]?([\d,]+(?:\.\d+)?)(\D*)',s)
def opts(o,R):
    m=[num(x) for x in o]
    if all(m) and len({x[2] for x in m})==1: return sorted(o,key=lambda s:(-1 if s[0] in '−-' else 1)*float(num(s)[1].replace(',','')))
    o=o[:]; R.shuffle(o); return o
N=need(); tot=0; short=[]
for pool,files,easy in JOB:
    R=random.Random(pool+files[0]); L=[q for q in P[pool] if not(easy and HARD.search(q[0]+q[1][0]))]; R.shuffle(L); 
    for f in files:
        p=F(f); ids=N.get(p,[]); B=blocks(p); keep=[(tmpl(b)[1],ansof(b)) for i,b in enumerate(B) if b.startswith('Q: ') and i not in ids]
        done=0
        for i in ids:
            for q in L:
                hit=[k[0] for k in keep if sim(q[0],k[0])>=.7 or (sim(q[0],k[0])>=.4 and asame(q[1][0],k[1]))]
                if hit: 
                    if '-v' in sys.argv: print('  skip',q[0][:80],'~',hit[0][:80])
                    continue
                break
            else: short.append((f,len(ids)-done)); break
            L.remove(q); keep.append((q[0],q[1][0])); o=q[1]
            nat='NUM' in B[i] or not re.search(r'(?m)^A\) ',B[i])
            assert nat==pool.endswith('_nat'),(f,B[i])
            if nat: t=f'Q: {q[0]}\nANS: {o[0]}\nEXP: {q[2]}\n'
            else:
                oo=opts(o,R); t='Q: '+q[0]+'\n'+''.join(f'{"ABCD"[k]}) {x}\n' for k,x in enumerate(oo))+f'ANS: {"ABCD"[oo.index(o[0])]}\nEXP: {q[2]}\n'
            B[i]=t+'\n'*(len(B[i])-len(B[i].rstrip('\n'))-1 or 0); done+=1
        tot+=done
        if W: open(p,'w',encoding='utf-8').write(''.join(B))
print('replaced',tot,'short',short)
